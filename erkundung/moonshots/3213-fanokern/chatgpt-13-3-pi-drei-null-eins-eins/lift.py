"""One more exact finite test: lift simultaneous quotient witnesses' right maps
to the split five-map image, keeping fixed three point carriers."""
from itertools import product
from pathlib import Path
from collections import Counter
import json
from functools import lru_cache
P=Path(__file__).resolve().parent
def basis(xs):
 b={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:b[k]=x;break
 return b
def rank(xs):return len(basis(xs))
def span(xs):
 a=[0]
 for x in xs:
  if x not in a:a += [y^x for y in a]
 return set(a)
def xor(xs):
 a=0
 for x in xs:a^=x
 return a
def par(x):return x.bit_count()%2
def ten(p,x):return sum(x<<(16*i) for i in range(3) if p>>i&1)
def vec(p,h):return sum(p<<(3*i) for i in range(3) if h>>i&1)
def w(a,b):
 return (((a>>1&1)*(b>>2&1))^((a>>2&1)*(b>>1&1)))|((((a>>2&1)*(b&1))^((a&1)*(b>>2&1)))<<1)|((((a&1)*(b>>1&1))^((a>>1&1)*(b&1)))<<2)
def keb(p,v):return w(p,v&7)|(w(p,v>>3&7)<<3)
def eps(c,s):return (s,s<<3,s^(s<<3))[c]
def norm(p,x):return sum(w(p,(x>>(3*j))&7)<<(3*j) for j in range(5))
C=Counter();out=[]
for l in (P/'rest-models.jsonl').read_text().splitlines():
 m=json.loads(l);id=m['config'];k=m['k'];img=m['map'];chq=m['chi'];K=m['active_keys'];sl=m['slot_order'][:-1]
 # The quotient form is independent of the actual choice of pure correction
 # values in the formal T spaces. Test the actual projected x,y choices.
 # For k=2, all λ choices are represented by 16 subspaces of A* on the
 # three constant channels, and 16 values on the four-dimensional moving block.
 f2=next((x for x in range(1,1<<k) if x!=chq),0)
 def evq(a):return par(f2&a)
 DD=[[[] for p in range(8)] for c in range(3)]
 for a,(c,p,j) in enumerate(sl):DD[c][p].append(img[a])
 D=[[span(x) for x in c] for c in DD]
 u=DD[0][4][0] # sole forced point carrier outside inactive right span
 assert u and evq(0)==0
 # normalizing model0: r0=z0=u, r1=v,z1=w in actual carrier representatives
 for d in (3,4):
  ZB=[4,24,40] if d==3 else [4,8,16,32]
  MB=ZB+([64] if d==3 else [])
  zval=[xor(MB[j] for j in range(4) if a>>j&1) for a in range(16)]
  zi={v:i for i,v in enumerate(zval)}
  V=span(ZB)
  J=span((p if delta&1 else 0)^(p<<3 if delta&2 else 0) for delta in (1,2,3) for p in range(1,8) if (p if delta&1 else 0)^(p<<3 if delta&2 else 0) in V and sum(((q if delta&1 else 0)^(q<<3 if delta&2 else 0)) in V for q in range(1,8))>=3)
  assert len(J)*2==len(V)
  chi=lambda z:int((z&63) not in J)
  # All subspaces of the 3-dimensional space of constant covectors.
  const={(0,0,0)}
  for n in range(1,4):
   for fs in product(range(8),repeat=n):
    b=basis(fs)
    if len(b)==n:const.add(tuple(sorted(b.values()))+(0,)*(3-n))
  # duplicate normalizations are harmless; each actual covector triple normalizes by GL3
  if k==1:const={(0,0,0)}
  for fs in sorted(const):
   for lam in range(16 if k==2 else 1):
    if k==2 and (par(lam&zi[4])!=evq(u) or any(par(lam&zi[z]) for z in (40,48))):continue
    @lru_cache(None)
    def proj(p,alp,z):
     xx=chi(z)
     yy=par(lam&zi[z])^par(p&xor(fs[j] for j in range(3) if alp>>j&1))
     # unique quotient output bits from chi, lambda
     return next(a for a in range(1<<k) if par(chq&a)==xx and (k==1 or evq(a)==yy))
    # Every active key with same projected pair as the witness must have at least
    # one exact raw moving/constant lift. All 16 hidden/moving words allowed.
    active=[];ok=True
    for (p,q,key,xb,yb),(pp,qq,px,py) in zip(K,m['active_projection']):
     assert (p,q)==(pp,qq) # coordinates already checked upstream
     ac=[key&1,key>>1&1,(key&1)^(key>>1&1)];bt=key>>2
     xx=[];yy=[]
     for alp,z in product(range(8),zval):
      if proj(p,alp,z)==px and keb(p,z)==eps(0,(2 if ac[0] else 0)^(1 if bt else 0)):xx.append((alp,z))
      if proj(q,alp,z)==py and keb(q,z)==eps(1,(2 if ac[1] else 0)^(1 if bt else 0)):yy.append((alp,z))
     poss=[(ten(q,vec(p,a)|(x<<9)),vec(p,a)|(x<<9),vec(q,a)|(y<<9)) for a,x in xx for b,y in yy if a==b and keb(p^q,x^y)==eps(2,2 if ac[2] else 0)]
     if not poss:ok=False;break
     active.append(poss)
    if not ok:continue
    C[(k,d,'active')]+=1
    # same full inactive image and actual right projection kernel.
    ip=[];ic=[];inr=[]
    for p,q in product(range(1,8),repeat=2):
     if p>=q:continue
     for alp,x,y in product(range(8),zval,zval):
      if keb(p,x) or keb(q,y) or keb(p^q,x^y) or proj(p,alp,x) or proj(q,alp,y):continue
      a=vec(p,alp)|(x<<9);b=vec(q,alp)|(y<<9)
      inr.extend((a,b));ip.extend((ten(p,a),ten(q,b),ten(p^q,a^b)));ic.append(ten(q,a))
    j=13-k;kap=16-len(K);Din=22-len(sl)
    if rank(inr)<j or rank(ip)<Din or rank(ip+ic)<Din+kap:continue
    C[(k,d,'in')]+=1
    # All actual pure points must land in the designated projected slot spans.
    pure=[];purec=[[] for _ in range(3)];allc=[[] for _ in range(3)]
    for c in range(3):
     for p,alp,z in product(range(1,8),range(8),zval):
      if not keb(p,z) and proj(p,alp,z) in D[c][p]:
       v=vec(p,alp)|(z<<9);a=ten(p,v);pure.append(a);purec[c].append(a)
    if rank(pure)<22 or any(rank(purec[c])<([8,8,6][c]) for c in range(3)):continue
    C[(k,d,'pure')]+=1
    # package/extra generators in visible colours chosen as actual carriers;
    # all missing r2 lifts are allowed, preserving prescribed quotient.
    r2p=img[-1]
    R2=[vec(1,alp)|(z<<9) for alp,z in product(range(8),zval) if keb(1,z)==eps(2,2) and proj(1,alp,z)==r2p]
    if not R2:continue
    gen=[ten(1,4<<9),ten(2,4<<9),ten(1,40<<9),ten(2,48<<9)]+[ten(1,r) for r in R2]
    if rank(pure+gen)<27:continue
    C[(k,d,'D')]+=1
    E=pure+gen+ic+[a[0] for ps in active for a in ps]
    if rank(E)<39:continue
    C[(k,d,'full')]+=1
    out.append(dict(config=id,k=k,d=d,constant_covectors=fs,moving_covector=lam,rank_IN=rank(inr),rank_IP=rank(ip),rank_IC=rank(ip+ic),rank_pure=rank(pure),rank_D=rank(pure+gen),rank_E=rank(E)))
print(sorted(C.items()));print('lift forms',len(out),Counter((x['k'],x['d']) for x in out))
with open(P/'lift-witnesses.jsonl','w') as f:
 for x in out:f.write(json.dumps(x,separators=(',',':'))+'\n')
