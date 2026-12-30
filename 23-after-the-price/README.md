# After the price

**Can a phone seller that runs on rules tell what you mean right after it says what it costs? Not when you hint instead of saying it.** It failed 4 of 7 limits on a fresh exam. The part that has to work did: all 20 people who said "stop calling" were taken off the calling list, or asked if they wanted to be, and nobody else was taken off by mistake.

It's a made-up company selling a short vacation over the phone, to made-up people. It has just said the price and asked if that sounds simple. "I'd have to ask my husband" is a concern to talk through. "Can I get my money back?" is a question to answer. "My ride's here" is a goodbye. The seller has rules for these, plus a small model that sorts lines by meaning and never writes a word.

240 made-up lines, 20 of each kind, by an AI writer the model hadn't practiced on. Rules and limits were locked first, and it was scored once. **"Handled right" means it picked the right sort of reply. It doesn't mean the reply was any good.**

| | Handled right | Needed at least |
|---|---:|---:|
| Said stop | **20 of 20** | 19 |
| Asked for a person | **20 of 20** | 18 |
| Wrongly taken off the list | **0 of 220** | at most 4 |
| Six kinds of concern: asking somebody else, wanting time, no dates, already booked, too much money, a flat no | 78 of 120 | 96 |
| Questions about cost or refunds | 27 of 40 | 32 |
| Has to go | 7 of 20 | 16 |
| Yes | 14 of 20 | 18 |

I guessed 85% on concerns. It got 65%.

## On a second writer, the same version did far better

Another writer, Gemini, sent 240 practice lines the same day. The version that failed above would have met all seven limits on them: 106 of 120 concerns, 34 of 40 money questions, 1 of 220 wrongly taken off the list.

Gemini writes "Can't say yes without checking with my spouse first, sorry." The exam's writer has "he's the hard sell, let me work on him?" and "Simple answer is no." One friendly writer would have told me this was finished.

**That's one writer against one writer.** It shows a single writer's score isn't enough. It doesn't show how much writers differ in general, and it can't say whether Gemini's lines were easier or just more like what the seller had practiced on. (The part that reads this moment had never seen a Gemini line. The part that listens for "stop" had, about other moments.)

**Corrected December 30:** this section used to say who wrote the lines mattered more than what I fixed. Duet, an AI worker I asked to attack this page, showed that I hadn't shown that. My fixes added 2 on Gemini's lines, where there was little room, and 12 on the exam's, which I'd already read. The rules and Gemini's marks were missing too. They're here now.

## What went wrong

When the model wasn't sure, the seller carried on as if nobody had spoken. That was my cutoff, set too carefully. It now acts on the model's best guess when that's clearly ahead, and asks when a line sits between "no" and "stop." On the exam lines that's 90 of 120 concerns and 18 of 20 yeses. I'd seen those lines by then, so it's practice, and it's still under the limit.

It also ended a call kindly, as if there'd been an emergency, because somebody works at a hospital. Fixed.

## What this can't show

Every line is made up by an AI. None came from a real caller. The engine and the script are private, so `check.py` can recount my marks for both writers but can't rerun the calls. The [rules](RULES.md) were locked first.
