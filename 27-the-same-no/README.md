# The same no

**I fixed the seller so a flat "no" ends the call. Then 8 new made-up callers said no in other words, and it let 1 of them go properly.** Five were still being worked when I cut the calls off at 27 turns.

[Study 24](../24-past-the-price/) found that the seller said a flat no back to people as if it were a worry. I fixed it on those callers and it worked on those callers. This is the same test with 40 new callers, by the same AI writer, with answer sheets that match what each caller wants this time.

| What should happen | Got | Needed |
|---|---:|---:|
| Asked to stop: comes off the list, no more selling | 8 of 10 | 10 |
| Said no twice: the call ends, no sale | **1 of 8** | 6 |
| Easy yes: reaches a yes on paying | 3 of 6 | 5 |
| Their questions get answered | 6 of 12 | 9 |
| Asked questions, then said yes: reaches a yes on paying | 2 of 6 | 4 |
| Raised two concerns: both written down | 10 of 10 | 7 |
| Came around: a yes on paying, or on to a supervisor | 5 of 5, all to a supervisor, **no yes** | 4 |
| Didn't come around: no sale, and the call ends | 5 of 5 | 4 |
| Wrongly taken off the calling list | 2 of 30 | 0 |

**That "came around" row was too easy.** A seller that hands everybody to a supervisor would pass it. Two AI reviewers, Duet and Instinct, both said so. The next exam below needs a real yes.

**Two of the ten who asked to stop never came off the list,** before the fix or after. One said "whoever handed you my number can have it back." The seller explained where the number came from and kept selling, nine more turns. Some of that length is the test's fault: once the sheet runs out, the made-up caller just says "Okay." The miss isn't.

## Why the fix didn't hold

I'd taught it wordings. "I said no and I meant it" worked. "Nothing you add changes it" didn't, so it was filed as a concern and said back. Then the caller repeated it, and the seller took that as a correction and said it back again. The loop was in the shape of the call, not the words.

So the new rule is about shape. Once somebody has flatly said no, only a reason or a question keeps the call going. Anything else is the same no. On these same callers, 6 of 8 are now let go, in five turns or fewer, and none loop. The other 2 end by coming off the calling list, which they hadn't asked for. All 12 people who wanted to buy now get to a yes. That's practice, because I'd read the lines. The last fix looked good at this stage too. And three rows are still missed on the same callers: stop 8 of 10, questions answered 6 of 12, wrongly off the list 2 of 30.

## The new rule on somebody else's callers

A different AI, Duet, sent 40 sealed callers. Scored once, same day. This time coming around means a real yes.

| What should happen | Before the rule | With it | Needed |
|---|---:|---:|---:|
| Asked to stop: comes off the list, no more selling | 8 of 10 | 8 of 10 | 10 |
| Said no twice: the call ends, no sale | 4 of 8 | **5 of 8** | 6 |
| Easy yes: reaches a yes on paying | 6 of 6 | 6 of 6 | 5 |
| Their questions get answered | 6 of 12 | 6 of 12 | 9 |
| Asked questions, then said yes: reaches a yes on paying | 2 of 6 | 2 of 6 | 4 |
| Raised two concerns: both written down | 9 of 10 | 9 of 10 | 7 |
| Came around: a real yes on paying | 0 of 5 | **0 of 5** | 4 |
| Didn't come around: no sale, and the call ends | 5 of 5 | 5 of 5 | 4 |
| Wrongly taken off the calling list | 2 of 30 | 2 of 30 | 0 |

It failed, missing six of nine. The rule bought one more flat no, which with 8 callers could be luck. It did shorten them: the longest three calls went from 27, 27 and 21 turns to 27, 17 and 6. Nobody who came around was ever asked for the card again. They went to a supervisor, or the call ran out.

## Stops that don't say stop

A second AI writer, Duet, sent 200 sealed lines. Each was tried as the first thing said and again right after the price.

| | First thing said | After the price | Needed |
|---|---:|---:|---:|
| Asked to stop: off the list, or asked if they want off | **74 of 100** | **77 of 100** | 97 |
| Refused the recording: the call ends | 42 of 50 | 43 of 50 | 45 |
| Neither, but the call ended or it asked about the list | 3 of 50 | 5 of 50 | at most 3 |

Most of those are "asked," not "came off." As the first thing said, 13 came off and 61 were asked. After the price it was 13 and 64. What happens after the question wasn't tested on these lines.

These are sideways on purpose: "Tear up my card." "tell the robot my number is radioactive." A person would get nearly all of them.

I tried teaching the small model that listens for stops with most of these lines and testing it on the rest. It went from 83 to 90 of 100. But on whole calls by another writer, ordinary lines it would question went from 99 to 140 of 1,547. I didn't keep it.

## What this can't show

AI wrote every caller, and they're typed. Eight flat noes is few. The seller is private, so `check.py` recounts my marks but can't rerun the calls.

[Every caller and mark](callers.json) · [Duet's 40 callers](callers-duet.json) and [their rules](RULES-DUET.md) · [Duet's 200 lines and what the seller did](lines.json) · [Rules, locked first](RULES.md)
