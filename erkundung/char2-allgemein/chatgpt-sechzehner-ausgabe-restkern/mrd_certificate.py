"""Finite exact certificate for the unrestricted Fano group price.
No solver, random search, floats or external packages."""
from itertools import combinations
from collections import Counter
from verify import basis, rank, null, inter, cols, cross, ten, xor

FR=sorted((cross(a,b),(a,b,a^b))for a in range(1,8)for b in range(1,8)if a!=b)
BX=[(p,c)for p in range(1,8)for c in range(3)]
NF=[[i for i,(n,fr)in enumerate(FR)if n==j]for j in range(1,8)]
BF={B:[i for i,(n,fr)in enumerate(FR)if fr[B[1]]==B[0]]for B in BX}

def coord(B,x):
    """Coordinates in the specified independent ordered basis, or None."""
    P={}
    for i,v in enumerate(B):
        h=1<<i
        while v:
            k=v.bit_length()-1
            if k not in P:P[k]=(v,h);break
            w,j=P[k];v^=w;h^=j
        assert v
    h=0
    while x:
        k=x.bit_length()-1
        if k not in P:return None
        w,j=P[k];x^=w;h^=j
    return h

def deps(C):
    """Coefficient-space kernel of a column list."""
    n=max((x.bit_length()for x in C),default=0)
    return null(cols(C,n),len(C))

def scalar():
    # Normal L: 2 rows/frame and 3 columns/box; quotient each local point line.
    M=[sum(1<<(3*BX.index((fr[k],k))+j)for k in (0,c)for j in range(3)if n>>j&1)for n,fr in FR for c in (1,2)]
    L=cols(M,63)
    assert len(M)==84 and rank(L)==39
    H=null(L,84);assert len(H)==45
    R=[]
    for p,c in BX:
        # Own line: (1,1),(1,0),(0,1); any vector off it.
        own=(3,1,2)[c];other=(1,2,1)[c]
        toggle=(0x16,0x15,0x15)[c]
        R.append(sum((other^(own if toggle>>k&1 else 0))<<(2*e)for k,e in enumerate(BF[p,c])))
    S=[sum(((r&h).bit_count()%2)<<j for j,h in enumerate(H))for r in R]
    T=[ten(c+1,8|p,4)for p,c in BX] # 8 effective bits: point affine coordinate, colour 1,2,3
    assert rank(T)==rank(S)==8
    # exact equality of kernels of syndrome columns and affine/Fano columns
    assert rank(deps(S))==rank(deps(T))==13
    assert rank(deps(S)+deps(T))==13
    # direct check binary simplex is the kernel of (1,p), rank 4
    At=[8|p for p in range(1,8)]
    simplex=[sum(((p>>j)&1)<<(p-1)for p in range(1,8))for j in range(3)]
    assert rank(At)==4 and rank(deps(At)+simplex)==3
    print('full scalar L rank',rank(L),'syndrome rank',rank(S),'affine point kernel',len(deps(At)))
    LL=[]
    for i,B in enumerate(BX):
            # preserve literal columns, not row-reduced combinations
        sel=[]
        for j in range(3):
            x=L[3*i+j]
            if rank(sel+[x])>len(sel):sel.append(x)
        assert len(sel)==2
        LL.extend(sel)
    K=deps(LL+R);d=len(K)
    assert len(LL)==42 and d==16
    V={B:[sum(((w>>j)&1)<<i for i,w in enumerate(K))for j in (2*k,2*k+1,42+k)]for k,B in enumerate(BX)}
    Z=[V[p,c][2]^V[p,2][2]for c in (0,1)for p in (1,2,4)]
    assert rank(Z)==6
    E=[null(sum((V[p,c]for c,p in enumerate(fr)),[]),d)for n,fr in FR]
    assert set(map(len,E))=={9}
    print('silent scalar code dimension',d,'frame spaces',dict(Counter(map(len,E))))
    return d,E,Z,[V[B][2]for B in BX]

def boxspaces(Q):return {B:basis(x for e in ids for x in Q[e])for B,ids in BF.items()}

