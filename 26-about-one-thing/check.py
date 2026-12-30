"""Recount the marks. The app's code isn't here, so this checks my adding up, not the replies."""
import json, pathlib
R = json.loads((pathlib.Path(__file__).parent / "results.json").read_text()); seen = {}
for w in ("cohere", "qwen"):
    for keep in (True, False):
        S = [r for r in R if r["writer"] == w and (r["key_agreed"] or not keep)]
        print(w, "questions both AIs agreed on" if keep else "every question, bad answer keys included", len(S))
        for v in ("before", "after"):
            e = [r[v] for r in S if r["answer"] is None]; h = [r[v] for r in S if r["answer"] is not None]
            false = e.count("claimed, not there"); good = len(e) - false + sum(x.endswith("right") for x in h); plain = h.count("claimed, right")
            print(f"  {v}: claimed an answer that isn't there {false} of {len(e)} | right line or no false claim {good} of {len(S)} | right answers said plainly {plain} of {len(h)}")
            seen[w, keep, v] = (false, good, plain)
assert seen["cohere", True, "after"] == (5, 57, 19) and seen["qwen", True, "after"] == (5, 36, 14)
M = json.loads((pathlib.Path(__file__).parent / "results-muse.json").read_text()); print("muse, scored later the same day", len(M))
for v in ("before", "after"):
    e = [r[v] for r in M if r["answer"] is None]; h = [r[v] for r in M if r["answer"] is not None]; false = e.count("claimed, not there")
    print(f"  {v}: claimed an answer that isn't there {false} of {len(e)} | right line or no false claim {len(e) - false + sum(x.endswith('right') for x in h)} of {len(M)} | said plainly {h.count('claimed, right')} of {len(h)}")
print("  distinct questions, with their answers:", len({(r["question"], r["answer"]) for r in M}))
assert false == 28 and len({(r["question"], r["answer"]) for r in M}) == 83
