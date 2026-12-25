from itertools import permutations, combinations_with_replacement
from collections import Counter
import sys
from pathlib import Path
L=sorted({tuple(sorted((p,q,p^q))) for p in range(1,8) for q in range(p+1,8)})
P=list(permutations(range(3)))
def basis(vs):
 B={}
 for v in vs:
  while v:
   p=v.bit_length()-1
   if p not in B:B[p]=v;break
   v^=B[p]
 return B
def red(v,B):
 for p in sorted(B,reverse=True):
  if v>>p&1:v^=B[p]
 return v
def tensor(p,r,d):
 return sum(r<<(d*i) for i in range(3) if p>>i&1)
def check(ls,ps,drop=False):
 n=len(ls);g={}
 for i,(l,cs) in enumerate(zip(ls,ps)):
  for p,c in zip(L[l],P[cs]):
   r=(1<<(2*i)) if c==0 else (1<<(2*i+1)) if c==1 else 3<<(2*i)
   g[p,c]=g.get((p,c),0)^r
 B=basis([] if drop else g.values())
 ep=[];cr=[]
 for i,(l,cs) in enumerate(zip(ls,ps)):
  p,q=[L[l][P[cs].index(c)] for c in (0,1)]
  x,y=[red(1<<(2*i+j),B) for j in (0,1)]
  ep.extend([tensor(p,x,2*n),tensor(q,y,2*n),tensor(p^q,x^y,2*n)])
  cr.append(tensor(q,x,2*n))
 cb=basis(ep)
 return len(basis(red(t,cb) for t in cr))
# enumerate line masks up to GL3, not just selected ones
maps=[]
for a in range(1,8):
 for b in range(1,8):
  if a==b:continue
  for c in range(1,8):
   if c in (a,b,a^b):continue
   f=[0,a,b,a^b,c,c^a,c^b,c^a^b]
   maps.append(tuple(L.index(tuple(sorted(f[p] for p in l))) for l in L))
assert len(set(maps))==168
def multis(n):
 for ls in combinations_with_replacement(range(7),n):
  if len(set(ls))<6:continue
  if ls!=min(tuple(sorted(m[i] for i in ls)) for m in maps):continue
  yield ls
def choices(ls):
 n=len(ls);rem=[[sum(p in L[l] for l in ls[i:]) for p in range(8)] for i in range(n+1)]
 counts=[[0]*3 for _ in range(8)]
 def run(i,ps):
  if i==n:
   yield tuple(ps);return
  # order equal-line slots by colour permutation; first orientation fixed? no, enumerate all
  minj=ps[-1] if i and ls[i]==ls[i-1] else 0
  l=L[ls[i]]
  for j in range(minj,6):
   for p,c in zip(l,P[j]):counts[p][c]+=1
   if all(sum(v==1 for v in counts[p])<=rem[i+1][p] for p in l):
    yield from run(i+1,ps+[j])
   for p,c in zip(l,P[j]):counts[p][c]-=1
 yield from run(0,[])
def main():
 drop='--drop' in sys.argv or '--falsified' in sys.argv
 for n in (6,7,8):
  for ls in multis(n):
   counts=Counter(check(ls,ps,drop) for ps in choices(ls))
   print(n,ls,sorted(counts.items()))
   if not drop:assert max(counts,default=0)<n
   elif max(counts,default=0)==n:
    print('NEG rank without point relations',n)
    if '--falsified' in sys.argv:assert max(counts)<n, 'deliberately false exclusion detected'
    return
 if drop:raise AssertionError('counterprobe missing')
if __name__=='__main__':main()
