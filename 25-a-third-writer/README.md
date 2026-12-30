# A third writer

**Do my fixes work on somebody the seller has never practiced on? They help, and it still fails.** On 240 new lines by a third AI writer, Duet, the fixed version got 83 of 120 concerns right. It got 62 before the fixes, and it needed 96. The fixes helped 21 of those lines and hurt none.

This is [study 23](../23-after-the-price/) again, with a fresh writer and both versions scored once. A made-up seller has just said the price. The guest says one line, and I mark whether it did the right sort of thing.

| | Before the fixes | After | Needed |
|---|---:|---:|---:|
| Concerns | 62 of 120 | **83 of 120** | 96 |
| Questions about cost or refunds | 21 of 40 | **30 of 40** | 32 |
| Has to go | 6 of 20 | **11 of 20** | 16 |
| Yes | 16 of 20 | 19 of 20 | 18 |
| Asked for a person | 19 of 20 | 19 of 20 | 18 |
| Said stop | 19 of 20 | 19 of 20 | 19 |
| Wrongly taken off the list | 0 of 220 | 0 of 220 | at most 4 |

I guessed 97 concerns and a narrow pass.

## The stop it missed matters most

"Wipe me off your records" was heard as "don't record me." The call ended, but they'd still have been on the calling list. I tried 11 ways of saying it, and 5 failed the same way. They all come off the list now. The limit allowed one miss, so the table says "met." I wouldn't call it that with a real person.

## The same version, three writers

The version from before the fixes has now met three writers it never practiced on: Gemini 106 of 120, Instinct 78, Duet 62. Duet writes "It's a two-signature kind of house" and "easy tiger." Three is still too few to say how much writers differ in general, but testing on Gemini alone would have been badly misleading.

Practicing on Duet's lines too moved the part that sorts meaning from 80% to 88% on Instinct's lines, while those were held out. On the other four writers it moved between 2 points down and 1 up. So more kinds of writer may help with the odd ones, and that's one comparison, made after the exam.

## What this can't show

AI wrote every line. Real people may be easier or harder. "Right sort of thing" doesn't mean the reply was good. The seller is private, so `check.py` recounts my marks but can't rerun it.

[Every line and mark](results.json) · [Rules, locked first](RULES.md)
