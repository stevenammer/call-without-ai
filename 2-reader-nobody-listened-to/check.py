from pathlib import Path
import json,re
P=Path(__file__).resolve().parent
before=(P/'result-before-fix.txt').read_text(); after=(P/'result-after-fix.txt').read_text()
def calls(s):
 return [json.loads(x[x.index('{'):]) for x in s.splitlines() if x.startswith('EXAM B ')]
b,a=calls(before),calls(after)
for label, got, expected in [('not eligible', [b[0]['ends']['not_eligible'],a[0]['ends']['not_eligible'],a[1]['ends']['not_eligible']], [39,16,3]),('person requests passed over', [b[0]['person']['went_on'],b[1]['person']['went_on'],a[0]['person']['went_on'],a[1]['person']['went_on']], [1,4,4,8])]:
 print(label,got); assert got==expected
for pattern in [r'EXAM A lines 632',r'today\s+right 199 \(31.5%\)\s+wrong 207 \(32.8%\)',r'with matcher\s+right 286 \(45.3%\)\s+wrong 164 \(25.9%\)',r'right change 13.8 \(10.6 to 17.0\)']:
 assert re.search(pattern,before+after); print(re.search(pattern,before+after).group())
