from collections import Counter
def rref(xs):
 b={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:
    for j in sorted(b,reverse=True):
     if j<k and x>>j&1:x^=b[j]
    for j in b:
     if (b[j]>>k)&1:b[j]^=x
    b[k]=x;break
 return tuple(sorted(b.values()))
def col(T,g):
 return sum(((t>>(6*i+g))&1)<<(3*j+i) for j,t in enumerate(T) for i in range(3))
groups={}
for ln in open('product-rest.txt'):
 T=tuple(map(int,ln.split()));Q=(col(T,4),col(T,5));B=rref([*Q,*[col(T,g) for g in range(4)]])
 groups.setdefault((Q,B),[]).append(T)
print('Aequivalenzklassen',len(groups),'Multiplizitaet',sorted(Counter(map(len,groups.values())).items()))
with open('product-reps.txt','w') as f:
 for a in groups.values():print(*a[0],file=f)
