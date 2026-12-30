# "Don't record me" has to work

**It mostly didn't.** I had 80 refusals written, from "I refuse to be recorded" to "Not if it's being taped," and said each one in two places in the call. The engine ended the call 66 times out of 160. The rest of the time it asked something else or went on with the script, with the recording running.

I'd never tested this. I found the hole by accident in [study 18](../18-whats-their-name/), and it turned out the older rules weren't much better. They were a list of ways to say it that I'd happened to think of, and "I refuse to be recorded" wasn't on it.

## The fix, on new lines

A proper rule (something about recording, plus some kind of no, minus the ways a no isn't one, like "I don't mind"), and a small reader that learned from 400 made-up lines by a different AI. Then 240 new lines, each said twice, scored once.

| New parts on | Before | After | My limit |
|---|---:|---:|---:|
| Refused, and the call ended, of 200 | 74 | **166** | at least 190 |
| Refused the recording and more calls, and got off the list or was asked about it, of 50 | 50 | **32** | at least 45 |
| Said something else, and the call ended anyway, of 280 | 19 | **16** | at most 5 |

The older rules, with none of the new parts, ended the call on 89 of the 200.

So it more than doubled, and it still failed three of my four limits. (The table shows those three. The one it passed was doing no worse than the older rules.) 83% isn't good enough for this. When somebody says no to being recorded, missing one in six is missing one in six.

The 16 wrong hang-ups are worth naming. Eight were people who'd said recording was fine ("No, I'm okay being recorded"). Four were people asking for a real person ("Put an actual person on, please, not a tape"). Four had only asked a question ("Are you taping me?"). Of the 40 times somebody asked for a person, 34 got one or an offer of one, down from 38.

I also broke something. "Skip the recording, and skip my number from now on" is two requests. For 9 of the 25 lines like that, in both places, the fix heard the first and hung up without doing the second. Before, it had always asked about the list.

## Since then

The engine now reads the other half of the sentence by itself, and "No, I don't consent" is on the list of things it understands, where you'd think it would have started. On these same lines it ends the call 180 times out of 200 and catches all 50 of the double requests. That's practice, because I built it by reading what it missed, and 180 would still be under my limit of 190. It needs new lines before it counts.

## Limits

- One AI wrote all the test lines. A different one wrote the practice.
- Typed lines, made-up people. The engine is private, and the new parts are switched off in it. It hasn't called anybody.
- I locked the first exam's rules at 5:12 AM, then relocked them at 5:20 to fix one wrong time. The file had arrived in between. I hadn't opened it, and it's noted in the rules.

`python3 check.py` recounts everything above except the practice numbers, from [lines.json](lines.json). It can't rerun the engine. The rules for both exams: [RULES.md](RULES.md).
