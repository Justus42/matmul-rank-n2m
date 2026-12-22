from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pruefer as p
from carrier import spanrep
from normal import components
from contract import wedge
from collections import Counter
import json
from itertools import product
def dependent(U,P,Qs,ds,opts,K):
 rr=[]
 for e in ((1,0,1),(0,1,1),(1,1,0)):
  out=[]
  for p0,q,a0,a1,b in K:
   # raw wedge constraints in each color (scalar φ=Uχ), correction n^(0).
   L=(p0,q,p0^q); A=(a0,a1,a0^a1)
   for x,y in product(range(2),repeat=2):
    if all(wedge(L[c],U)*a == e[c]*wedge((P if A[c] else 0)^(Qs[c] if b else 0),U) for c,a in enumerate((x,y,x^y))):
     z=q*x ^ Qs[1]*(b*e[0]) ^ P*(a1*e[0])
     out.append(z)
  rr.append(p.rank([U]+out)-1)
 return rr
def run(u,src,out):
 N=[];C=Counter();H=Counter()
 for l in open(src):
  v=json.loads(l)
  B,W,m,masks,cap,rs,witness,vals,K,binok,nonbinok,bin2,nonbin2,ncap,T,cert=v
  P,Qs,ds,ns,_,_=m
  ok=nonbin2
  if u==0 and nonbin2 and len(K)==2 and cert and len(cert)==4:
   s,Tc=components(u,K[1])
   Us=[a for a in range(1,8) if wedge(P,a)==s and wedge(Qs[0],a)==Tc[0] and a not in (P,Qs[0],P^Qs[0])]
   if len(Us)==1:
    U=Us[0]; Z=cert[-1]
    if spanrep(Z,U) is not None and spanrep(Z,U<<3) is not None:
     opts=tuple((*ns[c],masks[c]) for c in range(3));Ks=p.keys(P,Qs,ds,opts)
     rr=dependent(U,P,Qs,ds,opts,Ks);H[tuple(rr)]+=1
     if max(rr)<2:ok=False
  C[(nonbin2,ok,bin2)]+=1
  if bin2 or ok:v[12]=ok;N.append(v)
 print('u',u,'pencil transfer',sorted(C.items()),'dependent',sorted(H.items()),'remain',len(N),flush=True)
 with open(out,'w') as f:
  for v in N:f.write(json.dumps(v,separators=(',',':'))+'\n')
if __name__=='__main__':
 for u in (0,1):run(u,Path(sys.argv[1])/f'contract-{u}.jsonl',Path(sys.argv[2])/f'contract-{u}.jsonl')
