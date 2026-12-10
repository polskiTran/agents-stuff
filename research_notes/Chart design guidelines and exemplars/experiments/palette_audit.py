"""Audit the categorical palettes and colormaps that chart tools hand an agent by default.

For each categorical palette, take its first k colours (k = 2..8, the order a tool
assigns them) and measure, over all pairs:
  - nv:    smallest colour difference for normal vision (OKLab distance x100)
  - cvd:   smallest difference after protan or deutan simulation
           (Machado, Oliveira & Fernandes 2009, severity 1.0, linear RGB)
  - tri:   the same under tritan simulation
  - dL:    smallest lightness difference (OKLab L x100), a proxy for grayscale
           print and washed-out projectors
  - de00:  smallest CIEDE2000 difference, for comparison with CIELAB-based thresholds
  - <3:1:  how many colours fall below WCAG 1.4.11's 3:1 against white
For each sequential or diverging colormap, sample 64 steps and measure lightness
monotonicity and how even the perceptual steps are.

Run: uv run --with matplotlib --with seaborn --with plotly --with colour-science \
         --with tol-colors python palette_audit.py
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import matplotlib as mpl
import numpy as np
import plotly.colors as pc
import seaborn as sns
from matplotlib.colors import to_hex

import colour

OUT = Path(__file__).parent / "results"
OUT.mkdir(exist_ok=True)

# Machado et al. (2009), severity 1.0, applied in linear RGB (same matrices as the
# bundled dataviz validator, so the numbers are comparable with its thresholds).
MACHADO = {
    "protan": np.array([[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]]),
    "deutan": np.array([[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]]),
    "tritan": np.array([[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]]),
}


def norm_hex(c: str) -> str:
    """Accept '#rrggbb' or plotly's 'rgb(r, g, b)'."""
    c = c.strip()
    if c.startswith("rgb"):
        r, g, b = (int(float(v)) for v in c[c.index("(") + 1 : c.index(")")].split(","))
        return f"#{r:02x}{g:02x}{b:02x}"
    return c.lower()


def hex2srgb(h: str) -> np.ndarray:
    h = norm_hex(h).lstrip("#")
    return np.array([int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)])


def s2lin(c: np.ndarray) -> np.ndarray:
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def lin2s(c: np.ndarray) -> np.ndarray:
    c = np.clip(c, 0, 1)
    return np.where(c <= 0.0031308, 12.92 * c, 1.055 * c ** (1 / 2.4) - 0.055)


def lin2oklab(rgb: np.ndarray) -> np.ndarray:
    m1 = np.array([[0.4122214708, 0.5363325363, 0.0514459929], [0.2119034982, 0.6806995451, 0.1073969566], [0.0883024619, 0.2817188376, 0.6299787005]])
    m2 = np.array([[0.2104542553, 0.7936177850, -0.0040720468], [1.9779984951, -2.4285922050, 0.4505937099], [0.0259040371, 0.7827717662, -0.8086757660]])
    return m2 @ np.cbrt(m1 @ rgb)


def oklab(h: str, kind: str | None = None) -> np.ndarray:
    lin = s2lin(hex2srgb(h))
    if kind:
        lin = np.clip(MACHADO[kind] @ lin, 0, 1)
    return lin2oklab(lin)


def cielab(h: str) -> np.ndarray:
    return colour.XYZ_to_Lab(colour.sRGB_to_XYZ(hex2srgb(h)))


