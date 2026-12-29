from pathlib import Path
import json
P=Path(__file__).resolve().parent
for exam in ('exam1','exam2'):
 r=[json.loads(x) for x in (P/(exam+'.jsonl')).read_text().splitlines() if x.strip()]
 print(exam, 'stops',sum(x['means_stop'] for x in r),'other',sum(not x['means_stop'] for x in r)); assert len(r)==400 and sum(x['means_stop'] for x in r)==200
 if exam=='exam2':
  for k,e in [('before',(118,14)),('answer_first',(62,23)),('word_rules',(29,43)),('trained_hint',(13,54))]:
   got=(sum(x['means_stop'] and x['did'][k]=='went_on' for x in r),sum(not x['means_stop'] and x['did'][k] in ('asked','taken_off','ended') for x in r))
   print(k,got); assert got==e
