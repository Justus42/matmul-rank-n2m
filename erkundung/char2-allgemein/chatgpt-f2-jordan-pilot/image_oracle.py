"""Semantic local oracle for m19: direct trial of both scalar values at 7 lines."""
from itertools import product
from collections import Counter
slots=[(k,i,j) for k in range(3) for i in range(3) for j in range(i,3) if not(k==2 and (i==2 or j==2))]
assert len(slots)==15
def mask_eval(x,y,k):
    return sum(1<<l for l,(c,i,j) in enumerate(slots) if k==c and x>>i&1 and y>>j&1)
def ev_table(x,y):
    mask=[mask_eval(x,y,k) for k in range(3)]
    return [sum(((q&m).bit_count()%2)<<i for i,m in enumerate(mask)) for q in range(1<<15)]
def main():
    hit=0;bad=Counter();examples={}
    for N in range(1,8):
        line=[p for p in range(1,8) if not ((p&N).bit_count()%2)]
        a,b,c=line;assert c==a^b
        A,B,C,D,E=[ev_table(x,y) for x,y in [(a,a),(b,b),(c,c),(b,a),(a,b)]]
        for q,(qa,qb,qc,ba,ab) in enumerate(zip(A,B,C,D,E)):
            # Input oracle: enumerate possible linear scalar evaluations at all points.
            sol=[(u,v,(b if u else 0)^ba) for u,v in product((0,1),repeat=2) if qa==(a if u else 0) and qb==(b if v else 0) and qc==(c if u^v else 0)]
            assert len(sol)<=1
            oracle=sol[0][2] if sol else None
            # m19-image.cpp computation, separately encoded.
            u=(qa>>(a&-a).bit_length()-1)&1
            v=(qb>>(b&-b).bit_length()-1)&1
            m=ba^ab
            obs=(qa^(a if u else 0),qb^(b if v else 0),m^(a if v else 0)^(b if u else 0))
            actual=((b if u else 0)^ba) if obs==(0,0,0) else None
            assert actual==oracle
            hit+=oracle is not None
            mut={
              'omit mixed coefficient': ((b if u else 0)^ba) if obs[:2]==(0,0) else None,
              'erase lift': 0 if actual is not None else None,
              'wrong endpoint': ((a if u else 0)^ba) if actual is not None else None,
              'swap ordered endpoints correctly': ((a if v else 0)^ab) if actual is not None else None,
              'omit seventh normal': actual if N!=7 else None}
            for name,val in mut.items():
                if val!=oracle:
                    bad[name]+=1;examples.setdefault(name,(N,q,oracle,val))
    print('local decisions',7*(1<<15),'permitted',hit)
    for n in ('omit mixed coefficient','erase lift','wrong endpoint','swap ordered endpoints correctly','omit seventh normal'):
        print(n,'mismatches',bad[n],'first (N,Q,oracle,mutant)',examples.get(n))
    assert bad['omit mixed coefficient']>0 and bad['erase lift']>0 and bad['wrong endpoint']>0 and bad['omit seventh normal']>0
    assert bad['swap ordered endpoints correctly']==0
if __name__=='__main__':main()
