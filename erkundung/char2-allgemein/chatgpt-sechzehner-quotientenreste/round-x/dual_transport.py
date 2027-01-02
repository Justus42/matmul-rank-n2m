from output_geometry import *
def cross(a,b):return ((a>>1&1)*(b>>2&1)^(a>>2&1)*(b>>1&1))|(((a&1)*(b>>2&1)^(a>>2&1)*(b&1))<<1)|(((a&1)*(b>>1&1)^(a>>1&1)*(b&1))<<2)
def moment(T,m):
 O,Pi,Y,Oidx,D,L,LL,M,A=data(T,m)
 # sigma3=0 needed for every mask. For general take intersection of kernels of all 21 masks corrections.
 E=[]
 for c in range(3):
  B=basis(Pi[i]for i in Y[c])
  for P in range(1,8):
   E.extend([red(xor(Pi[Oidx[j]]for j,row in enumerate(O)if row[c][0]==P and lam>>j&1),B) for lam in L])
 # compute valid coefficient channels by simultaneous constraints (one fixed lambda)
 C=[sum(E[(7*c+p)*len(L)+i]<<(9*m*(7*c+p))for c in range(3)for p in range(7))for i in range(len(L))]
 LL0=[xor(l for i,l in enumerate(L)if h>>i&1)for h in fk(C)]
 K=[];J=[]
 def Hp(P,c,l):return xor(row[(c+1)%3][1]for j,row in enumerate(O)if row[c][0]==P and l>>j&1)
 for l in LL0:
  R=[[Hp(P,c,l)^Hp(P,d,l)for P in (1,2,4)]for c,d in ((0,1),(0,2))]
  assert all(Hp(P,c,l)^Hp(P,d,l)==xor(R[k][j]for j in range(3)if P>>j&1)for k,(c,d)in enumerate(((0,1),(0,2)))for P in range(1,8))
  K.append(R);J+=sum(R,[])
 print('m,r,b,valid,right moment span',m,len(T),len(L),len(LL0),rank(J))
 rows=[];Ybad=Counter()
 for i,(a,b,c0)in enumerate(T):
  c=[(c0>>(j*m))&((1<<m)-1)for j in range(3)]
  v=[]
  for R in K:
   # polar offdiagonal: dot(C_i,M_j)+dot(C_j,M_i), ordered to vector
   for M0 in R:
    q=sum((((c[p]&M0[q]).bit_count()^(c[q]&M0[p]).bit_count())%2)<<j for j,(p,q)in enumerate(((1,2),(0,2),(0,1))))
    v.append(q)
  if i in Oidx:
   t=Oidx.index(i)
   assert v==[O[t][2][0]*((l>>t)&1)if j%2==0 else O[t][1][0]*((l>>t)&1)for j,l in enumerate([l for l in LL0 for _ in range(2)])]
  else:
   p=sum(((a>>(2*j)&1)<<j)for j in range(3));q=sum(((a>>(2*j+1)&1)<<j)for j in range(3));fr=(p,q,p^q);c0=fr.index(0)
   assert all((v[2*j] if c0==2 else v[2*j+1] if c0==1 else v[2*j]^v[2*j+1])==0 for j in range(len(LL0)))
   Ybad[c0]+=sum(x not in (0,p or q)for x in v)
  rows.append(sum(x<<(3*j)for j,x in enumerate(v)))
 # defining map on all output factors rank = rank coordinate functional rows
 F=[sum(((M0[q]>>i)&1)<<(p*m+i)|((M0[p]>>i)&1)<<(q*m+i)for i in range(m))for R in K for M0 in R for p,q in ((1,2),(0,2),(0,1))]
 print('dual output map rank',rank(F),'actual outputs',rank(rows),'Y not aligned',dict(Ybad))
 return K
if __name__=='__main__':
 for p in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','c_positive.json','dual-shrink.json'):
  m,T=load(p);moment(T,m)
