"""Copy each run's final chart to a neutral random label for the blind readers.

Writes ab_eval/<label>.png and ab_setup/key.json ({label: run}); prints only the labels,
so the arm behind each label stays hidden until the takeaways are judged.
"""

import json
import random
import shutil
from pathlib import Path

S = Path(__file__).resolve().parent.parent
runs = ["A1", "A2", "A3", "B1", "B2", "B3"]
labels = random.SystemRandom().sample(["K", "M", "P", "R", "T", "W"], k=len(runs))
out = S / "ab_eval"
out.mkdir(exist_ok=True)
key = {}
for run, label in zip(runs, labels, strict=True):
    shutil.copy(S / "ab" / "runs" / run / "chart.png", out / f"chart-{label}.png")
    key[f"chart-{label}"] = run
(S / "ab_setup" / "key.json").write_text(json.dumps(key, indent=1))
print(sorted(key))
