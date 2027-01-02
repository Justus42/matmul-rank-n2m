from k4_test import *
def model(F,tt):
 O=len(F);E=[(j,c,P,(1<<(2*j+c))if c<2 else 3<<(2*j),a)for j,(n,t,a) in enumerate(F)for c,P in enumerate(t)];K=[XOR([x for j,c,p,x,a in E if p==P and c==C and a>>i&1])for P in range(1,8)for C in range(3)for i in range(tt)];W=null(K,2*O);m=len(W);q=lambda x:sum(((x&w).bit_count()%2)<<j for j,w in enumerate(W));
 D=[basis(ten(p,q(x),m)for j,c,p,x,a in E if c==cc)for cc in range(3)];dp=rank(sum(D,[]));D0=rank([ten(p,q(x),m)for j,c,p,x,a in E]);C=[ten(t[0],q(1<<(2*j+1)),m)for j,(n,t,a)in enumerate(F)];cr=rank(sum(D,[])+C)-dp
 print('m,o,rD,Ds,cr,codim',m,O,dp,list(map(len,D)),cr,3*m-dp,'R if direct',O+2*sum(map(len,D)), 'theta',sum(map(len,D))-dp)
 # build actual Ω products and Y pair basis, exact target span, allow compression
 A=[]
 for j,(n,t,a) in enumerate(F):
  p,r=t[:2];aa=sum(((p>>i)&1)<<(2*i)|((r>>i)&1)<<(2*i+1)for i in range(3));b=q(1<<(2*j+1))|(q(1<<(2*j))<<m);A.append((aa,b))
 # choose rank1 path basis by actual endpoints. For Y slot missing c0, left vector inner from 1,2,3 whose eval at c0 zero; B chosen so exactly i path nonzero (third is nonzero but missing c0)
 V=[1,2,3]
 for c in range(3):
  DC=[];DD=[]
  for j,cc,p,x,a in E:
   if c!=cc:continue
   b=q(x);v=ten(p,b,m)
   if rank(DD+[v])>len(DD):DD.append(v);DC.append((p,b))
  for d in range(3):
   if d==c:continue
   l=next(v for v in V if (v&V[d]).bit_count()%2==0)
   # find right inner coefficient η whose alternating evaluation is 1 on c, 0 on remaining nonzero left color
   c2=3-c-d
   rr=next(v for v in V if ((v&((V[c]&1)<<1|V[c]>>1)).bit_count()%2)==1 and ((v&((V[c2]&1)<<1|V[c2]>>1)).bit_count()%2)==0)
   for p,b in DC:
    aa=sum(((p>>i)&1)*((l>>j)&1)<<(2*i+j)for i in range(3)for j in range(2));bb=(b if rr&1 else 0)|((b if rr&2 else 0)<<m);A.append((aa,bb))
 Dcols=[ten(a,b,2*m)for a,b in A];tar=[ten(1<<(2*i),1<<j,2*m)^ten(1<<(2*i+1),1<<(m+j),2*m)for i in range(3)for j in range(m)]
 print('actual AB list',len(A),'rank',rank(Dcols),'target rank',rank(Dcols+tar))
 if rank(Dcols)==rank(Dcols+tar):
  BB=basis(Dcols);idx=[Dcols.index(x)for x in []]; # reconstruct directly using coefficient solver
  from pathlib import Path
  # preserve original A/B pairs using independent selection
  cols=[];pairs=[]
  for col,p in zip(Dcols,A):
   if rank(cols+[col])>len(cols):cols.append(col);pairs.append(p)
  C=[0]*len(cols)
  for i,t in enumerate(tar):
   h=Bcoords(cols,t);assert h is not None
   for j in range(len(cols)):
    if h>>j&1:C[j]|=1<<i
  T=[(a,b,c)for (a,b),c in zip(pairs,C)if c];assert brent(T,m);print('TRUE R',len(T),'m',m,'ratio',len(T)/m,'saving',5*m-len(T));json.dump({'m':m,'terms':T},open('k4-actual.json','w'))
 return D
if __name__=='__main__':
 A=[[]]*4;B=[[1],[2],[4],[7]];t=3;s,r,F=univ(A,B,t);print('model',s,r);model(F,t)
