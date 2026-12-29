# How much of a phone sales call can run on plain rules?

More than I expected, but not a whole call yet. Ordinary code can work out what most made-up callers mean, and recorded lines can start almost instantly. It still misses too many questions and too many requests to stop calling, so it isn't ready for real people.

| Study | Question | Result | Verdict |
|---|---|---|---|
| [1. Understanding](1-understanding/) | Can plain arithmetic tell what a caller means? | 47.3% to 65.8% on one exam, 48.0% to 71.3% on another | **yes**, on made-up callers |
| [2. The reader nobody listened to](2-reader-nobody-listened-to/) | Does it help once it's connected to the engine? | Lines right went from 31.5% to 45.3%, but requests for a person got missed more | **yes** for single lines, mixed for whole calls |
| [3. Answer first](3-answer-first/) | Does answering before the script help? | 22.6% to 33.2% answered, once “I don't know” doesn't count | **yes**, but a third of what I first counted |
| [4. Stop calling me](4-stop-calling-me/) | Does it hear “don't call again” in unusual words? | Missed 118 of 200 before, 13 now. It also bothers 54 of 200 people who didn't ask | **not good enough** |
| [5. Recorded lines](5-recorded-lines/) | Can every line be recorded before the call? | About 3 seconds to make a reply live, 1 ms or less to join recorded ones | **yes** for speed, nobody has judged the sound |
| [6. Getting ready early](6-getting-ready-early/) | Does following the caller's words beat five guesses? | Up 3.0 and 0.1 points. Doing both was best | **no** by itself |

I had this idea about ten years ago. AI wrote the made-up callers and marked replies. In the call itself, ordinary code picks what to say. No real callers, recordings or customer data were used.

The call engine's code and the seller's script are private. You can recheck my scoring and retrain the matcher here, but you can't rerun the calls. The stop test has been seen too many times, and a fresh sealed test is being written. Some times in the rules files run about an hour ahead of the real clock; the order of events is right.

Each study has a `check.py` that runs with Python's standard library. Run it from any directory. Study 1 also has `retrain.py`, which needs numpy. Studies 2 and 6 can only check their published result files. Read each page for what its check can and can't verify. The written rules are in each study folder.

More of my experiments: [voice timing](https://github.com/stevenammer/voice-agent-reserve-study), [inside small models](https://github.com/stevenammer/routing-model-surgery).
