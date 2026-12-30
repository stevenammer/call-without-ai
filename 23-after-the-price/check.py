"""Recount the fresh exam from the marked lines. The engine is private, so this checks my adding up, not my marking."""
import json, pathlib
rows = json.loads((pathlib.Path(__file__).parent / "results.json").read_text())["fresh_exam"]
def n(*k): return sum(r["ok"] for r in rows if r["kind"] in k), sum(r["kind"] in k for r in rows)
C = ("partner", "think", "plan", "booked", "money", "no")
want = {"concerns": (n(*C), 96), "money questions": (n("refund_q", "total_q"), 32), "leaving": (n("leaving"), 16), "yes": (n("yes"), 18), "person": (n("person"), 18), "stop": (n("stop"), 19)}
for k, ((got, of), limit) in want.items(): print(f"{k}: {got} of {of}, needed {limit}:", "met" if got >= limit else "MISSED")
assert (n(*C), n("refund_q", "total_q"), n("leaving"), n("yes"), n("person"), n("stop")) == ((78, 120), (27, 40), (7, 20), (14, 20), (20, 20), (20, 20))
