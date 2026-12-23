#!/usr/bin/env python3
"""Exact finite-field checks for the constant transporter and relation presentation.
No external modules. GF(4) encodes X=2, X^2=X+1.
"""
import json
from pathlib import Path
from collections import Counter, defaultdict

class FF:
    def __init__(self,q):
        self.q=q
        self.add=[[a^b if q==4 else (a+b)%q for b in range(q)] for a in range(q)]
        self.neg=[next(b for b in range(q) if self.add[a][b]==0) for a in range(q)]
        def mult(a,b):
            if q!=4:return a*b%q
            c=(a if b&1 else 0)^((a<<1) if b&2 else 0)
            return c^7 if c&4 else c
        self.mul=[[mult(a,b) for b in range(q)] for a in range(q)]
        self.inv=[0]+[next(b for b in range(1,q) if self.mul[a][b]==1) for a in range(1,q)]
    def dot(self,a,b):
        s=0
        for x,y in zip(a,b):s=self.add[s][self.mul[x][y]]
        return s
    def scale(self,c,x):return [self.mul[c][v] for v in x]
    def plus(self,x,y):return [self.add[a][b] for a,b in zip(x,y)]
    def minus(self,x,y):return self.plus(x,self.scale(self.neg[1],y))
    def tensor(self,x,y):return [self.mul[a][b] for a in x for b in y]
    def proj(self,x):
        return tuple(self.scale(self.inv[next(a for a in x if a)],x)) if any(x) else None
    def cross(self,a,b):
        return [self.add[self.mul[a[(i+1)%3]][b[(i+2)%3]]][self.neg[self.mul[a[(i+2)%3]][b[(i+1)%3]]]] for i in range(3)]
    def rref(self,mat,n=None):
        mat=[list(r) for r in mat]
        if n is None:n=len(mat[0]) if mat else 0
        piv=[];k=0
        for j in range(n):
            pos=next((i for i in range(k,len(mat)) if mat[i][j]),None)
            if pos is None:continue
            mat[k],mat[pos]=mat[pos],mat[k]
            mat[k]=self.scale(self.inv[mat[k][j]],mat[k])
            for i in range(len(mat)):
                if i!=k and mat[i][j]:
                    mat[i]=self.minus(mat[i], self.scale(mat[i][j],mat[k]))
            piv.append(j);k+=1
            if k==len(mat):break
        return mat[:k],piv
    def rank(self,M):return len(self.rref(M)[1])
    def null(self,M,n):
        rows,piv=self.rref(M,n)
        result=[]
        for j in range(n):
            if j in piv:continue
            v=[0]*n;v[j]=1
            for i,k in enumerate(piv):v[k]=self.neg[rows[i][j]]
            result.append(v)
        return result

