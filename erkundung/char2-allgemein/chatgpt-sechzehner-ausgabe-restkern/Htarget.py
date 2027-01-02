import verify as B
from itertools import product
import json
from actual import ten,Bker

def Hdata(T,m):
 O=[];Om=[];Z=[];D=[[]for _ in range(3)];Y=[[],[],[]]
 for i,(a,b,c) in enumerate(T):
  p=sum(((a>>(2*j)&1)<<j)for j in range(3));q=sum(((a>>(2*j+1)&1)<<j)for j in range(3));x=b>>m;y=b&((1<<m)-1);row=[(p,x),(q,y),(p^q,x^y)];Z.append(sum(ten(P,z,m)<<(3*m*d)for d,(P,z)in enumerate(row)))
  for d,(P,z)in enumerate(row):D[d].append(ten(P,z,m))
  if p and q and p!=q:O.append(row);Om.append(i)
  else:Y[next(d for d,(P,z)in enumerate(row)if not P)].append(i)
 o=len(O);v=B.rank(Z);sig3=sum(v-B.rank(D[c])-len(Y[c])for c in range(3));sf=B.rank([ten(a,b,2*m)for a,b,c in T])==len(T)
 G={(P,c):B.basis(row[c][1]for row in O if row[c][0]==P)for P in range(1,8)for c in range(3)}
 L=Bker([sum(x<<((3*(P-1)+c)*m)for c,(P,x)in enumerate(row))for row in O]);b=len(L)
 H={(P,c):B.basis(B.xor(row[(c+1)%3][1]for i,row in enumerate(O)if row[c][0]==P and lam>>i&1)for lam in L)for P in range(1,8)for c in range(3)}
 U={(P,c):B.basis(sum(((lam>>i)&1)<<j for j,lam in enumerate(L))for i,row in enumerate(O)if row[c][0]==P)for P in range(1,8)for c in range(3)}
 HS=[B.basis(ten(P,x,m)for P in range(1,8)for x in H[P,c])for c in range(3)]
 Hs=sum(map(len,H.values()));S=sum(map(len,U.values()));Hright=B.rank(sum(H.values(),[]));Hsr=B.rank(sum(HS,[]));D_O=[ten(P,x,m)for row in O for P,x in row];Delta=sum(map(len,G.values()))-B.rank(D_O)
 print('m,r,σ3,Delta,b,S,Hs,Hright,Htensor,Hcolors',m,len(T),sig3,Delta,b,S,Hs,Hright,Hsr,list(map(len,HS)))
 if sf and sig3==0:
  assert all(len(H[P,c])==len(U[P,c])for P,c in H)
  assert Hs==S==sum(map(len,HS))
  for P in range(1,8):assert B.rank(sum((H[P,c]for c in range(3)),[]))==sum(len(H[P,c])for c in range(3))
 return H,HS,G,L,O,Om,Y
if __name__=='__main__':
 for tag,m,T in B.load():Hdata(T,m)
 J=json.load(open('actual_pair_witness.json'));Hdata(J['terms'],J['m'])
if __name__=='__main__':
 for tag,m,T in B.load():
  H,HS,G,L,O,Om,Y=Hdata(T,m);M=[]
  for c,d in [(1,2),(0,2)]:
   Mc=[]
   for P in [1,2,4]:
    for lam in L:
     x=B.xor(row[(c+1)%3][1]for i,row in enumerate(O)if row[c][0]==P and lam>>i&1)^B.xor(row[(d+1)%3][1]for i,row in enumerate(O)if row[d][0]==P and lam>>i&1);Mc.append(x)
   M.append(Mc)
  print('normal moment ranks each/total',list(map(B.rank,M)),B.rank(sum(M,[])))
