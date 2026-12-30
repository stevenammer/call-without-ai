"""Recounts both tables. Standard library only."""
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
