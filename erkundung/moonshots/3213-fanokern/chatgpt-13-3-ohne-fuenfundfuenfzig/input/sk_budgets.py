"""Opus counting and inactive-core counting. No preset list of profiles."""
from itertools import combinations_with_replacement as cwr, product
def iter_main(m,k):
 for j in range(1,m+1):
  for r in cwr(range((k+1)//2,2*m),3):
   if sum(r)>2*m-1-3*(m-j):continue
   df=[(2*x-k)//3 for x in r]
   assert max(df)<=2
   for e in product(*[(0,1) if d==2 else (0,) for d in df]):
    D=sum(r)+sum(e)
    for b in range(3*k+1):
     if b>=k-D+j and 7*b<=3*k-D:
      yield r,e,j,b,D,(7*b,3*k-D)
def f(j):
 return {11:20,12:22}.get(j,2*j-1)
def iter_core(k,pi):
 for j in range(1,14):
  for r in cwr(range((k+1)//2,25),3):
   if sum(r)>min(3*j-k,25-pi,f(j)):continue
   if k>=j+1:continue # checked by the abstract descent (j >= 8 follows from the rank floor)
   # local excess is at most k-r, zero if defect <=1 and <=1 at defect 2
   opts=[range(min(k-a,max(0,(2*a-k)//3-1) if (2*a-k)//3<=2 else k-a)+1) for a in r]
   for e in product(*opts):
    D=sum(r)+sum(e)
    for b in range(3*k+1):
     if b>=k-D+j and 7*b<=3*k-D and (b==0 or all(a+u<=k-3 for a,u in zip(r,e))):
      yield r,e,j,b,D,(7*b,3*k-D)
print('Astra–Opus :')
for m in range(8,14):
 for k in range(m+1,15):
  L=list(iter_main(m,k))
  if L:
   print((m,k),len(L))
   for a in L:print(' ',a)
assert not any(list(iter_main(m,k)) for m in range(8,14) for k in range(m+2,15))
print('Inactive budgets (before evaluation and capacity tests):')
for k in (11,12,13):
 for pi in range(1,5):
  L=list(iter_core(k,pi))
  print(k,pi if pi<4 else '>=4',len(L))
  for a in L:print(' ',a)

