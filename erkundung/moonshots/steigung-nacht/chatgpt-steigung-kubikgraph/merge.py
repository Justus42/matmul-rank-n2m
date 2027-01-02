import sys;sys.path.insert(0,'flow11-deliver');from check import *
import json,itertools
from functools import reduce
XOR=lambda xs:reduce(int.__xor__,xs,0)
def inter(B,C):
 return [Blin(B,h&((1<<len(B))-1))for h in Bker(B+C)]
def fam(T,m):
 # list of independent product terms for each A; minimal exact implies independent B and C inside group.
 F={}
 for a,b,c in T:F.setdefault(a,[]).append((b,c))
 for a,L in F.items():assert rank([b for b,c in L])==rank([c for b,c in L])==len(L)
 return F
def profile(T,m):
 F=fam(T,m);stats=Counter();templates=[]
 for a,b in itertools.combinations(sorted(F),2):
  La,Lb=F[a],F[b];B=inter([s for s,t in La],[s for s,t in Lb]);C=inter([t for s,t in La],[t for s,t in Lb]);
  stats[len(B),len(C)]+=1
  if not(B and C):continue
  Bb=[[Bcoords([s for s,t in L],x)for x in B]for L in (La,Lb)];Cb=[[Bcoords([t for s,t in L],x)for x in C]for L in (La,Lb)];
  # Pair product in terms of independent factors. b,c membership coefficients pairing dot gives drop.
  for i in range(len(B)):
   for j in range(len(C)):
    s=(Bb[0][i]&Cb[0][j]).bit_count()%2;t=(Bb[1][i]&Cb[1][j]).bit_count()%2
    if s or t:
     assert not(s and t)
     templates.append((a,b,s,t,B[i],C[j]));
 print('groups',len(F),'ranks',Counter(map(len,F.values())),'inter',stats,'templates',len(templates),flush=True)
 print('first',templates[:15]);return templates
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];profile(T,16)
