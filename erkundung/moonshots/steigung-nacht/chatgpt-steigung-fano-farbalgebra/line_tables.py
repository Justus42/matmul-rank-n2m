from itertools import product,combinations_with_replacement
def rank(L):
 d={}
 for x in L:
  while x:
   k=x.bit_length()-1
   if k in d:x^=d[k]
   else:d[k]=x;break
 return len(d)
def planes(n):return [x for x in range(1,8) if (x&n).bit_count()%2==0]
def tens(a,b,c):return sum(1<<(i+2*j+4*k) for i in range(2) for j in range(2) for k in range(2) if a>>i&b>>j&c>>k&1)
counts={}
for ns in combinations_with_replacement(range(1,8),3):
 r=rank(tens(a,b,c) for a,b,c in product(range(1,4),repeat=3) if rank([planes(n)[x-1] for n,x in zip(ns,[a,b,c])])==3)
 assert r==(0 if len(set(ns))==1 else 8)
 counts[r]=counts.get(r,0)+1
print('independent triple span ranks',counts)
# linear constraints on fixed bilinear map L_s x L_t -> V*
def row(a,b,v):return sum(1<<(i+2*j+4*k) for i in range(2) for j in range(2) for k in range(3) if (a>>i)&(b>>j)&(v>>k)&1)
counts={}
for n,m in combinations_with_replacement(range(1,8),2):
 rr=[]
 for a,b in product(range(1,4),repeat=2):
  rr.extend([row(a,b,planes(n)[a-1]),row(a,b,planes(m)[b-1])])
 d=12-rank(rr)
 assert d==(4 if n==m else 1)
 counts[d]=counts.get(d,0)+1
print('bilinear annihilator dimensions',counts)
