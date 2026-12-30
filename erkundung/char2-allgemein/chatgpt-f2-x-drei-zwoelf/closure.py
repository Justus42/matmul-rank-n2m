import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from trans import *
def localclosed(Y,ks,c,mut=False):
 j,vis,ps,N=local(Y,ks,c)
 if not mut:
  byP={P:span(basis(t for t,L in ps.items()if P in L)) for P in PTS}
  ps=defaultdict(set,{t:{P for P,L in byP.items()if t in L}for t in span(tuple(1<<j for j in vis))if t})
  N=basis(t for t,L in ps.items()if len(L)>1)
 return j,vis,ps,N
def checkclosed(Y,ks,bs,gs,mut=False):
 res=[]
 for c in range(3):
  j,vis,ps,N=localclosed(Y,ks,c,mut)
  tmax=len(vis)-len(N);tmin=max(0,(17-j-2*bs[c]+3*gs[c]+2)//3)
  if tmin>tmax:return False,('right quotient',c,tmin,tmax)
  C=coords_label(N);r=len(N);sig=tuple(sum(1<<p for p in ps.get(next(t for t,v in C.items()if v==i),set()))for i in range(1,1<<r))
  if gs[c]<gap(r,sig):return False,('gap',c,r,sig,gap(r,sig),gs[c])
  if tmin==1 and tmax==1 and len(N)==1 and len(vis)==2:
   pts=set.union(*(P for t,P in ps.items()if rem(t,N)))
   if len(pts)!=1:return False,('transporter point',c,tuple(sorted(pts)),tuple(N))
  res.append((tmin,tmax,r,sig))
 return True,tuple(res)
if __name__=='__main__':
 H=Counter();E={};bad=[]
 for i,z,rows in byform():
  n=0
  _,U,M,S,I,SI,Y,V,bad0,K=make(z[1]+1,*z[2:7])
  for ks,ch in rows:
   good=[]
   for bs,gs in ch:
    x,y=checkclosed(Y,ks,bs,gs)
    H[z[1],'input']+=1
    if x:H[z[1],'pass']+=1;good.append((bs,gs));E.setdefault(z[1],(i,ks,bs,gs,y))
    else:bad.append((i,ks,bs,gs,y));H[z[1],'fail']+=1;H[z[1],y[0]]+=1
   n+=bool(good)
   if good:print('KEEP',i,z,ks,tuple(good))
  H[z[1],'forms pass' if n else 'forms closed']+=1
 print('TOTAL',sorted(H.items()),'pass',E)
 if bad:print('FIRST BAD',bad[0])
