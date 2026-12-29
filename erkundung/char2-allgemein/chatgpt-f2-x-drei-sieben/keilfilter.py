from keilpoint import *
def state(typ,w1,w2,c2,z,K):
 e=ecols(typ);d=4 if typ==0 else 3;D=[]
 for f in range(1,8):
  V=[]
  for p,q,t in K:
   w=[((0 if j==0 else w1)if t&1 else 0)^((0 if j==c2 else w2)if t&2 else 0)for j in range(3)]
   N=assemble(p,q,w[0],w[1]);assert N is not None
   if not(dot(f,p)or dot(f,q)):continue
   j=next(j for j,a in enumerate((p,q,p^q))if not dot(f,a))
   V.append(scale(N,e[j],d))
  D.append(basis(V))
 # KM on point block: if f(P)=1, its projection to A/P must be full.
 for f,V in enumerate(D,1):
  if not dot(f,P):continue
  rows=[sum(dot((v>>(d*i))&((1<<d)-1),z)<<i for i in range(3)) for v in V]
  if rank((*rows,P))<3:return None
 return tuple(D)
if __name__=='__main__':
 H=Counter();wit={}
 for typ in (0,1):
  d=4 if typ==0 else 3
  for a,b,c,f in product(normslots(1),normslots(1),normslots(2),normslots(2)):
   w1=a|(b<<3);w2=c|(f<<3)
   if not w1 or not w2 or rank(support(w1)+support(w2))!=2:continue
   for c2,z in product(range(2),range(1,1<<d)):
    R=masks_for(typ,w1,w2,c2,z)
    if R is None:continue
    Y,K=R;cap0=cap(K)
    if cap0<5:continue
    D=state(typ,w1,w2,c2,z,K)
    h=(typ,c2,cap0,rank([a,b]),rank([c,f]),bool(D));H[h]+=1
    if D:wit.setdefault(h,(w1,w2,z,Y,K,tuple(map(len,D))))
 print('masks after point KM',sorted(H.items()))
 for k,v in sorted(wit.items()):print('STILL',k,v)
