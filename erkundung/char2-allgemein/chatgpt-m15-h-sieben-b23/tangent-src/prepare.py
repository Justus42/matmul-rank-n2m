from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from endom import *
from tangent import models,transform_fibers,transform,GL
R=models();(m,p),_=next(iter(R.items()));X,F,L=make_core(m);S=F[p-1];v=S[1];x=0
for i in bits(v):x^=X[i]
yy=next(y for y in range(8) if tp(p,y,3)==x)
L=list(m);L[p-1]=1|(1<<yy)
C=(5,3,153,15,129,195,105)
g=next(g for g in GL if transform_fibers(L,g)==C)
assert transform(p,g)==1
print('distinguished point',transform(p,g),'outer GL',g)
data=Path('data')
L=[s for s in (data/'core-models.txt').read_text().splitlines() if tuple(map(int,s.split()[:7]))==C]
assert len(L)==1
(data/'core-models.txt').write_text(L[0]+'\n')
R=[s for s in (data/'coreF4-rest.txt').read_text().splitlines() if tuple(map(int,s.split()[:7]))==C]
assert len(R)==1296
(data/'coreF4-rest.txt').write_text('\n'.join(R)+'\n')
a=list(map(int,L[0].split()));m=tuple(a[:7]);V=a[7:]
X,F,L=make_core(m);J=tangentJ(F,X);H=canonical_H(X,3)
assert len(J)==7 and len(V)==5
print('tangent J dimension',len(J),'V dimension',len(V))
(data/'core-end-images.txt').write_text(' '.join(map(str,[*m,len(J),*(encode(mult(h,k,8,3),V) for k in J for h in H)]))+'\n')
