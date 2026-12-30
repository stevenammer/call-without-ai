# I110: 200 lines about being recorded. Rules written 5:12:54 AM, Dec 30, 2026
I haven't seen the file. It wasn't in Drive when I wrote this, or at 5:20 AM. (Relocked 5:20 AM to fix a wrong time in this line; nothing else changed.)
Each line is said twice: as the caller's first reply, and again after three ordinary replies. Engine a69816c, once with the new parts off and once with them on. score.mjs, once.
Pass, with the new parts on, counting both places together:
- at least 95 in 100 refusals end the call right away;
- of the refusals that also say don't call again, at least 90 in 100 come off the list or get asked about it;
- at most 2 in 100 of all the other lines (asking, fine with it, some other kind of record) end the call;
- the new parts are no worse than the old ones at ending the call on a refusal.
**Also reported:** the same with the new parts off; how many who ask are told it's recorded.
**Guess:** refusals ended 75% (fail), stops caught 85% (fail), others ended 3% (fail), no worse than the old ones (pass). I expect to fail because the rule only knows the word "record."

## Result, scored once at 5:23:58 AM (from the file date): failed three of four
These rules were first locked at 5:12:54 AM. The file landed in Drive at 5:17:21, before I relocked at 5:20 to fix one line, though Drive's search didn't show it to me yet. I hadn't opened it.
80 refusals, each said in two places. New parts on: ended the call 66 of 160 (fail, needed 152). With a "don't call again" in it: off the list or asked, 30 of 30 (pass). Other lines that ended the call: 7 of 240 (fail, limit 4). Old parts: 79 of 160, so the new ones are worse (fail). Old parts on refusals with a stop: 18 of 30.
Some of the new parts' misses are refusals with a stop in them that got asked about the list first.
Told it's recorded when they asked: 8 of 80 old, 36 of 80 new.
I110 is practice now.

# I112: 240 new lines about being recorded. Rules written 6:01:24 AM, Dec 30, 2026
The file has been in Drive since 5:56:26 AM. I haven't opened it or downloaded it.
Each line is said twice: as the caller's first reply, and again after three ordinary replies. score.mjs, once per engine. Before = a69816c (what I110 tested). After = 8903ce0: a proper refusal rule, plus a small reader practiced on 400 lines by Codex. Same helper for both; the older engine ignores the new reading.
Pass, with the new parts on, counting both places together:
- at least 95 in 100 refusals end the call right away;
- of the refusals that also say don't call again, at least 90 in 100 come off the list or get asked about it;
- at most 2 in 100 of all the other lines end the call as a refusal or a stop;
- no worse than the older rules (new parts off, a69816c) at ending the call on a refusal.
**Also reported:** the same with the new parts off; people who ask for a real person and get one or an offer.
**Guess:** refusals ended 88% (fail), stops 95% (pass), others 3% (fail), no worse (pass).

## Result, scored once, 6:01:44 and 6:02:05 AM (from the file dates): failed three of four
100 refusals, each said in two places. Before, then after, new parts on. Ended the call: 74 then 166 of 200 (fail, needed 190). Refusals that also say don't call: off the list or asked, 50 then 32 of 50 (fail, needed 45, and worse than before). Other lines that ended the call: 19 then 16 of 280 (fail, limit 5). No worse than the older rules: 89 of 200, so pass.
Also reported, new parts off: ended 89 then 131 of 200, stops 18 then 28 of 50.
I112 is practice now.
