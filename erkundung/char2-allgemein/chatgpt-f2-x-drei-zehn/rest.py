import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from directforce import budget_choices
from pairgap import *
EX=set(range(24,30))|set(range(78,83))
H=Counter();O=Counter();subtot=Counter()
for i,(z,r) in enumerate(readforms()):
 if z[0]=='new':continue
 H[z[1],'input']+=1
 if i in EX:
  H[z[1],'quotient closed']+=1;continue
 _,U,M,S,I,SI,Y,V,bad,K=make(z[1]+1,*z[2:7]);n=len(V);target=3*len(U)-len(SI);E=[rem(a[4],SI)for a in V]
 count=0
 for a in range(1<<n):
  sz=a.bit_count()
  if not 5<=sz<=12:continue
  if rank(E[j]for j in range(n)if a>>j&1)<target:continue
  KS=[V[j][:3]for j in range(n)if a>>j&1]
  if allowed_count(KS)<sz:continue
  bi=label_info(Y,KS)
  rcok=[rc for rc in ([-1] if z[1]==0 else [-1,0,1,2])if (rc>=0 or sz>=6) and sum(minbeta(bi,rc))<=25]
  if not rcok:continue
  info=newinfo(Y,KS)
  for rc in rcok:
   if sum(minbeta(info,rc))>25:continue
   choices=tuple(budget_choices(info,rc))
   assert choices and rc==-1 and sz in (6,7)
   assert all(sum(g)<=1 for b,g in choices)
   count+=1;O[z[1],sz]+=1
   print('REST',i,z[:7],tuple(KS),choices)
 H[z[1],'survives' if count else 'budget closed']+=1
print('FAMILY',sorted(H.items()))
print('SUBSETS',sorted(O.items()))
assert H[0,'survives']==133 and H[1,'survives']==20 and H[2,'survives']==0
