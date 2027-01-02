from framebase import *
from check import ten as bten, Blin as bcombine
from model import rank as brank
from pathlib import Path
from itertools import product

def test(T,m):
 assert brent(T,m);r=len(T)
 As=[sum((a>>(2*i+j)&1)<<(i+3*j)for i in range(3)for j in range(2))for a,b,c in T]
 Om=[i for i,a in enumerate(As)if cross(a&7,a>>3)]
 Y=[i for i in range(r)if i not in set(Om)]
 eps=r+len(Om)-6*m
 P=[[(x>>i)&1 for i in range(3)]for x in As];Q=[[(x>>(i+3))&1 for i in range(3)]for x in As]
 Ns=[[(cross(x&7,x>>3)>>i)&1 for i in range(3)]for x in As]
 # One/two image generators per product and corresponding dual functionals (binary split).
 # Flattened E is outer 3 times (inner2 x m) ordered i,j,k.
 Us=[];Vs=[];idx=[];yidx={};oidx={}
 for s,(aa,b,c) in enumerate(T):
  if s in Om:
   os=[]
   for j,pp in enumerate((P[s],Q[s])):
    os.append(len(Us))
    Us.append(sum(b<<(2*m*i)for i in range(3)if pp[i]))
    Vs.append(sum(((c>>(i*m+k))&1)<<(2*m*i+j*m+k)for i,k in product(range(3),range(m))))
   oidx[s]=os
  else:
   out=P[s] if any(P[s])else Q[s];inner=(int(any(P[s])),int(any(Q[s])))
   yidx[s]=len(Us)
   Us.append(sum(b<<(2*m*i)for i in range(3)if out[i]))
   Vs.append(sum(((c>>(i*m+k))&1)<<(2*m*i+j*m+k)for i,j,k in product(range(3),range(2),range(m))if inner[j]))
 assert len(Us)==6*m+eps
 # VU projection defect E'=I−VU; explicit bit matrix.
 EC=[]
 for j,U in enumerate(Us):
  EC.append((1<<j)^sum(((V&U).bit_count()%2)<<i for i,V in enumerate(Vs)))
 assert brank(EC)==eps
 # UV exactly identity of 6m
 for j in range(6*m):
  got=bcombine(Us,sum(((V>>j)&1)<<i for i,V in enumerate(Vs)))
  assert got==1<<j
 Bu=[bits(x,len(Om))for x in Bker([T[i][1]for i in Om])];uB=len(Bu)
 NB=[en(Ns[s][j]for s in Om)for j in range(3)]
 vB=rank(pm(x,u)for x in NB for u in Bu)
 imOm=[Us[j]for s in Om for j in oidx[s]]
 assert brank(imOm)==2*len(Om)-3*uB+vB
 assert 3*uB-vB<=eps
 print('flatten m,r,Omega,eps,uB,vB,epsilon-left',m,r,len(Om),eps,uB,vB,eps-(3*uB-vB))
 # all square/linear bridge mismatches, exact defect formula
 a=en(dot(v,x)for x in P);b=en(dot(v,x)for x in Q)
 a2=pm(a,a);b2=pm(b,b);ab=pm(a,b)
 d=pm(a2,b)^pm(a,b2)
 aO=proj(a,Om);bO=proj(b,Om);dO=proj(d,Om);a2O=proj(a2,Om);b2O=proj(b2,Om);gO=a2O^pm(aO,bO)^b2O
 invd=en(IV[val(dO,j)]for j in range(len(Om)))
 Rp=[bits(bb>>m,m)for aa,bb,cc in T];Rq=[bits(bb&((1<<m)-1),m)for aa,bb,cc in T]
 def inner(S,f):return lin([S[i]for i in Om],f)
 def Cslice(s):return [en(xor(MU[s[i]][(c>>(i*m+j))&1] for i in range(3))for aa,b,c in T)for j in range(m)]
 Cv=Cslice(w2)
 def c_image(S,f):return lin(Cv,inner(S,f))
 S1=[];S2=[];Y1=[];Y2=[];comb=[]
 for u in Bu:
  xa=c_image(Rp,pm(dO,u));xb=c_image(Rq,pm(dO,u))
  x1=c_image(Rp,pm(gO,u));x2=c_image(Rq,pm(gO,u))
  ox=proj(xa,Om)^pm(pm(a2O,invd),u);oy=proj(xb,Om)^pm(pm(b2O,invd),u)
  o1=proj(x1,Om)^pm(pm(aO,invd),u);o2=proj(x2,Om)^pm(pm(bO,invd),u)
  ydef=lambda z,w:en((val(z,s)if any(Q[s])else 0)^(val(w,s)if any(P[s])else 0)for s in Y)
  ys=ydef(xa,xb);yl=ydef(x1,x2)
  # defect on Y = appropriate low-rank off-diagonal block map
  def project_err(u0,u1):
   vec=0
   for i,s in enumerate(Om):
    j,k=oidx[s]
    vec^=sc(bits(EC[j],len(Us)),val(u0,i))
    vec^=sc(bits(EC[k],len(Us)),val(u1,i))
   return proj(vec,[yidx[s]for s in Y])
  assert ys==project_err(pm(pm(b2O,invd),u),pm(pm(a2O,invd),u))
  assert yl==project_err(pm(pm(bO,invd),u),pm(pm(aO,invd),u))
  S1.append(ox^(oy<<(6*len(Om))))
  S2.append(o1^(o2<<(6*len(Om))))
  Y1.append(ys);Y2.append(yl)
  comb.append(S1[-1]^(ys<<(12*len(Om))))
 # σ1 via class dimensions
 def ten(p,x,n):return sum(sc(x,z)<<(6*n*i)for i,z in enumerate(p))
 V0=base([ten(z,t,m)for pp,qq,x,y in zip(P,Q,Rp,Rq)for z,t in [(pp,x),(qq,y),([a^b for a,b in zip(pp,qq)],x^y)]])
 classes=[red(ten(P[i],Rq[i],m),V0)for i in Om]
 sig1=len(Om)-rank(classes)
 assert rank(S1)<=2*sig1 and rank(S2)<=2*sig1
 assert rank(Y1)<=eps and rank(Y2)<=eps
 K=ker(comb);assert len(K)>=uB-2*sig1-eps
 print('square and linear Omega mismatch ranks',rank(S1),rank(S2),'Y mismatch ranks',rank(Y1),rank(Y2),'sigma1',sig1,'square-lift dim',len(K))
 # Exact mixed-characterization for independent A⊗B factors.
 independent=brank([bten(aa,bb,2*m)for aa,bb,cc in T])==len(T)
 Pv=base(Cslice([v[1],v[0],0])+Cslice([v[2],0,v[0]]))
 moments=[];Fs=[]
 for ell in K:
  u=lin(Bu,ell);xa=c_image(Rp,pm(dO,u));xb=c_image(Rq,pm(dO,u))
  f=en(MU[val(xa,s)][IV[val(a2,s)]] if val(a2,s) else MU[val(xb,s)][IV[val(b2,s)]] for s in range(r))
  assert pm(a2,f)==xa and pm(b2,f)==xb
  Fs.append(f)
  assert proj(pm(d,f),Om)==u
  mm=[]
  for Pu,Ru,aa in [(P,Rp,aO),(Q,Rq,bO),([[x^y for x,y in zip(p,q)]for p,q in zip(P,Q)],[x^y for x,y in zip(Rp,Rq)],aO^bO)]:
   mm.append(lin([ten(Pu[s],Ru[s],m)for s in Om],pm(en(IV[val(aa,j)]for j in range(len(Om))),u)))
  moments.append(sum(x<<(18*m*j)for j,x in enumerate(mm)))
  if independent:
   assert (not any(mm))==(red(pm(ab,f),Pv)==0)
 mixed_dim=len(K)-rank(red(pm(ab,f),Pv)for f in Fs)
 if independent:assert mixed_dim==len(K)-rank(moments)
 print('exact square-lift mixed dim',mixed_dim,'moment rank',rank(moments),'independent',independent)
 if eps==0:assert len(K)==uB and rank(S2)==rank(Y2)==0 and vB==3*uB

T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open(Path(__file__).with_name('s0.json')))]
test(T,16)
TT,m=moving();test(TT,m)
i=next(i for i,(a,b,c) in enumerate(T)if cross(sum((a>>(2*j)&1)<<j for j in range(3)),sum((a>>(2*j+1)&1)<<j for j in range(3))))
test(T+[T[i],T[i]],16)
test(gadget(T,16),16)
aa,bb,cc=TT[0];assert not brent([(aa,bb,cc^1)]+TT[1:],m)
print('corrupt Brent rejected')
