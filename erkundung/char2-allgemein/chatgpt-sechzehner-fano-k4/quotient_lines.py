from matroid_colour import *
def quotient(a,b,m):
 h=[0]*3;x=b&((1<<m)-1);y=b>>m
 for i in range(3):
  p=(a>>(2*i))&1;q=(a>>(2*i+1))&1
  h[i]=((x if p else 0)^(y if q else 0))|((y if p else 0)<<m)|((x if q else 0)<<(2*m))
 return sum(h[i]<<(3*m*i)for i in range(3))
def line_search(D,m):
 N=null(D,9*m);H={};C=Counter()
 for h in range(1,512):
  Q=[XOR((x>>(j*m))&((1<<m)-1)for j in range(9)if h>>j&1)for x in N]
  X=null(Q,m)
  if X:H[h]=X;C[len(X)]+=1
 # intersections, train count intersection multiplicity
 print('nonzero H directions',len(H),C)
 B={}
 for h,l in H.items():
  if len(l)>14:raise Exception('large X_h')
  for z in range(1,1<<len(l)):
   x=Blin(l,z);B.setdefault(x,[]).append(h)
 hist=Counter(rank(z)for z in B.values());print('line rank hist',hist)
 return [(x,hs)for x,hs in B.items()if rank(hs)>=3]
if __name__=='__main__':
 J=json.load(open('k4-actual.json'));m=J['m'];T=J['terms'];assert brent(T,m)
 D=basis(quotient(a,b,m)for a,b,c in T);print('D',len(D),m);Q=line_search(D,m);print('bad lines',Q[:10])
