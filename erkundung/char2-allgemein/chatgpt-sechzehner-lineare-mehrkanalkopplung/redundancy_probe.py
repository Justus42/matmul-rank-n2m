from common import *
m,T=load('gauge-full.json');brent(T,m)
O,Pi,Y,I,D,L,*_=data(T,m);o=len(O)
prod=[sum(b<<(2*m*j)for j in range(6)if a>>j&1)for a,b,c in T];rp=rank(prod)
assert rp<len(T)
fail=0;good=0
for l in L:
 for i in range(3):
  for d in range(3):
   w=sum(1<<j for j,row in enumerate(O)if row[d][0]>>i&1)&l
   c=coord([Pi[t]for t in Y[d]],xor(Pi[I[j]]for j in range(o)if w>>j&1))
   if c is None:continue
   mask=sum(1<<I[j]for j in range(o)if w>>j&1)^sum(1<<t for j,t in enumerate(Y[d])if c>>j&1)
   E=xor(x for j,x in enumerate(prod)if mask>>j&1)
   targ=sum(((E>>((2*i)*2*m+j))&1)<<(i*m+j)for i in range(3)for j in range(m))
   if any(((cc&targ).bit_count()%2)!=((mask>>t)&1)for t,(a,bb,cc)in enumerate(T)):fail+=1
   else:good+=1
assert fail>0
print('redundant palette: width',m,'terms',len(T),'product rank',rp,'formal completions valid/invalid on actual C',good,fail)
