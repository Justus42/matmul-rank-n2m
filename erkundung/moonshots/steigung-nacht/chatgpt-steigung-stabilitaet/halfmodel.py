from y_partial import *
from dual import *
def run():
 R=(11,51,56);U=(25,38,63);m,T,_=construction(R,U)
 Y,test=search();Q=T+Y
 assert all(not c>>2*m for a,b,c in T)
 assert all(a>>4 and c>>2*m for a,b,c in Y)
 DL=[quotient(a,b,m)for a,b,c in T];DR=[quotient(a,b,m)for a,b,c in Y]
 assert rank(DL+DR)==15
 print('DL rank, support pencil:',rank(DL),pencil(DL,m))
 S=basis(target(m)+[ten(a,b,2*m)for a,b,c in Q]);assert len(S)==39
 N=null(S,12*m);P=[]
 for a in range(1,64):
  equations=[XOR((s>>(i*2*m))&((1<<(2*m))-1)for i in range(6)if a>>i&1)for s in N]
  P.extend((a,b)for b in null(equations,2*m))
 SP=basis(ten(a,b,2*m)for a,b in P)
 def intdim(L,R):return rank(L)+rank(R)-rank(L+R)
 print('S dim',len(S),'saturated products rank',len(SP),'target intersection',intdim(SP,target(m)))
 for i in range(3):print('row',i,'intersection',intdim(SP,target(m)[i*m:(i+1)*m]))
 print('saturated labels',Counter(a for a,b in P))
 # actual partial tensor and its flattened projector
 U0=[];V0=[]
 for a,b,c in Q:
  p=sum(((a>>(2*i))&1)<<i for i in range(3));q=sum(((a>>(2*i+1))&1)<<i for i in range(3))
  if cross(p,q):
   U0.extend([ten(p,b,2*m),ten(q,b,2*m)])
   V0.extend([sum(((c>>(i*m+j))&1)<<(i*2*m+k*m+j)for i in range(3)for j in range(m))for k in range(2)])
  else:
   u=p or q;cc=int(bool(p))+2*int(bool(q))
   U0.append(ten(u,b,2*m));V0.append(sum(((c>>(i*m+j))&1)<<(i*2*m+k*m+j)for i in range(3)for j in range(m)for k in range(2)if cc>>k&1))
 P0=[Blin(U0,sum(((v>>i)&1)<<j for j,v in enumerate(V0)))for i in range(6*m)]
 assert rank(U0)==rank(V0)==rank(P0)==17
 assert all(Blin(P0,x)==x for x in U0)
 print('flat: slots',len(U0),'rank',rank(U0),'kernel',len(Bker(U0)),'projector rank',rank(P0))
 print('local pairing R/U',R,U,'sigma pure',pure(R),'pair',pair(R,U),'A×B/C independent',indep(Q,m,2),indep(Q,m,3))
 # C output relations on Omega exactly U
 assert set(basis(Bker([c for a,b,c in T]))) # simply rank check below
 print('C_O relation kernel',basis(Bker([c for a,b,c in T])))
 # DH on all included actual test sources of width <m (naive 1..7), self and direct sums of fragment
 for i in range(1,m):compare(unit(i),i,Q,m,'standard '+str(i)+' -> half');compare(Q,m,unit(i),i,'half -> standard '+str(i))
 compare(Q,m,Q,m,'half End')
 return Q,S,SP
if __name__=='__main__':run()
