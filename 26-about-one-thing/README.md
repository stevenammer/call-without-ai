# About one thing

**You ask a practice interviewer "do you offer dental?" Can plain rules find the line in the job posting that answers it, and admit it when there isn't one? Much better than before, and it still failed.** On one AI writer's postings it missed all three limits, each by about two points. On a second writer's it met two and missed one. On a third's, over a third of the time it claimed an answer that wasn't there.

This is Interview Coach, a practice interviewer. No AI call, only code. The old version sorted each question into one of five topics and read back the best line on that topic. Ask about dental and it read you the vision plan, with total confidence.

The new version has two changes. A question about one thing needs a line that names that thing. And before it says "The posting says," a small word-weight check has to agree. If either fails, it says "The posting doesn't mention dental. The closest line I found is..."

| Questions two AIs agreed on | Cohere's, before | after | Qwen's, before | after | Limit |
|---|---:|---:|---:|---:|---:|
| Claimed an answer that isn't there | 4 of 43 | **5 of 43** (12%) | 9 of 26 | **5 of 26** (19%) | 10% |
| Right line, or no false claim | 41 of 73 | **57 of 73** (78%) | 24 of 45 | **36 of 45** (80%) | 80% |
| Answers that are there, said plainly | 2 of 30 | **19 of 30** (63%) | 7 of 19 | **14 of 19** (74%) | 65% |

The top left number didn't improve. The old version made few false claims on Cohere's questions because it mostly said it couldn't answer.

## Then a third writer made it look worse

The same afternoon, after two small fixes, I ran it on 40 postings by Muse. Muse was told to check its own answers, and a second AI, Instinct, answered every question separately. They agreed on 198 of 200.

| Muse's questions | Before | After | Limit |
|---|---:|---:|---:|
| Claimed an answer that isn't there | 35 of 78 | **28 of 78** (36%) | 10% |
| Right line, or no false claim | 102 of 198 | **150 of 198** (76%) | 80% |
| Answers that are there, said plainly | 59 of 120 | **96 of 120** (80%) | 65% |

Most of the false claims read back a line about somebody else. "Would I get a free lunch at this location?" got "Our sister location across town gives its staff a free lunch every day." Muse also reused questions, so there are only 83 different ones here. Counted once each, false claims are still 36%.

I've since taught it to skip lines about another location or another group. On these same questions that takes false claims from 13 of 36 different ones to 9, which is practice and still too many. What's left is harder: the line is on the subject and doesn't answer. "Can unused time off roll over?" gets "Paid time off accrues at one day per month."

## The answer keys were worse than the app

Each writer made up its own postings, questions and answers. A lot of those answers were wrong. On a practice set by a third model, "Who will I report to?" was paired with a line about standing desks.

So before scoring, another AI answered every question from the posting without seeing the key, and I kept only the questions where the two agreed. That dropped 82 of 200, most of them questions the writer said were answered. This check threw out 71 of the 120 questions that supposedly had answers. An earlier one, by a different AI, had thrown out 69. With every question left in, the new version gets 57% and 64% on the middle row, against 40% and 41% before.

Those two numbers are too harsh, because they keep the bad keys. So Duet read all 82 dropped questions and marked them again by hand. 13 were answered in the posting and 69 weren't.

| Every question, with Duet's marks | Cohere | Qwen | Limit |
|---|---:|---:|---:|
| Claimed an answer that isn't there | 14% | **24%** | 10% |
| Right line, or no false claim | 79% | **76%** | 80% |
| Answers that are there, said plainly | 62% | 72% | 65% |

So dropping questions flattered the app on Qwen's postings: 19% false claims became 24%, and the 80% that just met its limit became 76%, which misses. It still fails, by more. Duet marked these after seeing what the app said, and nobody rechecked the questions where the two AIs agreed.

If you let a model write your exam, have a different one take it first.

## What went wrong on the way

- **The first try looked fine and did nothing.** With only the word-weight check, a sealed exam came back at 16 false claims in 45, exactly where it started. My practice questions were all general ("What are the benefits?"), and people ask about one thing.
- **"Remote" isn't always about remote work.** Matching the word sent "Is this remote?" to remote sensors, remote desktops and remote mountain maps. The older practice sets caught that.

## What this can't show

AI wrote the postings and the questions. Dropping the disputed questions probably drops some hard ones, so the checked numbers may flatter it. The list of things it knows by name is a word list, and [study 21](../21-one-more-question/) is about how those never end. The app's code isn't in this folder, so `check.py` recounts my marks but can't rerun them.

[Every question and mark](results.json) · [The postings](postings.json) · [Muse's marks](results-muse.json), [postings](postings-muse.jsonl) and [rules](RULES-MUSE.md) · [Rules, including three changes made before scoring](RULES.md)
