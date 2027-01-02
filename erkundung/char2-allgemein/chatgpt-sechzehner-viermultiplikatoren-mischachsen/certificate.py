"""Exact GF(8) class-coefficient certificates; no search for witnesses."""
import gf8 as F
from base import FR
from itertools import combinations,product
BX=[(P,c)for P in range(1,8)for c in range(3)]
MS=('a','b','a2','b2')
def certificate(M,VS=None):
 # VS None = all frames in one relation block; otherwise one separate relation block per K4 sector
 sectors=[None] if VS is None else VS;nr=len(M)*len(sectors);N=21*3*nr;E=[]
 def g(B,L,z):return F.xor(z<<(3*nr*(3*BX.index(B)+i))for i in range(3)if L>>i&1)
 for n,fr in FR:
  a,b,_=fr;vals={'a':a,'b':b,'a2':F.mul(a,a),'b2':F.mul(b,b)}
  I=[len(M)*i+j for i,s in enumerate(sectors)if s is None or all((s[0]&P).bit_count()%2==(cc!=s[1])for cc,P in enumerate(fr))for j in range(len(M))]
  E.append([sum(F.val(z,j)<<(3*i)for j,i in enumerate(I))for z in F.ker([vals[M[i%len(M)]]for i in I])])
 hist=[]
 for it in range(12):
  rows=[];cl=[];inds=[]
  for (n,(p,q,r)),U in zip(FR,E):
   ep=next(i for i in range(1,8)if not(p&i).bit_count()%2 and(r&i).bit_count()%2);eq=next(i for i in range(1,8)if not(q&i).bit_count()%2 and(r&i).bit_count()%2);start=len(cl)
   for z in U:
    rows += [g((p,0),n,z)^g((r,2),n,z),g((q,1),n,z)^g((r,2),n,z)];cl.append(g((p,0),ep,z)^g((q,1),eq,z)^g((r,2),ep^eq,z))
   inds.append(list(range(start,len(cl))))
  B=F.base(rows);C=[F.red(x,B)for x in cl];new=[]
  for U,ids in zip(E,inds):new.append([F.lin(U,z)for z in F.ker([C[j]for j in ids])])
  hist.append((sum(map(len,E)),sum(map(len,new)),F.rank(C)))
  if sum(map(len,E))==sum(map(len,new)):break
  E=new
 return hist,F.rank(sum(E,[]))
if __name__=='__main__':
 for j in range(2,5):
  for M in combinations(MS,j):
   H,s=certificate(M);print('full',M,H,'remaining rank',s)
   if j==2:assert s==0 and sum(x[2]for x in H)==(1 if M in (('a','a2'),('b','b2')) else 3)
   if j==3 and M[:2]==('a','b'):assert s==0 and sum(x[2]for x in H)==4
   if j==4:assert s==4
 for c in range(3):
  S=[(v,c)for v in range(1,8)];H,s=certificate(MS,S);assert s==0;print('single central color',c,H)
 for n in range(1,8):
  H,s=certificate(MS,[(n,c)for c in range(3)]);assert s==0;print('single direction',n,H)
 for S in ([(4,0),(2,1)],[(4,0),(2,1),(3,2)]):
  H,s=certificate(MS,S);assert s==4*len(S);print('different colors and directions',S,H,'remaining rank',s)
