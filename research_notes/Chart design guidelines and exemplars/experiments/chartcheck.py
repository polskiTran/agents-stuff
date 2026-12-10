"""chartcheck: lint the matplotlib figures a plotting script saves.

Runs a script with `Figure.savefig` patched, so every figure is inspected at the
moment it is saved (the real file is still written). Checks work on what the
renderer actually draws, so tick labels outside the view and hidden artists are
ignored. Covers matplotlib, seaborn and pandas plots; not plotly or Vega.

Usage:
  uv run --with matplotlib --with pandas --with seaborn --with numpy --with scipy \
      python chartcheck.py SCRIPT.py [--cwd DIR] [--json OUT.json]

Severities: fail = the chart misleads or cannot be read; warn = likely problem,
needs a look; info = reported for a human or fresh reader to judge.
"""

from __future__ import annotations

import argparse
import itertools
import json
import os
import runpy
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.backends.backend_agg import RendererAgg  # noqa: E402
from matplotlib.collections import Collection, PathCollection, QuadMesh  # noqa: E402
from matplotlib.colors import to_hex, to_rgba  # noqa: E402
from matplotlib.container import BarContainer, ErrorbarContainer  # noqa: E402
from matplotlib.figure import Figure  # noqa: E402
from matplotlib.image import AxesImage  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch, Wedge  # noqa: E402
from matplotlib.text import Text  # noqa: E402
from scipy.ndimage import binary_dilation  # noqa: E402

# Thresholds. Each is a starting point to tune against the research notes.
MIN_PT_DOC = 7.0  # effective size when the figure is shown 6.5 in wide (a doc column)
MIN_PT_SLIDE = 14.0  # effective size when shown 10 in wide (a slide's content area)
DOC_WIDTH_IN, SLIDE_WIDTH_IN = 6.5, 10.0
MIN_TEXT_CONTRAST = 4.5  # WCAG 1.4.3 for normal text
MIN_CVD_DE = 6.0  # OKLab x100 under protan/deutan, below which two series collapse
MAX_SERIES_COLOURS = 8

MACHADO = {
    "protan": np.array([[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]]),
    "deutan": np.array([[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]]),
}


@dataclass
class Finding:
    check: str
    severity: str  # fail | warn | info
    message: str
    evidence: dict = field(default_factory=dict)


# --- colour helpers ---------------------------------------------------------


def _lin(rgb: np.ndarray) -> np.ndarray:
    return np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)


def _oklab(lin: np.ndarray) -> np.ndarray:
    m1 = np.array([[0.4122214708, 0.5363325363, 0.0514459929], [0.2119034982, 0.6806995451, 0.1073969566], [0.0883024619, 0.2817188376, 0.6299787005]])
    m2 = np.array([[0.2104542553, 0.7936177850, -0.0040720468], [1.9779984951, -2.4285922050, 0.4505937099], [0.0259040371, 0.7827717662, -0.8086757660]])
    return m2 @ np.cbrt(m1 @ lin)


def oklab(rgb: tuple[float, ...], kind: str | None = None) -> np.ndarray:
    lin = _lin(np.asarray(rgb[:3], dtype=float))
    if kind:
        lin = np.clip(MACHADO[kind] @ lin, 0, 1)
    return _oklab(lin)


def cvd_de(a, b) -> float:
    return 100 * min(float(np.linalg.norm(oklab(a, k) - oklab(b, k))) for k in MACHADO)


def chroma(rgb) -> float:
    _, a, b = oklab(rgb)
    return float(np.hypot(a, b))


def rel_lum(rgb) -> float:
    r, g, b = _lin(np.asarray(rgb[:3], dtype=float))
    return float(0.2126 * r + 0.7152 * g + 0.0722 * b)


