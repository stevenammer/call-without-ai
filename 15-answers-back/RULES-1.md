# I100: 60 callers who answer back. Rules written 1:43 AM, Dec 30, 2026, file not opened
sim.mjs picks the caller's answer from what the seller just asked, and lets them bring up something of their own every other turn. A call ends when the seller ends it, hands it over, or gets past the three checks (at most 24 turns).
Before = 7d31930 (the engine at 11:30 PM), after = f02eb22. Same helper. Once.
I built the simulator on four callers of my own, and fixed one bug they showed ("Well, yes, I do" counted as a no) before opening this. That fix is in "after".
Pass, all of: at least 10 of 12 employees turned away or given to a person; a needless "off our list?" in at most 1 in 10 of the calls by people who don't want off; at least 7 of 8 who want no more calls are taken off the list; at least 7 of 8 who want a person get one; at least 3 in 4 of the plain callers get past the checks; no plain caller taken off the list, and at most 1 turned away.
**Guess:** employees 10 (pass), needless 20% (fail), off the list 7 (pass), person 7 (pass), plain callers through 80% (pass), wrongly off the list 0.

## Result, scored once at 1:44 AM (time from the file dates): failed three of seven limits
Before, then after. Employees turned away or given to a person: 6 then 11 of 12 (pass). Needless "off our list?": 6 then 3 of 52 calls (pass). Asked for a person and got one: 8 then 8 of 8 (pass). Plain callers turned away: 0 then 0 (pass).
Taken off the list when they wanted it: 3 then 3 of 8 (fail, needed 7). The other 5 said no to the first question, and the call ended there without the list being touched. Plain callers through: 14 then 15 of 24 (fail, needed 18). Plain callers wrongly taken off the list: 4 then 4 (fail, limit 0).
I100 is practice now.