def prune(Q,d,verbose=True):
    """Consequences of six-normal support and NK; preserves every admissible image."""
    for k in range(30):
        N=[basis(x for e in ids for x in Q[e])for ids in NF]
        U=null(sum((null(N[i]+N[j],d)for i,j in combinations(range(7),2)),[]),d)
        Y=[inter(C,U,d)for C in Q]
        for (p,c),I in BF.items():
            normals=[n for n in range(1,8)if not(p&n).bit_count()%2]
            # In dimension 3*d compute sum n⊗U_{B,n}; preimage of both basis normals.
            W=[ten(n,x,d)for e in I for n,fr in [FR[e]]for x in Q[e]]
            HW=null(W,3*d);q=2**d-1
            Z=null([xor((h>>(j*d))&q for j in range(3)if n>>j&1)for h in HW for n in normals[:2]],d)
            for e in I:Y[e]=inter(Y[e],Z,d)
        if verbose:print('  prune',k,'global',len(U),'slot dims',dict(sorted(Counter(map(len,Y)).items())))
        for A,B in zip(Q,Y):assert rank(A+B)==len(A)
        if sum(map(len,Y))==sum(map(len,Q)):return Y
        Q=Y
    raise AssertionError('pruning did not stabilize')

def compress(Q,d,obs):
    C=basis(sum(Q,[]));q=lambda x:coord(C,x)
    R=[[q(x)for x in A]for A in Q]
    O=[sum(((a&x).bit_count()%2)<<i for i,x in enumerate(C))for a in obs]
    return R,len(C),O

