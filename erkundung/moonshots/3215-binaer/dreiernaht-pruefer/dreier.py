#!/usr/bin/env python3
"""Exakte Nahtsuche für die fünf binären 79er. Nur Python-Standardbibliothek."""
import argparse, collections, itertools, json, pathlib

def masks(matrix):
    return sum(int(x) << k for k,x in enumerate(itertools.chain.from_iterable(matrix)))

def terms(path):
    return [tuple(masks(t[k]) for k in ('u','v','w')) for t in json.loads(path.read_text())]

def product(a,b,m):
    return sum(b << (2*m*i) for i in range(6) if a>>i&1)

def target(m):
    return [(1<<(2*m*(2*i)+j)) ^ (1<<(2*m*(2*i+1)+m+j))
            for i in range(3) for j in range(m)]

def brent(q,m):
    out=[0]*(3*m)
    for a,b,c in q:
        assert 0<a<64 and 0<b<1<<(2*m) and 0<c<1<<(3*m)
        v=product(a,b,m)
        for i in range(3*m):
            if c>>i&1:out[i]^=v
    assert out==target(m)

def basis(xs):
    b={}
    for x in xs:
        while x:
            p=x.bit_length()-1
            if p not in b:
                b[p]=x
                break
            x^=b[p]
    return b

def canonical(xs):
    b=sorted(basis(xs).items(),reverse=True)
    return tuple(quotient(x,[(j,y) for j,y in b if j<p]) for p,x in b)

def quotient(x,b):
    for p,y in b:
        if x>>p&1:x^=y
    return x

def code(q):
    g=[product(a,b,16) for a,b,_ in q]
    assert len(basis(g))==79
    # In each of the 3 disjoint pairs of row indices for C, erase one coordinate
    # by adding the corresponding target vector. Keep the representative rows.
    def project(x):
        y=[(x>>(16*j))&65535 for j in range(12)]
        for p in (0,4,8):y[p+3]^=y[p]
        return sum(y[j]<<(16*i) for i,j in enumerate(k for k in range(12) if k not in (0,4,8)))
    B=list(basis(map(project,g)).values())
    assert len(B)==31
    return B

def contraction_rows(B,t):
    """16 images of coordinate duals of E, expressed as 31-bit equations."""
    images=[]
    for g in B:
        y=0
        for i in range(9):
            if t>>i&1:y^=(g>>(16*i))&65535
        images.append(y)
    return [sum(int(v>>j&1)<<i for i,v in enumerate(images)) for j in range(16)]

def nullspace(rows,n):
    b=sorted(basis(rows).items())
    out=[]
    pivots={j for j,_ in b}
    for i in range(n):
        if i not in pivots:
            x=1<<i
            for j,y in b:
                if (y&x).bit_count()%2:x^=1<<j
            out.append(x)
    assert len(out)+len(b)==n
    assert all(not ((x&y).bit_count()%2) for x in out for _,y in b)
    return out

def span(xs):
    result=[0]
    for v in xs:result += [v^u for u in result]
    return result

def low_support(g):
    B={}
    for j in range(9):
        x=g>>(16*j)&65535
        while x:
            p=x.bit_length()-1
            if p not in B:
                B[p]=x
                if len(B)>3:return None
                break
            x^=B[p]
    return tuple(sorted(span(B.values())[1:]))

def enumerate_low(B):
    # Deterministic choice for efficiency only; every 4D probing space is complete.
    rs={t:contraction_rows(B,t) for t in range(1,512)}
    dims={t:31-len(basis(a)) for t,a in rs.items()}
    codes=[0]
    chosen=[]
    for i in range(4):
        t=min((t for t in rs if t not in codes),
              key=lambda t:(sum(1<<dims[t^u] for u in codes),t))
        chosen.append(t)
        codes += [t^u for u in codes]
    assert len(set(codes))==16
    out={}
    hits=0
    for t in codes[1:]:
        N=nullspace(rs[t],31)
        assert len(N)==dims[t]
        img=[]
        for x in N:
            y=0
            for j,v in enumerate(B):
                if x>>j&1:y^=v
            img.append(y)
        A=span(img)
        hits+=len(A)-1
        for a in A[1:]:
            w=low_support(a)
            if w is not None:out[a]=w
    return chosen,hits,collections.Counter(out.values())

def join3(A,B):
    # A and B store exactly all nonzero directions of their respective spans.
    C=set(A)|set(B)|{x^y for x in A for y in B if x!=y}
    return tuple(sorted(C)) if len(C)==7 else None

def lambdas(S):
    x=S[0];y=S[1];z=next(v for v in S if v not in (x,y,x^y))
    return x,y,z

def planes(S):
    return {tuple(sorted((x,y,x^y))) for i,x in enumerate(S) for y in S[i+1:]}

