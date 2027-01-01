# Explicit Hesse markers over Z[w]; all characteristic-uniform claims use norms.
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from itertools import combinations
from collections import Counter
from ring import Z,ONE,W,add,sub,neg,mul,smul,norm,conj,div,dot,cross,det,primes
mu=[ONE,W,mul(W,W)]
B=[(ONE,Z,neg(u)) for u in mu]+[(ONE,neg(u),Z) for u in mu]+[(Z,ONE,neg(u)) for u in mu[1:]]
D=[(ONE,Z,Z)]+[(u,ONE,ONE) for u in mu]
L=[(Z,ONE,Z),(Z,Z,ONE)]+[(ONE,u,v) for u in mu for v in mu if u!=v]
S=[(ONE,Z,Z)]+[(ONE,u,u) for u in mu]
M=B+D
# all 220 triples: certify incidence preservation beyond char3.
ct=Counter();bad=[]
for I in combinations(range(12),3):
 a,b,c=[M[i] for i in I];v=dot(c,cross(a,b))
 if v==Z:ct['zero']+=1
 else:
  pp=tuple(primes(norm(v)));ct[pp]+=1
  if set(pp)-{3}:bad.append((I,pp))
print('marker determinants',ct,'bad',bad);assert not bad
# distinct markers mod any char!=3: for each pair one nonzero cross-coordinate
for a,b in combinations(M,2):
 assert any(v!=Z and not(set(primes(norm(v)))-{3}) for v in cross(a,b))
# matrices of [P,3G1,3G2] at all 8 ordinary basepoints
A=[]
for x,y,z in B:
 if x==ONE:
  g1=add(sub(mul(y,y),mul(y,z)),mul(z,z));g2=Z
 else:
  g1=Z;g2=div(smul(3,neg(mul(y,z))),add(y,z))
  # g2 already scaled
 A.append([x,y,z,smul(3,g1),smul(3,g2) if x==ONE else g2])
# geom covers: all marker masks from actual lines through >=2 markers, plus singleton/empty.
true_masks={frozenset(i for i,p in enumerate(M) if dot(n,p)==Z) for n in L}
special_masks={frozenset(i for i,p in enumerate(M) if dot(n,p)==Z) for n in S}
non=set()
for a,b in combinations(M,2):
 n=cross(a,b);m=frozenset(i for i,p in enumerate(M) if dot(n,p)==Z)
 if m not in true_masks:non.add(m)
print('nontrue secants',sorted(Counter((len(s&set(range(8))),len(s&set(range(8,12)))) for s in non).items()))
assert Counter((len(s&set(range(8))),len(s&set(range(8,12)))) for s in non)=={(1,1):8,(2,0):4,(0,4):1}
non|={frozenset([i]) for i in range(12)}|{frozenset()}
count=Counter();cover=[];miss_hist=Counter()
for I in combinations(range(8),4):
 if any(dot(B[k],cross(B[i],B[j]))==Z for i,j,k in combinations(I,3)):continue
 Ds=[det([[A[i][j] for j in (0,1,2,k)] for i in I]) for k in (3,4)]
 if all(v==Z for v in Ds):
  count['aug rank3']+=1
  assert all(set(I)&m for m in true_masks)
 else:
  count['aug rank4']+=1
  assert any(v!=Z and not(set(primes(norm(v)))-{3}) for v in Ds)
  assert sum(not bool(set(I)&m) for m in true_masks)==1
  miss_hist[tuple(Ds)]+=1
 for t in combinations(non,3):
  if any(a&b for a,b in combinations(t,2)):continue
  if not (set(I)|set(range(8,12)))<=set.union(*(set(a) for a in t)):continue
  count['equality covers']+=1;cover.append((I,t))
  assert all(v==Z for v in Ds)
  assert frozenset(range(8,12)) in t
  assert all(m==frozenset(range(8,12)) or m in special_masks for m in t)
  assert all(set(I)&m for m in true_masks)
print('cap counts',count,'nonzero augmented determinant patterns',len(miss_hist));assert count=={'aug rank3':6,'aug rank4':24,'equality covers':6}
for I,t in sorted(cover,key=lambda u:u[0]):print('cover',I,sorted(tuple(sorted(s)) for s in t))
# Counterprobes: drop G rows -> all 30 cap candidates. Drop pair vertex sharing -> covers no longer restrict to six.
print('counterprobe no G: 30 caps, not 6')
relax=set()
for I in combinations(range(8),4):
 if any(dot(B[k],cross(B[i],B[j]))==Z for i,j,k in combinations(I,3)):continue
 for t in combinations(non,3):
  if any(a&b for a,b in combinations(t,2)):continue
  if (set(I)|set(range(8,10)))<=set.union(*(set(a) for a in t)):relax.add(I);break
print('counterprobe two omitted double vertices',len(relax));assert len(relax)>6
