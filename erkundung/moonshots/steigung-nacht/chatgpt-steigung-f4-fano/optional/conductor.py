from model import *
def gfbasis(rows,n):
 piv={}
 for r in rows:
  r=list(r)
  for i in range(n):
   a=r[i]
   if not a:continue
   if i not in piv:
    ai=inv(a)
    for j in range(i,n):r[j]=mul(r[j],ai)
    piv[i]=r;break
   v=piv[i]
   for j in range(i,n):r[j]^=mul(a,v[j])
 return piv
def gfnull(rows,n):
 piv=gfbasis(rows,n); ret=[]
 for j in range(n):
  if j in piv:continue
  x=[0]*n;x[j]=1
  for i,r in sorted(piv.items(),reverse=True):
   for k in range(i+1,n):
    if r[k] and x[k]:x[i]^=mul(r[k],x[k])
  ret.append(x)
 return ret
def prod(a,b):return [mul(x,y) for x,y in zip(a,b)]
def conduct(F,P):
 n=len(F[0]);Q=gfnull(F,n)
 return gfnull([prod(q,p) for q in Q for p in P],n)
def functions(s=2):
 n=[[cross(z&7,z>>3)>>i&1 for z in A] for i in range(3)]
 a=[[z>>i&1 for z in A] for i in range(3)]
 b=[[z>>(i+3)&1 for z in A] for i in range(3)]
 l=[[x^mul(s,y) for x,y in zip(p,q)] for p,q in zip(a,b)]
 F=n+[prod(l[i],c[j]) for c in [a,b] for i in range(3) for j in range(i,3)]
 return n,F,l,a,b
if __name__=='__main__':
 for s in [2,3,7]:
  n,F,*_=functions(s)
  G=conduct(F,n)
  print('s',s,'rankF',gfrank(F),'conductor N→F',len(G),'norm disjoint growth',gfrank([prod(f,g) for f in n for g in G]))
  for g in G:
   print('  ',Counter(g))
