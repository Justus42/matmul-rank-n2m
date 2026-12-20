from itertools import product
from dataclasses import dataclass

def parity(x): return x.bit_count() & 1
def dot(x,y): return parity(x&y)

def rk(vectors):
    basis={}
    for x in vectors:
        while x:
            k=x.bit_length()-1
            if k not in basis:
                basis[k]=x
                break
            x^=basis[k]
    return len(basis)

@dataclass(frozen=True)
class Term:
    j: int
    left: int        # six left coefficients, successive row pairs
    right: int       # two rows, m bits per row
    out: int         # three output rows, m bits per row

def beta(j,b,m):
    xi=j+1
    return (b if xi&1 else 0) | (b<<m if xi&2 else 0)

def right(j,b,R,m):
    ans=0
    for i in range(3):
        part=b&R[i]
        if part:
            assert j!=i
            k=3-i-j
            lam=next(v for v in (1,2,3) if dot(v,j+1) and not dot(v,k+1))
            ans|=beta(lam-1,part,m)
    return ans

def brent(A,B,m):
    mask=(1<<m)-1
    b0,b1=B&mask,B>>m
    out=0
    for i in range(3):
        q=(b0 if (A>>(2*i))&1 else 0)^(b1 if (A>>(2*i+1))&1 else 0)
        out|=q<<(i*m)
    return out

def evaluate(L,A,B,group=None):
    out=0
    for t in L:
        if (group is None or group==t.j) and dot(t.left,A) and dot(t.right,B):
            out^=t.out
    return out

def group_product(t,m):
    return sum(t.right<<(i*2*m) for i in range(6) if (t.left>>i)&1)

# Local table: (group, H mask of left form, right column-word, H output family, normal word).
# H family -1 = no H output. The other values label output rows 0 and 1.
TABLE=[
    (0,1,2,0,2),(0,0,4,0,4),(0,3,6,0,0),
    (1,8,1,1,2),(1,0,4,1,7),(1,12,5,1,3),
    (2,9,3,-1,2),(2,12,1,-1,3),
]

def gadget(m,off):
    L=[]
    for j,l,b,h,n in TABLE:
        H=0 if h<0 else 7<<(off+h*m)
        L.append(Term(j,l|((j+1)<<4),right(j,b<<off,[1<<(off+i) for i in range(3)],m),H|(n<<(off+2*m))))
    return L

def construct(m,k,extra):
    # k separate copies. Unused columns all assigned to R_2.
    # extras: all extra H directions lie in outer row 0 only.
    L=[];R=[0]*3
    for s in range(k):
        L+=gadget(m,3*s)
        for j in range(3):R[j]|=1<<(3*s+j)
    off=3*k
    if extra: assert off<m
    for col in range(off,m):
        R[2]|=1<<col
        for j in (0,1):
            # One selected normal slot gets extra independent H products.
            e0=(1<<col)<<(2*m)
            X=[1<<i for i in extra[4*j:4*j+4]] if col==off else []
            L.append(Term(j,(j+1)<<4,right(j,1<<col,R,m),e0^sum(X)))
            for l,x in enumerate(X):
                L.append(Term(j,((j+1)<<4)|(1<<l),right(j,1<<col,R,m),x))
    return L,R,[7<<(3*s) for s in range(k)]

def verify(m,k,extra,expected):
    L,R,U=construct(m,k,extra)
    M=(1<<m)-1
    g=rk(t.out&((1<<(2*m))-1) for t in L)
    # Construct G already equals H tensor U + the extra row-0 directions.
    GU=U+[1<<i for i in extra]
    assert rk(GU)==len(GU)
    assert g==2*k+len(extra)
    t=k
    assert (len(L),g,t)==expected
    assert g==len(L)-2*m
    assert rk([z.right for z in L])==2*m
    assert rk([group_product(z,m) for z in L])==len(L)
    assert sum(rk(z.out&((1<<(2*m))-1) for z in L if z.j==j) for j in range(3))==g
    for j in range(3):
        J=[x for x in L if x.j==j]
        assert rk(z.out for z in J)==len(J)
        assert rk(z.right for z in J)==m-R[j].bit_count()
        for z in J:
            assert z.left>>4==j+1
            # R_j contributes no right coefficient in group j.
            assert z.right & (R[j]|(R[j]<<m))==0
    for l in range(6):
        A=1<<l
        if l>=4:
            for b in range(2*m):
                B=1<<b
                assert evaluate(L,A,B)==brent(A,B,m)
        for u in U:
            for B in (u,u<<m):
                assert evaluate(L,A,B)==brent(A,B,m)
    return L,R,U

