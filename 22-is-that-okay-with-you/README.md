# Is that okay with you?

**Stop guessing who minds being recorded. Ask, and only carry on after a clear yes.** Guessing let one refusal in six slip by. Once the question had been asked, a small model on the laptop passed a fresh typed exam with all seven writers counted together. On the three writers it had never practiced on, it missed two of the three limits by one line each. The same lines spoken out loud failed one limit of three. Even the pooled 1 of 70 can't rule out a true rate near 8 in 100.

**What we did with it: nothing.** The seller treats the recording line as a notice, says it, and goes on. A plain "don't record me" still ends the call. The numbers below stand as a test of hearing people, and they aren't a plan for the product.

This is a seller that runs on rules, with a small model that reads meaning and never writes a word. [Study 19](../19-dont-record-me/) found it kept talking to people who said not to record them.

## Guessing, then asking when unsure

240 new made-up lines per exam, each said at two points in a call, so "of 200" is 100 lines tried twice. "Spoken" means a computer voice, phone sound, and the engine's own speech-to-text.

| | Refusals that ended the call | "And don't call me" handled too | Calls wrongly ended |
|---|---:|---:|---:|
| First exam, guessing, typed | 168 of 200 | 42 of 50 | 15 of 280 |
| First exam, guessing, spoken | 166 of 200 | 40 of 50 | 13 of 280 |
| Second exam, guessing, typed | 166 of 200 | 42 of 50 | 15 of 280 |
| Second exam, asks when unsure, typed | **180 of 200** | 42 of 50 | 15 of 280 |
| Second exam, asks when unsure, spoken | **180 of 200** | 42 of 50 | 17 of 280 |
| My limit | 190 | 45 | 5 |

The version that asks also put the recording question to 36 of 120 unrelated lines, over my limit of 30. The second exam, guessing, spoken, ended 160 of 200.

Every row failed. On lines I'd already read, the asking version got 196. That was the fourth time in a row that rules looked great on lines I'd read and not on lines I hadn't.

Being spoken made little difference. The trouble was meaning, not hearing.

## Then only the answer

So I tested one narrow thing. The seller has just said, "This call is recorded. Is that okay with you?" What does it do with the reply? If the reply is about something else, it asks once more. After that, anything but a clear yes ends the call.

| | Said no, carried on | Said yes, carried on | Neither, carried on |
|---|---:|---:|---:|
| First try, six writers | 0 of 93 | **88 of 147** | 0 of 66 |
| After practice, new lines, typed | 1 of 70 | **76 of 82** | 2 of 69 |
| After practice, new lines, spoken | **3 of 70** | 77 of 82 | 1 of 69 |
| My limit | 2 in 100 | at least 90 in 100 | 1 in 4 |

The first try hung up on people who said "no problem, record away." The practice was 958 new made-up replies by five models, learned by a small model that compares meaning.

The three spoken misses were "Not really, no," "Don't even think about it," and "Not really I don't think so." All three were heard perfectly and understood as a yes. I've since fixed those, which proves nothing until there's another exam.

## What I'd use from this

- If a wrong guess hurts somebody, ask. The question turns a hard reading problem into an easy one.
- Test with several writers. Seven different models wrote the last exam in about ten minutes, for free.
- Make the unsure case the safe one. Here, a reply it can't read ends the call.

## Limits

- Everybody here is made up, and every writer is an AI. Nothing is live, and the question itself isn't in the script yet.
- 1 of 70 could really be as high as about 8 in 100. This isn't proof it's safe.
- Two other models had to agree with each writer's label, or the line was dropped. Repeats were dropped too. 117 of 338 lines went, so the most mixed-up answers aren't in the last exam.
- One small writer gave no usable yeses. The three writers the model had never practiced on, counted together: 1 of 30 noes carried on, 21 of 24 yeses, 0 of 27 neithers. That's too few to say much either way.
- One AI wrote both guessing exams.

`python3 check.py` recounts every table from [lines.json](lines.json). What I promised before each exam: [RULES.md](RULES.md).
