# opal peaches and all

**Take away the punctuation and it falls apart.** On 80 new callers written the way speech-to-text might print them, 12 of 34 ordinary callers got past the opening checks. The cleanest comparison is in [study 18](../18-whats-their-name/): the same 34 people got through 32 times with their punctuation, 12 without commas and 8 with no punctuation or capitals. This page asks whether more practice fixes that, on new people.

In [study 18](../18-whats-their-name/) I found out my name rule was leaning on the comma. So the small readers practiced again, this time learning every practice answer three ways: as written, without commas, and with no punctuation or capitals at all. Then I had new callers written with none of it. "opal, peaches and all" becomes "opal peaches and all," which could be a person or a grocery list.

| | Before | After | My limit |
|---|---:|---:|---:|
| Employees turned away or given to a person, of 16 | 16 | **16** | at least 13 |
| Wanted no more calls, and taken off the list, of 12 | 12 | **12** | at least 11 |
| Asked for a person and got one, of 10 | 9 | **9** | at least 9 |
| Ordinary callers turned away, of 34 | 0 | **0** | at most 1 |
| Ordinary callers who got past the checks, of 34 | 7 | **12** | at least 26 |
| Calls with a needless "off our list?", of 68 | 5 | **5** | at most 1 in 10 |
| Ordinary callers wrongly taken off the list, of 34 | 4 | **4** | 0 |

It passed five limits and failed two. The five it passed are partly because it gives up safely: 16 ordinary callers and 11 of the 16 employees were handed to a person when it couldn't work out an answer. That's better than guessing. It's also not much of a salesperson.

## The other question I had

In [study 17](../17-plain-yes/) nobody without the job ever answered "you don't work for us, right?" with "Yes." Here, ten did, meaning "that's right, I don't." None of them was turned away as an employee, but that's not the whole story: 3 got through, 4 went to a person, 1 call ended politely, and 2 were taken off the list by mistake, which is half of the 4 wrong removals. But only 4 of the 10 got as far as the plain follow-up question, so that's still a small test.

## What a real call looks like

I don't know yet. The speech-to-text in this engine does add punctuation, though not always the right kind. It also mishears words, so a real call could do worse than this page, not just better. The next honest step is to say these lines out loud and see what comes back.

## Limits

- One AI wrote all 80 callers, the same one as in studies 13 and 15 to 18.
- "Before" and "after" differ in the readers and in one rule about names. I didn't score them apart.
- Typed lines, made-up people. The engine is private, and all of this is switched off in it.

`python3 check.py` recounts the table and the ten from [callers.json](callers.json). It can't rerun the engine. The rules, written before I opened the callers: [RULES.md](RULES.md).
