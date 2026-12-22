# placements: (M0 pure multiset color 0, M1 pure multiset color 1, (P1,P2)); orbit reps
from itertools import combinations_with_replacement, permutations
PTS=list(range(1,8))
def mat_apply(M,v):
    r=0
    for i in range(3):
        if v>>i&1: r^=M[i]
    return r
GL=[(a,b,c) for a,b,c in permutations(PTS,3) if c!=a^b]
assert len(GL)==168
def group_for(P):
    """group elements (g, swapcolors, swappackages) mapping package pair P to itself"""
    out=[]
    for g in GL:
        for ps in (0,1):
            Q=(P[0],P[1]) if not ps else (P[1],P[0])
            if (mat_apply(g,Q[0]),mat_apply(g,Q[1]))==P:
                for sw in (0,1): out.append((g,sw))
    return out
def canon(M0,M1,P,grp):
    best=None
    for g,sw in grp:
        A,B=(M0,M1) if not sw else (M1,M0)
        key=(tuple(sorted(mat_apply(g,x) for x in A)),tuple(sorted(mat_apply(g,x) for x in B)))
        if best is None or key<best: best=key
    return best
def placements():
    ms=list(combinations_with_replacement(PTS,5))
    out=[]
    for P in ((1,1),(1,2)):
        grp=group_for(P)
        seen=set()
        for M0 in ms:
            for M1 in ms:
                k=canon(M0,M1,P,grp)
                if k not in seen:
                    seen.add(k);out.append((k[0],k[1],P))
    return out
if __name__=="__main__":
    import pickle,time
    t=time.time()
    out=placements()
    print(len(out),time.time()-t)
    pickle.dump(out,open("placements.pkl","wb"))
