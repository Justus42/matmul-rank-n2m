import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rest import *
from defect import accept
# All state spaces represent actual observed point-label triples in the common image.
# No restriction on unobserved pure Y is made.
def seed(Gs,h):
 n=3*h
 return tuple(tuple(bas(v|(t<<n)for r in G for pp,t,v in r if pp==p)for p in range(1,8))for G in Gs)
def insert(state,p,q,ts,x,y,h):
 n=3*h;Z=list(state)
 for c,(p0,t,v)in enumerate(zip((p,q,p^q),ts,(x,y,x^y))):
  L=list(Z[c]);L[p0-1]=bas(L[p0-1]+(v|(t<<n),));Z[c]=tuple(L)
 return tuple(Z)
@lru_cache(maxsize=30000)
def info(state,h,k,B,w,t,rb):
 n=3*h;mask=(1<<n)-1;allP=[];norms=[];tensors=[];occupied=set()
 for c,Ls in enumerate(state):
  P=[];rv=[]
  for p,L in enumerate(Ls,1):
   if not k and rank(x&mask for x in L)!=len(L):return None
   pl=kernelimg((x>>n,x&mask)for x in L)
   for x in pl:
    nu=x>>(h*((p&-p).bit_length()-1))&((1<<h)-1)
    if x!=tn(p,nu,h):return None
    P.append((p,x,nu))
   for x in L:
    z=rb[c][p-1][x>>n]
    if z is None:return None
    rv.append((x&mask)|(z<<n))
   if not k:
    vs=set(vals(pl))-{0}
    if occupied&vs:return None
    occupied|=vs
  pd=len(P);rd=rank(x for _,x,_ in P);rr=rank(x&mask for x in rv)
  if pd>B[c]or rd>w[c]or pd-rd>B[c]-w[c]+k or rr>w[c]+t[c]or rank(rv)-rr>k:return None
  normals=bas(tn(f,nu,h)for p,x,nu in P for f in range(1,8)if not par(f&p))
  norms.append((normals,pd));tensors.extend(tn(p,x,n)for p,x,nu in P)
  allP.append(P)
 if len(tensors)-rank(tensors)>3*k:return None
 if not accept(tuple(tuple((p,x)for p,x,v in P)for P in allP),h,k,0,-1):return None
 return tuple(norms),bas(tensors),tuple(tuple(bas(x for pp,x,v in P if pp==p)for p in range(1,8))for P in allP)
