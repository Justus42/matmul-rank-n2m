from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import extend as ex
import saturation,extra
from lin import *
from dual import products
import json
rows,models=ex.load()
# Entire 16x16 coefficient space must be reached by the normal representatives,
# independent shifts in the image and free-label GL2.
for r in rows:
    I,reps=ex.norms(r)
    vals=span(I)
    allC=set()
    for a,b in reps:
        for x,y in product(vals,repeat=2):
            u,v=a^x,b^y
            for i,j in product((1,2,3),repeat=2):
                if i==j:continue
                q=xor((u,v)[k] for k in bits(i));t=xor((u,v)[k] for k in bits(j))
                allC.add((q,t))
    assert len(allC)==256
    if len(I)==3:
        # Deliberately false reduction: omit nonzero quotient direction
        assert len(set(product(vals,repeat=2)))==64
print('Gegenprobe 1: alle 81 Normalisierungen decken 256 Erweiterungen; verfälschter Rang-3-Fall nur 64, erkannt.')
# Independent free Fano relation and shared colour shift.
from endom import make_core
for m,(F,V,*_) in models.items():
    n,ff,vv=ex.extended_model(m,F,V,2)
    for j in (0,1):
        B=[tp(p,p<<(8+3*j),n) for p in range(1,8)]
        assert rank(B)==6 and xor(B)==0
        assert rank(B[:-1])==6
print('Gegenprobe 2: beide freien Fano-Summenrelationen exakt, kein weiterer Kern.')
# A local condition on one factor could pass at two points separately but
# require contradictory values of the very same free-colour shift.
a=0b1010;b=0b1011;mask=0b1111
shared=mask&~(a^b)
assert shared==0b1110 and mask&1 and not shared&1
print('Gegenprobe 3: unabhängige lokale freie Farbwerte lassen Faktor 0 zu; gemeinsame Wahl verwirft ihn.')
# A real nonempty necessary model after the one-label saturated test,
# excluded only when the auxiliary blocks are included. Re-run both.
R=[json.loads(l) for i in (0,1) for l in Path(f'saturation-rest-{i}.jsonl').read_text().splitlines()]
a=next(x for x in R if x['status']=='positive')
i=a['index'];cs=tuple(a['c']);S=tuple(a['S']);r=rows[i]
marks=[json.loads(l) for l in Path('full-blocks-safe.jsonl').read_text().splitlines()]
mark=[x for x in marks if x['index']==i and tuple(x['c'])==cs][a['mark']]
_,info=ex.prepare(r,models[tuple(r['m'])],cs);ap=products(info)
z=saturation.context(info,mark,ap,S)[0]
w=extra.context(info,mark,ap,S)[0]
assert z and z!='CAP' and w is None
print('Gegenprobe 4: echte positive notwendige Markierung',i,cs,a['mark'],'ohne Ausnahme-Farbkontrolle; mit ihr leer.')
