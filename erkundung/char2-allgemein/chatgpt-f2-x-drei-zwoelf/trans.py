import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from inputs import *
def local(Y,ks,c):
 yc=[0 if not p else 1 if not q else 2 for p,q,*_ in Y];YP=[p or q for p,q,*_ in Y]
 vis=[j for j in range(2)if yc[j]!=c];places=defaultdict(set)
 for j in vis:places[1<<j].add(YP[j])
 for p,q,l in ks:
  t=sum(1<<j for j in vis if l>>j&1)
  if t:places[t].add((p,q,p^q)[c])
 N=basis(t for t,P in places.items()if len(P)>1)
 return 2-len(vis),vis,places,N
def check(Y,ks,bs,gs,mutant=False):
 res=[]
 for c in range(3):
  j,vis,ps,N=local(Y,ks,c)
  tmax=len(vis)-len(N);tmin=max(0,(17-j-2*bs[c]+3*gs[c]+2)//3)
  if tmin>tmax:return False,None
  if tmin==1 and tmax==1 and len(N)==1 and len(vis)==2:
   # all transverse labels are in a single nonzero coset of N
   pts=set.union(*(P for t,P in ps.items()if rem(t,N)))
   if len(pts)!=1 and not mutant:return False,(c,tuple(sorted(pts)),tuple(N))
  res.append((tmin,tmax))
 return True,tuple(res)
if __name__=='__main__':
 H=Counter();E={};bad=[]
 for i,z,rows in byform():
  n=0
  for ks,ch in rows:
   good=[]
   _,U,M,S,I,SI,Y,V,bad0,K=make(z[1]+1,*z[2:7])
   for bs,gs in ch:
    x,y=check(Y,ks,bs,gs)
    H[z[1],'input']+=1
    if x:H[z[1],'pass']+=1;good.append((bs,gs));E.setdefault(z[1],(i,ks,bs,gs,y))
    else:bad.append((i,ks,bs,gs,y));H[z[1],'fail']+=1
   n+=bool(good)
  H[z[1],'forms pass' if n else 'forms closed']+=1
  print(i,z[1],n,len(rows))
 print('TOTAL',sorted(H.items()),'pass',E)
 if bad:print('FIRST BAD',bad[0])