def luminance(h: str) -> float:
    r, g, b = s2lin(hex2srgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(h1: str, h2: str) -> float:
    a, b = sorted([luminance(h1), luminance(h2)], reverse=True)
    return (a + 0.05) / (b + 0.05)


def luv_hcl_to_hex(h: float, c: float = 100, l: float = 65) -> str:
    """ggplot2's hue_pal(): polar CIELUV (HCL) to sRGB, D65 white."""
    u, v = c * math.cos(math.radians(h)), c * math.sin(math.radians(h))
    xn, yn, zn = 0.95047, 1.0, 1.08883
    un, vn = 4 * xn / (xn + 15 * yn + 3 * zn), 9 * yn / (xn + 15 * yn + 3 * zn)
    y = ((l + 16) / 116) ** 3 if l > 8 else l / 903.3
    up, vp = u / (13 * l) + un, v / (13 * l) + vn
    x = y * 9 * up / (4 * vp)
    z = y * (12 - 3 * up - 20 * vp) / (4 * vp)
    lin = np.array([[3.2404542, -1.5371385, -0.4985314], [-0.9692660, 1.8760108, 0.0415560], [0.0556434, -0.2040259, 1.0572252]]) @ np.array([x, y, z])
    return to_hex(lin2s(lin))


def ggplot_hue(n: int) -> list[str]:
    return [luv_hcl_to_hex(15 + i * 360 / n) for i in range(n)]


def load_tol() -> dict[str, list[str]]:
    try:
        import tol_colors as tc

        return {
            "Paul Tol bright": list(tc.colorsets["bright"])[:7],
            "Paul Tol muted": list(tc.colorsets["muted"])[:9],
            "Paul Tol vibrant": list(tc.colorsets["vibrant"])[:7],
        }
    except Exception as e:  # package layout differs across versions
        print("tol-colors unavailable:", e)
        return {}


PALETTES: dict[str, dict] = {
    # what the tool assigns by default
    "matplotlib default (tab10)": {"colors": [to_hex(c) for c in mpl.colormaps["tab10"].colors], "default_in": "matplotlib, pandas .plot, D3 category10"},
    "seaborn default (deep)": {"colors": sns.color_palette("deep").as_hex(), "default_in": "seaborn"},
    "Plotly default": {"colors": pc.qualitative.Plotly, "default_in": "plotly"},
    "Vega/Altair default (tableau10)": {"colors": pc.qualitative.T10, "default_in": "Vega-Lite, Altair"},
    "Google Charts default (G10)": {"colors": pc.qualitative.G10, "default_in": "Google Charts / Sheets-era"},
    "ggplot2 default hue (n=8)": {"colors": None, "default_in": "ggplot2 (recomputed for each n)"},
    "Observable10": {"colors": ["#4269d0", "#efb118", "#ff725c", "#6cc5b0", "#3ca951", "#ff8ab7", "#a463f2", "#97bbf5", "#9c6b4e", "#9498a0"], "default_in": "Observable Plot (hex from D3 schemeObservable10 docs)"},
    # palettes offered as colour-blind safe or designer-made
    "seaborn colorblind": {"colors": sns.color_palette("colorblind").as_hex(), "default_in": "-"},
    "Okabe-Ito (no black)": {"colors": ["#E69F00", "#56B4E9", "#009E73", "#F0E442", "#0072B2", "#D55E00", "#CC79A7"], "default_in": "-"},
    "ColorBrewer Set2": {"colors": [to_hex(c) for c in mpl.colormaps["Set2"].colors], "default_in": "-"},
    "ColorBrewer Dark2": {"colors": [to_hex(c) for c in mpl.colormaps["Dark2"].colors], "default_in": "-"},
    "ColorBrewer Set1": {"colors": [to_hex(c) for c in mpl.colormaps["Set1"].colors], "default_in": "-"},
    "Plotly Safe": {"colors": pc.qualitative.Safe, "default_in": "-"},
    "bundled dataviz skill (light)": {"colors": ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"], "default_in": "-"},
}
for name, cols in load_tol().items():
    PALETTES[name] = {"colors": cols, "default_in": "-"}
for spec in PALETTES.values():
    if spec["colors"] is not None:
        spec["colors"] = [norm_hex(c) for c in spec["colors"]]


def min_over_pairs(cols: list[str], fn) -> tuple[float, tuple[str, str]]:
    best = (math.inf, ("", ""))
    for a, b in itertools.combinations(cols, 2):
        v = fn(a, b)
        if v < best[0]:
            best = (v, (a, b))
    return best


def de_ok(kind: str | None):
    return lambda a, b: 100 * float(np.linalg.norm(oklab(a, kind) - oklab(b, kind)))


def de_cvd(a: str, b: str) -> float:
    return min(de_ok("protan")(a, b), de_ok("deutan")(a, b))


def d_light(a: str, b: str) -> float:
    return 100 * abs(float(oklab(a)[0] - oklab(b)[0]))


def de00(a: str, b: str) -> float:
    return float(colour.delta_E(cielab(a), cielab(b), method="CIE 2000"))


def audit(cols: list[str]) -> dict:
    nv, nv_pair = min_over_pairs(cols, de_ok(None))
    cvd, cvd_pair = min_over_pairs(cols, de_cvd)
    tri, _ = min_over_pairs(cols, de_ok("tritan"))
    dl, dl_pair = min_over_pairs(cols, d_light)
    d00, _ = min_over_pairs(cols, de00)
    low = [c for c in cols if contrast(c, "#ffffff") < 3]
    return {
        "nv": round(nv, 1), "nv_pair": nv_pair, "cvd": round(cvd, 1), "cvd_pair": cvd_pair,
        "tri": round(tri, 1), "dL": round(dl, 1), "dL_pair": dl_pair, "de00": round(d00, 1), "low_contrast": len(low),
    }


rows = []
for name, spec in PALETTES.items():
    for k in range(2, 9):
        cols = ggplot_hue(k) if spec["colors"] is None else spec["colors"][:k]
        if len(cols) < k:
            break
        rows.append({"palette": name, "k": k, "colors": cols, **audit(cols)})


def safe_k(name: str, nv_floor: float, cvd_floor: float) -> int:
    ks = [r["k"] for r in rows if r["palette"] == name and r["nv"] >= nv_floor and r["cvd"] >= cvd_floor]
    # largest k such that every smaller k also passes
    good = 1
    for k in range(2, 9):
        if k in ks:
            good = k
        else:
            break
    return good


# Sequential and diverging colormaps from matplotlib
CMAPS = ["viridis", "cividis", "magma", "Blues", "YlOrRd", "Greys", "jet", "rainbow", "turbo", "hsv", "coolwarm", "RdBu_r", "seismic", "Spectral_r", "bwr"]
cmap_rows = []
for cm in CMAPS:
    cmap = mpl.colormaps[cm]
    hexes = [to_hex(cmap(x)) for x in np.linspace(0, 1, 64)]
    L = np.array([oklab(h)[0] for h in hexes]) * 100
    dLs = np.diff(L)
    steps = np.array([de_ok(None)(a, b) for a, b in zip(hexes, hexes[1:])])
    steps_deut = np.array([de_ok("deutan")(a, b) for a, b in zip(hexes, hexes[1:])])
    turns = int(np.sum(np.diff(np.sign(dLs[np.abs(dLs) > 0.05])) != 0))
    cmap_rows.append({
        "cmap": cm,
        "L_start": round(float(L[0]), 1), "L_mid": round(float(L[32]), 1), "L_end": round(float(L[-1]), 1),
        "L_min": round(float(L.min()), 1), "L_max": round(float(L.max()), 1),
        "lightness_turns": turns,
        "step_cv": round(float(steps.std() / steps.mean()), 2),
        "smallest_step_deutan_vs_mean": round(float(steps_deut.min() / steps_deut.mean()), 2),
    })

(OUT / "palette_audit.json").write_text(json.dumps({"palettes": rows, "cmaps": cmap_rows}, indent=1))

# Markdown summary
lines = ["# Palette audit", "", "Smallest pairwise difference among the first k colours a tool assigns (all pairs). OKLab x100; CVD = worse of protan and deutan (Machado 2009, severity 1).", ""]
lines += ["| palette | default in | k | normal | CVD | tritan | lightness | CIEDE2000 | below 3:1 on white | worst CVD pair |", "|---|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    if r["k"] in (3, 4, 5, 6, 8):
        lines.append(f"| {r['palette']} | {PALETTES[r['palette']]['default_in']} | {r['k']} | {r['nv']} | {r['cvd']} | {r['tri']} | {r['dL']} | {r['de00']} | {r['low_contrast']} | {r['cvd_pair'][0]} vs {r['cvd_pair'][1]} |")
lines += ["", "## Largest series count that stays distinct (all pairs)", "", "| palette | nv>=15 & cvd>=8 | nv>=10 & cvd>=6 | lightness spread >=10 for all pairs |", "|---|---|---|---|"]
for name in PALETTES:
    dl_k = max([r["k"] for r in rows if r["palette"] == name and r["dL"] >= 10] or [1])
    lines.append(f"| {name} | {safe_k(name, 15, 8)} | {safe_k(name, 10, 6)} | {dl_k} |")
lines += ["", "## Colormaps (64 samples)", "", "| colormap | L start | L mid | L end | L min | L max | lightness turns | step unevenness (CV) | smallest deutan step / mean |", "|---|---|---|---|---|---|---|---|---|"]
for c in cmap_rows:
    lines.append(f"| {c['cmap']} | {c['L_start']} | {c['L_mid']} | {c['L_end']} | {c['L_min']} | {c['L_max']} | {c['lightness_turns']} | {c['step_cv']} | {c['smallest_step_deutan_vs_mean']} |")
(OUT / "palette_audit.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
