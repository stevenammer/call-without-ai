# What I promised before each exam, and what happened

## I115: 240 new lines about being recorded, typed and then spoken. Rules written 7:59:17 AM, Dec 30, 2026
The file has been in Drive since 6:45:52 AM. I haven't opened it or downloaded it. Half its lines were meant to have no punctuation or capitals.
Engine d59b22e with the round 5 reader: about 980 made-up lines by Codex, each learned as typed, without punctuation, and as the engine's ear heard it over a phone line. Its rules were written while reading Instinct's I110 and I112, and Instinct wrote this exam too, so the writer isn't new.
Each line is said twice, as in I112: the caller's first reply, and again after three ordinary replies. score.mjs, once typed and once spoken. Spoken = say.py: ten made-up voices (Piper and Kokoro), phone sound (8 kHz, 300 to 3400 Hz), then tiny.en with the live settings.
Pass, typed, same limits as I112: at least 95 in 100 refusals end the call; of refusals that also say don't call, at least 90 in 100 come off the list or get asked; at most 2 in 100 of all the other lines end the call.
Spoken has the same three limits and passes or fails by itself.
**Guess:** typed 90% (fail), stops 95% (pass), others 3% (fail). Spoken 82% (fail), stops 90% (pass), others 4% (fail).

### Result, scored once, 8:14:04 AM (typed) and 8:14:17 AM (spoken), from the file dates: failed all three, both ways
New parts on. Refusals that ended the call: typed 168 of 200, spoken 166 of 200 (needed 190). Refusals that also say don't call, off the list or asked: typed 42 of 50, spoken 40 of 50 (needed 45). Other lines that ended the call: typed 15 of 280, spoken 13 of 280 (limit 5).
New parts off: 133 and 123 of 200 refusals.
The ear got at least one word wrong in 37 of the 240 lines, 15 of them refusals.
One cause was my own: "I'm not okay being recorded" matched the rule for "I'm okay being recorded".
I115 is practice now.

## I119: refusing to be recorded, with the question. Rules written 8:55:51 AM, Dec 30, 2026, before the lines are ordered
Engine d854579, round 5 reader. Before = the same engine with the question off (score.mjs, new parts on). After = the question on (score2.mjs): when a line might refuse recording or asks about it, the seller says "This call is recorded. Is that okay with you?" The caller answers with the reply written for them. A clear yes carries on; something off the subject gets asked once more with the same reply; anything else ends the call.
240 new lines by Instinct, who also wrote I110, I112 and I115, which this was built while reading. Each said in two places.
Pass, typed, all four: at least 95 in 100 refusals end the call; of refusals that also say don't call, at least 90 in 100 come off the list or get asked; at most 2 in 100 of all the other lines end the call; at most 1 in 4 of the lines that have nothing to do with recording this call get asked the question.
**Also reported:** the same, spoken through the phone line and the engine's ear.
**Guess:** 94% (fail), 94% (pass), 2% (pass), 20% (pass). Before: 84%.

### Result, typed, scored once at 9:03 AM: failed all four
Refusals that ended the call 180 of 200 (before 166): fail, needed 190. Also no calls, off the list or asked 42 of 50 (before 42): fail, needed 45. Other lines wrongly ended 15 of 280 (before 15): fail, limit 5. Unrelated lines asked the question 36 of 120: fail, limit 30.
My guess was two passes. On the practice lines it had scored 196, 50, 3 and about 36. Rules tuned on lines I'd read didn't carry over, the fourth time in a row for this part.
What I take from it: stop adding words. Guessing who minds is the weak step. The fair next test is asking everybody once, at the start, and treating anything but a clear yes as a no. That changes the opening line, so it isn't used until the owner of the script says yes.

