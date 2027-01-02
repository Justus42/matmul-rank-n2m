from multichannel import *
sets={}
for i in range(8):
 for rem in range(4**i):
  c=(1<<(2*i))|rem
  S=Szero(c);sets[S]=c
R=[]
for S,c in sets.items():
 q=gf_rank(subrows(S,Frow))
 if q>=12:R.append((S,c,q))
print('high scalar ranks',Counter(q for S,c,q in R),flush=True)
rng=random.Random(4345)
best=0
for j in range(80000):
 ss=rng.sample(R,3)
 (X,x,_),(Y,y,_),(Z,z,_)=ss
 if j%2==0:
  x0,X0=rng.choice(G);X,x=X0,x0
 if j%5==0:
  y0,Y0=rng.choice(G);Y,y=Y0,y0
 c0=(Y&Z,X&Z,X&Y)
 # cheap bound
 if sum(s.bit_count() for s in c0)<30:continue
 p=prof2(c0)
 if p[0]>best:
  best=p[0];print('best',p,'functions',list(map(hex,(x,y,z))),flush=True)
 if p[0]==30 and p[1]<14:
  print('FOUND',p,list(map(hex,(x,y,z))),flush=True);break
else: print('none',flush=True)
