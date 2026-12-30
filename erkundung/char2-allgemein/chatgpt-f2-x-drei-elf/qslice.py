import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from qfilter import *
from jvp_pilot import coords

def qspaces(z):
 J,Uq,E,marks,Yp,keys=jdata(z);Q=coords(Uq);d=len(Uq)
 Y=[path(p,q,Q[x],Q[y],d)for p,q,x,y in Yp]
 br=[]
 for P,v,c in marks:br.append(tensor(P,Q[tensor(P,v,5)],d)<<(3*d*c))
 # projection right along every subspace, including whole and zero as controls.
 maps=[]
 for L in subs(tuple(1<<j for j in range(d))):
  L=basis(L);q=d-len(L);ker=14-q
  def pr(x):return rem(x,L)
  def tr(v):return reduce(xor,(pr((v>>(a*d))&((1<<d)-1))<<(a*d)for a in range(9)),0)
  f=2*ker-1 if ker<=11 else {12:22,13:24,14:27}[ker]
  maps.append((q,27-f,tuple(tr(x)for x in br),tuple(tr(x)for x in Y)))
 return maps

def run2(z):
 H,passed=run(z);m=qspaces(z);res=[];count=Counter()
 for mask,sets in passed:
  fail=[]
  for w,t,B,Y in m:
   r=rank((*Y,*(x for j,x in enumerate(B)if mask>>j&1)))
   if r<t:fail.append(w)
  if fail:count['slice',min(fail)]+=1;continue
  res.append((mask,sets));count['pass']+=1
 return H,count,res
if __name__=='__main__':
 for i,(z,r) in enumerate(readforms()):
  if z[0]=='new' or jdata(z) is None:continue
  h,c,p=run2(z);print(i,z[0],z[1],dict(c),'subsets',sum(len(v)for _,v in p),flush=True)
