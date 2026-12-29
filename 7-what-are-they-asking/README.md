# Can it tell what a caller is asking about?

**Much better than before, but it fails my rules.** On 600 lines from a writer it had never seen, right replies to questions went from 38.0% to 66.3%. My rule allowed 2% of questions to get "take you off the list?" or an ended call. It was 3.8%.

| Measure | Before | New | My rule |
|---|---:|---:|---|
| Questions with a right reply (480) | 38.0% | 66.3% | at least 15 points better: **passed**, +28.3 (95% range 23.9 to 32.6) |
| Questions that got the list question or an ended call | 6.5% | 3.8% | at most 2%: **failed** |
| Plain talk given an answer it didn't ask for (120) | 6.7% | 6.7% | up by at most 3 points: **passed** |

The idea is a small trained matcher that sorts a question into 24 kinds, like price, dates or "how did you get my number?" It works by adding up scores for pieces of words, so there's no AI call while the caller waits. Each line was tried at three places in a call.

Before this, I took an early look with 300 lines from another writer. The matcher only went from 35.2% to 44.8% there. I read those lines, changed it, trained it on them and froze it again. Then I scored this exam once.

## What was still wrong

- **Price was only 40% right.** If the seller had already said the price, asking for it again mostly got "I don't know." That was a bug in the engine, not the matcher.
- **"What happens next?" was 35% right**, and the $150 cash back was 45%.

I've fixed the price bug since. The fix needs its own fresh exam, because these lines are practice now.

## Limits

AI wrote every caller. I blanked out a company name in one line after scoring. "I don't want to guess, want a person?" counts as right for the ten kinds the seller has no facts for, like parking or payment plans. These are single lines, not whole calls. The engine and the seller's script are private, so `python3 check.py` recounts the saved results in [exam.jsonl](exam.jsonl) but can't rerun the engine. The rules I locked first are in [RULES.md](RULES.md), and the kinds are in [labels.md](labels.md).
