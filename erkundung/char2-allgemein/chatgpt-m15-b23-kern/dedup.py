from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import extend as ex
from blocks import *
from lin import *
from collections import Counter
import json
rows,models=ex.load()
marks={}
for l in Path('full-blocks-rest.jsonl').read_text().splitlines():
    a=json.loads(l);marks.setdefault((a['index'],tuple(a['c'])),[]).append(a)
old={key:[a for a in ch if not a.get('duplicate',False)] for key,ch in marks.items()}
out=[];count=Counter()
for (i,cs),ch in sorted(marks.items()):
    m=tuple(rows[i]['m']);_,info=ex.prepare(rows[i],models[m],cs)
    pure,*_=local_y(info)
    seen={}
    def key(a):
        X={};triples={};jj=0
        for (p,w),col in zip(a['ch'],a['cols']):
            k=2 if col==3 else 1
            X.setdefault(p,[]).extend(a['X'][jj:jj+k]);jj+=k
            triples[p]=triples.get(p,0)+int(col==3)
        assert jj==len(a['X'])
        return tuple((p,triples[p],canonical((*pure[p],*X[p]))) for p in sorted(X))
    # preserve prior indices
    for a in old[i,cs]:
        seen[key(a)]=a
        out.append(a)
    for a in (x for x in ch if x.get('duplicate',False)):
        k=key(a)
        if k in seen:count['duplicate-safe']+=1
        else:
            a=dict(a);a.pop('duplicate',None);out.append(a);seen[k]=a;count['new']+=1;print('new',i,cs,a['ch'],a['cols'])
print('counts',sorted(count.items()),'marks',len(out))
Path('full-blocks-safe.jsonl').write_text(''.join(json.dumps(a,separators=(',',':'))+'\n' for a in out))
