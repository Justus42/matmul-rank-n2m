from pilot import *
def complete_products(P,m):
    D={};pairs=[]
    for a,b in P:
        x=ten(a,b,2*m);h=1<<len(pairs)
        while x:
            i=x.bit_length()-1
            if i not in D:D[i]=x,h;break
            y,k=D[i];x^=y;h^=k
        if x:pairs.append((a,b))
    def coord(x):
        h=0
        while x:
            i=x.bit_length()-1
            assert i in D
            y,k=D[i];x^=y;h^=k
        return h
    C=[0]*len(pairs)
    for i in range(3):
        for k in range(m):
            target=(1<<((2*i)*2*m+k))^(1<<((2*i+1)*2*m+m+k))
            h=coord(target)
            while h:
                j=(h&-h).bit_length()-1;C[j]^=1<<(i*m+k);h^=1<<j
    T=[(a,b,c)for (a,b),c in zip(pairs,C) if c]
    assert brent(T,m)
    return T,len(pairs)
def project(T,m,g,n):
    return complete_products([(a,transform(b,m,n,g))for a,b,c in T],n)
def stat(T,m):
    r=len(T);O=0;P=[[0]*3 for _ in range(2)]
    for t,(a,b,c) in enumerate(T):
        p=sum(((a>>(2*i))&1)<<i for i in range(3))
        q=sum(((a>>(2*i+1))&1)<<i for i in range(3))
        if cross(p,q):O|=1<<t
        for i in range(3):
            P[0][i]|=((p>>i)&1)<<t
            P[1][i]|=((q>>i)&1)<<t
    sig=[]
    for c in range(1,4):
        U=[]
        for a,b,C in T:
            p=sum(((a>>(2*i))&1)<<i for i in range(3))
            q=sum(((a>>(2*i+1))&1)<<i for i in range(3))
            pc=(p if c&1 else 0)^(q if c&2 else 0)
            if pc:U.append(ten(pc,b,2*m))
        sig.append(len(U)-rank(U))
    Cb=basis([sum(((c>>j)&1)<<i for i,(a,b,c)in enumerate(T))for j in range(3*m)])
    ann=null(Cb,r)
    A=[bits(a&h,r)^sc(bits(b&h,r),2)for a,b in zip(*P) for h in ann]
    full=gf_rank(A);Ymask=bits(((1<<r)-1)^O,r);Ymask|=Ymask<<1
    ry=gf_rank(x&Ymask for x in A)
    q=O.bit_count()-full+ry
    return (r,O.bit_count(),sum(sig),q)
if __name__=='__main__':
    F=unit(1)
    T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
    for X,m,tag in [(T,16,'actual79'),(direct(T,16,F,1),17,'79+6')]+[(lambda a,b:(a,b,f))(*complete(f))for f in ('q_generic_seed13.json','q_seed13.json','q_degree2_seed13.json','q_degree3_seed13.json','q_degree4_seed13.json')]:
        h=hspace(F,1,X,m);print(tag,'original (m,r,Omega,sigma3,q4)',(m,*stat(X,m)),'standard 1D socle',len(h),flush=True)
        if not h:continue
        Q=null(h,m);n=len(Q)
        if not n:continue
        g=[sum(((a>>i)&1)<<j for j,a in enumerate(Q))for i in range(m)]
        Y,pr=project(X,m,g,n)
        # actual rank-one independent target generation: cannot increase original cost.
        im=rank(ten(a, b, 2*m)for a,b,c in X)
        assert pr+6*len(h)<=im
        print('  quotient (m,r,Omega,sigma3,q4)',(n,*stat(Y,n)),'proj span',pr,'saved over naive lift',im-pr-6*len(h),flush=True)
