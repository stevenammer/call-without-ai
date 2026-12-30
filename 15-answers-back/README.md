# Test it with callers who answer back

**It catches employees now. It also keeps taking ordinary callers off the list by mistake, and my fix for that did nothing on new people.** Two sets of callers, and it failed three of seven limits on each.

In [study 13](../13-three-checks/) the callers were a fixed list of lines. The seller could ask "you don't work for us, right?" and the caller would talk about the weather. That can't show whether asking works. These 140 callers have an answer ready for each thing the seller might ask, and a small script picks the one that fits. Every other turn they can also bring up something of their own.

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

- **"Stop it, Rufus, get off the counter."** The word "stop" ended the call. So did a puppy chewing a cord, and flower stems.
- **"Me."** That's a fine answer to "who'd be booking?" The engine heard somebody asking for a person.
- **Five of the eight who wanted no more calls said no to the very first question.** The call ended politely right there, without the list being touched. They hadn't asked for that yet, so I'm not sure it's a mistake. It does mean this test barely tried that part.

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

**The fix moved the problem instead of solving it.** The call no longer ends on the word "stop". It ends one step later, when somebody gives a vague answer to "want off our list?" "You're okay." "I could take it or leave it." The engine treats any vague answer there as a yes. That's on purpose, because calling somebody who wanted out is worse than losing somebody who didn't. All 8 ended that way.

The one caller turned away said "No, I do irrigation," and my own new rule heard "I do" as "I do work for you." I've fixed that since.

**Some of the 11 ordinary callers given to a person are my test's fault.** When the seller says it didn't catch something, the script has the caller name their companion, even if the question was who's booking. A real person would repeat themselves. I haven't counted how many calls that spoiled.

## Limits

- One AI wrote all 140 callers, the same one that wrote study 13's.
- I built the script on four callers of my own, and fixed one bug they showed before opening these: "Well, yes, I do" was counted as a no.
- The answers are picked by what the seller asked, but the callers still don't react to how it asked. Typed lines, made-up people.
- The engine is private, and all of this is switched off in it.

`python3 check.py` recounts both tables from [callers-1.json](callers-1.json) and [callers-2.json](callers-2.json). It can't rerun the engine. The rules, written before I opened each file: [first set](RULES-1.md), [second set](RULES-2.md).
