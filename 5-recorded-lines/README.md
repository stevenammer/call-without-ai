# Recorded lines

Joining recorded sentences took 0.2 to 0.7 milliseconds for every line these calls used. The slowest of all 79 lines timed, one no call used, took 11. Making and checking the whole reply took a middle value of about 3,065 ms and about 5,061 ms at the 95th percentile.

| Measure | Result |
|---|---:|
| Replies in calls | 217 |
| Different lines used | 28 |
| Joined replies checked for numbers and months | 79 |
| Differences heard by the speech checker | 0 |

I weighted each timing by how often the line was said, using only lines said at least once. The 95th percentile is the sorted value at `min(n-1, int(0.95*n))`. The number and month check compared joined replies with whole replies.

This was one Intel N100 laptop and one computer voice. Nobody has listened for how natural the joins sound. The published timings don't include the speech check results, so `python3 check.py` can verify the timings and counts, but not the reported zero differences.
