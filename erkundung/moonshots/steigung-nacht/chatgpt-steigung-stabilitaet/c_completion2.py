from dualcap import *
from local_model import mask as frame_mask
def wker(Q,m):
 r=len(Q);O=sum(1<<j for j,(a,b,c) in enumerate(Q)if cross(sum(((a>>(2*i))&1)<<i for i in range(3)),sum(((a>>(2*i+1))&1)<<i for i in range(3))))
 Cb=basis([sum(((c>>j)&1)<<i for i,(a,b,c) in enumerate(Q))for j in range(3*m)])
 ann=null(Cb,r)
 P=[[sum(((a>>(2*i+j))&1)<<t for t,(a,b,c)in enumerate(Q))for i in range(3)]for j in range(2)]
 A=[bits(a&h,r)^sc(bits(b&h,r),2)for a,b in zip(*P) for h in ann]
 Ymask=bits(((1<<r)-1)^O,r);Ymask|=Ymask<<1
 q=O.bit_count()-gf_rank(A)+gf_rank(x&Ymask for x in A)
 return rank(Cb),O.bit_count()-rank([c for j,(a,b,c)in enumerate(Q)if O>>j&1]),q

def local_lift(T,R,U,m):
 rb=basis(R);ub=basis(U);rows=[]
 for i in range(2):
  for u in ub:rows.append(en([((r&frame_mask[0][i]&u).bit_count()%2)^(((r&frame_mask[1][i]&u).bit_count()%2)*2)for r in rb]))
 Z=gfker([en(val(row,j)for row in rows)for j in range(2)]);assert len(Z)==1
 z=gflin([bits(r,6)for r in rb],Z[0]);
 Ccols=[sum(((c>>j)&1)<<i for i,(a,b,c)in enumerate(T))for j in range(3*m)]
 M=[]
 for i in range(3):
  alpha=en([((a>>(2*i))&1)^(((a>>(2*i+1))&1)*2)for a,b,c in T]);w=prod(alpha,z)
  for j in (0,1):
   v=sum(((val(w,t)>>j)&1)<<t for t in range(6));h=Bcoords(Ccols,v);assert h is not None
   M.append(h)
 return z,M
def vrows(Q,m):
 V0=[]
 for a,b,c in Q:
  p=sum(((a>>(2*i))&1)<<i for i in range(3));q=sum(((a>>(2*i+1))&1)<<i for i in range(3))
  if cross(p,q):
   V0.extend([sum(((c>>(i*m+j))&1)<<(i*2*m+k*m+j)for i in range(3)for j in range(m))for k in range(2)])
  else:
   cc=int(bool(p))+2*int(bool(q))
   V0.append(sum(((c>>(i*m+j))&1)<<(i*2*m+k*m+j)for i in range(3)for j in range(m)for k in range(2)if cc>>k&1))
 return V0

def completeC(verbose=True):
 R=(11,51,56);U=(25,38,63);m,T,_=construction(R,U);Y,_=search();Q=T+Y
 z,M=local_lift(T,R,U,m);print('local lift z',z,'ann constraints M',M,'raw C pencil',wker(Q,m))
 N=null(M,3*m);rng=random.Random(137)
 omega=[];yy=[]
 for a in range(1,64):
  p=sum(((a>>(2*i))&1)<<i for i in range(3));q=sum(((a>>(2*i+1))&1)<<i for i in range(3))
  (omega if cross(p,q) else yy).append(a)
 # For each rank-one Y label allow C evaluations to lie on the alpha line over F4.
 def admissible(a):
  alpha=en([((a>>(2*i))&1)^(((a>>(2*i+1))&1)*2)for i in range(3)])
  eq=null([alpha,sc(alpha,2)],6)
  return null([Blin(M,h)for h in eq],3*m)
 Ybases={a:admissible(a)for a in yy}
 cnt=Counter()
 for it in range(2000):
  P=[(rng.choice(omega),0,Blin(N,rng.randrange(1,1<<len(N))))for j in range(7)]+[(a,0,Blin(Ybases[a],rng.randrange(1,1<<len(Ybases[a]))))for a in [rng.choice(yy)for j in range(17)]]
  L=Q+P;assert len(L)==39
  s=wker(L,m);cnt[s]+=1
  if s==(24,2,1) and rank(vrows(L,m))==48 and indep(L,m,3):
   print('C virtual completion at trial',it,'rankC,u,q',s,'A/C independent',indep(L,m,3),'virtual',[(a,c)for a,b,c in P]);return Q,L
 else:raise AssertionError(cnt)

if __name__=='__main__':completeC()
