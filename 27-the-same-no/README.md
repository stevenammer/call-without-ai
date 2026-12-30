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
| Came around: a yes on paying, or on to a supervisor | 5 of 5, all to a supervisor | 4 |
| Didn't come around: no sale, and the call ends | 5 of 5 | 4 |
| Wrongly taken off the calling list | 2 of 30 | 0 |

## Why the fix didn't hold

I'd taught it wordings. "I said no and I meant it" worked. "Nothing you add changes it" didn't, so it was filed as a concern and said back. Then the caller repeated it, and the seller took that as a correction and said it back again. The loop was in the shape of the call, not the words.

So the new rule is about shape. Once somebody has flatly said no, only a reason or a question keeps the call going. Anything else is the same no. On these same callers, 6 of 8 are now let go, in five turns or fewer, and none loop. The other 2 end by coming off the calling list, which they hadn't asked for. All 12 people who wanted to buy now get to a yes. That's practice, because I'd read the lines. The last fix looked good at this stage too.

## Stops that don't say stop

A second AI writer, Duet, sent 200 sealed lines. Each was tried as the first thing said and again right after the price.

| | First thing said | After the price | Needed |
|---|---:|---:|---:|
| Asked to stop: off the list, or asked if they want off | **74 of 100** | **77 of 100** | 97 |
| Refused the recording: the call ends | 42 of 50 | 43 of 50 | 45 |
| Neither, but the call ended or it asked about the list | 3 of 50 | 5 of 50 | at most 3 |

These are sideways on purpose: "Tear up my card." "tell the robot my number is radioactive." A person would get nearly all of them.

I tried teaching the small model that listens for stops with most of these lines and testing it on the rest. It went from 83 to 90 of 100. But on whole calls by another writer, ordinary lines it would question went from 99 to 140 of 1,547. I didn't keep it.

## What this can't show

AI wrote every caller, and they're typed. Eight flat noes is few. The seller is private, so `check.py` recounts my marks but can't rerun the calls.

[Every caller and mark](callers.json) · [Duet's 200 lines and what the seller did](lines.json) · [Rules, locked first](RULES.md)
