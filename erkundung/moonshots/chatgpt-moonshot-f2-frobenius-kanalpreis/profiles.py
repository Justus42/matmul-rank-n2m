"""Small necessary arithmetic profiles; not actual decompositions."""
from itertools import product
def checks(D,u,rho,K,new):
 for L in range(3*rho,3*u+1):
  if rho==1 and L==3 and u>1:continue # previous S1
  if 6*L<7*u:continue
  for M in range(L,2*L+1):
   if 7*(L+M-3*rho)<11*u:continue
   for mu in range(D+1):
    if K>7*D+5*u-3*mu:continue
    if new and (mu<2*u-M or 2*K>11*D+7*u-3*mu):continue
    for t in range(max(0,3*u-2*L),3*u-L+1):
     eta=min(3*u-L-t,2*L-M)
     if new:eta=min(eta,(35*L-42*rho-22*u)//7)
     if eta<0:continue
     if K>13*(D-u)+6*eta+12*t or K>13*(D-u)+6*u+2*t+3*eta:continue
     if new and K>13*(D-u)+2*M-2*u+2*t+3*eta:continue
     return True
 return False
def all_rows(m,k):
 out=[]
 for g in range((m-8*k)//2+1):
  for d in range((m-8*k-2*g)//3+1):
   for e in range((m-8*k-2*g-3*d)//3+1):
    n=3*k+g+d+e
    if m<9*k+2*g+d+3*e:continue
    if 2*n>m or 2*g>d+e:continue
    for q in range(g+d+1):
     for dO in range(d+1):
      if d==0 and q>g:continue
      D=g+dO+q
      for u in range(D+1):
       for rho in range(max(0,3*n-m),min(u,n//3)+1):
        if not g and rho and rho>=D:continue
        for K in range(max(0,3*rho,19*k+7*g+6*d+6*e-2*m),(n+6*rho)//3+1):
         if not d and K:continue
         out.append((g,d,e,q,D,u,rho,K))
 return out
for m in range(10,21):
 for k in range(1,m//8+1):
  R=all_rows(m,k);old=[x for x in R if checks(*x[-4:],False)];new=[x for x in old if checks(*x[-4:],True)]
  print(m,k,'arithmetic rows',len(old),'->',len(new))
for m,k in [(82,9),(155,17),(164,18),(237,26),(310,34),(319,35),(328,36),(337,37),(392,43)]:
 R=all_rows(m,k);old=[x for x in R if checks(*x[-4:],False)];new=[x for x in old if checks(*x[-4:],True)]
 print(m,k,'arithmetic rows',len(old),'->',len(new))
 if old and not new:print("  old rows g,d,e,q,D,u,rho,K",old)
