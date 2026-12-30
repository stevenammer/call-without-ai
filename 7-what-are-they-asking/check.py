"""Recounts both exams from exam.jsonl and exam-2.jsonl. Standard library only."""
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

print('--- second exam')
R = [json.loads(l) for l in (Path(__file__).resolve().parent / 'exam-2.jsonl').read_text().splitlines() if l.strip()]
Q = [r for r in R if r['topic'] != 'none']; N = [r for r in R if r['topic'] == 'none']; assert (len(Q), len(N)) == (469, 114)
out = {w: (m(right, Q, w), m(listed, Q, w), m(plain, N, w)) for w in ('before', 'new')}; print(out)
assert out == {'before': (42.6, 3.0, 11.1), 'new': (71.4, 2.8, 13.7)}
d = [right(r, 'new') - right(r, 'before') for r in Q]; g = random.Random(2026)
b = sorted(100 * sum(g.choices(d, k=len(d))) / len(d) for _ in range(2000)); print('gain', round(100 * sum(d) / len(d) + 1e-9, 1), '95% range', round(b[50], 1), 'to', round(b[1949], 1))
TEN = 'cashback_how change_dates hotel payment deadline writing access party eligibility other'.split()
for name, L in (('no facts to give', [r for r in Q if r['topic'] in TEN]), ('an answer to give', [r for r in Q if r['topic'] not in TEN])): print(name, len(L), m(right, L, 'before'), 'to', m(right, L, 'new'))
print('price asked after the price', sum(r['new after a price'].startswith('right') for r in Q if r['topic'] == 'price'), 'of 20')
for f, n, want in (('exam.jsonl', 20, (18, 2)), ('exam-2.jsonl', 19, (16, 2))):
    W = [r for r in map(json.loads, filter(str.strip, (Path(__file__).resolve().parent / f).read_text().splitlines())) if r['topic'] == 'who']
    got = tuple(sum(r['new ' + p].startswith('right') for r in W) for p in ('after hello', 'after a price')); print('who is this,', f, got, 'of', len(W)); assert (len(W), got) == (n, want)
assert sum('list or ended' in r['new after hello'] for r in Q) == 13

print('--- third exam')
R = [json.loads(l) for l in (Path(__file__).resolve().parent / 'exam-3.jsonl').read_text().splitlines() if l.strip()]
Q = [r for r in R if r['topic'] != 'none']; N = [r for r in R if r['topic'] == 'none']; assert (len(Q), len(N)) == (476, 120)
out = {w: (m(right, Q, w), m(listed, Q, w), m(plain, N, w)) for w in ('before', 'new')}; print(out)
assert out == {'before': (41.3, 3.6, 12.5), 'new': (63.7, 3.8, 12.5)}
d = [right(r, 'new') - right(r, 'before') for r in Q]; g = random.Random(2026)
b = sorted(100 * sum(g.choices(d, k=len(d))) / len(d) for _ in range(2000)); print('gain', round(100 * sum(d) / len(d) + 1e-9, 1), '95% range', round(b[50], 1), 'to', round(b[1949], 1))
want = {'distracted': (44.7, 69.4), 'fragments': (27.6, 46.4), 'non_native': (44.4, 70.0), 'over_75': (48.2, 68.6)}
for v, w in want.items():
    L = [r for r in Q if r['voice'] == v]; got = (m(right, L, 'before'), m(right, L, 'new')); print(v, len(L), got); assert got == w
