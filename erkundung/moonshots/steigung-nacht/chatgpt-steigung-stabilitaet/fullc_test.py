from c_completion2 import *
from actual_tests import load
from all_width1 import fromC
def vf(Q,m):
 V0=[]
 for a,b,c in Q:
  p=sum(((a>>(2*i))&1)<<i for i in range(3));q=sum(((a>>(2*i+1))&1)<<i for i in range(3))
  if cross(p,q):
   V0.extend([sum(((c>>(i*m+j))&1)<<(i*2*m+k*m+j)for i in range(3)for j in range(m))for k in range(2)])
  else:
   cc=int(bool(p))+2*int(bool(q))
   V0.append(sum(((c>>(i*m+j))&1)<<(i*2*m+k*m+j)for i in range(3)for j in range(m)for k in range(2)if cc>>k&1))
 return V0
if __name__=='__main__':
 Q,L=completeC();m=8
 V=vf(L,m);print('full hypothetical V rank',rank(V),'K_C dimension',len(Bker(V)))
 assert rank(V)==48
 Cprod=[ten(a,c,3*m)for a,b,c in L];print('C full target intersection',rank(Cprod)+16-rank(Cprod+targetC(m)))
 # L has B=0 in virtual slots; B raw spaces unchanged. C raw all completed.
 compare(L,m,L,m,'full C/B fragment End')
 for f in sorted(Path('.').glob('3x2x*.json')):
  A,d=load(f)
  for X,n,W,e in [(A,d,L,m),(L,m,A,d)]:print(f,n,e,'hom B / reverse C',len(rawhom(X,n,W,e,2)),len(rawhom(W,e,X,n,3)))
 print('full C width1 maps to any rank6',sum(fromC(L,m,f)is not None for f in range(1,256)))
