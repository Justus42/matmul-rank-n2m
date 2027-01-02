from pilot import *
from dual import *
from peel import *
def main():
    T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
    X=direct(T,16,T,16)
    # Strictly nilpotent, not an idempotent: send the second copy into first.
    g=[0]*16+[1<<i for i in range(16)]
    e=idx(g);E=hspace(X,32,X,32)
    assert Bcoords(E,e)is not None and all(Blin(g,a)==0 for a in g)
    assert image_quot(X,32,e)==(16,79,16,79)
    print('nilpotent not idempotent: square zero, split 158 into 79 + 79')
    # One elementary rank-one map on actual79 cannot preserve S.
    e=1;assert Bcoords(hspace(T,16,T,16),e)is None
    print('negative: rank-one column map of atomic79 is not a morphism')
    # Hom detection insensitive to width basis (not merely literal block support).
    h=idmap(17);h[0]^=1<<16;h[16]^=h[0];h[0]^=h[16]
    assert rank(h)==17
    invh=[Bcoords(h,1<<i)for i in range(17)]
    hinvt=[sum(((invh[j]>>i)&1)<<j for j in range(17))for i in range(17)]
    Y=direct(T,16,unit(1),1)
    Y=[(a,transform(b,17,17,h),transform(c,17,17,hinvt))for a,b,c in Y]
    assert brent(Y,17)
    assert len(hspace(unit(1),1,Y,17))==1 and len(hspace(T,16,Y,17))==1
    print('sheared 79+6: both source blocks detected invariantly')
if __name__=='__main__':main()
