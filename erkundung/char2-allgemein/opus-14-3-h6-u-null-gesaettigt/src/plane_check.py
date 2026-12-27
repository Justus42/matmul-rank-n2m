# Plane form of K4 (report section 5, approach 2), checked on random candidates with
# eleven inactive Omega and random local words (no point relation allowed):
#   B^E direct and K4  <=>  the solutions t = sum_l s_l (x) k_l (k_l a basis of K,
#   s_l in A) with (phi_i (x) id)(t) vanishing on block i for every inactive i
#   (phi_i the form with kernel the plane H_i of the line of i) form a space of
#   dimension dim K.
# Prints the number of agreeing and disagreeing candidates and the split by verdict.
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from model_g import ModelG, analyse, cval
from gf2 import Ech, rank, nullspace, par
random.seed(5)
N=11; agree=0; dis=0; cnt={}
for trial in range(4000):
    types=[random.randrange(42) for _ in range(N)]
    Tp=[pts3(OTYPES[t]) for t in types]
    groups=[(c,[i for i in range(N) if Tp[i][c]==p]) for c in range(3) for p in range(1,8)]
    groups=[g for g in groups if len(g[1])>=2]
    L=[[],[],[]]; R=Ech()
    nw=random.randint(3,9)
    for _ in range(60):
        if sum(map(len,L))>=nw: break
        c,mem=random.choice(groups); sub=random.sample(mem,random.randint(2,len(mem)))
        w=sum(1<<i for i in sub)
        if R.add(w<<(16*c)): L[c].append(w)
    mod=ModelG(Tp,L)
    # K basis in formal F2^{2N}
    K=Ech()
    for c in range(3):
        for w in L[c]: K.add(sum(cval(i,c) for i in range(N) if w>>i&1))
    if K.r!=sum(map(len,L)): continue
    r,info=analyse(mod,None,W=2*N,sat=False)
    if r=='zero': continue
    ok1 = r not in ('nondirect','K4','pointrel0','pointrel1','pointrel2')
    # formal criterion: t = sum_j e_j (x) k_j  in A(x)K  (k_j in K); in block i it must lie in H_i (x) F_i
    Kb=K.basis(); d=len(Kb)
    # unknown coefficients: 3*d bits (s_lambda in A for each basis vector k_lambda); condition per i, per form phi_i:
    # (phi_i (x) id)(t) restricted to block i = sum_l phi_i(s_l) k_l|block i = 0
    rows=[]
    for i in range(N):
        a,b,_=Tp[i]; Hi={a,b,a^b}
        phi=[f for f in range(1,8) if all(bin(f&x).count('1')%2==0 for x in Hi)][0]
        for bit in (2*i,2*i+1):
            row=0
            for l,k in enumerate(Kb):
                if k>>bit&1:
                    for j in range(3):
                        if phi>>j&1: row|=1<<(3*l+j)
            rows.append(row)
    sol=len(nullspace(rows,3*d))
    ok2 = (sol==d)
    if ok1==ok2: agree+=1
    else: dis+=1
    cnt[(ok1,ok2)]=cnt.get((ok1,ok2),0)+1
print('agree',agree,'disagree',dis,cnt)
