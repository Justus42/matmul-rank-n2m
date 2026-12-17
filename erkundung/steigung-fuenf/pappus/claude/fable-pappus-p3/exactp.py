# Same construction as exact.py over a prime field GF(P): the source of exact.py is reused with Fraction replaced by GF(P) elements.
import json, sys
def make(P):
    class G:
        __slots__=('v',)
        def __init__(s,x):
            if isinstance(x,G): s.v=x.v
            else: s.v=int(x)%P
        def __add__(s,o): return G(s.v+G(o).v)
        __radd__=__add__
        def __sub__(s,o): return G(s.v-G(o).v)
        def __rsub__(s,o): return G(G(o).v-s.v)
        def __mul__(s,o): return G(s.v*G(o).v)
        __rmul__=__mul__
        def __truediv__(s,o): return G(s.v*pow(G(o).v,P-2,P))
        def __rtruediv__(s,o): return G(G(o).v*pow(s.v,P-2,P))
        def __neg__(s): return G(-s.v)
        def __eq__(s,o): return s.v==G(o).v
        def __ne__(s,o): return s.v!=G(o).v
        def __bool__(s): return s.v!=0
        def __hash__(s): return hash(s.v)
        def __repr__(s): return str(s.v)
    src=open(__file__.replace('exactp.py','exact.py')).read()
    src=src.replace('from fractions import Fraction as Fr','').replace('Fr(','F(')
    src=src.replace("def f(x): return str(F(x))","def f(x): return str(F(x).v)")
    ns={'F':G}
    exec(src,ns)
    return ns
if __name__=='__main__':
    from reye import reye, framed
    pts,col,lines16=reye()
    FL=[tuple(tuple(int(x) for x in v) for v in framed(l)) for l in lines16]
    d=json.loads(open('kern-23-4-entwurf.txt').read().strip().split(' ',3)[3])
    W=json.load(open('kern-23-4-gewichte-modp.json'))
    for P in (5,7,13):
        ns=make(P)
        m,alg=ns['kernel_to_algorithm']([dict(g=FL[L][0],h=FL[L][1],w=wt) for L,wt in zip(d['lines'],W[str(P)])],4)
        out='reye_4x2x14_r89_gf%d.json'%P
        ns['dump'](alg,4,m,out,dict(note='<4,2,14> with 89 products over GF(%d) from the Reye kernel (ell=23,e=4)'%P,field='GF(%d)'%P,lines=d['lines'],weights=W[str(P)]))
        print(P,'m',m,'rank',len(alg))
