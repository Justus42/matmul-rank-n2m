from universal import *
import random
class LBasis:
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

def complete_rows(rows,m,tag):
 o=len(rows);O=[(aform(fr[0],1)^aform(fr[1],2),z[1]|(z[0]<<m))for fr,z in rows]
 D=[[(fr[c],z[c])for fr,z in rows]for c in range(3)]
 full=LBasis()
 for v in [ten(P,x,m)for U in D for P,x in U]+[ten(fr[0],z[1],m)for fr,z in rows]:full.add(v)
 gap=3*m-full.n
 for P in (1,2,4):
  for i in range(m):
   x=1<<i;v=ten(P,x,m)
   if full.add(v):D[0].append((P,x))
 assert full.n==3*m
 A=O[:];pr=(1,2,3)
 for c in range(3):
  G=LBasis();U=[]
  for P,x in D[c]:
   v=ten(P,x,m)
   if G.add(v):U.append((P,x))
  for d in range(3):
   if c==d:continue
   psi=next(v for v in (1,2,3)if not ((v&pr[d]).bit_count()%2));e0=3-c-d;beta=next(v for v in (1,2,3)if (v&pr[c]).bit_count()%2 and not (v&pr[e0]).bit_count()%2)
   for P,x in U:A.append((aform(P,psi),(x<<m if beta&1 else 0)|(x if beta&2 else 0)))
 def prod(a,bb):return sum(bb<<(2*m*j)for j in range(6)if a>>j&1)
 C=LBasis();Q=[]
 for a,bb in A:
  if C.add(prod(a,bb)):Q.append((a,bb))
 assert Q[:o]==O
 W=[C.coord(sum(1<<((2*i+j)*2*m+m*j+k)for j in range(2)))for i in range(3)for k in range(m)];assert all(x is not None for x in W)
 T=[(a,bb,sum(((v>>j)&1)<<i for i,v in enumerate(W)))for j,(a,bb)in enumerate(Q)];brent(T,m)
 print('genuine model',tag,'m,r,Ω,added gap',m,len(T),o,gap,flush=True)
 return T

def input_data(VS):
 E,b=states(VS);c,sig,ba,m,o,X,frames=realization(E,b);assert c==sig==0 and ba==b
 rows=[(fr,[X[2*j],X[2*j+1],X[2*j]^X[2*j+1]])for j,(fr,f)in enumerate(frames)]
 return b,m,o,rows,frames
if __name__=='__main__':
 b,m,o,rows,frames=input_data([(4,0),(2,1)]);T=complete_rows(rows,m,'mixed mult');
 O,Pi,Y,I,D,L,*_=data(T,m);Dsum=basis(sum(D,[]));Ccols=[red(ten(row[0][0],row[1][1],m),Dsum)for row in O];print("data",len(O),o,rank(Ccols),len(L),b,len(Dsum),sum(map(rank,D)));assert rank(Ccols)==o and len(L)==b and len(Dsum)==sum(map(rank,D))
 (PTH/'mixed-mult.json').write_text(json.dumps({'m':m,'terms':T}));
