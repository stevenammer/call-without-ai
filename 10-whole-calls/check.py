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
