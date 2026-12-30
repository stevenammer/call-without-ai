# Can the winner run inside 30 ms? Rules written before it runs (Dec 29, 2026, 8 PM)
**What:** the same words + bigger setup, with the meaning model's numbers stored in 8 bits (PyTorch dynamic quantization). Same practice lines, same cutoff method on I63, scored on I78 again.
**This is not a fresh exam.** I78 is already scored. It only asks whether the fast copy makes the same choices as the slow one.
**Yes** if the middle time is 30 ms or less on this laptop, it misses no more than 22 of 250 (slow: 18) and bothers no more than 20 of 248 (slow: 15). Otherwise no.
**Also reported:** time with 1, 2 and 4 threads for both, taken alternately.
**Guess:** about 18 ms, 19 missed. Yes.
