from model import *
import closure as C
from functools import reduce
from operator import xor
import ast,sys

def known_data(t,d,c,p,r,L):
 val,reason=local(t,d,L,c,p,r,25-3*(t-1));assert val
 T,U,M,S,cap,jp=val
 # U coordinate vector in its independent echelon basis
 def coord(v):
  z=0
  for i,b in enumerate(U):
   if v>>(b.bit_length()-1)&1:v^=b;z|=1<<i
  assert v==0;return z
 Z=[basis(null([coord(tensor(P,n,d))for P,ns in M.items()if dot(f,P)for n in ns],len(U)))for f in range(1,8)]
 def ev(n,x):return sum(dot(coord(x),z)<<i for i,z in enumerate(Z[n-1]))
 pairs=[defaultdict(set)for n in range(1,8)];Y=[defaultdict(set)for n in range(1,8)]
 for a,b,x,y,l in T:
  if not l:continue
  for n in range(1,8):
   if a and b and a!=b:pairs[n-1][a,b,l].add((ev(n,x),ev(n,y)))
   else:Y[n-1][l].add((ev(n,x),ev(n,y)))
 mask=sum(1<<j for j,k in enumerate(C.KEYS)if k in pairs[0])
 # fixed evaluations on core that must fit actual right x,y
 return Z,pairs,Y,mask,cap,S

def local_options(n,d,P1,P2,c,Z,K,Y):
 z=len(Z);base=C.units(n,d,P1,P2,0,c)
 if z==0:return base
 O=set();lm=(1<<d)-1;km=(1<<z)-1
 for ma,ev,xx,yy,rm,u,um in base:
  for forms in product(range(1,1<<d),repeat=z):
   if C.rank(forms)!=z:continue
   forms=list(forms)
   for f in range(1,1<<d):
    if C.rank((*forms,f))>len(forms):forms.append(f)
    if len(forms)==d:break
   def mv(v):return sum(C.dot(a,v)<<i for i,a in enumerate(forms))
   ex=tuple(map(mv,ev));vx=list(map(mv,xx));vy=list(map(mv,yy));u2=list(map(mv,u));rm2=list(rm);um2=list(um)
   fail=False
   for l in (1,2):
    vals=Y[l];mask0=um2[2*l-2]&km;mask1=um2[2*l-1]&km
    if not any((a&mask0)==(u2[2*l-2]&mask0) and (b&mask1)==(u2[2*l-1]&mask1)for a,b in vals):fail=True;break
    if len(vals)==1:
     (a,b),=vals
     for j,v in ((2*l-2,a),(2*l-1,b)):
      u2[j]=(u2[j]&~km)|v;um2[j]|=km
   if fail:continue
   ma2=0
   for j in C.inds(ma):
    key=C.KEYS[j]
    if key not in K:continue
    vals=K[key];mr=rm2[j]&km
    if not any((a&mr)==(vx[j]&mr) and (b&mr)==(vy[j]&mr)for a,b in vals):continue
    if len(vals)==1:
     (a,b),=vals;vx[j]=(vx[j]&~km)|a;vy[j]=(vy[j]&~km)|b;rm2[j]|=km
    ma2|=1<<j
   if C.rank(ex[j]for j in C.inds(ma2))<d:continue
   O.add((ma2,ex,tuple(vx),tuple(vy),tuple(rm2),tuple(u2),tuple(um2)))
 return tuple(sorted(O))

def solve(d,p,r,c,Z,P,Y,ma,mincap,stats,maxcore=None,seedmode=True):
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
 seed=[sum(1<<ipos[j]for j in range(len(ipos))if x>>j&1)for x in null(rows,len(ipos))] if seedmode else []
 def rec(i,ma,ev,xx,yy,rm,u,um,off):
  stats['nodes']+=1
  if C.capacity(ma)<mincap:return None
  offset=0
  for n,_ in cs[:i]:
   dd=d[n-1];mask=((1<<dd)-1)<<offset
   if C.rank(ev[j]&mask for j in C.inds(ma))<dd:return None
   offset+=dd
  if i==len(cs):return C.close(tuple(d[n-1]for n,_ in cs),tuple(n for n,_ in cs),ma,ev,xx,yy,rm,u,um,stats,maxcore=maxcore,mincap=mincap,seed=seed)
  n,options=cs[i];dd=d[n-1]
  def cat(a,b):return tuple(x|(y<<off)for x,y in zip(a,b))
  for m,e,x,y,w,v,b in options:
   R=rec(i+1,ma&m,cat(ev,e),cat(xx,x),cat(yy,y),cat(rm,w),cat(u,v),cat(um,b),off+dd)
   if R:return R
  return None
 return rec(0,ma,(0,)*126,(0,)*126,(0,)*126,(0,)*126,(0,)*4,(0,)*4,0)

if __name__=='__main__':
 H=Counter()
 for l in open('pointbudget.txt'):
  if not l.startswith('KEEP'):continue
  a=l.split();t,d,c,p,r=map(int,a[1:6]);L=tuple(map(int,a[6:a.index('S')]));Z,P,Y,ma,cap,S=known_data(t,d,c,p,r,L)
  bounds=tuple(dot(n,p)+dot(n,r) for n in range(1,8));base=tuple(map(len,Z));hist=Counter();wit={}
  for need in sorted({5,min(cap,6),min(cap,7),cap}):
   mx=0;stats=Counter();cnt=0
   for dims in product(*(range(a,b+1)for a,b in zip(base,bounds))):
    R=solve(dims,p,r,c,Z,P,Y,ma,need,stats)
    if R:
     cnt+=1;mx=max(mx,sum(dims));wit.setdefault(need,(dims,R[0],C.capacity(R[1])))
   hist[need]=(mx,cnt,stats['nodes'])
  print('JOIN',t,d,c,p,r,*L,'S',S,'cap',cap,'D',sorted(hist.items()),'wit',wit,flush=True)
  H[t,c,S,cap,max(v[0]for v in hist.values())]+=1
 print('SUMMARY',sorted(H.items()))
