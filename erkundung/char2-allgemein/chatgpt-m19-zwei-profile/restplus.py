from itertools import product
from collections import Counter
out=[]
for k in (18,19):
 L=3*k-21
 j=21-k
 for dO,q,u,p,eps,sig,nu,B,R,aU,ab,eo,eta in product(range(2),range(2),range(3),range(2),range(3),range(3),range(3),range(5),range(2),range(2),range(2),range(2),range(2)):
  ell=1+q-u; ell0=dO+q-u; qY=min(ell0,4*nu)
  if ell0<0 or 2*u+ell0<eps+sig or 3*k+u<56:continue
  if p>min(q,sig,u-aU) or sig>min(1+p,u) or eps-nu>u or nu>min(eps,qY) or nu+sig>2:continue
  if aU>u or ab>u or ab>aU or 1-aU>ell or not max(0,sig+aU-u)<=sig-p<=aU:continue
  if B+R>eps+sig or R>eps or eps+sig>B+R:continue
  if R and 1-aU>ell0:continue
  if eo>min(1,2*R) or eta>eo or (R and aU and eo!=1) or (aU and eta):continue
  if nu==0 and (B>2*u-ab or R>ab):continue
  if 6*(7-B)>min(L+qY+3*eo,L+3*B+3*eta):continue
  if k==19:
   if dO+q<=1 or eps>1 or R:continue
   if u<=1 and nu==0:continue
   if nu==0 and sig>1:continue
  out.append((k,u,dO,q,B,R,eps,sig,nu,aU,ab,eo,eta,p))
print('tuples',len(out))
for key,n in sorted(Counter((a[0],a[1],a[4],a[5],a[8]) for a in out).items()):print(key,n)
