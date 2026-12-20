from models import *
from check import bits,bs,red
from collections import Counter
def projection(j,R,U):
 B=U+[u<<13 for u in U]
 return [sum(dot(right(j,1<<i,R,13),b)<<z for z,b in enumerate(B))
         for i in range(13) if not (R[j]>>i&1)]
def glue(prof):
 R,U,K=canonical(prof);s=sum(map(len,K))
 P=[projection(j,R,U) for j in range(3)]
 d=[rk(z) for z in P]
 for h in range(3):
  i,j=[a for a in range(3) if a!=h]
  N=rk(P[i]+P[j])
  assert N==10-len(K[h]) and d[i]+d[j]-N==10-s
 return d,52*(10-s)
def trial(prof, limit=96, walk=False):
 import random
 R,U,K=canonical(prof)
 P=[projection(j,R,U) for j in range(3)]
 # K=5, G_i=H tensor K_i, W_i pure H plus pure normal.
 # Each coordinate in R_h uses the common dual form for its two incident groups.
 cols=[[1<<i for i in range(13) if not (R[j]>>i)&1] for j in range(3)]
 def form(i,j,z):return z<<(j*i)
 # Kernels encode equality of the two incident maps on B_U
 intersections=[]
 for h in range(3):
  i,j=[a for a in range(3) if a!=h]
  intersections.append((i,j,lin_kernel(P[i]+P[j])))
 rng=random.Random(2836)
 def local(j, Ns):
  d=len(cols[j])
  D=list(bs(sum(((p>>i)&1)<<z for z,p in enumerate(P[j])) for i in range(10)).values())
  # Part on D_j: generate from the two input rows of U; record output in local W_j
  Ktot=K[j]; W=cols[j]+Ktot+[u<<13 for u in Ktot]
  def app(n,x):return reduce_xor(W[z] for z in bits(n))
  Q=[0]*len(W)
  N0=[0]*d
  MM=[[0 for _ in range(d)] for s in range(4)]
  # use 10 formal right generators; row vectors below are dual on that domain
  for x in range(d):
   Q[x]=P[j][x]<<40
   for a in range(4):
    Q[x]|=reduce_xor(P[j][v] for v in bits(Ns[j][a][x]))<<(10*a)
  for a in range(4):
   for u in range(5):
    for row in range(2):
     v=U[u]
     if not v in Ktot:continue
     if a%2==row:
      q=d+len(Ktot)*(a//2)+Ktot.index(v)
      Q[q]|=1<<(10*a+u+5*row)
  B=sorted(bs(Q).items(),reverse=True)
  Wbasis=bs(P[j])
  # binary 16 normalized left masks, each rank-one slice intersection
  rv=[]
  for a in range(16,32):
   def F(v):return sum(v<<(10*l) for l in bits(a))
   rv += [F(reduce_xor(d for b,d in enumerate(Wbasis.values()) if v>>b&1))
          for v in lin_kernel([red(F(p),B) for p in Wbasis.values()])]
  return len(B)-rk(rv)
 def verifyN(Ns):
  for v in range(13):
   for a in range(4):
    xs=[reduce_xor(P[j][i] for i in bits(Ns[j][a][cols[j].index(1<<v)])) for j in range(3) if (1<<v) in cols[j]]
    assert len(xs)==2 and xs[0]==xs[1]
 def reduce_xor(xs):
  from functools import reduce
  return reduce(int.__xor__,xs,0)
 if limit<0:return local,cols,intersections,verifyN
 hist=Counter()
 slots=[]
 for h,(i,j,B) in enumerate(intersections):
  for v in bits(R[h]):
   for a in range(4):
    for b in B:slots.append((i,j,a,cols[i].index(1<<v),cols[j].index(1<<v),b))
 best=100
 for z in range(limit):
  if not walk or z==0 or z%512==0:
   Ns=[[[0]*len(x) for _ in range(4)] for x in cols]
   if not walk and z:
    for i,j,a,x,y,b in slots:
     if rng.getrandbits(1):Ns[i][a][x]^=b&((1<<len(cols[i]))-1);Ns[j][a][y]^=b>>len(cols[i])
   dd=tuple(local(j,Ns) for j in range(3))
  else:
   changes=rng.sample(slots,1 if rng.randrange(3) else 3)
   def flip():
    for i,j,a,x,y,b in changes:
     Ns[i][a][x]^=b&((1<<len(cols[i]))-1);Ns[j][a][y]^=b>>len(cols[i])
   flip();v=tuple(local(j,Ns) for j in range(3))
   if sum(v)<=sum(dd) or rng.randrange(12)==0:dd=v
   else:flip()
  verifyN(Ns)
  hist[dd]+=1
  if dd==(0,0,0):
   json.dump(Ns,open('normal-hit-'+str(profiles().index(prof))+'.json','w'))
   return z,dict(hist)
 return None,dict(hist)
if __name__=="__main__":
 for ix,p in enumerate(profiles()):
  d,n=glue(p)
  if sum(k for r,k in p)==5:
   z,H=trial(p,2048,True) if "--walk" in sys.argv else trial(p,32)
   print(ix,p,d,n,"pass",z,"best deficits",min(H,key=lambda x:(sum(x),x)),flush=True)
  else:print(ix,p,d,n,"dimensions only",flush=True)
