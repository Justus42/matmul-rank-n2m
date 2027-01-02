from base import *
# F4 with w^2=w+1, 0,1,w=2,w^2=3
def mul(a,b):
 c=(a if b&1 else 0)^((a<<1)if b&2 else 0)
 return c^7 if c&4 else c
def fx(v):return [(v>>(2*i))&3 for i in range(4)]
def dot2(a,b):return (a&b).bit_count()%2
# all frame constraints on z in F4^3 with p.z = w * omega, q.z=w
FRAME=[]
for n,(p,q,r)in FR:
 E=[]
 for x in range(256):
  z=fx(x);w=z[3]
  if xor(z[i]for i in range(3)if p>>i&1)==mul(2,w) and xor(z[i]for i in range(3)if q>>i&1)==w:E.append(x)
 assert len(E)==16
 FRAME.append(basis(E))
# equations unknown g_{P,c} each 3x4 F4 linear matrix; binary unknowns
N=21*3*4*2
R=[];rhs=[]
def form(P,c,a,z):
 # returns bit rows for a·g_{P,c}(z)
 rows=[0,0];off=(((P-1)*3+c)*3)*4*2
 for j in range(3):
  if not a>>j&1:continue
  for i,v in enumerate(z):
   for b in range(2):
    z0=mul(1<<b,v);k=off+(j*4+i)*2+b
    for u in range(2):
     if z0>>u&1:rows[u]^=1<<k
 return rows
for (n,(p,q,r)),E in zip(FR,FRAME):
 l=next(a for a in range(1,8)if not dot2(a,p)and dot2(a,r));l2=next(a for a in range(1,8)if not dot2(a,q)and dot2(a,r))
 for z in E:
  x=fx(z);f0=form(p,0,n,x);f1=form(q,1,n,x);f2=form(r,2,n,x)
  for i in range(2):R+=[f0[i]^f2[i],f1[i]^f2[i]];rhs+=[0,0]
  f0=form(p,0,l,x);f1=form(q,1,l2,x);f2=form(r,2,l^l2,x)
  for i in range(2):R.append(f0[i]^f1[i]^f2[i]);rhs.append((x[3]>>i)&1)
rr=rank(R);ra=rank(r|(v<<N) for r,v in zip(R,rhs));print('F4 normal compatible class extraction',len(R),N,rr,ra)

assert rr==ra==228
sol=next(v&((1<<N)-1)for v in null([r|(v<<N) for r,v in zip(R,rhs)],N+1)if v>>N&1)
assert all((r&sol).bit_count()%2==v for r,v in zip(R,rhs))
def g(P,c,z):
 off=(((P-1)*3+c)*3)*4*2
 return [xor(mul((sol>>(off+2*(j*4+i)))&3,z[i])for i in range(4))for j in range(3)]
def dt(P,v):return xor(v[i]for i in range(3)if P>>i&1)
def add(a,b):return [x^y for x,y in zip(a,b)]
count=0
for n,(p,q,r) in FR:
 for x in range(256):
  z=fx(x);w=z[3]
  if dt(p,z)!=mul(2,w)or dt(q,z)!=w:continue
  a,b,c=g(p,0,z),g(q,1,z),g(r,2,z);assert dt(n,a)==dt(n,b)==dt(n,c)
  u=add(a,c);v=add(b,c)
  # independently solve in p,r and q,r outer bases instead of using the coefficient extractor
  gamma=next(g0 for g0 in range(4)for alpha in range(4) if u==[ (alpha if p>>i&1 else 0)^(g0 if r>>i&1 else 0) for i in range(3)])
  gamma1=next(g0 for g0 in range(4)for beta in range(4) if v==[(beta if q>>i&1 else 0)^(g0 if r>>i&1 else 0)for i in range(3)])
  assert gamma^gamma1==w;count+=1
assert count==672
print('explicit F4 lift verified on every local state:',count)
# six-point extension check for class-kernel lemma C_P
for P in range(1,8):
 Q=[q for q in range(1,8)if q!=P];Nout=[n for n in range(1,8)if dot2(n,P)];assert len(Nout)==4 and xor(Nout)==0
 R0=[sum(1<<j for j,q in enumerate(Q)if not dot2(n,q))for n in Nout]
 U=null(R0,6);Z0=[sum(dot2(1<<i,q)<<j for j,q in enumerate(Q))for i in range(3)]
 assert canonical(U)==canonical(Z0)
print('class-kernel six-point extension: 7/7 exact')
