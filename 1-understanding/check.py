"""Recounts every number on this page from the saved answers. Standard library only."""
from pathlib import Path
import json, random
P = Path(__file__).resolve().parent / "lines"
mean = lambda v: sum(v) / len(v)
for name, total, old, new, low, high in [("exam1", 1193, 564, 785, 15.2, 22.0), ("exam2", 600, 288, 428, 18.7, 28.0)]:
    rows = [json.loads(x) for x in (P / f"{name}.jsonl").read_text().splitlines() if x.strip()]
    a = [int(r["engine_right"]) for r in rows]; b = [int(r["matcher_says"] in (r["meaning"], r.get("also"))) for r in rows]
    g = [100 * (y - x) for x, y in zip(a, b)]; R = random.Random(2026); s = sorted(mean(R.choices(g, k=len(g))) for _ in range(2000))
    print(name, "lines", len(rows), "engine", sum(a), "matcher", sum(b), f"gain {mean(g):.1f} ({s[50]:.1f} to {s[1950]:.1f})")
    assert (len(rows), sum(a), sum(b)) == (total, old, new) and abs(s[50] - low) < .7 and abs(s[1950] - high) < .7
    for k in ("asks_price", "dates_problem"):
        t = [i for i, r in enumerate(rows) if r["meaning"] == k]; print("  ", k, "engine", sum(a[i] for i in t), "matcher", sum(b[i] for i in t), "of", len(t))
