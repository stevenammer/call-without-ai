# Past the price

**Can a phone seller that runs on rules handle the rest of the call once you've heard the price? No. It missed 7 of 9 checks on 30 made-up callers.** It kept repeating a flat "no" back to people as if it were a worry they'd raised. Three calls were still going when I cut them off at 27 turns, and two of those were flat noes. Only 2 of the 4 people who hinted they wanted off the list came off it, partly because of the exam (below).

[Study 23](../23-after-the-price/) tested one line at a time. This one plays the calls out. Each caller has a type and a set of answers, written by an AI (Instinct) and sealed. A script picks the answer that fits whatever the seller just asked. I picked the "Needed" numbers before running it. They're my own bar, not a standard. It ran once.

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

I've changed all four, and I've only tested that on these same callers, which I'd already read. So this is practice, not proof: 6 of 6 easy yeses and all 10 pairs of concerns go right. Three of the four flat noes are let go at the fourth turn. Questions still miss their limit, at 8 of 12.

## What got worse, and two rows to doubt

Instinct and Duet checked this page and found these.

- **Stop went from 2 of 4 to 1 of 4 after the fixes.** One caller who had come off the list in 2 turns now runs 12, with 9 sales lines after hinting they wanted off. The faulty answer sheet may be why. I haven't shown that.
- **One flat no is still wrongly taken off the list,** before and after.
- **"Came around" passed without a single yes.** All 4 were handed to a supervisor. None of the 5 said yes to paying.
- **"Didn't come around" is easy to pass.** A seller that never gets a yes from anybody would pass it.
- **One worry I could rule out.** Duet suspected my script fed the loop by answering "yes, that's right" for people who had only said no. It doesn't. They say no again, so the loop was the seller's own.

## What this can't show

Thirty callers is few, and the groups are smaller still. They're all made up, by one AI writer, typed. The script can put an answer beside the wrong question. The seller's code and words are private, so `check.py` recounts my marks but can't rerun the calls.

[Every caller and mark](results.json) · [Rules, locked first](RULES.md)
