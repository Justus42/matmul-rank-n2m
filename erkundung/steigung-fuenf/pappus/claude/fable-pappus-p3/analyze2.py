import sys, itertools
from fractions import Fraction as Fr
from parse_lille import parse, rank
from collections import defaultdict
def T(M): return [list(r) for r in zip(*M)]
def normvec(v):
    for x in v:
        if x!=0: return tuple(y/x for y in v)
    return tuple(v)
def rank1_factor(M):
    for j in range(len(M[0])):
        col=[M[i][j] for i in range(len(M))]
        if any(col): a=normvec(col); break
    for i in range(len(M)):
        if any(M[i]): u=normvec(M[i]); break
    return a,u
def nullspace(M):
    # rows of M are equations; return basis of {x: Mx=0}
    M=[row[:] for row in M]; rows=len(M); cols=len(M[0]); piv=[]; r=0
    for c in range(cols):
        p=None
        for i in range(r,rows):
            if M[i][c]!=0: p=i;break
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        inv=1/M[r][c]; M[r]=[x*inv for x in M[r]]
        for i in range(rows):
            if i!=r and M[i][c]!=0:
                f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        piv.append(c); r+=1
    free=[c for c in range(cols) if c not in piv]
    basis=[]
    for f in free:
        v=[Fr(0)]*cols; v[f]=Fr(1)
        for i,c in enumerate(piv): v[c]=-M[i][f]
        basis.append(v)
    return basis
f=sys.argv[1]; SG=int(sys.argv[2]) if len(sys.argv)>2 else 1
S=parse(f)
kern=[];r1=[]
for U,V,W in S:
    A=T(U); B=T(W)
    if rank(A)==2:
        g=[A[i][0] for i in range(4)]; h=[SG*A[i][1] for i in range(4)]
        rho=B[0]; s=[SG*x for x in B[1]]
        kern.append((g,h,rho,s,V))
    else:
        a,u=rank1_factor(A); v,b=rank1_factor(B)
        u=normvec((u[0],SG*u[1])); v=normvec((v[0],SG*v[1])); r1.append((a,u,v,b))
colname={((Fr(1),Fr(-1)),(Fr(0),Fr(1))):1,((Fr(1),Fr(0)),(Fr(1),Fr(1))):1,((Fr(0),Fr(1)),(Fr(1),Fr(1))):2,((Fr(1),Fr(-1)),(Fr(1),Fr(0))):2,((Fr(0),Fr(1)),(Fr(0),Fr(1))):3,((Fr(1),Fr(0)),(Fr(1),Fr(0))):3}
ptcol=defaultdict(set)
for a,u,v,b in r1: ptcol[a].add(colname.get((u,v),'?'))
pts=sorted(ptcol)
name={p:'P%d'%i for i,p in enumerate(pts)}
for p in pts: print(name[p],[str(x) for x in p],'color',ptcol[p],'#Xj',sum(1 for a,u,v,b in r1 if a==p)//2)
stars=defaultdict(list)
for t,(g,h,rho,s,V) in enumerate(kern):
    c1=normvec(g); c2=normvec(h); c3=normvec([x+y for x,y in zip(g,h)])
    print('term',t,'corners',name.get(c1,'-'),name.get(c2,'-'),name.get(c3,'-'),' Vrank',rank(V))
    y={1:s,2:[-x for x in rho],3:[x-y for x,y in zip(rho,s)]}
    for k,c in ((1,c1),(2,c2),(3,c3)):
        # scaled: corner vector = lam * normalized point
        vec={1:g,2:h,3:[x+y for x,y in zip(g,h)]}[k]
        lam=[x for x in vec if x!=0][0]
        stars[(k,c)].append((t,[lam*x for x in y[k]]))
print()
T_=len(kern)
allrel=[]
for (k,c),lst in sorted(stars.items(),key=lambda x:(x[0][0],name.get(x[0][1],'-'))):
    M=[v for t,v in lst]
    rk=rank(M)
    rel=nullspace(T(M))  # relations among the vectors: sum_t coef_t v_t=0
    print('star color',k,name.get(c,'-'),'terms',[t for t,v in lst],'dim span',rk,'k_c',len(lst)-rk,'rels',[[str(x) for x in r] for r in rel])
    allrel.append(((k,c),[t for t,v in lst],rel))
print('D=',sum(len(l)-rank([v for t,v in l]) for l in stars.values()),'sum dimP',sum(rank([v for t,v in l]) for l in stars.values()))

# global weight space M: a in K^T with (a_t/lam_{t,k})_{t in c} in N_c for all marks c
# refine stars into marks: connected components of relation supports
ell=len(kern)
lam={}
for t,(g,h,rho,s,V) in enumerate(kern):
    for k,vec in ((1,g),(2,h),(3,[x+y for x,y in zip(g,h)])):
        lam[(t,k)]=[x for x in vec if x!=0][0]
eqs=[]
for (k,c),ts,rel in allrel:
    # N_c = span(rel) subset K^{ts}; a|_c scaled must be in N_c: i.e. orthogonal to complement: use nullspace of rel => vectors v with rel.v=0; condition: v . (a_t/lam) = 0
    if rel:
        comp=nullspace(rel)
    else:
        comp=[[Fr(int(i==j)) for j in range(len(ts))] for i in range(len(ts))]
    for v in comp:
        row=[Fr(0)]*ell
        for x,t in zip(v,ts): row[t]=x/lam[(t,k)]
        eqs.append(row)
Mb=nullspace(eqs)
print('e = dim M =',len(Mb))
for t in range(ell):
    print('term',t,'weight',[str(b[t]) for b in Mb])
