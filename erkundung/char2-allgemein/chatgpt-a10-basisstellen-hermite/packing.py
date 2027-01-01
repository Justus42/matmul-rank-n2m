#!/usr/bin/env python3
"""Independent raw combinatorial checks of the K0=1 budget."""
from itertools import combinations

def packs(n,target):
    pairs=list(combinations(range(n),2)); idx={x:i for i,x in enumerate(pairs)}
    ts=list(combinations(range(n),3))
    masks=[sum(1<<idx[p] for p in combinations(t,2)) for t in ts]
    def visit(i,k,used):
        if k==target:
            yield used
            return
        if len(ts)-i<target-k:return
        for j in range(i,len(ts)):
            if not (used&masks[j]):
                yield from visit(j+1,k+1,used|masks[j])
    yield from visit(0,0,0)
def check():
    assert not list(packs(5,3))
    print('5 points: no three pair-disjoint triples')
    edges=list(combinations(range(7),2))
    for k in (6,7):
        total=0
        for used in packs(7,k):
            total+=1
            rest=[pair for i,pair in enumerate(edges) if not used>>i&1]
            if k==6:
                assert len(rest)==3 and len(set(sum((list(t) for t in rest),[])))==3
                assert not any(set(x).isdisjoint(y) for x,y in combinations(rest,2))
            else:assert not rest
        print(f'7 points: {k} triples, labelled packings={total}, no admissible residual special pairs')
if __name__=='__main__': check()
