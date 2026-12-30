# Score whole calls, not single lines

**One bad moment per call ruins the call, and a test on single lines hides it.** On 60 fresh made-up calls, the engine asked "want us to take you off our calling list?" of somebody who hadn't asked for that on only 22 of 455 caller lines, under 5%. That sounds fine. It was 19 of the 60 calls.

I'd been scoring single lines for days. Then I ran 30 long made-up calls and found that 17 of the 18 that ended as "the customer asked us to stop" were wrong. Nobody had asked. So I wrote rules for a whole-call test, had a different AI write 60 new calls, and scored them once.

| Engine | Calls with a needless "off our list?" | Real stop requests heard, of 15 |
|---|---:|---:|
| Before | 19 of 60 | 12 |
| After fixes from the first 30 calls | 14 of 60 | 12 |
| **After, plus a small model that knows meaning** ([study 9](../9-words-and-meaning/)) | **5 of 60** | 12 |
| My limit | 6 | 14 |

- **It passed one limit and failed the other.** Needless questions: 5, under 6. Stops heard: 12 of 15, and I'd said 14.
- **The three stops it "missed" were never spoken.** Those calls had already ended, politely, before the line where the caller asks. Every stop the engine reached, it heard. I still count it as a fail, because that's the rule I wrote.
- **Study 9 said the small model hardly helped inside the engine.** On single lines it bothered more people. On whole calls it cut the needless question from 14 calls to 5. Same model, same settings. The lines and the engine around it had changed too, so I can't say how much of that is the way of counting.
- **My guess was 9 needless and 14 heard.**

## What else the calls showed

Single lines never showed these at all:

- **Three people were turned away who shouldn't have been.** The seller checks three things, one of them that you don't work for the company. "Nope, not an employee there" and "I work at the public library" were taken as failing it. So was "I don't have my card handy."
- **24 of 60 calls went to a person,** mostly because the caller answered a question before it was asked, or answered half of it.

Both are fixed since, using these calls, so I can't use them to say how well. A new set is being written.

## Limits

- All 60 calls were written by one AI. The caller's lines are fixed, so nobody reacts to what the seller says.
- When the seller asked about the list for no reason, my test had the caller say "No." and carry on. A real person might hang up. I also ran a harsher version, where the caller just goes on with their next line. There, 16 calls ended as a stop with the small model, 21 without it and 26 before. At most 13 to 15 should.
- 15 stop requests is few.
- The small model is still switched off, and no real person has been called.

`python3 check.py` recounts the table from [calls.json](calls.json). It can't rerun the engine, which is private. [The rules](RULES.md), written before the calls were opened.
