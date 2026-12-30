# Can plain arithmetic understand callers?

**Yes, on one AI writer's made-up callers.** A small trained matcher got 65.8% and 71.3% right on two exams. The old engine got 47.3% and 48.0%. The matcher makes no AI call while the caller waits: it looks up pieces of words, adds, and picks the biggest number.

It was worse on dates in both exams, and worse on price in the first.

| Exam | Lines | Old engine | Trained matcher | Gain in points (95% range) |
|---|---:|---:|---:|---:|
| 1 | 1,193 | 564 (47.3%) | 785 (65.8%) | 18.5 (15.2 to 22.0) |
| 2 | 600 | 288 (48.0%) | 428 (71.3%) | 23.3 (18.7 to 28.0) |

The rule, locked first, was at least 10 points on exam 1 with the low end above 5, and no loss on exam 2.

Three AI writers made the practice lines. Gemini wrote both exams, so they came from one writer. The engine got credit if any meaning it found fit. The matcher had to pick the label or an allowed alternative.

This doesn't show how it handles real callers. Still, about a third of lines are wrong, so it can't run a call by itself.

Run `python3 check.py` to recount the table from the saved answers. The old engine is private, so its right and wrong marks can't be rechecked. The rules also planned a third exam, a stop-and-person check and a breakdown by style. Those aren't on this page. Run `python3 retrain.py`, which needs numpy, to train the matcher again from the practice lines.