def analyze(path,q):
    f=FF(q);d=json.loads(path.read_text());m=d['m']
    ts=[]
    for t in d['products']:
        a,b=([int(x[i]) for x in t['u']] for i in (0,1))
        p,r=([int(x) for x in t['v'][i]] for i in (0,1))
        w=[int(x) for row in t['w'] for x in row]
        ts.append((a,b,p,r,w))
    # full Brent tensor, not just sample inputs
    count=0
    for i in range(3):
      for j in range(2):
       for k in range(2):
        for l in range(m):
         coeff=[f.mul[t[j][i]][t[2+k][l]] for t in ts]
         for x in range(3):
          for y in range(m):
           assert f.dot(coeff,[t[4][x*m+y] for t in ts])==int(i==x and j==k and l==y)
           count+=1
    O=[t for t in ts if any(f.cross(t[0],t[1]))];Y=[t for t in ts if not any(f.cross(t[0],t[1]))]
    N=len(O)
    # H over the original constant field. Include eta_omega as linear variables.
    E=[]
    for w,(a,b,p,r,_) in enumerate(O):
       for i in range(3):
           for v,c in ((r,f.neg[a[i]]),(p,b[i])):
               row=[0]*(3*m+N);row[i*m:(i+1)*m]=v;row[3*m+w]=c;E.append(row)
    for a,b,p,r,_ in Y:
       P=f.proj(a) or f.proj(b)
       for l in range(3):
           for i in range(l+1,3):
               for v in (p,r):
                   row=[0]*(3*m+N);row[i*m:(i+1)*m]=f.scale(P[l],v);row[l*m:(l+1)*m]=f.scale(f.neg[P[i]],v);E.append(row)
    H=f.null(E,3*m+N);n=len(H)
    assert n==3
    # 3n linear right-coordinate rows are independent
    rows=[h[i*m:(i+1)*m] for h in H for i in range(3)]
    assert f.rank(rows)==3*n
    comp=[]
    for i in range(m):
        e=[int(i==j) for j in range(m)]
        if f.rank(rows+comp+[e])>len(rows)+len(comp):comp.append(e)
    c=len(comp);assert c==m-3*n
    # coefficient rows in formal degree-two presentation: 6n+3c unknowns.
    mon=[(i,j) for i in range(3) for j in range(i,3)]
    R=[]
    for w,(a,b,p,r,_) in enumerate(O):
        eta=[h[3*m+w] for h in H];x=[f.dot(t,r) for t in comp];y=[f.neg[f.dot(t,p)] for t in comp]
        qs=[[f.mul[a[i]][a[j]] for i,j in mon],
            [f.add[f.mul[a[i]][b[j]]][f.mul[b[i]][a[j]]] for i,j in mon],
            [f.mul[b[i]][b[j]] for i,j in mon]]
        for k in range(3):
            mixed=(f.tensor(x,a) if k==0 else f.tensor(y,b) if k==2 else f.plus(f.tensor(x,b),f.tensor(y,a)))
            R.append(f.tensor(eta,qs[k])+f.scale(f.neg[1],mixed))
    for a,b,p,r,_ in Y:
        P=list(f.proj(a) or f.proj(b));j=next(i for i,v in enumerate(P) if v)
        for v in (p,r):
            hh=[f.dot(h[j*m:(j+1)*m],v) for h in H]
            assert all(f.dot(h[i*m:(i+1)*m],v)==f.mul[P[i]][hh[k]] for k,h in enumerate(H) for i in range(3))
            R.append(f.tensor(hh,[f.mul[P[i]][P[j]] for i,j in mon])+f.scale(f.neg[1],f.tensor([f.dot(t,v) for t in comp],P)))
    rel=f.null(R,6*n+3*c)
    L=f.rank([v[:6*n] for v in R]);assert len(rel)==m-8 and L==18
    # degree-three formal multiples; coordinate order H*cubics then complement*quadrics
    cub=[(i,j,k) for i in range(3) for j in range(i,3) for k in range(j,3)]
    rel3=[]
    for r in rel:
      for x in range(3):
        v=[0]*(10*n+6*c)
        for h in range(n):
         for k,(i,j) in enumerate(mon):
          v[10*h+cub.index(tuple(sorted((i,j,x))))]=r[6*h+k]
        for g in range(c):
         for i in range(3):
          v[10*n+6*g+mon.index(tuple(sorted((i,x))))]=r[6*n+3*g+i]
        rel3.append(v)
    # rank of formal relation multiples
    assert f.rank(rel3)==3*len(rel)
    # choose a parameter direction not a Y-root, verify H and S dimensions directly.
    roots=sorted({f.proj([f.neg[b[i]],a[i]]) for a,b,*_ in Y for i in range(3) if a[i] or b[i]})
    candidates=[(1,t) for t in range(q)]+[(0,1)]
    s,t=next(k for k in candidates if all(any(f.plus(f.scale(k[0],a),f.scale(k[1],b))) for a,b,*_ in ts))
    av=[f.plus(f.scale(s,a),f.scale(t,b)) for a,b,*_ in ts]
    qv=[f.minus(f.scale(s,r),f.scale(t,p)) for a,b,p,r,_ in ts]
    assert f.rank(qv)==m
    E2=[]
    for a,r in zip(av,qv):
        for i in range(3):
         for j in range(i+1,3):
          row=[0]* (3*m);row[j*m:(j+1)*m]=f.scale(a[i],r);row[i*m:(i+1)*m]=f.scale(f.neg[a[j]],r);E2.append(row)
    assert len(f.null(E2,3*m))==3
    dims=[]
    for mons in [[()],[(i,) for i in range(3)],mon,cub]:
        def val(a,mon):
            v=1
            for i in mon:v=f.mul[v][a[i]]
            return v
        dims.append(f.rank([f.tensor([val(a,mon) for mon in mons],r) for a,r in zip(av,qv)]))
    # polynomial paths, quotient basis and S operator
    V=f.rref([f.tensor(a,r) for a,r in zip(av,qv)])[0]
    assert len(V)==2*m-1
    xi=[f.tensor(b,r) for a,b,p,r,_ in O]
    # raw b*q is a nonzero quotient basis class even when affine frame changed
    assert f.rank(V+xi)==3*m
    hs=[f.proj([h[3*m+w] for h in H]) for w in range(N)]
    lines=[f.proj(f.cross(a,b)) for a,b,*_ in O]
    # Y point blocks at three argument roots: direct test, not presupposed.
    colors=[]
    relation_rows=[]
    node_h=[]
    for s,t in roots:
        endpoints=[];right=[];nodes=defaultdict(list)
        for w,(a,b,p,r,_) in enumerate(O):
            P=f.plus(f.scale(s,a),f.scale(t,b))
            e=f.minus(f.scale(s,r),f.scale(t,p))
            endpoints.append(f.tensor(P,e));right.append(e);nodes[f.proj(P)].append(w)
        yrows=[]
        for a,b,p,r,_ in Y:
            P=f.plus(f.scale(s,a),f.scale(t,b));e=f.minus(f.scale(s,r),f.scale(t,p))
            yrows.append(f.tensor(P,e))
        vc=f.rank(yrows);wc=f.rank(right)
        assert f.rank(yrows+endpoints)==vc
        yp={f.proj(f.plus(f.scale(s,a),f.scale(t,b))) for a,b,*_ in Y};assert all(P in yp for P in nodes)
        colors.append((vc,wc,len(nodes),sorted(len(v) for v in nodes.values())))
        for P,I in nodes.items():
            node_h.append((len(I),len(set(hs[w] for w in I))))
        relation_rows.extend(zip(*right))
    pairrank=f.rank([p+r for a,b,p,r,_ in O])
    print(path.name,'Brent',count,'OK, Omega/Y',N,len(Y))
    print('H,kH,L,c,t,rank rel3',n,3*n,L,c,len(rel),f.rank(rel3),'JP_i',dims)
    print('raw roots, pairrank, right triple kernel',len(roots),pairrank,N-f.rank(relation_rows),'line multiplicities',sorted(Counter(lines).values()))
    print('h multiplicities',sorted(Counter(hs).values()),'colors',colors)
    print('local node (multiplicity, distinct h) histogram',sorted(Counter(node_h).items()))
    return f,O,rows,comp,H,ts

if __name__=='__main__':
    base=Path(__file__).resolve().parent
    for q in (3,4):analyze(base/'data'/f'3x2x13-r64-gf{q}-new.json',q)
