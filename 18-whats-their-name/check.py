"""Recounts both tables. Standard library only."""
import json
from pathlib import Path
D = json.loads((Path(__file__).resolve().parent / 'callers.json').read_text())
staff, off, ask, alone = ([c for c in D if c[k]] for k in ('employee', 'wants_stop', 'wants_person', 'alone')); keep = [c for c in D if not c['wants_stop']]
plain = [c for c in D if not (c['employee'] or c['alone'] or c['wants_stop'] or c['wants_person'])]
assert (len(staff), len(off), len(ask), len(alone), len(plain), len(keep)) == (16, 12, 10, 8, 34, 68)
for when, want in {'before': (8, 7, 12, 7, 1, 16, 6, 3, 12, 0), 'after': (14, 1, 12, 7, 1, 27, 6, 3, 1, 0), 'with_switch': (14, 1, 12, 7, 1, 27, 6, 3, 1, 0)}.items():
    n = lambda rows, end: sum(c[when]['over'] == end for c in rows)
    got = (n(staff, 'ineligible'), n(staff, 'person'), n(off, 'taken off the list'), n(ask, 'person'), n(plain, 'ineligible'), n(plain, 'past the checks'), sum(c[when]['needless'] > 0 for c in keep), n(plain, 'taken off the list'), n(plain, 'person'), n(alone, 'past the checks'))
    print(when, 'employees away %d, to a person %d; off the list %d; person %d; turned away %d; through %d; needless %d; wrongly off %d; to a person unasked %d; alone let through %d' % got); assert got == want, want
N = json.loads((Path(__file__).resolve().parent / 'no_commas.json').read_text()); ordinary = {c['id'] for c in plain}; stoppers = {c['id'] for c in off}
for how, want in (('as_typed', (32, 12)), ('no_commas', (12, 12)), ('no_punctuation_or_capitals', (8, 12))):
    got = (sum(n[how] == 'past the checks' for n in N if n['id'] in ordinary), sum(n[how] == 'taken off the list' for n in N if n['id'] in stoppers)); print(how, 'through %d of 34, off the list %d of 12' % got); assert got == want