def constructZ(m,k,extra):
    L=[];R=[0]*3
    bb=[[1,2,3,6,7],[2,6],[1]]
    top=[(25,30),(),()];AA=[[21,20,29,4],[0,0,0,2],[1,1,1,1]]
    NN=[[0,3,5,0,4],[6,4],[1]]
    for s in range(k):
        sh=3*s; Rloc=[0,1<<sh,6<<sh]
        R=[x|y for x,y in zip(R,Rloc)]
        for j in range(3):
          for t,b in enumerate(bb[j]):
            a=sum(1<<l for l in range(4) if AA[j][l]>>t&1)|((j+1)<<4)
            C=sum((3<<sh)<<(slot*m) for slot,v in enumerate(top[j]) if v>>t&1)|NN[j][t]<<(sh+2*m)
            L.append(Term(j,a,right(j,b<<sh,Rloc,m),C))
    off=3*k
    if extra: assert off<m
    for col in range(off,m):
        R[2]|=1<<col
        for j in (0,1):
            e0=(1<<col)<<(2*m)
            X=[1<<i for i in extra[4*j:4*j+4]] if col==off else []
            L.append(Term(j,(j+1)<<4,right(j,1<<col,R,m),e0^sum(X)))
            for l,x in enumerate(X): L.append(Term(j,((j+1)<<4)|(1<<l),right(j,1<<col,R,m),x))
    return L,R,[3<<(3*s) for s in range(k)]


def output_rank(m,L):
    return rk(brent(1<<l,1<<b,m)^evaluate(L,1<<l,1<<b)
              for l in range(4) for b in range(2*m))

