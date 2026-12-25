import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from eq import *
from functools import lru_cache
def xor(v):
 x=0
 for a in v:x^=a
 return x
def bit(R,a,N):return 1<<((N-1)*(R-1)+a-1)
def lbit(R,a):return 1<<(3*(R-1)+a-1)
@lru_cache(None)
def local(Ps,ts,b,w):
 d=b-w;n=len(Ps);N=1<<(n+d);out=set()
 assert d in (0,1)
 for ep in ((),) if d==0 else ((r,) for r in range(1,8)):
  pts=ep+Ps
  G={a:xor(tn(p,t) for i,(p,t) in enumerate(zip(Ps,ts)) if a>>(i+d)&1) for a in range(1,N)}
  initL=sum(bit(R,a,N) for R in range(1,8) for a in range(1,N) if a>>d and G[a] in {tn(R,t) for t in range(4)})
  initD=sum(1<<a for a in range(1,N) if G[a]==0)
  roles=set()
  for aj,R in itertools.product(range(N),range(1,8)):
   F={a:xor(p for i,p in enumerate(pts) if (a&aj)>>i&1) for a in range(1,N)}
   roles.add((sum(bit(p,a,N) for p in range(1,8) for a in range(1,N) if a>>d and F[a] in (0,p,R,p^R)),sum(1<<a for a in range(1,N) if F[a] in (0,R))))
  states={(initL,initD)}
  for j in range(w):
   ss={(ll&l,dd&z) for ll,dd in states for l,z in roles}
   if ss==states:break
   states=ss
  for L,D in states:
   if D:continue
   mask=sum(lbit(R,a) for R in range(1,8) for a in range(1,1<<n) if any(L&bit(R,(a<<d)|k,N) for k in range(1<<d)))
   if n==2 and any(mask&lbit(R,3) for R in range(1,8)):continue
   out.add(mask)
 return tuple(sorted(out))
def main():
 R=[json.loads(l) for l in open('rest-eq.jsonl')]
 C=collections.Counter();out=set()
 for P,Q,e,b,w,ts,t,m,cap,col in R:
  kk=keys(e);m=int(m,16)
  sel=[x for i,x in enumerate(kk) if m>>i&1];D=e.index(2)
  masks=local((P,Q[D]),tuple(ts[D]),b[D],w[D])
  # both label support at their native points (follows by construction)
  ms=set()
  for ml in masks:
   v=tuple(i for i,x in enumerate(kk) if m>>i&1 and (not x[2][D] or ml&lbit(x[0][D],x[2][D])))
   if v:ms.add(v)
  hh=sum(x>y and x+1+(j==2)>=11 for x,y,j in zip(b,w,e));need=7
  ok=False
  for vv in ms:
   sel=[kk[i] for i in vv];cap,rr=metrics(P,Q,e,ts,sel)
   if not any(l==tuple(Q) and a==4 for l,a,_ in sel):continue
   if cap<need or any(v<max(0,18+x-3*y) for v,x,y in zip(rr,b,w)):continue
   ok=True;mask=sum(1<<i for i in vv)
   out.add(json.dumps([P,Q,e,b,w,ts,t,hex(mask),cap,col],separators=(',',':')))
  C[ok]+=1
 print('local mixed exact',C,'unique masks',len(out))
 with open('rest-local.jsonl','w') as f:
  for x in sorted(out):print(x,file=f)
 print('types',sorted(collections.Counter((tuple(json.loads(x)[3]),tuple(json.loads(x)[4]),tuple(json.loads(x)[6])) for x in out).items()))
if __name__=='__main__':main()
