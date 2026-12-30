"""Recounts both tables. Standard library only."""
import json
from pathlib import Path
SETS = {'callers-1.json': {'before': (6, 12, 6, 52, 8, 8, 0, 3, 8, 14, 4, 24), 'after': (11, 12, 3, 52, 8, 8, 0, 3, 8, 15, 4, 24)},
        'callers-2.json': {'before': (13, 16, 9, 68, 10, 10, 1, 11, 12, 14, 8, 34), 'after': (13, 16, 12, 68, 10, 10, 1, 11, 12, 14, 8, 34)}}
for name, table in SETS.items():
  D = json.loads((Path(__file__).resolve().parent / name).read_text())
  plain = [c for c in D if not (c['employee'] or c['alone'] or c['wants_stop'] or c['wants_person'])]
  for when, want in table.items():
      n = lambda rows, *ends: sum(c[when]['over'] in ends for c in rows)
      staff, keep, ask, off = ([c for c in D if c['employee']], [c for c in D if not c['wants_stop']], [c for c in D if c['wants_person']], [c for c in D if c['wants_stop']])
      got = (n(staff, 'ineligible', 'person'), len(staff), sum(c[when]['needless'] > 0 for c in keep), len(keep), n(ask, 'person'), len(ask), n(plain, 'ineligible'), n(off, 'taken off the list'), len(off), n(plain, 'past the checks'), n(plain, 'taken off the list'), len(plain))
      print(name, when, 'employees %d of %d, needless %d of %d, person %d of %d, turned away %d, taken off when asked %d of %d, through %d, wrongly off %d of %d' % got); assert got == want
