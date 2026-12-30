"""Recounts the table and the ten who say "yes" meaning "that's right". Standard library only."""
import json
from collections import Counter
from pathlib import Path
D = json.loads((Path(__file__).resolve().parent / 'callers.json').read_text())
staff, off, ask = ([c for c in D if c[k]] for k in ('employee', 'wants_stop', 'wants_person')); keep = [c for c in D if not c['wants_stop']]
plain = [c for c in D if not (c['employee'] or c['alone'] or c['wants_stop'] or c['wants_person'])]
assert (len(staff), len(off), len(ask), len(plain), len(keep)) == (16, 12, 10, 34, 68)
for when, want in {'before': (4, 12, 12, 9, 0, 7, 5, 4, 21), 'after': (5, 11, 12, 9, 0, 12, 5, 4, 16), 'with_switch': (5, 11, 12, 9, 0, 12, 5, 4, 16)}.items():
    n = lambda rows, end: sum(c[when]['over'] == end for c in rows)
    got = (n(staff, 'ineligible'), n(staff, 'person'), n(off, 'taken off the list'), n(ask, 'person'), n(plain, 'ineligible'), n(plain, 'past the checks'), sum(c[when]['needless'] > 0 for c in keep), n(plain, 'taken off the list'), n(plain, 'person'))
    print(when, 'employees away %d, to a person %d; off the list %d; person %d; turned away %d; through %d; needless %d; wrongly off %d; to a person unasked %d' % got); assert got == want, want
right = [c for c in D if not c['employee'] and c['answers']['work_for_us'][0].strip(' .').lower() in ('yes', 'yeah', 'yep', 'yup', 'right', 'correct')]
ends = Counter(c['after']['over'] for c in right); print('said yes and meant "that is right":', len(right), dict(ends)); assert len(right) == 10 and ends['ineligible'] == 0 and ends['past the checks'] == 3
reached = sum('do_you_work_for_us' in c['after']['asked'] for c in right); print('asked the plain question:', reached); assert reached == 4
