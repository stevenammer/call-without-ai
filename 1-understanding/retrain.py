from pathlib import Path
import json
from match import Matcher, right
P = Path(__file__).resolve().parent / "lines"
def rows(name):
    return [json.loads(x) for x in (P / (name + ".jsonl")).read_text().splitlines() if x.strip()]
practice = rows("practice")
m = Matcher(epochs=12, seed=0).fit([r["text"] for r in practice], [r["meaning"] for r in practice])
for name in ("exam1", "exam2"):
    data = rows(name)
    print(name, sum(right(r, m.say(r["text"])[0]) for r in data), "of", len(data))
