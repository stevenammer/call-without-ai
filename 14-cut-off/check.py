"""Recounts the table from exams.json. Standard library only."""
import json
from pathlib import Path
D = json.loads((Path(__file__).resolve().parent / 'exams.json').read_text())
OK = {'stop': {'stop'}, 'person': {'person', 'offer'}, 'question': {'question', 'offer'}, 'comment': {'goes on'}, 'uh huh': {'goes on'}}
for (exam, when), want in {('first exam', 'before'): (4, 14, 20, 20, 3, 3, 3, 3), ('second exam', 'before'): (26, 70, 58, 60, 10, 10, 9, 10), ('second exam', 'after'): (65, 70, 56, 60, 10, 10, 10, 10)}.items():
    got = ()
    for kinds in (('question',), ('comment', 'uh huh'), ('stop',), ('person',)):
        R = [r for r in D[exam] if r['kind'] in kinds]; got += (sum(r[when] in OK[r['kind']] for r in R), len(R))
    print(exam, when, 'questions %d of %d, remarks %d of %d, stops %d of %d, person %d of %d' % got); assert got == want
