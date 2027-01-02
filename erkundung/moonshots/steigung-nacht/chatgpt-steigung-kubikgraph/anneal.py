import sys;sys.path.insert(0,'flow11-deliver');from check import *
import random,math,time,json
rng=random.Random(30113)
T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];m0=16;nb=2;m=m0*nb;nB=2*m;nC=3*m
T2=[(a,sum(((b>>(i*m0))&((1<<m0)-1))<<(i*m+k*m0)for i in range(2)),sum(((c>>(i*m0))&((1<<m0)-1))<<(i*m+k*m0)for i in range(3)))for k in range(nb)for a,b,c in T];assert brent(T2,m)
def fam(T):
 F=[[0]*nB for _ in range(64)]
 for a,b,c in T:
  for i in range(nB):
   if b>>i&1:F[a][i]^=c
 return F
F0=fam(T2)
def decomp(M):
 # rank-one extraction with first nonzero row's lowest 1
 R=M[:];B=[];C=[]
 for i in range(nB):
  if not R[i]:continue
  c=R[i];q=c&-c;b=0
  for j in range(i,nB):
   if R[j]&q:R[j]^=c;b|=1<<j
  B.append(b);C.append(c)
 return B,C
# a rank-one move on 3 matrices. choose factors as random sums of column/row bases or exact basis vectors.
def span_rand(B):
 if not B:return 0
 if rng.random()<.7:return rng.choice(B)
 return Blin(B,rng.randrange(1,1<<len(B)))
def inter(B,C):return [Blin(B,h&((1<<len(B))-1))for h in Bker(B+C)]
def pick(F,R,active):
 a=rng.choice(active);b=rng.choice(active)if rng.random()<.85 else rng.randrange(1,64)
 if a==b:return None
 c=a^b;ids=(a,b,c);L=[R[i] for i in ids];B=[];C=[]
 for i in range(3):
  B.extend(L[i][0]);C.extend(L[i][1])
 # sample b,c from existing spaces, intersections, or sums of 2 existing vectors
 mode=rng.randrange(5)
 if mode==0:
  i,j=rng.sample(range(3),2);x=span_rand(inter(L[i][0],L[j][0]));y=span_rand(L[rng.choice([i,j])][1]);
 elif mode==1:
  i,j=rng.sample(range(3),2);y=span_rand(inter(L[i][1],L[j][1]));x=span_rand(L[rng.choice([i,j])][0])
 elif mode==2:
  i=rng.randrange(3);x=span_rand(L[i][0]);y=span_rand(L[i][1]);
 elif mode==3:
  x=span_rand(B);y=span_rand(C)
 else:
  x=span_rand(B)^span_rand(B);y=span_rand(C)^span_rand(C)
 if not x or not y:return None
 return ids,x,y
best=len(T2);bestF=F0;start=time.time();tot=0;hist=Counter()
for rr in range(24):
 F=[a[:]for a in (bestF if rr%3 else F0)];R=[decomp(M)for M in F];cost=sum(len(b)for b,c in R);assert cost>=best;active=[a for a in range(1,64)if R[a][0]];stagnation=0
 for j in range(15000):
  q=pick(F,R,active)
  if not q:continue
  ids,x,y=q;ds=[];rs=[];ms=[]
  for i in ids:
   M=[row^(y if x>>j&1 else 0)for j,row in enumerate(F[i])];new=decomp(M);ds.append(len(new[0])-len(R[i][0]));rs.append(new);ms.append(M)
  d=sum(ds);tot+=1
  # bounded excursion; cooling each run from 1.15 to .11 then reheat restarts
  temp=1.4*(.13/1.4)**(j/15000)
  accept=d<=0 or (cost+d<=best+10 and rng.random()<math.exp(-d/temp));hist[d,accept]+=1
  if accept:
   cost+=d
   for i,new,M in zip(ids,rs,ms):F[i]=M;R[i]=new
   active=[a for a in range(1,64)if R[a][0]]
   if cost<best:
    best=cost;bestF=[a[:]for a in F];TT=[(a,b,c)for a in range(1,64)for b,c in zip(*R[a])];assert len(TT)==best and brent(TT,m);print('WIN',rr,j,best,flush=True);json.dump({'m':m,'T':TT},open('anneal13_WIN.json','w'));raise SystemExit
 if rr%2==1:print('restart',rr,'best',best,'end',cost,'tests',tot,'seconds',round(time.time()-start),flush=True)
print('no win',best,tot,dict(hist),flush=True)
