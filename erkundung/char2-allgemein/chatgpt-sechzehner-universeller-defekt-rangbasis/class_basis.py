from common import *
# A label for a point P and a nonzero inner color psi. All allowed B vectors are linear.
def prod(a,b,m):return sum(b<<(2*m*j)for j in range(6)if a>>j&1)
def pf(a,b,m):
 p=sum((a>>(2*i)&1)<<i for i in range(3));q=sum((a>>(2*i+1)&1)<<i for i in range(3));x=b>>m;y=b&((1<<m)-1);return sum(ten(P,z,m)<<(3*m*d)for d,(P,z)in enumerate(((p,x),(q,y),(p^q,x^y))))
class LB:
 def __init__(self):self.D={};self.n=0
 def add(self,x):
  w=1<<self.n
  while x:
   i=x.bit_length()-1
   if i in self.D:
    v,u=self.D[i];x^=v;w^=u
   else:self.D[i]=(x,w);self.n+=1;return True
  return False
 def coord(self,x):
  y=0
  while x:
   i=x.bit_length()-1
   if i not in self.D:return None
   v,u=self.D[i];x^=v;y^=u
  return y

def calc(T,m,tag):
 brent(T,m);assert rank(prod(a,b,m)for a,b,c in T)==len(T)
 O,Pi,Y,I,D,L,*_=data(T,m);o=len(O);VP=basis(Pi);D=list(map(basis,D));Dsum=basis(sum(D,[]));theta=sum(map(len,D))-len(VP);sig1=o-(3*m-len(Dsum));Vfull=basis(sum([[x<<(3*m*c)for x in V]for c,V in enumerate(D)],[]));assert len(Vfull)==sum(map(len,D));
 Ltotal=0;Ysat=[];YR=LB();As=[]
 for P in range(1,8):
  for psi in (1,2,3):
   a=aform(P,psi);A=[pf(a,1<<i,m)for i in range(2*m)];W=fk([red(x,Vfull)for x in A]);U=fk([red(x,VP)for x in A]);assert all(not red(u,basis(W))for u in U);loss=len(W)-len(U);Ltotal+=loss;As.append(loss)
   for b in U:
    if YR.add(prod(a,b,m)):Ysat.append((a,b))
 fullY=sum(map(len,D))+len(Dsum);omin=len(T)-len(Ysat);new_sig=omin-(3*m-len(Dsum));assert new_sig==fullY-theta-len(Ysat)>=0 and new_sig<=Ltotal-theta<=20*theta and new_sig<=sig1
 # extend with original products; exact fixed-span optimum of number of rank2 A terms
 Q=Ysat[:]
 for a,b,c in T:
  if YR.add(prod(a,b,m)):Q.append((a,b))
 assert len(Q)==len(T)and sum(rank([sum((a>>(2*i+j)&1)<<i for i in range(3))for j in range(2)])==2 for a,b in Q)==omin
 # rebuild outputs via target product vectors
 W=[YR.coord(sum(1<<((2*i+j)*2*m+m*j+k)for j in range(2)))for i in range(3)for k in range(m)];assert all(x is not None for x in W)
 T1=[(a,b,sum(((v>>j)&1)<<i for i,v in enumerate(W)))for j,(a,b)in enumerate(Q)];brent(T1,m)
 print(tag,'m,r,theta,old sigma,new sigma,L,local losses',m,len(T),theta,sig1,new_sig,Ltotal,sorted(Counter(As).items()),flush=True)
 return T1
if __name__=='__main__':
 for tag in ('s0.json','k4-actual.json','left1-positive.json','left2-positive.json','c_positive.json','dual-shrink.json','normal-counter.json','normal-circuit.json','weight-counter.json','aug1.json','aug3.json','q-basis.json','q-basis2.json'):
  m,T=load(tag);calc(T,m,tag)
