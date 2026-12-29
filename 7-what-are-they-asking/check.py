"""Recounts the exam from exam.jsonl. Standard library only."""
import json, random
from pathlib import Path
R = [json.loads(l) for l in (Path(__file__).resolve().parent / 'exam.jsonl').read_text().splitlines() if l.strip()]
P = ('after hello', 'after a price', 'mid script'); Q = [r for r in R if r['topic'] != 'none']; N = [r for r in R if r['topic'] == 'none']
right = lambda r, w: sum(r[f'{w} {p}'].startswith('right') for p in P) / 3
listed = lambda r, w: sum('list or ended' in r[f'{w} {p}'] for p in P) / 3
plain = lambda r, w: sum(r[f'{w} {p}'] == 'topic answer' for p in P) / 3
m = lambda f, L, w: round(100 * sum(f(r, w) for r in L) / len(L) + 1e-9, 1)
assert (len(Q), len(N)) == (480, 120)
out = {w: (m(right, Q, w), m(listed, Q, w), m(plain, N, w)) for w in ('before', 'new')}
print('right, list or ended, plain talk given a topic answer:', out)
assert out == {'before': (38.0, 6.5, 6.7), 'new': (66.3, 3.8, 6.7)}
d = [right(r, 'new') - right(r, 'before') for r in Q]; g = random.Random(2026)
b = sorted(100 * sum(g.choices(d, k=len(d))) / len(d) for _ in range(2000)); print('gain', round(100 * sum(d) / len(d), 1), '95% range', round(b[50], 1), 'to', round(b[1949], 1))
for t in sorted({r['topic'] for r in Q}, key=lambda t: -m(right, [r for r in Q if r['topic'] == t], 'new')):
    L = [r for r in Q if r['topic'] == t]; print(f"{t:16s}{m(right, L, 'before'):6} to {m(right, L, 'new')}")
