import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from boundary_generic import *
from pairgap import newinfo,minbeta
from budget_unfiltered import label_info
def run_masks(i,z):
 J,Uq,E,marks,Yp,keys=jdata(z)
 assert all(not E[p or q] for p,q,*_ in Yp)
 h,cs,passed=run2(z)
 _,U,M,S,I,SI,Y,V,bad,K=make(z[1]+1,*z[2:7])
 ev={a[:3]:rem(a[4],SI) for a in V};target=3*len(U)-len(SI)
 out=[]
 for mask,sets in passed:
  for KS,bt in sets:
   if rank(ev[k]for k in KS)<target:continue
   bi=newinfo(Y,KS)
   for rc in ([-1] if z[1]==0 else [-1,0,1,2]):
    if rc==-1 and len(KS)<6:continue
    if sum(minbeta(bi,rc))<=25:out.append((mask,tuple(KS),rc))
 return out
if __name__=='__main__':
 for i,(z,r) in enumerate(readforms()):
  if z[0]=='new' or jdata(z) is None:continue
  out=run_masks(i,z)
  print('JMASK',i,z[1],len(out),dict(Counter((len(s),rc>=0)for m,s,rc in out)),flush=True)
  if z[1]==0:continue
  Z,J,Uq,E,marks,Yp,keys,Q,Iw,h,pr=data(i)
  assert (len(J),len(Uq))==((3,3) if z[1]==2 else (4,1))
  assert {(P,c)for P,v,c in marks if pr(tensor(P,v,5))}=={(4,c)for c in range(3)}
  assert all(len({(pr(x),pr(y))for x,y,g in opts})==1 for p,q,l,opts in keys)
  for mask,KS,rc in out:
   assert (rc==-1 and len(KS)==6) or (z[1]==1 and rc>=0 and len(KS)==5)
   assert {(P,c)for n,(P,v,c)in enumerate(marks)if mask>>n&1 and pr(tensor(P,v,5))}=={(4,c)for c in range(3)}
  if out:
   for need in sorted({len(KS) for mask,KS,rc in out}):
    for j in (11,12):
     H,w=test(i,j,(0,1,2),need)
     assert not H['pass'] and w is None
     print('BOUND',i,need,j,sorted(H.items()),flush=True)
