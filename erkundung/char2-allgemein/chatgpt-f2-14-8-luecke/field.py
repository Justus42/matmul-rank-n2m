def mul(a,b):
 c=0
 while b:
  if b&1:c^=a
  a<<=1
  if a&128:a^=131
  b>>=1
 return c
def inv(a):
 assert a
 r=1
 for _ in range(126):r=mul(r,a)
 return r
def fbas(xs):
 B={}
 for v in xs:
  v=list(v)
  for i in sorted(B):
   if v[i]:
    a=v[i];v=[x^mul(a,y) for x,y in zip(v,B[i])]
  if any(v):
   i=next(i for i,x in enumerate(v) if x);a=inv(v[i]);B[i]=[mul(a,x) for x in v]
 return B
def fred(v,B):
 v=list(v)
 for i in sorted(B):
  a=v[i]
  if a:v=[x^mul(a,y) for x,y in zip(v,B[i])]
 return v
def ker_col(cols):
 B={};out=[]
 for i,x in enumerate(cols):
  m=1<<i
  while x:
   j=x.bit_length()-1
   if j in B:y,n=B[j];x^=y;m^=n
   else:B[j]=(x,m);break
  if not x:out.append(m)
 return out
