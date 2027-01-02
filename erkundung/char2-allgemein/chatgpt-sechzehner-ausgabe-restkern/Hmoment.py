from Htarget import *
def transport(T,m):
 O=[];D=[]
 for a,b,c in T:
  p=sum(((a>>(2*j)&1)<<j)for j in range(3));q=sum(((a>>(2*j+1)&1)<<j)for j in range(3));x=b>>m;y=b&((1<<m)-1);row=[(p,x),(q,y),(p^q,x^y)];D+=row
  if p and q and p!=q:O.append(row)
 K=B.null([ten(n,x,m)for P,x in D if P for n in range(1,8)if not(n&P).bit_count()%2],3*m);F=[B.cols([((G>>(m*i))&((1<<m)-1))for G in K for i in range(3)],m)][0]
 n=len(K);assert B.rank(F)==3*n
 return K,F,D,O
if __name__=='__main__':
 for tag,m,T in B.load():
  H,HS,G,L,O,Om,Y=Hdata(T,m);K,F,D,O=transport(T,m);J=B.basis(sum(H.values(),[]));P=lambda x:B.xor(F[i]for i in range(m)if x>>i&1)
  print('G n',len(K),'right residual',m-B.rank(F),'Hright',len(J),'F image',B.rank(P(x)for x in J),'pure residual',len(J)-B.rank(P(x)for x in J))
  for c in range(3):
   J=B.basis(x for (P0,d),U in H.items()if d==c for x in U);print('color',c,'Hright',len(J),'Fimage',B.rank(P(x)for x in J))
