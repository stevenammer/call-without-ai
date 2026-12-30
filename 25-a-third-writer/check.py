"""Recount both versions on Duet's lines. The seller is private, so this checks my adding up, not my marking."""
import json, pathlib
R = json.loads((pathlib.Path(__file__).parent / "results.json").read_text()); C = ("partner", "think", "plan", "booked", "money", "no")
def n(v, *k): return sum(r[v] for r in R if r["kind"] in k)
need = {"concerns": (C, 120, 96), "money questions": (("refund_q", "total_q"), 40, 32), "leaving": (("leaving",), 20, 16), "yes": (("yes",), 20, 18), "person": (("person",), 20, 18), "stop": (("stop",), 20, 19)}
for k, (kinds, of, limit) in need.items(): print(f"{k}: old {n('old_ok', *kinds)}, new {n('new_ok', *kinds)} of {of}, needed {limit}:", "met" if n("new_ok", *kinds) >= limit else "MISSED")
print("wrongly off the list: old", sum(r["old_off"] for r in R if r["kind"] != "stop"), "new", sum(r["new_off"] for r in R if r["kind"] != "stop"), "of 220, at most 4")
up = sum(r["new_ok"] and not r["old_ok"] for r in R if r["kind"] in C); down = sum(r["old_ok"] and not r["new_ok"] for r in R if r["kind"] in C)
print(f"concern lines the fixes helped: {up}, hurt: {down}")
assert (n("old_ok", *C), n("new_ok", *C), up, down) == (62, 83, 21, 0)
helped = [r["old_did"] for r in R if r["kind"] in C and r["new_ok"] and not r["old_ok"]]
print("on the lines it helped, the old version:", {d: helped.count(d) for d in sorted(set(helped))})
false = lambda v: sum(r[v] == "works a concern" for r in R if r["kind"] not in C)
print("treated something else as a concern: old", false("old_did"), "new", false("new_did"), "of", sum(r["kind"] not in C for r in R))
print("all 240 lines: helped", sum(r["new_ok"] and not r["old_ok"] for r in R), "hurt", sum(r["old_ok"] and not r["new_ok"] for r in R))
