from itertools import product
from collections import defaultdict, Counter
import json
ms=[10,11,12,13,14,15,19]
ID={
10:{(0,0,0):'A10'},
11:{(0,0,0):'A11',(0,1,0):'E11'},
12:{(0,0,0):'12.1/A12',(0,1,0):'12.3/C12'},
13:{(0,0,0):'13.1',(0,0,1):'13.2',(0,1,0):'13.3',(1,0,0):'13.5',(1,1,0):'13.7'},
14:{(0,0,0):'14.1',(0,0,1):'14.2',(0,1,0):'14.3',(0,1,1):'14.7',(0,2,0):'14.8',(1,0,0):'14.5',(1,1,0):'14.9'},
15:{(0,0,0):'15.1',(0,0,1):'15.2',(0,1,0):'15.3',(0,1,1):'15.9',(0,2,0):'15.10',(1,0,0):'15.6',(1,1,0):'15.12',(2,1,0):'15.17'},
19:{(0,0,0):'19.straff'}}
expected_raw=[1,2,2,5,7,8,1]
expected_filtered=[1,2,2,3,5,5,1]
def enumeration(m):
 counts=Counter();rows=[]
 # k>=1 or >=2 at m19; DIM bounds k from above
 for k in range(1+(m==19),m//8+1):
  for g,d,e in product(range(m+1),repeat=3):
   h=m-8*k-2*g-3*d-3*e
   if h<0:continue
   n=3*k+g+d+e;S=2*m-k-g
   counts['DIM_s0']+=1
   # Direct-square Lemma F implies 2n<=m (input not K)
   if 2*n>m:continue
   counts['F']+=1
   lo=max(0,3*n-m);hi=g+2*d
   if lo>hi or m<9*k+2*g+d+3*e:continue
   counts['K']+=1
   if g==0 and d>0:hi-=1 # for rho=0 and d>0 the upper bound also holds
   if hi<lo:continue
   counts['K+']+=1
   if d==0 and 6*n>S:continue
   counts['Q0']+=1
   if d==0:
    # Frobenius + 6n=dim HP2 imply HP1 independent (also follows d0 error freedom)
    hi=0
   rows.append((ID[m][g,d,e],(k,g,d,e,h,n),(lo,hi),2*g<=d+e))
   if 2*g<=d+e:counts['SK']+=1
 return counts,rows
def local(m,p,rr):
 k,g,d,e,h,n=p;lo,hi=rr;S=2*m-k
 assert g==0
 if d==0:
  return []
 out=[]
 for rho in range(lo,hi+1):
  kh=3*n-rho
  for L,u,do,q in product(range(3*n,S+1),range(2*d+1),range(d+1),range(d+1)):
   if kh>m or u<rho or u>do+q:continue
   if rho>0 and rho>=do+q:continue # strict saturation (K+)
   if L>6*n-3*rho or not 3*n<=3*kh-L<=m+k:continue
   if kh==m and L!=S:continue
   if S-L>3*(m-kh):continue
   # common cubic budget (HP3 lower/upper and projected quadratic relations)
   a=3*kh-L
   HP3lo=max(3*kh,L-u+3*n)
   HP3hi=min(3*m+d,10*n,3*L)
   if rho>0:HP3hi=min(HP3hi,10*n-6) # at least one relation times P2 independent
   if HP3lo>HP3hi:continue
   if HP3lo+6*(m-kh)-3*(m+k-a)-e>3*m+d:continue
   # if HP1=J, HP2=S, HP3=C
   if kh==m and not HP3lo<=3*m+d<=HP3hi:continue
   out.append((kh,L,u,do,q,do+q-u))
 return out
allrows={}
for m,num,num2 in zip(ms,expected_raw,expected_filtered):
 cnt,rows=enumeration(m)
 assert len(rows)==num and cnt['SK']==num2
 print(f"m={m} {dict(cnt)}")
 allrows[m]=[]
 for id,p,rr,sk in rows:
  k,g,d,e,h,n=p
  print(f"  {id:10} {p} rho={rr} 2g<=d+e={sk}")
  row={'id':id,'profile':p,'rho':rr,'SK':sk}
  if sk:
   c=m-3*n if d==0 else None
   if d==0:
    delta=2*m-k-g-6*n;hcomp=3*(m-c)-0 # unused
    hh=3*c-delta
    print(f"    d0: complement={c}, S/HP2={delta}, partial_lifts={hh}")
    assert hh==h
    row['d0']=[c,delta,hh]
   else:
    loc=local(m,p,rr);row['local']=loc
    pairs=defaultdict(set)
    for kh,L,u,do,q,l0 in loc:pairs[(kh,L)].add((u,do,q,l0))
    print("    local",len(loc),{x:len(v) for x,v in sorted(pairs.items())})
    if id in ['E11','12.3/C12','14.7']:print("    tuples",loc)
  allrows[m].append(row)
with open("architecture.json","w") as f:json.dump(allrows,f,indent=2,sort_keys=True)
