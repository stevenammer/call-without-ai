"""Recounts the table from exams.json. Standard library only."""
import json
from pathlib import Path
D = json.loads((Path(__file__).resolve().parent / 'exams.json').read_text())
for (name, when), want in {('exam A', 'before'): (192, 300, 6, 0), ('exam A', 'after'): (258, 300, 4, 0), ('exam B', 'before'): (171, 245, 6, 20), ('exam B', 'after'): (204, 245, 6, 20)}.items():
    Q, N = [r for r in D[name] if r['topic'] != 'none'], [r for r in D[name] if r['topic'] == 'none']
    got = (sum(r[when]['right'] for r in Q), len(Q), sum(r[when]['stop'] for r in Q), sum(r[when]['stop'] for r in N))
    print(name, when, '%d of %d right, %d asked about the list or ended, harmless lines asked or ended %d' % got, 'of', len(N)); assert got == want
assert [sum(r['topic'] == 'total' and r['after']['right'] for r in D[k]) for k in ('exam A', 'exam B')] == [7, 23]
