from dual_price import *
from random import Random
rng=Random(941)
M,T=load('dual-universal.json');seed=T[:42]
for m in range(4,16):
 for trial in range(100):
  F=[rng.randrange(1<<m)for i in range(M)]
  def conv(x):return xor(F[i]for i in range(M)if x>>i&1)
  A=[(a,(conv(b>>M)<<m)|conv(b&((1<<M)-1)))for a,b,c in seed]
  P=[sum(b<<(2*m*j)for j in range(6)if a>>j&1)for a,b in A]
  if rank(P)<42:continue
  # preserve seed all; complete
  old=P[:];B=basis(P);R=[[a,b,0]for a,b in A]
  for i in range(6):
   for j in range(m):
    b=1<<((i%2)*m+j);a=1<<i;x=b<<(2*m*i)
    if red(x,B):B=basis(B+[x]);old.append(x);R.append([a,b,0])
  for i in range(3):
   for j in range(m):
    t=(1<<j)<<(2*m*(2*i));t^=(1<<(m+j))<<(2*m*(2*i+1))
    H=fk(old+[t]);assert len(H)==1
    for k in range(len(R)):
     if H[0]>>k&1:R[k][2]|=1<<(i*m+j)
  lift_check(R,m,'dual shrink')
  json.dump({'m':m,'terms':R},open('dual-shrink.json','w'));print('found',m,trial);raise SystemExit