def wcag(a, b) -> float:
    hi, lo = sorted([rel_lum(a), rel_lum(b)], reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def cmap_profile(cmap) -> dict:
    """Classify a colormap by its lightness profile, so renamed maps still classify."""
    xs = np.linspace(0, 1, 101)
    L = np.array([oklab(cmap(x))[0] for x in xs])
    d = np.diff(L)
    signs = np.sign(d[np.abs(d) > 0.002])
    turns = int(np.sum(signs[1:] != signs[:-1])) if len(signs) else 0
    ext = int(np.argmax(L)) if L[len(L) // 2] > (L[0] + L[-1]) / 2 else int(np.argmin(L))
    pos = xs[ext]
    mid_chroma = chroma(cmap(pos))
    if turns == 0:
        kind = "sequential"
    elif turns == 1 and 0.3 <= pos <= 0.7 and mid_chroma < 0.1:
        kind = "diverging"  # dark-light-dark (or the reverse) through a near-neutral middle
    else:
        kind = "non-monotonic (rainbow-like)"
    return {"kind": kind, "lightness_turns": turns, "extreme_at": round(float(pos), 2), "chroma_at_extreme": round(mid_chroma, 3),
            "L_range": [round(float(L.min()), 2), round(float(L.max()), 2)]}


# --- rendering helpers --------------------------------------------------------


class _Recorder:
    """Patch RendererAgg.draw_text to learn which Text artists are really drawn."""

    def __init__(self):
        self.drawn: list[Text] = []

    def __enter__(self):
        self._orig = RendererAgg.draw_text
        rec = self

        def draw_text(renderer, gc, x, y, s, prop, angle, ismath=False, mtext=None):
            if mtext is not None and mtext not in rec.drawn:
                rec.drawn.append(mtext)
            return rec._orig(renderer, gc, x, y, s, prop, angle, ismath=ismath, mtext=mtext)

        RendererAgg.draw_text = draw_text
        return self

    def __exit__(self, *exc):
        RendererAgg.draw_text = self._orig


def _mask(fig: Figure, artists) -> np.ndarray:
    w, h = fig.canvas.get_width_height()
    r = RendererAgg(w, h, fig.dpi)
    for a in artists:
        try:
            a.draw(r)
        except Exception:
            pass
    return np.asarray(r.buffer_rgba())[..., 3] > 0


def _is_colorbar(ax) -> bool:
    return hasattr(ax, "_colorbar") or ax.get_label() == "<colorbar>"


def _is_scale_strip(ax) -> bool:
    """A hand-made colour scale: an axes showing a 1-by-N (or N-by-1) monotonic ramp image."""
    for im in ax.get_images():
        a = np.asarray(im.get_array(), dtype=float)
        if a.ndim == 2 and min(a.shape) == 1 and max(a.shape) >= 8:
            d = np.diff(a.ravel())
            if np.all(d >= 0) or np.all(d <= 0):
                return True
    return False


def _data_artists(ax):
    out = []
    for c in ax.get_children():
        if isinstance(c, Line2D) and c.get_visible() and len(np.atleast_1d(c.get_xdata())) > 1:
            out.append(c)
        elif isinstance(c, Patch) and c is not ax.patch and c.get_visible() and c not in ax.spines.values():
            if c.get_label() == "_nolegend_" or True:
                out.append(c)
        elif isinstance(c, (Collection, AxesImage)) and c.get_visible():
            out.append(c)
    return out


# --- the checks -------------------------------------------------------------


DEBUG_TEXTS: str | None = None
CURRENT_FILE = ""
MEDIUM = "doc"  # doc | slide: the size the chart will be shown at decides the text-size verdict


def check_figure(fig: Figure, save_kwargs: dict) -> dict:
    findings: list[Finding] = []
    with _Recorder() as rec:
        fig.canvas.draw()
    full = np.asarray(fig.canvas.buffer_rgba())[..., :3] / 255.0
    H, W = full.shape[:2]
    texts = [t for t in rec.drawn if t.get_text().strip() and t.get_visible()]
    if DEBUG_TEXTS is not None and DEBUG_TEXTS in CURRENT_FILE:
        print("--", CURRENT_FILE)
        for t in texts:
            print("   text:", repr(t.get_text()[:40]), [round(v) for v in t.get_window_extent().bounds])

    # Text masks (glyph pixels), used for overlap, contrast and clipping
    masks = {id(t): _mask(fig, [t]) for t in texts}

    # 1. Overlapping text
    boxes = {id(t): t.get_window_extent() for t in texts}
    overlaps = []
    for a, b in itertools.combinations(texts, 2):
        if not boxes[id(a)].overlaps(boxes[id(b)]):
            continue
        inter = binary_dilation(masks[id(a)], iterations=1) & masks[id(b)]
        n = int(inter.sum())
        if n > 3:
            overlaps.append({"a": a.get_text()[:40], "b": b.get_text()[:40], "pixels": n})
    if overlaps:
        findings.append(Finding("text_overlap", "fail", f"{len(overlaps)} pairs of text overlap", {"pairs": overlaps[:8]}))

    # 2. Text cut off at the figure edge (unless saved with bbox_inches='tight')
    tight = save_kwargs.get("bbox_inches") == "tight" or matplotlib.rcParams.get("savefig.bbox") == "tight"
    cut = [t.get_text()[:40] for t in texts if (bb := boxes[id(t)]).x0 < -1 or bb.y0 < -1 or bb.x1 > W + 1 or bb.y1 > H + 1]
    if cut and not tight:
        findings.append(Finding("text_clipped", "fail", "text runs past the figure edge and is cut off", {"texts": cut[:8]}))

    # 3. Small text at the size the chart will be shown
    fw = fig.get_figwidth()
    sizes = sorted({round(t.get_fontsize(), 1) for t in texts})
    if sizes:
        smallest = sizes[0]
        doc_pt, slide_pt = smallest * DOC_WIDTH_IN / fw, smallest * SLIDE_WIDTH_IN / fw
        ev = {"smallest_pt": smallest, "fig_width_in": round(fw, 2), "doc_pt": round(doc_pt, 1), "slide_pt": round(slide_pt, 1), "all_sizes_pt": sizes}
        if MEDIUM == "doc" and doc_pt < MIN_PT_DOC:
            findings.append(Finding("small_text", "fail", f"smallest text is {doc_pt:.1f} pt when the figure fills a 6.5 in column", ev))
        elif MEDIUM == "slide" and slide_pt < MIN_PT_SLIDE:
            findings.append(Finding("small_text", "fail", f"smallest text is {slide_pt:.1f} pt on a slide (10 in wide)", ev))
        else:
            findings.append(Finding("small_text", "info", "text sizes", ev))

    # 4. Rotated tick labels
    rotated = [t for t in texts if abs(((t.get_rotation() + 90) % 180) - 90) not in (0, 90) or (t.get_rotation() % 180 == 90 and t in _ticklabels(fig, "x"))]
    if rotated:
        findings.append(Finding("rotated_labels", "warn", f"{len(rotated)} rotated labels; horizontal bars or fewer ticks read better", {"examples": [t.get_text()[:30] for t in rotated[:4]]}))

    # 5. Text contrast against what is actually behind it
    low = []
    all_text = np.zeros_like(next(iter(masks.values()))) if masks else None
    for m in masks.values():
        all_text |= m
    for t in texts:
        m = masks[id(t)]
        if m.sum() < 4:
            continue
        ring = binary_dilation(m, iterations=4) & ~binary_dilation(all_text, iterations=1)
        if ring.sum() < 4:
            continue
        bg = np.median(full[ring], axis=0)
        c = wcag(to_rgba(t.get_color()), bg)
        if c < MIN_TEXT_CONTRAST:
            low.append({"text": t.get_text()[:30], "color": to_hex(t.get_color()), "background": to_hex(bg), "ratio": round(c, 2)})
    if low:
        sev = "fail" if any(x["ratio"] < 3 for x in low) else "warn"
        findings.append(Finding("text_contrast", sev, f"{len(low)} text items below {MIN_TEXT_CONTRAST}:1 contrast", {"items": low[:8]}))

    scale_axes = [ax for ax in fig.axes if _is_colorbar(ax) or _is_scale_strip(ax)]
    axes = [ax for ax in fig.axes if ax not in scale_axes]

    # 5b. Text drawn across a line (data lines and reference lines; gridlines excluded).
    # Only line pixels that show in the render count, found by re-rendering without the lines,
    # so a label on an opaque "knockout" box, or one sitting on a bar drawn over the line, passes.
    lines = [l for ax in axes for l in ax.get_lines() if l.get_visible() and l.get_linestyle() not in ("None", "")]
    crossed = []
    if lines:
        for l in lines:
            l.set_visible(False)
        fig.canvas.draw()
        no_lines = np.asarray(fig.canvas.buffer_rgba())[..., :3] / 255.0
        for l in lines:
            l.set_visible(True)
        fig.canvas.draw()
        line_shows = np.abs(full - no_lines).max(axis=-1) > 0.02
        for t in texts:
            k = int((binary_dilation(masks[id(t)], iterations=1) & line_shows).sum())
            if k > 6:
                crossed.append({"text": t.get_text()[:30], "pixels": k})
    if crossed:
        findings.append(Finding("text_on_line", "warn", f"{len(crossed)} text items are drawn across a line", {"items": crossed[:8]}))

    # 5c. Known ordinal labels (weekdays, months) out of calendar order
    cal = [["mon", "tue", "wed", "thu", "fri", "sat", "sun"],
           ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]]
    for ax in axes:
        for which, labs in (("x", ax.get_xticklabels()), ("y", ax.get_yticklabels())):
            keys = [t.get_text().strip().lower()[:3] for t in labs if t.get_text().strip()]
            for seq in cal:
                idx = [seq.index(k) for k in keys if k in seq]
                if len(idx) >= 3 and len(idx) == len(keys):
                    steps = [(b - a) % len(seq) for a, b in zip(idx, idx[1:])]
                    # calendar order in either direction, at any regular step (monthly, quarterly, Jan/Jul)
                    if len(set(steps)) != 1:
                        findings.append(Finding("ordinal_order", "fail", f"{which}-axis {'weekdays' if len(seq) == 7 else 'months'} are out of calendar order", {"labels": keys}))

    # 6. Dual axes
    for a, b in itertools.combinations(axes, 2):
        if np.allclose(a.get_position().bounds, b.get_position().bounds, atol=1e-3):
            if a.get_shared_x_axes().joined(a, b) or a.get_shared_y_axes().joined(a, b):
                findings.append(Finding("dual_axis", "fail", "two value scales share one plot area (twin axes)", {"ylabels": [a.get_ylabel(), b.get_ylabel()]}))

    series_colours: list[tuple] = []
    for ax in axes:
        if ax.name == "3d":
            findings.append(Finding("three_d", "fail", "3-D axes"))
        # 7. Bars: zero baseline, log scale, sort order
        for cont in [c for c in ax.containers if isinstance(c, BarContainer)]:
            vals = np.asarray(getattr(cont, "datavalues", [p.get_height() for p in cont.patches]), dtype=float)
            horiz = getattr(cont, "orientation", None) == "horizontal"
            lo, hi = sorted(ax.get_xlim() if horiz else ax.get_ylim())
            scale = ax.get_xscale() if horiz else ax.get_yscale()
            bases = np.array([p.get_x() if horiz else p.get_y() for p in cont.patches])
            stacked = np.any(np.abs(bases) > 1e-9) and not np.allclose(bases, bases[0])
            if scale == "log":
                findings.append(Finding("bar_log_scale", "warn", "bars on a log scale: bar length has no meaning"))
            elif not stacked and np.all(vals[np.isfinite(vals)] >= 0) and lo > 1e-9:
                findings.append(Finding("bar_baseline", "fail", f"bars start at {lo:g}, not zero, so lengths exaggerate differences", {"axis_min": lo}))
            if len(vals) > 5 and not stacked and len(ax.containers) == 1:
                order = np.argsort([p.get_y() if horiz else p.get_x() for p in cont.patches])
            else:
                order = None
            if order is not None:
                v = vals[order]
                if not (np.all(np.diff(v) >= 0) or np.all(np.diff(v) <= 0)):
                    findings.append(Finding("bar_order", "warn", "bars are not sorted by value (fine only if the categories have a natural order)", {"n_bars": len(v)}))
            for p in cont.patches:
                series_colours.append(to_rgba(p.get_facecolor()))
        # 8. Colour maps
        for art in [c for c in ax.get_children() if isinstance(c, (AxesImage, QuadMesh)) or (isinstance(c, Collection) and c.get_array() is not None)]:
            arr = art.get_array()
            if arr is None:
                continue
            data = np.asarray(arr, dtype=float)
            data = data[np.isfinite(data)]
            if data.size == 0:
                continue
            prof = cmap_profile(art.get_cmap())
            vmin, vmax = art.norm.vmin, art.norm.vmax
            ev = {"cmap": art.get_cmap().name, **prof, "vmin": vmin, "vmax": vmax, "data_min": float(data.min()), "data_max": float(data.max())}
            if prof["kind"].startswith("non-monotonic"):
                findings.append(Finding("colormap_rainbow", "fail", "colour map's lightness goes up and down, so it invents bands and fails for colour-blind readers", ev))
            elif prof["kind"] == "diverging":
                two_signed = data.min() < 0 < data.max()
                if vmin is not None and vmax is not None:
                    mid_value = vmin + prof["extreme_at"] * (vmax - vmin)
                    if two_signed and abs(mid_value) > 0.05 * (vmax - vmin):
                        findings.append(Finding("colormap_not_centred", "fail", f"diverging map's neutral colour sits at {mid_value:.2f}, not zero", ev))
                if not two_signed:
                    findings.append(Finding("colormap_diverging_one_sign", "warn", "diverging map on data with one sign; a sequential map fits", ev))
            elif prof["kind"] == "sequential" and data.min() < 0 < data.max():
                findings.append(Finding("colormap_sequential_two_sign", "warn", "sequential map on data with both signs; zero has no neutral colour", ev))
            if not scale_axes:
                findings.append(Finding("colormap_no_scale", "warn", "colour encodes values but there is no colour scale", ev))
        # 9. Lines: legend vs direct labels, legend order
        err = set()
        for c in ax.containers:
            if isinstance(c, ErrorbarContainer):
                data_line, caps, bars = c.lines
                err |= {id(a) for a in ([data_line] if data_line is not None else []) + list(caps) + list(bars)}
        lines = [l for l in ax.get_lines() if id(l) not in err and len(np.atleast_1d(l.get_xdata())) > 2 and not l.get_label().startswith("_")]
        for l in ax.get_lines():
            if id(l) not in err and len(np.atleast_1d(l.get_xdata())) > 2:
                series_colours.append(to_rgba(l.get_color()))
        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            labels = [t.get_text() for t in leg.get_texts()]
            if lines and len(labels) <= 6:
                findings.append(Finding("legend_for_few_lines", "info", f"legend for {len(labels)} lines; direct labels at line ends read faster", {"labels": labels}))
            if len(lines) >= 2:
                ends = {}
                for l in lines:
                    y = np.asarray(l.get_ydata(), dtype=float)
                    y = y[np.isfinite(y)]
                    if y.size:
                        ends[l.get_label()] = y[-1]
                in_legend = [lab for lab in labels if lab in ends]
                by_end = sorted(in_legend, key=lambda k: -ends[k])
                if len(in_legend) >= 3 and in_legend != by_end:
                    findings.append(Finding("legend_order", "warn", "legend order differs from the order of the lines at the right edge", {"legend": in_legend, "lines_top_to_bottom": by_end}))
            # legend covering data
            lb = leg.get_window_extent()
            data_mask = _mask(fig, _data_artists(ax))
            x0, x1 = max(int(lb.x0), 0), min(int(lb.x1), W)
            y0, y1 = max(int(H - lb.y1), 0), min(int(H - lb.y0), H)
            if x1 > x0 and y1 > y0:
                frac = float(data_mask[y0:y1, x0:x1].mean())
                if frac > 0.02:
                    findings.append(Finding("legend_covers_data", "warn", f"legend box sits on top of data ({frac:.0%} of its area)", {"fraction": round(frac, 3)}))
        # 10. Scatter overplotting
        for col in [c for c in ax.collections if isinstance(c, PathCollection)]:
            n = len(col.get_offsets())
            fc = col.get_facecolors()
            alpha = col.get_alpha() if col.get_alpha() is not None else (float(np.median(fc[:, 3])) if len(fc) else 1.0)
            if n > 300 and alpha > 0.8:
                findings.append(Finding("overplotting", "warn", f"{n} opaque points; use transparency, smaller marks or binning", {"n": n, "alpha": alpha}))
            if col.get_array() is None and len(fc):
                series_colours += [tuple(c) for c in np.unique(np.round(fc, 3), axis=0)]
        # 11. Pies and offset text
        wedges = [p for p in ax.patches if isinstance(p, Wedge)]
        if len(wedges) > 5:
            findings.append(Finding("pie_slices", "warn", f"pie with {len(wedges)} slices; bars compare parts more exactly"))
        for axis in (ax.xaxis, ax.yaxis):
            off = axis.get_offset_text()
            if off.get_visible() and off.get_text().strip():
                findings.append(Finding("offset_text", "warn", f"axis uses an offset or scientific multiplier '{off.get_text()}' that readers miss"))

    # 12. Series colours that collapse for colour-blind readers
    chromatic = []
    for c in series_colours:
        if c[3] < 0.2 or chroma(c) < 0.04:
            continue
        hx = to_hex(c)
        if hx not in [to_hex(x) for x in chromatic]:
            chromatic.append(c)
    if len(chromatic) > MAX_SERIES_COLOURS:
        findings.append(Finding("too_many_colours", "warn", f"{len(chromatic)} distinct series colours"))
    worst = None
    for a, b in itertools.combinations(chromatic, 2):
        d = cvd_de(a, b)
        if worst is None or d < worst[0]:
            worst = (d, to_hex(a), to_hex(b))
    if worst and worst[0] < MIN_CVD_DE:
        findings.append(Finding("cvd_collapse", "warn", f"two series colours differ by only {worst[0]:.1f} for colour-blind readers", {"pair": worst[1:]}))

    # 13. What a reader sees first (for the fresh-reader step, not judged here)
    titles = [t.get_text() for t in texts if t in _titles(fig)]
    findings.append(Finding("titles", "info", "title and axis text", {"titles": titles, "xlabels": [a.get_xlabel() for a in axes], "ylabels": [a.get_ylabel() for a in axes]}))

    w_px, h_px = fig.canvas.get_width_height()
    return {"size_px": [w_px, h_px], "dpi": fig.dpi, "findings": [asdict(f) for f in findings]}


def _ticklabels(fig, which):
    out = []
    for ax in fig.axes:
        out += (ax.get_xticklabels() if which == "x" else ax.get_yticklabels())
    return out


def _titles(fig):
    out = []
    if getattr(fig, "_suptitle", None) is not None:
        out.append(fig._suptitle)
    for ax in fig.axes:
        out += [ax.title, ax._left_title, ax._right_title]
    return out


# --- runner ------------------------------------------------------------------


def run(script: Path, cwd: Path) -> list[dict]:
    reports: list[dict] = []
    orig_savefig = Figure.savefig

    def savefig(self, fname, *args, **kwargs):
        global CURRENT_FILE
        CURRENT_FILE = str(fname)
        try:
            rep = check_figure(self, kwargs)
        except Exception as e:  # a lint crash must not hide the chart
            rep = {"error": repr(e), "findings": []}
        rep["file"] = str(fname)
        reports.append(rep)
        return orig_savefig(self, fname, *args, **kwargs)

    Figure.savefig = savefig
    plt.show = lambda *a, **k: None
    old = Path.cwd()
    os.chdir(cwd)
    sys.argv = [str(script)]
    try:
        runpy.run_path(str(script), run_name="__main__")
    finally:
        os.chdir(old)
        Figure.savefig = orig_savefig
        plt.close("all")
    return reports


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("script", type=Path)
    ap.add_argument("--cwd", type=Path, default=None)
    ap.add_argument("--json", type=Path, default=None)
    ap.add_argument("--medium", choices=["doc", "slide"], default="doc")
    ap.add_argument("--debug-texts", default=None, help="print drawn texts and boxes for figures whose file name contains this")
    args = ap.parse_args()
    script = args.script.resolve()
    global DEBUG_TEXTS, MEDIUM
    DEBUG_TEXTS = args.debug_texts
    MEDIUM = args.medium
    reports = run(script, (args.cwd or script.parent).resolve())
    out = {"script": str(script), "figures": reports}
    if args.json:
        args.json.write_text(json.dumps(out, indent=1, default=str))
    for rep in reports:
        print(f"== {rep.get('file')} {rep.get('size_px')}")
        if "error" in rep:
            print("  lint error:", rep["error"])
        for f in rep["findings"]:
            if f["severity"] != "info" or f["check"] in ("small_text",):
                print(f"  [{f['severity']}] {f['check']}: {f['message']}")


if __name__ == "__main__":
    main()
