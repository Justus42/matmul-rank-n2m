from pathlib import Path
from collections import Counter
import hashlib,sys
def rank(xs):
 b={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:b[k]=x;break
 return len(b)
def Bof(T):
 rows=[[(t&63 if p&1 else 0)^((t>>6)&63 if p&2 else 0)^((t>>12)&63 if p&4 else 0) for t in T] for p in range(1,8)]
 return 36-sum(map(rank,rows))+rank(x for r in rows for x in r)
for d in (14,15):
 p=Path(f'rank{d}')
 read=lambda f:[tuple(map(int,l.split())) for l in (p/f).read_text().splitlines()]
 for name in ['models.txt','product-rest.txt','all-models.txt']:
  T=read(name)
  assert len(T)==len(set(T))
  print(d,name,len(T),sorted(Counter(map(Bof,T)).items()))
 assert max(map(Bof,read('product-rest.txt'))) == (24 if d==14 else 26)
 for u in (1,2):
  T=read(f'mixed{u}-rest.txt')
  print(d,'mixed',u,'pairs',sorted(Counter(t[0] for t in T).items()),'models',sorted(Counter(t[0] for t in {(t[0],*t[2:]) for t in T}).items()))
 assert not (p/'general-rest.txt').read_text().strip()
 assert len(read('c3-models.txt'))==len(set(read('c3-models.txt')))
 assert all(Bof(t[1:])==t[0] for t in read('c3-models.txt'))
 if d==14:assert not read('c3-rest.txt')
 else:
  assert len(read('c3-rest.txt'))==24
  assert not read('direct3-rest.txt') and not read('feature-rest.txt')
  assert len(read('direct4-rest.txt'))==60 and len(read('direct5-rest.txt'))==24
  print('direct controls: u=3 none; u=4',len(read('direct4-rest.txt')),'u=5',len(read('direct5-rest.txt')))
# Deterministic canonical line multiset hashes of all computational outputs.
for p in sorted(Path('.').glob('rank*/*.txt')):
 data='\n'.join(sorted(p.read_text().splitlines()))+'\n'
 print(str(p),hashlib.sha256(data.encode()).hexdigest())
