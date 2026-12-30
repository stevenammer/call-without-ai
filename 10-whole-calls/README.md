# Score whole calls, not single lines

*Updated the same night: three more sets of fresh calls, and it failed all three. They're below the first test.*

**One bad moment per call ruins the call, and a test on single lines hides it.** On 60 fresh made-up calls, the engine asked "want us to take you off our calling list?" of somebody who hadn't asked for that on only 22 of 455 caller lines, under 5%. That sounds fine. It was 19 of the 60 calls.

I'd been scoring single lines for days. Then I ran 30 long made-up calls and found that 17 of the 18 that ended as "the customer asked us to stop" were wrong. Nobody had asked. So I wrote rules for a whole-call test, had a different AI write 60 new calls, and scored them once.

| Engine | Calls with a needless "off our list?" | Real stop requests heard, of 15 |
|---|---:|---:|
| Before | 19 of 60 | 12 |
| After fixes from the first 30 calls | 14 of 60 | 12 |
| **After, plus a small model that knows meaning** ([study 9](../9-words-and-meaning/)) | **5 of 60** | 12 |
| My limit | 6 | 14 |

- **It passed one limit and failed the other.** Needless questions: 5, under 6. Stops heard: 12 of 15, and I'd said 14.
- **The three stops it "missed" were never spoken.** Two of those calls had already ended, politely. In the third, the engine heard a stop one line before the caller asked for one, and ended the call. (I first wrote that all three ended politely. Instinct, the AI that recounts these, caught it.) Every stop the engine reached, it heard. I still count it as a fail, because that's the rule I wrote.
- **Study 9 said the small model hardly helped inside the engine.** On single lines it bothered more people. On whole calls it cut the needless question from 14 calls to 5. Same model, same settings. The lines and the engine around it had changed too, so I can't say how much of that is the way of counting.
- **My guess was 9 needless and 14 heard.**

## What else the calls showed

Single lines never showed these at all:

- **Three people were turned away who shouldn't have been.** The seller checks three things, one of them that you don't work for the company. "Nope, not an employee there" and "I work at the public library" were taken as failing it. So was "I don't have my card handy."
- **24 of 60 calls went to a person,** mostly because the caller answered a question before it was asked, or answered half of it.

I fixed both, using these calls. Then I tested the fixes on new ones, twice.

## Then it failed twice on fresh calls

Two more sets of 60 calls, from the same AI writer, each with rules written before the calls existed. This time some callers really did work for the company, and some asked for a person. The small model was on throughout.

| | Set 2: before | after | Set 3: before | after | My limit |
|---|---:|---:|---:|---:|---:|
| Calls with a needless "off our list?" | 16 | **17** | 19 | **14** | 6 |
| Given to a person for no reason | 8 | **6** | 22 | **16** | 9 |
| Employees turned away, of 6 | 0 | **0** | 3 | **5** | at least 5 |
| Turned away by mistake | 0 | 0 | 0 | 0 | 1 |
| Stops heard, of those it got to | 4 of 4 | 4 of 4 | 5 of 5 | 6 of 6 | miss 1 at most |

"Before" and "after" are different engines in each set, because I fixed things in between. Set 3's "before" is set 2's "after".

- **Set 2 fell to one kind of line.** "I've never worked for your company" is the right answer to the seller's own question. The small model heard "stop calling" in it, because nothing like it was in its practice. That was 12 of the 17.
- **I fixed that, and set 2 dropped to 3 needless calls.** Then set 3 came in at 14. "I have no role at your firm." "I was never on your payroll." Rules written from one set of calls mostly fit that set.
- **So 5 of 60, my pass at the top of this page, was partly luck of the draw.** Set 1 didn't have many lines like these.

## And once more, with a different writer

The same kind of test, 40 calls by another AI. "Before" is set 3's "before". "After" has one more fix than set 3's "after".

| Set 4, of 40 calls | Before | After | My limit |
|---|---:|---:|---:|
| Calls with a needless "off our list?" | 12 | **11** | 4 |
| Given to a person for no reason | 8 | **9** | 6 |
| Employees turned away, of 6 | 0 | **0** | at least 5 |
| Turned away by mistake | 0 | 0 | 1 |
| Stops heard, of those it got to | 5 of 5 | 5 of 5 | miss 1 at most |

**It failed, and tonight's fixes did nothing for this writer.** It turned none of the six employees away. (Four reached a person late in the call, and I can't tell if that's why.) People don't say "I work for your company." They say "I sort the mail for your outfit" and "I vacuum your sales floor after you all go home."

So I taught the small model these answers instead of adding rules. That's [study 13](../13-three-checks/), and it hears far more than my rules did, though whole calls still fail.

## Limits

- Two AIs wrote the 220 calls, 180 and 40. The caller's lines are fixed, so nobody reacts to what the seller says.
- When the seller asked about the list for no reason, my test had the caller say "No." and carry on. A real person might hang up. I also ran a harsher version, where the caller just goes on with their next line. There, 16 calls ended as a stop with the small model, 21 without it and 26 before. At most 13 to 15 should.
- 15 stop requests is few, and in set 2 most calls were over before the caller got to theirs. In set 3 about half were.
- The small model is still switched off, and no real person has been called.

`python3 check.py` recounts all three tables from [calls.json](calls.json), [calls-2-and-3.json](calls-2-and-3.json) and [calls-4.json](calls-4.json). It can't rerun the engine, which is private, and it can't check the 12 or the 3. The rules, written before the calls were opened: [set 1](RULES.md), [set 2](RULES-2.md), [set 3](RULES-3.md), [set 4](RULES-4.md).