def length_trial(U,Gs,a,u,k,S,h,D,cap=4000):
 P,Q,e,B,w,ts,n,C=ckrow(a,u);t=tuple(rank(z)for z in ts);rb=tuple(rbar(P,Q,e,ts,c)for c in range(3));n3=3*h;st=Counter();nodes=0
 nr=rank(right(p,x,h)for p in (1,2,4)for x in U);a0=len(S);kap=17+u-a0
 state=seed(Gs,h);assert kap==10
 def valid(Z):return info(Z,h,k,B,w,t,rb)
 if valid(state)is None:return 'out',0,{'seed':1}
 acts=[]
 for j in S:
  l,b,lab=keys(e)[j];p,q=l[:2];v=keytw(e,C,n,j)
  vx=lift(conv(v,n,D,0,2),2,h);vy=lift(conv(v,n,D,1,2),2,h)
  opt=[]
  for nu in range(1<<h):
   x=tn(p,nu,h)^vx;y=tn(q,nu,h)^vy
   if red(x,U)or red(y,U):continue
   if valid(insert(state,p,q,lab,x,y,h))is None:continue
   opt.append((p,q,lab,x,y,tn(wedge(p,q),nu,h)))
  if not opt:return 'out',0,{'no-active':1}
  acts.append(opt)
 acts.sort(key=len)
 inact=[]
 for p,q in pairs:
  for nu in range(0 if k>=2 else 1,1<<h):
   x=tn(p,nu,h);y=tn(q,nu,h)
   if red(x,U)or red(y,U):continue
   if valid(insert(state,p,q,(0,0,0),x,y,h))is None:continue
   gr=(x<<(n3*(p-1)))|(y<<(n3*(7+q-1)))|((x^y)<<(n3*(14+(p^q)-1)))
   inact.append((p,q,x,y,tn(wedge(p,q),nu,h),tn(p,y,n3),gr,x|(y<<n3)))
 def budget(Z,normal,remaining):
  zz=valid(Z);assert zz is not None
  return all(rank(normal+N)+2*(B[c]-d)+remaining>=nr for c,(N,d)in enumerate(zz[0]))
 def cover(Z,av):
  zz=valid(Z);assert zz is not None
  gs=[[[]for p in range(7)]for c in range(3)]
  for j in av:
   p,q,x,y,*_=inact[j]
   gs[0][p-1].append(x);gs[1][q-1].append(y);gs[2][(p^q)-1].append(x^y)
  gs=tuple(tuple(bas(V)for V in G)for G in gs)
  if any(any(red(x,gs[c][p])for x in zz[2][c][p])for c in range(3)for p in range(7)):st['all-inactive-group-cover']+=1;return False
  ds=tuple(sum(map(len,G))for G in gs)
  if any(ds[c]<B[c]-k for c in range(3))or sum(ds)<24-k:st['all-inactive-dim-cover']+=1;return False
  if rank(x for G in gs for V in G for x in V)<14-k:st['all-inactive-width-cover']+=1;return False
  if rank(inact[j][6]for j in av)<10-k:st['all-inactive-group-rank']+=1;return False
  # Every observed relation among pure grouped rights must come from the full inactive group span.
  # In k=0, J is generated exactly. In k=1, projected group values can lose a further right-kernel relation, so omit this stronger test.
  if not k:
   J0=kernelimg((x,x<<(n3*(7*c+p)))for c in range(3)for p in range(7)for x in zz[2][c][p]);U0=bas(inact[j][6]for j in av)
   if any(red(x,U0)for x in J0):st['all-inactive-J-cover']+=1;return False
  return True
 def inactive_upper(Z,normal,add,rem,av):
  zz=valid(Z);assert zz is not None;PT=zz[1]
  if k==0 and rank(PT+add)<len(PT)+len(add):st['K4']+=1;return False
  if rank(normal+tuple(inact[j][4]for j in av))<nr:st['normal-upper']+=1;return False
  if rank(PT+add+tuple(inact[j][5]for j in av))<len(PT)+kap-3*k:st['cross-upper']+=1;return False
  return True
 def inactive_dfs(Z,normal,add,rem,av):
  nonlocal nodes
  nodes+=1
  if nodes>cap:return 'limit'
  if not budget(Z,normal,0):st['normal-budget']+=1;return 'out'
  if not inactive_upper(Z,normal,add,rem,av):return 'out'
  if rem==0:return 'pass' if len(normal)>=nr else 'out'
  if len(av)<rem:return 'out'
  for i,j in enumerate(av):
   p,q,x,y,v,c,_,_=inact[j]
   T=insert(Z,p,q,(0,0,0),x,y,h)
   if valid(T)is None:continue
   cc=add+(c,)
   if rank(valid(T)[1]+cc)<len(valid(T)[1])+len(cc):continue
   NN=bas(normal+(v,))
   if len(NN)+rem-1<nr:continue
   aa=[]
   for jj in av[i+1:]:
    pp,qq,xx,yy,*_=inact[jj]
    if valid(insert(T,pp,qq,(0,0,0),xx,yy,h))is not None:aa.append(jj)
   r=inactive_dfs(T,NN,cc,rem-1,aa)
   if r!='out':return r
  return 'out'
 def dfs(todo,Z,normal):
  nonlocal nodes
  nodes+=1
  if nodes>cap:return 'limit'
  if len(normal)+len(todo)+min(kap,10)<nr:st['normal-relation']+=1;return 'out'
  if not budget(Z,normal,len(todo)):st['normal-budget']+=1;return 'out'
  ca=[j for j,(p,q,x,y,*_) in enumerate(inact)if valid(insert(Z,p,q,(0,0,0),x,y,h))is not None]
  if not cover(Z,ca):return 'out'
  if not todo:
   av=[]
   for j,(p,q,x,y,*_) in enumerate(inact):
    if valid(insert(Z,p,q,(0,0,0),x,y,h))is not None:av.append(j)
   if rank(inact[j][6]for j in av)<max(0,kap-1-fbound(k)):st['group-upper']+=1;return 'out'
   if rank(inact[j][7]for j in av)<max(0,kap-1-sum(b-w0 for b,w0 in zip(B,w))-2*k):st['pair-upper']+=1;return 'out'
   if not inactive_upper(Z,normal,(),kap,av):return 'out'
   return 'pass'
  best=None;NV=[]
  for i in todo:
   allowed=[]
   for p,q,lab,x,y,v in acts[i]:
    T=insert(Z,p,q,lab,x,y,h)
    if valid(T)is None:st['active-price']+=1;continue
    NN=bas(normal+(v,))
    if not budget(T,NN,len(todo)-1):st['normal-budget']+=1;continue
    allowed.append((T,NN));NV.append(v)
   if not allowed:return 'out'
   if best is None or len(allowed)<len(best[1]):best=(i,allowed)
  if rank(normal+tuple(NV))+min(kap,10)<nr:st['normal-available']+=1;return 'out'
  i,allowed=best;rest=tuple(j for j in todo if j!=i)
  for T,NN in allowed:
   z=dfs(rest,T,NN)
   if z!='out':return z
  return 'out'
 r=dfs(tuple(range(len(acts))),state,());return r,nodes,dict(st)
