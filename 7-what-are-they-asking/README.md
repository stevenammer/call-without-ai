# Can it tell what a caller is asking about?

**The gain is real on two exams from two writers, and it still fails my rules both times.** Right replies to questions went up about 28 points on each. But too many questions still got "take you off the list?" or an ended call. My limit is 2%.

| Exam | Questions | Right before | Right after | Gain (95% range) | List question or ended call, before and after |
|---|---:|---:|---:|---:|---:|
| First | 480 | 38.0% | 66.3% | +28.3 (23.9 to 32.6) | 6.5% to 3.8% |
| Second, another writer | 469 | 42.6% | 71.4% | +28.9 (24.4 to 33.2) | 3.0% to 2.8% |

**The second exam ran on a newer version.** It had been trained on the first exam's lines and had some fixes to the engine, so the two rows aren't the same test done twice. A script dropped 17 of its 600 lines before scoring, because they matched practice lines. The 583 left are 469 questions and 114 lines of plain talk.

- **Asking for the price after hearing it mostly works now:** 15 of 20 right on the second exam. It was 0 of 20 on the first, before I fixed it. The lines were different.
- **"Who is this?" was scored too kindly after hello.** The seller gave the same reply in both places: why it was calling, not who it was. My rules count that as right after hello (18 of 20, then 16 of 19) and wrong once the price has been said (2 of 20, then 2 of 19). For someone asking for a name, it's wrong in both. I found this after scoring, so the table above hasn't changed.
- **13 questions still got "take you off the list?" or an ended call.** "List" and "number" set some of them off, like "list out the extras for me". One was a caller ready to pay: "grab your pen, I've got my card out".
- **Plain talk got an answer it didn't ask for** on 13.7% of lines, up from 11.1%. My limit was 3 points more, so that passed.

## The first exam

**Much better on this exam, but it fails my rules.** The exam was 600 new lines, 480 of them questions, from a writer whose lines it never trained on. Right replies to the questions went from 38.0% to 66.3%. My rule allowed 2% of questions to get "take you off the list?" or an ended call. It was 3.8%.

| Measure | Before | New | My rule |
|---|---:|---:|---|
| Questions with a right reply (480) | 38.0% | 66.3% | at least 15 points better: **passed**, +28.3 (95% range 23.9 to 32.6) |
| Questions that got the list question or an ended call | 6.5% | 3.8% | at most 2%: **failed** |
| Plain talk given an answer it didn't ask for (120) | 6.7% | 6.7% | up by at most 3 points: **passed** |

**Some of those right replies are "I don't know".** For ten of the 24 kinds of question, like parking or payment plans, the seller has no facts, so the right reply is to say so and offer a person. Those ten went from 56% to 74%. The other 14, where there's an answer to give, went from 25% to 61%.

The idea is a small trained matcher that sorts a question into 24 kinds, like price, dates or "how did you get my number?" It works by adding up scores for pieces of words, so there's no AI call while the caller waits. Each line was tried at three places in a call.

Before this, I took an early look with 300 lines from another writer. The matcher only went from 35.2% to 44.8% there, so the gain may depend a lot on who writes the callers. I read those lines, changed it, trained it on them and froze it again. Then I scored this exam once.

## What was still wrong

- **Price was only 40% right.** After the seller had already said the price, none of the 20 price questions got a right reply.
- **"What happens next?" was 35% right**, and how much cash back comes was 45%.

I traced the repeated-price problem to the engine and changed it. That needs its own fresh exam, because these lines are practice now.

## Limits

AI wrote every caller. The second exam's writer also wrote stop lines I'd trained the "is this a stop?" part on, and nobody else labeled that exam. I blanked out a company name in one line after scoring. Another AI labeled 60 of the first exam's lines without seeing the file's labels and disagreed on 4, all of them arguable. These are single lines, not whole calls. The engine and the seller's script are private, so `python3 check.py` recounts the saved results in [exam.jsonl](exam.jsonl) but can't rerun the engine. The rules I locked first are in [RULES.md](RULES.md), and the kinds are in [labels.md](labels.md).
