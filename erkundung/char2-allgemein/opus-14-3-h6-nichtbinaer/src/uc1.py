from kmc import *
# n=1: C=F2^2 (bit0=eps0 gamma, bit1=eps1 gamma); A(x)C as 6-bit: block j (A coord j) bits 2j,2j+1
def pmul(a,b):
    r=0
    while b:
        if b&1:r^=a
        a<<=1;b>>=1
    return r
def det2(m,i,j,k,l):return pmul(m[i][k],m[j][l])^pmul(m[i][l],m[j][k])
def frank(vs):
    rows=[]
    for x in vs:
        rows.append([((x>>(2*j))&1)|(((x>>(2*j+1))&1)<<1) for j in range(3)])  # a_j + z' b_j as poly
    rows=[r for r in rows if any(r)]
    if not rows:return 0
    best=1
    for i in range(len(rows)):
        for j in range(i+1,len(rows)):
            for (k,l) in ((0,1),(0,2),(1,2)):
                if det2([rows[i],rows[j]],0,1,k,l):best=2;break
            if best==2:break
        if best==2:break
    if best<2:return 1
    for i in range(len(rows)):
        for j in range(i+1,len(rows)):
            for k in range(j+1,len(rows)):
                m=[rows[i],rows[j],rows[k]]
                d=pmul(m[0][0],det2(m,1,2,1,2))^pmul(m[0][1],det2(m,1,2,0,2))^pmul(m[0][2],det2(m,1,2,0,1))
                if d:return 3
    return 2
def fcontract(f,x):
    r=0
    for j in range(3):
        if f>>j&1:r^=(x>>(2*j))&3
    return r
def AT(c):  # A (x) c for c in C (2-bit)
    return [c<<(2*j) for j in range(3)]
SUB6={}
def subs_of(space_basis):
    key=tuple(sorted(space_basis))
    if key not in SUB6:SUB6[key]=list(subspaces(space_basis))
    return SUB6[key]
def inspan(basis_set,v):return v in basis_set
def uc1_ok(u,vv,D,Df,delta_full=False,no_frank=False):
    """return list of surviving (C0,k,v,dimUC) or [] """
    Vb=reduce_basis(vv)
    Vs=span(Vb)
    out=[]
    for C0 in subspaces([1,2]):
        if not Vs<=C0:continue
        c0b=basis_of(C0);dc0=len(c0b)
        AC0=span([x for c in c0b for x in AT(c)])
        DinC0=[x for x in span(D) if x in AC0]
        for k in range(0,3+u):
            for v in range(3,6):
                dU=14-k-3*v
                if dU<0 or dU>3*dc0:continue
                need_frank=(v==3) and not no_frank
                for UC in subs_of(basis_of(AC0)):
                    if len(UC)!=1<<dU:continue
                    if span(list(UC)+DinC0)!=AC0:continue
                    if need_frank and frank(basis_of(UC))<3-u:continue
                    good=True
                    for f in range(1,8):
                        T=span(list(UC)+(D if delta_full else Df[f]))
                        for x in basis_of(UC):
                            fx=fcontract(f,x)
                            if any(y not in T for y in AT(fx)):good=False;break
                        if not good:break
                    if good:out.append((dc0,k,v,dU));break
    return out
