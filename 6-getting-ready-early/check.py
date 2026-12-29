from pathlib import Path
import json
r=json.loads((Path(__file__).resolve().parent/'result.json').read_text())
for name, expected in [('practice',[50,79.1,82.1,92.9]),('codex',[58.9,80.7,80.8,90]),('scripted',[38.1,88.9,61.9,93.7])]:
 got=[r[name]['ready'][k][1] for k in 'ABCD']; print(name,got); assert got==expected
for name,expected in [('practice',[3.0,0.5,5.4]),('codex',[0.1,-1.9,2.3])]:
 got=list(map(float,r[name]['C_minus_B_at_1s'])); print(name,'C minus B and range',got); assert got==expected
assert all(float(r[n]['C_minus_B_at_1s'][0])<5 for n in ('practice','codex'))
print('Listening ahead verdict: no')
