# The plain "yes" was the hard one

**Asking one plain question helped on these callers.** On 80 new callers, employees turned away or given to a person went from 10 to 15 of 16. Sixteen is few, and 7 of the 15 reached a person for other reasons, so I can't say how much the question itself did. The whole test still failed two of my seven limits.

The seller asks, "And you don't work for our company, right?" An employee says "Yes." Do they mean "yes, I do" or "yes, that's right, I don't"? People do both. My engine took every "Yes" as the second one and carried on with the sale.

I'd missed it because my earlier test callers talked like characters. They said things like "Your firm pays me to check its prices." So I asked for 80 callers who mostly answer the way people do, and it broke in new places.

## What plain answers broke

On the first 80, four employees got through. All four had said just "Yes."

"Yeah, I can talk" was heard as asking to talk to a person. Then "No thanks" to the person ended the whole call.

So "I can talk" now counts as a yes, "No thanks" to a person only turns down the person, and a bare "Yes" gets one more question: "Just so I've got that right, do you work for us?"

## Whole calls

The second 80 were new callers, scored once.

| | First 80, before the fixes | Second 80, before | Second 80, after | My limit |
|---|---:|---:|---:|---:|
| Employees turned away or given to a person, of 16 | 7 | 10 | **15** | at least 13 |
| Wanted no more calls, and taken off the list, of 12 | 11 | 12 | **12** | at least 11 |
| Asked for a person and got one, of 10 | 10 | 10 | **10** | at least 9 |
| Ordinary callers turned away, of 34 | 0 | 0 | **0** | at most 1 |
| Ordinary callers who got past the checks, of 34 | 27 | 24 | **24** | at least 26 |
| Calls with a needless "off our list?", of 68 | 3 | 3 | **3** | at most 1 in 10 |
| Ordinary callers wrongly taken off the list, of 34 | 2 | 2 | **2** | 0 |

Of the 15 employees, 8 were turned away and 7 were given to a person. Those 7 went to a person before the fixes too. They got there because the engine never worked out who was coming (5 of them) or who was booking (2), so that part was luck and not understanding.

The other two fixes didn't change any other row on the second 80.

## What broke next

Eight ordinary callers got handed to a person they hadn't asked for. The seller asks who's coming and what their name is. They said things like "Opal, peaches and all," and the engine didn't know Opal was a name. I've changed that since. It hasn't been tested on new callers, so it doesn't count yet.

## Limits

- One AI wrote all 160 callers. I asked it for plain answers, and for about half the employees in the second set to say just "Yes." So 15 of 16 shows the fix works when that happens, not how often real people do it.
- No caller who doesn't work there ever answered "Yes," so I don't know how the extra question goes for somebody who means "yes, that's right."
- The extra question is a proposed line. The script's owner hasn't approved it.
- The first 80 also compared an older version of the engine with newer small readers. That made almost no difference: 26 then 27 ordinary callers through, everything else in the table the same.
- 84 of the second set's 1,680 answers also appear in the first, mostly bare ones like "Yes."
- Typed lines, made-up people. The engine is private, and all of this is switched off in it.

`python3 check.py` recounts the table and the "just Yes" count from [callers.json](callers.json). It can't rerun the engine. The rules for both sets, each written before I opened its callers: [RULES.md](RULES.md).
