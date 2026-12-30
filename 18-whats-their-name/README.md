# "What's their name?" "Opal, peaches and all."

**This was the biggest gain for ordinary callers on whole calls so far, and it depends on commas.** Ordinary callers who got past the opening checks went from 16 to 27 of 34. Employees turned away went from 8 to 14 of 16. (The table counts turned away or given to a person together, which was 15 both times.) It still failed two of my seven limits, and looking into the failures turned up something worse.

The seller asks who's coming on the trip and what their name is. In [study 17](../17-plain-yes/) people answered the way people do, with a name and whatever else was on their mind. The engine knew "Opal." It didn't know "Opal, peaches and all," so it asked again, gave up, and handed a perfectly good customer to a person.

The main fix is one rule. Right after that question, a first word that isn't an everyday opener, followed by a comma, is a name, unless the small model is nearly certain it isn't one. On earlier callers' answers, all 167 names scored above the cutoff I picked.

Two smaller fixes went in with it: "Just my wife" now counts after an earlier miss, and "No, leave it" keeps somebody on the list. I didn't score the three apart.

## Whole calls

80 new callers with names from many backgrounds, scored once.

| | Before | After | My limit |
|---|---:|---:|---:|
| Employees turned away or given to a person, of 16 | 15 | **15** | at least 13 |
| Wanted no more calls, and taken off the list, of 12 | 12 | **12** | at least 11 |
| Asked for a person and got one, of 10 | 7 | **7** | at least 9 |
| Ordinary callers turned away, of 34 | 1 | **1** | at most 1 |
| Ordinary callers who got past the checks, of 34 | 16 | **27** | at least 26 |
| Calls with a needless "off our list?", of 68 | 6 | **6** | at most 1 in 10 |
| Ordinary callers wrongly taken off the list, of 34 | 3 | **3** | 0 |

The employee row looks flat and isn't. Before, 8 were turned away and 7 were dumped on a person. After, it was 14 and 1. Ordinary callers handed to a person they never asked for went from 12 to 1. None of the 8 people travelling alone got through as if somebody were coming, though only a couple of their answers would have tested that. None got through at all, before or after: today the engine hands solo travellers to a person.

The last row counts ordinary callers. Two more people who hadn't asked were also taken off the list: one travelling alone, and one who had said "I'd rather speak with an actual representative." That makes 5 of the 68 who didn't want off.

## Take the commas out and most of it goes away

These callers are typed, and typed people come with commas. So after scoring, I ran the same 80 again with the commas removed, and once more with no punctuation or capitals. This used the newer engine, with the fixes below.

| Ordinary callers who got past the checks, of 34 | |
|---|---:|
| As typed | 32 |
| No commas | **12** |
| No punctuation or capitals | **8** |

My name rule was leaning on the comma. On a real phone call, the software that turns speech into text decides whether there is one. Most of the rest get handed to a person, which is the safe way to fail, but it isn't understanding. In each rerun, 2 ordinary callers were taken off the list instead. Everyone who wanted off the list still got off in all three versions, 12 of 12.

So read the 27 of 34 as "with clean punctuation," and not as a number for a phone call.

## What the failures turned up

- **It asked the same thing 24 times.** "Want the person?" "Yeah, a real one." "Want the person?" "Yeah, a real one." My script stopped it. Nothing in the engine would have.
- **It didn't know Raúl was a name.** My rule only knew letters without accents.
- **"Don't record me" didn't always work.** With these new parts switched on, that line could get "want off our list?" while the call kept going. I tried six ways of saying it on older copies. The one from 7 PM on December 29 got two wrong, and by midnight it was four. None of my exams had ever tried it. I found it by accident while fixing something else. Then I had 80 refusals written and said each one in two places in the call. The new parts ended the call 66 times out of 160, and the old ones 79. That's a clear fail, and it gets its own study once the fix has met new lines.

All three have been changed in the engine since. The recording one isn't fixed: it failed on new lines in [study 19](../19-dont-record-me/). None of the fixes has met new callers, so they don't count yet. The version without the new parts ended the call for the six ways I first tried, which turned out to be easy ones.

## Limits

- One AI wrote all 80 callers, the same one as in studies 13 and 15 to 17. I asked it for names given many ways, because that's where the last set broke. So this shows the fix works on that problem, not how often it comes up.
- Typed lines. See the section on commas.
- Made-up people. The engine is private, and all of this is switched off in it.

`python3 check.py` recounts both tables from [callers.json](callers.json) and [no_commas.json](no_commas.json). It can't rerun the engine. The rules, written before I opened the callers: [RULES.md](RULES.md).
