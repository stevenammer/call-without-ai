# One more question

**Word rules hit a wall.** At the end of an interview answer, people ask things: "I ran nights for six years. Is there dental?" I wanted Interview Coach, a practice interviewer, to notice, answer from the job posting, and then move on. No AI call, just rules. I tried three times, with 160 new made-up answers each time, and failed three times.

| 80 real closing questions, 80 answers that aren't | Heard | Stopped wrongly | Right part of the posting |
|---|---:|---:|---:|
| Exam 1, first version | **23** | 0 | not scored |
| Exam 2, first version | **15** | 1 | not scored |
| Exam 2, wider words | **50** | 1 | 44 of 50 |
| Exam 3, judged by shape | **53** | 4 | 20 of 53 |
| My limit | at least 64 | at most 4 | at least 9 in 10 |

## What happened

The first version wanted a word like "this job" or "you" in the question. "What are the hours?" went straight past it. It never interrupted anyone, mostly because it was barely listening.

So I added words. Then I judged the shape of the question instead, and used the words only to choose which part of the posting to read back. After that it got 79 of 80 and 77 of 80 on the lines I'd just been reading, which felt great, and 53 of 80 on lines I hadn't.

That gap is the finding. "Is it on a bus line?" and "Do lunches get covered?" were never heard as questions for the interviewer. "Are boots paid for?" was heard, then sent to the wrong part of the posting. Two different failures. The shape rules missed the first two, and the word lists sent the third astray. No list of words ends.

## What I'd use from this

- I think it's still better than nothing, but I didn't measure that. On exam 3 it heard 53 of 80. That's one exam, by the same AI that wrote exam 2.
- When it's wrong, it isn't always harmless. In exam 3, 6 of the 53 it heard matched the wrong part of the posting, so the reply would be about the wrong thing. It also stopped 4 people who hadn't asked anything.
- The part that failed worst is matching the question to the posting, 20 of 53. In 27 of the other 33 it recognized no topic at all, so it says it can't answer that from the posting.
- If I want more, the next thing to try is comparing meaning, the way [study 9](../9-words-and-meaning/) did for "stop calling me," not a longer list.

## Limits

- Exam 1 was written by one AI, and exams 2 and 3 by another. I built each version while reading the exam before it.
- Exam 3 asked for more answers that end in a question mark but shouldn't count, so its wrong stops aren't comparable with exam 2's.
- The writer of exams 2 and 3 says one of its labels was wrong and a few questions could fairly go to more than one part. Exam 2 missed the right-part limit by one line (44 of 50, needed 45), so don't lean on that fail.
- Typed answers, made-up people. None of this is live.

`python3 check.py` recounts the table from [answers.json](answers.json). It can't rerun the rules. What I promised before each exam: [RULES.md](RULES.md).

*Corrected December 30: a recount found I'd mixed up which questions failed how, and called wrong answers harmless when some weren't.*
