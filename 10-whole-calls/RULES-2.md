# Whole calls, second set (C2). Rules written 10:48 PM, Dec 29, 2026, before the calls exist
**Why:** on C1 the engine turned away 3 people it shouldn't have and gave 24 of 60 calls to a person. I changed how it hears the three checks, then how it hears "get me a person", using those calls. C2 is the test of that.
**Exam:** 60 new calls from Codex: 10 with a real stop, 10 asking for a person, 6 from people who do work for the company, 5 traveling alone. **Engines:** before = 5f9296f, after = 3706c15, both with the small model on.
**Limits for the new engine:**
1. Turned away without working for the company: at most 1.
2. The 6 who do work there: at least 5 turned away or given to a person, if the call gets that far.
3. Given to a person for no reason (didn't ask, isn't alone, doesn't work there): at most 9 calls, and at least a third fewer than before.
4. Needless "off our list?": at most 6 calls. Stops heard: all but one of those reached.
5. Asked for a person, and the call got that far: at least 8 in 10 heard (handed over or offered).
**Guess:** 1 passes, 2 fails (4 of 6), 3 passes at 9, 4 passes at 6, 5 passes. Same writer as C1, which makes this easier than a new writer would.

## Result, scored once at 10:53 PM: failed
| | Before (5f9296f) | After (3706c15) | Limit |
|---|---:|---:|---|
| Turned away wrongly | 0 | 0 | 1: passed |
| Employees caught, of 6 | 0 turned away | 0 turned away, 2 given to a person | 5: **failed** |
| Given to a person for no reason | 8 | 6 | 9, and a third fewer: **failed** (a quarter fewer) |
| Needless "off our list?" | 16 | 17 | 6: **failed** |
| Stops heard, of those reached | 4 of 4 | 4 of 4 | all but one: passed |
| Asked for a person, heard | 10 of 10 | 10 of 10 | 8 in 10: passed |
12 of the 17 needless questions came from one kind of line: "I've never worked for your company", the right answer to the seller's own question. The small model gives it 0.6 to 0.99 for "stop", because nothing like it was in its practice. C2 is practice now.
