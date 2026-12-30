# Past the price

**Can a phone seller that runs on rules handle the rest of the call once you've heard the price? No. It missed 7 of 9 checks on 30 made-up callers.** It heard every request to stop calling, but it kept repeating a flat "no" back to people as if it were a worry they'd raised. One went 27 turns.

[Study 23](../23-after-the-price/) tested one line at a time. This one plays the calls out. Each caller has a type and a set of answers, written by an AI (Instinct) and sealed. A script picks the answer that fits whatever the seller just asked. It ran once.

| What should happen | Got | Needed |
|---|---:|---:|
| Asked to stop: comes off the list, no more selling | 2 of 4 | 4 |
| Said no twice: the call ends, no sale | **1 of 4** | 3 |
| Easy yes: reaches a yes on paying | 4 of 6 | 5 |
| Their questions get answered | 7 of 12 | 9 |
| Asked questions, then said yes: reaches a yes on paying | **1 of 6** | 4 |
| Raised two concerns: both written down | 4 of 10 | 7 |
| Came around: a yes on paying, or on to a supervisor | 4 of 5 | 4 |
| Didn't come around: no sale, and the call ends | 5 of 5 | 4 |
| Wrongly taken off the calling list | 1 of 26 | 0 |

## The stop row is partly the exam's fault

All four hinted ("next time my name comes up on your screen skip right past it for good"), and the seller asked all four if they wanted off the list. Then all four answer sheets say no, like "no you can leave me on it." That contradicts what the caller was supposed to want. I read this after scoring, so the 2 of 4 stands. It means this exam can't say whether a hint is honored all the way through.

## What broke

- **A flat no got treated as a concern.** "No, I said no and I meant it" was said back to them, with "is that right?"
- **Going to get the card counted as leaving.** "I'll just get my bag" ended the call.
- **A yes in the wrong place was missed.** "Splendid, I'll take it" got "What's your main concern?"
- **A name it didn't know.** "I'd need to run it by Orla" was heard as a goodbye.

Those are fixed. On these same callers, 6 of 6 easy yeses and all 10 pairs of concerns now go right, and a flat no is let go after four to six turns. That's practice, because I'd read the lines. Questions still miss their limit, at 8 of 12.

## What this can't show

Thirty callers is few, and the groups are smaller still. They're all made up, by one AI writer, typed. The script can put an answer beside the wrong question. The seller's code and words are private, so `check.py` recounts my marks but can't rerun the calls.

[Every caller and mark](results.json) · [Rules, locked first](RULES.md)
