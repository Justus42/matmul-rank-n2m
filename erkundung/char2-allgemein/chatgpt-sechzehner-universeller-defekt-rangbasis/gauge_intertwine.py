from projector import *
from itertools import product

def gl3():return [list(A)for A in product(range(1,8),repeat=3)if rank(A)==3]
def ap(A,x):return xor(a for i,a in enumerate(A)if x>>i&1)
def gauge(B,A):
 return {(cross(ap(A,p),ap(A,q)),ap(A,p)):W for (n,p),W in B.items()for q in [next(q for q in range(1,8)if q!=p and not(n&q).bit_count()%2)]}
def duals(W,d):
 U=[sum(((x>>i)&1)<<j for j,x in enumerate(W))for i in range(d)];WW=[];ii=[]
 for j,u in enumerate(U):
  if rank(WW+[u])>len(WW):WW.append(u);ii.append(j)
 return [sum(1<<j for k,j in enumerate(ii)if coord(WW,1<<i)>>k&1)for i in range(len(W))]

def hom(d,B,C):
 rows=[];Q={k:duals(W,d)for k,W in C.items()}
 for key,W in B.items():
  for w in W:
   for h in null(C[key],d):rows.append(sum(h<<(d*i)for i in range(d)if w>>i&1))
 for n in range(1,8):
  ps=[P for P in range(1,8)if not(n&P).bit_count()%2];r=len(B[n,ps[0]]);s=len(C[n,ps[0]])
  for i in range(s):
   for j in range(r):rows.append(xor(sum(Q[n,P][i]<<(d*k)for k in range(d)if B[n,P][j]>>k&1)for P in ps))
 return null(rows,d*d)
if __name__=='__main__':
 m,T=load('k4-actual.json');d,A,B,X=coeff(T,m);G=gl3();hist=Counter();H={};C0={}
 for A0 in G:
  C=gauge(B,A0);S=hom(d,B,C);hist[len(S)]+=1;H[tuple(A0)]=S
 print('hom dims',sorted(hist.items()),flush=True)
 # diagonal algebra cross products H(g,id)*H(id,g)
 S=A[1:];D0=basis([x for x in A]+[mult(x,y,d)for x in A for y in A]);
 for A0 in G:
  inv=tuple(coord(A0,1<<i)for i in range(3));S1=H[tuple(A0)];S2=H[inv];# H[inv] mapped into relative coordinate same basis (right gauge convention)
  C=[mult(x,y,d)for x in S2 for y in S1];C0[tuple(A0)]=basis(C)
 extra=rank(D0+sum(C0.values(),[]))-len(D0);print('all offdiagonal composition algebra extras',extra,'ranks histogram',Counter(map(len,C0.values())),flush=True)
 (PTH/'gauge_data.json').write_text(json.dumps({'G':G,'H':[H[tuple(A0)]for A0 in G],'D':d}))
