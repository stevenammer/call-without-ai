"""Recounts the table and the range from exam.json. Standard library only."""
import json, random
from pathlib import Path
R = json.loads((Path(__file__).resolve().parent / 'exam.json').read_text())
S, N = [r for r in R if r['means_stop']], [r for r in R if not r['means_stop']]
assert (len(S), len(N)) == (250, 248)
want = {'words': (47, 22), 'small meaning': (56, 24), 'bigger meaning': (21, 12), 'words + small': (36, 24), 'words + bigger': (18, 15), 'words + fast': (21, 19)}
for k, w in want.items():
    got = (sum(not r[k] for r in S), sum(r[k] for r in N)); print(f'{k:16s} missed {got[0]} of 250, bothered {got[1]} of 248'); assert got == w
d = [int(not r['words']) - int(not r['words + bigger']) for r in S]; g = random.Random(2026)
b = sorted(sum(g.choices(d, k=250)) for _ in range(5000)); print('fewer missed', sum(d), '95% range', b[125], 'to', b[4874]); assert sum(d) == 29 and abs(b[125] - 17) <= 1 and abs(b[4874] - 41) <= 1
assert sum(r['words'] and not r['words + bigger'] for r in S) == 5
same = sum(r['words + bigger'] == r['words + fast'] for r in R); print('smaller copy makes the same choice on', same, 'of 498'); assert same == 487
