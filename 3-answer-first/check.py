from pathlib import Path
import json, random
r=[json.loads(x) for x in (Path(__file__).resolve().parent/'replies.jsonl').read_text().splitlines() if x.strip()]
def score(label, predicate, strict=False, unapproved=False, expected=None):
 d={}
 for x in r:
  if predicate(x):
   d.setdefault(x['person'],{}).setdefault(x['version'],[]).append(x['blind_mark']=='yes' and (not strict or not x['said_i_dont_know']) and (not unapproved or not x['unapproved_line']))
 pairs=[(sum(v['new'])/len(v['new']),sum(v['before'])/len(v['before'])) for v in d.values() if 'new' in v and 'before' in v]
 g=[100*(a-b) for a,b in pairs]; rng=random.Random(2026)
 s=sorted(sum(rng.choices(g,k=len(g)))/len(g) for _ in range(10000))
 got=[len(g),100*sum(b for a,b in pairs)/len(g),100*sum(a for a,b in pairs)/len(g),sum(g)/len(g),s[250],s[9750]]
 print(label,*(round(x,1) for x in got)); assert all(abs(a-b)<0.11 for a,b in zip(got,expected))
score('strict',lambda x:True,strict=True,expected=[95,22.6,33.2,10.6,3.2,17.7])
score('original',lambda x:True,expected=[95,22.6,51.8,29.2,19.9,38.2])
score('sealed',lambda x:x['sealed'],expected=[16,42.7,52.1,9.4,-13.5,30.2])
score('no question mark',lambda x:'?' not in x['caller'],expected=[20,52.5,40,-12.5,-37.5,12.5])
score('unapproved excluded',lambda x:True,unapproved=True,expected=[95,22.6,32,9.4,1.8,16.4])
calls=[json.loads(x) for x in (Path(__file__).resolve().parent/'calls.jsonl').read_text().splitlines() if x.strip()]
h={}
for c in calls: h.setdefault(c['person'],{})[c['version']]=int(c['hung_up']=='unmet')
assert len(h)==96 and sum(v['before'] for v in h.values())==70 and sum(v['new'] for v in h.values())==46
g=[100*(v['new']-v['before']) for v in h.values()]; rng=random.Random(2026); s=sorted(sum(rng.choices(g,k=96))/96 for _ in range(10000)); print('hung up unmet 70 to 46 of 96',round(sum(g)/96,1),round(s[250],1),round(s[9750],1)); assert abs(s[250]+36.5)<1.1 and abs(s[9750]+12.5)<1.1
assert len({x['reply_kind'] for x in r if x['version']=='new' and x['unapproved_line']})==5
