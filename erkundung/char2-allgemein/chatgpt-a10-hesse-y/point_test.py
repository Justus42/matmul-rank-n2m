#!/usr/bin/env python3
# Pointwise defect filter, F13 local witness. No conclusion over extensions from grid.
import sys,ast,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hesse import *
p=13;dat=[ast.literal_eval(x) for x in open(Path(__file__).with_name('u8.ref')) if x.startswith('((')]
C=[]
for a,b,hxy in dat:
 h=hxy[:3];x,y=hxy[3:];q=tensor(a,h,p)+[x];v=[-r%p for r in tensor(b,h,p)]+[y]
 C.append([tensor(a,q,p),[(u-w)%p for u,w in zip(tensor(b,q,p),tensor(a,v,p))],[-u%p for u in tensor(b,v,p)]])
N=[cross(a,b,p) for a,b,s in dat];pts=[(1,a,b) for a,b in itertools.product(range(p),repeat=2)]+[(0,1,a) for a in range(p)]+[(0,0,1)]
# Matrix for u_i=(s_i/n_i(P)) with lambda(k_P)=1, and arbitrary lambda(Tk_P),lambda(Nk_P).
# The relations among all off-point path coefficients impose linear constraints on u.
def equations(I):
 J=[i for i in range(11) if i not in I];R=sum([C[i] for i in J],[]);_,relations=rankker(list(map(list,zip(*R))),3*len(J),p)
 return J,relations

def witnesses(I):
 J,R=equations(I);pool=[]
 for t,n in itertools.product(range(p),repeat=2):
  m=[[(r[3*i]+t*r[3*i+1]+n*r[3*i+2])%p for i in range(len(J))] for r in R]
  r=len(rankker(m,len(J),p)[1]);
  if r:pool.append((t,n,r))
 return pool
if __name__=='__main__':
 from collections import Counter
 sets={tuple(i for i,n in enumerate(N) if dot(n,P,p)==0) for P in pts}
 print('candidate incidence sets',len(sets));counts=Counter()
 for I in sorted(sets):
  W=witnesses(I);counts[len(I),bool(W)]+=1
  if len(I)<=1:print(I,'pairs',len(W),'first',W[:3])
 print('summary',sorted(counts.items()))
