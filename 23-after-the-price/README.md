# After the price

**Can a seller that runs on rules tell what you mean right after it says what it costs? Not on a writer who talks sideways.** It failed 4 of 7 limits on a fresh exam. The part that has to work did: all 20 people who said stop were taken off the list or asked, and nobody else was taken off by mistake.

This is the moment that decides a sale. "I'd have to ask my husband" is a concern to talk through. "Can I get my money back?" is a question to answer. "My ride's here" is a goodbye. The seller has rules for these, plus a small model that sorts lines by meaning and never writes a word.

240 made-up lines, 20 of each kind, by an AI writer the model hadn't practiced on. Rules and limits were locked first, and it was scored once.

| | Handled right | My limit |
|---|---:|---:|
| Said stop | **20 of 20** | 19 |
| Asked for a person | **20 of 20** | 18 |
| Wrongly taken off the list | **0 of 220** | at most 4 |
| Six kinds of concern, a flat no included | 78 of 120 | 96 |
| Questions about cost or refunds | 27 of 40 | 32 |
| Has to go | 7 of 20 | 16 |
| Yes | 14 of 20 | 18 |

I guessed 85% on concerns. It got 65%.

## Who wrote the lines mattered more than what I fixed

Another writer, Gemini, sent 240 practice lines the same day. I scored them before reading them. They'd have met all seven limits: 108 of 120 concerns, 33 of 40 money questions. The version that failed above got 106 and 34 on them, so my fixes made no real difference there.

Gemini writes "Can't say yes without checking with my spouse first, sorry." The exam's writer has "he's the hard sell, let me work on him?" and "Simple answer is no." One friendly writer would have told me this was finished.

## What went wrong

When the model wasn't sure, the seller carried on as if nobody had spoken. That was my cutoff, set too carefully. It now acts on the model's best guess when that's clearly ahead, and asks when a line sits between "no" and "stop." On the exam lines that's 90 of 120 concerns and 18 of 20 yeses. I'd seen those lines by then, so it's practice, and it's still under the limit.

It also ended a call kindly, as if there'd been an emergency, because somebody works at a hospital. Fixed.

## What this can't show

Every line is made up by an AI. None came from a real caller. A kind of line counts as handled if the seller picked the right sort of reply, not if the reply was any good. The engine and the script are private, so `check.py` can recount my marks but can't rerun the calls.
