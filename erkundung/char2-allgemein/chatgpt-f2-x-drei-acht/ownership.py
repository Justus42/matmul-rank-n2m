from slot import *
import ast

def decomposition(M,S):
    # A canonical linear right inverse of S, with coordinates in seven 5-bit slots.
    rows={}
    for P in PTS:
        for n in basis(M[P]):
            z=tensor(P,tensor(P,n,5),15); e=n<<((P-1)*5)
            while z:
                i=z.bit_length()-1
                if i not in rows:rows[i]=(z,e);break
                t,u=rows[i];z^=t;e^=u
    assert len(rows)==len(S)
    def dec(z):
        e=0
        while z:
            t,u=rows[z.bit_length()-1];z^=t;e^=u
        return tuple((e>>(5*i))&31 for i in range(7))
    return dec

def forced(V,Y,M,S):
    dec=decomposition(M,S);J=basis(set.intersection(*(set(M[P]) for P in PTS)))
    out=[]
    for p,q,l,g,e,x,y in V:
        F=[]
        for c,pp in enumerate((p,q,p^q)):
            avoid={pp}
            for j in range(2):
                if l>>j&1:
                    a,b,*_=Y[j];v=(a,b,a^b)[c]
                    if v:avoid.add(v)
            F.append(tuple(0 if P in avoid else rem(n,J) for P,n in zip(PTS,dec(g[c]))))
        out.append(F)
    return J,out

def test(z):
    src,k,d,c,p,r,L,l,de,s,DN,cap,b=z
    LL,U,M,S,I,SI,Y,V,bad,K=make(k+1,d,c,p,r,L)
    J,F=forced(V,Y,M,S);j=len(J)
    # group forced min. Every true key subset has at least five keys,
    # no more than 2 per frame. Additional keys only tighten these tests,
    # but full cross span must be met, hence enumerate subsets until spanning.
    base=len(SI);target=3*len(U)-base
    n=len(V);E=[rem(a[4],SI) for a in V]
    # canonical reduced columns for fast rank
    cache={}
    def testmask(mask):
        # overlap of forced images over J: <=k+j at a fixed point;
        # also global number of liftable slot directions (dimension of G').
        R=0;O=0
        for ip in range(7):
            B=[basis(F[i][cc][ip] for i in range(n) if mask>>i&1) for cc in range(3)]
            dims=sum(map(len,B)); rr=rank(x for b in B for x in b)
            if dims-rr>k+j:return None
            R+=dims; O+=dims-rr
        # exact missing common-slot budget: in projection onto N/J,
        # remaining maximal total rank of physical pure slots >= needed.
        return R,O
    # only subsets of size exactly 5..max(5,target) may not span if extra required.
    # full enumeration of actual key masks, tests no more than 12 active.
    hist=Counter();wit=None
    for mask in range(1<<n):
        cnt=mask.bit_count()
        if cnt<5 or cnt>12:continue
        Ls=Counter((V[i][0],V[i][1]) for i in range(n) if mask>>i&1)
        if max(Ls.values())>2:continue
        if rank(E[i] for i in range(n)if mask>>i&1)<target:continue
        hist['span']+=1
        val=testmask(mask)
        if val is None:continue
        hist['pass']+=1
        hist['cap',cnt]+=1
        if wit is None:wit=(mask,val)
    return (j,n,dict(hist),wit)
if __name__=='__main__':
    H=Counter()
    for line in open('slot.txt'):
        if not line.startswith('PASS'):continue
        z=ast.literal_eval(line.split(' cap ')[0][5:]);res=test(z)
        print(z,res,flush=True)
        H[z[0],z[1],'total']+=1;H[z[0],z[1],'pass']+=bool(res[3])
    print('summary',sorted(H.items()))
