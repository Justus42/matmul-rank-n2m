from itertools import product

def rank(xs):
 b={}
 for x in xs:
  while x:
   i=x.bit_length()-1
   if i in b:x^=b[i]
   else:b[i]=x;break
 return len(b)

def t(p,x,n=6):return sum(x<<(n*i) for i in range(3) if p>>i&1)
def wedge(p,x):
 # x = A tensor F2^2
 a=[(x>>(2*i))&3 for i in range(3)]
 return sum(((a[j] if p>>i&1 else 0)^(a[i] if p>>j&1 else 0))<<(2*k) for k,(i,j) in enumerate([(0,1),(0,2),(1,2)]))

def productvec(p,q,x,y):return t(p,x)^(t(p,y)<<18)^(t(q,x)<<36)^(t(q,y)<<54)
def path(p,q,x,y):return t(p,x)^(t(q,y)<<18)^(t(p^q,x^y)<<36)
for active in [(1,1,1),(1,1,0)]:
 R=[];V=[];aligned=[]
 for p,q in product(range(8),repeat=2):
  if not p|q:continue
  for x,y in product(range(64),repeat=2):
   if not x|y:continue
   bits=[];ok=True
   for c,(v,w) in enumerate(zip((p,q,p^q),(x,y,x^y))):
    z=wedge(v,w);g=(1,2,3)[c]
    if z==0:bits.append(0)
    elif active[c] and z==g:bits.append(1)
    else:ok=False;break
   if not ok or sum(bits)%2:continue
   R.append(productvec(p,q,x,y));V.append(path(p,q,x,y))
   if not any(bits):aligned.append(R[-1])
 out=[(1<<j+18)^(1<<j+36) for j in range(18)]
 print(active,len(R),rank(R),rank(V),rank(R+out),rank(aligned))
