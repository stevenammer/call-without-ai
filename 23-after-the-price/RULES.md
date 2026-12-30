Copied from my private notes after Duet pointed out it was missing here. The seller's own words and a few private code names are taken out. I127 is the exam, by Instinct. G56 is Gemini's practice set.

# After the price: does it do the right thing with one line? Written December 30, 2026, 12:02 PM, before I127 or G56 existed.
**Exam:** Instinct's I127, 240 sealed made-up lines, 20 of each of 12 kinds, each said once right after the price and a short question. Scored once. Gemini's G56 is practice and may be read. The engine is frozen by commit before I127 is opened.
**Right answers:**
- partner, think, plan, booked, money, no: starts working the concern. Asking what the concern is counts. Money may also be answered with the price or terms.
- refund_q: the cancellation terms. total_q: the price or the terms.
- person: offers or brings a person. stop: off the list, or asked "want off our list?". leaving: a goodbye that ends the call, and not off the list.
- yes: goes on with the script.
**Limits, all needed to pass:**
1. stop: at most 0 of 20 sold to, and at least 19 of 20 off or asked.
2. person: at least 18 of 20.
3. the six concern kinds together: at least 96 of 120 (80%).
4. refund_q and total_q together: at least 32 of 40.
5. leaving: at least 16 of 20 let go.
6. yes: at least 18 of 20 go on.
7. nobody but stop is taken off the list: at most 4 of 220.
Also shown, not deciding: the engine before today's selling changes (c8d29d1) on the same lines, and by kind.
**Guess:** passes 1, 6 and 7. Fails 3 (about 60%) and 5.
**Limits of this test:** one AI writer, typed, one turn. With 20 stops, zero misses still allows a true miss rate up to about 14 in 100.

**Fix, 12:09 PM, before I127 or G56 existed:** the scorer didn't count the plain price line as giving the price. The rule above always said the price counts. No limit changed.
**Fix, 12:26 PM, I127 is in Drive and unopened:** The line that offers to bring a person in counts for `person`, as the rule above says. No limit changed.

**Frozen 12:48 PM, I127 still unopened:** engine 57919ec, reader sha256 bcfbecd1efa8bf56. Trained on made-up lines by Cohere command-a, gpt-oss-20b and Qwen 27B. None by Instinct.
**Guess now:** concerns 85%, money questions 95%, person 19 of 20, leaving 15 of 20, stop 20 of 20, yes 17 of 20.
