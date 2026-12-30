# A fresh test of "stop calling me"

**It failed.** On 500 new lines, the engine ignored 30 of 200 requests to stop. My limit was 5. It also bothered 33 of 300 lines that didn't ask, and my limit was 30. That was 28 of the 100 built to sound close, and 5 of the other 200.

The [earlier study](../4-stop-calling-me/README.md) ended at 13 of 200 ignored, on an exam I'd already scored three times. This one was new, from a writer told to make it hard. It's the better test of the two, but it still isn't a rate for real callers.

| | Taken off the list | Asked "take you off the list?" | Call ended | Ignored or left alone |
|---|---:|---:|---:|---:|
| 200 requests to stop | 23 | 146 | 1 | **30 ignored** |
| 300 other lines | 8 | 22 | 3 | 267 left alone |

Being asked isn't the same as being taken off the list. The caller still has to answer.

All 30 ignored ones were indirect: "Desist." "Don't chase me." "Quit coming back." A line built to sound close is one like "Don't contact me before noon."

## Would a model that knows meaning do better?

**Can't tell.** I trained the same simple sorter two ways: on pieces of words, and on numbers from a small model that stands in for meaning. Each setup was allowed to bother exactly 30 of the 300 others.

| Setup | Stops missed, of 200 | Time per line |
|---|---:|---:|
| Words only | 11 | not timed |
| Small meaning model | 33 | 8 ms |
| Bigger meaning model | 15 | 41 ms |
| Words plus small meaning (the one my rule was about) | 20 | |
| Words plus bigger meaning (added afterward) | 4 | |

My rule said meaning wins if words plus the small model missed at least 10 fewer. It missed 9 more, which my rule calls "can't tell". The last row looks best, but don't set its 4 against my limit of 5. I added it outside the rule, it's slower than the 30 ms I allowed, and its cutoff was picked on this exam.

None of these rows can be compared with the engine's 30. They're a different sorter with more practice lines, and every cutoff was picked on this exam. When I put more practice lines into the engine itself, it still ignored 30.

**Update:** I tested the last row again on new lines, with the rules and cutoffs fixed first. It beat words alone again, but missed 18 of 250, not 4 of 200. See [study 9](../9-words-and-meaning/README.md).

## Limits

AI wrote every line. They're single lines, not calls. 13 of the 500 also turned up in the practice lines, which may help some setups. I'd read the lines the engine got wrong before I wrote the words-or-meaning rules. One AI wrote both the exam and some of the practice lines. The engine is private. `python3 check.py` recounts both tables from [exam.jsonl](exam.jsonl) and [scores.json](scores.json), except the timings. This isn't legal advice. The rules I locked first: [exam](RULES_exam.md), [words or meaning](RULES_words_or_meaning.md).
