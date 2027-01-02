from actual_tests import *
def gauged_labels(S):
 GL3=[M for M in itertools.product(range(1,8),repeat=3)if rank(M)==3]
 GL2=[M for M in itertools.product(range(1,4),repeat=2)if rank(M)==2]
 for P in GL3:
  for Q in GL2:
   Z=set()
   for a in S:
    x=sum(((a>>(2*i))&1)<<i for i in range(3));y=sum(((a>>(2*i+1))&1)<<i for i in range(3))
    z=[Blin([x,y],j)for j in Q];z=[Blin(P,j)for j in z]
    Z.add(sum(((z[j]>>i)&1)<<(2*i+j)for i in range(3)for j in range(2)))
   yield Z
if __name__=='__main__':
 R=(7,42,45);U=(9,38,47);m,T,_=construction(R,U);Y,_=search();Q=T+Y
 for A,d,tag in [(unit(1),1,'naive')]+[(lambda a,b:(a,b,str(f)))(*load(f))for f in sorted(Path('.').glob('3x2x*.json'))]:
  Z=Counter()
  for labs in gauged_labels(set(a for a,b,c in A)):
   missing=[(a,b,c)for a,b,c in Q if a not in labs]
   dims=[rank((x>>(j*m))&((1<<m)-1)for a,b,c in missing for x in [b if d0==2 else c]for j in range(d0))for d0 in [2,3]]
   Z[tuple(dims)]+=1
  print(tag,'missing labels ranks, all GL3xGL2',sorted(Z.items()))
