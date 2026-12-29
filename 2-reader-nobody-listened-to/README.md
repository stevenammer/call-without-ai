# The reader nobody listened to

The new reader improved the line test, but person requests went unanswered more often in the whole calls. The old small reader named meanings, yet never changed a reply: the engine used matched phrases. The new reader is connected.

| Measure | Before | With matcher |
|---|---:|---:|
| Lines right, out of 632 | 199 (31.5%) | 286 (45.3%) |
| Lines wrong | 207 (32.8%) | 164 (25.9%) |
| Person requests sold through, before bug fix | 1 of 9 | 4 of 16 |
| Person requests sold through, after bug fix | 4 of 12 | 8 of 21 |

Exam A passed its own rules: the gain was 13.8 points, with a 95% range of 10.6 to 17.0. A separate bug ended calls as not eligible after two unread lines. In 60 practice calls, that happened 39 times before the fix, 16 after it, and 3 with the matcher too. Calls lasted longer after the fix, so more person requests came up. The "of" numbers are the requests a call lasted long enough to reach.

The callers were made up and their lines didn't react to replies. The raw calls aren't public. `python3 check.py` can check only the published result files, not independently re-score the calls.
