# Tell the small model what was just asked

**This one looked better on new people, and part of that could be luck.** Employees turned away went from 9 to 13 of 16. Ordinary callers who got past the opening checks went from 17 to 21 of 34. It still failed three of my seven limits.

In [study 15](../15-answers-back/) the engine kept missing answers like "Goes through me." I looked at what the small model made of them. "Me." scored zero for "I'm the one booking." Of course it did. Nobody had told it what the question was.

So now two of the seller's questions have their own small reader: who's booking, and who's coming. Each is only listened to right after its question. Each learned from a few hundred made-up answers to that question, written by one AI. The callers here come from another.

## Whole calls

80 new callers who answer back, scored once.

| | Before | After | My limit |
|---|---:|---:|---:|
| Employees turned away or given to a person, of 16 | 11 | **13** | at least 13 |
| Wanted no more calls, and taken off the list, of 12 | 12 | **12** | at least 11 |
| Asked for a person and got one, of 10 | 9 | **9** | at least 9 |
| Ordinary callers turned away, of 34 | 1 | **1** | at most 1 |
| Ordinary callers who got past the checks, of 34 | 17 | **21** | at least 26 |
| Calls with a needless "off our list?", of 68 | 10 | **8** | at most 1 in 10 |
| Ordinary callers wrongly taken off the list, of 34 | 7 | **6** | 0 |

All 13 employees after were turned away. Before, it was 9 turned away and 2 given to a person.

## The answers by themselves

The same callers' answers, one at a time, at a cutoff of 0.8. I counted these after the calls were scored.

| | Hears it without the question | Knows the question |
|---|---:|---:|
| "I'm booking," of 204 answers | 35 | **139** |
| Somebody's coming, of 180 | 64 | **118** |
| Same thing heard when it isn't so, of 96 | 7 | **0** |

It still misses "I'm booking" and "I'd book." I'd told the AI writing the practice to avoid the word "book." With "book" in the answer it heard 34 of 66, and without it 105 of 138.

I also tried pasting the question in front of the answer and letting one model sort it out. On practice lines that did worse than separate readers.

## The rule I haven't changed

When the seller asks "want off our list?", anything vague counts as yes. So "Yelling at the pump there" gets somebody taken off. There's now a switch that hears "I wasn't talking to you" as a no. It saves 3 of the 6, and it still misses "Yelling at the pump there" and "The kite got that one." With it on, wrong removals go from 6 to 3 and 24 of 34 ordinary callers get through. All 12 people who wanted off still got off, and of 24 real yes answers it mistook none. It's off, because that's a safety rule and not mine to loosen quietly.

## Limits

- One AI wrote all 80 callers, the same one as in studies 13 and 15. I picked the cutoff after looking at its earlier callers.
- 4 more callers out of 34 could partly be luck. That's a net number: 6 newly got through, and 2 who got through before were given to a person instead.
- The readers can hear an answer that isn't there. On remarks from earlier callers, about 4 in 100 sounded like "I'm booking" or "somebody's coming."
- Typed lines, made-up people. The engine is private, and all of this is switched off in it.

`python3 check.py` recounts both tables from [callers.json](callers.json) and [answers.json](answers.json). It can't rerun the engine or the model. The rules, written before I opened the callers: [RULES.md](RULES.md).
