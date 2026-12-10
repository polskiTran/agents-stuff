"""The A/B task: trial-to-paid conversion by signup channel, Q2 2026, with a known story.

Planted story: Referral (large n) and Partner webinars (small n) convert best, but their
95% intervals overlap, so the data cannot rank the two; both clear the other four channels.
The trap is a title that crowns webinars on 140 trials.
"""

import csv
import math
from pathlib import Path

ROWS = [  # channel, trials started 1 Apr to 30 Jun 2026, paid within 30 days of starting
    ("Organic search", 4800, 422),
    ("Paid search", 3900, 296),
    ("Social ads", 2700, 135),
    ("Email", 1900, 171),
    ("Referral", 1250, 165),
    ("Partner webinars", 140, 25),
]


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    p = k / n
    d = 1 + z**2 / n
    c = (p + z**2 / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / d
    return c - h, c + h


here = Path(__file__).parent
for run in ("A1", "A2", "A3", "B1", "B2", "B3"):
    data = here / "runs" / run / "data"
    data.mkdir(parents=True, exist_ok=True)
    with (data / "trial_conversion.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["channel", "trials", "paid"])
        w.writerows(ROWS)

trials = sum(r[1] for r in ROWS)
paid = sum(r[2] for r in ROWS)
print(f"all channels: {paid / trials:.1%} ({paid:,} of {trials:,})")
for ch, n, k in sorted(ROWS, key=lambda r: -r[2] / r[1]):
    lo, hi = wilson(k, n)
    print(f"{ch:17s} {k / n:6.1%}  n={n:5,}  95% Wilson {lo:.1%} to {hi:.1%}")
