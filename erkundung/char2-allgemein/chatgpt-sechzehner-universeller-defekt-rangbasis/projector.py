from common import *
def coeff(T,m):
 O,*_=data(T,m);Ns=[cross(row[0][0],row[1][0])for row in O];D=basis(ten(P,x,m)for row in O for P,x in row);d=len(D)
 B={(n,P):[coord(D,ten(P,next(x for Q,x in row if Q==P),m))for j,row in enumerate(O)if Ns[j]==n]for n in range(1,8)for P in range(1,8)if not (n&P).bit_count()%2};Q={};rows=[]
 for (n,P),W in B.items():
  assert all(x is not None for x in W)and rank(W)==len(W)
  for w in W:
   for h in null(W,d):rows.append(ten(w,h,d) if False else sum(h<<(d*i)for i in range(d)if w>>i&1))
  U=[sum(((x>>i)&1)<<j for j,x in enumerate(W))for i in range(d)];Q[n,P]=[coord(U,1<<i) if rank(U)==len(U)else None for i in []] # find dual rows using augmented coordinate solver
  # want h_i with h_i · W_j = delta_ij
  WW=[];ii=[]
  for j,u in enumerate(U):
   if rank(WW+[u])>len(WW):WW.append(u);ii.append(j)
  Q[n,P]=[sum(1<<j for k,j in enumerate(ii)if coord(WW,1<<i)>>k&1)for i in range(len(W))]
 for n in range(1,8):
  ps=[P for P in range(1,8)if not(n&P).bit_count()%2];r=len(B[n,ps[0]])
  for i in range(r):
   for j in range(r):rows.append(xor(sum(Q[n,P][i]<<(d*k)for k in range(d)if B[n,P][j]>>k&1)for P in ps))
 S=null(rows,d*d);print('projector base',d,'hom dimension',len(S),flush=True)
 def action(M,x):return xor((M>>(d*i))&((1<<d)-1)for i in range(d)if x>>i&1)
 Id=sum(1<<(i*d+i)for i in range(d));A=[Id]+S
 X={(n,P):[sum(coord(W,action(M,x))<<(len(W)*i)for i,x in enumerate(W))for M in A]for (n,P),W in B.items()}
 return d,A,B,X

def mult(x,y,d):return sum(xor((x>>(d*j))&((1<<d)-1)for j in range(d)if ((y>>(i*d+j))&1))<<(d*i)for i in range(d))
if __name__=='__main__':
 m,T=load('k4-actual.json');d,A,B,X=coeff(T,m)
 print('basis hom ranks', [rank((x>>(i*d))&((1<<d)-1)for i in range(d))for x in A])
 # compressed interaction algebra of S span
 D0=basis([x for x in A]+[mult(x,y,d)for x in A for y in A]);print('products span',len(D0))
 for j in range(5):
  U=basis(D0+[mult(x,y,d)for x in D0 for y in A]);print('algebra step',j,len(U));
  if len(U)==len(D0):break
  D0=U
