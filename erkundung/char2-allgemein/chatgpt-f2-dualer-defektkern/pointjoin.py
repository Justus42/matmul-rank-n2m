from itertools import product
from collections import Counter
import closure as C
from quotprice import local_terms, PTS, ten, dot, null, ev, rank
from functools import reduce
from operator import xor
def pointdata(c,t,q,alpha,p,r,L):
 d=2+q;terms,U,M=local_terms(L,d,c,p,r)
 jp=[(P,z)for P in PTS for z in null([ev(x,f,d)for x in U for f in PTS if not dot(f,P)],d)]
 assert len(jp)==1
 P,z=jp[0];f=next(a for a in range(1,8)if dot(a,P))
 def val(x):return dot(z,ev(x,f,d))
 Y=[set(),set()]
 K={}
 for a,b,x,y,t in terms:
  if not t:continue
  if a and b and a!=b:K.setdefault((a,b,t),set()).add((val(x),val(y)))
  else:Y[t-1].add((val(x),val(y)))
 assert all(len(s)==1 for s in (*Y,*K.values()))
 K={key:next(iter(v))for key,v in K.items()}
 u=tuple(x for s in Y for x in next(iter(s)))
 return P,u,K,z
def newunits(n,d,p1,p2,c1,c2,P,scalar,K):
 os=C.units(n,d,p1,p2,c1,c2)
 if dot(n,P):return os
 out=set();lm=(1<<d)-1
 for ma,ev,xx,yy,rm,u,um in os:
  for z in range(1,1<<d):
   if any(m and C.dot(v,z)!=s for v,m,s in zip(u,um,scalar)):continue
   forms=[z]
   for f in range(1,1<<d):
    if C.rank((*forms,f))>len(forms):forms.append(f)
    if len(forms)==d:break
   def mv(v):return sum(C.dot(a,v)<<i for i,a in enumerate(forms))
   xx=list(map(mv,xx));yy=list(map(mv,yy));ev=tuple(map(mv,ev));rm=list(rm);uu=list(map(mv,u));um=list(um)
   mask=0
   for i in C.inds(ma):
    key=C.KEYS[i]
    if key not in K:continue
    a,b=K[key]
    if rm[i]:
     if xx[i]&1!=a or yy[i]&1!=b:continue
    else:xx[i]=a;yy[i]=b;rm[i]=1
    mask|=1<<i
   for i in range(4):
    if not um[i]:um[i]=1;uu[i]=scalar[i]
   if rank(ev[i]for i in C.inds(mask))<d:continue
   out.add((mask,ev,tuple(xx),tuple(yy),tuple(rm),tuple(uu),tuple(um)))
 return tuple(sorted(out))
def solve(d,p1,p2,c1,c2,P,scalar,K,mincap,stats):
 cs=[]
 ma=sum(1<<j for j,k in enumerate(C.KEYS)if k in K)
 for n in C.P:
  if not d[n-1]:
   if not dot(n,P):return None
   continue
  oo=newunits(n,d[n-1],p1,p2,c1,c2,P,scalar,K)
  if not oo:return None
  cs.append((n,oo))
 cs.sort(key=lambda t:len(t[1]))
 def rec(i,ma,ev,xx,yy,rm,u,um,off,chosen,pos):
  stats['nodes']+=1
  if C.capacity(ma)<mincap:return None
  off0=0
  for n,_ in cs[:i]:
   dd=d[n-1];mm=((1<<dd)-1)<<off0
   if rank(ev[k]&mm for k in C.inds(ma))<dd:return None
   off0+=dd
  if i==len(cs):
   seed=[(1<<pos[0])^(1<<j)for j in pos[1:]]
   z=C.close(tuple(d[n-1]for n,_ in cs),tuple(n for n,_ in cs),ma,ev,xx,yy,rm,u,um,stats,mincap=mincap,seed=seed)
   return z
  n,os=cs[i];dd=d[n-1]
  def add(a,b):return tuple(x|(y<<off)for x,y in zip(a,b))
  for j,(m,e,x,y,w,v,b)in enumerate(os):
   z=rec(i+1,ma&m,add(ev,e),add(xx,x),add(yy,y),add(rm,w),add(u,v),add(um,b),off+dd,chosen+[(n,j)],pos+([off]if not dot(n,P)else []))
   if z:return z
  return None
 return rec(0,ma,(0,)*126,(0,)*126,(0,)*126,(0,)*126,(0,)*4,(0,)*4,0,[],[])
def main():
 for l in open('lift.txt'):
  if not l.startswith('POINTMODEL '):continue
  c,t,q,alpha,p1,p2,*L=map(int,l.split()[1:])
  P,u,K,z=pointdata(c,t,q,alpha,p1,p2,L)
  mask=sum(1<<i for i,k in enumerate(C.KEYS)if k in K)
  print('model',c,t,q,alpha,p1,p2,L,'point',P,'z',z,'Y',u,'cap',C.capacity(mask),flush=True)
  for mincap in (5,6):
   hist=Counter();stats=Counter();wit={}
   for d in product(*(range(1-int(C.dot(n,P)),C.dot(n,p1)+C.dot(n,p2)+1)for n in PTS)):
    s=sum(d);hist[s,'all']+=1
    if C.capacity(mask)<mincap:continue
    R=solve(d,p1,p2,0,c,P,u,K,mincap,stats)
    if R:hist[s,'pass']+=1;wit.setdefault(s,(d,R[0],C.capacity(R[1])))
   print('  cap',mincap,sorted(hist.items()),wit,flush=True)
if __name__=='__main__':main()
