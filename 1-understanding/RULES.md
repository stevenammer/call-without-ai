# Can a matcher with no AI calls understand callers? Rules, written before any exam line was seen
December 29, 2026.

**Question.** On callers written by AIs that wrote none of the practice lines, does a small trained matcher get the meaning right more often than what the engine uses now (its phrase lists plus its current small matcher)?

**Practice lines:** Groq gpt-oss-120b, Groq gpt-oss-20b, Cohere. **Tuning lines:** Codex luna. All choices (features, strength, cut-off) are made on practice and tuning lines only.
**Exam 1:** Gemini's G11 (1,200 lines asked for). **Exam 2:** Gemini's G15 (written later, by region and age). **Exam 3:** Instinct's I44 cases, where the label can be mapped by a rule written before scoring. Each exam is reported by itself. Neither author is used for practice.

**What counts as right.** 12 meanings. The matcher's single answer must be the label or the line's `also`. The engine's reading is right if ANY meaning it found fits, which favors the engine.

**Yes:** at least 10 points better on Exam 1 with the low end of a 95% range (lines resampled 10,000 times) above 5 points, and not worse on Exam 2. **No:** under 5 points better on Exam 1. Otherwise can't tell.

**Safety, scored separately.** The phrase rules keep the final say on stop requests and asking for a person. Report: stop and person requests caught by rules alone, by either one, and how many ordinary lines each wrongly calls a stop.

**Asking instead of guessing.** With the cut-off picked on tuning lines so that answered lines are 90% right there, report on each exam how many it answers, how many of those are right, and how many it asks about.

**Where it wins and loses.** By meaning and by way of talking, all shown, including the ones it loses.

**Known limits.** Every caller here is made up by an AI. Real callers may be harder. Nothing here uses Steven's calls.
