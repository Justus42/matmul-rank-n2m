import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from markers import *
from collections import Counter
# Uniform 12 marker triples, plus 9 base triples with P*.
def ct(P):
 c=Counter()
 for a,b,d in combinations(P,3):
  v=dot(d,cross(a,b))
  if v==Z:c['zero']+=1
  else:
   assert not(set(primes(norm(v)))-{3});c['nonzero norm 3-power']+=1
 for a,b in combinations(P,2):assert any(x!=Z and not(set(primes(norm(x)))-{3}) for x in cross(a,b))
 return dict(c)
print('12 markers',ct(M),'9 bases',ct(B+[Pstar]))
# Explicit affine-plane triples: every pair of 9 bases on exactly one of 12 true/special lines.
B9=B+[Pstar];line_masks=[mask(B9,n) for n in L+S];assert len(set(line_masks))==12 and all(m.bit_count()==3 for m in line_masks)
for i,j in combinations(range(9),2):assert sum(m>>i&1 and m>>j&1 for m in line_masks)==1
print('base pairs 36/36 covered once; other lines at most one base')
print('true masks',true,'classes',cls,'nontrue masks',non)
# Check that price.cpp constants, not just output, match the fresh geometry.
s=Path(__file__).with_name('price.cpp').read_text()
assert 'int tm[8]={'+','.join(map(str,true))+'};' in s
assert 'int nt[26]={'+','.join(map(str,non))+'};' in s
assert 'int cl[8]={'+','.join(map(str,cls))+'};' in s
# D line's intersection with every true line is its same-class double point.
Dline=(Z,ONE,neg(ONE));assert mask(M,Dline)==3840
for n in L:
 v=cross(n,Dline);assert any(x!=Z for x in v)
 assert sum(dot(n,p)==Z for p in D)==1
print('Dline all four double points, exactly one per true line; no ordinary base')
