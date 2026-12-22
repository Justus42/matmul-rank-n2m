import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pruefer as p
from local import masks_for
from itertools import product
from collections import Counter
import json
def do(u,src,out):
 C=Counter(); output=[]
 for line in open(src):
  B,W,m,cnt=json.loads(line)
  P,Qs,ds,ns,cap,rr=m
  opts=[]
  for c in range(3):
   n1,n2,t=ns[c]
   z=masks_for(P,Qs[c],B[c],W[c],ds[c],n1,n2)
   if z is None:
    oo=p.locopts(P,Qs[c],B[c],W[c],ds[c],c==2 and u==0)
    z=[(v[3],None) for v in oo if v[:3]==(n1,n2,t)]
   opts.append(z)
  N=0
  for M in product(*opts):
   oo=tuple((*ns[c],M[c][0]) for c in range(3))
   if not p.check_single(ds,oo):continue
   Ks=p.keys(P,Qs,ds,oo); kcap=p.rcap(Ks)
   if kcap<7+u:continue
   need=[max(0,16+u+B[c]-3*W[c]) for c in range(3)]
   star=(Qs[0],Qs[1])
   rs=[]
   for c in range(3):
    vs=[p.cross(P,Qs,star,ds,oo,k,c,c==2 and u==0) for k in Ks]
    rs.append(p.rank([a+((b<<6) if u or c==2 else 0) for a,b in vs]))
   if any(a<b for a,b in zip(rs,need)):continue
   output.append([B,W,m,[v[0] for v in M],kcap,rs,[v[1] for v in M]])
   N+=1
  C[N]+=1
 print('u',u,'number of local model tuples',len(output),'coarse records',sum(C.values()),'coarse surviving',sum(v for k,v in C.items() if k),'max models per coarse',max(C), 'by beta',Counter(tuple(sorted(v[0])) for v in output),flush=True)
 with open(out,'w') as f:
  for v in output:f.write(json.dumps(v,separators=(',',':'))+'\n')
if __name__=='__main__':
 for u in (0,1):do(u,Path(sys.argv[1])/f'models-{u}.jsonl',Path(sys.argv[2])/f'local-{u}.jsonl')
