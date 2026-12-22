from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pruefer as p
from contract import wedge
from normal import components,canon
from collections import Counter
import json
from itertools import product,combinations
def bitval(x,v):return (x&v).bit_count()%2
def null(rows,n):
 B=canon(tuple(rows))
 piv={x.bit_length()-1:x for x in B}
 out=[]
 for j in range(n):
  if j not in piv:
   v=1<<j
   for i,x in sorted(piv.items()):
    if bitval(x,v):v^=1<<i
   out.append(v)
 return out
def spanrep(vs,t):
 b={}
 for i,x in enumerate(vs):
  c=1<<i
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k][0];c^=b[k][1]
   else:b[k]=x,c;break
 c=0
 while t:
  k=t.bit_length()-1
  if k not in b:return None
  x,y=b[k];t^=x;c^=y
 return c
def carrier(P,Q,d,ns,masks,s,T):
 h=1+(d==2);n1,n2,t=ns
 pts=[P]+([Q] if h==2 else [])
 vals=[s]+([T] if h==2 else [])
 N=1<<h
 # Each slot role must permit every actual simple label representative.
 roles=[]
 for R,aa in product(range(1,8),range(N)):
  good=True
  for l in range(1,N):
   v=0
   for i,x in enumerate(pts):
    if (aa&l)>>i&1:v^=x
   if any(v not in (0,R,S,R^S) for S in range(1,8) if masks[l]>>S&1):good=False;break
  if good:roles.append((R,aa))
 # evaluate h(u_role)=R*s_role and the t new right directions
 n=len(roles)+3*t+1; e=n-1
 # symbolic image of each generator as three linear masks
 Im=[]
 for j,(R,aa) in enumerate(roles):Im.append(tuple((1<<j) if R>>i&1 else 0 for i in range(3)))
 for j in range(t):Im.append(tuple(1<<(len(roles)+3*j+i) for i in range(3)))
 eqs=[]
 for j,pt in enumerate(pts):
  rr=[0]*3
  for i,(R,aa) in enumerate(roles):
   if aa>>j&1:
    for k in range(3):rr[k]^=Im[i][k]
  n0=[n1,n2][j]
  for i in range(t):
   if n0>>i&1:
    for k in range(3):rr[k]^=Im[len(roles)+i][k]
  for i in range(3):
   row=0
   for k in range(3):
    if wedge(pt,1<<k)>>i&1:row^=rr[k]
   if vals[j]>>i&1:row^=1<<e
   eqs.append(row)
 # for same-label extra, raw value already guaranteed by normal equation; no extra role generator necessary.
 sol=null(eqs,n)
 if not any(x>>e&1 for x in sol):return None
 def embed(v):
  return sum(sum(bitval(v[i],x)<<i for i in range(3))<<(3*k) for k,x in enumerate(sol))
 cols=[embed(v) for v in Im]
 reps=[]
 for a in range(1,8):
  target=sum((a if x>>e&1 else 0)<<(3*k) for k,x in enumerate(sol))
  w=spanrep(cols,target)
  if w is not None:reps.append((a,w))
 return roles,t,reps
def det3(v):
 a,b,c=v
 return (a&wedge(b,c)).bit_count()%2
def generic_rank3(Z):
 # determinant of three binary pencils. A polynomial of degree ≤3 iff nonzero one coefficient.
 vs=[(r&7,r>>3) for r in Z]
 for xyz in combinations(vs,3):
  cc=[0]*4
  for bits in product(range(2),repeat=3):
   cc[sum(bits)]^=det3([xyz[i][bits[i]] for i in range(3)])
  if any(cc):return True
 return False
def run(u,src,out):
 C=Counter();N=[]
 for l in open(src):
  v=json.loads(l)
  B,W,m,masks,cap,rs,witness,vals,K,binok,nonbinok,bin2,nonbin2,ncap,T=v
  P,Qs,ds,ns,_,_=m
  ok=nonbin2; cert=[]
  if nonbin2 and len(K)==2 and B==W:
   s,Tc=components(u,K[1])
   cs=[]
   for c in range(3):
    z=carrier(P,Qs[c],ds[c],ns[c],masks[c],s,Tc[c])
    if z is None:ok=False;break
    cert.append(z)
    cs.extend((a, a<<3, a^(a<<3))[c] for a,w in z[-1])
   if ok:
    Z=canon(tuple(cs))
    # dimension of common kernel of three constant maps ≤4+u
    if len(Z)>4+u:ok=False
    elif len(Z)==4+u and not generic_rank3(Z):
     # u0: original rank12 implies moving restricted to 4-space rank3.
     # u1: original rank≥11; moving restricted rank≥2, not necessarily3.
     if not u:ok=False
    cert.append(Z)
  C[(nonbin2,ok,bin2)]+=1
  if bin2 or ok:
   v[12]=ok
   N.append(v+[cert])
 print('u',u,'carrier',sorted(C.items()),'remain',len(N),flush=True)
 with open(out,'w') as f:
  for v in N:f.write(json.dumps(v,separators=(',',':'))+'\n')
if __name__=='__main__':
 for u in (0,1):run(u,Path(sys.argv[1])/f'contract-{u}.jsonl',Path(sys.argv[2])/f'contract-{u}.jsonl')
