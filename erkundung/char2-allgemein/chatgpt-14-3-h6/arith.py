"""Finite necessary budget table for unresolved higher-theta H6 branches."""
from itertools import product
from collections import Counter,defaultdict

spaces=(frozenset([0]),frozenset([0,1]),frozenset([0,2]),frozenset([0,3]),frozenset(range(4)))
def dim(s):return len(s).bit_length()-1
def coset(K,a):return min(a^x for x in K)
def support(K,a):return tuple(c for c in range(3) if a not in K[c])
def griesmer(b):return sum((9+(1<<j)-1)//(1<<j) for j in range(b))
def max_k(delta,O):
    return max(k for k in range(min(14,O)+1) if k<=delta or griesmer(k-delta)<=k)
def f(j):
    if j==0:return 0
    return min(27,24 if j==13 else 22 if j==12 else 27 if j==14 else 2*j-1)

# First tuple sieve. Formulae hold in chosen pair basis.
for pi in (1,2):
    out=[]
    for u,d,q in [(0,0,0),(0,1,0),(1,1,0),(0,0,1),(1,0,1),(0,1,1),(1,1,1),(2,1,1)]:
        if pi>3+2*q-u-d:continue
        t=pi-1-q
        y=2*pi-u-d-q
        dy=pi-u
        if t<0 or y<3*t or y<dy or dy<0:
            res="arithmetic"
        elif dy==1 and y>1:
            res="Y injection"
        elif t==1 and dy==2 and y>3:
            res="packet injection"
        elif pi==2 and q==1 and u==d==0:
            res="three distinct Y null colours, theta=1"
        elif t==1:
            res="single packet, theta=1"
        else:res="remaining labels"
        out.append(((u,d,q),t,y,dy,15+u+d+q,res))
    print("pi",pi)
    for v in out:print(v)

def options(B,K,O,u,j):
    dc=2-dim(K)
    for w in range(1,min(B,14)+1):
        if B>f(w):continue
        for t in range(dc+1):
            if w+t>14 or 3*(w+t)-B+u+j<O:continue
            for Q in spaces:
                if not K<=Q:continue
                rg=2-dim(Q)
                if (t==0 and rg!=0) or (t>0 and not(t<=rg<=dc)):continue
                cap=tuple(7 if a in K else 1 if a not in Q else 2 if w==B else 3 if w==B-1 else 7
                          for a in range(1,4))
                yield (w,t,Q,cap)

def calc(u):
    # q=d=1 and pi=2, with 2-u independent Y basis classes.
    O=17+u; ys=tuple(range(1,3-u))
    groups=defaultdict(Counter); witness={}
    for K in product(spaces,repeat=3):
        if not (K[0]&K[1]&K[2])=={0}:continue
        ds=tuple(2-dim(k) for k in K);theta=sum(ds)-2
        if theta<2:continue
        ss={a:support(K,a) for a in range(1,4)}
        if any(len(ss[a])<2 or (a in ys and len(ss[a])!=2) for a in (1,2)):continue
        # A singleton nonzero local label already realised by a reference
        # would itself be a pure path, forbidden.
        bad=False
        for a in (1,2,3):
            if len(ss[a])==1:
                c=ss[a][0]
                if any(coset(K[c],a)==coset(K[c],b) for b in (1,2)):bad=True
        if bad:continue
        js=tuple(sum(a in K[c] for a in ys) for c in range(3))
        typ=(theta,tuple(sorted(ds)), "same Y null" if u==0 and max(js)==2 else "different Y null" if u==0 else "one Y" if u==1 else "no Y")
        G=groups[typ];G["kernel triples"]+=1
        for B0 in range(1,24):
            for B1 in range(1,25-B0):
                B=(B0,B1,25-B0-B1)
                if min(B)<=0:continue
                opt=[list(options(B[c],K[c],O,u,js[c])) for c in range(3)]
                if any(not l for l in opt):continue
                for V in product(*opt):
                    w=tuple(v[0] for v in V);t=tuple(v[1] for v in V)
                    if sum(w)<14:continue
                    G["budget"]+=1
                    cap=0
                    for a in range(1,4):
                        s=ss[a]
                        if len(s)<2:continue
                        c0,c1=sorted(s,key=lambda c:V[c][3][a-1])[:2]
                        cap+=V[c0][3][a-1]*V[c1][3][a-1]-(a in ys)
                    G["cap_K5"]+=cap>=O-14
                    ro=sum((B[c]-w[c])//2 for c in range(3))
                    kg=max_k(11+ro,O)
                    ok=cap>=O-(kg if u==0 else 14)
                    ali=cap>=O-kg and all(B[c]+ds[c]>=6 for c in range(3))
                    G["generic"]+=ok;G["aligned"]+=ali
                    if ok and typ not in witness:
                        witness[typ]=(B,w,t,tuple(tuple(sorted(k)) for k in K),tuple(tuple(sorted(v[2])) for v in V),cap,ro)
    print("higher theta, u",u,"Omega",O)
    for k,g in sorted(groups.items()):
        print(k,dict(sorted(g.items())),"example",witness.get(k))
for u in (0,1,2):calc(u)
