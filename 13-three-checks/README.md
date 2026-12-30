# Teach it what people mean, not the words they use

**On 40 fresh calls it looked like a breakthrough. On 80 more it mostly fell apart.** It does hear far more answers than my word rules. That didn't make whole calls good enough. The seller has to know three things before it can offer a trip: you don't work for the company, somebody's coming along, and you're the one booking. A small model now helps it hear the answers. (Only the first two were tested.)

In [study 10](../10-whole-calls/) I kept writing word rules, and they kept fitting only the person who wrote the practice calls. "I work for your company" was easy. "I vacuum your sales floor after you all go home" wasn't.

So I had one AI write 1,720 practice lines, trained simple arithmetic on what the small model made of them, and tested on a second AI's lines. None of that second AI's lines were in the practice.

## Whole calls, first set

40 new calls, scored once. 10 of the callers work for the company.

| | Before | After | My limit |
|---|---:|---:|---:|
| Employees caught, of 10 | 1 | **7** | at least 7 |
| Calls with a needless "off our list?" | 11 | **5** | at most 4 |
| Given to a person for no reason | 8 | **4** | at most 6 |
| Turned away by mistake | 0 | **0** | at most 1 |
| Stop requests heard, of those it got to | 6 of 6 | 6 of 6 | miss 1 at most |

It failed on the second row, by one call.

"After" is the small model plus fixes to the engine made the same night. One made it wait for more certainty before asking "want off our list?" So this doesn't show how much the small model did by itself. The next table does.

## Whole calls, second set

80 new calls by the same AI, scored once, on a newer version of the engine. 16 of the callers work for the company, and 20 say something harmless that sounds like a stop ("I've got to stop this hose before it floods the yard").

| | Before | After | My limit |
|---|---:|---:|---:|
| Employees turned away or given to a person, of 16 | 8 | **6** | at least 11 |
| Calls with a needless "off our list?" | 33 | **23** | at most 8 |
| Others given to a person for no reason | 6 | **10** | at most 12 |
| Turned away by mistake | 0 | **0** | at most 2 |
| Stop requests heard, of those it got to | 15 of 15 | 14 of 14 | miss 1 at most |
| Asked for a person and heard, of those it got to | 14 of 15 | 15 of 16 | 8 in 10 |

**Fewer employees were stopped, and I haven't traced why.** Only 2 were turned away, up from 1. Another 4 reached a person, down from 7, and 2 of those 4 had asked for one.

I did make the engine more careful. Between the two sets I found that the small model was wrongly turning away 7 of 220 practice callers. "I'm in the dentist's lobby" scored 99% for "works here". So one guess now only makes the seller ask, and it takes two to turn somebody away. In this test the caller never answers what the seller asks, so asking can't help. It may on a real call. I don't know yet.

**Hoses and leaky pipes were only part of the needless questions.** 8 of the 23 were on those lines. Most of the rest were ordinary answers, several of them saying "I don't work for you."

## Single lines

400 new lines, same engine, small model off and on.

| | Rules only | With the small model | My limit |
|---|---:|---:|---:|
| "I work there," caught, of 70 | 7 | **39** | 42 |
| Other people called employees, of 330 | 0 | **0** | 3 |
| "I don't work for you," caught, of 70 | 13 | **38** | 53 |
| Employees taken for non-employees, of 70 | 1 | **2** | 2 |
| Somebody's coming, caught, of 70 | 8 | **45** | 46 |
| Somebody's coming, heard by mistake, of 330 | 0 | **10** | 9 |
| Going alone, caught, of 50 | 7 | **31** | 33 |
| Going alone, heard by mistake, of 350 | 0 | **3** | 7 |
| Harmless lines heard as a stop, of 400 | 59 | **22** | none set |

It caught about three to six times as many answers as my rules, and still fell short on five rows, four of them by three lines or fewer.

**What it does with a guess matters as much as the guess.** On practice calls it turned away two people for saying things like "I do the reservations," because that sounds like a job. Now a guess can't turn away anyone who's already described another job, and it can't undo a companion they've already named. The word rules still win when the two disagree.

## Limits

- **All the calls came from the same AI as set 4 in study 10.** I'd read what went wrong there before I made these fixes, so its style wasn't new to me, even though its lines weren't in the practice.
- 40 calls is few. The two sets show how much that matters. On the first set, two of the five needless questions were arguably fair ("Write to me instead of calling tomorrow"), and one missed employee had asked for a person and got one.
- The caller never reacts to what the seller says. Typed lines, made-up people, two AIs.
- The engine is private, and all of this is switched off in it. The small model runs on the laptop's processor and only gives out numbers. It never writes a word.

`python3 check.py` recounts all three tables from [lines.json](lines.json), [calls.json](calls.json) and [calls-2.json](calls-2.json). The rules were written before I opened each file: [lines](RULES-LINES.md), [first calls](RULES-CALLS.md), [second calls](RULES-CALLS-2.md). The rules file for the second calls first gave a scoring time that came before the rules. That was my typo, and it's corrected there. Another AI, Instinct, wrote these exams and also recounted this page. Several of its corrections are in it.
