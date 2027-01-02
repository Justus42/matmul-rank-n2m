import actual_universal as U,verify as B,random,json,weighted as K
from actual import ten
J=json.load(open('actual_pair_witness.json'));labels=J['labels'];M=U.build(labels);m,T,rank,GS,X,Q=M
rng=random.Random(599)
for z in range(7,m+1):
 ok=0
 for j in range(40):
  # quotient onto z random right coordinates
  F=B.basis(rng.randrange(1,1<<m)for i in range(z+3))[:z]
  if len(F)!=z:continue
  q=lambda x:sum(((x&f).bit_count()%2)<<j for j,f in enumerate(F))
  A=[(a,(q(b>>m)<<z)|q(b&((1<<m)-1)))for a,b in T]
  if B.rank([ten(a,b,2*z)for a,b in A])!=len(A):continue
  # group defect remains 
  pp=[U.p_q(a)for a,w,f,g in labels]
  gs=[K.XOR(K.sc(K.pack((q(X[2*t])>>i)&1 for i in range(z)),w)for t,(a,w,f,g)in enumerate(labels)if w and pp[t][0]==p)for p in range(1,8)]
  if not any(gs):continue
  Alg=U.complete(z,A);print('shrunk witness',z,len(Alg),len(A),'trial',j,flush=True)
  json.dump({'m':z,'terms':Alg,'labels':labels},open('shrink_witness.json','w'))
  from actual_frames import rank8pairs
  W,F,sq,sig3=rank8pairs(Alg,z);print('shrunk actual frame dimensions',list(map(len,F)),'pair intersection',len(K.inter(F[0],F[1])))
  from Htarget import Hdata
  HH,HS,G,L0,OO,Om,Y=Hdata(Alg,z);assert all(F) and len(K.inter(F[0],F[1]))>len(L0)
  ok=1;break
 if ok:break
