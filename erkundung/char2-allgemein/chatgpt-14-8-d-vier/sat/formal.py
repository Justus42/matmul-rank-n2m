import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)));import importlib;m=importlib.import_module('pure_space')
from collections import Counter
# H=F4^5, R=(X0,X1,X2,0,0); linear slots 5 labels x3 outer.
# formal quadrics monomials xx,xy,xz,yy,yz,zz.
mon=[(i,j) for i in range(3) for j in range(i,3)]
def mult(L,a):
 out=0
 for h in range(5):
  for i in range(3):
   for j in range(3):
    if a>>j&1:
     out^=((L>>(2*(3*h+i)))&3)<<(2*(6*h+mon.index(tuple(sorted((i,j))))))
 return out
R=m.pack((1<<0)|(1<<4)|(1<<8))
R2=[mult(R,1<<i) for i in range(3)]
Q=m.pack(sum(1<<(6*i+mon.index((i,i))) for i in range(3)))
def calc(v,d):
 # compute right forms annihilate other point subspaces, incl R
 X=[]
 for p,r in enumerate(v,1):
  E=[(r>>(10*j))&1023 for j in range(5) if (r>>(10*j))&1023]
  ls=m.null(m.extend({},E),5)
  X.append([sum(((l>>(2*h))&3)<<(2*(3*h+i)) for h in range(5) for i in range(3) if p>>i&1) for l in ls])
 r=m.rank(x for xs in X for x in xs)
 cuts=[]; E=[]
 for i,p in enumerate(range(1,8)):
  M=m.extend({},[x for j,xs in enumerate(X) if j!=i for x in xs])
  # null includes R, correct
  L=m.null(M,15);cuts.append(len(L)-1)
  for l in L:
   for a in m.Vs[p]:E.append(mult(l,a))
 B=m.extend({},R2+E)
 de=len(B)-3
 return (d,14-r,tuple(sorted(cuts)),de,len(m.extend(B,[Q]))==len(B))
c=Counter()
for ln in open('joint-high.txt'):
 *v,B,d=map(int,ln.split())
 c[calc(v,d)]+=1
print('formal U coefficient price')
for k,n in sorted(c.items()):print(k,n)
