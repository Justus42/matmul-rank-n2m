from core import *
from duals import *
from ledger import *
ten=tensor
def local_terms(L,d,c,p1,p2):
 U=span(null(L,3*d));ks=keys(0,c);T=[];M={}
 for P in PTS:
  M[P]=[n for n in range(1<<d)if ten(P,n,d)in U]
  for n in M[P]:
   X=ten(P,n,d)
   for p,q in ((P,0),(0,P),(P,P)):
    T.extend([(p,q,X,0,0),(p,q,0,X,0)])
 for p,q in product(PTS,repeat=2):
  if p==q:continue
  for n in set(M[p])&set(M[q]):
   T.append((p,q,ten(p,n,d),ten(q,n,d),0))
 for p,q,t,N in ks:
  for n in range(1<<d):
   x=ten(p,n,d)^ten(N,1,d);y=ten(q,n,d)^ten(N,2,d)
   if x in U and y in U:T.append((p,q,x,y,t))
 for P,a,col,t in ((p1,1,0,1),(p2,2,c,2)):
  Q=next(q for q in PTS if cross(P,q)==a)
  rights=[[ten(P,n,d)^ten(Q,EPS[j],d)for n in range(1<<d)if ten(P,n,d)^ten(Q,EPS[j],d)in U]for j in range(3)]
  if col==0:
   for y,z in product(rights[1],rights[2]):T.append((0,P,y^z,y,t))
  elif col==1:
   for x,z in product(rights[0],rights[2]):T.append((P,0,x,x^z,t))
  else:
   for x,y in product(rights[0],rights[1]):T.append((P,P,x,y,t))
 return T,U,M
PTS=list(range(1,8))
def pr(x,d,f):return sum(dot((x>>(d*a))&((1<<d)-1),f)<<a for a in range(3))
def qstats(T,d,f):
 R=basis(prodv(p,q,pr(x,d,f),pr(y,d,f),3)for p,q,x,y,t in T)
 F=left_fibres(R,3)
 # actual allowable left fibers, not all rank-one products in enlarged span
 ff={}
 for p,q,x,y,t in T:
  l=p|(q<<3);a,b=pr(x,d,f),pr(y,d,f)
  ff.setdefault(l,[]).append(a|(b<<3))
 s=sum(rank(v) for v in ff.values())
 return len(R),s
if __name__=='__main__':
 for l in open('lift.txt'):
  if l.startswith('witness'):
   z=l.split();c=int(z[1]);t=int(z[3]);q=int(z[5]);alpha=int(z[7]);p1,p2=map(int,z[9].split(','));L=list(map(int,z[11:z.index('cap')]))
   if t==3:
    T,U,M=local_terms(L,2+q,c,p1,p2)
    print(c,t,q,alpha,p1,p2,L,'pure',M,'projected',qstats(T,2+q,4))
