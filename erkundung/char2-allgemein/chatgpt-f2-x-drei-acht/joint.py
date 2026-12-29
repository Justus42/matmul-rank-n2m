from join import *
from functools import lru_cache

def joint_close(U,Tterms,cs,d,ma,xx,yy,rm,u,um,Z,Tn,mincap,stats):
 # formal right coordinates: U_core plus J normal quotients; T_hat is annihilator.
 h=len(U); D=sum(d);w=h+D;M=(1<<h)-1
 def coord(v):
  z=0
  for i,b in enumerate(U):
   if v>>(b.bit_length()-1)&1:v^=b;z|=1<<i
  assert v==0;return z
 # Normal basis positions in chosen block order.
 masks={};pos=0;seed=[z<<h for z in Tn]
 for n,dd in zip(cs,d):
  masks[n]=((1<<dd)-1)<<pos
  for j,z in enumerate(Z[n-1]):seed.append(z|(1<<(h+pos+j)))
  pos+=dd
 T=basis(seed); allm=(1<<D)-1
 # candidate affine-token restrictions: core rights, required normal masks, required values.
 toks=set()
 for a,b,x,y,l in Tterms:
  x,y=coord(x),coord(y)
  if l and a and b and a!=b:
   idx=C.KEYS.index((a,b,l))
   if not (ma>>idx&1):continue
   mx=my=rm[idx];vx=xx[idx];vy=yy[idx];typ=idx
  elif l:
   mx,my=um[2*(l-1):2*l];vx,vy=u[2*(l-1):2*l];typ=-l
  else:
   if a and b and a!=b:
    mx=my=sum(m for n,m in masks.items()if dot(n,a)or dot(n,b))
   else:
    P=a or b;mx=my=sum(m for n,m in masks.items()if dot(n,P))
   vx=vy=0;typ=-3
  toks.add((a,b,x,y,l,mx,my,vx,vy,typ))
 toks=sorted(toks)
 # build all product spans; labels retained, compatible affine lifts only.
 for step in range(w+1):
  stats['iterations']+=1
  X=null(T,w)
  if rank(z&M for z in X)<h or any(rank(z&(m<<h)for z in X)<m.bit_count()for m in masks.values()):stats['projection']+=1;return None
  # relation subspace projections onto core and J; every core value is still possible.
  Xspan=span(X);fib=defaultdict(list)
  for z in Xspan:fib[z&M].append(z>>h)
  @lru_cache(None)
  def aff(v,mask,x):
   a=[z for z in fib[v] if (z&mask)==x]
   if not a:return None
   c=a[0];return (v|(c<<h),tuple(t<<h for t in basis(z^c for z in a)))
  Rbasis=[];keys0=set();Y=set()
  for a,b,x,y,l,mx,my,vx,vy,typ in toks:
   L1=aff(x,mx,vx);L2=aff(y,my,vy)
   if L1 is None or L2 is None:continue
   xr,V=L1;yr,W=L2
   Rbasis.append(prodv(a,b,xr,yr,w)|(l<<(12*w)))
   Rbasis.extend(prodv(a,b,z,0,w)for z in V)
   Rbasis.extend(prodv(a,b,0,z,w)for z in W)
   if typ>=0:keys0.add(typ)
   elif typ in (-1,-2):Y.add(-typ)
  keymask=sum(1<<j for j in keys0)
  if C.capacity(keymask)<mincap or len(Y)<2:stats['keys']+=1;return None
  R=basis(Rbasis);rows=[]
  for a in (1,2,4):
   res=[rem(tau(a,1<<j,w),R)for j in range(w)];m0=max((z.bit_length()for z in res),default=0)
   rows.extend(sum(((z>>k)&1)<<i for i,z in enumerate(res))for k in range(m0))
  Tnew=basis((*T,*rows))
  if len(Tnew)==len(T):
   # independent target containment check
   assert all(not rem(tau(a,z,w),R)for a in (1,2,4)for z in X)
   stats['stable']+=1;return (T,len(X),len(R),C.capacity(keymask))
  T=Tnew
 raise AssertionError('no convergence')

def solve2(d,p,r,c,Z,P,Y,ma,mincap,Tterms,U,stats):
 cs=[]
 for n in range(1,8):
  if not d[n-1]:continue
  o=local_options(n,d[n-1],p,r,c,Z[n-1],P[n-1],Y[n-1]);
  if not o:return None
  cs.append((n,o))
 cs.sort(key=lambda t:len(t[1]));zlist=[];ipos=[];off=0
 for n,_ in cs:
  for i,v in enumerate(Z[n-1]):zlist.append(v);ipos.append(off+i)
  off+=d[n-1]
 rows=[sum(((v>>i)&1)<<j for j,v in enumerate(zlist))for i in range(max((v.bit_length()for v in zlist),default=0))]
 seed=[sum(1<<ipos[j]for j in range(len(ipos))if x>>j&1)for x in null(rows,len(ipos))]
 ns=tuple(n for n,_ in cs);ds=tuple(d[n-1]for n in ns)
 def rec(i,ma,ev,xx,yy,rm,u,um,off):
  stats['nodes']+=1
  if C.capacity(ma)<mincap:return None
  offset=0
  for n,_ in cs[:i]:
   dd=d[n-1];mask=((1<<dd)-1)<<offset
   if C.rank(ev[j]&mask for j in C.inds(ma))<dd:return None
   offset+=dd
  if i==len(cs):
   Tnorm=C.close(ds,ns,ma,ev,xx,yy,rm,u,um,stats,mincap=mincap,seed=seed)
   if not Tnorm:return None
   stats['leaves']+=1
   return joint_close(U,Tterms,ns,ds,Tnorm[1],xx,yy,rm,u,um,Z,Tnorm[0],mincap,stats)
  n,options=cs[i];dd=d[n-1]
  def cat(a,b):return tuple(x|(y<<off)for x,y in zip(a,b))
  for m,e,x,y,w,v,b in options:
   R=rec(i+1,ma&m,cat(ev,e),cat(xx,x),cat(yy,y),cat(rm,w),cat(u,v),cat(um,b),off+dd)
   if R:return R
  return None
 return rec(0,ma,(0,)*126,(0,)*126,(0,)*126,(0,)*126,(0,)*4,(0,)*4,0)
if __name__=='__main__':
 filt=int(sys.argv[1])if len(sys.argv)>1 else 0
 for l in open('pointbudget.txt'):
  if not l.startswith('KEEP'):continue
  a=l.split();t,d,c,p,r=map(int,a[1:6]);L=tuple(map(int,a[6:a.index('S')]));
  if filt and t!=filt:continue
  Z,P,Y,ma,cap,S=known_data(t,d,c,p,r,L);val,_=local(t,d,L,c,p,r);Tterms,U,*_=val
  bounds=tuple(dot(n,p)+dot(n,r) for n in range(1,8));base=tuple(map(len,Z));hist=[];wit=[]
  for need in range(5,cap+1):
   stats=Counter();cnt=0;mx=0;example=None
   for dims in product(*(range(a,b+1)for a,b in zip(base,bounds))):
    R=solve2(dims,p,r,c,Z,P,Y,ma,need,Tterms,U,stats)
    if R:
     cnt+=1;mx=max(mx,sum(dims))
     if example is None or sum(dims)>sum(example[0]):example=(dims,R)
   hist.append((need,mx,cnt));wit.append((need,example))
  print('JOINT',t,d,c,p,r,*L,'S',S,'cap',cap,'D',hist,'wit',wit,flush=True)
