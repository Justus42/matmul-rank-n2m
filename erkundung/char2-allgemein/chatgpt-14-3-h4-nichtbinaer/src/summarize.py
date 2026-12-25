import sys,json,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pilot import masks
from defect import key_twist
from relations import tn,par
BASE=Path(__file__).resolve().parent.parent
ms=dict(masks()); results={}; lines=[]
for j in range(2):
 for l in open(BASE/'work'/f'lift2-{j}.out'):
  a=l.split()
  if a[0]=='active':continue
  id=int(a[0]);assert id not in results and a[1] in ('OUT','LIMIT','PASS');results[id]='OUT' if a[1]=='OUT' else 'OPEN';lines.append((id,l.strip()))
# sorted exact reference, including witness lines separately if any
(BASE/'work'/'lift-all.out').write_text(''.join(l+'\n'for _,l in sorted(lines)))
lookup={};maps=[]
for l in open(BASE/'work'/'lift-map.jsonl'):
 oi,mem,ids=json.loads(l);maps.append((oi,mem,ids));
 for j in ids:results.setdefault(j,'OPEN')
 st='OUT' if all(results[j]=='OUT' for j in ids)else 'offen'
 for i,s,W in mem:
  k=(i,tuple(s));assert k not in lookup;lookup[k]=(oi,st,tuple(j for j in ids if results[j]!='OUT'))
assert set(results)=={j for _,_,ids in maps for j in ids}
B=collections.Counter();R=[];sub=[];src=lambda f:[json.loads(l)for l in open(BASE/'work'/f)]
for i,a in ms.items():B[('input',a[0]==a[1],max(a[8:10])>1)]+=1
for f in ('local-rest.jsonl','defect-rest.jsonl','global-rest.jsonl'):
 for i,a in src(f):B[(f,a[0]==a[1],max(a[8:10])>1)]+=1
kcase=collections.Counter();omega=collections.Counter();widths=collections.Counter();br=collections.Counter()
for i,rs in src('global-selections.jsonl'):
 a=ms[i];rr=[]
 g=a[7];g1=int(g!='only2');g2=int(g!='only1');n1=(g1<<1)|(a[8]<<2);n2=(g2<<1)|(a[9]<<2)if a[0]==a[1]else g2|(a[9]<<2);a0=next(p for p in range(1,8)if not par(p&n1)and not par(p&n2))
 for h,name,k,s,W in rs:
  if k==0:
   oi,st,ids=lookup[(i,tuple(s))]
   if st=='OUT':continue
  else:oi,st,ids=None,'K2-nicht-gehoben',()
  o=sum(key_twist(a[0],a[1],g,a[8],a[9],j)not in (0,tn(a0,1,2))for j in s)
  rr.append([h,name,k,s,W,oi,st,list(ids),o]);br[(h,k,st)]+=1
  omega[(k,o)]+=1
 if rr:
  R.append([i,a]);sub.append([i,rr]);kcase[tuple(sorted({x[2]for x in rr}))]+=1;widths[(tuple(a[3]),tuple(a[4]))]+=1;B[('final',a[0]==a[1],max(a[8:10])>1)]+=1
for kind in ['input','local-rest.jsonl','defect-rest.jsonl','global-rest.jsonl','final']:
 print(kind, sum(v for (f,eq,non31),v in B.items()if f==kind), sorted((eq,non31,v)for(f,eq,non31),v in B.items()if f==kind))
print('raw graph results',dict(sorted(collections.Counter(results.values()).items())))
print('orbits',len(maps),'members',len(lookup),'branches',sorted(br.items()))
print('remaining rows',len(R),'excluded',len(ms)-len(R),'k cases',sorted(kcase.items()),'omega cases',sorted(omega.items()))
print('widths',sorted(widths.items()))
(BASE/'work'/'rest.jsonl').write_text(''.join(json.dumps(a,separators=(',',':'))+'\n'for a in R));(BASE/'work'/'rest-branches.jsonl').write_text(''.join(json.dumps(a,separators=(',',':'))+'\n'for a in sub))
