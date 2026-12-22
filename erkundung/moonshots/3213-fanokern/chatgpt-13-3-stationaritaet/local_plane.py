# Local normal criterion for any support at one Fano line (right plane).
# Fixed line normalized to {1,2,3}; enumerate masks of possible ordered triples.
from itertools import product
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from local_general import basis,rk,t,wedge,V,L
T=[(p,q,p^q) for p,q in product(range(1,4),repeat=2) if p!=q]
def redfun(cols):
 b=basis(cols)
 def f(x):
  for y in b:x=min(x,x^y)
  return x
 return f

def test(bs):
 red=[redfun([t(p,p) for p in (1,2,3) if b>>(p-1)&1]) for b in bs]
 o={(c,p,n):frozenset(red[c](t(p,x)) for x in range(4) if wedge(p,x)==n) for c in range(3) for p in range(1,8) for n in range(8)}
 # proportional binary N0,N1, not both zero; include zero too.
 h=Counter();first=None;geom=Counter()
 for P,Q in product(range(1,8),repeat=2):
  A=sorted(set(wedge(P,x) for x in range(8)));B=sorted(set(wedge(Q,x) for x in range(8)))
  for a,b in product(A,B):
   # include rank1 normals and zero maps in the local coefficient
   N=(0,a,b,a^b)
   for e,d in ([(0,0)] if a==b==0 else [(1,0),(0,1),(1,1)]):
    n0=tuple(x*e for x in N);n1=tuple(x*d for x in N)
    oo=[]
    for c in range(3):
     n=n0 if c==0 else n1 if c==1 else tuple(x^y for x,y in zip(n0,n1))
     aa,bb=o[c,P,n[1]],o[c,Q,n[2]]
     if not aa or not bb:break
     oo.append(({0},aa,bb,{x^y for x in aa for y in bb}))
    if len(oo)!=3:continue
    norms={wedge(1,2)}
    for p,q,r in L:
     nv=V[p,q]
     for l0,l1 in product(range(4),repeat=2):
      u=nv.get((n0[l0],n0[l1]));v=nv.get((n1[l0],n1[l1]))
      if u is None or v is None:continue
      x,y=p^u,q^v
      if x>=4 or y>=4:continue
      if red[0](t(p,x)) in oo[0][l0] and red[1](t(q,y)) in oo[1][l1] and red[2](t(r,x^y)) in oo[2][l0^l1]:norms.add(wedge(p,q))
    nr=rk(norms);h[nr]+=1
    if nr==3:
     geom[P<4,Q<4,P==Q,e,d]+=1
     if first is None:first=(P,Q,a,b,e,d)
 return h,first,geom

def main():
 patterns={tuple(sum(1<<(p-1) for p in {T[i][c] for i in range(6) if k>>i&1}) for c in range(3)) for k in range(1,64)}
 # use color and line-point permutation symmetries; enumerate actual pattern representatives
 from itertools import permutations
 reps={}
 for pat in patterns:
  orb=[]
  for perm in permutations((1,2,3)):
   x=tuple(sum(1<<(perm[i]-1) for i in range(3) if b>>i&1) for b in pat)
   orb.extend(permutations(x))
  reps.setdefault(min(orb),[]).append(pat)
 print('patterns',len(patterns),'orbits',len(reps))
 for pat in sorted(reps):
  h,w,g=test(pat)
  for (i,j,eq,a,b) in g:
   assert not i and not j and (a or b)
   if pat[0].bit_count()==1:assert a==1
   if pat[1].bit_count()==1:assert b==1
   if pat[2].bit_count()==1:assert a^b==1
  print(pat,'multiplicity',len(reps[pat]),'ranks',sorted(h.items()),'witness',w,'geometry',sorted(g.items()))
if __name__=='__main__':main()
