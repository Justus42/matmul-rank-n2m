from itertools import product
from collections import Counter
def rk(xs):
    b={}
    for x in xs:
        while x:
            k=x.bit_length()-1
            if k in b:x^=b[k]
            else:b[k]=x;break
    return len(b)
def span(xs):
    s={0}
    for x in xs:s|={x^y for y in s}
    return s
def tp(p,x,m):
    return sum(x<<(m*i) for i in range(3) if p>>i&1)
def pfad(p,q,x,y,m):
    return tp(p,x,m)|(tp(q,y,m)<<(3*m))|(tp(p^q,x^y,m)<<(6*m))
def tensor(p,q,x,y,m):
    return tp(p,x,m)|(tp(p,y,m)<<(3*m))|(tp(q,x,m)<<(6*m))|(tp(q,y,m)<<(9*m))
def cross(a,b):
    return (((a>>1&1)*(b>>2&1) ^ (a>>2&1)*(b>>1&1))
        | (((a>>2&1)*(b&1) ^ (a&1)*(b>>2&1))<<1)
        | (((a&1)*(b>>1&1) ^ (a>>1&1)*(b&1))<<2))
def xors(xs):
    v=0
    for x in xs:v^=x
    return v

EPS=((1,0,1),(0,1,1),(1,1,0))

# Exact scalar obstruction, using all nine keys as a generous superset.
# Unlike a naked projection rank, this uses classes modulo E_Y.
def scalar_check(m,eps):
    P,Q,U=m["P"],m["Q"],m["carrier_point"]
    columns=[[],[],[]]
    for p,q,a,b in m["keys"]:
        A=(P if a&1 else 0)^(Q if a&2 else 0)
        B=(P if b&1 else 0)^(Q if b&2 else 0)
        for x,y in product(range(2),repeat=2):
            # raw wedge constraints for scalar phi(X) subset <U>.
            got=(cross(p,U*x),cross(q,U*y),cross(p^q,U*(x^y)))
            need=tuple(cross(t,U) if ep else 0 for t,ep in zip((A,B,A^B),eps))
            if got!=need:continue
            # Fable Satz 1, each corrected class after chi.
            z=((q if x else 0)^(B if eps[0] else 0),
               (p if y else 0)^(A if eps[1] else 0),
               (q if x^y else 0)^(B if eps[2] else 0))
            for c in range(3):columns[c].append(z[c])
    r=tuple(rk([U]+col)-1 for col in columns)
    return r

# Pencil on the 55er quotient:
# X'=(A tensor M) + B, dim M=3, dim B=2, with U=4, B=A/<U>.
# A second aligning map psi_2 = F(P tensor alpha)+T b.
# F_i: A -> B, T: B->B; normalize low bit 0 by projected H and psi_1.
def ev(a,p,n):
    return ((a&p).bit_count()&1)|(((a>>n & p).bit_count()&1)<<1)
def perp(p):return ((p&1)<<1)|(p>>1&1)
def R(P,h):
    return tp(P,h&7,3)|(((P&3) if h&8 else 0)<<9)

def pure_formula(F,T):
    h=0;rows=[]
    for P in (1,2,3,5,6,7):
        b=P&3;f=perp(b)
        row=sum(((ev(F[i],P,3)&f).bit_count()&1)<<i for i in range(3))|(((ev(T,b,2)&f).bit_count()&1)<<3)
        rows.append(row);h+=bool(row)
    urows=[sum(((ev(F[i],4,3)>>j)&1)<<i for i in range(3)) for j in range(2)]
    r=rk(urows);g=rk(rows+urows)
    return 23-h-r+g

def allowed(F,T):
    A={}
    for P in range(1,8):
        A[P]=set()
        for h in range(16):
            v=xors(ev(F[i],P,3) for i in range(3) if h>>i&1)
            if h&8:v^=ev(T,P&3,2)
            if v in (0,P&3):A[P].add(h)
    return A

def direct_tensor_check(F,T):
    A=allowed(F,T)
    pure=[tp(P,R(P,h),11) for P in A for h in A[P]]
    # Every projected Omega uses a single common h in A_P,A_Q,A_(P+Q).
    O=[tp(q,R(p,h),11) for p in range(1,8) for q in range(1,8) if q!=p for h in A[p]&A[q]&A[p^q]]
    return rk(pure),rk(pure+O)

def pencil_table():
    # 27 point-coordinate generators; four explicit relations from common M
    # coordinates and common B coordinate. Their rank and the dimension
    # of the unrestrained span are checked independently.
    base=[]
    for p in range(1,8):
        for i in range(3):base.append(tp(p,R(p,1<<i),11))
        if p!=4:base.append(tp(p,R(p,8),11))
    assert len(base)==27 and rk(base)==23
    assert direct_tensor_check((0,0,0),0)==(23,33)
    hist=Counter();full=Counter()
    for F in product(range(0,64,2),repeat=3):
        for T in range(0,16,2):
            if not(any(F) or T):continue
            n=pure_formula(F,T);hist[n]+=1
            if n<21:continue
            a,b=direct_tensor_check(F,T)
            assert a==n,(F,T,a,n)
            full[(n,b)]+=1
    assert sum(hist.values())==2**18-1
    assert sum(full.values())==sum(v for k,v in hist.items() if k>=21)
    assert all(b<33 for (a,b) in full)
    print("nonzero normalized pencils",sum(hist.values()),"pure histogram",sorted(hist.items()))
    print("direct full-span checks",sum(full.values()),"pure/joint rank histogram",sorted(full.items()))
    print("pencils spanning 33",0)


