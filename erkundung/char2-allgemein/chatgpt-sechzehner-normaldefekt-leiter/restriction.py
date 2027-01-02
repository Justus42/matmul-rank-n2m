from base import *
from fast import *
def ap(a,u,v):
 return sum(((sum((a>>(2*i+c)&1)*(p>>i&1)for i in range(3))%2)<<(2*j+c))for j,p in enumerate((u,v))for c in range(2))
def cp(c,u,v,m):
 return sum(xor((c>>(i*m))&((1<<m)-1)for i in range(3)if p>>i&1)<<(j*m)for j,p in enumerate((u,v)))
def analyse(T,m):
 hist=[];S=0
 for n in range(1,8):
  U=[p for p in range(1,8)if not(p&n).bit_count()%2];u,v=U[:2]
  results=[]
  for u0 in range(1,8):
   if (u0&u).bit_count()%2!=1 or (u0&v).bit_count()%2:continue
   for v0 in range(1,8):
    if (v0&u).bit_count()%2 or (v0&v).bit_count()%2!=1:continue
    G={a:[]for a in range(1,16)}
    for a,b,c in T:
     a=ap(a,u,v)
     if a:G[a].append((b,cp(c,u0,v0,m)))
    z=br=cr=rr=0
    for a,L in G.items():
     z+=len(L);br+=rank(b for b,c in L);cr+=rank(c for b,c in L)
     mat=[xor(b for b,c in L if c>>j&1)for j in range(2*m)]
     rr+=rank(mat)
    results.append((z,br,cr,rr))
  assert len(results)==4
  opt=min(results,key=lambda x:x[3])
  hist.append(opt)
  S+=opt[3]
 print(m,len(T),'cuts n:raw,Brank,Crank,productrank',hist,'S',S,'target',7*3.5*m)
if __name__=='__main__':
 for p in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','c_positive.json','dual-shrink.json'):
  m,T=load(p);analyse(T,m)
