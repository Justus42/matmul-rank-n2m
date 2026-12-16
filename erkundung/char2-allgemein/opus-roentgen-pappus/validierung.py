"""Validation of descent.py.
(1) exact formula dim K_G = kappa(D) + dim{y in Y_U : lift in V1 + A⊗D} on random G (t = 1,2,3);
(2) planted solution: enlarge V1 artificially by the lift of Sym^2(A)⊗b along a random
    graph G (t=3, D=0); the linear lift solver must find exactly this gamma among its solutions;
(3) independent j=2 test for m=14 (no chi): with g=0, dim K_G >= 4 forces every line of G to
    carry a rank-one element a⊗g of V1; enumerate these lines and all planes they span."""
import numpy as np, itertools
from scheme import load
from descent import Ctx, pure_UH
P='/home/user/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/'
S=load(P+'3x2x15-r74-gf3.json'); F=S['F']; m=S['m']
C=Ctx(S,2); rng=np.random.default_rng(3)
bad=0
for trial in range(60):
    t=[1,2,3][trial%3]; dD=3-t
    Dc=F.matmul(rng.integers(0,3,(dD,len(C.G0))).astype(np.int32),C.G0) if dD else np.zeros((0,m),dtype=np.int32)
    UH=rng.integers(0,3,(t,9)).astype(np.int32)
    if F.rank(UH)<t or (dD and F.rank(Dc)<dD): continue
    gamma=rng.integers(0,3,t*len(C.G0)).astype(np.int32)
    Gb=C.G_from_gamma(Dc,UH,gamma,len(C.G0))
    if F.rank(Gb)<3: continue
    KG=C.KG(Gb); kap=C.kappa(Dc) if dD else 0
    # direct count of liftable y
    AUH=C.AU(UH,9); YU=F.intersect(C.Y,AUH)
    W=F.rowbasis(np.concatenate([C.V1,C.AU(Dc,m)])) if dD else C.V1
    lifted=[]
    for y in YU:
        c=F.solve(AUH,y); z=np.zeros(3*m,dtype=np.int32)
        for i in range(3):
            for l in range(t):
                if c[i*t+l]:
                    z=F.ADD[z,F.MUL[c[i*t+l],np.kron(np.eye(3,dtype=np.int32)[i],Gb[dD+l])]]
        lifted.append(z)
    # dim of {y : lift in W}: lifts are linear in y
    if len(YU):
        Lm=np.array(lifted); Ann=F.annihilator(W)
        img=F.matmul(Ann,Lm.T)          # columns = y basis
        cnt=len(YU)-F.rank(img)
    else: cnt=0
    if KG!=kap+cnt: bad+=1
print('(1) formula dim K_G = kappa + lifted: mismatches',bad)
# (2) planted
b=np.array([1,2,0],dtype=np.int32); UH=pure_UH(F,3,3)[5]
gamma=rng.integers(0,3,3*len(C.G0)).astype(np.int32)
Gb=C.G_from_gamma(np.zeros((0,m),dtype=np.int32),UH,gamma,len(C.G0))
AUH=C.AU(UH,9); YU=F.intersect(C.Y,AUH)
extra=[]
for y in YU:
    c=F.solve(AUH,y); z=np.zeros(3*m,dtype=np.int32)
    for i in range(3):
        for l in range(3):
            if c[i*3+l]: z=F.ADD[z,F.MUL[c[i*3+l],np.kron(np.eye(3,dtype=np.int32)[i],Gb[l])]]
    extra.append(z)
V1save=C.V1; C.V1=F.rowbasis(np.concatenate([V1save,np.array(extra)]))
dimYU,sol=C.lift_solutions(np.zeros((0,m),dtype=np.int32),UH)
found=False
if sol:
    part,hom,ng=sol
    for cv in itertools.product(range(3),repeat=len(hom)):
        g2=F.ADD[part,F.lincomb(np.array(cv,dtype=np.int32),hom)] if len(hom) else part
        if (g2==gamma).all(): found=True
print('(2) planted gamma recovered by the linear solver:',found,' solution space dim',None if not sol else len(sol[1]))
C.V1=V1save
# (3)
S=load(P+'3x2x14-r69-gf3-m7.json'); F=S['F']; m=S['m']; C=Ctx(S,2)
Ann=F.annihilator(C.V1)
lines=set()
for a in F.proj_points(3):
    M=np.array([F.matmul(Ann,np.kron(a,np.eye(m,dtype=np.int32)[k])[:,None])[:,0] for k in range(m)]).T
    N=F.nullspace(M)
    for c in (F.proj_points(len(N)) if len(N) else []):
        v=F.lincomb(c,N); nz=np.nonzero(v)[0][0]; v=F.MUL[F.INV[v[nz]],v]; lines.add(tuple(v))
L=[np.array(x,dtype=np.int32) for x in lines]
print('(3) m=14: lines carrying a rank-one element of V1:',len(L))
best=0; cand=0
seen=set()
for x,y in itertools.combinations(L,2):
    G=F.rowbasis(np.array([x,y])); key=G.tobytes()
    if key in seen: continue
    seen.add(key)
    # all q+1 lines of G must be in the set
    ok=all(tuple(F.MUL[F.INV[v[np.nonzero(v)[0][0]]],v]) in lines for v in [F.ADD[G[0],F.MUL[c,G[1]]] for c in range(3)]+[G[1]])
    if ok:
        cand+=1; best=max(best,C.KG(G))
print('    planes all of whose lines carry rank-one elements:',cand,' max dim K_G among them',best)
hits=[]
for key in seen:
    G=np.frombuffer(key,dtype=np.int32).reshape(2,m)
    if C.KG(G)>=4: hits.append((G, C.dG(G), F.rank(F.matmul(C.chi,G.T))))
print('    planes with dim K_G >= 4: d_G and t = dim chi(G):',[(int(h[1]),int(h[2])) for h in hits])
