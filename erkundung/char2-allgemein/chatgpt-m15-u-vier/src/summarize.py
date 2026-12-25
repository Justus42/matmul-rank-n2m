from pathlib import Path
import json
from collections import Counter
ROOT=Path(__file__).resolve().parent.parent;W=ROOT/'work'
initial=[json.loads(l)for l in (W/'upper.jsonl').read_text().splitlines()]
cases=[json.loads(l)for l in (W/'cases.jsonl').read_text().splitlines()]
rest=[]
for a in cases:
 if a['rep']==3:
    rest.append({'model':a['model'],'case':a['case'],'rep':3,'sigma':0,'Pdim':25,'Bstar':27,'D_upper':33,'S':16,'S_cap':16,'pure_D33_form_pairs_normalized_ordered':929556,'pure_D33_distinct_point_masks_in_normalisation':368293,'signature_rank_base':3,'extra_dimension':1,'tight_D32':'OUT','D33_target_rank':20,'bounded_lift':'LIMIT at 1000001 nodes','status':'open'})
counts=Counter(a['model'].split('|')[1].strip()for a in rest)
assert len(initial)==228 and len(rest)==6 and counts=={'32 1024 32768':6}
(W/'rest.jsonl').write_text(''.join(json.dumps(a,separators=(',',':'))+'\n'for a in sorted(rest,key=lambda x:x['model'])))
print('models 228 excluded 222 open 6; residual relation',dict(counts))
