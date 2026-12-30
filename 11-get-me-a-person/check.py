"""Recounts the tables from exams.json and exam-c.json. Standard library only."""
import json
from pathlib import Path
D = json.loads((Path(__file__).resolve().parent / 'exams.json').read_text())
for (name, when), want in {('exam A', 'before'): (89, 30, 26), ('exam A', 'after'): (51, 27, 6), ('exam B', 'before'): (35, 25, 17), ('exam B', 'after'): (31, 0, 15)}.items():
    W, N = [r[when] for r in D[name] if r['wants_person']], [r[when] for r in D[name] if not r['wants_person']]; assert len(W) == len(N) == 200
    got = (sum(x in ('other', 'list or ended') for x in W), N.count('handed over'), N.count('list or ended')); print(name, when, 'missed %d, wrongly handed over %d, list or ended %d' % got); assert got == want
W, N = [r for r in D['exam B'] if r['wants_person']], [r for r in D['exam B'] if not r['wants_person']]
rules = lambda r: r['rules'] != 'no'; both = lambda r: rules(r) or r['meaning'] >= .5
got = (sum(not rules(r) for r in W), sum(map(rules, N)), sum(not both(r) for r in W), sum(map(both, N))); print('rules alone: missed %d, needless %d. With the small model: missed %d, needless %d' % got); assert got == (30, 1, 4, 4)

C = json.loads((Path(__file__).resolve().parent / 'exam-c.json').read_text())
for when, want in {'before': (100, 4, 37, 20), 'after': (57, 4, 48, 13)}.items():
    P, N = [r[when] for r in C if r['wants_person']], [r[when] for r in C if not r['wants_person']]
    got = (sum(not r['handed'] and not r['offered'] for r in P), sum(r['handed'] for r in N), sum(r['offered'] for r in N), sum(r['stop'] for r in N))
    print('exam C', when, 'missed %d, others handed over %d, others offered %d, others asked about the list or ended %d' % got); assert got == want
