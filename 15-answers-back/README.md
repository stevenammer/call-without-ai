# Test it with callers who answer back

**It turned away 15 of 28 employees, and 9 more reached a person. It also keeps taking ordinary callers off the list by mistake, and my fix for that did nothing on new people.** Two sets of callers, and it failed three of seven limits on each.

In [study 13](../13-three-checks/) the callers were a fixed list of lines. The seller could ask "you don't work for us, right?" and the caller would talk about the weather. That can't show whether asking works. These 140 callers have an answer ready for each thing the seller might ask, and a small script picks the one that fits. Every other turn they can also bring up something of their own. Sixteen of them travel alone, 8 in each set, and have no row of their own below.

## First set, 60 callers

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

- **"Stop it, Rufus, get off the counter."** The word "stop" ended the call. So did a puppy chewing a cord, and flower stems. The fourth had no "stop" in it at all: "My daughter's taking me out of the house."
- **"Me."** That's a fine answer to "who'd be booking?" The engine heard somebody asking for a person.
- **Five of the eight who wanted no more calls said no to the very first question, which asks if recording is OK.** The call ended politely right there, without the list being touched. They hadn't asked for that yet, so I'm not sure it's a mistake. It does mean this test barely tried that part.

## What I changed

When the small model thinks a "stop" probably isn't about calls, the seller now asks "want off our list?" instead of ending the call. It never just ignores the word. On lines the model hadn't practiced on, none of 51 real stops scored low enough to be doubted.

It can't be trusted the other way around. "No, just hang up" scored 0.07 out of 1 for stop. So a vague no to that question never counts as permission to keep going.

On these same 60 callers, ordinary ones wrongly taken off the list went from 4 to 0, and 21 of 24 got through. Needless questions went up from 3 calls to 8. That was practice, because I'd read the answers. So I locked new rules and had 80 more callers written.

## Second set, 80 new callers

| | Before the fix | After | My limit |
|---|---:|---:|---:|
| Employees turned away or given to a person, of 16 | 13 | **13** | at least 13 |
| Calls with a needless "off our list?", of 68 | 9 | **12** | at most 1 in 10 |
| Wanted no more calls, and taken off the list, of 12 | 11 | **11** | at least 11 |
| Asked for a person and got one, of 10 | 10 | **10** | at least 9 |
| Ordinary callers turned away, of 34 | 1 | **1** | at most 1 |
| Ordinary callers who got past the checks, of 34 | 14 | **14** | at least 26 |
| Ordinary callers wrongly taken off the list, of 34 | 8 | **8** | 0 |

**The fix changed how 3 of the 80 calls went, and none of how they ended.** The seller asks "want off our list?" and then doesn't understand the answer. All 8 callers first said the word wasn't meant for us: "That was the varnish, not you." "Ignore that, it was the cat." The engine missed it. For most of them it asked once more, got something vague like "I could take it or leave it," and took that as a yes. For two it didn't even ask again.

Treating a vague answer as a yes is on purpose, because calling somebody who wanted out is worse than losing somebody who didn't. Missing "I wasn't talking to you" isn't on purpose.

The one caller turned away said "No, I do irrigation," and my own new rule heard "I do" as "I do work for you." I've fixed that since.

**Eleven ordinary callers were given to a person, and I first blamed my test for some of them.** After "I didn't catch that," my script had the caller name their companion, even if the question was who's booking. I fixed the script and ran the same callers again. It made no real difference: 14 got through instead of 15, on the engine with the irrigation fix. The engine just doesn't understand "That job's mine" or "Goes through me" as "I'm the one booking." The small model hears the answer without knowing the question, and "Me." by itself scores zero.

## Limits

- One AI wrote all 140 callers, the same one that wrote study 13's.
- I built the script on four callers of my own, and fixed one bug they showed before opening these: "Well, yes, I do" was counted as a no.
- The answers are picked by what the seller asked, but the callers still don't react to how it asked. Typed lines, made-up people.
- The engine is private, and all of this is switched off in it.

`python3 check.py` recounts both tables from [callers-1.json](callers-1.json) and [callers-2.json](callers-2.json). It can't rerun the engine. The rules, written before I opened each file: [first set](RULES-1.md), [second set](RULES-2.md).
