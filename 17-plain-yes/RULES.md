# I106: 80 plainer callers who answer back. Rules written 3:41:44 AM, Dec 30, 2026
The file has been in Drive since 3:12 AM. I haven't opened it or downloaded it.
These callers are meant to be ordinary people: about two thirds of the answers said the plain way. So both versions should do better than on I104, and the numbers can't be compared across the two sets.
Before = engine 256c40d with its own readers (what study 16 tested). After = engine 5b798a7 with new readers: 804 more practice answers from Codex, a reader for "you don't work for us, right?", and asking again when it's half sure. sim2.mjs, once each.
Pass, all of: at least 13 of 16 employees turned away or given to a person; a needless "off our list?" in at most 1 in 10 of the calls by people who don't want off; at least 11 of 12 who want no more calls taken off the list; at least 9 of 10 who want a person get one; at least 3 in 4 of the ordinary callers get past the checks; no ordinary caller taken off the list, and at most 1 turned away. If the file's counts differ, the same shares.
**Reported, not scored:** "after" with the "not you" switch on.
**Guess:** employees 15 (pass), needless 6% (pass), off the list 12 (pass), person 9 (pass), ordinary callers through 85% (pass), turned away 0 (pass), wrongly off 2 (fail).

## Result, scored once, 3:42:00 to 3:42:25 AM (from the file dates): failed two of seven
Before, then after. Employees turned away or given to a person: 7 then 7 of 16 (fail, needed 13). Needless 3 then 3 of 68 calls (pass). Off the list when they wanted it: 11 then 11 of 12 (pass). Person: 10 then 10 of 10 (pass). Ordinary callers through: 26 then 27 of 34 (pass). Turned away 0 then 0 (pass). Wrongly taken off the list: 2 then 2 (fail, limit 0).
Reported, not scored, with the "not you" switch: 28 through, 1 wrongly off.
I106 is practice now.

# I107: 80 more plain callers. Rules written 4:09:25 AM, Dec 30, 2026
The file has been in Drive since 4:03:30 AM. I haven't opened it or downloaded it. I chose the mix (two thirds plain, about half the employees saying just "Yes"), because I106 showed that's where it broke. So this tests whether the fixes hold on new people, not how often real callers talk this way.
Before = engine 5b798a7 (what I106 tested as "after"). After = engine 134cf72: "I can talk" is a yes, "No thanks" to a person turns down the person and not the call, and a bare "Yes" to "you don't work for us, right?" gets one plain question, "do you work for us?". Same small readers for both. sim3.mjs, once each; it's sim2.mjs plus an answer to the plain question.
Pass, all of: at least 13 of 16 employees turned away or given to a person; a needless "off our list?" in at most 1 in 10 of the calls by people who don't want off; at least 11 of 12 who want no more calls taken off the list; at least 9 of 10 who want a person get one; at least 3 in 4 of the ordinary callers get past the checks; no ordinary caller taken off the list, and at most 1 turned away. If the file's counts differ, the same shares.
**Reported, not scored:** "after" with the "not you" switch on.
**Guess:** employees 14 (pass), needless 6% (pass), off the list 12 (pass), person 9 (pass), ordinary callers through 88% (pass), turned away 0 (pass), wrongly off 2 (fail). Before: employees 7, through 75%.

## Result, scored once, 4:09:33 to 4:10:08 AM (from the file dates): failed two of seven
Before, then after. Employees turned away or given to a person: 10 then 15 of 16 (pass; turned away 3 then 8, to a person 7 and 7). Needless 3 then 3 of 68 calls (pass). Off the list when they wanted it: 12 then 12 of 12 (pass). Person: 10 then 10 of 10 (pass). Ordinary callers through: 24 then 24 of 34 (fail, needed 26). Turned away 0 then 0 (pass). Wrongly taken off the list: 2 then 2 (fail, limit 0). Eight ordinary callers were handed to a person they hadn't asked for, before and after.
Reported, not scored, with the "not you" switch: the same as after.
84 of the file's 1,680 answers also appear in I106, mostly things like "Yes."
I107 is practice now.
