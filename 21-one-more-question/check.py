"""Recounts all three exams. Standard library only."""
import json
from pathlib import Path
D = json.loads((Path(__file__).resolve().parent / 'answers.json').read_text())
WANT = {('exam1', 'heard'): (23, 0), ('exam2', 'heard_first_version'): (15, 1), ('exam2', 'heard'): (50, 1), ('exam3', 'heard'): (53, 4)}
for (exam, how), want in WANT.items():
    ask = [r for r in D[exam] if r['asks']]; no = [r for r in D[exam] if not r['asks']]; assert len(ask) == len(no) == 80
    got = (sum(r[how] for r in ask), sum(r[how] for r in no)); print(exam, how, 'heard %d of 80, stopped wrongly %d of 80' % got); assert got == want
for exam, want in (('exam2', (44, 50)), ('exam3', (20, 53))):
    h = [r for r in D[exam] if r['asks'] and r['heard']]; got = (sum(r['right_part'] for r in h), len(h)); print(exam, 'right part of the posting %d of %d' % got); assert got == want
