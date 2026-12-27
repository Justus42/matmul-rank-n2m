from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from coreblocks import *
# independent direct check of endomorphism images input (C++ uses numeric input)
rows=[]
for line in Path('data/core-models.txt').read_text().splitlines():
 a=list(map(int,line.split()));m=tuple(a[:7]);V=a[7:]
 X,F,L=make_core(m);J=endom(F,8);H=canonical_H(X,3)
 rows.append(' '.join(map(str,[*m,len(J),*(encode(mult(h,k,8,3),V) for k in J for h in H)])))
assert '\n'.join(rows)+'\n'==Path('data/core-end-images.txt').read_text()
print('core input maps independently verified')
for h in (8,3,7):
 X,F,L=make_diag(h);V=transport(F,14);H=canonical_H(X,5)
 D=[sum(((sum((x>>(5*i+j)&1) for j in bits(h))%2)<<k) for k,x in enumerate(X))<<(14*i) for i in range(3)]
 assert len(V)==7 and rk(D)==3 and rk(H+D)==7 and all(not red(x,basis(V)) for x in D)
 forms=[d>>(14*i)&16383 for i,d in enumerate(D)]
 trace=[(H[i]>>(14*i))&16383 for i in (0,1)]
 assert rk(forms+trace)==5
 print('diagonal projection',h,'rank',rk(forms+trace))
# exact polynomial membership: known surviving row and deliberate erroneous rhs.
m=(1,3,153,15,165,195,105)
line=next(x for x in Path('data/core-models.txt').read_text().splitlines() if tuple(map(int,x.split()[:7]))==m)
V=list(map(int,line.split()[7:]));W=setup_W(V);P,Q=9,5312
for a in range(1,64):
 if rank2(a):
  ker=allowed_b(W,a,P,Q,'L');B=basis(ker)
  h=basis([P,P<<1,Q,Q<<1])
  def independent(b):
   return all(any(sumxor(W[a][i][j] for i in bits(b))==x for x in span(canonical(h.values()))) for j in range(3))
  assert all(independent(b)==(red(b,B)==0) for b in range(1<<16) if b<256)
  if ker and len(ker)<16:
   b=ker[0];bad=next(b^(1<<i) for i in range(16) if not independent(b^(1<<i)))
   assert independent(b) and not independent(bad)
   print('corrupted coefficient factor rejected',a,b,bad)
   break
else:raise AssertionError
# quotient check: same targets need two independent, nonzero signature directions.
sig1=1<<72;sig2=1<<73
assert solve((1,2),{sig1:(1,),sig2:(2,)},1)[0] is None
assert solve((1,2),{sig1:(1,),sig2:(2,)},2)[0] is not None
print('quotient rank 1 fails, rank 2 passes on explicit control')
