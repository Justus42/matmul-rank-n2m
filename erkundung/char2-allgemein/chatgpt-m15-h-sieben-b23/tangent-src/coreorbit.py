from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from endom import *
from collections import Counter
def mul(a,b):return ((a if b&1 else 0)^((a<<1)^ (7 if a&2 else 0) if b&2 else 0))
def inverse(a):return next(b for b in range(1,4) if mul(a,b)==1)
def gfker(eq,n):
 D={}
 for row in eq:
  row=list(row)
  while any(row):
   k=next(i for i,x in enumerate(row) if x);a=row[k]
   if k in D:row=[x^mul(a,b) for x,b in zip(row,D[k])]
   else:
    D[k]=[mul(x,inverse(a)) for x in row];break
 out=[]
 for j in range(n):
  if j in D:continue
  x=[0]*n;x[j]=1
  for k in sorted(D,reverse=True):
   for i in range(k+1,n):x[k]^=mul(D[k][i],x[i])
  out.append(x)
 return out
def grank(A,n):return n-len(gfker(A,n))
def gspan(B,n):
 R=[[0]*n]
 for x in B:R += [[a^mul(k,b) for a,b in zip(y,x)] for y in R for k in (1,2,3)]
 return R
def row_norm(A):
 # canonical row basis via right kernel twice
 return tuple(tuple(r) for r in gfker(gfker(A,5),5))
def orbit_pred(m,V,F4):
 X,F,L=make_core(m);J=tangentJ(F,X);H=canonical_H(X,3)
 assert set(span(V))==set(span(transport(F,8)))
 # H^0 M as coefficient rows of V; J basis fixed
 C=[[[ (encode(mult(h,k,8,3),V)>>i)&1 for i in range(5)] for h in H] for k in J]
 R=[];dimhist=Counter()
 for A in F4:
  N=gfker(A,5);assert len(N)==2
  eq=[]
  for i in range(3):
   for v in N:
    eq.append([sumxor(mul(a,b) for a,b in zip(c[i],v)) for c in C])
  K=gfker(eq,len(J));dimhist[len(K)]+=1
  yes=False
  for x in gspan(K,len(J)):
   Hx=[[sumxor(mul(k,c[i][j]) for k,c in zip(x,C)) for j in range(5)] for i in range(3)]
   if grank(Hx,5)==3:yes=True;break
  if yes:R.append(A)
 print('orbit',m,'end',len(J),'F4',len(F4),'compatible',len(R),'hom dimensions',sorted(dimhist.items()))
 return R
def sumxor(xs):
 r=0
 for x in xs:r^=x
 return r
if __name__=='__main__':
 path=Path(__file__).parent/'data'
 F4={}
 for line in (path/'coreF4-rest.txt').read_text().splitlines():
  a=list(map(int,line.split()));m=tuple(a[:7]);F4.setdefault(m,[]).append([a[7+i*5:12+i*5] for i in range(3)])
 out=[]
 for line in (path/'core-models.txt').read_text().splitlines():
  a=list(map(int,line.split()));m=tuple(a[:7]);V=a[7:]
  R=orbit_pred(m,V,F4[m])
  out.extend(' '.join(map(str,[*m,*sum(A,[])])) for A in R)
 Path('orbitF4.txt').write_text('\n'.join(out)+'\n')
