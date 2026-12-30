import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from inputs import *
from ownership import decomposition
from jvp_pilot import coords
def data(z):
 _,U,M,S,I,SI,Y,V,bad,K=make(z[1]+1,*z[2:7])
 J=basis(set.intersection(*(set(M[P])for P in PTS)))
 def pr(x):return reduce(xor,(rem((x>>(5*a))&31,J)<<(5*a)for a in range(3)),0)
 Uq=basis(pr(u)for u in U);d=len(Uq);Q=coords(Uq)
 Es={P:tuple(sorted(set(rem(v,J)for v in M[P])))for P in PTS}
 dec=decomposition(M,S);Yq=[(p,q,Q[pr(x)],Q[pr(y)])for p,q,x,y in Y]
 assert all(len(Es[p or q])==1 for p,q,*_ in Y)
 Vq={}
 for p,q,l,g,e,x,y in V:
  assert all(not rem(v,J)for v in set(M[p])&set(M[q]))
  Vq[p,q,l]=(Q[pr(x)],Q[pr(y)],tuple(tuple(rem(s,J)for s in dec(h))for h in g))
 return J,Uq,d,Q,Es,Yq,Vq
def forced(ks,Vq):
 return [[basis(Vq[k][2][c][P-1]for k in ks)for P in PTS]for c in range(3)]
def options(Es,F):
 out=[]
 for c in range(3):
  for P in PTS:
   a=Es[P];f=F[c][P-1];out.append(tuple((c,P,basis(B))for B in allsubs(a).values()for B in B if all(v in B for v in f)))
 return out
if __name__=='__main__':
 for i,z,rows in byform():
  if z[1]!=1:continue
  J,Uq,d,Q,E,Y,V=data(z)
  counts=[]
  for ks,ch in rows:
   F=forced(ks,V);A=options(E,F);counts.append((sum(len(a)>1 for a in A),__import__('math').prod(map(len,A))))
  print(i,len(rows),counts)
