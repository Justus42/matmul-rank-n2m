# Supplementary small certificate for theta=3 after the common key filter.
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from uone import *
from independent import span,rk,ten,con as independent_con
def directW(e,C,S):
 W=[set()for _ in range(7)]
 for i in S:
  l,a,t=keys(e)[i]
  kk=tuple(sum(v<<j for j,v in enumerate(C[c][t[c]]))for c in range(3))
  Z=[v for v in range(8)if all(wedge(p,v)==k for p,k in zip(l,kk))]
  assert len(Z)==1
  for f in range(1,8):
   inn=[c for c,p in enumerate(l)if not par(f&p)]
   if len(inn)==1:W[f-1].add(ten(Z[0],(1,2,3)[inn[0]],2))
 return tuple(tuple(sorted(span(x)))for x in W)
def annsp(cod):
 if cod==1:return tuple((a,)for a in range(1,64))
 assert cod==2
 return tuple(sorted({tuple(sorted((a,b,a^b)))for a,b in itertools.combinations(range(1,64),2)}))
def main():
 G=set();states=set();rows=Counter();gaps=Counter();wcache={}
 for l in open(BASE/'work'/'rest-u1.jsonl'):
  _,i,a,R=json.loads(l)
  if sum(x==2 for x in a[2])!=3:continue
  P,Q,e,B,w,ts,n,C=ckrow(a,1);rows[n]+=1
  for k,S0 in R:
   S=tuple(S0);key=(e,C,n,S)
   if n==1:
    if key not in wcache:wcache[key]=directW(e,C,S)
    W=wcache[key];wt=rk(x for B in W for x in B)
    for h in range(5,(14-k+wt)//3+1):
     if 0<=3*h-14+k<=6:G.add((k,h,W))
    continue
   if (key,k) in states:continue
   states.add((key,k))
   for J,d,D in templates(n):
    W,_=wfdata(e,C,n,S,D,d);V=visible(e,C,n,S,D,d);wt=rank(x for B in W for x in B)
    gap=3*len(V)-14+k+3*(4-(n-len(J)))-wt
    assert gap>0
    gaps[n,gap]+=1
 print('theta3 with n=1/2/3 after key test',sorted(rows.items()))
 print('larger coefficient types',len(states),'gap histogram',sorted(gaps.items()))
 ct=Counter();before=Counter()
 for k,h,W in sorted(G):
  wt=span(x for B in W for x in B);cod=3*h-14+k
  assert h==5 and k in (0,1)
  for ann in annsp(cod):
   U={x for x in range(64)if all(not par(b&x)for b in ann)}
   if len({x^y for x in U for y in wt})!=64:continue
   before[k]+=1
   ok=True
   for f,B in enumerate(W,1):
    sup={x^y for x in U for y in B}
    if any(ten(a,independent_con(f,x,2),2)not in sup for x in U for a in (1,2,4)):
     ok=False;break
   if ok:ct[k]+=1
 assert not ct
 print('scalar geometry counts',sorted(Counter((k,h)for k,h,W in G).items()),'union-compatible',sorted(before.items()),'all seven UC1',sorted(ct.items()))
if __name__=='__main__':main()
