from rankcode import *
def reduction(T,m,res,choices,transpose=False):
 # choices are (a,local dual coefficient mask) with compatible K*/T* projections.
 d,loc,U,cols,K,tau=res;mask=(1<<d)-1
 off=[sum(len(V)for V in U[:a])for a in range(63)]
 # pick independent basis of K* from selected rows, extend using arbitrary label row basis
 F=LB();g=[];dropped=[[]for a in range(63)]
 for a,z in choices:
  v=xor(x for i,x in enumerate(loc[a-1])if z>>i&1)
  if F.add(v&mask):g.append(v>>d)
  dropped[a-1].append(z)
 for a,rows in enumerate(loc):
  for j,v in enumerate(rows):
   if F.add(v&mask):g.append(v>>d);dropped[a].append(1<<j)
 assert F.n==d
 # H*: K* -> T* in standard coordinates
 H=[xor(g[j]for j in range(d)if F.coord(1<<i)>>j&1)for i in range(d)]
 new=[t^xor(H[j]for j,k in enumerate(K)if k>>i&1)for i,t in enumerate(tau)]
 for a,ds in enumerate(dropped):
  for z in ds:assert not xor(new[off[a]+j]for j in range(len(U[a]))if z>>j&1)
 out=[]
 for a,W in enumerate(U,1):
  C=new[off[a-1]:off[a-1]+len(W)]
  Q=LB();ix=[]
  for j,c in enumerate(C):
   if Q.add(c):ix.append(j)
  B=[0]*Q.n
  for b,c in zip(W,C):
   v=Q.coord(c);assert v is not None
   for j in range(Q.n):
    if v>>j&1:B[j]^=b
  out.extend((a,b,C[ix[j]])for j,b in enumerate(B))
 if transpose:out=[(a,c,b)for a,b,c in out]
 brent(out,m);assert len(out)<len(T)
 return len(out)
def pairtest(tag):
 m,T=load(tag);brent(T,m);res=code(T,m)
 if res is None:return
 d,loc,U,cols,K,tau=res;mask=(1<<d)-1;free=[]
 rows=[canonical(V)for V in loc];pairs=0;bad=None
 for a,V in enumerate(loc,1):
  K0=fk(V)
  for z in K0:free.append((a,z))
 for a,V in enumerate(rows,1):
  for b,W in enumerate(rows[:a-1],1):
   I=fi(V,W)
   if any(x&mask for x in I):
    pairs+=1
    if bad is None:
     x=next(x for x in I if x&mask);bad=[(a,coord(loc[a-1],x)),(b,coord(loc[b-1],x))]
 if free:
  r=reduction(T,m,res,free)
 elif bad:r=reduction(T,m,res,bad)
 else:r=None
 print(tag,'relation rank',d,'free',len(free),'nonvertical pair intersections',pairs,'explicit shortened rank',r,flush=True)
if __name__=='__main__':
 for tag in ('s0.json','k4-actual.json','left2-positive.json','normal-circuit.json','dual-shrink.json','weight-counter.json','aug1.json','aug3.json','mixed-mult.json'):pairtest(tag)
