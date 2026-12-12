Außerhalb der Stufen, ungeprüft, kein Status.

# F₂ — Neuner- und Zehnerkeime: Ziel 74 bzw. 69 Produkte

**Gerechnet:** Kein Treffer in der vollständig enumerierten G1-Vollträgerklasse mit einem Gewicht und Verklebung entlang eines Terms oder Pfads. Beste Zielverklebung: ℓ=16, m=15, dim W=29, dim(W+Q)=44 statt 45, dim(Q mod W)=15 statt 16. Alle 2016 orientierten, geordneten geometrisch passenden Kantenpaare wurden tatsächlich im Quotienten gemessen. Für m=14 gibt es keinen passenden Pfad. Keine Repo-Änderung; keine Aussage über beliebige Verfahren oder andere Verklebungen.

## Lesestand

`main` bei `1d8802111fd9ae588da694fb7a0eb8dac891b205` (Merge #1004). Lesebasis:

- [chatgpt-fano-f1.md](https://github.com/Justus42/matmul-rank-n2m/blob/1d8802111fd9ae588da694fb7a0eb8dac891b205/erkundung/steigung-fuenf/pappus/chatgpt-fano-f1.md), Bau, Bitvektorquotient und Q/W.
- [claude/fable-dichte.md](https://github.com/Justus42/matmul-rank-n2m/blob/1d8802111fd9ae588da694fb7a0eb8dac891b205/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md), §2 Satz 8 und §5.
- [chatgpt-pappus-g1.md](https://github.com/Justus42/matmul-rank-n2m/blob/1d8802111fd9ae588da694fb7a0eb8dac891b205/erkundung/steigung-fuenf/pappus/chatgpt-pappus-g1.md), G1-Suchklasse, Aufzählung und Pfadkonvention.

## 1. Enumeration

Wie G1: ein Gewicht auf dem vollen Träger, je farbigem Punkt genau eine Fächersumme. Innerhalb einer Farbe verschiedene Punkte, über Farben Gleichheit erlaubt. Punkte als Nichtnull-Bitvektoren 1 bis 7. Der dritte Punkt eines Terms (a,b) ist a XOR b, a≠b. Zwei Terme mit zwei gleichen farbigen Punkten haben alle drei gleich. Bei mehrfacher identischer Tripelposition gäbe es bereits zwei unabhängige Schlupfformen nach dem G1-Vorfilter, also kein Keim mit Schlupf eins. Deshalb genügen Mengen verschiedener gefärbter Tripel; alle gültigen Keime sind in der G1-Terminologie linear. Das ist nur die Begründung der Aufzählung, keine neue allgemeine Rangschranke.

Die Farbprofile p_i erfüllen Summe p_i=ℓ+1, 2p_i≤ℓ und p_i p_j≥ℓ. Übrig bleiben die drei Permutationen von (3,3,4) für ℓ=9 und (3,4,4) für ℓ=10. Für jedes geordnete Profil wurden alle 42875 Punktmengen-Tripel enumeriert und sämtliche ℓ-elementigen Teilmengen der zulässigen Terme getestet. Keine Symmetriequotientierung während der Suche, keine Stichprobe und kein Limit. Die GL-Orbits werden erst nachher gezählt; Farben bleiben fest.

Die Fächersummen in 2ℓ formalen rechten Koordinaten werden quotientiert. Für jeden Kandidaten mit zulässigen Graden werden tatsächliche rechte Zeilen, Farbränge, W und W+Q gemessen. Zulässig verlangt m=ℓ, rechte Rahmenrang zwei, dim W=sum der Farbränge, dim(Q mod W)=ℓ und dim(W+Q)=3ℓ−1. Die eindeutige Schlupfform wird als Annihilator von W+Q berechnet und unabhängig an den Punkt- und Termgleichungen kontrolliert.

| ℓ | Geometrische Kandidaten | Gradfilter bestanden | Zulässige Keime | GL(3,2)-Orbits (farbtreu) |
|---:|---:|---:|---:|---:|
|9|168|168|168|6|
|10|1386|882|756|6|

Alle 126 weiteren Zehner haben U-Rang 28 statt 29 und Q mod W von Rang 9 statt 10. Die 6 Orbits bei ℓ=9 haben je Größe 28; bei ℓ=10 Größen 84,84,84,168,168,168.

## 2. Schlupf und Pfade

Bei den Neunern ist jeder Termwert nicht null. Die Schlupfform hat sechs Terme einer der drei Richtungen (011,101,110) und drei einer anderen. Bei den Zehnern sind 504 Keime mit vier Nulltermen und je drei Termen zweier Richtungen, 252 mit zwei Nulltermen, vier Termen einer Richtung und je zwei der anderen Richtungen vorhanden. Der Katalog `keims.json` enthält sämtliche 924 Einzelkeime mit Termen, Schlupfform, Farbrängen, W/U und orientierten Pfaden (Indexierung ab 0).

| ℓ | j | (0,1) | (1,0) | (1,1) | Summe |
|---:|---:|---:|---:|---:|---:|
|9|2|0|0|1008|1008|
|9|≥3|0|0|0|0|
|10|2|3024|3024|504|6552|
|10|3|0|0|2016|2016|
|10|≥4|0|0|0|0|

Keine Null-Endwertpaare. Jede Kante ist ein voller Zweierfächer. Beide Kantenkoordinaten verschwinden; innere Pfadterme haben Nullschlupf. Alle einfachen orientierten Pfade erfüllen genau j−1 vollständig enthaltene Fächer und m0=j+1; das Programm kontrolliert dies ausdrücklich. Damit sind die Endwerte die beiden Koeffizienten der Restriktion nach Satz 8. Eine Identifikation der rechten Rahmen ist durch die gemeinsamen Terme eindeutig bestimmt. Über F₂ gibt es keine weitere nichttriviale Skalierung. Alle Geometrien und beide Orientierungen sind bereits enumeriert.

## 3. Zielverklebungen

| m | ℓ1,ℓ2 | j | passende geordnete orientierte Paare | unabhängige Endwerte |
|---:|---|---:|---:|---:|
|15|9,9|2|2016|0|
|15|9,10|3|0|0|
|15|10,10|4|0|0|
|14|9,9|3|0|0|
|14|9,10|4|0|0|
|14|10,10|5|0|0|

Eine Ein-Term-Verklebung erreicht keines der Ziel-ℓ, da ℓ1+ℓ2≥18. Für die 2016 Paare werden beide rechten Zeilen jedes gemeinsamen Terms im direkten Summenraum identifiziert, alle anderen rechten Zeilen bleiben getrennt. Dies schließt weitere geometrische Koinzidenzen nicht aus. In jedem Fall m=15, ℓ=16, W=29, U=44, Q mod W=15. Farbränge sind die drei Permutationen von (10,10,9), je 672-mal. Der konkrete Zeuge in der Rohausgabe benutzt zwei Kopien desselben Keims, gemeinsame Terme 0 und 8; alle übrigen Terme behalten getrennte rechte Zeilen. Der Rang fehlt um genau eins; keine Ergänzung zu 74 Produkten mittels F1/C5 möglich. Bei m=14 gibt es nicht einmal einen passenden Zielpfad.

Positivkontrolle: F1 aus der Quelle liefert (ℓ,m,P1,P2,P3,W,U,Q mod W)=(17,16,11,11,9,31,48,17), exakt wie erwartet. Es wurde kein neues Verfahrens-JSON erzeugt und keine neue Matrixeinheitenprüfung behauptet. Die Keimliste ist kein Verfahrenszertifikat.

**Abbruch:** Vollständig fertig vor der 45-Minuten-Grenze. Nicht untersucht: mehr als ein Gewicht, nicht voller Träger des Gewichts, zusätzliche rechte Relationen außerhalb G1, Verklebungen entlang anderer Teilkerne oder allgemeine Verfahren.

## 4. Unveränderte Rohausgabe

```text
profile 9 (3, 3, 4) pointsets 42875 raw 56 hist {'valid': 56}
profile 9 (3, 4, 3) pointsets 42875 raw 56 hist {'valid': 56}
profile 9 (4, 3, 3) pointsets 42875 raw 56 hist {'valid': 56}
valid 9 168 distinct 168
profile 10 (3, 4, 4) pointsets 42875 raw 462 hist {'valid': 252, ('rank', (7, 6, 6), 19, 28, 9): 42, 'degree': 168}
profile 10 (4, 3, 4) pointsets 42875 raw 462 hist {'degree': 168, 'valid': 252, ('rank', (6, 7, 6), 19, 28, 9): 42}
profile 10 (4, 4, 3) pointsets 42875 raw 462 hist {'degree': 168, ('rank', (6, 6, 7), 19, 28, 9): 42, 'valid': 252}
valid 10 756 distinct 756
F1 positive control (17, 16, (11, 11, 9), 31, 48, 17)
GL orbit sizes 9 [28, 28, 28, 28, 28, 28]
GL orbit sizes 10 [84, 84, 84, 168, 168, 168]
slip pattern histogram 9 [(((0, 1, 1), (0, 1, 1), (0, 1, 1), (0, 1, 1), (0, 1, 1), (0, 1, 1), (1, 0, 1), (1, 0, 1), (1, 0, 1)), 28), (((0, 1, 1), (0, 1, 1), (0, 1, 1), (0, 1, 1), (0, 1, 1), (0, 1, 1), (1, 1, 0), (1, 1, 0), (1, 1, 0)), 28), (((0, 1, 1), (0, 1, 1), (0, 1, 1), (1, 0, 1), (1, 0, 1), (1, 0, 1), (1, 0, 1), (1, 0, 1), (1, 0, 1)), 28), (((0, 1, 1), (0, 1, 1), (0, 1, 1), (1, 1, 0), (1, 1, 0), (1, 1, 0), (1, 1, 0), (1, 1, 0), (1, 1, 0)), 28), (((1, 0, 1), (1, 0, 1), (1, 0, 1), (1, 0, 1), (1, 0, 1), (1, 0, 1), (1, 1, 0), (1, 1, 0), (1, 1, 0)), 28), (((1, 0, 1), (1, 0, 1), (1, 0, 1), (1, 1, 0), (1, 1, 0), (1, 1, 0), (1, 1, 0), (1, 1, 0), (1, 1, 0)), 28)]
path histogram 9 [((2, (1, 1)), 1008)]
slip pattern histogram 10 [(((0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 1, 1), (0, 1, 1), (0, 1, 1), (1, 0, 1), (1, 0, 1), (1, 0, 1)), 168), (((0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 1, 1), (0, 1, 1), (0, 1, 1), (1, 1, 0), (1, 1, 0), (1, 1, 0)), 168), (((0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (1, 0, 1), (1, 0, 1), (1, 0, 1), (1, 1, 0), (1, 1, 0), (1, 1, 0)), 168), (((0, 0, 0), (0, 0, 0), (0, 1, 1), (0, 1, 1), (0, 1, 1), (0, 1, 1), (1, 0, 1), (1, 0, 1), (1, 1, 0), (1, 1, 0)), 84), (((0, 0, 0), (0, 0, 0), (0, 1, 1), (0, 1, 1), (1, 0, 1), (1, 0, 1), (1, 0, 1), (1, 0, 1), (1, 1, 0), (1, 1, 0)), 84), (((0, 0, 0), (0, 0, 0), (0, 1, 1), (0, 1, 1), (1, 0, 1), (1, 0, 1), (1, 1, 0), (1, 1, 0), (1, 1, 0), (1, 1, 0)), 84)]
path histogram 10 [((2, (0, 1)), 3024), ((2, (1, 0)), 3024), ((2, (1, 1)), 504), ((3, (1, 1)), 2016)]
glue 16 9 9 j 2 counts {'pairs': 2016, 'independent': 0, ((1, 1), (1, 1)): 2016, ('measured', (16, 15, (10, 10, 9), 29, 44, 15)): 672, ('measured', (16, 15, (10, 9, 10), 29, 44, 15)): 672, ('measured', (16, 15, (9, 10, 10), 29, 44, 15)): 672} best (16, 15, (10, 10, 9), 29, 44, 15) witness (0, 0, (0, 8), (0, 8), (1, 1), (1, 1))
witness T1 ((1, 4, 5), (1, 5, 4), (1, 6, 7), (2, 4, 6), (2, 5, 7), (2, 6, 4), (3, 4, 7), (3, 5, 6), (3, 6, 5)) L1 [(1, 1, 0), (1, 1, 0), (0, 1, 1), (1, 1, 0), (0, 1, 1), (1, 1, 0), (0, 1, 1), (1, 1, 0), (1, 1, 0)] T2 ((1, 4, 5), (1, 5, 4), (1, 6, 7), (2, 4, 6), (2, 5, 7), (2, 6, 4), (3, 4, 7), (3, 5, 6), (3, 6, 5)) L2 [(1, 1, 0), (1, 1, 0), (0, 1, 1), (1, 1, 0), (0, 1, 1), (1, 1, 0), (0, 1, 1), (1, 1, 0), (1, 1, 0)]
glue 16 9 10 j 3 counts {} best None witness None
glue 16 10 10 j 4 counts {} best None witness None
glue 15 9 9 j 3 counts {} best None witness None
glue 15 9 10 j 4 counts {} best None witness None
glue 15 10 10 j 5 counts {} best None witness None
```

## 5. Vollständiger ausgeführter Python-Code

`python search.py > raw.txt` (Standardbibliothek, exakte GF(2)-Bitoperationen). Schreibt `keims.json` neben die Programmdatei. Zweiter Lauf ergab byteidentische Rohausgabe.

```python
from itertools import combinations, product, permutations
from collections import Counter, defaultdict
from functools import reduce
from operator import xor
import json
from pathlib import Path

def sum2(xs): return reduce(xor,xs,0)
def support(x):
    while x:
        b=x&-x; yield b.bit_length()-1; x^=b
def rref(rows,n):
    a=list(rows); piv=[]
    for j in range(n):
        i=len(piv); k=next((k for k in range(i,len(a)) if (a[k]>>j)&1),None)
        if k is None: continue
        a[i],a[k]=a[k],a[i]
        for k in range(len(a)):
            if k!=i and (a[k]>>j)&1:a[k]^=a[i]
        piv.append(j)
    return a,piv
def rank(rows,n):
    basis={}
    for x in rows:
        while x:
            j=x.bit_length()-1
            if j in basis:x^=basis[j]
            else:basis[j]=x;break
    return len(basis)
def quotient(rel,n):
    a,piv=rref(rel,n); free=[j for j in range(n) if j not in piv]; image=[0]*n
    for k,j in enumerate(free):image[j]=1<<k
    for i,j in enumerate(piv):image[j]=sum(((a[i]>>k)&1)<<l for l,k in enumerate(free))
    assert all(not apply(r,image) for r in rel)
    return image,len(free)
def apply(v,image):return sum2(image[i] for i in support(v))
def outer(x,y,m):return sum(y<<(i*m) for i in support(x))
def dot(x,y):return (x&y).bit_count()%2
def groups(c,m):return [list(z) for z in zip(*[(outer(g,r,m),outer(g,s,m),outer(h,r,m),outer(g^h,r^s,m)) for g,h,r,s in c])]
def fans(T):
    f=defaultdict(list)
    for i,t in enumerate(T):
        for c,x in enumerate(t):f[c,x].append(i)
    return f
def fanrows(f):return [sum2((2 if c==0 else 1 if c==1 else 3)<<(2*i) for i in ii) for (c,x),ii in f.items()]
def stats(C,m):
    z=groups(C,m); P=tuple(rank(a,3*m) for a in z[1:]); W=rank(sum(z[1:],[]),3*m); U=rank(sum(z,[]),3*m)
    return P,W,U,U-W

def analyze(T):
    n=len(T); f=fans(T)
    if len(f)!=n+1 or min(map(len,f.values()))<2:return None,'degree'
    rel=fanrows(f); im,m=quotient(rel,2*n)
    if m!=n:return None,'weight'
    C=[(g,h,im[2*i],im[2*i+1]) for i,(g,h,_) in enumerate(T)]
    if any(not r or not s or r==s for g,h,r,s in C):return None,'right'
    P,W,U,Q=stats(C,m)
    if U!=3*m-1 or Q!=n or W!=sum(P):return None,('rank',P,W,U,Q)
    # actual annihilator as vector of length 3m: one unique nonzero functional
    z=groups(C,m); dual,dim=quotient(sum(z,[]),3*m); assert dim==1
    eta=[next(v for v in range(1,8) if not dot(v,g) and not dot(v,h)) for g,h,_ in T]
    L=[]
    for i,(g,h,r,s) in enumerate(C):
        l=tuple(apply(outer(next(1<<a for a in range(3) if v&(1<<a)),y,m),dual) for v,y in [(eta[i],s),(eta[i],r),(eta[i],r^s)])
        L.append(l);assert sum(l)%2==0
    for (c,x),ii in f.items():assert not sum2(eta[i] for i in ii if L[i][c])
    assert any(any(l) for l in L)
    return dict(T=T,C=C,m=m,L=L,dual=dual,f=f,P=P,W=W,U=U),'valid'

def paths(K):
    T,C,m,L,f=(K[k] for k in ('T','C','m','L','f'));n=len(T)
    adj=defaultdict(list)
    for (c,x),ii in f.items():
        if len(ii)==2:
            i,j=ii;assert not L[i][c] and not L[j][c]
            adj[i].append((j,c));adj[j].append((i,c))
    assert max(map(len,adj.values()),default=0)<=2
    def dfs(p,colors):
        if len(p)>=2:
            j=len(p); shared=set(p); full=[(c,x) for (c,x),ii in f.items() if set(ii)<=shared];m0=rank([r for i in p for r in C[i][2:]],m)
            assert len(full)==j-1 and m0==j+1, (p,full,m0)
            if len(full)==j-1 and m0==j+1:
                val=(L[p[0]][(colors[0]+1)%3],L[p[-1]][(colors[-1]+1)%3]);assert all(not any(L[i]) for i in p[1:-1]); yield tuple(p),tuple(colors),val
        for k,c in adj[p[-1]]:
            if k not in p:yield from dfs(p+[k],colors+[c])
    for i in range(n):yield from dfs([i],[])

def enumerate_all():
    S={k:list(combinations(range(1,8),k)) for k in range(1,6)}
    K={9:[],10:[]}
    for n in K:
        for p in product(range(1,n//2+1),repeat=3):
            if sum(p)!=n+1 or min(p[i]*p[j] for i,j in [(0,1),(0,2),(1,2)])<n:continue
            hist=Counter(); h=Counter()
            for A,B,D in product(*(S[k] for k in p)):
                allowed=[(a,b,a^b) for a in A for b in B if a!=b and a^b in D]
                h[len(allowed)]+=1
                for T in combinations(allowed,n):
                    core,reason=analyze(T);hist[reason]+=1
                    if core:K[n].append(core)
            print('profile',n,p,'pointsets',sum(h.values()),'raw',sum(hist.values()),'hist',dict(hist),flush=True)
        print('valid',n,len(K[n]),'distinct',len({a['T'] for a in K[n]}),flush=True)
    return K

def glue(A,B,p,q):
    n1,n2=len(A['T']),len(B['T']);m1,m2=A['m'],B['m'];j=len(p)
    assert tuple(A['T'][i] for i in p)==tuple(B['T'][i] for i in q)
    rel=[A['C'][i][c]^(B['C'][k][c]<<m1) for i,k in zip(p,q) for c in (2,3)]
    im,m=quotient(rel,m1+m2)
    C=[(g,h,apply(r,im),apply(s,im)) for g,h,r,s in A['C']]+[(g,h,apply(r<<m1,im),apply(s<<m1,im)) for k,(g,h,r,s) in enumerate(B['C']) if k not in q]
    assert all(r and s and r!=s for g,h,r,s in C)
    P,W,U,Q=stats(C,m)
    return (len(C),m,P,W,U,Q),C

def main():
    K=enumerate_all()
    # Positive control from F1: transform second copy, match exactly one term.
    T=tuple((a,b,a^b) for a in (1,2,3) for b in (5,6,7))
    f=lambda x:x^(3 if x&4 else 0)
    A,_=analyze(T);B,_=analyze(tuple(tuple(map(f,t)) for t in T))
    st,_=glue(A,B,(1,),(0,));print('F1 positive control',st);assert st==(17,16,(11,11,9),31,48,17)
    # GL(3,2) orbit counts, preserving the colors; all geometries were enumerated.
    gl=[]
    for a,b,c in permutations(range(1,8),3):
        if a^b==c:continue
        gl.append([sum2(v for i,v in enumerate((a,b,c)) if x&(1<<i)) for x in range(8)])
    assert len(gl)==168
    for n,cores in K.items():
        orbit=Counter(min(tuple(sorted(tuple(g[x] for x in t) for t in A['T'])) for g in gl) for A in cores)
        print('GL orbit sizes',n,sorted(orbit.values()))
    catalog={}; hist=Counter(); shapes=Counter();
    for n,cores in K.items():
        for ix,A in enumerate(cores):
            for p,colors,val in paths(A):
                j=len(p);hist[n,j,val]+=1
                key=tuple(A['T'][i] for i in p);catalog.setdefault((n,key,colors),[]).append((ix,p,val))
            shapes[n,tuple(sorted(A['L']))]+=1
        print('slip pattern histogram',n,[(k[1],v) for k,v in sorted(shapes.items()) if k[0]==n])
        print('path histogram',n,[(k[1:],v) for k,v in sorted(hist.items()) if k[0]==n])
    for target in (16,15):
        for n1,n2 in ((9,9),(9,10),(10,10)):
            j=n1+n2-target; counts=Counter();best=None; bestw=None; hit=None
            for (n,key,colors),aa in catalog.items():
                if n!=n1 or len(key)!=j:continue
                bb=catalog.get((n2,key,colors),[])
                for i,p,v in aa:
                    for k,q,w in bb:
                        # keep all oriented ordered pairs (including self); no symmetry reduction
                        counts['pairs']+=1
                        independent=bool(v!=(0,0) and w!=(0,0) and v!=w)
                        counts['independent']+=independent
                        # all paths have internal relations exactly the same: j-1 fan relations
                        # compare actual ranks for every ordered matching pair
                        vk=(v,w)
                        st,C=glue(K[n1][i],K[n2][k],p,q)
                        assert st[1]==target-1
                        assert st[4]==3*st[1]-2+(int(v!=(0,0) or w!=(0,0))+int(independent))
                        counts[vk]+=1
                        counts[('measured',st)]+=1
                        if best is None or (st[4],st[5])>(best[4],best[5]):best=st;bestw=(i,k,p,q,v,w)
                        if st[4]==3*st[1] and st[5]==target and st[3]==sum(st[2]):hit=(C,st,bestw)
            print('glue',target,n1,n2,'j',j,'counts',dict(counts),'best',best,'witness',bestw,flush=True)
            if bestw:
                i,k,p,q,v,w=bestw; print('witness T1',K[n1][i]['T'],'L1',K[n1][i]['L'],'T2',K[n2][k]['T'],'L2',K[n2][k]['L'])
            if hit:
                with open(Path(__file__).with_name(f'hit_{target}.json'),'w') as f:json.dump(hit,f)
    out={str(n):[dict(T=A['T'],L=A['L'],P=A['P'],W=A['W'],U=A['U'],paths=list(paths(A))) for A in K[n]] for n in K}
    Path(__file__).with_name('keims.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
```
