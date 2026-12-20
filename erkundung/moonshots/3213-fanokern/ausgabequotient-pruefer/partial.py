from intrinsic import bs,red
from source import *
def group_test(m,O,R,U,j,erase=False):
 V=list(bs(u&R[i] for i in range(3) if i!=j for u in U).values());d=len(V)
 if not d:return (0,0)
 normal=next(i for i in (4,5) if (j+1)>>(i-4)&1)
 X=[]
 for a in range(5):
  for v in V:
   z=evaluate(O,1<<(a if a<4 else normal),beta(j,v,m),group=j)
   if erase and a<4:z&=(1<<(2*m))-1
   X.append(z)
 Q=[sum(((x>>i)&1)<<k for k,x in enumerate(X)) for i in range(3*m)]
 B=sorted(bs(Q).items(),reverse=True)
 P=[]
 for a in range(16,32):
  form=lambda x:sum(x<<(d*i) for i in range(5) if a>>i&1)
  K=lin_kernel([red(form(1<<l),B) for l in range(d)])
  P.extend(form(k) for k in K)
 return len(B),rk(P)
if __name__=="__main__":
 O,R,U=construct(3,1,[])
 print("mixed m=3", [group_test(3,O,R,U,j) for j in range(3)])
 print("erase normal H in group 1 only",group_test(3,O,R,U,0,True))
 assert group_test(3,O,R,U,0)==(3,3) and group_test(3,O,R,U,0,True)==(3,2)
 for k,E in ((4,[1,2,4]),(3,[1,2,4,5,7,8]),(4,[1,2,4,5])):
  O,R,U=constructZ(13,k,E)
  x=[group_test(13,O,R,U,j) for j in range(3)]
  assert all(a==b for a,b in x)
  print(len(O),k,x)
