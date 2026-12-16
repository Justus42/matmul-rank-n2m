import numpy as np
from scheme import load, brent_ok
from ext import load_ext
from frame import structure
P='/home/user/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/'
rng=np.random.default_rng(7)
for f in ['3x2x13-r64-gf3-new.json','3x2x13-r64-gf4-new.json','3x2x14-r69-gf3-m7.json','3x2x15-r74-gf3.json','3x2x16-r79-gf3.json','3x2x16-r79-gf2.json']:
    S=load(P+f); F=S['F']
    for s in [None]+list(range(F.q)):
        o,_=structure(S,s); print(f,F.name,{k:o[k] for k in ['s','zero_a','dimB','dimV1','g','n','k','L','dimG0','s_W','dimI','rhoJ','v','hstar','x']})
    SE=load_ext(P+f); E=SE['F']
    print('  ext',E.name,'Brent mismatches',brent_ok(SE)[0])
    for _ in range(2):
        s=int(rng.integers(2,E.q))
        o,_=structure(SE,s); print('  generic',{k:o[k] for k in ['s','zero_a','dimB','dimV1','g','n','k','L','dimG0','s_W','dimI','rhoJ','v','hstar','x']})
