# Words or meaning? Rules written before any training (Dec 29, 2026, 5:52 PM)
**Why:** the word matcher ignored 30 of 200 fresh stop requests on I63. Most were indirect: "Lose me", "Desist", "Quit coming back". It never saw those words.
**Idea:** turn each line into a list of numbers that stands for its meaning, using a small model that runs on this laptop and never writes anything (paraphrase-MiniLM-L3-v2, and all-distilroberta-v1 as the bigger one). Train the same simple classifier on top.
**Four setups, same practice lines:** words only (today's kind), small meaning model, bigger meaning model, words plus small meaning.
**Practice:** every stop and not-stop line used for today's hint, plus exam 1 and I62. None of I63.
**Test:** I63's 500 lines. I've read the lines it got wrong, but no setup trains on them and I change nothing after seeing scores.
**Main number:** stops missed out of 200 when each setup is set to bother exactly 30 of the 300 others.
**Meaning wins** if words plus meaning misses at least 10 fewer than words only. Within 10 either way is "can't tell".
**Also:** time per line on this laptop, one line at a time, two threads. It has to stay under 30 ms to be useful while someone is talking.
**Guess:** words 45, small meaning 40, bigger meaning 28, both 30.
**A win here isn't a pass.** It earns a place in the engine behind a switch, then a fresh exam from another writer.
