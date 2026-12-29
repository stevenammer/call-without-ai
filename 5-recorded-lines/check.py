from pathlib import Path
import json,statistics
r=[json.loads(x) for x in (Path(__file__).resolve().parent/'timings.jsonl').read_text().splitlines() if x.strip()]
used=[x for x in r if x['times_said_in_calls']>0]
v=sorted(x['make_whole_ms']+x['check_whole_ms'] for x in used for _ in range(x['times_said_in_calls']))
j=[x['join_recorded_ms'] for x in used for _ in range(x['times_said_in_calls'])]
print('records',len(r),'used',len(used),'replies',len(v),'whole median',statistics.median(v),'p95',v[min(len(v)-1,int(.95*len(v)))],'join range',min(j),max(j))
assert (len(r),len(used),len(v))==(79,28,217)
assert round(statistics.median(v))==3065 and round(v[min(len(v)-1,int(.95*len(v)))])==5061
assert min(j)>=0 and max(j)<1.5

w=[json.loads(x) for x in (Path(__file__).resolve().parent/'whole-calls.jsonl').read_text().splitlines() if x.strip()]
for name,want in (('recorded, first five calls',(41,40,131,8841)),('made live, same five calls',(41,24,71,15772)),('recorded, eight other calls',(71,71,168,488))):
    t=[x['ms'] for x in w if x['run']==name]
    got=(len(t),sum(x<=600 for x in t),round(statistics.median(t)),max(t))
    print(name,got); assert got==want
assert all(x['heard_to_the_end'] for x in w)
