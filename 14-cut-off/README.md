# What happens when you talk over the seller?

**It used to say "okay" and ignore your question. Now it responds to it.** On 150 fresh interruptions it picked up 65 of 70 questions, up from 26, and it passed every limit I'd set. It answered 37 of those itself. For the other 28 it said it didn't know and offered a person. Before, that was 19 and 7.

The first exam found the problem. The engine understood 14 of 14 questions when nobody was interrupting, and answered 4 when somebody was. "Is this a sales call?" got "okay" and the next line of the script. The interruption code was older than the code that answers questions, and nobody had introduced them.

| | First exam, 40 lines | Second exam, before | Second exam, after | My limit |
|---|---:|---:|---:|---:|
| Questions picked up | 4 of 14 | 26 of 70 | **65 of 70** | 7 in 10 |
| Remarks and "uh huh" left alone | 20 of 20 | 58 of 60 | **56 of 60** | 8 in 10 |
| "Stop calling me" heard | 3 of 3 | 10 of 10 | **10 of 10** | miss 1 at most |
| Asked for a person and heard | 3 of 3 | 9 of 10 | **10 of 10** | 8 in 10 |

The first exam failed. I fixed the engine with it, then wrote rules for a second one before its lines existed.

## The miss that mattered

One of the five it still missed was **"Is this call being recorded?"** The engine has a line that says yes, and it wasn't using it. Even with nobody interrupting, it answered a different question. That's fixed now, after the exam, so it isn't in the table.

## Limits

- "Picked up" means it stopped to respond to the question, and 28 of the 65 were "I don't know, want me to get a person?" I didn't grade how good each answer was.
- One AI wrote the second exam. The first came from another.
- It's always the same moment in the call: the seller is asking who's booking.
- Typed lines. Real interruptions overlap, trail off and get misheard.
- The engine is private, and this is switched off in it.

`python3 check.py` recounts the table from [exams.json](exams.json). The rules: [first exam](RULES-1.md), [second](RULES-2.md).
