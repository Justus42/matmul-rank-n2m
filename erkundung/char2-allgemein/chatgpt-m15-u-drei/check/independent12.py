"""Independent raw-factor check of six form classes. No import from generator.
Enumerate right factors by the explicit equations in Fable §1.5, not by
the C++ kernel/typeSig routines. All integers encode F_2 vectors.
"""
from functools import lru_cache
import sys
from itertools import product

def xor(xs):
    a=0
    for x in xs:a^=x
    return a
def par(x):return x.bit_count()&1
def red(x,B):
    for k in sorted(B,reverse=True):
        if x>>k&1:x^=B[k]
    return x
def add(B,x):
    x=red(x,B)
    if not x:return False
    B[x.bit_length()-1]=x
    return True
def basis(xs):
    B={}
    for x in xs:add(B,x)
    return B
def joint(xs):
    return xor(xs)
def pe(p,e):return xor(e<<(6*i) for i in range(3) if p>>i&1)
def ax(p,b):return xor(b<<(18*i) for i in range(3) if p>>i&1)
def square(p,e):return ax(p,pe(p,e))
def cross(a,b):
    return sum((((a>>((i+1)%3)&1)*(b>>((i+2)%3)&1))^((b>>((i+1)%3)&1)*(a>>((i+2)%3)&1)))<<i for i in range(3))
def tensor(a,b,x,y):
    # blocks by inner-left, left point, inner-right, right coordinate.
    return xor((z<<(36*(3*j+i)+18*k)) for j,p in enumerate((a,b)) for i in range(3) if p>>i&1 for k,z in enumerate((x,y)))
