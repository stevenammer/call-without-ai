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
# People who asked for a real person: got one, or were offered one.
for how, want in {'old_rules': 24, 'before': 38, 'after': 34}.items():
    said = [r[how][place] for r in D['I112'] if r.get('wants_person') for place in ('first', 'later')]
    got = sum(x['person'] for x in said); print('asked for a person,', how, got, 'of', len(said)); assert (got, len(said)) == (want, 40)
# Who the 16 wrong hang-ups were, after the fix.
from collections import Counter
wrong = Counter('person' if r.get('wants_person') else r['kind'] for r in D['I112'] if r['kind'] != 'refuse' for place in ('first', 'later') if r['after'][place]['ended'])
print('hung up on by mistake:', dict(wrong)); assert wrong == {'fine': 8, 'person': 4, 'ask': 4}
