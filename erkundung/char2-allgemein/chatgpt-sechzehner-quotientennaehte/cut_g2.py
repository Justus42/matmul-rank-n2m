from itertools import permutations
from cut_opt import *
from density5_all import all_dense
def precompute(T,m):
 B={a:[]for a in range(1,64)}
 for i,(a,b,c)in enumerate(T):B[a].append((i,c))
 Hs=all_dense(T,m);out=[]
 for H in Hs:
  A=[]
  for a,V in B.items():
   C=[c for i,c in V];I=fi(H,C)
   for x in I:
    f=coord(C,x);assert f is not None
    F=sum(1<<i for j,(i,c)in enumerate(V)if f>>j&1);A.append((a,x,F))
  assert len(A)==7
  out.append((H,A))
 return out
def get_extras(T,m,v):
 A,R,V=cut(T,m,v);n=m-1
 P=[prod(a,b,n)for a,b in A];B={a:basis(b for p,b in A if p==a)for a in range(1,64)}
 E=[]
 for a in range(1,64):
  old=B[a][:];dim0=len(old)
  for b in V[a]:
   if rank(old+[b])>len(old):
    old=basis(old+[b]);u=coord(P,prod(a,b,n));assert u is not None
    E.append((a,b,u))
  assert len(old)==len(V[a])
 return E,A
def solve(R,r,n):
 D={}
 for x,y in zip(R,r):
  while x:
   k=x.bit_length()-1
   if k in D:
    z,t=D[k];x^=z;y^=t
   else:D[k]=x,y;break
  if not x and y:return None
 w=0
 for k,(x,y)in sorted(D.items()):
  if ((x&w).bit_count()%2)^y:w|=1<<k
 return w
def opt(T,m,v,HH):
 E,A0=get_extras(T,m,v);assert len(E)==2
 J=[ten(p,v,m)for p in (1,2,4)]
 ev=lambda x:sum(((x&t).bit_count()%2)<<j for j,t in enumerate(J))
 counts=Counter()
 for H,AA in HH:
  val=[ev(x)for x in H]
  if rank(val)!=3:counts['restrank<3']+=1;continue
  H1=[xor(x for j,x in enumerate(H)if z>>j&1)for z in fk(val)];assert len(H1)==2
  h0=[xor(x for j,x in enumerate(H)if coord(val,1<<i)>>j&1)for i in range(3)]
  A=[]
  for a,alpha,F in AA:
   r=ev(alpha);s=coord(H1,alpha^xor(h0[i]for i in range(3)if r>>i&1));assert s is not None
   delta=sum(((F&u).bit_count()%2)<<j for j,(aa,b,u)in enumerate(E))
   A.append((a,r,s,delta))
  for w1,w2 in permutations(range(1,4),2):
   R=[];rr=[]
   for a,r,s,delta in A:
    L=[w for w,(aa,b,u)in zip((w1,w2),E)if a==aa]
    rhs=s^(w1 if delta&1 else 0)^(w2 if delta&2 else 0)
    for k in null(L,2):
     R.append(sum(k<<(2*i)for i in range(3)if r>>i&1));rr.append((k&rhs).bit_count()%2)
   u=solve(R,rr,6);counts['linear tests']+=1
   if u is None:continue
   HH0=[h0[i]^xor(x for j,x in enumerate(H1)if u>>(2*i+j)&1)for i in range(3)]
   W=[xor(x for j,x in enumerate(H1)if w>>j&1)for w in (w1,w2)]
   def conv(x):return sum(proj((x>>(i*m))&((1<<m)-1),v,m)<<((m-1)*i)for i in range(3))
   N=[]
   for t,(a,b,c)in enumerate(T):
    cc=c^xor(HH0[i]for i in range(3)if ev(c)>>i&1)^xor(W[i]for i,(aa,b,u)in enumerate(E)if u>>t&1)
    assert ev(cc)==0
    N.append((a,A0[t][1],conv(cc)))
   for i,(a,b,u)in enumerate(E):N.append((a,b,conv(W[i])))
   brent(N,m-1);cost=sum(rank(c for aa,b,c in N if aa==a)for a in range(1,64))
   assert cost==74
   print('FOUND',v,cost,flush=True);json.dump({'m':m-1,'terms':N,'v':v},open('74er-found.json','w'));return True,counts
 return False,counts
if __name__=='__main__':
 m,T=load('s0.json');HH=precompute(T,m);E={int(v):d for v,d in json.load(open('exception-lines.json')).items()if d==2};H=Counter()
 for i,v in enumerate(sorted(E)):
  r,C=opt(T,m,v,HH);H.update(C)
  if r:break
  if i%100==0:print(i,H,flush=True)
 print('final',len(E),H)
