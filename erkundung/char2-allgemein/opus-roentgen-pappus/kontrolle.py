"""Positive control of Lemma 1 and of the projection builder.
(a) every line with d_G = 1 of the GF(3) schemes m=14,15,16 and GF(2) m=16:
    build the projected scheme, check Brent exactly, compare its size with r-3-d_G.
(b) synthetic control with d_G = 3: pad the m=13 GF(3) scheme by a naive 14th
    column (6 products), so r = 70; the line G = e_14 must have d_G = 3 and
    projection must give back 64 products."""
import sys, numpy as np
from scheme import load, brent_ok
from lines import scan_lines
from project import project
P='/home/user/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/'
for f in ['3x2x13-r64-gf3-new.json','3x2x14-r69-gf3-m7.json','3x2x15-r74-gf3.json','3x2x16-r79-gf3.json','3x2x16-r79-gf2.json']:
    S=load(P+f); F=S['F']
    res,B,C3=scan_lines(S,verbose=False)
    ok=0; sizes=set()
    for g,d in res.items():
        T=project(S,[list(g)])
        bad,_=brent_ok(T)
        assert bad==0
        assert T['r']==S['r']-3-d and T['span_rank']==T['r']
        ok+=1; sizes.add(T['r'])
    print(f,'projected schemes built and Brent-checked:',ok,'sizes',sorted(sizes))
# (b) synthetic
S=load(P+'3x2x13-r64-gf3-new.json'); F=S['F']; m=13
U=list(S['U']); V=[np.concatenate([v,np.zeros((2,1),dtype=np.int32)],axis=1) for v in S['V']]
W=[np.concatenate([w,np.zeros((3,1),dtype=np.int32)],axis=1) for w in S['W']]
for i in range(3):
    for j in range(2):
        u=np.zeros((3,2),dtype=np.int32); u[i,j]=1
        v=np.zeros((2,m+1),dtype=np.int32); v[j,m]=1
        w=np.zeros((3,m+1),dtype=np.int32); w[i,m]=1
        U.append(u);V.append(v);W.append(w)
S2=dict(F=F,m=m+1,r=len(U),U=np.array(U),V=np.array(V),W=np.array(W))
print('padded scheme r',S2['r'],'Brent mismatches',brent_ok(S2)[0])
res,B,C3=scan_lines(S2,verbose=False)
hist={}
for g,d in res.items(): hist[d]=hist.get(d,0)+1
print('padded: lines with d>=1 histogram',dict(sorted(hist.items())))
g=tuple([0]*m+[1]); print('d_G for G=e14:',res.get(g))
T=project(S2,[list(g)]); print('projected size',T['r'],'Brent mismatches',brent_ok(T)[0])
# (c) the exact Brent check detects a single changed coefficient
S=load(P+'3x2x13-r64-gf3-new.json'); S['W']=S['W'].copy(); S['W'][0,0,0]=(S['W'][0,0,0]+1)%3
print('corrupted scheme (one output coefficient +1): Brent mismatches',brent_ok(S)[0])
