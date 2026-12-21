from itertools import combinations,product
from collections import Counter
def par(x):return x.bit_count()%2
def comps(d,n,cap):
 if not n:
  if not d:yield ()
  return
 for a in range(min(d,cap)+1):
  for R in comps(d-a,n-1,cap):yield (a,)+R
def span(B):
 A={0}
 for x in B:A|={x^a for a in A}
 return A
def rank(V):return len(span(V)).bit_length()-1
def opt(T,d,m):
 # basis of the m projection, its linear lift to A*.
 U=[a for a in range(8) if not par(a&T)]
 S=set()
 for M in combinations(range(1,1<<m),d):
  if rank(M)!=d:continue
  for A in product(U,repeat=d):
   V=tuple(sorted(span([(a|(q<<3)) for a,q in zip(A,M)])))
   S.add(V)
 return [tuple(x for x in V if x) for V in sorted(S)]
def equations(L,Q,m):
 # choose one h_T linear functional per block, express by values on a full basis.
 # Eliminate h_T by pairing all relevant Q at a block with its first such Q.
 row=[]
 for T,V in L:
  idx=[i for i,q in enumerate(Q) if q!=T]
  i0=idx[0]
  for i in idx[1:]:
   for v in V:
    M=v>>3;a=v&7
    row.append((M<<(m*i0))^(M<<(m*i))^(par(a&(Q[i0]^Q[i]))<<(m*len(Q))))
 return row
def consistent(V,n):
 piv={}
 for v in V:
  while v&((1<<n)-1):
   a=(v&((1<<n)-1)).bit_length()
   if a in piv:v^=piv[a]
   else:piv[a]=v;break
  else:
   if v:return False
 return True
def count(m,n):
 P=1; Q=tuple(q for q in range(2,8) if n==6 or q!=2)
 O={(T,d):opt(T,d,m) for T in range(1,8) for d in range(1,m+1)}
 C=Counter();examples={}
 for g in comps(3+m,7,m):
  live=[(t,d) for t,d in enumerate(g,1) if d]
  for B in product(*(O[T,d] for T,d in live)):
   L=list(zip((T for T,d in live),B))
   if rank([a for V in B for a in V])<3+m:continue
   C[0]+=1
   # A pure correction in direction F_j contributes zero in the F_j block.
   if any(all(any(v>>(3+j)&1 for v in V) for V in B) and len(live)==7 for j in range(m)):
    continue
   if not consistent(equations(L,Q,m),m*len(Q)):continue
   C[1]+=1
   examples.setdefault(tuple(sorted(g)),L)
 print('m',m,'Omega',n,'Zahlen',sorted(C.items()),'Beispiele',examples,flush=True)
if __name__=='__main__':
 count(1,5)
 count(2,6)
