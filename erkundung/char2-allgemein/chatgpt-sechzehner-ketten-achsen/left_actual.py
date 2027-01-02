from left_blocks import *
from common import aform,coord,brent,data

def complete(Z,l):
 E=left_spaces(Z,l);c,sigma,ba,m,o,X,frames=realization(E,l+1);assert c==sigma==0 and ba==l+1
 rows=[(fr,[X[2*j],X[2*j+1],X[2*j]^X[2*j+1]])for j,(fr,f)in enumerate(frames)]
 return complete_rows(rows,m,l,'actual')
def complete_rows(rows,m,l,tag):
 o=len(rows)
 O=[(aform(fr[0],1)^aform(fr[1],2),z[1]|(z[0]<<m))for fr,z in rows]
 D=[[(fr[c],z[c])for fr,z in rows]for c in range(3)]
 full=basis([ten(P,x,m)for U in D for P,x in U]+[ten(fr[0],z[1],m)for fr,z in rows])
 gap=3*m-len(full)
 # grow V0 only in complement of class+path span, ensuring classes stay independent
 for P in (1,2,4):
  for i in range(m):
   x=1<<i;v=ten(P,x,m)
   if red(v,full):full=basis(full+[v]);D[0].append((P,x))
 assert len(full)==3*m
 A=O[:];pr=(1,2,3)
 for c in range(3):
  G=[];U=[]
  for P,x in D[c]:
   v=ten(P,x,m)
   if red(v,G):G=basis(G+[v]);U.append((P,x))
  for d in range(3):
   if c==d:continue
   psi=next(v for v in (1,2,3)if not ((v&pr[d]).bit_count()%2))
   e=3-c-d;beta=next(v for v in (1,2,3)if (v&pr[c]).bit_count()%2 and not (v&pr[e]).bit_count()%2)
   for P,x in U:A.append((aform(P,psi),(x<<m if beta&1 else 0)|(x if beta&2 else 0)))
 def prod(a,bb):return sum(bb<<(2*m*j)for j in range(6)if a>>j&1)
 C=[];Q=[];D0=[]
 for a,bb in A:
  v=prod(a,bb)
  if red(v,D0):D0=basis(D0+[v]);C.append(v);Q.append((a,bb))
 assert Q[:o]==O
 W=[coord(C,sum(1<<((2*i+j)*2*m+m*j+k)for j in range(2)))for i in range(3)for k in range(m)];assert all(x is not None for x in W)
 T=[(a,bb,sum(((v>>j)&1)<<i for i,v in enumerate(W)))for j,(a,bb)in enumerate(Q)];brent(T,m)
 O1,Pi,Y,I,D,L,*_=data(T,m);assert len(O1)==o and len(L)==l+1
 cl=basis(sum(D,[]));cl0=[red(ten(row[0][0],row[1][1],m),cl)for row in O1];assert rank(cl0)==o
 print('genuine left block',tag,l,'m,r,Ω,added gap,b',m,len(T),o,gap,len(L),'zero C factors',sum(c==0 for a,b,c in T))
 import json
 PTH0=__import__('pathlib').Path(__file__).parent
 assert json.loads(PTH0.joinpath(('left%d-%s.json'%(l,tag))).read_text())=={'m':m,'terms':[list(x)for x in T]}
 return T,m
if __name__=='__main__':
 for Z,l in [((0,1,2),1),((0,1,2,6,2,2),2)]:complete(Z,l)
