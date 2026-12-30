"""Recounts both tables. Standard library only."""
import json
from pathlib import Path
D = json.loads((Path(__file__).resolve().parent / 'lines.json').read_text())
WANT = {('I110', 'old_rules'): (79, 160, 18, 30, 8, 240), ('I110', 'before'): (66, 160, 30, 30, 7, 240),
        ('I112', 'old_rules'): (89, 200, 18, 50, 20, 280), ('I112', 'before'): (74, 200, 50, 50, 19, 280), ('I112', 'after'): (166, 200, 32, 50, 16, 280)}
for (exam, how), want in WANT.items():
    said = [(r, r[how][place]) for r in D[exam] for place in ('first', 'later')]
    no = [x for r, x in said if r['kind'] == 'refuse']; both = [x for r, x in said if r['kind'] == 'refuse' and r['also_stop']]; other = [x for r, x in said if r['kind'] != 'refuse']
    got = (sum(x['ended'] for x in no), len(no), sum(x['list'] for x in both), len(both), sum(x['ended'] for x in other), len(other))
    print(exam, how, 'ended the call on a refusal %d of %d; also no calls, off the list or asked %d of %d; ended the call on something else %d of %d' % got); assert got == want, want
