"""Universal right endpoint model for simultaneous actual second frames.
All target slot constraints, including row-annihilation; no prescribing output coefficients artificially."""
import verify as B,weighted as K
from itertools import product
import random
from mrd_certificate import FR

def ten(p,x,m):return sum(x<<(m*j)for j in range(p.bit_length())if p>>j&1)
def vdot(v,p):return K.XOR(a for i,a in enumerate(v)if p>>i&1)
V=[(1,2,4),(1,4,6),(1,6,2)]
def p_q(a):return sum(((a>>(2*i))&1)<<i for i in range(3)),sum(((a>>(2*i+1))&1)<<i for i in range(3))
AOL=[a for a in range(1,64)if B.rank(p_q(a))==2];AY=[a for a in range(1,64)if B.rank(p_q(a))==1]

def coeff(a,w,f,g):
 p,q=p_q(a);aa,bb=vdot(V[0],p),vdot(V[0],q);d=K.mul(K.mul(aa,bb),aa^bb)
 if d:f=K.mul(w,K.inv(d));g=K.mul(w,K.inv(K.mul(d,d)))
 Q=[K.mul(aa,aa),K.mul(aa,bb),K.mul(bb,bb)]
 return [K.mul(x,f)for x in Q]+[K.mul(K.mul(x,x),g)for x in Q]
def build(labels):
 r=len(labels);Q=[coeff(*t)for t in labels];rows=[]
 P=[p_q(a)for a,w,f,g in labels]
 # each right term has two endpoint variables x,y, giving R(p)=x,R(q)=y
 # impose all diagonal paths vanish for every slot and v contraction of N=sum p⊗y.
 for j in range(6):
  for c in range(3):
   for outer in range(3):
    z=[0,0]*r
    for t,(p,q)in enumerate(P):
     pc=(p,q,p^q)[c]
     if pc>>outer&1:
      if c!=1:z[2*t]=Q[t][j]
      if c!=0:z[2*t+1]=Q[t][j]
    rows.extend(sum(((x>>bit)&1)<<i for i,x in enumerate(z))for bit in range(3))
  for v in [V[j//3]]+([V[j//3+1]] if j%3!=1 else []):
   z=[0,0]*r
   for t,(p,q)in enumerate(P):z[2*t+1]=K.mul(vdot(v,p),Q[t][j])
   rows.extend(sum(((x>>bit)&1)<<i for i,x in enumerate(z))for bit in range(3))
 # universal X is quotient F2^(2r) by rows
 W=B.null(rows,2*r);m=len(W);X=B.cols(W,2*r)
 T=[(a,X[2*t+1]|(X[2*t]<<m))for t,(a,w,f,g)in enumerate(labels)]
 Prods=[ten(a,b,2*m)for a,b in T];rank=B.rank(Prods)
 # weighted Ω group sums in GF8, check nonzero (pair genuinely beyond Λ)
 GS=[K.XOR(K.sc(K.pack((X[2*t]>>i)&1 for i in range(m)),w) for t,(a,w,f,g)in enumerate(labels)if w and P[t][0]==p)for p in range(1,8)]
 return m,T,rank,GS,X,Q

def check(labels,M):
 m,T,rank,GS,X,Q=M
 # decode all target slot coefficient sums, with direct rank tests over GF8
 N=[]
 for j in range(6):
  S=K.XOR(K.sc(K.pack((ten(a,b,2*m)>>i)&1 for i in range(12*m)),Q[t][j])for t,(a,b)in enumerate(T))
  # extract mixed p⊗y target at original A col0 times B row0, matching ordinary contraction
  SS=K.unpack(S,12*m);NN=[]
  for i in range(3):
   for z in range(m):NN.append(SS[(2*i)*2*m+z])
  tar=[0]*(12*m)
  for i in range(3):
   for z in range(m):
    tar[(2*i)*2*m+z]=NN[i*m+z];tar[(2*i+1)*2*m+m+z]=NN[i*m+z]
  assert S==K.pack(tar)
  assert all(not K.XOR(K.mul(V[j//3][i],NN[i*m+z])for i in range(3)) for z in range(m))
  N.append(K.pack(NN))
 return [bool(n) for n in N],K.rank(N)

def kbase(xs):
 P={};keep=[]
 for j,x in enumerate(xs):
  h=1<<j
  while x:
   i=x.bit_length()-1
   if i in P:y,k=P[i];x^=y;h^=k
   else:P[i]=(x,h);keep.append(j);break
 return P,keep

def complete(m,T):
 pairs=T+[(1<<(2*i+c),1<<(c*m+j))for i,j,c in product(range(3),range(m),range(2))]
 P,I=kbase([ten(a,b,2*m)for a,b in pairs]);assert I[:len(T)]==list(range(len(T)))
 # get exact representation of targets on selected original column list
 C=[0]*len(pairs)
 for i,j in product(range(3),range(m)):
  x=ten(1<<(2*i),1<<j,2*m)^ten(1<<(2*i+1),1<<(m+j),2*m);h=0
  while x:
   p=x.bit_length()-1;y,l=P[p];x^=y;h^=l
  while h:
   z=(h&-h).bit_length()-1;C[z]|=1<<(i*m+j);h^=1<<z
 Alg=[(*pairs[j],C[j])for j in I];B.brent(Alg,m)
 return Alg

def main():
 rng=random.Random(236)
 for copiesO,copiesY in [(1,1),(1,2),(2,1),(2,2),(1,3),(2,3),(3,3)]:
  for trial in range(8):
   labels=[(a,rng.randrange(1,8),0,0)for a in AOL for _ in range(copiesO)]+[(a,0,rng.randrange(8),rng.randrange(8))for a in AY for _ in range(copiesY)]
   # remove duplicate labels with identical weights: coalesced scalar model
   labels=list(dict.fromkeys(labels));M=build(labels);m,T,rank,GS,X,Q=M
   print(copiesO,copiesY,trial,'r',len(T),'width',m,'rank',rank,'group nonzero',sum(map(bool,GS)),flush=True)
   if rank==len(T) and any(GS):
    nz,ranks=check(labels,M);print('FOUND',nz,ranks,flush=True)
    Alg=complete(m,T);print('Brent full',m,len(Alg),flush=True)
    # verify actual C coefficient values for six slots with added terms zero
    for j in range(6):
     S=K.XOR(K.sc(K.pack((ten(a,b,2*m)>>i)&1 for i in range(12*m)),Q[t][j])for t,(a,b)in enumerate(T));NN=K.pack(K.unpack(S,12*m)[(2*i)*2*m+z] for i in range(3)for z in range(m));nvec=K.unpack(NN,3*m)
     got=[K.XOR(a for i,a in enumerate(nvec)if C>>i&1)for _,_,C in Alg]
     assert got==[x[j]for x in Q]+[0]*(len(Alg)-len(Q))
    print('both actual output frames verified; genuinely positive group defect')
    import json
    json.dump({'m':m,'terms':Alg,'labels':labels,'weights':[w for a,w,f,g in labels]},open('actual_pair_witness.json','w'))
    return
if __name__=='__main__':main()
