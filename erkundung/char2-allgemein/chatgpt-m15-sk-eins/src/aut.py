from pathlib import Path
from random import Random

def basis(vs):
 d={}
 for x in vs:
  while x:
   i=x.bit_length()-1
   if i in d:x^=d[i]
   else:d[i]=x;break
 return d
def red(x,d):
 for i in sorted(d,reverse=True):
  if x>>i&1:x^=d[i]
 return x
def ker(cols):
 d={};out=[]
 for i,x in enumerate(cols):
  y=1<<i
  while x:
   k=x.bit_length()-1
   if k in d:x^=d[k][0];y^=d[k][1]
   else:d[k]=(x,y);break
  if x==0:out.append(y)
 return out
def lc(g,t):
 a=0
 for i,v in enumerate(g):
  if t>>i&1:a^=v
 return a
def tr(t,g):return sum(lc(g,(t>>(7*r))&127)<<(7*r) for r in range(3))
def invtrans(g):
 return [sum(int((g[j]&v).bit_count()%2==1)<<j for j in range(7)) for v in [next(x for x in range(128) if all((g[i]&x).bit_count()%2==(i==j) for i in range(7))) for j in range(7)]]
def dual(g):
 return [next(x for x in range(128) if all((g[i]&x).bit_count()%2==(i==j) for i in range(7))) for j in range(7)]
rng=Random(2831)
with open('aut.txt','w') as out:
 for line in Path('input/tables.txt').read_text().splitlines():
  T=list(map(int,line.split()));B=basis(T);cols=[]
  for i in range(7):
   for j in range(7):
    g=[0]*7;g[i]=1<<j
    cols.append(sum(red(tr(t,g),B)<<(21*k) for k,t in enumerate(T)))
  K=ker(cols);G=[]
  for _ in range(1000):
   x=lc(K,rng.randrange(1<<len(K)));g=[(x>>(7*i))&127 for i in range(7)]
   if len(basis(g))!=7 or g in G:continue
   assert all(red(tr(t,g),B)==0 for t in T)
   G.append(g)
   if len(G)==10:break
  print('endom dim',len(K),'generators',len(G))
  print(len(G),*sum((dual(g) for g in G),[]),file=out)
