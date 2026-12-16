"""X-ray of the 64-term scheme <3,2,13> over GF(3) (goal 4) and goal 5.
Frame quantities in frame s (a'=a+s b, q'=q-s p) for all s in P^1(GF(3)) and for
random s in GF(3^6); canonical quotient G0 = ker chi; d_G over all lines;
rank distribution of the terms; dim J*P_k (k=0..3)."""
import numpy as np, itertools
from scheme import load, frame
from ext import load_ext
from frame import structure
from lines import scan_lines, dG_direct
P='/home/user/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/'
f='3x2x13-r64-gf3-new.json'
S=load(P+f); F=S['F']; m=S['m']; r=S['r']
print('scheme',f,'m',m,'r',r)
keys=['s','zero_a','dimM','dimB','dimV1','g','n','k','L','dimG0','s_W','dimI','rhoJ','v','hstar','x']
for s in [None,0,1,2]:
    o,_=structure(S,s); print(' frame',{k:o[k] for k in keys})
SE=load_ext(P+f); E=SE['F']; rng=np.random.default_rng(11)
for _ in range(3):
    s=int(rng.integers(3,E.q)); o,_=structure(SE,s); print(' generic frame over',E.name,{k:o[k] for k in keys})
# canonical quotient in frame s=2
o,obj=structure(S,2)
G0=F.rowbasis(obj['G0']); V1=obj['V1']; B=obj['B']
AG0=np.array([np.kron(np.eye(3,dtype=np.int32)[i],g) for i in range(3) for g in G0],dtype=np.int32)
K=len(F.intersect(V1,AG0)); d=dG_direct(F,B,G0,m)
print(' canonical quotient G0=ker chi: dim',len(G0),' dim K_G0',K,' d_G0',d,' delta_G0 = K-d =',K-d,
      ' projected rank r-3j-d =',r-3*len(G0)-d,'for <3,2,%d>'%(m-len(G0)))
# d_G over all lines
res,_,_=scan_lines(S,verbose=False)
nl=(3**m-1)//2
print(' d_G over all %d lines: {0: %d, 1: %d}, max %d'%(nl,nl-len(res),sum(1 for v in res.values() if v==1),max(res.values())))
chi=obj['chi']
tl={}
for g in res:
    t=F.rank(F.matmul(chi,np.array(g,dtype=np.int32)[:,None])); tl[t]=tl.get(t,0)+1
print('   lines with d_G=1 by t=dim chi(G):',tl)
# goal 5 (a)
cnt={}
for t in range(r):
    key=(F.rank(S['U'][t]),F.rank(S['V'][t]),F.rank(S['W'][t])); cnt[key]=cnt.get(key,0)+1
print(' goal 5a: (rk u_t, rk v_t, rk w_t) distribution:',dict(sorted(cnt.items())))
# goal 5 (b)
def JPk(SS,s,kmax=3):
    FF=SS['F']; a,b,p,q=frame(SS,s); out=[]
    for k in range(kmax+1):
        mons=list(itertools.combinations_with_replacement(range(3),k))
        vecs=[]
        for mon in mons:
            fa=np.ones(r,dtype=np.int32)
            for i in mon: fa=FF.MUL[fa,a[:,i]]
            for kk in range(m):
                vecs.append(FF.MUL[fa,q[:,kk]])
        out.append(FF.rank(np.array(vecs)))
    return out
for s in [None,0,1,2]:
    print(' goal 5b: frame s=%s  dim J*P_k, k=0..3:'%s, JPk(S,s))
for _ in range(2):
    s=int(rng.integers(3,E.q)); print(' goal 5b: generic s in %s: dim J*P_k:'%E.name, JPk(SE,s))
