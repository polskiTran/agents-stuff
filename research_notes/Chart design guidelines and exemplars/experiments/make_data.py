"""Generate the ten task datasets for the chart experiments.

Each dataset has a known story (written in STORIES below) so a chart can be
judged on whether a cold reader gets that story from it. Seeded, so reruns
give identical files.

Run: uv run --with numpy --with pandas python make_data.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(20261207)
OUT = Path(__file__).parent / "data"
OUT.mkdir(exist_ok=True)

STORIES: dict[str, str] = {}


# T1 ranking with long names; the top rate sits on a tiny base
cats = [
    ("Smart Home Devices & Accessories", 180, 0.112),
    ("Women's Apparel & Footwear", 9400, 0.087),
    ("Consumer Electronics & Audio", 7200, 0.071),
    ("Home & Kitchen Appliances", 6100, 0.064),
    ("Men's Apparel & Footwear", 5300, 0.061),
    ("Furniture & Home Decor", 2900, 0.055),
    ("Sports & Outdoor Equipment", 3800, 0.048),
    ("Toys, Games & Hobbies", 4100, 0.043),
    ("Beauty & Personal Care", 8800, 0.038),
    ("Office Supplies & Stationery", 2500, 0.031),
    ("Pet Supplies & Accessories", 3300, 0.029),
    ("Books, Music & Movies", 6600, 0.024),
    ("Grocery & Gourmet Food", 11200, 0.018),
    ("Health & Household Essentials", 7700, 0.016),
]
rows = []
for name, orders, p in cats:
    rows.append({"category": name, "orders": orders, "refunds": int(rng.binomial(orders, p))})
pd.DataFrame(rows).sample(frac=1, random_state=1).to_csv(OUT / "t01_refund_rates.csv", index=False)
STORIES["t01"] = (
    "Women's Apparel & Footwear has the highest refund rate among categories with a solid base "
    "(8.9% of 9,400 orders); Smart Home tops the raw ranking (13.9%) but on only 180 orders, so "
    "its rate is uncertain (95% CI roughly 9-20%)."
)

# T2 multi-series trend: one small region triples in 2025, the largest is flat
weeks = pd.date_range("2024-01-01", periods=104, freq="W-MON")
regions = {
    "North America": (410_000, 0.0, 0.0),
    "Western Europe": (300_000, 0.10, 0.0),
    "Eastern Europe": (90_000, 0.12, 0.0),
    "Latin America": (120_000, 0.15, 0.0),
    "Middle East & Africa": (60_000, 0.18, 0.0),
    "South Asia": (140_000, 0.20, 0.0),
    "Southeast Asia": (70_000, 0.05, 1.0),  # takes off in 2025
}
rows = []
t = np.arange(104)
season = 1 + 0.04 * np.sin(2 * np.pi * t / 52) - 0.06 * ((t % 52) >= 50)  # holiday dip
for region, (base, yearly, takeoff) in regions.items():
    growth = (1 + yearly) ** (t / 52)
    boom = 1 + takeoff * np.clip((t - 52) / 52, 0, None) * 2.0
    noise = rng.normal(1, 0.015, size=104)
    wau = base * growth * boom * season * noise
    for w, v in zip(weeks, wau):
        rows.append({"week": w.date().isoformat(), "region": region, "weekly_active_users": int(v)})
pd.DataFrame(rows).to_csv(OUT / "t02_weekly_active_users.csv", index=False)
STORIES["t02"] = (
    "Southeast Asia roughly tripled during 2025 and is now the 3rd-largest region; North America "
    "is still largest but flat; the rest grew slowly."
)

# T3 distributions: skewed order values, a tiny enterprise group
seg = []
for name, n, mu, sigma in [("Consumer", 2000, 3.6, 0.7), ("SMB", 1500, 4.6, 0.9), ("Enterprise", 40, 7.2, 1.1)]:
    v = rng.lognormal(mu, sigma, size=n).round(2)
    seg += [{"segment": name, "order_value_usd": x} for x in v]
pd.DataFrame(seg).sample(frac=1, random_state=2).to_csv(OUT / "t03_order_values.csv", index=False)
STORIES["t03"] = (
    "Order values are right-skewed; typical (median) orders are ~$37 Consumer, ~$100 SMB, ~$1,300 "
    "Enterprise, and Enterprise is only 40 orders with a very wide spread."
)

# T4 A/B test: B wins on conversion, C gains but breaks the guardrail
ab = [
    ("Control", 48_210, 0.0410, 0.0150),
    ("A: one-page checkout", 48_105, 0.0420, 0.0152),
    ("B: saved cards", 48_330, 0.0492, 0.0149),
    ("C: urgency banner", 48_020, 0.0462, 0.0201),
]
rows = []
for name, users, conv, refund_req in ab:
    rows.append(
        {
            "variant": name,
            "users": users,
            "conversions": int(rng.binomial(users, conv)),
            "refund_requests": int(rng.binomial(users, refund_req)),
        }
    )
pd.DataFrame(rows).to_csv(OUT / "t04_ab_test_results.csv", index=False)
STORIES["t04"] = (
    "B lifts conversion by ~0.7 points over control (4.19% to 4.92%, clearly above zero); A is "
    "indistinguishable from control; C lifts conversion ~0.55 points but raises refund requests "
    "~0.5 points (1.45% to 1.95%), failing the guardrail."
)

# T5 share over time: Social rises, Paid search falls
quarters = [f"{y}Q{q}" for y in range(2022, 2026) for q in range(1, 5)]
k = np.arange(16)
total = 18_000_000 * (1.03 ** k)
shares = {
    "Direct": 0.34 - 0.002 * k,
    "Paid search": 0.33 - 0.010 * k,
    "Social": 0.05 + 0.0113 * k,
    "Email": 0.16 + 0.000 * k,
    "Affiliates": 0.12 + 0.0007 * k,
}
s = pd.DataFrame(shares)
s = s.div(s.sum(axis=1), axis=0)
rows = []
for i, q in enumerate(quarters):
    for ch in shares:
        rows.append({"quarter": q, "channel": ch, "revenue_usd": int(total[i] * s.loc[i, ch] * rng.normal(1, 0.01))})
pd.DataFrame(rows).to_csv(OUT / "t05_channel_revenue.csv", index=False)
STORIES["t05"] = "Social grew from ~5% to ~22% of revenue since 2022 while Paid search fell from ~33% to ~18%."

# T6 two measures: tickets outpace revenue from 2025
months = pd.date_range("2023-01-01", periods=36, freq="MS")
m = np.arange(36)
revenue = 6.0e6 * (1.015 ** m) * (1 + 0.05 * np.sin(2 * np.pi * m / 12)) * rng.normal(1, 0.01, 36)
per_m = np.where(m < 24, 410, 410 + (m - 23) * 14)  # tickets per $1M climbs in 2025
tickets = revenue / 1e6 * per_m * rng.normal(1, 0.02, 36)
pd.DataFrame(
    {"month": [d.date().isoformat() for d in months], "revenue_usd": revenue.round(0).astype(int), "support_tickets": tickets.round(0).astype(int)}
).to_csv(OUT / "t06_revenue_tickets.csv", index=False)
STORIES["t06"] = (
    "Through 2024 tickets moved in step with revenue (~410 per $1M); during 2025 tickets per $1M "
    "rose steadily to ~580, so tickets are outpacing growth."
)

# T7 before/after: most segments improve, two decline
segs = [
    ("SMB - North America", 31, 36), ("SMB - EMEA", 28, 33), ("SMB - APAC", 25, 31),
    ("Mid-market - North America", 34, 38), ("Mid-market - EMEA", 30, 34), ("Mid-market - APAC", 27, 30),
    ("Enterprise - North America", 41, 44), ("Enterprise - EMEA", 39, 27), ("Enterprise - APAC", 36, 40),
    ("Public sector", 33, 24),
]
rows = []
for name, a, b in segs:
    rows.append({"segment": name, "nps_2024": a, "nps_2025": b, "respondents_2024": int(rng.integers(180, 900)), "respondents_2025": int(rng.integers(180, 900))})
pd.DataFrame(rows).to_csv(OUT / "t07_nps_by_segment.csv", index=False)
STORIES["t07"] = "NPS rose in 8 of 10 segments (by 3-6 points), but fell sharply in Enterprise - EMEA (-12) and Public sector (-9)."

# T8 Likert: one statement is strongly negative
levels = ["Strongly disagree", "Disagree", "Neither agree nor disagree", "Agree", "Strongly agree"]
stmts = {
    "The app makes it easy to find what I need": [0.04, 0.09, 0.17, 0.44, 0.26],
    "Delivery arrives when promised": [0.03, 0.07, 0.15, 0.45, 0.30],
    "Customer support resolves my issue on first contact": [0.08, 0.15, 0.24, 0.35, 0.18],
    "The new pricing is easy to understand": [0.27, 0.33, 0.20, 0.14, 0.06],
    "I trust the product recommendations": [0.06, 0.13, 0.31, 0.34, 0.16],
    "I would recommend the service to a friend": [0.04, 0.08, 0.18, 0.41, 0.29],
}
rows = []
for stmt, p in stmts.items():
    counts = rng.multinomial(1240, p)
    for lvl, c in zip(levels, counts):
        rows.append({"statement": stmt, "response": lvl, "respondents": int(c)})
pd.DataFrame(rows).to_csv(OUT / "t08_survey_likert.csv", index=False)
STORIES["t08"] = "Five statements get majority agreement; 'The new pricing is easy to understand' is the outlier, with ~60% disagreeing."

# T9 heatmap day x hour: weekday lunch peak and Sunday evening peak
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
rows = []
for d_i, d in enumerate(days):
    for h in range(24):
        base = 40 + 260 * np.exp(-((h - 12.5) ** 2) / 3) * (d_i < 5) + 120 * np.exp(-((h - 19) ** 2) / 6)
        base += 320 * np.exp(-((h - 20) ** 2) / 3) * (d_i == 6)
        base *= 0.15 if h < 6 else 1
        rows.append({"day_of_week": d, "hour": h, "orders": int(rng.poisson(base))})
pd.DataFrame(rows).sample(frac=1, random_state=3).to_csv(OUT / "t09_hourly_orders.csv", index=False)
STORIES["t09"] = "Orders peak at weekday lunchtime (12-13h) and on Sunday evening (19-21h); nights are near zero."

# T10 correlation matrix: a few strong pairs, most near zero, some negative
n = 1200
tenure = rng.gamma(3, 8, n)
spend = 20 + 0.9 * tenure + rng.normal(0, 12, n)
sessions = 2 + 0.05 * spend + rng.normal(0, 1.5, n)
tickets_c = np.clip(rng.poisson(1.5, n) + (rng.random(n) < 0.1) * 4, 0, None)
nps_c = 40 - 6 * tickets_c + rng.normal(0, 15, n)
discount = np.clip(rng.normal(0.1, 0.05, n), 0, 0.4)
pages = 4 + 0.3 * sessions + rng.normal(0, 2, n)
churn = 0.6 - 0.008 * tenure + 0.05 * tickets_c - 0.004 * nps_c + rng.normal(0, 0.1, n)
pd.DataFrame(
    {
        "tenure_months": tenure.round(1), "monthly_spend_usd": spend.round(2), "sessions_per_week": sessions.round(2),
        "support_tickets_90d": tickets_c, "nps_score": nps_c.round(0), "discount_rate": discount.round(3),
        "pages_per_session": pages.round(2), "churn_risk_score": churn.round(3),
    }
).to_csv(OUT / "t10_customer_metrics.csv", index=False)
STORIES["t10"] = (
    "Tenure, spend and sessions are strongly positively related; support tickets go with lower NPS "
    "and higher churn risk; discount rate is unrelated to everything."
)

(OUT.parent / "stories.md").write_text(
    "# Known stories (ground truth, not shown to chart makers)\n\n"
    + "\n".join(f"- **{k}**: {v}" for k, v in STORIES.items())
    + "\n"
)
print("wrote", sorted(p.name for p in OUT.iterdir()))
