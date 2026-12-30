# A trained reader for what the caller is asking about. Rules written before any line existed (Dec 29, 2026, 5 PM by the laptop clock)
**Idea:** the same no-AI word matcher, taught 24 kinds of question. Today word lists choose the answer.
**Practice:** two Codex writers (1,000 lines each) and Gemini's G22 (1,000). None sees another's lines. Settings are picked by training without one writer and testing on that writer.
**Exam:** 600 lines from a third writer (Codex sol), 20 per question kind and 120 that aren't questions. Not read by me. Scored once, at three places in a call: right after hello, after a price answer, in the middle of the script.
**A right reply, by kind:**
price, cashback_amount: discuss_price or price_regular. total: price_regular. included: included_clarity or discuss_price. dates: qualify_dates, answer_month_open, answer_month_closed, to_flex_windows. cancel: explain_terms. presentation: presentation_answer. who, number, real: answer_verification or the reason-for-the-call line. places: answer_places. charged: answer_no_charge. next: process_simple. ready: moves to booking. cashback_how, change_dates, hotel, payment, deadline, writing, access, party, eligibility, other: "I don't want to guess" with a person offered, or a person brought in.
A line's also_ok labels count too.
**Main number:** share of the 480 questions with a right reply, averaged over the three places, new minus today.
**Pass:** at least 15 points better, AND no more than 2% of questions get "take you off the list?" or an ended call, AND of the 120 non-questions, the share given a topic answer they didn't ask for goes up by no more than 3 points.
**Guess:** today 45%, new 68%. The non-question limit is the likeliest to fail.

**Note before any training:** both practice writers stopped early on one 1,000-line order (300 and 100 lines). Those lines are kept as practice, and the rest is ordered five labels at a time. The exam will be ordered the same way: 20 per kind, then 120 non-questions.

**Note, 5:05 PM, before any training:** Codex ran out of quota with 300 of the 600 exam lines written. I counted lines per label and read none. The rest is written by the same model after 7:38 PM. The reader is trained and frozen before then.

**Note, 5:10 PM, still before the exam is finished or read:** trained on two writers and tested on the third, the matcher gets 54 to 65% of labels right. I'm adding practice from three free writers (two Groq models and Cohere). None of them writes the exam.

**Note, 5:21 PM, before any exam line is scored or read:** the exam changes. Codex sol can't finish its 600 lines until its quota resets, so the exam is now a fresh sealed set of 600 lines from Dots (`T10_SEALED_TOPIC_EXAM.jsonl`), with the same labels, the same three places in a call and the same pass rules. Dots wrote none of the practice. Codex sol's 300 finished lines (15 question kinds, no plain talk) are scored once as an early look and settle nothing. The version that's scored is frozen by hash first.

**Note, 5:40 PM, after the early look:** on Codex sol's 300 lines the frozen version went from 35.2% to 44.8% right (+9.6), and 3.3% of questions still got the stop question or an ended call. Both would miss the pass rules. It settles nothing, as written above. I'm now reading those 300 lines, so they're practice from here on. The reader will be improved and frozen again before Dots' exam is scored, once.

**Note, 5:50 PM, before Dots' exam is scored:** the reader now uses separate bars for a question mark, asking words without one, and the rest. It was retrained on 8,102 practice lines (the 300 early-look lines included). With those 300 left out of training it got 35.0% to 56.9%, but I'd read them while tuning. Engine commit ad1057d, frozen in `FROZEN-t10.sha256`. New guess: gain of 17 points, list or ended 1.8%, plain talk up 3 points, so a coin flip on the last one.

## Result (scored once, Dec 29, 5:49 PM, engine ad1057d)
Right replies to questions 38.0% to 66.3% (passed the 15-point bar). List question or ended call on 3.8% of questions (limit 2%): **failed overall**. T10 is now practice. Next exam: Instinct's I73, unread, on engine 18a4d6a (`FROZEN-round3.sha256`).

## Round 3, rules written before I73 is downloaded (Dec 29, 2026, evening)
**Exam:** Instinct's I73, 600 lines, sealed. None of Instinct's lines trained the topic reader. (Its stop lines did train the stop hint.) Same labels, places and pass marks as before: 15 points better, list or ended at 2% or less of questions, plain talk up by 3 points or less.
**Before scoring:** a script drops any exam line that matches a practice line after lowercasing and removing punctuation, and reports how many. Nobody reads them.
**Frozen version:** the engine commit made after the full test suite passes, in `FROZEN-i73.sha256`.
**Guess:** 37% to 65%, list or ended 1.7%. A coin flip on the 2% limit.

## Round 3 result (scored once, Dec 29, 7:01 PM, engine 363b1b8)
Right 42.6% to 71.4% (+28.9): passed. List or ended 2.8% (limit 2%): **failed**. Plain talk 11.1% to 13.7%: passed. 17 lines dropped as matching practice. I73 is now practice.

## Round 4, rules written before I83 is downloaded (Dec 29, 2026, 8:25 PM)
**What changed:** The second exam and study 9's exam joined the practice lines, and a stop word rule now needs the learned hint to agree a little. Engine 425906b.
**Exam:** the third exam, 600 lines, sealed: over 75, not native English speakers, half-listening, and people who talk in fragments, 150 each. The same AI also wrote the second exam, so this isn't a new writer. It's new kinds of people from a writer the reader has now practiced on. That makes it easier than the second exam was.
**Same** labels, places and pass marks: 15 points better, list or ended at 2% or less of questions, plain talk up by 3 points or less. Lines matching practice are dropped by script. Scored once.
**Also reported, not part of passing:** the four kinds of people apart.
**Guess:** 38% to 70%, list or ended 1.5%, plain talk up 2.
