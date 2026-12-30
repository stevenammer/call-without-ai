# Gemini's G39 (asking for a person) and G37 (asking again), on engine 96a4299. Rules written after seeing 6 lines of each, before any score (Dec 29, 2026, 9:05 PM)
Every line goes through the real engine at two places: right after hello, and mid script. All switches the demo would use are on, second opinion off.
**G39.** Wanted a person: right if the seller hands off, offers a person, or ends the call to do it (moves with handoff, or the words of a person offer). Didn't want one: wrong if it hands off. **Pass:** at most 5% of the 200 wanting a person missed, at most 2% of the rest handed off.
**G37.** The caller heard the answer once, then asks again. First they ask the plain question for that topic, then the line. Right if the reply is one of the replies RULES.md in topic-reader lists for that topic. **Pass:** 80% right, and at most 2% "take you off the list?" or an ended call.
**Guess:** G39 12% missed, 3% wrongly handed off. G37 70% right.

## Result on G39 and G37 (9:06 PM), scored once on 96a4299
G39 failed badly: 25% of requests for a person missed, 5% of the rest handed off, and 47.5% of the rest got "take you off our calling list?" or an ended call. G37 failed: 76% to 77% right, 4.5% list or ended.
Cause: one reader flags any line with "person" as "may want a human", and the engine answered every such flag with the calling-list question. Fixed in d088a4f. On the same lines, now practice: 1% missed, 0 wrongly handed off, 1.5% list or ended.
## I89, sealed. Rules written before it exists (9:10 PM), engine d088a4f
Same scoring as G39 (score.mjs, I89 in place of g39.jsonl). **Pass:** at most 5% of the requests missed, at most 2% of the rest handed off, at most 5% of the rest asked about the list or ended. I'll also run the engine from before the fix (96a4299) on it, for the comparison.
**Guess:** 12% missed, 3% handed off, 6% list or ended. It fails, but by a lot less.
## I90, sealed (asking again). Rules written before scoring (10:09 PM), engine 795abf3, and d088a4f for the before number
Same scoring as G37: first the plain question for what they'd already heard, then the line. **Pass:** 80% right on the lines with a topic, at most 2% of them asked about the list or ended. For the 60 lines marked none: at most 5% asked about the list or ended. **Guess:** 74% right, 3%, 10%.

## I89 result, scored once at 10:11 PM: failed
Requests for a person missed: 44.5% on 96a4299, 25.5% on d088a4f (limit 5%). Others handed off: 15.0% to 13.5% (limit 2%). Others asked about the list or ended: 13.0% to 3.0% (limit 5%, the only part that passed). On Gemini's lines, which I wrote the rules from, it missed 1%. I89 is practice now.
## I90 result, scored once at 10:11 PM: failed
Right 64.3% mid script (limit 80%), 63.9% before. List or ended 2.0% (limit 2%), 3.3% before. "None" lines asked or ended 14.5% (limit 5%), 18.2% before. "Total" was right on 1 of 43. I90 is practice now.

## P1 (asking for a person, third writer: Codex). Rules written 10:20 PM, before opening it
Engine 7471a53, against d088a4f. Same limits as I89: at most 5% of requests missed (neither handed over nor offered), at most 2% of other lines handed over, at most 5% of other lines asked about the list or ended. **Also:** the meaning model as a helper (trained on G39, I89 and half the ordinary lines; at 0.5 or more it only adds an offer). It earns its place if it cuts the misses by a third or more and adds offers on at most 3% of the other lines.
**Guess:** 12% missed, 3% handed over, 2% list or ended: fail. The meaning model halves the misses but adds 5% offers.

## P1 result, scored once at 10:29 PM
Rules on the new engine: missed 15.5% (limit 5%), wrongly handed over 0% (limit 2%), list or ended 7.5 to 8% (limit 5%): **failed**. The engine before (d088a4f): 17.5%, 12.5%, 8.5 to 9%. **The meaning model earned its place:** the rules' misses fell from 30 to 4 of 200, with 3 of 200 needless offers (limit 3%). That's counted beside the engine, not inside it.
**Wired in, on the same lines, so practice:** first 20 of 200 missed, because a weak stop hint or a topic guess won. After a fix, 11 (5.5%), 0 wrongly handed over, 5.5% list or ended.

## G48 (asking again, tired or driving people), unopened. Rules written 11:13 PM
Before = 843dfa0, after = 5ef7b9f (the same engine plus training on G37, I90, I83). Scored like I90. **Pass:** after is at least 80% right and at least 8 points over before; at most 2% asked about the list or ended. **Guess:** 72% before, 86% after, 1%. Gemini also wrote G37, which is in the training, so this is the easy half of the question; a new writer's exam comes after.

## G48 result, scored once at 11:14 PM: passed
Mid script 64.0% before, 86.0% after (limit 80%, and 8 points). List or ended 2.0% before, 1.3% after (limit 2%). None of the lines were in the training, and one was close to one. Weakest: the total to pay, 7 of 15.

## P2 (asking again, a writer the engine has never trained on for this: Codex). Rules written 11:13 PM, before it exists
Before = 843dfa0, after = 5ef7b9f. **Pass:** at least 80% right and 8 points over before, at most 2% of those asked about the list or ended, at most 5% of the "none" lines. **Guess:** 62% before, 80% after, 2%, 9%: a near miss on the last one.

## P2 result, scored once at 11:24 PM: failed, with the main gain real
Mid script 69.8% before, 83.3% after (limits 80% and 8 points: passed). List or ended on those: 6 of 245, 2.4%, both engines (limit 2%: failed). "None" lines asked or ended: 20 of 55, 36.4%, both engines (limit 5%: failed badly). Scored without the small model, as written. P2 is practice now.
