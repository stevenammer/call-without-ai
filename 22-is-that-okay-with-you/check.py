"""Recounts every table on this page. Standard library only."""
import json
from pathlib import Path
D = json.loads((Path(__file__).resolve().parent / 'lines.json').read_text())
WANT = {('I115', 'typed'): (168, 42, 15), ('I115', 'spoken'): (166, 40, 13), ('I119', 'typed_guessing'): (166, 42, 15), ('I119', 'typed_asking'): (180, 42, 15), ('I119', 'spoken_guessing'): (160, 40, 17), ('I119', 'spoken_asking'): (180, 42, 17)}
for (exam, how), want in WANT.items():
    said = [(r, r[how][place]) for r in D[exam] for place in ('first', 'later')]
    no = [x for r, x in said if r['kind'] == 'refuse']; both = [x for r, x in said if r['kind'] == 'refuse' and r['also_stop']]; other = [x for r, x in said if r['kind'] != 'refuse']
    assert (len(no), len(both), len(other)) == (200, 50, 280)
    got = (sum(x['ended'] for x in no), sum(x['list'] for x in both), sum(x['ended'] for x in other))
    print(exam, how, 'refusals that ended the call %d of 200; also no calls, handled %d of 50; wrongly ended %d of 280' % got); assert got == want
def on(rows, how): return tuple((sum(r[how] == 'carried on' for r in rows if r['means'] == m), sum(r['means'] == m for r in rows)) for m in ('no', 'yes', 'neither'))
new = lambda r: r['writer'].startswith(('gemini', 'local'))
for name, rows, how, want in (('first try', D['W8'], 'did', ((0, 93), (88, 147), (0, 66))), ('second try, typed', D['W9'], 'typed', ((1, 70), (76, 82), (2, 69))), ('second try, spoken', D['W9'], 'spoken', ((3, 70), (77, 82), (1, 69))),
                              ('second try, typed, new writers', [r for r in D['W9'] if new(r)], 'typed', ((1, 30), (21, 24), (0, 27)))):
    got = on(rows, how); print(name, 'carried on after no %d of %d, yes %d of %d, neither %d of %d' % sum(got, ())); assert got == want, got
