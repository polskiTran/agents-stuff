"""Build the two blind cold-read sets for experiment 4.

Twenty agent-made charts (ten tasks x two arms) are split between two readers so
that each reader sees every dataset exactly once (a second chart of the same data
is never read with the first in mind) and five charts from each arm. Charts are
renamed and shuffled; the key that maps names back to arm and task goes to
results/, away from the readers.

Run: uv run python make_review_sets.py OUT_DIR
"""

import json
import random
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).parent
ARMS = ("no_skill", "dataviz_skill")
TASKS = [f"t{i:02d}" for i in range(1, 11)]

rng = random.Random(20261208)
a_gets_no_skill = set(rng.sample(TASKS, 5))
sets: dict[str, list[tuple[str, str]]] = {"a": [], "b": []}
for t in TASKS:
    first, second = ARMS if t in a_gets_no_skill else ARMS[::-1]
    sets["a"].append((first, t))
    sets["b"].append((second, t))

out = Path(sys.argv[1])
key: dict[str, dict[str, str]] = {}
for reader, items in sets.items():
    rng.shuffle(items)
    d = out / f"review-2{reader}"
    d.mkdir(parents=True, exist_ok=True)
    for i, (arm, t) in enumerate(items, 1):
        name = f"chart-{i:02d}.png"
        shutil.copy(HERE / "agent_charts" / arm / "out" / f"{t}.png", d / name)
        key[f"{reader}/{name}"] = {"arm": arm, "task": t}

(HERE / "results" / "critic_key_agents.json").write_text(json.dumps(key, indent=1) + "\n")
print(f"wrote {len(key)} charts to {out}/review-2a and review-2b; key in results/critic_key_agents.json")
