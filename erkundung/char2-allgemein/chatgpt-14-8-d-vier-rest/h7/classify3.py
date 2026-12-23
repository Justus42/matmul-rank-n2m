import pure_space as m
from collections import Counter
R=m.pack((1<<0)|(1<<4)|(1<<8))

def coords(p,ls):return [sum(((l>>(2*h))&3)<<(2*(3*h+i)) for h in range(5) for i in range(3) if p>>i&1) for l in ls]
def tensor(p,l):return sum(l<<(30*i) for i in range(3) if p>>i&1)
H=[sum((1<<(2*(3*h+i)))<<(30*i) for i in range(3)) for h in range(5)]
AR=[R<<(30*i) for i in range(3)]
cnt=Counter()
for L in open('f4-high.txt'):
 *v,B,d=map(int,L.split());
 if d!=2:continue
 X=[coords(p,m.null(m.extend({},[(r>>(10*j))&1023 for j in range(5) if (r>>(10*j))&1023]),5)) for p,r in enumerate(v,1)]
 P=[];phis=[]
 for i,p in enumerate(range(1,8)):
  L=m.null(m.extend({},[x for j,xs in enumerate(X) if j!=i for x in xs]),15)
  if len(L)==2:
   # choose independent modulo R
   l=next(x for x in L if m.rank([R,x])==2);P.append(p);phis.append(l)
 if len(P)!=3:continue
 G=[tensor(p,l) for p,l in zip(P,phis)]
 # relations: linear combination H,G,AR; solve via kernel on transposed matrix
 rows=[sum(((x>>(2*i))&3)<<(2*j) for j,x in enumerate(H+G+AR)) for i in range(45)]
 bs=m.null(m.extend({},rows),11);assert len(bs)==1
 g=bs[0]&1023
 # R projected rank drops iff g supported on first three H labels
 rk=2 if g>>6==0 else 3
 assert m.rank([m.pack(p) for p in P])==3
 if rk==2:
  pp=g&63
  for mask in range(1,8):
   z=0
   for i,p in enumerate(P):
    if mask>>i&1:z^=m.pack(p)
   if any(m.mul(a,z)==pp for a in range(1,4)):break
  else:raise AssertionError((g,P))
  cnt[rk,mask.bit_count()]+=1
 else:cnt[rk,0]+=1
print('D3 quotient relation ranks',sorted(cnt.items()))
