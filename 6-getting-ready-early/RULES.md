# Is the exact reply ready before the caller stops talking?
Written December 29, 2026, before running. No AI calls and no audio: the real rule engine, made-up callers.

**Why.** S45 dropped prediction because it couldn't NAME the next move. That isn't what preparing is for. This counts whether the exact words the engine ends up saying were already prepared.

**Cases.** Every point in the synthetic scripted calls where the caller speaks, crossed with callers' lines. Lines are written by AIs that didn't write the engine's phrase lists: (1) Groq and Cohere practice lines, (2) Codex tuning lines, reported apart. Same random draw for every method. The scripted callers' own lines are a third set.
**Methods.** A: prepare the engine's top guess before the caller speaks. B: its five guesses. C: after each new word, run the engine on the words so far and prepare that reply (newest replaces older). D: B plus C.
**Ready** means the final reply, word for word, was prepared at least T seconds before the caller's last word ends, at 2.7 words a second. T = 0.5, 1 and 2 seconds.
**Cost.** Different replies prepared per turn, and how many were thrown away.
**Yes for listening ahead:** C beats B by 10 points or more at T = 1 on both line sets, with the 95% range (calls' points resampled) above 0. **No:** under 5 points on both. Else can't tell.
**Limits.** Perfect hearing: real speech-to-text gets partial words wrong and arrives late, so C is a best case. Callers are invented. Lines are placed at points in a call where some wouldn't really be said.
