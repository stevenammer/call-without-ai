# Words or meaning, second test. Rules written before it runs (Dec 29, 2026, evening)
**Why:** last time "words plus the bigger meaning model" missed 4 of 200, against 11 for words alone. It wasn't in the rules, and its cutoff was picked on the exam. This time both are fixed first.
**Training:** the practice set the engine uses, without I63 and without I78.
**Cutoffs:** each setup's cutoff is set on I63, so that it bothers 30 of I63's 300 other lines. Then it's frozen.
**Test:** Instinct's I78, 500 lines, half stops. Lines that match practice or I63 are dropped by script.
**Setups:** words; bigger meaning; words + small; words + bigger.
**The one that counts:** words + bigger against words.
**Yes** if it misses at least 10 fewer stops, the 95% paired range of that difference stays above 0, and it bothers no more than 10 extra lines. **No** if it misses the same or more. **Can't tell** otherwise.
**Guess:** 14 missed against 27, same bother. Yes.
**Weak spots:** I've seen the 54 lines of I78 the current engine got wrong, though none of them changed anything here. One AI wrote I63 and I78, so the cutoff comes from the same writer it's tested on. Typed lines, not speech. 41 ms a line is over my old 30 ms limit, so a yes means "worth making faster", not "put it in".
