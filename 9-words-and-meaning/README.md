# Words plus meaning, tested properly

**Yes. Adding a small model that knows meaning cut the missed "stop calling me" lines from 47 of 250 to 18.** It also bothered fewer people who hadn't asked, 15 of 248 against 22. The rules and every cutoff were fixed before this exam was scored.

In [study 8](../8-stop-fresh-exam/README.md) this same mix looked best, but I'd added it afterward and picked its cutoff on that exam. So I ran it again on new lines.

| Setup | Stops missed, of 250 | Others bothered, of 248 |
|---|---:|---:|
| Words only | 47 | 22 |
| Small meaning model | 56 | 24 |
| Bigger meaning model | 21 | 12 |
| Words plus small | 36 | 24 |
| **Words plus bigger** (the one my rule was about) | **18** | **15** |

- **My rule:** at least 10 fewer missed, a 95% range above zero, and no more than 10 extra people bothered. It got 29 fewer (17 to 41) and bothered 7 fewer.
- **My guess was 14 missed.** It got 18.
- **Most of the gain comes from the bigger model.** By itself it missed 21. The words caught 5 stops that the mix lost.
- **It's a sorter, not a chatbot.** The bigger model turns a line into numbers, and simple arithmetic decides. It never writes anything. It took a middle value of 43 ms a line on a cheap laptop.

## Can it be faster?

**Yes, barely inside my limits.** I shrank the bigger model's numbers to 8 bits each and ran the same exam again. This only asks whether the small copy agrees with the full one. It isn't fresh proof.

| Words plus | Stops missed, of 250 | Others bothered, of 248 | Middle time, 1 processor core | 2 cores |
|---|---:|---:|---:|---:|
| Full model | 18 | 15 | 43 ms | 30 ms |
| Smaller copy | 21 | 19 | 25 ms | 18 ms |
| My limit for the copy | 22 | 20 | 30 ms | |

They made the same choice on 487 of 498 lines. The slowest twentieth of lines took 37 ms or more on one core.

## What it still misses

"Halt it." "You're cut off." "Snip me out." "I've barred the gate." "Flush my details." And it still bothers people like this one: "Don't lose my name, I want that room."

## Limits

- **18 of 250 is still too many** for real callers. It isn't in the call engine yet.
- **The full model is slower than the 30 ms I'd allowed.** I wrote down beforehand that a yes would mean "worth making faster", not "put it in".
- One AI wrote both this exam and the one the cutoffs came from. With a different writer the gain could shrink.
- They're typed single lines, half of them stops, and many are odd on purpose. This isn't a rate for real callers.
- I'd already seen the 54 lines the current engine got wrong. None of them changed this test.
- The first run died when the laptop lost power, before it printed any score. A restart crashed on a missing helper file. The finished run used the same rules and test code.

`python3 check.py` recounts the table from [exam.json](exam.json). It can't rerun the models. It can't check the times either. The rules: [RULES.md](RULES.md), and [the ones for the smaller copy](RULES_faster.md). In them, I63 is the study 8 exam and I78 is this one.
