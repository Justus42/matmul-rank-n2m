# Universal inner-slot quotient, two native colors and same two packet points.
from itertools import product, permutations, combinations
from collections import Counter
F=list(permutations((1,2,3)))
# k in slot c2/R =8; z_0P,z_0Q,z_1P,z_1Q = bits 0..3.
def mask(f):
 return {(c*3+f[c]-1) for c in range(3)}
free=[mask(f) for f in F]
keys=[]
for f in F:
 a=0
 for c in range(3):
  if f[c]!=3:
   a^=1<<(2*c+f[c]-1) if c<2 else 1<<4
 keys.append(a)
def piv(rows):
 b={}
 for x in rows:
  while x:
   i=x.bit_length()-1
   if i in b:x^=b[i]
   else:b[i]=x;break
 return b
def red(x,b):
 for i in sorted(b,reverse=True):
  if x>>i&1:x^=b[i]
 return x
def rank(xs):return len(piv(xs))
def test(t, selected, h_choices, zeros=(), trans=True):
 H=[];Z=[0]*4;k=0;slotsize=4+t+1
 for s in range(10):
  # quotient slot by non-free equations. Last slot is external, no k/H.
  kbit=(1<<4) if s==8 else 0
  hbits=[1<<(5+i) if s!=9 else 0 for i in range(t)]
  eq=[]
  for f,h in zip(selected,h_choices):
   if s in free[f]:continue
   v=keys[f]&15
   if keys[f]&16:v^=kbit
   for i,x in enumerate(hbits):
    if h>>i&1:v^=x
   eq.append(v)
  for f,h in zeros:
   if s in free[f]:continue
   v=0
   for i,x in enumerate(hbits):
    if h>>i&1:v^=x
   eq.append(v)
  b=piv(eq)
  for i in range(4):Z[i]^=red(1<<i,b)<<(slotsize*s)
  k^=red(kbit,b)<<(slotsize*s)
  H.append([red(h,b) for h in hbits])
 # Join the H basis.  No <=2 support relation from f1; no single color relation.
 HH=[sum(H[s][i]<<(slotsize*s) for s in range(10)) for i in range(t)]
 if rank(HH)!=t or rank(HH+[k])!=t+1:return None
 null=[[] for _ in F]
 msk=(1<<slotsize)-1
 for b in range(1,1<<t):
  v=0
  for i in range(t):
   if b>>i&1:v^=HH[i]
  ss={s for s in range(9) if (v>>(slotsize*s))&msk}
  if len(ss)<3 or len({s//3 for s in ss})<2:return None
  for j,f in enumerate(F):
   if ss<=free[j]:null[j].append(b)
 if trans:
  for c in range(2):
   cm=sum(msk<<(slotsize*s) for s in range(10) if s//3!=c)
   hq=[h&cm for h in HH]
   if rank(hq+[Z[2*c]&cm,Z[2*c+1]&cm])!=rank(hq)+2:return None
 return sum(rank(a) for a in null)

def run():
 for t,required in [(0,6),(1,7),(2,8)]:
  cnt=Counter();wit=None
  for n in range(6,-1,-1):
   zneed=required-n
   if zneed<0 or zneed>(1<<t)-1:continue
   # choose independent inactive relation vectors by basis-change. If three
   # dimensions are needed in t=2, all three nonzero vectors occupy distinct frames.
   if zneed==0:zs=[()]
   elif zneed==1:zs=[((f,1),) for f in range(6)]
   elif zneed==2:zs=[((f,1),(g,2)) for f,g in product(range(6),repeat=2)]
   else:zs=[((f,1),(g,2),(h,3)) for f,g,h in permutations(range(6),3)]
   for s in combinations(range(6),n):
    for h in product(range(1<<t),repeat=n):
     for zz in zs:
      z=test(t,s,h,zz)
      cnt['tests']+=1
      if z is None:continue
      cnt['valid']+=1
      if n+z>=required:cnt['survive']+=1;wit=(s,h,zz,z)
  print('inner',t,required,tuple(cnt[a] for a in ['tests','valid','survive']),wit,flush=True)
 print('negative control no transverse independence:',test(0,tuple(range(6)),(0,)*6,trans=False),'vs',test(0,tuple(range(6)),(0,)*6,trans=True))
if __name__=='__main__':run()
