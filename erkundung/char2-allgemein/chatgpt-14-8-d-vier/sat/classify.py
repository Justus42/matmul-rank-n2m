import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import importlib
m=importlib.import_module('pure_space')
from collections import Counter
def Xspan(p,ls):
 return [sum(l<<(10*i) for i in range(3) if p>>i&1) for l in ls]
def stat(v,B,d):
 L=[m.null(m.extend({},[(r>>(10*j))&1023 for j in range(5) if (r>>(10*j))&1023]),5) for r in v]
 X=[Xspan(p,l) for p,l in enumerate(L,1)]
 r=m.rank(x for xs in X for x in xs)
 cuts=[14-m.rank(x for j,xs in enumerate(X) if j!=i for x in xs) for i in range(7)]
 # image X in A⊗label 15 (hyperplane). compute annihilator excluding p modulo R
 forms=[]
 for p,xs in enumerate(X,1):
  bb=m.extend({0:0},[]) if False else m.extend({},[m.pack(1|1<<6|1<<12)]) if False else m.extend({},[])
  for j,ys in enumerate(X,1):
   if j!=p:
    for x in ys:m.add(bb,x)
  for l in m.null(bb,15):
   forms.append(sum(l<<(30*i) for i in range(3) if p>>i&1))
 # quotient aR
 R=m.pack((1<<0)|(1<<6)|(1<<12))
 ar=[R<<(30*i) for i in range(3)]
 rank1=m.rank(forms+ar)-3
 I=5-m.rank((r>>(10*j))&1023 for r in v for j in range(5) if (r>>(10*j))&1023)
 return B,d,14-r,tuple(sorted(cuts)),rank1,I
for file in sys.argv[1:]:
 c=Counter()
 for ln in open(file):
  *v,B,d=map(int,ln.split())
  if d<2:continue
  c[stat(v,B,d)]+=1
 print(file)
 for k,n in sorted(c.items()):print(k,n)
