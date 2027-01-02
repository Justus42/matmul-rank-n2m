from base import *
from fast import *
from random import Random
def prod(a,b,m):return sum(b<<(2*m*j)for j in range(6)if a>>j&1)
def setup(T,m):
 R=basis(prod(a,b,m)for a,b,c in T)
 return R
def proj(x,v,m):
 k=v.bit_length()-1
 if x>>k&1:x^=v
 return (x&((1<<k)-1))|((x>>(k+1))<<k)
def cut(T,m,v):
 A=[(a,(proj(b>>m,v,m)<<(m-1))|proj(b&((1<<m)-1),v,m))for a,b,c in T]
 R=basis(prod(a,b,m-1)for a,b in A)
 V={a:fk([red(prod(a,1<<i,m-1),R)for i in range(2*(m-1))])for a in range(1,64)}
 return A,R,V
def main():
 m,T=load('s0.json');R=setup(T,m);B=[[red(1<<(2*m*j+c*m+i),R)for i in range(m)]for j in range(6)for c in range(2)]
 H=Counter();best=[]
 val=[0]*12;last=0
 for s in range(1,1<<m):
  v=s^(s>>1);i=(v^last).bit_length()-1;last=v
  val=[a^b[i]for a,b in zip(val,B)]
  d=12-rank(val);H[d]+=1
  if d>=4:best.append((d,v))
 print('line kernel hist',sorted(H.items()),'best',len(best),flush=True)
 M=Counter()
 for d,v in best:
  A,R,V=cut(T,m,v);ex=sum(map(len,V.values()))-len(R);M[d,ex]+=1
 print('saturation relations',sorted(M.items()),flush=True)
 json.dump(best,open('line-cuts.json','w'))
if __name__=='__main__':main()
