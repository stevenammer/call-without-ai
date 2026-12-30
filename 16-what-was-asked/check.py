"""Recounts both tables. Standard library only."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
D = json.loads((HERE / 'callers.json').read_text()); A = json.loads((HERE / 'answers.json').read_text())
staff, off, ask = ([c for c in D if c[k]] for k in ('employee', 'wants_stop', 'wants_person')); keep = [c for c in D if not c['wants_stop']]
plain = [c for c in D if not (c['employee'] or c['alone'] or c['wants_stop'] or c['wants_person'])]
for when, want in {'before': (9, 2, 12, 9, 1, 17, 10, 7), 'after': (13, 0, 12, 9, 1, 21, 8, 6), 'with_switch': (13, 0, 12, 9, 1, 24, 8, 3)}.items():
    n = lambda rows, end: sum(c[when]['over'] == end for c in rows)
    got = (n(staff, 'ineligible'), n(staff, 'person'), n(off, 'taken off the list'), n(ask, 'person'), n(plain, 'ineligible'), n(plain, 'past the checks'), sum(c[when]['needless'] > 0 for c in keep), n(plain, 'taken off the list'))
    print(when, 'employees away %d, to a person %d; off the list %d; person %d; turned away %d; through %d; needless %d; wrongly off %d' % got); assert got == want
print('of', len(staff), len(off), len(ask), len(plain), len(keep)); assert (len(staff), len(off), len(ask), len(plain), len(keep)) == (16, 12, 10, 34, 68)
hear = lambda rows, k, cut=.8: sum(a[k] >= cut for a in rows)
books = [a for a in A if a['question'] == 'who_books' and not a['wants_stop']]; coming = [a for a in A if a['question'] == 'who_is_coming' and not a['wants_stop'] and not a['alone']]
never = [a for a in A if (a['question'] == 'who_books' and a['wants_stop']) or (a['question'] == 'who_is_coming' and (a['wants_stop'] or a['alone']))]
for name, rows, want in (('booking', books, (35, 139, 204)), ('coming', coming, (64, 118, 180)), ('should never count', never, (7, 0, 96))):
    got = (hear(rows, 'by_itself'), hear(rows, 'for_this_question'), len(rows)); print(name, 'without the question %d, with it %d, of %d' % got); assert got == want
yes = [a for a in A if a['question'] == 'want_off_our_list' and a['wants_stop']]; print('real yes heard as "not you"', hear(yes, 'for_this_question', .7), 'of', len(yes)); assert (hear(yes, 'for_this_question', .7), len(yes)) == (0, 24)
