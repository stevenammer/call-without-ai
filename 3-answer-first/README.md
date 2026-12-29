# Does it help to answer the caller before going back to the script?

**Yes, but by about 11 points, not the 29 I first counted.** My first score gave credit for an honest “I don't know.” Take that credit away and answered replies went from 22.6% to 33.2%. The new version had three changes at once: the trained matcher, asking before ending a call, and answering first. So I can't say how much came from answering first alone.

It may be worse on lines without a question mark. Only 20 callers had those in both versions, so I can't tell yet.

| Measure | Before | New | Change, 95% range |
|---|---:|---:|---:|
| Answered, excluding “I don't know” | 22.6% | 33.2% | +10.6 (3.2 to 17.7) |
| Original score | 22.6% | 51.8% | +29.2 (19.9 to 38.2) |
| Hung up without what they wanted | 70 of 96 | 46 of 96 | -25.0 (-36.5 to -12.5) |
| Original score, 16 unread callers | 42.7% | 52.1% | +9.4 (-13.5 to 30.2) |
| Original score, lines without a question mark | 52.5% | 40.0% | -12.5 (-37.5 to 12.5), 20 callers |
| Unapproved lines counted unanswered | 22.6% | 32.0% | +9.4 (1.8 to 16.4) |

I planned 96 made-up callers, each trying both versions. One caller hung up before saying anything in both versions, so the answer scores cover 95. AI played the callers and separately marked replies without seeing the version. I averaged replies per person and left people missing either version out. The ranges resample people 10,000 times with Python's `random.Random(2026)`, in first-seen order. Order can move a range by about 0.3 points. Five new kinds of seller line weren't approved. Three ordinary callers were wrongly taken off the list.

The bundle passed the main bar under its written rules, which allowed “I don't know” as an answer. The 16 unread callers alone don't show a clear gain. This doesn't predict how real people will respond. Run `python3 check.py` to recalculate the table from [replies.jsonl](replies.jsonl) and [calls.jsonl](calls.jsonl). The reported three wrong removals and the full rule verdict aren't independently checkable from that file.
