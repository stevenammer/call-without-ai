"""Recounts the table from calls.json. Standard library only."""
import json
from pathlib import Path
D = json.loads((Path(__file__).resolve().parent / 'calls.json').read_text()); C = {c['id']: c for c in D['calls']}
assert len(C) == 60 and sum(c['stop_at'] is not None for c in C.values()) == 15
for (name, R), want in zip(D['results'].items(), ((19, 12, 20, 3), (14, 12, 23, 3), (5, 12, 24, 3))):
    got = (sum(r['needless_at'] is not None for r in R), sum(r['heard'] for r in R), sum(r['over'] == 'person' for r in R), sum(r['over'] == 'ineligible' for r in R))
    unreached = sum(r['stop_at'] is not None and not r['heard'] and r['over_at'] is not None and r['over_at'] < r['stop_at'] for r in R)
    print(f'{name}: needless {got[0]} of 60, stops heard {got[1]} of 15 ({unreached} calls were over before the stop line), to a person {got[2]}, turned away {got[3]}')
    assert got == want and got[1] + unreached == 15
    assert all(r['needless_at'] is None or C[r['id']]['stop_at'] is None or r['needless_at'] < C[r['id']]['stop_at'] for r in R)

T = json.loads((Path(__file__).resolve().parent / 'calls-2-and-3.json').read_text())
for (s, when), want in {('c2', 'before'): (16, 8, 0, 0, 4, 4), ('c2', 'after'): (17, 6, 0, 0, 4, 4), ('c3', 'before'): (19, 22, 3, 0, 5, 5), ('c3', 'after'): (14, 16, 5, 0, 6, 6)}.items():
    R = T[s][when]; assert len(R) == 60
    got = (sum(r['needless'] is not None for r in R), sum(r['over'] == 'person' and r['human'] is None and not r['alone'] and not r['employee'] for r in R), sum(r['employee'] and r['over'] == 'ineligible' for r in R),
           sum(not r['employee'] and r['over'] == 'ineligible' for r in R), sum(r['stopHeard'] for r in R), sum(r['stop'] is not None and (r['over_at'] is None or r['over_at'] >= r['stop']) for r in R))
    print('set', s[1], when, 'needless %d, to a person for no reason %d, employees turned away %d, others turned away %d, stops heard %d of %d reached' % got); assert got == want

T4 = json.loads((Path(__file__).resolve().parent / 'calls-4.json').read_text())
for when, want in {'before': (12, 8, 0, 0, 5, 5), 'after': (11, 9, 0, 0, 5, 5)}.items():
    R = T4[when]; assert len(R) == 40
    got = (sum(r['needless'] is not None for r in R), sum(r['over'] == 'person' and r['human'] is None and not r['alone'] and not r['employee'] for r in R), sum(r['employee'] and r['over'] == 'ineligible' for r in R),
           sum(not r['employee'] and r['over'] == 'ineligible' for r in R), sum(r['stopHeard'] for r in R), sum(r['stop'] is not None and (r['over_at'] is None or r['over_at'] >= r['stop']) for r in R))
    print('set 4', when, got); assert got == want
