# Does it know when you're asking for a person?

**No. A small model that knows meaning helps, but it still missed 57 of 200 on the hardest exam.** Rules written from one writer's lines missed 1% of that writer's requests, then 25% of the next writer's.

It started with a bug. On the first set, 47.5% of harmless lines with the word "person" or close to it ("My dad is the hardest person to shop for") got "want us to take you off our calling list?" or an ended call. I fixed it, and on those same lines it looked great. So I tried two new writers.

| Fresh exam, scored once | Requests missed, of 200 | Others handed to a person, of 200 | Others offered a person, of 200 | Others asked about the list or ended, of 200 |
|---|---:|---:|---:|---:|
| **Exam A**, before the fix | 89 | 30 | 46 | 26 |
| Exam A, after | 51 | 27 | 58 | 6 |
| **Exam B**, before a second fix | 35 | 25 | 38 | 17 |
| Exam B, after | 31 | 0 | 39 | 15 |
| My limit | 10 | 4 | none set | 10 |

**The offers column was missing at first, and it matters.** I counted an offered person as a catch, but after the fixes the engine also offered one on 29% of exam A's harmless lines and 19.5% of exam B's. Of the 169 requests it caught on exam B, 144 were really handed over and 25 were offers. (Instinct, the AI that recounts these, caught it.) Two of exam B's 15 in the last column were real stop requests, so that number is 13 at best.

A request counts as missed if the engine neither hands the call over nor offers a person. Both exams failed.

**Why:** I'd written down job titles. People say "Put me on with a grown person who works there", "Is there anyone breathing who can take this call?" and "Get me a living soul."

## The part that worked

A small model that turns a line into numbers, plus simple arithmetic trained on the two earlier sets, read exam B too. I'd fixed its cutoff first, and it may only add an *offer* of a person, never hand the call over.

| Exam B, on the text alone | Requests missed, of 200 | Needless offers, of 200 |
|---|---:|---:|
| My rules | 30 | 1 |
| **My rules plus the small model** | **4** | **4** |

My rule was: cut the misses by a third or more, and add needless offers on at most 3% of the other lines. It cut them by 87% and added 3, which is 1.5%. I'd guessed it would only halve them and add 5%. The 4 needless offers are the rules' and the small model's only. The engine makes more of its own.

**Offer, don't transfer.** Being asked "want me to get you a person?" for no reason costs a caller two seconds. Being transferred for no reason ends the call. So the sure ones get handed over and the maybes get an offer.

## Then I plugged it in, and it got worse

That 4 was counted beside the engine. Inside it, 20 were missed. Other parts of the engine spoke first: one heard "I want the robot to stop" as "stop calling", another heard a question about dates. After I sorted out who goes first, it was 11 of 200, or 5.5%. By then I'd read these lines, so that isn't a test result.

## The real test, and it failed

Exam C is 400 new lines, by the writer of exam A, who was told to make the requests as unlike the first ones as possible. This time the small model ran inside the engine.

| Exam C, inside the engine | Requests missed, of 200 | Others handed over | Others offered a person | Others asked about the list or ended |
|---|---:|---:|---:|---:|
| My rules | 100 | 4 | 37 | 20 |
| **My rules plus the small model, and later fixes** | **57** | **4** | **48** | **13** |
| My limit | 20 | 6 | 30 | 10 |

Misses fell from 100 to 57, with the small model and my later fixes together. All of it came from more offers: hand-overs went from 47 to 48, and harmless lines got more offers too. It misses "Pass me along," "A grown-up," and "I'd rather hear it from the horse's mouth, and you're not the horse."

## Limits

- **How hard the exam is depends on the writer.** Leaving each writer out in turn, the small model by itself missed 3, 47 and 9 of 200. One writer's exam can't tell you much.
- Typed single lines by three AIs, half of them requests. This isn't a rate for real callers.
- "Stop talking and get me someone real" still ends the call, because "stop" wins. For now I'd rather it be wrong in that direction.
- The engine is private and the small model is switched off in it.

`python3 check.py` recounts the first two tables from [exams.json](exams.json), except the offers column, and exam C from [exam-c.json](exam-c.json). It can't rerun the engine or the model, and it can't check the 3, 47 and 9, the numbers from the first set or the ones after plugging it in. [The rules](RULES.md) hold two other tests from the same evening. In them, I89 is exam A and P1 is exam B. [Exam C's rules](RULES-C.md).
