from stable_half import *
def lin_solve(rows,n,rng):
 D={}
 for x,b in rows:
  while x:
   i=x.bit_length()-1
   if i in D:y,c=D[i];x^=y;b^=c
   else:D[i]=x,b;break
  if not x and b:return None
 v=rng.randrange(1<<n)&~sum(1<<i for i in D)
 for i,(a,b) in sorted(D.items()):
  if ((a&v).bit_count()%2)^b:v|=1<<i
 assert all((x&v).bit_count()%2==b for x,b in rows)
 return v

def chain_test(F,G,m):
 # Find polynomial kernel v0 + v1 t + ... + vm t^m, using block Toeplitz equations. If coefficients independent, gives canonical shift.
 # F,G lists of m+1 columns. Solve Fv0=0, Fvi=Gv(i-1), Gvm=0.
 d=m+1
 rows=[]
 for i in range(m+2):
  for k in range(m):
   row=0
   if i<=m:row^=sum(((x>>k)&1)<<(i*d+j)for j,x in enumerate(F))
   if i>0:row^=sum(((x>>k)&1)<<((i-1)*d+j)for j,x in enumerate(G))
   rows.append(row)
 K=null(rows,d*d)
 if len(K)!=1:return None
 V=[(K[0]>>(i*d))&((1<<d)-1)for i in range(d)]
 if rank(V)!=d:return None
 # canonical: vi arranged so Fv0=0, Gvm=0, Fv_i = Gv_{i-1} basis
 Q=[Blin(F,V[i])for i in range(1,d)]
 assert rank(Q)==m
 return V,Q

def search():
 rng=random.Random(23);m=8
 for it in range(1000):
  colors=[1]*3+[2]*3+[3]*3
  C=[rng.randrange(1,1<<m)for i in colors]
  U=[ten(c,d,m)for c,d in zip(colors,C)]
  if rank(U)!=9:continue
  B=[lin_solve([(u,int(j==k))for k,u in enumerate(U)],2*m,rng)for j in range(9)]
  D=[quotient(c<<4,b,m)>>(6*m)for c,b in zip(colors,B)]
  if rank(D)!=9:continue
  FGs=[(h,[contract(x,h,m)for x in D])for h in range(1,8)]
  for h,F in FGs:
   for k,G in FGs:
    if h>=k or rank(F)<m or rank(G)<m:continue
    v=chain_test(F,G,m)
    if v:
     print('Y partial with exact diagonal pairing',it,'C',C,'B',B,'F/G',h,k,'chain',v)
     return list(zip([c<<4 for c in colors],B,[x<<(2*m)for x in C])),(h,k,v)
 raise AssertionError('no Y found')
if __name__=='__main__':search()
