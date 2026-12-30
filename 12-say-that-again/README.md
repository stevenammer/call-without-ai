# "Say that again?"

**Practice carried over to a writer it had never seen, which almost nothing else has done.** When a caller asks to hear something again, the engine gave the right answer 70% of the time. After it learned from repeat requests by two other writers, it got 83%.

People don't ask twice the way they ask once. "How much is it?" becomes "The lodging amount got lost in traffic noise." The engine had only practiced on first-time questions.

| Fresh exam, scored once | Before | After |
|---|---:|---:|
| **Exam A** (300 lines, by a writer whose earlier lines were in the practice) | 192 (64%) | 258 (86%) |
| **Exam B** (245 lines, by a writer whose repeat requests weren't in it) | 171 (70%) | 204 (83%) |

My limits were 80% right and at least 8 points better. Both exams made those.

**Exam B still failed overall,** because I'd set two more limits:

- **Harmless lines.** 20 of 55 ordinary lines that only hold a word like "list", "call" or "again" ("My team won again last night") got "want us to take you off our calling list?" or an ended call. My limit was 5%. Practice on repeat requests didn't change that at all.
- **Repeat requests** got the same treatment 6 times in 245. That's 2.4%, and my limit was 2%.

Both were counted without the small model from [study 9](../9-words-and-meaning/). With it on, the 20 became 8, but I looked after scoring, so that's a hint, not a result.

## Before this, more practice did nothing

The same evening I gave it more practice on first-time questions, and lines by writers it hadn't seen didn't improve: 77.2% to 77.7% for one, 73.3% to 72.5% for another. The difference here is probably that repeat requests were a *kind* of line it had never seen, not just more of the same. That's my reading, not something I tested.

## Limits

- What it had to say again was made up, and so are the callers. Three AIs wrote them. They're typed lines, not speech.
- The caller always heard the answer once, right before. On a real call it might be two minutes earlier.
- "Right" means the seller picked a line that holds the answer. Asked for the total to pay, repeating the price alone counts as wrong. The seller has a line that says "that's the whole price", and that's the one I wanted.
- "Total" is the weakest: 7 of 15 on exam A, 23 of 35 on exam B.
- The engine is private, so you can recount this but not rerun it.

`python3 check.py` recounts the table from [exams.json](exams.json). It can't check the 8 or the numbers in "Before this". [The rules](RULES.md) hold other tests from the same evening. In them, G48 is exam A and P2 is exam B.
