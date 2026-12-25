"""Translate previous registers into independent compact key rows."""
from itertools import permutations, product
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent.parent
TYPES=[(0,0),(1,0),(0,1),(1,1),(1,2)]
def tn(a,b):return sum(b<<(2*i) for i in range(3) if a>>i&1)
def trip(v,p):return next((r for r in range(4) if tn(p,r)==v),None)
def lab(a,e):
    a0=a&1;a1=(a>>1)&1;b=a>>2
    return tuple(x^(b if y==1 else 2*b if y==2 else 0) for x,y in zip((a0,a1,a0^a1),e))
def slots(p,t):return 0 if t==0 else 1<<(3*(p-1)+t-1)
def masknative(P,Q,e):
    return tuple(slots(P,1)|slots(Q[c],1 if e[c]==1 else 2 if e[c]==2 else 0) for c in range(3))
def rank(vs):
    b={}
    for v in vs:
        while v:
            i=v.bit_length()-1
            if i in b:v^=b[i]
            else:b[i]=v;break
    return len(b)
def run(kind):
    n=0
    with open(ROOT/'input'/f'{kind}.jsonl') as inp,open(ROOT/'work'/f'{kind}.txt','w') as out:
        for i,line in enumerate(inp):
            a=json.loads(line)
            if kind=='h4':
                P,Q,typ0,b,w,types,t,m=a[:8]
                if typ0!='bin':continue
                Q=(Q,)*3;e=(2,)*3;ts=[TYPES[x] for x in types];u=0;theta=2;O=17
                keys=[((p,q,p^q),a+4*b,(a,b,a^b)) for p,q in permutations(range(1,8),2) for a,b in product(range(4),repeat=2) if a or b]
                classmaps=[(a,b,a^b) for a,b in product(range(4),repeat=2)]
                s=10 # max inact
            else:
                if kind=='h5':
                    Q,e,b,w,ts,t,m,cap,col=a;P=1;Q=(Q,Q,0);u=0
                else:
                    P,Q,e,b,w,ts,t,S,m,cap=a;u=1
                theta=e.count(2)
                if theta<2:continue
                O=17+u; s=11
                keys=[((p,q,p^q),x,lab(x,e)) for p,q in permutations(range(1,8),2) for x in range(1,8) if sum(bool(y) for y in lab(x,e))!=1]
                classmaps=[lab(a,e) for a in range(8)]
            assert all(0<=x-y<=1 for x,y in zip(b,w))
            N=masknative(P,Q,e);dd=tuple(x+1+(j==2) for x,j in zip(b,e))
            mu=tuple(max(0,O+x-3*y) for x,y in zip(b,w))
            # input active keys, globally indexed. Two cross projections for h4; duplicate one for h5.
            S=[]
            for j,(l,a,ls) in enumerate(keys):
                if not int(m,16)>>j&1:continue
                cross=[]
                for c in range(3):
                    if kind=='h4':
                        G=tn(P,ts[c][0] if ls[c]&1 else 0)^tn(Q[c],ts[c][1] if ls[c]&2 else 0)
                        r=trip(G,l[c]); assert r is not None
                        cross += [tn(l[k],r) for k in range(3) if k!=c]
                    else:
                        ac=(a&1,(a>>1)&1,(a&1)^((a>>1)&1))[c];bit=a>>2
                        r=ts[c][0];z=ts[c][1] if e[c]==2 else r if e[c]==1 else 0
                        v=trip(tn(P,r if ac else 0)^tn(Q[c],z if bit else 0),l[c]);assert v is not None
                        val=tn((l[1],l[0],l[1])[c],v)^tn(P,r if ((a>>1)&1 if c!=1 else a&1) else 0)^tn((Q[1],Q[0],Q[1])[c],z if bit else 0)
                        val=(val<<1)|(bit if u or c==2 else 0)
                        cross += [val,val]
                S.append([j,l[0]*8+l[1],a,*[slots(p,t) for p,t in zip(l,ls)],*cross, int(u and tuple(l)==tuple(Q) and a==4), sum((1<<f) for f in range(1,8) if not ((P&f).bit_count()%2 or (Q[0]&f).bit_count()%2) and any((p&f).bit_count()%2 for p in l)) if kind=='h4' else 0])
            # sum of ranks of all labels at each left matrix
            outmask=sum(1<<f for f in range(1,8) if not ((P&f).bit_count()%2 or (Q[0]&f).bit_count()%2)) if kind=='h4' else 0
            cpack=[x|y<<2|z<<4 for x,y,z in classmaps]
            print(i,theta,O-s,u,outmask,*N,*dd,*[x-y for x,y in zip(b,w)],*mu,len(cpack),*cpack,len(S),file=out)
            for x in S:print(*x,file=out)
            n+=1
    print(kind,'rows',n)
if __name__=='__main__':
    (ROOT/'work').mkdir(exist_ok=True)
    for k in ('h4','h5','u1'):run(k)
