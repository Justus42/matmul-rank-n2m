from line_cut import *
def coord(U,x):
 D={}
 for i,y in enumerate(U):
  h=1<<i
  while y:
   j=y.bit_length()-1
   if j in D:z,k=D[j];y^=z;h^=k
   else:D[j]=y,h;break
 h=0
 while x:
  j=x.bit_length()-1
  if j not in D:return None
  y,k=D[j];x^=y;h^=k
 return h
def get(T,m,v):
 A,R,V=cut(T,m,v);n=m-1;U=[(a,b)for a in range(1,64)for b in V[a]]
 P=[prod(a,b,n)for a,b in U];K=fk(P);C=[0]*len(U)
 for i in range(3):
  for j in range(n):
   target=(1<<j)<<(2*n*(2*i));target^=(1<<(n+j))<<(2*n*(2*i+1))
   h=coord(P,target);assert h is not None
   for k in range(len(P)):
    if h>>k&1:C[k]|=1<<(i*n+j)
 G={a:[]for a in range(1,64)}
 for i,(a,b) in enumerate(U):G[a].append((sum(((k>>i)&1)<<j for j,k in enumerate(K)),C[i],b))
 return n,U,K,C,G
def summary(T,m,v):
 n,U,K,C,G=get(T,m,v)
 print('v',v,'Kdim',len(K),'initial cost',sum(rank(c for k,c,b in X)for X in G.values()))
 for a,X in G.items():
  if any(k for k,c,b in X): print(a,len(X),'kernel rank',rank(k for k,c,b in X),'rankC',rank(c for k,c,b in X),'ks',[k for k,c,b in X])
if __name__=='__main__':
 m,T=load('s0.json');d,v=json.load(open('line-cuts.json'))[0];summary(T,m,v)
