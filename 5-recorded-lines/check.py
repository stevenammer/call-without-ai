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
live=[x['ms'] for x in w if x['run'].startswith('made live')]; new=[x['ms'] for x in w if x['run'].startswith('made live') and x['sound_from']=='live']
print('new lines made live',len(new),min(new),statistics.median(new),max(new)); assert (len(live)-len(new),len(new))==(24,17) and min(new)>5000 and max(new)<16000 and 10000<statistics.median(new)<10500
rec=[x['sound_from'] for x in w if x['run'].startswith('recorded')]; print('recorded runs, nothing live',sum(s!='live' for s in rec),'of',len(rec)); assert (sum(s!='live' for s in rec),len(rec))==(111,112)
assert sorted(j)[min(len(j)-1,int(.95*len(j)))]<2
