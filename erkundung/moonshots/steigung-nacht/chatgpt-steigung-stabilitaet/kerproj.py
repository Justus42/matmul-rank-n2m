from projector_test import *
def solve(rows,n):
 a=basis([x|(b<<n)for x,b in rows]); assert (1<<n)not in a
 # augmented bit top leads elimination with RHS pivots, instead keep rhs separate
 D={}
 for x,b in rows:
  while x:
   i=x.bit_length()-1
   if i in D:y,c=D[i];x^=y;b^=c
   else:D[i]=x,b;break
  if not x:assert not b
 v=0
 for i,(a,b) in sorted(D.items()):
  if ((a&v).bit_count()%2)^b:v|=1<<i
 assert all((x&v).bit_count()%2==b for x,b in rows)
 return v,len(D)
# E free, X=E+E, B_t as inner rows in two independent copies E.
# P on 2 outer rows only, rank 2d.
def construction(R,U):
 B,d,A,S=prodcols(R);m=2*d
 def ix(t,j,i,e):return (((t*2+j)*2+i)*d+e)
 rows=[]
 for i in range(2):
  for e in range(d):
   for out in range(2):
    for eo in range(d):
     eq=0
     for t,(p,q) in enumerate(frames):
      if B[t]>>eo&1:
       if p>>out&1:eq^=1<<ix(t,0,i,e)
       if q>>out&1:eq^=1<<ix(t,1,i,e)
     rows.append((eq,int(i==out and e==eo)))
 for u in basis(U):
  for i in range(2):
   for j in range(2):
    for e in range(d):rows.append((sum(1<<ix(t,j,i,e)for t in range(6)if u>>t&1),0))
 v,rr=solve(rows,24*d);assert rr==24*d
 C=[sum(((v>>ix(t,j,i,e))&1)<<(i*m+j*d+e)for i in range(2)for j in range(2)for e in range(d))for t in range(6)]
 B=[b|(b<<(m+d))for b in B]
 A=[((a&1)|((a>>2&1)<<1)|((a>>1&1)<<2)|((a>>3&1)<<3))for a in A]
 T=list(zip(A,B,C))
 # P acts on physical outer×inner×X. evaluate by definition.
 cols=[]
 for i in range(2):
  for j in range(2):
   for e in range(m):
    col=0
    for a,b,c in T:
     if c>>(i*m+e)&1:
      p=sum(((a>>(2*k+j))&1)<<k for k in range(2));col^=ten(p,b,2*m)
    cols.append(col)
 assert all(Blin(cols,x)==x for x in basis(cols));assert rank(cols)==2*d
 return m,T,cols

def rank1ker(m,cols):
 r=[];sizes=[]
 for p in (1,2,3):
  k=Bker([Blin(cols,ten(p,1<<j,2*m))for j in range(2*m)])
  sizes.append(len(k));r.extend(ten(p,b,2*m)for b in k)
 return (tuple(sizes),rank(r),4*m-rank(cols))
if __name__=='__main__':
 R=(7,42,45);U=(9,38,47)
 m,T,P=construction(R,U)
 print('free width',m,'local complement ranks',rank1ker(m,P))
