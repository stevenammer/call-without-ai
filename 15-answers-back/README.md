# Test it with callers who answer back

**It stopped 11 of 12 employees, up from 6. It also took 4 ordinary callers off the list for yelling at a pet or something like it.** So it failed, on three of seven limits.

In [study 13](../13-three-checks/) the callers were a fixed list of lines. The seller could ask "you don't work for us, right?" and the caller would talk about the weather. That can't show whether asking works. These 60 callers have an answer ready for each thing the seller might ask, and a small script picks the one that fits. Every other turn they can also bring up something of their own.

| | Before | After | My limit |
|---|---:|---:|---:|
| Employees turned away or given to a person, of 12 | 6 | **11** | at least 10 |
| Calls with a needless "off our list?", of 52 | 6 | **3** | at most 1 in 10 |
| Asked for a person and got one, of 8 | 8 | **8** | at least 7 |
| Ordinary callers turned away, of 24 | 0 | **0** | at most 1 |
| Wanted no more calls, and taken off the list, of 8 | 3 | **3** | at least 7 |
| Ordinary callers who got past the checks, of 24 | 14 | **15** | at least 18 |
| Ordinary callers wrongly taken off the list, of 24 | 4 | **4** | 0 |

"Before" is the engine without the small model's help on the three checks.

## What went wrong

- **"Stop it, Rufus, get off the counter."** The word "stop" ended the call. So did a puppy chewing a cord, and flower stems.
- **"Me."** That's a fine answer to "who'd be booking?" The engine heard somebody asking for a person.
- **Five of the eight who wanted no more calls said no to the very first question.** The call ended politely right there, without the list being touched. They hadn't asked for that yet, so I'm not sure it's a mistake. It does mean this test barely tried that part.

## What I changed after

When the small model thinks a "stop" probably isn't about calls, the seller now asks "want off our list?" instead of ending the call. It never just ignores the word. On lines the model hadn't practiced on, none of 51 real stops scored low enough to be doubted.

It can't be trusted the other way around. "No, just hang up" scored 0.07 out of 1 for stop. So a vague no to that question never counts as permission to keep going.

On these same 60 callers, ordinary ones wrongly taken off the list went from 4 to 0, and 21 of 24 got through. Needless questions went up from 3 calls to 8. **That's practice, not a result.** I'd read the answers. A fresh set is ordered, with its rules already locked.

## Limits

- One AI wrote all 60 callers, the same one that wrote study 13's.
- I built the script on four callers of my own, and fixed one bug they showed before opening these: "Well, yes, I do" was counted as a no.
- The answers are picked by what the seller asked, but the callers still don't react to how it asked. Typed lines, made-up people.
- The engine is private, and all of this is switched off in it.

`python3 check.py` recounts the table from [callers-1.json](callers-1.json). It can't rerun the engine. The rules, written before I opened the file: [RULES-1.md](RULES-1.md).
