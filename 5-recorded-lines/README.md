# Recorded lines

**In a retest of eight whole calls, with the greetings recorded and three fixes, all 71 replies were ready within half a second.** That's one clean run, and eight calls can't show how often a reply would come late. The callers were made up and typed, and nobody has judged how the joins sound.

| Run on one cheap laptop | Replies | Ready within 600 ms | Middle | Slowest |
|---|---:|---:|---:|---:|
| Recorded, first five calls | 41 | 40 | 131 ms | 8.8 s |
| Made live, same five calls | 41 | 24 | 71 ms | 15.8 s |
| Recorded, eight other calls | 71 | 71 | 168 ms | 0.5 s |

- **The first run failed my rule.** I'd said no reply could take over 3 seconds. The opening line took 8.8, because I had recorded the greetings for a seller with a different name.
- **The retest passed**, on eight calls that version hasn't played, with the greetings recorded and three talking mistakes fixed. The rules for it were written before it ran.
- **Why live has a lower middle:** 24 of its 41 replies were repeats it had saved. Every new line, 17 of them, took 5 to 16 seconds.
- **The two runs didn't start even.** The recorded run began with 411 clips ready. The live run began with nothing saved.
- **What this leaves out:** hearing the caller, a real phone line, and more than one caller at a time. One AI wrote all 13 callers.
- **Not blind the first time.** My script had a fault, so I'd already seen timings from a spoiled run before the first scored one. The pass marks didn't change.

Rules: [RULES-WHOLE-CALLS.md](RULES-WHOLE-CALLS.md). Data: [whole-calls.jsonl](whole-calls.jsonl).

## The joining step by itself

Joining recorded sentences took 0.2 to 0.7 milliseconds for every line these calls used. The slowest of all 79 lines timed, one no call used, took 11. Making and checking the whole reply took a middle value of about 3,065 ms and about 5,061 ms at the 95th percentile.

| Measure | Result |
|---|---:|
| Replies in calls | 217 |
| Different lines used | 28 |
| Joined replies checked for numbers and months | 79 |
| Differences heard by the speech checker | 0 |

I weighted each timing by how often the line was said, using only lines said at least once. The 95th percentile is the sorted value at `min(n-1, int(0.95*n))`. The number and month check compared joined replies with whole replies.

**Against the rules I set for this step:** the 95th percentile for joining had to be 100 ms or less, and it was under 2. At least 95% of replies had to need nothing live. I didn't record that here, but in the 13 whole calls above it was 111 of 112.

**One thing I can't explain yet:** in whole calls, new lines made live had a middle of about 10 seconds, far slower than the 3 seconds measured here.

This was one Intel N100 laptop and one computer voice. Nobody has listened for how natural the joins sound. The published timings don't include the speech check results, so `python3 check.py` can verify the timings and counts, but not the reported zero differences.
