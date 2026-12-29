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
