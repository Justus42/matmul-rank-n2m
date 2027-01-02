from check import *
from framebase import gadget
from q_models import complete
from functools import reduce
XOR=lambda xs:reduce(int.__xor__,xs,0)
def run(T,m,tag):
 assert brent(T,m);r=len(T);k=5*m-r;assert rank(ten(a,b,2*m)for a,b,c in T)==r
 DD=[[],[],[]];P=[];O=[];Y=[[],[],[]];rows=[]
 for i,(a,b,c) in enumerate(T):
  p=sum((a>>(2*j)&1)<<j for j in range(3));q=sum((a>>(2*j+1)&1)<<j for j in range(3));x=b>>m;y=b&((1<<m)-1);row=[ten(p,x,m),ten(q,y,m),ten(p^q,x^y,m)];P.append(sum(v<<(3*m*j)for j,v in enumerate(row)));[DD[c].append(row[c])for c in range(3)]
  rows.append([ten(p,x,m),ten(p,y,m),ten(q,x,m),ten(q,y,m)])
  n=cross(p,q)
  if n:O.append((i,n,b))
  else:Y[0 if not p else 1 if not q else 2].append(i)
 V=basis(P);v=len(V);assert v==r-3*m;theta=sum(rank(d)for d in DD)-v;sig=[v-rank(DD[c])-len(Y[c])for c in range(3)];Vs=[ [Blin(V,h)for h in Bker([(d>>(3*m*c))&((1<<(3*m))-1)for d in V])]for c in range(3)];Vsum=rank(sum(Vs,[]));o=len(O)
 # Cubic graph polynomial conditions use rows A, B, C, D in increasing t degree.
 ds=[]
 for d in range(5):
  R=[]
  for t in range(d+4):
   for j in range(3*m):R.append(sum(sum(((row[k]>>j)&1)<<i for i,row in enumerate(rows))<<(r*(t-k))for k in range(4)if 0<=t-k<=d))
  dim=(d+1)*r-rank(R);ds.append(dim)
 assert ds[0]==0 and ds[1]==2*v-theta-Vsum and all(ds[j]==j*v-theta for j in range(2,5));cnt=[ds[1],ds[2]-2*ds[1],v-ds[2]+ds[1]];assert min(cnt)>=0
 tau=o-rank(ten(n,b,2*m)for i,n,b in O);ub=o-rank(b for i,n,b in O);assert tau+2*k<=ub
 print(tag,'v,theta,sigma3,rankSumV_c',v,theta,sum(sig),Vsum,'G indices1,2,3',cnt,'tauN,UB',tau,ub)
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];run(T,16,'actual79');T,m=complete('q_generic_seed13.json');run(T,m,'generic-q');T,m=complete('q_degree3_seed13.json');run(T,m,'degree3')
