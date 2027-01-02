from matroid_colour import *
def defect(T,m):
 O=len(T);N=[cross(t[0][0],t[1][0])for t in T];WM={};WMc={};D=[]
 for n in range(1,8):
  I=[j for j in range(O)if N[j]==n]
  for p in range(1,8):
   if (n&p).bit_count()%2:continue
   WM[n,p]=[next(x for q,x in T[j]if q==p)for j in I]
 P={p:basis(x for (n,q),L in WM.items()if q==p for x in L)for p in range(1,8)}
 V=[(p,x)for p,X in P.items()for x in X];K=Bker([ten(p,x,m)for p,x in V]);print('point def',len(K))
 for k in K:
  W={p:XOR(x for j,(q,x)in enumerate(V)if q==p and k>>j&1)for p in range(1,8)}
  for n in range(1,8):
   Q=[]
   for p in range(1,8):
    if (n&p).bit_count()%2 or not W[p]:continue
    v=Bcoords(WM[n,p],W[p]);
    if v is not None:Q.append((p,v))
   if rank(x for p,x in Q)<len(Q):print('direct defect obstruction',n,Q)
 return P,WM,K,V

def algebra(T,m):
 P,WM,K,V=defect(T,m);D=basis(ten(p,x,m)for p,X in P.items()for x in X);d=len(D);N={k:[Bcoords(D,ten(k[1],x,m))for x in X]for k,X in WM.items()};rows=[]
 # T preserves each subspace
 for key,cs in N.items():
  assert all(x is not None for x in cs) and rank(cs)==len(cs)
  for x in cs:
   for y in null(cs,d):rows.append(ten(x,y,d))
 # sum of transported T along each normal = zero
 for n in range(1,8):
  C=[N[n,p]for p in range(1,8)if not(p&n).bit_count()%2];r=len(C[0]);assert all(len(c)==r for c in C)
  if not r:continue
  # duals for each C: find y with y·C_j=δij
  Q=[]
  for cs in C:
   # C row coordinates for columns; solve with augmented basis and gaussian via Bcoords
   U=[sum(((x>>i)&1)<<j for j,x in enumerate(cs))for i in range(d)]
   Q.append([Bcoords(U,1<<i)for i in range(r)])
  for i in range(r):
   for j in range(r):rows.append(XOR(ten(cs[j],qs[i],d)for cs,qs in zip(C,Q)))
 S=null(rows,d*d);print('homogeneous colour projector system d,dim',d,len(S),'constraints',len(rows))
 return S,d,N
def cols(x,d):return [(x>>(i*d))&((1<<d)-1)for i in range(d)]
def mult(A,B,d):return sum(Blin(cols(A,d),x)<<(i*d)for i,x in enumerate(cols(B,d)))
def proj_check(S,d,N,tag):
 Id=sum(1<<(i*d+i)for i in range(d));A=[];C=[]
 for h in range(1<<len(S)):
  x=Id^Blin(S,h);assert all(Bcoords(cs,Blin(cols(x,d),y))is not None for cs in N.values()for y in cs)
  if mult(x,x,d)!=x:continue
  ok=True
  for n in range(1,8):
   G=[N[n,p]for p in range(1,8)if not(p&n).bit_count()%2];r=len(G[0]);
   if not r:continue
   M=[sum(Bcoords(cs,Blin(cols(x,d),y))<<(j*r)for j,y in enumerate(cs))for cs in G]
   if any(mult(a,b,r)for i,a in enumerate(M)for j,b in enumerate(M)if i!=j):ok=False;break
  if ok:A.append(x)
 aset=set(A)
 for i,x in enumerate(A):
  for y in A[:i]:
   if mult(x,y,d)or mult(y,x,d):continue
   z=Id^x^y
   if z in aset:C.append((x,y,z))
 print(tag,'affine',1<<len(S),'valid single colour projectors',len(A),'valid triples',len(C))
 return C

if __name__=='__main__':
 from gale_profile2 import load
 t=3;A=[[]]*4;B=[[1],[2],[4],[7]];_,_,F=univ(A,B,t);m,T=get_terms(F,t);S,d,N=algebra(T,m);assert not proj_check(S,d,N,'109')

def true_projectors(T,m):
 P,WM,K,V=defect(T,m);D=basis(ten(p,x,m)for p,X in P.items()for x in X);d=len(D)
 C=[basis(ten(p,x,m)for row in T for p,x in [row[c]])for c in range(3)];allc=sum(C,[]);assert rank(allc)==len(allc)==d
 mats=[]
 for c in range(3):
  vals=[]
  for y in D:
   h=Bcoords(allc,y);v=Blin(C[c],(h>>sum(map(len,C[:c])))&((1<<len(C[c]))-1));vals.append(Bcoords(D,v))
  mats.append(sum(v<<(i*d)for i,v in enumerate(vals)))
 S,dd,N=algebra(T,m);Id=sum(1<<(i*d+i)for i in range(d));assert all(Bcoords(S,x^Id)is not None for x in mats)
 assert XOR(mats)==Id and all(mult(x,y,d)==(x if i==j else 0)for i,x in enumerate(mats)for j,y in enumerate(mats))
 for x in mats:
  for n in range(1,8):
   G=[N[n,p]for p in range(1,8)if not(p&n).bit_count()%2];r=len(G[0]);
   if not r:continue
   M=[sum(Bcoords(cs,Blin(cols(x,d),y))<<(j*r)for j,y in enumerate(cs))for cs in G]
   assert all(mult(a,b,r)==(a if i==j else 0)for i,a in enumerate(M)for j,b in enumerate(M))
 print('actual positive colour projectors verified',list(map(len,C)))
if __name__=='__main__':
 J=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];O,w=load(J,16);true_projectors(O,w)
