"""Independent maximal-compatible-set enumeration, matrix rank implementation."""
import collections,itertools,json,sys
from pathlib import Path

def gf2rank(columns):
    rows=[[col[j] for col in columns] for j in range(len(columns[0]))] if columns else []
    if not rows:return 0
    pos=0
    for j in range(len(columns)):
        k=next((k for k in range(pos,len(rows)) if rows[k][j]),None)
        if k is None:continue
        rows[pos],rows[k]=rows[k],rows[pos]
        for k in range(pos+1,len(rows)):
            if rows[k][j]: rows[k]=[u^v for u,v in zip(rows[k],rows[pos])]
        pos+=1
    return pos

def bits(x,n):return [(x>>i)&1 for i in range(n)]
def prod(p,v):
    return [[x*y for y in bits(v,2)] for x in bits(p,3)]
def xmat(*ms):
    return [[sum(m[i][j] for m in ms)%2 for j in range(2)] for i in range(3)]
def column(row,pts,a,c):
    P,Q,e,beta,w,ts,t,*_=row
    aa,bb,cc=bits(a,3)
    r=ts[c][0];z=ts[c][1] if e[c]==2 else r if e[c]==1 else 0
    y=xmat(prod(P,(aa,bb,aa^bb)[c]*r),prod(Q[c],cc*z))
    pivot=bits(pts[c],3).index(1)
    v=y[pivot][0]+2*y[pivot][1]
    assert prod(pts[c],v)==y
    # transpose the first row for c=1; this is precisely n_c.
    out=xmat(prod(pts[0 if c==1 else 1],v),
             prod(P,(aa if c==1 else bb)*r),
             prod(Q[0 if c==1 else 1],cc*z))
    return [cc]+list(itertools.chain(*out))

def rowcheck(row):
    P,Q,e,beta,w,ts,t,mask,oldcap,col=row
    ks=[]
    # decode independently using explicit arithmetic on label bits
    i=0
    for p in range(1,8):
        for q in range(1,8):
            if p==q:continue
            for a in range(1,8):
                A,B,C=bits(a,3)
                lab=tuple(((A,B,A^B)[k]+(C if e[k]==1 else 2*C if e[k]==2 else 0))%2
                          if e[k]!=2 else (A,B,A^B)[k]+2*C for k in range(3))
                if len([v for v in lab if v])==1:continue
                if int(mask,16)>>i&1 and 3 not in lab:
                    pts=(p,q,p^q)
                    ks.append((pts,a,lab,[column(row,pts,a,c) for c in range(3)]))
                i+=1
    def conflict(x,y):
        for c,(a,b) in enumerate(zip(x[2],y[2])):
            if not a or a!=b:continue
            n=P if a==1 else Q[c]
            if x[0][c]!=n and y[0][c]!=n and x[0][c]!=y[0][c]:
                return True
        return False
    N=len(ks)
    neigh=[{j for j in range(N) if i!=j and not conflict(ks[i],ks[j])} for i in range(N)]
    # Bron--Kerbosch, no pivot required at these small sizes.
    def cliques(R,P,X):
        if not P and not X:
            yield R;return
        for v in sorted(P):
            yield from cliques(R+[v],P&neigh[v],X&neigh[v])
            P.remove(v);X.add(v)
    need=[max(0,18+b-3*ww) for b,ww in zip(beta,w)]
    stat=collections.Counter()
    for I in cliques([],set(range(N)),set()):
        stat["maximal"]+=1
        groups=collections.defaultdict(list)
        for i in I: groups[ks[i][0]].append(bits(ks[i][1],3))
        cap=sum(gf2rank(v) for v in groups.values())
        if cap<7:stat["capacity_fail"]+=1;continue
        if any(gf2rank([ks[i][3][c] for i in I])<need[c] for c in range(3)):
            stat["cross_fail"]+=1;continue
        if not any(ks[i][0]==tuple(Q) and ks[i][1]==4 for i in I):
            stat["reference_fail"]+=1;continue
        stat["pass"]+=1
    return stat

if __name__=="__main__":
    outdir=Path(sys.argv[1])
    for name in ("rest-foreign","uone-theta1"):
        rows=[json.loads(l) for l in Path("input/"+name+".jsonl").read_text().splitlines()]
        total=collections.Counter();survive=[]
        for i,row in enumerate(rows):
            r=rowcheck(row);total.update(r)
            if r["pass"]:survive.append(i)
        print(name,len(rows),"maximal",total["maximal"],"capacity fail",total["capacity_fail"],
              "cross fail",total["cross_fail"],"reference fail",total["reference_fail"],
              "pass",total["pass"],"rows pass",len(survive))
        (outdir/(name+".independent.txt")).write_text("".join(str(i)+"\n" for i in survive))
        assert not survive
