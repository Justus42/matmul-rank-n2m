from common import *
import random

def projectvec(x,u):
 i=u.bit_length()-1
 if x>>i&1:x^=u
 return (x&((1<<i)-1))|((x>>(i+1))<<i)
def projectD(D,m,u):return [basis(sum(projectvec((x>>(m*i))&((1<<m)-1),u)<<((m-1)*i)for i in range(3))for x in V)for V in D]
def spaces(D,m):
 W={}
 for c,V in enumerate(D):
  A=null(V,3*m)
  for P in range(1,8):W[P,c]=basis(null([xor((v>>(m*i))&((1<<m)-1)for i in range(3)if P>>i&1)for v in A],m))
 return W

def candidate(D,m,limit=10000):
 W=spaces(D,m);K=list(W);ints=[]
 for i,(p,c)in enumerate(K):
  for q,d in K[:i]:
   if c==d and p==q:continue
   I=fi(W[p,c],W[q,d]);
   if I:ints.append(list(I))
 U=set();rng=random.Random(44)
 for I in ints:
  if len(I)<=13:U.update(xor(I[i]for i in range(len(I))if h>>i&1)for h in range(1,1<<len(I)))
  else:
   U.update(I);U.update(xor(I[i]for i in range(len(I))if h>>i&1)for h in [rng.randrange(1,1<<len(I))for _ in range(2000)])
 V=[]
 for u in U:
  n=sum(rank(P for P in range(1,8)if not red(u,W[P,c]))for c in range(3));assert n>=2;V.append((n,u))
 return sorted(V,reverse=True),[(len(I))for I in ints]

def run(D,m,rng):
 m0=m;R=[]
 while m>0:
  L,ds=candidate(D,m);d=sum(map(len,D));k=2*m-d
  print('width',m,'k',k,'gap',m-16*k,'candidates',len(L),'intdim',Counter(ds),'hist',Counter(x for x,u in L),flush=True)
  if m<16*k:return R,D,m,True
  if not L:return R,D,m,False
  n=L[0][0];u=rng.choice([u for s,u in L if s==n]);R.append(u);D=projectD(D,m,u);assert sum(map(len,D))==d-n;m-=1
 return R,D,m,False
if __name__=='__main__':
 m,T=load('mixed-mult.json');O,Pi,Y,I,D,*_=data(T,m);D=list(map(basis,D));
 R,E,k,ok=run(D,m,random.Random(42));print('final path',R,ok,flush=True);(PTH/'cuts.json').write_text(json.dumps({'cuts':R,'ok':ok}))
