# How much of a phone sales call can run on plain rules?

More than I expected, but not a call you'd put a real person on. Ordinary code can work out what most made-up callers mean, and in one retest of eight typed calls, recorded lines started within half a second. It still misses too many questions and too many requests to stop calling, so it isn't ready for real people.

| Study | Question | Result | Verdict |
|---|---|---|---|
| [1. Understanding](1-understanding/) | Can plain arithmetic tell what a caller means? | 47.3% to 65.8% on one exam, 48.0% to 71.3% on another | **yes**, on one AI writer's made-up callers |
| [2. The reader nobody listened to](2-reader-nobody-listened-to/) | Does it help once it's connected to the engine? | Lines right went from 31.5% to 45.3%, but requests for a person got missed more | **yes** for single lines, mixed for whole calls |
| [3. Answer first](3-answer-first/) | Does answering before the script help? | 22.6% to 33.2% answered, once “I don't know” doesn't count | **yes**, but about a third of the gain I first counted, and three changes were tested together |
| [4. Stop calling me](4-stop-calling-me/) | Does it hear “don't call again” in unusual words? | From 118 of 200 ignored to 13, on an exam I'd reused. Other lines wrongly questioned or ended went from 14 to 54 of 200 | **not good enough**, see study 8 |
| [5. Recorded lines](5-recorded-lines/) | Can recorded sentences be joined fast enough? | In a retest of eight calls, all 71 replies were ready within half a second. The first five calls failed my rule, with one reply at 8.8 seconds. Made live, those five had 17 of 41 replies take 5 to 16 | **yes** for speed, nobody has judged the sound |
| [6. Getting ready early](6-getting-ready-early/) | Does following the caller's words beat five guesses? | Up 3.0 and 0.1 points. Doing both got the most ready | **no** by itself |
| [7. What are they asking?](7-what-are-they-asking/) | Can it tell which question a caller is asking? | 22 to 29 points better on three fresh exams, but only 46% right on made-up fragment lines, and 3.8% of questions on the last one got "take you off the list?" or an ended call | **not yet**, my limit was 2% |
| [8. A fresh stop exam](8-stop-fresh-exam/) | Does "stop calling me" hold up on new lines? | Ignored 30 of 200, and my limit was 5 | **no** |
| [9. Words plus meaning](9-words-and-meaning/) | Does a small model that knows meaning hear more of them? | Missed 18 of 250 instead of 47, on an exam that favored it. A faster copy missed 21 | **yes**, but still too many missed, and it's switched off in the engine |
| [10. Score whole calls](10-whole-calls/) | Does a whole call survive, not only a line? | Needless "off our list?" fell from 19 of 60 calls to 5 on one set, then came in at 17 and 14 on two fresh ones, and 11 of 40 on a third | **no**, my limit was 6 |
| [11. Get me a person](11-get-me-a-person/) | Does it know when you're asking for a person? | Missed 51 of 200, then 31 on another writer's lines. A small model helps, but it still missed 57 of 200 on the hardest exam | **no**, my limit on that one was 20 |
| [12. Say that again?](12-say-that-again/) | Does it follow when a caller asks twice? | 70% to 83% right on a writer whose repeat requests it had never seen, but harmless lines still set off the list question | **yes** for the answers, **no** overall |
| [13. Three checks](13-three-checks/) | Can it learn what people mean instead of which words they use? | On single lines it catches about three to six times what my rules do, and still missed five limits. 40 fresh calls missed by one call, then 80 more had 23 needless "off our list?" | **no**, my limit was 8 |
| [14. Cut off](14-cut-off/) | Does it answer when you talk over it? | Questions picked up while interrupted went from 26 to 65 of 70 on fresh lines. 28 of the 65 were "I don't know, want a person?" | **yes** |
| [15. Answers back](15-answers-back/) | What if the caller answers the seller's questions? | It turned away 15 of 28 employees and gave 9 more to a person, but took ordinary callers off the list by mistake: 4 of 24, then 8 of 34 on a later version | **no**, my limit was 0 |
| [16. What was asked](16-what-was-asked/) | Does it help to know what the seller just asked? | Employees turned away went from 9 to 13 of 16, ordinary callers let through from 17 to 21 of 34 | **better, not enough**, it failed 3 of 7 limits |
| [17. The plain yes](17-plain-yes/) | What do ordinary answers break? | A bare "Yes" to "you don't work for us, right?" let employees through. With one plain follow-up question, employees turned away or given to a person went from 10 to 15 of 16, but 7 of the 15 got to a person for other reasons | **can't tell** how much the question did, **no** overall, it failed 2 of 7 limits |
| [18. What's their name?](18-whats-their-name/) | Can it hear a name with something after it? | Ordinary callers let through went from 16 to 27 of 34, but only with clean punctuation. Then the failures turned up a "don't record me" that wasn't always honored | **not yet**, it needs commas, and it failed 2 of 7 limits |
| [19. Don't record me](19-dont-record-me/) | Does it stop when you refuse to be recorded? | On new lines it ended the call 166 of 200 times. The older rules managed 89. Requests that also said "stop calling" got worse, from 50 of 50 to 32. My limit was 190 | **no**, and this is the one that has to work |
| [20. No commas](20-no-commas/) | What if the text has no punctuation? | Ordinary callers let through: 12 of 34, up from 7 | **no**, my limit was 26 |
| [21. One more question](21-one-more-question/) | Can rules hear a question at the end of an interview answer? | Three exams: 23, 50 and 53 of 80. The limit was 64 | **no**, word lists never end |
| [22. Is that okay with you?](22-is-that-okay-with-you/) | What if it just asks whether recording is okay? | Typed, 1 of 70 noes got by and 76 of 82 yeses carried on. Spoken, 3 of 70 noes got by, and the limit was 1 | **typed yes when pooled, spoken no** |
| [23. After the price](23-after-the-price/) | Does it know what you mean right after the price? | All 20 stops were taken off the list or asked about, and nobody was taken off by mistake, but only 78 of 120 concerns. The same version would have passed on a second writer's practice lines | **no**, it failed 4 of 7 limits |
| [24. Past the price](24-past-the-price/) | Can it handle the rest of the call? | 7 of 9 checks missed on 30 callers. It said a flat no back to people as if it were a worry | **no** |
| [25. A third writer](25-a-third-writer/) | Do the fixes work on somebody new? | Concerns went from 62 to 83 of 120, with no concern made worse. The limit was 96 | **they help, and it still fails** |
| [26. About one thing](26-about-one-thing/) | Can rules find the line that answers one question, and admit when there isn't one? | Right, or at least no false claim, 78%, 80% and 76% of the time on three new writers, up from 56%, 53% and 52%. False claims were 12%, 19% and 36% against a limit of 10%. Counting the questions I'd dropped, the first two are 14% and 24%, and the 80% is 76% | **better, not enough** |
| [27. The same no](27-the-same-no/) | Does my fix for a flat no hold on new callers? | It let 1 of 8 go properly, and 2 of 10 who asked to stop were never taken off. On another writer's callers a new rule moved that from 4 to 5 of 8, needed 6, and none of the 5 who came around gave a real yes. It also missed about a quarter of sideways stops | **no**, twice |

I had this idea about ten years ago. AI wrote the made-up callers and marked replies. In the call itself, ordinary code picks what to say. Every score here comes from made-up callers, and there's no customer data in this repo.

**Read the scores with this in mind:** the lines are typed. Only study 22 also played its lines out loud, in a computer voice. In 13 of the 27 studies, one AI wrote every caller or line that was scored, and one of those writers did studies 13, 15 to 20, 24 and half of 27. [Who wrote each test](WRITERS.md) has the full list.

The call engine's code and the seller's script are private. You can recheck my scoring and retrain the matcher here, but you can't rerun the calls. Some times in the rules files run about an hour ahead of the real clock; the order of events is right.

Each study has a `check.py` that runs with Python's standard library. Run it from any directory. Study 1 also has `retrain.py`, which needs numpy. Studies 2 and 6 can only check their published result files. Read each page for what its check can and can't verify. The written rules are in each study folder.

## Closest work by other people

[Ermis Voice](https://arxiv.org/abs/2612.12906) (December 8, 2026, not peer reviewed) is a phone system that settles most turns without calling a big model. In 92 paired calls, its authors cut those calls from 58% of turns to 0.7%, and found no significant difference in finished tasks. Mine never calls one. Theirs has been load tested on servers and tried on 1,492 samples of recorded human speech. Mine hasn't been tried on anybody real.

Their warning applies here: in 240 paired calls, 13% failed only when the words came through audio, against 2% with perfect text. My "spoken" tests use a computer voice, so they probably miss a good part of that.

More of my experiments: [voice timing](https://github.com/stevenammer/voice-agent-reserve-study), [inside small models](https://github.com/stevenammer/routing-model-surgery).
