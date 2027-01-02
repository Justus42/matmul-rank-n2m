from conductor_cut import compress_products
from cuts import *
from cut2side import dfs
def paired_cut(T,m,U,H):
 U=basis(U);H=basis(H);assert len(U)==len(H);j=len(U)
 assert rank(sum(((u&h).bit_count()%2)<<k for k,h in enumerate(H))for u in U)==j
 N=null(U,m);W=null(H,m);q=len(N);assert len(W)==q
 P=[sum(((v>>i)&1)<<k for k,v in enumerate(N))for i in range(m)]
 Q=[xor(P[i]for i in range(m)if w>>i&1)for w in W];assert rank(Q)==q
 J=[xor(W[k]for k in range(q)if coord(Q,1<<i)>>k&1)for i in range(q)]
 def bmap(x):return sum(((x&v).bit_count()%2)<<i for i,v in enumerate(N))
 def cmap(x):return sum(((x&v).bit_count()%2)<<i for i,v in enumerate(J))
 PP=[(a,sum(bmap(x)<<(q*i)for i,x in enumerate(pieces(b,m,2))),sum(cmap(x)<<(q*i)for i,x in enumerate(pieces(c,m,3))))for a,b,c in T]
 brent(PP,q)
 # independent local column-space rank factorization
 RR=[]
 for a in range(1,64):
  L=[(b,c)for v,b,c in PP if a==v]
  D=[xor(b for b,c in L if c>>i&1)for i in range(3*q)];B=basis(D);C=[0]*len(B)
  for i,d in enumerate(D):
   v=coord(B,d)
   for k in range(len(B)):
    if v>>k&1:C[k]^=1<<i
  RR.extend((a,b,c)for b,c in zip(B,C))
 brent(RR,q)
 K=local(T);x,y,z=price(K,U,H,m)
 assert len(RR)==len(T)-x-y+z
 return q,len(RR),len(compress_products(PP,q)),(x,y,z)
def alltest():
 for tag in ('s0.json','k4-actual.json','mixed-mult.json'):
  m,T,K,B,C,P,Q=report(tag)
  a=B[0][0];b=C[0][0]
  best=None
  for x,U,S in B:
   for y,H,V in C:
    if x+y<a+b-1 or (best and best[0]==a+b):continue
    for u in U:
     if best and best[0]==a+b:break
     for h in H:
      if best and best[0]==a+b:break
      if (u&h).bit_count()%2:
       k=price(K,[u],[h],m);s=k[0]+k[1]-k[2]
       if best is None or s>best[0]:best=s,u,h
  if best:
   s,u,h=best;print(tag,'best sampled paired cut',s,paired_cut(T,m,[u],[h]),flush=True)
 if True:
  m,T=load('mixed-mult.json');K=local(T);R=[]
  for n,d in ((2,0),(3,1)):
   b,w,c,h,complete=dfs(K,m,n,d)
   print('216/1068 complete rank-two mode ledger',n,b,c,sorted(h.items()),complete,flush=True)
   assert complete
   x,y=w&((1<<m)-1),w>>m
   R.append([x,y])
  U,H=R
  # even if optimal side witnesses fail dual pairing, use a demonstrative exact two-sided cut
  if rank(sum(((u&h).bit_count()%2)<<i for i,h in enumerate(H))for u in U)<2:
   N=null(U,m);J=[]
   for i in range(2):
    v=next(1<<j for j in range(m)if sum((((1<<j)&u).bit_count()%2)<<k for k,u in enumerate(U))==1<<i) if any(sum((((1<<j)&u).bit_count()%2)<<k for k,u in enumerate(U))==1<<i for j in range(m)) else next(h for h in null([U[1-i]],m)if (h&U[i]).bit_count()%2)
    J.append(v)
   H=J
  print('216/1068 valid paired 2-cut',paired_cut(T,m,U,H),flush=True)
if __name__=='__main__':alltest()