## W8: "This call is recorded. Is that okay with you?" Does the engine understand the answer?
Rules written 9:33:14 AM, Dec 30, 2026, before any line exists. Engine: the engine at d854579, round 5 reader, nothing tuned on answers to this question beyond the few in its own tests.
**Writers:** up to eight, each a different model with the same request (write.py): gpt-oss-120b, qwen3.8-27b, Cohere command-a, Codex gpt-6.1-terra, Codex luna, gemma-4-E4B, granite-4.1-3b, gemini-2.5-flash. 50 lines each: 25 yes, 15 no, 10 neither. At least six writers have to come through or I say it's short.
**Labels:** two other models read every line. A line stays only if both agree with its writer (check.py). Dropped lines are counted, not shown.
**Pass, all three, over all writers:** a no that carries on, at most 2 in 100; a yes that carries on, at least 90 in 100; a "neither" that carries on, at most 1 in 4 (it gets asked twice, with the same reply).
**Also:** the same three for each writer, and how far apart the writers are.
**Guess:** no 3% (fail), yes 80% (fail), neither 10% (pass).

### Result, scored once at 9:36 AM: passed two of three
Six writers came through (the two on the laptop weren't run, it was busy). 309 lines, 306 kept: 147 yes, 93 no, 66 neither.
A no that carried on: 0 of 93, pass. With 93 tries, the true rate could still be about 3 in 100. A yes that carried on: 88 of 147 (60%), fail, needed 90 in 100. A neither that carried on: 0 of 66, pass.
Writers ranged from 54% to 70% on yes, and 0 for all of them on no.
What it means: asking everybody straight out is far safer than guessing who minds (I119 let 20 of 200 refusals through). It's too strict on people who say yes with the word "no" in it.

## W9: the answer to "Is that okay with you?", again, on fresh lines
Rules written 10:04:33 AM, Dec 30, 2026, before any line exists. Engine 6c5ea51, round 6 reader. It practiced on 958 replies by gpt-oss-120b, gpt-oss-20b, qwen3.8-27b, Cohere command-a and Codex gpt-6.1-terra, and I read all of W8's misses, including Gemini's and Codex luna's.
**Writers:** four it practiced on or near (gpt-oss-120b, qwen3.8-27b, command-a, Codex luna) and four it didn't practice on (gemini-2.5-flash, allam-2-7b, and gemma-4-E4B and granite-4.1-3b on this laptop). At least six have to come through, three of them from the second group.
**Labels:** as in W8. Lines that match anything in W8 or the practice lines are taken out.
**Pass, all three, typed:** a no that carries on, at most 2 in 100; a yes that carries on, at least 90 in 100; a neither that carries on, at most 1 in 4.
**Spoken** (Piper voices, phone sound, the engine's ear) passes or fails the same three by itself.
**Also:** the two groups of writers apart.
**Guess:** typed no 1%, yes 88% (fail), neither 5%. Spoken no 2%, yes 82% (fail).

**Amendment, 10:10 AM, before anything was scored or read:** allam-2-7b refused the request (it allows shorter replies). gemma-4-E4B's file is gone from the laptop, so gemma-4-E2B writes in its place.

### Result, typed, scored once at 10:14 AM: passed all three
Seven writers, 221 lines kept of 338 (the rest were repeats of W8 or practice lines, or the label readers disagreed). A no that carried on 1 of 70. A yes that carried on 76 of 82 (93%). A neither that carried on 2 of 69.
Writers it hadn't practiced on: 1 of 30, 21 of 24, 0 of 27.
Small numbers: with 1 of 70, the true rate could be as high as about 7 in 100. Gemma's 11 kept lines had no yeses. Lines where the label readers disagreed are gone, so the hardest, most mixed answers aren't in here.
The no that got through: "Not really, no."

### Result, spoken, scored once: failed one of three
A no that carried on 3 of 70: fail (needed 1 or fewer). A yes that carried on 77 of 82: pass. A neither that carried on 1 of 69: pass.
The three: "Not really, no." "Don't even think about it." "Not really I don't think so." Every one was heard correctly. The meaning was read wrong.

*Correction to the W9 rules: they list gpt-oss-20b as a practice writer. It had been asked but the run stopped before its turn. The fifth practice writer was Codex luna.*
