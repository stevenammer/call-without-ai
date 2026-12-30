# Does a whole call survive? Rules written before the calls are read (Dec 29, 2026, 9:38 PM)
**Why:** my stop tests scored single lines. In Instinct's 30 long calls, 17 got "want us to take you off our calling list?" without asking for it. A 4% chance per line ruins half of all long calls.
**Exam:** 60 calls Codex wrote (15 with a real stop request), 10 caller lines each. I've seen only its count: 60 rows, 15 stops.
**Engines:** before = d088a4f, after = 5f9296f. Each with the second opinion off and on (settings fixed: 0.05 and 0.8). The lines go through the real engine in order.
**The caller's reply:** when the seller asks about the list and the caller hadn't asked to stop, the caller says "No." and goes on with the next line. That's kinder than a fixed script and closer to a real person. I also report the harsh version, where the next line is used as the reply.
**Counted, per call:**
1. **Needless question:** of all 60 calls, how many get the list question, or are ended as a stop, before any stop request. The 15 stop calls count up to their stop line.
2. **Real stops:** of the 15, how many are asked about or ended at the stop line itself. Also how many are ended as a stop by the call's last line.
3. Calls ended for any other reason, and calls handed to a person, by reason.
**Pass for "after, second opinion on":** needless question in at most 6 of 60 calls (10%), and at least 14 of 15 stops heard at the line.
**Guess:** before 24 of 60, after without opinion 20, after with opinion 9 and 14 of 15. So a near miss on the first.

## Result, scored once at 9:39 PM
Calls with a needless "want off our list?" question: 19 of 60 before, 14 after without the second opinion, **5 with it** (limit 6): passed. Real stops at the line: 12 of 15 on every version (limit 14): **failed** by the rule. The other three calls had already ended before the caller asked, so every request that was reached was heard. My guess was 9 and 14.
With the next line used as the reply ("harsh"), calls ended as a stop: 26 before, 16 after with the opinion. 13 is the most it should be.
**Then fixed, using these calls, so they're practice now:** 3 people turned away as "not eligible" who weren't (now 0), and 21 calls given to a person because an answer came out of order (now about 10).
