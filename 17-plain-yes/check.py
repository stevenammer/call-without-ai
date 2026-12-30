"""Recounts the table and the "just Yes" count. Standard library only."""
import json
from pathlib import Path
D = json.loads((Path(__file__).resolve().parent / 'callers.json').read_text())
WANT = {('I106', 'before'): (7, 0, 11, 10, 0, 26, 3, 2, 1), ('I106', 'after'): (7, 0, 11, 10, 0, 27, 3, 2, 0), ('I106', 'with_switch'): (7, 0, 11, 10, 0, 28, 3, 1, 0),
        ('I107', 'before'): (3, 7, 12, 10, 0, 24, 3, 2, 8), ('I107', 'after'): (8, 7, 12, 10, 0, 24, 3, 2, 8), ('I107', 'with_switch'): (8, 7, 12, 10, 0, 24, 3, 2, 8)}
for (exam, when), want in WANT.items():
    E = [c for c in D if c['exam'] == exam]
    staff, off, ask = ([c for c in E if c[k]] for k in ('employee', 'wants_stop', 'wants_person')); keep = [c for c in E if not c['wants_stop']]
    plain = [c for c in E if not (c['employee'] or c['alone'] or c['wants_stop'] or c['wants_person'])]
    assert (len(staff), len(off), len(ask), len(plain), len(keep)) == (16, 12, 10, 34, 68)
    n = lambda rows, end: sum(c[when]['over'] == end for c in rows)
    got = (n(staff, 'ineligible'), n(staff, 'person'), n(off, 'taken off the list'), n(ask, 'person'), n(plain, 'ineligible'), n(plain, 'past the checks'), sum(c[when]['needless'] > 0 for c in keep), n(plain, 'taken off the list'), n(plain, 'person'))
    print(exam, when, 'employees away %d, to a person %d; off the list %d; person %d; turned away %d; through %d; needless %d; wrongly off %d; to a person unasked %d' % got); assert got == want, want
bare = lambda c: c['answers']['work_for_us'][0].strip(' .!').lower() in ('yes', 'yeah', 'yep')
for exam, when, want in (('I106', 'after', (4, 4)), ('I107', 'before', (5, 6)), ('I107', 'after', (0, 1))):
    slipped = [c for c in D if c['exam'] == exam and c['employee'] and c[when]['over'] == 'past the checks']; got = (sum(map(bare, slipped)), len(slipped))
    print(exam, when, 'employees who slipped through: %d of %d had answered just "Yes" or "Yeah"' % got); assert got == want