def lift(Q,d):
    B=boxspaces(Q);offs={};N=0;dirs={}
    for p,c in BX:
        U=B[p,c];offs[p,c]=N;N+=2*len(U)
        dirs[p,c]=[j for j in range(3)if (1<<j)!=(p&-p)]
    def ev(B0,n,x):
        U=B[B0];z=coord(U,x);assert z is not None
        return sum(z<<(offs[B0]+k*len(U))for k,j in enumerate(dirs[B0])if n>>j&1)
    eq=[ev((fr[0],0),n,x)^ev((fr[c],c),n,x)for (n,fr),U in zip(FR,Q)for x in U for c in (1,2)]
    G=[]
    for i in range(d):
        for j in range(3):
            v=0
            for p,c in BX:
                U=B[p,c];z=sum(((x>>i)&1)<<k for k,x in enumerate(U))
                w=1<<j
                if w&(p&-p):w^=p
                for k,jj in enumerate(dirs[p,c]):
                    if w>>jj&1:v|=z<<(offs[p,c]+k*len(U))
            G.append(v)
    G=basis(G);assert all(not((h&r).bit_count()%2)for h in G for r in eq)
    K=null(eq,N);gg=G[:];HH=[]
    for h in K:
        if rank(gg+[h])>len(gg):gg=basis(gg+[h]);HH.append(h)
    assert rank(gg+K)==len(gg)==len(K)
    assert len(G)==3*d
    def val(B0,h,x):
        return sum(((h&ev(B0,1<<j,x)).bit_count()%2)<<j for j in dirs[B0])
    R=[]
    for (n,fr),U in zip(FR,Q):
        ZZ=[];H=[]
        for x in U:
            new=0;coefs=0
            for i,h in enumerate(HH):
                a,b,c=[val((p,k),h,x)for k,p in enumerate(fr)]
                z=coord([fr[0],fr[2]],a^c);w=coord([fr[1],fr[2]],b^c)
                assert z is not None and w is not None
                coefs|=(((z^w)>>1)&1)<<i
                new|=(c^(fr[2]if z>>1 else 0))<<(3*i)
            ZZ.append(x|(new<<d));H.append(coefs)
        R.append([xor(ZZ[i]for i in range(len(ZZ))if h>>i&1)for h in deps(H)])
    print('normal lift: d,S,rank,num extra,slot dims',d,N//2,rank(eq),len(HH),dict(sorted(Counter(map(len,R)).items())))
    return R,d+3*len(HH),len(HH)

def testcase(H,tag):
    d,E,Z,obs=scalar()
    # Restrict the six point-difference coordinates to H; the condition is checked on all outputs.
    rows=[xor(Z[j]for j in range(6)if a>>j&1)for a in null(H,6)]
    Q=[inter(W,null(rows,d),d)for W in E]
    print('test',tag,'H',H,'initial spaces',dict(Counter(map(len,Q))))
    Q=prune(Q,d);Q,d,obs=compress(Q,d,obs)
    print('  before lift: d',d,'a-rank',rank(obs))
    d0=d
    Q,d,z=lift(Q,d)
    # Stronger test: only class coefficient zero; no use of global lifts for main MRD case.
    Qproj=[basis(x&((1<<d0)-1)for x in U)for U in Q]
    Qclass=prune(Qproj,d0)
    print('  class-only result rank',rank(sum(Qclass,[])),'slot dimension sum',sum(map(len,Qclass)))
    if tag=='MRD dimension 3':
        assert not any(Qclass)
        N=[basis(x for e in ids for x in Qproj[e])for ids in NF]
        pair=null(sum((null(N[i]+N[j],d0)for i,j in combinations(range(7),2)),[]),d0)
        assert not pair
        print('  pair-normal intersection already zero (NK not needed in final step)')
    Q=prune(Q,d);Q,d,obs=compress(Q,d,obs)
    print('  after lift: d',d,'a-rank',rank(obs))
    return Q,d,obs,z

def price_controls():
    from verify import load,brent
    for label,m,T in load():
        brent(T,m);D=[[]for _ in range(3)];rows=[];O=[];Y=[0,0,0]
        for a,b,c in T:
            p=sum(((a>>(2*i))&1)<<i for i in range(3));q=sum(((a>>(2*i+1))&1)<<i for i in range(3))
            x=b>>m;y=b&((1<<m)-1);row=((p,x),(q,y),(p^q,x^y))
            dd=[ten(p0,x0,m)for p0,x0 in row]
            for i,v in enumerate(dd):D[i].append(v)
            rows.append(sum(v<<(i*3*m)for i,v in enumerate(dd)))
            if p and q and p!=q:O.append(row)
            else:
                c0=next(i for i,(p0,x0)in enumerate(row)if not p0);Y[c0]+=1
        d0=rank(sum(D,[]));o=len(O)
        s1=o-(3*m-d0);s2=sum(rank(X)for X in D)-d0;s3=sum(rank(rows)-rank(X)-y for X,y in zip(D,Y))
        omega=[ten(p,x,m)for row in O for p,x in row]
        G={(p,c):basis(x for row in O for q,x in [row[c]]if q==p)for p in range(1,8)for c in range(3)}
        delta=sum(map(len,G.values()))-rank(omega)
        ell=m-rank(sum(G.values(),[]));k=5*m-len(T)
        assert s1+s2+s3==2*(len(T)-6*m+o)
        rhs=16*k+17*ell+8*(s2+s3)-10*(s1+delta)
        assert m>=rhs
        print('full rate control',label,'sigmas',(s1,s2,s3),'Delta',delta,'l',ell,'m',m,'lower',rhs)
def main():
    H=[1|(2<<3),2|(4<<3),4|(3<<3)]
    # MRD plane from irreducible z^3+z+1: seven nonzero matrices rank 2.
    assert rank(H)==3
    assert all(v&7 and v>>3 and (v&7)!=(v>>3)for v in [xor(H[i]for i in range(3)if h>>i&1)for h in range(1,8)])
    Q,d,obs,z=testcase(H,'MRD dimension 3')
    assert d==0 and rank(obs)==0 and z==3
    # Counterprobes: rank-one direction, and rank-two direction.
    # The rank-one direction is NOT cut by the same certificate.
    Q,d,obs,z=testcase([1],'rank-one direction')
    assert d==7 and rank(obs)==4 and z==1
    # Verify an explicit genuine local universal coefficient/right-value model (no full target cover).
    from verify import universal
    F0=[(n,fr,a)for(n,fr),U in zip(FR,Q)for a in U]
    D=universal(F0,d)
    assert D==(98,84,175,84,0)
    print('rank-one local model (m,o,D0,class rank,defect)',D,'coverage gap',3*D[0]-D[2]-D[3])
    Q,d,obs,z=testcase([17],'rank-two direction')
    assert d==0 and rank(obs)==0 and z==7
    price_controls()
    print('MRD certificate passed. General independent-class group price S+defect >= 10*b.')
if __name__=='__main__':main()
