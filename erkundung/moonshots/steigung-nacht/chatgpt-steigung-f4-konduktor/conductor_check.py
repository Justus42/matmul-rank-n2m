"""Finite 42-label conductor and width-independent multiplication test."""
from check import *
def conductor(labels):
 l,b,N,Q,Mf=functions(labels)
 g=[]
 # fixed identities: g*l_i=sum matrix coefficients l_j*n_k
 mats=[[2,0,0,0,1,1,0,1,0],[1,0,1,2,0,1,1,0,0],[1,1,0,1,0,0,3,1,0]]
 PS=[prod(x,y)for x in l for y in N]
 rhs=[gflin(PS,en(c))for c in mats]
 for j in range(len(labels)):
  i=next(i for i,f in enumerate(l)if val(f,j))
  a=mc(val(rhs[i],j),iv(val(l[i],j)));g.append(a)
  assert all(val(rhs[i],j)==mc(a,val(l[i],j))for i in range(3))
 G=en(g)
 return l,b,N,Q,Mf,G
l,b,N,Q,Mf,G=conductor(A);C=N+[G]
P=[prod(x,y)for x in l for y in N]
M0=[prod(x,y)for x in N for y in C]
assert gf_rank(C)==4 and gf_rank(P)==8
assert gf_rank(M0)==gf_rank(Mf)==gf_rank(M0+Mf)==9
assert gf_rank(P+[prod(x,G)for x in l])==8
# All 12 products N x C: kernel exactly three antisymmetric pairs.
ker=gfker(M0);alt=[(1<<(2*(4*i+j)))^(1<<(2*(4*j+i)))for i in range(3)for j in range(i+1,3)]
assert gf_rank(ker)==gf_rank(ker+alt)==3
print("42 labels: C dim 4, P dim 8, N*C=M dim 9; exactly 3 alternating relations")

def prof(cols,t,lab):
 l,b,N,Q,Mf,G=conductor(lab);C=N+[G]
 W=[en([(x>>i)&1 for x in cols])for i in range(t)]
 assert gf_rank(W)==t
 rk=lambda Fs:gf_rank(prod(x,w)for x in Fs for w in W)
 v,c,mm,ff=rk(N),rk(C),rk(Mf),rk(Q+Mf)
 deltaM=9*t-mm;delta=15*t-ff;s=3*t-v
 assert 3*(4*t-c)<=deltaM+s
 assert 3*c>=9*t+v-delta
 return v,c,mm,ff
assert prof([1]*42,1,A)==(3,4,9,15)
# counterprobes to throwing away either slack
v,c,mm,ff=prof([1],1,[A[0]])
assert 3*(4-c)>9-mm and c<4
print("counterprobe single-label",v,c,mm,ff,"normal slack necessary")
ix=[i for i,a in enumerate(A)if cross(a&7,a>>3)==1]
v,c,mm,ff=prof([1]*len(ix),1,[A[i]for i in ix])
assert c<4 and v==1
print("counterprobe whole normal group",v,c,mm,ff,"mixed deficit necessary")
rng=random.Random(434350); cnt=0
for t in range(1,9):
 for tr in range(250):
  cols=[rng.randrange(1<<t)for _ in range(42)]
  if rank(cols)!=t:continue
  prof(cols,t,A);cnt+=1
print("binary multichannel random tests",cnt)

# Real Brent check of the new inequalities (frames as in first report).
def actual(T,m):
 assert brent(T,m)
 labels=[sum((a>>(2*i+j)&1)<<(i+3*j)for i in range(3)for j in range(2))for a,b,c in T]
 om=[i for i,p in enumerate(normal_labels(labels))if p]
 labs=[labels[i]for i in om]
 lo,bo,N,Q,Mf,G=conductor(labs)
 U=[bits(x,len(om))for x in Bker([T[i][2]for i in om])];u=len(U)
 Ubase=gfbase(U)
 W=gfker([sum(gf_red(val(x,i)<<(2*i),Ubase)<<(2*len(om)*j)for j,x in enumerate(N))for i in range(len(om))]);t=len(W)
 rk=lambda Fs:gf_rank(prod(x,w)for x in Fs for w in W)
 v,c,f,mm=rk(N),rk(N+[G]),rk(Q+Mf),rk(Mf)
 delta=15*t-f
 assert 3*(4*t-c)<=9*t-mm+3*t-v
 # verify all parameters and old frame inequalities (prints exact profile)
 K,u2,L,M,t2,eta,D=frame(T,m,'new conductor')
 assert u==u2 and t==t2
 assert K<=13*(D-u)+6*eta+f-v
 assert 15*K<=195*D-210*u+30*M-36*t-4*v+45*eta+7*delta
 print("normal conductor actual t,v,c,delta",t,v,c,delta)
T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open(HERE/'s0.json'))]
actual(T,16)
TT,m=moving();actual(TT,m)
a,b,c=TT[0];assert not brent([(a,b,c^1)]+TT[1:],m)
print("corrupt Brent rejected")
# a real nonminimal positive-t probe: triple a rank-two term, sum unchanged in F2.
i=next(i for i,(a,b,c) in enumerate(T)if cross(sum((a>>(2*j)&1)<<j for j in range(3)),sum((a>>(2*j+1)&1)<<j for j in range(3))))
actual(T+[T[i],T[i]],16)
