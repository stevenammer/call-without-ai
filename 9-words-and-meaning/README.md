# Words plus meaning, with everything fixed first

**Yes, on an exam that favored it. Adding a small model that knows meaning cut a test sorter's missed "stop calling me" lines from 47 of 250 to 18.** It bothered about as many people who hadn't asked, or fewer: 15 of 248 against 22. The rules and every cutoff were fixed before this exam was scored.

**The exam was tilted, and that's my doing.** I asked for stops like the ones the word sorter had missed before, and for other lines that reuse a stop's words. Both are hard for words and easier for meaning. On ordinary lines the gain is probably smaller.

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
- **The gain comes from the bigger model.** By itself it missed 21 and bothered 12, about as good as the mix. This test doesn't show the words are needed. They did catch 5 stops that the mix lost.
- **"Bothered fewer" could be luck.** The difference is 7 people, and the 95% range is 0 to 15.
- **It's a sorter, not a chatbot.** The bigger model turns a line into numbers, and simple arithmetic decides. It never writes anything. It took a middle value of 43 ms a line on a cheap laptop.

## Can it be faster?

**Yes, barely inside my limits.** I shrank the bigger model's numbers to 8 bits each and ran the same exam again. This only asks whether the small copy agrees with the full one. It isn't fresh proof.

| Words plus | Stops missed, of 250 | Others bothered, of 248 | Middle time, 1 processor core | 2 cores |
|---|---:|---:|---:|---:|
| Full model | 18 | 15 | 43 ms | 30 ms |
| Smaller copy | 21 | 19 | 25 ms | 18 ms |
| My limit for the copy | 22 | 20 | 30 ms | |

They made the same choice on 487 of 498 lines. The slowest twentieth of lines took 37 ms or more on one core.

## Can it overrule the word rules more often?

**No. I looked, and the price is too high.** In the call engine, word rules raise a flag ("these calls", "never") and the small model can wave it off when it's less than 5% sure it's a stop. The rules raise a lot of false flags, so I tried letting it wave off more. Each test writer was left out of its practice.

| Waves it off when it's less than | Real stops still caught, of 649 | Harmless lines from 160 whole calls still flagged, of 1,547 |
|---|---:|---:|
| **5% sure (what I kept)** | 630 | 63 |
| 10% | 626 | 55 |
| 20% | 614 | 50 |
| 30% | 603 | 46 |
| 50% | 584 | 40 |

Going from 5% to 30% spares 17 harmless lines and loses 27 people who said stop. An extra "want off our list?" costs a caller three seconds. I looked at this after the fact, with no rules written first, so take it as a map, not a test. The check script doesn't cover it.

## What it still misses

"Halt it." "You're cut off." "Snip me out." "I've barred the gate." "Flush my details." And it still bothers people like this one: "Don't lose my name, I want that room."

## Limits

- **18 of 250 is still too many** for real callers. That's 7%, and the limit I set in study 8 was 5 of 200, or 2.5%.
- **In the real call engine it helped less.** That engine already has more rules than the word sorter here. I connected the smaller copy as a second opinion and ran 400 older lines, the ones its rules were trained on. Missed stops went from 2 to 1 of 200, and people bothered went from 25 to 35 of 200. So it's built, but switched off until lines nobody has trained on say otherwise.
- **The full model is slower than the 30 ms I'd allowed.** I wrote down beforehand that a yes would mean "worth making faster", not "put it in".
- The exam was 500 lines. The script dropped two of them.
- One AI wrote both this exam and the one the cutoffs came from. With a different writer the gain could shrink.
- They're typed single lines, half of them stops, and many are odd on purpose. This isn't a rate for real callers.
- I'd already seen the 54 lines the current engine got wrong. None of them changed this test.
- The first run died when the laptop lost power, before it printed any score. A restart crashed on a missing helper file. The finished run used the same rules and test code.

`python3 check.py` recounts the table from [exam.json](exam.json). It can't rerun the models. It can't check the times either. The rules: [RULES.md](RULES.md), and [the ones for the smaller copy](RULES_faster.md). In them, I63 is the study 8 exam and I78 is this one.
