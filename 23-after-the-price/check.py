"""Recount both writers from the marked lines. The engine is private, so this checks my adding up, not my marking."""
import json, pathlib
D = json.loads((pathlib.Path(__file__).parent / "results.json").read_text())
C = ("partner", "think", "plan", "booked", "money", "no")
def count(rows):
    n = lambda *k: (sum(r["ok"] for r in rows if r["kind"] in k), sum(r["kind"] in k for r in rows))
    return {"concerns": (n(*C), 96), "money questions": (n("refund_q", "total_q"), 32), "leaving": (n("leaving"), 16), "yes": (n("yes"), 18), "person": (n("person"), 18), "stop": (n("stop"), 19)}, sum(r["off"] for r in rows if r["kind"] != "stop")
for name, rows in (("the exam", D["fresh_exam"]), ("Gemini's lines, same version", D["gemini_same_version"])):
    print(name); want, off = count(rows)
    for k, ((got, of), limit) in want.items(): print(f"  {k}: {got} of {of}, needed {limit}:", "met" if got >= limit else "MISSED")
    print(f"  wrongly off the list: {off} of 220, at most 4:", "met" if off <= 4 else "MISSED")
e, g = count(D["fresh_exam"]), count(D["gemini_same_version"])
assert [v[0][0] for v in e[0].values()] == [78, 27, 7, 14, 20, 20] and e[1] == 0
assert g[0]["concerns"][0] == (106, 120) and g[0]["money questions"][0] == (34, 40) and g[1] == 1
