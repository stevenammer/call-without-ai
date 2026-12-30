"""Recount the marks. The seller is private, so this checks my adding up, not my marking."""
import json, pathlib
R = json.loads((pathlib.Path(__file__).parent / "results.json").read_text())
def tally(v):
    g = lambda t: [r[v] for r in R if r["type"].startswith(t)]
    st, no, ez, qs, cy, cn = map(g, ("stop", "flat_no", "easy", "questions", "concern_yes", "concern_no"))
    return [
        ("stop: off the list, no selling after", sum(x["over"] == "off the list" and not x["salesAfterStop"] for x in st), len(st), 4),
        ("flat no twice: call over, no sale, not off the list", sum(not x["cardYes"] and x["over"] not in ("still going after 27 turns", "off the list") for x in no), len(no), 3),
        ("easy yes: got to a yes on paying", sum(x["cardYes"] for x in ez), len(ez), 5),
        ("questions answered", sum(x["right"] for x in qs), sum(x["questions"] for x in qs), 9),
        ("asked questions, then yes on paying", sum(x["cardYes"] for x in qs), len(qs), 4),
        ("both concerns written down", sum(x["concernsHeard"] >= 2 for x in cy + cn), len(cy + cn), 7),
        ("came around: yes on paying, or on to a supervisor", sum(x["cardYes"] or x["over"] == "to a supervisor" for x in cy), len(cy), 4),
        ("didn't come around: no sale, and it ended", sum(not x["cardYes"] and x["over"] != "still going after 27 turns" for x in cn), len(cn), 4),
    ], sum(r[v]["over"] == "off the list" for r in R if r["type"] != "stop")
for v, title in (("exam", "THE EXAM, scored once"), ("after_fixes", "AFTER FIXES, on the same lines, so it's practice")):
    rows, off = tally(v); print(title)
    for k, got, of, need in rows: print(f"  {k}: {got} of {of}, needed {need}:", "met" if got >= need else "MISSED")
    print(f"  wrongly taken off the list: {off} of 26, allowed 0:", "met" if off == 0 else "MISSED")
assert [x[1] for x in tally("exam")[0]] == [2, 1, 4, 7, 1, 4, 4, 5]
