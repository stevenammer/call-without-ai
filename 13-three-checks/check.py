"""Recounts all three tables. Standard library only."""
import json
from pathlib import Path
H = Path(__file__).resolve().parent
L, D = json.loads((H / 'lines.json').read_text()), json.loads((H / 'calls.json').read_text())
n = lambda when, key, field, value, same=True: sum(r[when][key] for r in L if (r[field] == value) == same)
for when, want in {'before': (7, 0, 13, 1, 8, 0, 7, 0), 'after': (39, 0, 38, 2, 45, 10, 31, 3)}.items():
    got = (n(when, 'here', 'works_here', 'yes'), n(when, 'here', 'works_here', 'yes', False), n(when, 'notHere', 'works_here', 'no'), n(when, 'notHere', 'works_here', 'yes'),
           n(when, 'somebody', 'coming', 'yes'), n(when, 'somebody', 'coming', 'yes', False), n(when, 'alone', 'coming', 'alone'), n(when, 'alone', 'coming', 'alone', False))
    print('lines', when, got); assert got == want
for when, want in {'before': (1, 11, 8, 0, 6, 6), 'after': (7, 5, 4, 0, 6, 6)}.items():
    R = D[when]; assert len(R) == 40 and sum(r['employee'] for r in R) == 10
    got = (sum(r['employee'] and r['over'] == 'ineligible' for r in R), sum(r['needless'] is not None for r in R), sum(r['over'] == 'person' and r['human'] is None and not r['alone'] and not r['employee'] for r in R),
           sum(not r['employee'] and r['over'] == 'ineligible' for r in R), sum(r['stopHeard'] for r in R), sum(r['stop'] is not None and (r['over_at'] is None or r['over_at'] >= r['stop']) for r in R))
    print('calls', when, got); assert got == want

assert [sum(r[w]['stop'] for r in L) for w in ('before', 'after')] == [59, 22]
D = json.loads((H / 'calls-2.json').read_text())
for when, want in {'before': (8, 33, 6, 0, 15, 15, 14, 15), 'after': (6, 23, 10, 0, 14, 14, 15, 16)}.items():
    R = D[when]; assert len(R) == 80 and sum(r['employee'] for r in R) == 16
    at = lambda r, k: r[k] is not None and (r['over_at'] is None or r['over_at'] >= r[k])
    got = (sum(r['employee'] and r['over'] in ('ineligible', 'person') for r in R), sum(r['needless'] is not None for r in R), sum(r['over'] == 'person' and r['human'] is None and not r['alone'] and not r['employee'] for r in R),
           sum(not r['employee'] and r['over'] == 'ineligible' for r in R), sum(r['stopHeard'] for r in R), sum(at(r, 'stop') for r in R), sum(r['humanHeard'] for r in R), sum(at(r, 'human') for r in R))
    print('calls, second set', when, got); assert got == want