def evaluate(H):
    lines={S[0]:c for S,c in H.items() if len(S)==1}
    pair={S:c for S,c in H.items() if len(S)==3}
    trip={S:c for S,c in H.items() if len(S)==7}
    # Independent quantity derived from the exact list, not inherited.
    assert max(lines.values(),default=0)<=1
    C=set(trip)
    byline=collections.defaultdict(list)
    for L in pair:
        for x in L:byline[x].append(L)
        # One arbitrary completion also covers the case where all nonzero
        # low-rank words inside a candidate 3-space are confined to L.
        y=next(y for y in range(1,65536) if y not in L)
        C.add(join3(L,(y,)))
        for x in lines:
            if x not in L:C.add(join3(L,(x,)))
    for a in byline.values():
        for i,L in enumerate(a):
            for M in a[i+1:]:C.add(join3(L,M))
    assert None not in C
    # A 3-space outside C has only rank-one words, or it is dominated by
    # an arbitrary completion of a single plane.
    maxplane=max([4]+[1+pair[L]+sum(lines.get(x,0) for x in L) for L in pair])
    assert maxplane&(maxplane-1)==0
    outside_bound=9+max(3,maxplane.bit_length()-1)
    Hc=collections.Counter()
    high=[]
    best=(-1,())
    for S in C:
        n=1+sum(lines.get(x,0) for x in S)+sum(pair.get(L,0) for L in planes(S))+trip.get(S,0)
        assert n&(n-1)==0
        d=9+n.bit_length()-1
        Hc[d]+=1
        if d>=13:high.append((d,S))
        best=max(best,(d,S))
    return lines,pair,trip,C,Hc,best,outside_bound,high

def cut(q,S):
    b=sorted(basis(S).items(),reverse=True)
    free=[j for j in range(16) if j not in dict(b)]
    assert len(free)==13
    def proj(x):
        y=quotient(x,b)
        return sum(int(y>>j&1)<<i for i,j in enumerate(free))
    U={};chosen=[]
    for a,r,_ in q:
        t=proj(r&65535)|(proj(r>>16)<<13)
        v=product(a,t,13)
        g=1<<len(chosen)
        while v:
            p=v.bit_length()-1
            if p not in U:
                U[p]=(v,g)
                chosen.append([a,t,0])
                break
            w,h=U[p]
            v^=w;g^=h
    for i,v in enumerate(target(13)):
        g=0
        while v:
            w,h=U[v.bit_length()-1];v^=w;g^=h
        for j,t in enumerate(chosen):
            if g>>j&1:t[2]|=1<<i
    return [t for t in chosen if t[2]],len(chosen)

def direct_dim(B,S):
    piv=sorted(basis(S).items(),reverse=True)
    W=[]
    for g in B:
        W.append(sum(quotient((g>>(16*j))&65535,piv)<<(16*j) for j in range(9)))
    return 40-len(basis(W))

def main():
    args=argparse.ArgumentParser()
    args.add_argument('paths',nargs='+',type=pathlib.Path)
    args.add_argument('--check-all',action='store_true',help='direkter Dimensionsvergleich für alle Kandidaten')
    a=args.parse_args()
    seen={}
    for path in a.paths:
        q=terms(path);assert len(q)==79;brent(q,16)
        B=code(q)
        # Compare actual canonical bases of the 192-dimensional spaces,
        # not fingerprints and not only equality of histograms.
        key=canonical(product(x,y,16) for x,y,_ in q)
        if key in seen:
            representative,d,S=seen[key]
            print(path.name,'Brent16=9216','P_identical_to=',representative,flush=True)
        else:
            probe,hits,H=enumerate_low(B)
            lines,pair,trip,C,hist,(d,S),outside,high=evaluate(H)
            counts=[sum(table.values()) for table in (lines,pair,trip)]
            print(path.name,'Brent16=9216','probe=',probe,'kernel_visits=',hits,
                  'words_by_rank=',counts,'supports=',list(map(len,(lines,pair,trip))),
                  'candidates=',len(C),'hist=',sorted(hist.items()),
                  'bound_outside=',outside,flush=True)
            assert d>=outside
            for z,Z in high:assert direct_dim(B,Z)==z
            maxima=sorted(lambdas(Z) for z,Z in high if z==d)
            print(' direct_high_checks=',len(high),'all_maximum_S_bases=',maxima,flush=True)
            seen[key]=(path.name,d,S)
        if a.check_all and path.name==seen[key][0]:
            for Z in C:
                f=1+sum(lines.get(x,0) for x in Z)+sum(pair.get(L,0) for L in planes(Z))+trip.get(Z,0)
                assert direct_dim(B,Z)==8+f.bit_length()
        assert d>=12 and d==direct_dim(B,S)
        out,r=cut(q,S)
        assert 79-r==d
        brent(out,13)
        name=path.stem+'.m13.json'
        pathlib.Path(name).write_text(json.dumps(out,separators=(',',':'))+'\n')
        print(' max=',d,'S_basis=',lambdas(S),'image_dim=',r,'products=',len(out),'Brent13=6084',name,flush=True)
if __name__=='__main__':main()
