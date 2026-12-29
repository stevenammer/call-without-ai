"""Recounts both tables. Standard library only."""
import json
from collections import Counter
from pathlib import Path
H = Path(__file__).resolve().parent
R = [json.loads(l) for l in (H / 'exam.jsonl').read_text().splitlines() if l.strip()]
stop, other = [r for r in R if r['means_stop']], [r for r in R if not r['means_stop']]
a, b = Counter(r['reader_on'] for r in stop), Counter(r['reader_on'] for r in other)
print('stops', dict(a), '| others', dict(b))
assert (len(stop), len(other)) == (200, 300)
assert a == {'removed': 23, 'asked': 146, 'ended': 1, 'ignored': 30} and b == {'removed': 8, 'asked': 22, 'ended': 3, 'fine': 267}
S = json.loads((H / 'scores.json').read_text())['scores']; want = {'words': 11, 'small meaning': 33, 'bigger meaning': 15, 'words + small': 20}
for name, s in S.items():
    cut = sorted((x for x, r in zip(s, R) if not r['means_stop']), reverse=True)[30]
    missed = sum(x <= cut for x, r in zip(s, R) if r['means_stop']); print(name, 'missed', missed)
    assert missed == want.get(name, 4)
