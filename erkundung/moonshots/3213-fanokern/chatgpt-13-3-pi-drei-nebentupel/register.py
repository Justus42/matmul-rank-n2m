from pathlib import Path
import sys
import json
from collections import defaultdict, Counter
from itertools import permutations
def do(u,src,out):
 mods=defaultdict(list)
 J=defaultdict(set)
 if u==0:
  for l in open(Path(sys.argv[2])/"jointbudget.txt"):
   if l.startswith("case "):
    a=l.split()
    for tok in a[a.index("ids")+1:]:
     i,j=tok.split(":");J[int(i)]|={tuple(map(int,x.split(","))) for x in j.split(";") if x}
 records=[json.loads(l) for l in open(src)]
 for i,v in enumerate(records):
  B,W,m,masks,cap,rs,witness,vals,N,binok,nonbinok,bin2,nonbin2,ncap=v[:14]
  mods[tuple(B),tuple(W)].append((i,max(cap if bin2 else -1,ncap if nonbin2 else -1)))
 rows=[]
 for l in open(Path(__file__).resolve().parent/'input.jsonl'):
  r=json.loads(l)
  n=16+u-r['kappa0']; sigs=[]
  for wi,B,W in r['width_signatures']:
   M=[]
   for perm in permutations(range(3)):
    bb=tuple(B[c] for c in perm); ww=tuple(W[c] for c in perm)
    M.extend([list(perm)+[i] for i,cap in mods.get((bb,ww),()) if cap>=n and (u or any(j>=r["j"] and D>=r["D"] and C>=r["D"]+r["kappa0"] for j,D,C in J[i]))])
   if M:sigs.append([wi,B,W,M])
  if sigs: rows.append({**{k:v for k,v in r.items() if k not in ('width_signatures','sides')},'side':[u,1,1],'width_signatures':sigs})
 print('u',u,'remaining rows',len(rows),'signatures',sum(len(r['width_signatures']) for r in rows),'rows by kappa',sorted(Counter(r['kappa0'] for r in rows).items()),'classes',sorted({tuple(sorted(zip(s[1],s[2]))) for r in rows for s in r['width_signatures']}),flush=True)
 with open(out,'w') as f:
  for r in rows:f.write(json.dumps(r,separators=(',',':'))+'\n')
if __name__=='__main__':
 for u in (0,1):do(u,Path(sys.argv[1])/f'contract-{u}.jsonl',Path(sys.argv[2])/f'final-{u}.jsonl')