def eps(raw):
    out=[0,0,0]
    while raw:
        i=(raw&-raw).bit_length()-1;raw^=1<<i
        j,p=divmod(i//36,3); k,z=divmod(i%36,18)
        for v,(v0,v1) in enumerate(((1,0),(0,1),(1,1))):
            if (v0,v1)[j] and (v1,v0)[k]:out[v]^=1<<(18*p+z)
    return xor(w<<(54*v) for v,w in enumerate(out))
def sigsum(e):return xor((e>>(54*v))&((1<<54)-1) for v in range(3))
def tau(w):
    return xor(tensor(1<<p,0,(w>>(18*p))&((1<<18)-1),0)^tensor(0,1<<p,0,(w>>(18*p))&((1<<18)-1)) for p in range(3))
def wof(x):return xor(((x>>(36*p))&((1<<18)-1))<<(18*p) for p in range(3))
def restricted_kernel(pairs):
    B={};out=[]
    for x,y in pairs:
        while x:
            k=x.bit_length()-1
            if k not in B:B[k]=(x,y);break
            v,w=B[k];x^=v;y^=w
        if not x:out.append(y)
    return out
def representative(p,v,e):
    V=((1,0),(0,1),(1,1));K=((0,1),(1,0),(1,1))
    a,b=[i for i in range(3) if i!=v];z=pe(p,e)
    return tensor(p*K[a][0],p*K[a][1],z*K[b][1],z*K[b][0])
def parse(line):
    a,b,t,n,q,nxyz,rest=map(str.strip,line.strip().split('|'))
    m=list(map(int,a.split()[1:]));T=list(map(int,b.split()))
    ts=[0]+list(map(int,t.split()[1:]))
    q=int(q.split()[1]);nxyz=list(map(int,nxyz.split()[1:]))
    ws=rest.split();return m,T,ts,q,nxyz,int(ws[1]),int(ws[3]),int(ws[5])
def run(line,relax=False,global_only=False):
    m,T,theta,q,nxyz,slack,rem,chi=parse(line)
    _,c,fi,*pvec=m
    pol=[0]*c+pvec;assert len(pol)==6
    pp=[sum(((v>>i)&1)<<g for g,v in enumerate(pol)) for i in range(3)]
    def dotphi(a,b):
        # upper triangular polarization of the delivered q; verify all its restrictions separately.
        return xor(par((q>>(6*k)&63)&(b>>(6*j)&63)) for k,(i,j) in enumerate(((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))) if a>>i&1)
    def xok(b):return all(not par(b&t) for t in T)
    def cond(a,b,x,y,N,h):
        return (dotphi(a,y),dotphi(a,x)^dotphi(b,y),dotphi(b,x))==tuple(h*par(z&N) for z in nxyz)
    L=[[]]+[[e for e in range(64) if xok(pe(p,e)) and not par(theta[p]&e)] for p in range(1,8)]
    for p in range(1,8):
        for e in range(64):
            if xok(pe(p,e)):assert dotphi(p,pe(p,e))==par(theta[p]&e)
    I=set.intersection(*(set(l) for l in L[1:]));assert len(I)==1<<slack
    P=basis(square(p,e) for p in range(1,8) for e in L[p]);assert len(P)==26
    # In addition to PB, store a representation by seven 6-bit label blocks.
    deco={}
    for p in range(1,8):
        for e in L[p]:
            x,y=square(p,e),e<<(6*(p-1))
            while x:
                k=x.bit_length()-1
                if k not in deco:deco[k]=(x,y);break
                z,w=deco[k];x^=z;y^=w
    def decode(x):
        y=0
        while x:
            k=x.bit_length()-1
            if k not in deco:raise ValueError('outside P')
            z,w=deco[k];x^=z;y^=w
        return y
    Q=[];types=[]
    for a in range(1,8):
        for b in range(1,8):
            if a==b:continue
            N=cross(a,b);opts=[]
            for e in range(64):
                x,y=pe(b,e),pe(a,e)
                if xok(x) and xok(y) and cond(a,b,x,y,N,0):
                    if e:
                        assert e in L[a] and e in L[b] and e in L[a^b]
                        z=tensor(a,b,x,y);assert eps(z)==xor(square(p,e)<<(54*v) for v,p in enumerate((a,b,a^b)))
                        Q.append(z)
                x=pe(a,pp[2])^pe(b,e);y=pe(a,e^pp[1])^pe(b,pp[0])
                if xok(x) and xok(y) and cond(a,b,x,y,N,1):opts.append(tensor(a,b,x,y))
            if opts:types.append((N,a,b,opts))
    assert len(types)==chi+3
    P0=basis(Q+restricted_kernel((N,opts[0]) for N,a,b,opts in types))
    E=basis(map(eps,P0.values()))
    P3=basis(w<<(54*v) for w in P.values() for v in range(3))
    G=restricted_kernel((red(e,P3),e) for e in E.values());S=basis(map(sigsum,G))
    W=restricted_kernel((eps(z),z) for z in P0.values())
    for z in W:assert tau(wof(z))==z
    rmax=len(basis(list(P.values())+[wof(z) for z in W]))-19
    assert rmax-(26-len(S))==rem
    @lru_cache(None)
    def force_data(z):
        s=eps(z);variants=[]
        for v in range(3):
            w=(s>>(54*v))&((1<<54)-1)
            try:d=decode(w)
            except ValueError:return None
            es=[(d>>(6*(p-1)))&63 for p in range(1,8)]
            z^=xor(representative(p,v,e) for p,e in enumerate(es,1))
            variants.append([((0,v,w),)] if global_only and w else [()] if global_only else [tuple((p,v,e^h) for p,e in enumerate(es,1) if e^h) for h in sorted(I) if w or h==0])
        assert eps(z)==0 and tau(wof(z))==z
        return red(wof(z),P),variants
    rainbow=basis(force_data(z)[0] for z in Q)
    # A state carries per-point and per-colour bases, a joint pure basis,
    # and two quotient bases. Use actual ambient 54-bit coordinates rather
    # than the C++ coordinate basis of length 27.
    def empty():return ({},[{} for _ in range(8)],[{} for _ in range(3)],{},{},{})
    def extend(st,pts):
        A,Cp,Cv,R,J,B=st;A=A.copy();Cp=[x.copy() for x in Cp];Cv=[x.copy() for x in Cv];R=R.copy();J=J.copy()
        for p,v,e in pts:
            if p==0:
                w=e
                if not red(w,Cv[v]):continue
            else:
                assert e in L[p]
                w=square(p,e)
            if p and not red(w,Cp[p]):
                if red(w,Cv[v]):return
                continue
            if not add(A,w):return
            add(Cp[p],w);add(Cv[v],w);add(R,red(w<<(54*v),E));add(J,red(w,S))
            if not relax and len(R)-len(J)>rem:return
        return A,Cp,Cv,R,J,B
    def expand(st,g):
        if g is None:return
        psi,vs=g
        def rec(t,v):
            if v==3:
                A,Cp,Cv,R,J,B=t;B=B.copy();add(B,psi);yield A,Cp,Cv,R,J,B;return
            for ps in vs[v]:
                q=extend(t,ps)
                if q is not None:yield from rec(q,v+1)
        yield from rec(st,0)
    # Different traversal: choose the types in increasing number of options.
    types.sort(key=lambda t:(len(t[3]),t[0],t[2],t[1]))
    nodes=0;leaves=0
    def dfs(i,refs,st):
        nonlocal nodes,leaves
        nodes+=1
        b=basis(list(st[-1].values())+list(rainbow.values()))
        if len(b)+max(0,len(types)-i-(3-len(refs)))<19:return False
        if i==len(types):
            if len(refs)==3:leaves+=1;return True
            return False
        N,a,p,opts=types[i]
        # independent reference normals, followed by differences
        lk=list(refs); mask=next((k for k in range(1<<len(lk)) if xor(lk[j] for j in range(len(lk)) if k>>j&1)==N),None)
        if mask is None:
            for z in opts:
                if dfs(i+1,refs|{N:z},st):return True
        else:
            c=xor(refs[lk[j]] for j in range(len(lk)) if mask>>j&1)
            for z in opts:
                for q in expand(st,force_data(z^c)):
                    if dfs(i+1,refs,q):return True
        return dfs(i+1,refs,st)
    result=dfs(0,{},empty())
    print('c',c,'family',fi,'slack',slack,'chi',chi,'S',len(S),'rem',rem,'Qrank',len(rainbow),'relax',int(relax),'global',int(global_only),'REST' if result else 'OUT','nodes',nodes,'leaves',leaves,flush=True)
    return result

lines=open(sys.argv[1]).read().splitlines()
if len(sys.argv)>2 and sys.argv[2]=='--false':
    # Falsify the rank budget intentionally. The caller expects the strict
    # OUT assertion to fail, not a successful mathematical exclusion.
    if run(lines[0],True):sys.exit(7)
    sys.exit(0)
if len(sys.argv)>2 and sys.argv[2]=="--global":
    assert run(lines[0],global_only=True)
    sys.exit(0)
for line in lines:assert not run(line)