def full_three():
    m=3; O,R,U=construct(m,1,[])
    verify(m,1,[],(8,2,1))
    # (left mask, right mask) in H and Y/<111>, using complement e0,e1.
    pairs=[(2,10),(3,2),(4,5),(5,3),(6,6),(10,12),(12,4)]
    products=[sum(b<<(4*i) for i in range(4) if (a>>i)&1) for a,b in pairs]
    combo={0:0}
    for i,w in enumerate(products):
        combo.update({v^w:c^(1<<i) for v,c in list(combo.items())})
    assert len(combo)==128
    Q=[]
    for z in range(9):
        word=0
        for i,k in product(range(4),range(4)):
            b=1<<((k//2)*3+(k%2))
            v=brent(1<<i,b,3)^evaluate(O,1<<i,b)
            word|=((v>>z)&1)<<(4*i+k)
        Q.append(combo[word])
    I=[]
    for j,(a,b) in enumerate(pairs):
        beta3=0
        for row in range(2):
            lo=(b>>(2*row))&3
            extension=lo | (parity(lo)<<2)
            beta3|=extension<<(3*row)
        out=sum(((q>>j)&1)<<z for z,q in enumerate(Q))
        I.append(Term(-1,a,beta3,out))
    assert len(I+O)==15
    for i,k in product(range(6),repeat=2):
        assert evaluate(I+O,1<<i,1<<k)==brent(1<<i,1<<k,3)
    assert rk([group_product(z,m) for z in O+I])==15
    # j=0, i=1 in zero-based notation; the normal contributions cancel globally.
    assert evaluate(O,3,beta(1,7,3),group=0)==7|(2<<6)
    assert (evaluate(O,3,beta(1,7,3),group=1)^evaluate(O,3,beta(1,7,3),group=2))==2<<6
    # The third product of group 0 is a rank-one slice with nonzero H-part.
    C0=[z.out for z in O if z.j==0]
    assert len(C0)==3 and rk(C0)==3
    coords={0:0}
    for i,v in enumerate(C0):
        coords.update({w^v:c^(1<<i) for w,c in list(coords.items())})
    assert coords[7]&4 and coords[2<<6]&4
    assert dot(O[2].right,beta(1,7,3)) and dot(O[2].left,2)
    print("m=3 full rank-15 decomposition; mixed normal contributions cancel.")

def arithmetic():
    for delta in (10,11,12):
        keep=[]
        for g in range(delta+1):
            for t in range(g//2+1):
                r=38-delta
                R=(92-3*g-t)//2
                if R<=r: keep.append((g,t,r-R,t-2*(r-R)))
        print("delta",delta,"(g,t,e,s_min)",keep)
    full_three()
    for k,extra,expected in [(4,[1,2,4],(37,11,4)),
                              (3,[1,2,4,5,7,8],(38,12,3)),
                              (4,[1,2,4,5],(38,12,4))]:
        original=globals()["construct"]
        globals()["construct"]=constructZ
        L,R,U=verify(13,k,extra,expected)
        globals()["construct"]=original
        print("m=13 partial",expected,"residual output rank",output_rank(13,L))


def lin_kernel(vs):
    base={}
    ker=[]
    for i,x in enumerate(vs):
        v=x;w=1<<i
        while v:
            k=v.bit_length()-1
            if k not in base:base[k]=(v,w);break
            y,z=base[k];v^=y;w^=z
        if not v:ker.append(w)
    return ker
from itertools import combinations

def row_span(m,k,extra,r):
    L,R,U=constructZ(m,k,extra)
    M=[]
    W=[]
    for b in range(m):
        v=1<<b
        if rk(U+W+[v])>len(U+W):W.append(v)
    e=2*len(W)
    for o in range(3*m):
        x=0
        for a,b in product(range(4),range(e)):
            B=W[b%len(W)]<<(m*(b//len(W)))
            c=brent(1<<a,B,m)^evaluate(L,1<<a,B)
            x|=((c>>o)&1)<<(e*a+b)
        M.append(x)
    S={}
    for v in M:
        while v:
            i=v.bit_length()-1
            if i not in S: S[i]=v;break
            v^=S[i]
    def rem(v):
        for i,x in sorted(S.items(),reverse=True):
            if (v>>i)&1:v^=x
        return v
    rankone=lambda a,b: sum(b<<(i*e) for i in range(4) if (a>>i)&1)
    groups=[[rankone(a,b) for b in lin_kernel([rem(rankone(a,1<<i)) for i in range(e)])] for a in range(1,16)]
    inside=rk(v for grp in groups for v in grp)
    print("S",len(S),"rank1 span in S",inside)
    if r==len(S):
        assert inside<r
    else:
        assert r==len(S)+1
        # A nonzero coset adds at most one independent vector per left direction.
        # If S has dimension 26 and its internal rank-one span has rank 14,
        # at least 12 left directions are needed even to reach S's dimension.
        active=len(S)-inside
        free=[j for j in range(e*4) if j not in S]
        masks=[]
        for a in range(1,16):
            vals=[rem(rankone(a,1<<i)) for i in range(e)]
            par=[sum(((v>>j)&1)<<i for i,v in enumerate(vals)) for j in free]
            masks.append(lin_kernel(par))
        assert all(rk(v for i in inds for v in masks[i])==len(free)
                   for inds in combinations(range(15),active))
        print("no nonzero coset shared by",active,"left directions")

if __name__=="__main__":
    arithmetic()
    row_span(13,4,[1,2,4],27)
    row_span(13,3,[1,2,4,5,7,8],26)
    row_span(13,4,[1,2,4,5],26)

