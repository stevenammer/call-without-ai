# Does the matcher help once it's inside the call engine? Rules, written before any G12 line was scored
December 29, 2026, 2:30 PM ET. What I'd seen of G12: its label counts and one line ("Hello? Who's this?").

**What's new since the first test.** The first test asked whether the matcher names the meaning. This one asks what the engine does with it. The engine decides from matched phrases, and the older small matcher never added one, so "today" here means the phrase rules alone, because that's all that has ever moved a call.

**Setting, picked on the 480 tuning lines only:** phrase rules first. A stop, a person, an instruction, card digits, a price, a date and every other reading the matcher was never taught stay with the rules, and so does anything the rules read in 3 words or fewer. Otherwise the matcher decides at 0.40 or higher. From 0.30 to 0.40 the older reading stands if there is one. Below that, the call asks. If the matcher thinks it hears a stop or a request for a person, it can only make the call ask.

**Exam A, lines.** Every G12 line whose label is one of the 12 meanings. Each line ends up right, wrong, or asked. `also` does not exist in G12, so there is one right answer.
- **Yes:** at least 10 points more lines right than today, low end of a 95% range above 5 (whole calls resampled 10,000 times), and not more lines wrong than today by over 3 points.
- **No:** under 5 points more right, or over 6 points more wrong. Otherwise can't tell.

**Exam B, whole calls.** All 60 calls through the real engine, turn by turn, once each way, starting from the same opening. The caller's lines are fixed, so they don't react to what the engine says. That limits this to counting:
1. After a line labeled as a stop: did the engine end, ask about it, or go on selling?
2. After a line labeled as wanting a person: did it hand over, ask, or go on?
3. How many turns ask a clarifying question. More asking is a cost, and it's reported as one.
4. How many calls the engine ends before the caller has said no, stop, or asked for a person.
**Any** extra stop line the engine sells through, compared with today, blocks turning it on, whatever Exam A says.

**Limits.** AI-written callers, clean text, and Gemini also wrote the first two exams, so this isn't a new author. Nothing here uses Steven's calls.
