"""Tally the two cold readers' rubric grades by arm (experiment 4).

Reads results/grades_{a,b}.json and the blind key, writes results/grades_summary.md.

Run: uv run python summarise_grades.py
"""

import json
from collections import Counter
from pathlib import Path

RES = Path(__file__).parent / "results"
ITEMS = ["form", "title", "labels", "scales", "colour", "legible", "uncertainty", "context", "focus"]
ARMS = {"no_skill": "no skill", "dataviz_skill": "dataviz skill"}

key = json.loads((RES / "critic_key_agents.json").read_text())
tally: dict[str, dict[str, Counter]] = {arm: {i: Counter() for i in ITEMS + ["story"]} for arm in ARMS}
fixes: list[tuple[str, str, str]] = []
for reader in "ab":
    grades = json.loads((RES / f"grades_{reader}.json").read_text())
    for chart, g in grades.items():
        k = key[f"{reader}/{chart.removesuffix('.png')}.png"]
        for item in ITEMS + ["story"]:
            tally[k["arm"]][item][str(g.get(item, "?")).split()[0].lower()] += 1
        fixes.append((k["task"], ARMS[k["arm"]], g.get("fix", "")))


def cell(c: Counter) -> str:
    return " / ".join(str(c.get(v, 0)) for v in ("pass", "partial", "fail")) + (f" ({c['n/a']} n/a)" if c.get("n/a") else "")


lines = [
    "# Cold readers' rubric grades by arm",
    "",
    "Each cell: pass / partial / fail over the arm's 10 charts (n/a counted apart). Story is the readers' own call on their cold takeaway: full / partial / missed / wrong.",
    "",
    "| item | " + " | ".join(ARMS.values()) + " |",
    "|---|---|---|",
]
for item in ITEMS:
    lines.append(f"| {item} | " + " | ".join(cell(tally[a][item]) for a in ARMS) + " |")
lines.append("| story | " + " | ".join(" / ".join(str(tally[a]["story"].get(v, 0)) for v in ("full", "partial", "missed", "wrong")) for a in ARMS) + " |")
lines += ["", "## The one fix each reader named", "", "| task | arm | fix |", "|---|---|---|"]
lines += [f"| {t} | {arm} | {fix} |" for t, arm, fix in sorted(fixes)]
(RES / "grades_summary.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
