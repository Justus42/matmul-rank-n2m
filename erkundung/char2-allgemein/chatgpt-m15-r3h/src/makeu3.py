from pathlib import Path
from functools import reduce
from operator import xor
def rank(v):
 b={}
 for x in v:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:b[k]=x;break
 return len(b)
for r in (14,15):
 out=[]
 for l in Path(f'input/product{r}.txt').read_text().splitlines():
  T=list(map(int,l.split()))
  v=[[reduce(xor,[(t>>(6*i))&63 for i in range(3) if p>>i&1],0) for t in T] for p in range(1,8)]
  B=36-sum(map(rank,v))+rank([x for row in v for x in row])
  if B>=r+10:
   out.append(' '.join(map(str,[B,2**32-1,*T])))
 Path(f'out/r{r}u3.txt').write_text('\n'.join(out)+'\n')
 print(r,len(out))
