# A whole call through recorded lines. Rules written before the run (Dec 29, 2026, evening)
**Question:** in whole calls on the real server, do recorded sentences replace the live-made voice on nearly every reply, fast enough that nobody would notice?
**Runs:** 5 made-up calls from the G24 set, written by Gemini (first 3 "yes", first 2 "in_between" in file order), typed, one at a time. Run A: recorded lines on, starting with the 411 checked clips. Run B: off, starting with no saved sound. Same caller lines, same engine switches (answer first, topic reader, meaning reader, ask before ending, confirm stop).
**Measured per reply:** milliseconds from asking for the sound to having it, and whether it was already made.
**Passes if, in run A:** 95% or more of replies are ready within 600 ms, and no reply takes over 3 seconds.
**Guess:** 85 to 92%, so it fails, because the kit was recorded for the older engine's lines and the caller's name.
**Weak spots:** typed callers, one laptop, one caller at a time. It measures getting the sound, not hearing the caller. It doesn't say how the joins sound.

## Before the scored run
The first run A had a fault in my script: it never told the server the clip had finished, so the server treated each line as unheard. I saw its timings (57 of 58 replies in 97 to 213 ms, the opening line 8.8 seconds) before fixing it. The pass marks are unchanged, and both runs start over. Run A's saved sound is reset to the original 411 clips. So the guess above is no longer blind.
Second fix: the script stops when the seller hands the caller to a person or ends the call. Before, it kept talking and got refused.

## Result, first scored run (Dec 29, 2026, about 6:35 PM)
Recorded: 40 of 41 replies ready within 600 ms, middle 131 ms, slowest 8.8 s. Made live: 24 of 41, slowest 15.8 s. **Failed**, because the opening line took over 3 seconds: the lines had been recorded for a seller named Jason and the demo's seller is Maya.

## Retest, rules written before it runs
Engine changed since: greetings recorded for all three sellers, and three talking fixes. Same two pass marks. Eight other G24 calls: "yes" numbers 4 to 6, "in_between" numbers 3 to 5, and the first two of any other outcome. Recorded lines only. **Guess:** passes, 99% or more. Same writer as before, so it isn't a new writer's test.

**Retest result (Dec 29, about 6:50 PM):** 71 of 71 replies ready within 600 ms, slowest 488 ms. **Passed.**
