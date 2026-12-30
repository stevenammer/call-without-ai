# Specific questions, new writers. Written 02:33 PM, December 30, 2026. Both sets unread.
**Exam:** 25 postings by Cohere's command-a and 15 by Qwen 3.8, five questions each in their own words, two of five meant to have no answer in the posting. I haven't read any. A practice set by a third model showed these writers get their own keys wrong ("a parking space is provided", marked unanswered), so before scoring, Gemini 2.5 Flash checks each key without seeing my app's replies, and questions they disagree on are dropped. I report how many. I also report the undropped score.
**What is tested:** Interview Coach, version efb959b. Before = 584e121, which has the word rules only, no second check and no named things.
**Limits on the checked questions, for each writer:**
1. Says "The posting says" when the answer isn't there: at most 10%.
2. Right line shown, or no false claim: at least 80%.
3. Of the answers that are there, at least 65% quoted plainly.
**Guess:** 1: 18%, fails. 2: 70%, fails. 3: 60%, fails. The five practice postings scored 40%, 60% and 60% with their bad keys left in.

**Changed before scoring, 02:36 PM:** the first key check asked Gemini "is this key right?" It rejected 69 of 120 quoted keys and none of the 80 empty ones, which looked wrong. On the practice set it was mostly right: that writer's quoted keys often don't answer the question. But it let a bad empty key through. So now GPT-OSS 120B answers each question from the posting without seeing the key, and only questions where the two agree are kept. Nothing had been scored, and I still haven't read either set.

**Changed again before scoring, 02:58 PM:** GPT-OSS 120B ran out of its free daily calls after a handful of postings. Gemini 3 Flash does the same job instead, with the same instructions. Still nothing scored or read.

**Last change before scoring, 03:02 PM:** Gemini 3 Flash was too slow, so Gemini 3.5 Flash-Lite does the key check. On the five practice postings it kept 13 of 25 questions and dropped the bad keys I'd seen by eye. Nothing scored or read.

## Result, scored once 03:09 PM: FAIL
Checked keys (two different judges dropped nearly the same number, 52 of 125 and 30 of 75 by the one used):
| | Cohere before | Cohere after | Qwen before | Qwen after | Limit |
|---|---:|---:|---:|---:|---:|
| Claimed an answer that isn't there | 4 of 43 | 5 of 43 (12%) | 9 of 26 | 5 of 26 (19%) | 10% |
| Right line, or no false claim | 41 of 73 | 57 of 73 (78%) | 24 of 45 | 36 of 45 (80%) | 80% |
| Answers that are there, said plainly | 2 of 30 | 19 of 30 (63%) | 7 of 19 | 14 of 19 (74%) | 65% |
Unchecked keys: 14%, 57%, 36% for Cohere and 17%, 64%, 47% for Qwen. Guess: 18%, 70%, 60%, fails. Both sets are practice from here on.
