# Checks the integer dual certificate of chatgpt-paarraumzeile.md section 2.5 with exact fractions.
# Usage: python3 begleitchat-zertifikat-n0plus.py <file with the python block from appendix A>
from fractions import Fraction as Q
V='x v g d e h n s t B R EE eps sig nu dT kap u dO q us ell0 ell DS aS qY L eO eta tl p aU'.split()
E={};A={}
def row(**kw): return {k:Q(kw.get(k,0)) for k in V}
def eq(name,b=0,**kw):E[name]=(row(**kw),Q(b))
def le(name,b=0,**kw):A[name]=(row(**kw),Q(b))
src=open(__import__('sys').argv[1]).read()  # extracted python block of chatgpt-paarraumzeile.md
lines=[l for l in src.splitlines() if l.startswith(('eq(','le('))]
for l in lines: exec(l)
eqw={'DIM1':25,'DIM2':6,'n=s+v':20,'ell0':-15}
lew={'EE-2R':5,'B+R-eps-sig':20,'nu+sig-g-2d':20,'dO-d':15,'q-g-d':50,'us+nu-d-q':25,'DS-u-d-q':10,'R-aS':5,'qY-ell0':10,'L-n-5v':5,'eO-EE':15,'LPQ':5,'RET-v':5,'N0-new':5,'eps-nu-us':20,'DS-u-us-ell0':5}
tot={k:Q(0) for k in V};const=Q(0)
for n,w in eqw.items():
  r,b=E[n]; const+=w*b
  for k in V: tot[k]+=w*r[k]
for n,w in lew.items():
  r,b=A[n]; const-=w*b
  for k in V: tot[k]-=w*r[k]
print('combination coeffs:',{k:v for k,v in tot.items() if v})
print('constant:',const)
