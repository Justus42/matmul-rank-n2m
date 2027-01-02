from colour_algebra import *
from k4_search import setup,prop,spanint
from construct import construct
import contextlib,io

def reorient(T,m,proj):
 O=len(T);N=[cross(t[0][0],t[1][0])for t in T];D=basis(ten(p,x,m)for row in T for p,x in row);d=len(D);R=[]
 for n in range(1,8):
  I=[j for j in range(O)if N[j]==n];r=len(I)
  if not r:continue
  ps=[p for p in range(1,8)if not(p&n).bit_count()%2];Xs=[[next(x for q,x in T[j]if q==p)for j in I]for p in ps]
  # induced matrices coefficient columns for each point and each color
  C=[[Bcoords(D,ten(p,x,m))for x in Z]for p,Z in zip(ps,Xs)]
  F=[[ [Bcoords(cs,Blin(cols(a,d),x))for x in cs] for cs in C]for a in proj]
  key=[]
  for per in itertools.permutations(range(3)): # color c at point per[c]
   A=[]
   for c,p in enumerate(per):
    z=[x^(1<<j)for j,x in enumerate(F[c][p])];A.extend(sum(((x>>i)&1)<<j for j,x in enumerate(z))for i in range(r))
   K=null(A,r);key+=K
   for u in K:R.append([(ps[p],Blin(Xs[p],u))for p in per])
  assert rank(key)==len(key)==r
 assert len(R)==len(T)
 return R

def run():
 rng=random.Random(571);cnt=Counter();seen=set();tested=0
 for t in range(2,8):
  for it in range(2500):
   A=[[]for i in range(4)];B=[[]for i in range(4)]
   if t>=3 and it%2==0:
    W=[]
    while len(W)<3:
     x=rng.randrange(1,1<<t)
     if rank(W+[x])>len(W):W.append(x)
    W.append(XOR(W));p=rng.randrange(2)
    for i,x in enumerate(W):[A,B][p][i].append(x)
   for _ in range(rng.randrange(max(1,t-4),2*t+1)):
    C=rng.choice([A,B]);i=rng.randrange(4);x=rng.randrange(1,1<<t);C[i]=basis(C[i]+[x])
   if any(spanint(A[i]+B[j],B[i]+A[j],t)for i,j in itertools.combinations(range(4),2)):continue
   F=setup(A,B,t)
   if any(rank(a for n,fr,a in F if n==k)<t for k in range(1,8)if k!=4):continue
   m,T=get_terms(F,t);o=len(T);D,dp,k=prop(T,m)
   if 16*(o-m)<=m or dp+o!=3*m:continue
   C=[ten(row[0][0],row[1][1],m)for row in T]
   if rank(sum(D,[])+C)!=3*m:continue
   cnt['uncolored candidates']+=1
   # canonical-ish code invariant: coefficient arrangement rank data of all subset blocks; dedup many isomorphic A/B families
   vs=A+B;sig=(t,m,o,tuple(sorted(map(len,vs))),tuple(sorted(rank(sum((vs[i]for i in range(8)if h>>i&1),[])) for h in range(1,256))))
   if sig in seen:continue
   seen.add(sig)
   with contextlib.redirect_stdout(io.StringIO()):S,d,N=algebra(T,m)
   cnt['systems']+=1
   if len(S)>11:cnt['too many']+=1;continue
   tested+=1
   print('candidate',t,m,o,'affine dim',len(S),A,B,flush=True)
   C0=proj_check(S,d,N,'candidate')
   if C0:
    R=reorient(T,m,C0[0]);Ds,dp,k=prop(R,m);print('REORIENTED',m,k,list(map(len,Ds)),flush=True);assert sum(map(len,Ds))==dp and dp+o==3*m
    TT=construct(m,Ds,R);json.dump({'m':m,'terms':TT},open('recolour-counter.json','w'));print('COUNTER',len(TT),m,flush=True);return
   if tested>=200:print('cap reached',cnt,flush=True);return
  print('done t',t,cnt,'tested',tested,flush=True)
if __name__=='__main__':run()
