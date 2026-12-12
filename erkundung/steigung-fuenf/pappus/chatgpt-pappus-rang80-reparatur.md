Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus: Rang-80-Reparatur am festen GF(5)-Block aus PR #993

## 1. Lesestand und Ergebnis

Repository: `Justus42/matmul-rank-n2m`, fest vorgegebener Merge-Commit `85306539cde5da8f5be0a865373c407ed4ed3039`. Nur lesender Zugriff; keine Repo-Änderung.

Gelesene Quellen unter `erkundung/steigung-fuenf/pappus/` (Links auf den festen Commit):

- [chatgpt-pappus-m7-vier.md](https://github.com/Justus42/matmul-rank-n2m/blob/85306539cde5da8f5be0a865373c407ed4ed3039/erkundung/steigung-fuenf/pappus/chatgpt-pappus-m7-vier.md): §§2, 6, `geometry`, `local`, `block`, `check_best.py`, GF(5) `BEST_FINAL` (Zeile 1298, `exact_geometry`) und GF(5)-Ausgabe des unabhängigen Rangtests. Blob `9933b8624ec480f8ab16dbcdd625962ebf6754cb`.
- [chatgpt-pappus-warum-rang-38.md](https://github.com/Justus42/matmul-rank-n2m/blob/85306539cde5da8f5be0a865373c407ed4ed3039/erkundung/steigung-fuenf/pappus/chatgpt-pappus-warum-rang-38.md): §§3–5, Zweierfächer-Kreuzrelation und ihre Voraussetzungen. Blob `f3e3902ba4e764f801440b738e8074e059f3f30f`.
- [chatgpt-pappus-m7.md](https://github.com/Justus42/matmul-rank-n2m/blob/85306539cde5da8f5be0a865373c407ed4ed3039/erkundung/steigung-fuenf/pappus/chatgpt-pappus-m7.md): `block`, `complete`, `verify` und `check.py` zur Ergänzung und Prüfung. Blob `e5ef7d64874519d4445202fe4bc09bec05405721`.

**Ergebnis: negative erste Ordnung.** Es gibt keine Störung der 29 rechten Zeilenpaare in GF(5)^27, die die drei geforderten Farbrang-Tangentialbedingungen erfüllt und zugleich eine nichtverschwindende Abbildung ker(U) → coker(U) erzeugt. Die vier Keimgewichte wurden dabei nicht als Nebenbedingungen festgehalten. Ein explizites Zeilenspann-Zertifikat für alle 36 Zielgleichungen liegt vor (Abschnitt 5, unveränderte Rohausgabe).

| Größe | Nachgerechnet |
|---|---:|
| ℓ, m | 29, 27 |
| N: Zeilen, Rang | 35, 31 |
| Rang der rechten Zeilenmatrix T | 27 |
| Farbränge | 17, 17, 18 |
| Rang W | 52 |
| Rang Q (allein) | 29 |
| Rang U | 80 |
| dim(U/W) | 28 |
| minimaler rechter Termrang | 2 |
| Anzahl freier Störungskoordinaten vor Nebenbedingungen | 1566 |
| Anzahl Farb-Tangentialgleichungen | 2229 |
| Rang A der Farbgleichungen | 804 |
| Dimension des zulässigen Tangentialraums | 762 |
| Rang der Zielabbildung auf diesem Raum | 0 |
| Rang [A; B] | 804 |

**Abbruch gemäß Auftrag:** Teilfrage 2 wird nicht begonnen. Keine exakte Zeilenänderung versucht, kein 133-Produkte-Verfahren, keine Brent-Prüfung. Das negative Ergebnis ist eine Barriere erster Ordnung am gegebenen Punkt, nicht der Ausschluss einer endlichen Reparatur und nicht der Ausschluss anderer Kerne.

## 2. Rekonstruktion

Die 29 Kanten werden in der exakten Reihenfolge des GF(5)-`BEST_FINAL.exact_geometry` übernommen. Insbesondere bleiben die drei Vorkommen von `(27,18,11)` drei verschiedene formale Terme. Die vier Gewichtszahlenreihen dienen ausschließlich zur Rekonstruktion des Ausgangspunktes. Die Punkte sind die lexikographisch sortierten projektiven Vertreter mit erster Nichtnullkoordinate 1. Für jede Kante (a,b,c) ist g der Vertreter von a, h das eindeutige Nichtnullvielfache des Vertreters von b mit norm(g+h)=c.

Wie in der Quelle wird für jeden farbigen Punkt der Zeilenraum der auf seine Terme eingeschränkten Gewichtsmatrix gebildet. Die entsprechenden Relationen in den 58 formalen rechten Zeilen sind in N gesammelt; für Farben 1, 2, 3 betreffen sie s, −r bzw. r−s. Eine kanonische Nullraumbasis von N ergibt T mit 58 Zeilen und 27 Spalten, wobei Zeile 2j=r_j und Zeile 2j+1=s_j ist (nullbasierte Indizes). Freie Spalten der RREF von N werden auf die Einheitsbasis gesetzt, exakt wie in `Field.quotient`.

Die Farbmatrizen P_i sind 29×81, Q ebenfalls; ihre Zeilen sind

- P_1[j] = g_j ⊗ s_j,
- P_2[j] = h_j ⊗ r_j,
- P_3[j] = (g_j+h_j) ⊗ (r_j−s_j),
- Q[j] = g_j ⊗ r_j.

W bezeichnet sowohl den Zeilenraum als auch (in der Rechnung) die vertikale Stapelung der drei Farbmatrizen. U ist die vertikale Stapelung von W und Q, in dieser Reihenfolge wie in `check_best`. Alle Tensorprodukte werden linkskoordinatenweise mit jeweils 27 rechten Koordinaten abgeflacht.

## 3. Herleitung der linearen Prüfung

Für eine Matrix C der Größe a×b und Rang r seien L und R Matrizen, deren Spalten Basen von ker(C^t) bzw. ker(C) sind. Die geforderte Tangentialbedingung lautet exakt

$$ L^t\,\dot C\,R=0. $$

Denn im(C) ist der gemeinsame Nullraum der Linearformen aus ker(C^t). Dies beschreibt die Tangente der determinantiellen Rang-≤r-Varietät am Punkt vom Rang r: Nach invertierbaren Zeilen- und Spaltenwechseln steht C als diag(I_r,0), und gerade der untere rechte Block von dot C muss verschwinden, damit die (r+1)-Minoren über den Dualzahlen verschwinden.

Variablen sind sämtliche Einträge x[j,k,b] der rechten Störung, j=0,…,28, k=0,1 (dot r, dot s), b=0,…,26. Damit sind es 29·2·27=1566 Variablen. Die linken Rahmen sind konstant. Die Störung von P_1 enthält nur dot s, die von P_2 nur dot r, die von P_3 die Differenz, die von Q nur dot r. Es wird insbesondere **nicht** N·dot T=0 gefordert, auch keine Gleichung mit den vier Gewichten. Damit sind Änderungen und der Verlust dieser Gewichte nicht von vornherein ausgeschlossen.

Für jede Farbe und jedes Paar l,v von Basisvektoren der linken und rechten Kerne ist l^t dot P_i v eine Linearform in x. Die Koeffizientenzeile an (j,k,b) ist

$$ l_j\,\eta_{ik}\sum_{a=0}^2 f_{ij,a}v_{27a+b}, $$

wobei f_1=g, f_2=h, f_3=g+h und die Vorzeichenpaare η_1=(0,1), η_2=(1,0), η_3=(1,−1) sind. Für den Q-Block gilt f_4=g und η_4=(1,0). Bei U wird über die vier Blöcke summiert, mit den jeweils 29 passenden Komponenten von l.

Die Farbgleichungen werden als Matrix A gestapelt. Wegen der Kernmaße (12,64), (12,64), (11,63) hat A genau 12·64+12·64+11·63=2229 Zeilen. Die zulässigen Störungen sind ker(A). U hat Größe 116×81 und Rang 80. Seine linken und rechten Kerne haben Dimension 36 bzw. 1. Die 36 Einträge von L_U^t dot U R_U ergeben die Zeilen der Matrix B. Eine gesuchte Richtung existiert genau dann, wenn B auf ker(A) nicht identisch null ist, also genau dann, wenn Rang([A;B]) > Rang(A).

## 4. Nachgerechnet: Zertifikat und Interpretation

Die exakte Elimination modulo 5 liefert Rang(A)=804, Rang([A;B])=804. Zusätzlich liefert der Code nicht nur diese beiden Zahlen, sondern eine explizite Koeffizientenmatrix C (36×2229) mit **B=C A** modulo 5. Für jede Zeile B_k steht in der Rohausgabe eine Liste (j,c_j), so dass B_k=Σ_j c_j A_j. Alle 36 Zeilenidentitäten werden koordinatenweise durch Matrixmultiplikation geprüft; `CERTIFICATE B = C A: True` ist der entsprechende Test. Zum Nachprüfen kann man die ausgegebenen Listen direkt einsetzen, ohne dem Eliminationsverfahren für die Zertifikatsgewinnung vertrauen zu müssen.

Die Nummerierung für A ist nullbasiert und farbweise: A_0…A_767 für Farbe 1, A_768…A_1535 für Farbe 2, A_1536…A_2228 für Farbe 3. Innerhalb einer Farbe läuft der Index der linken Nullraumbasis außen, der rechte innen. Die Nullraumbasen werden aus der RREF gebildet, freie Koordinaten in aufsteigender Reihenfolge; die gleiche Regel gilt für B. Die Variablen werden in der Reihenfolge (j,k,b) abgeflacht. Die Konstruktion beider Koeffizientenmatrizen ist zusätzlich mit einer separat formulierten vektorisierten Kontraktion geprüft (`einsum`-Assertions im Code).

Für jede zulässige Störung folgt unmittelbar Bx=C Ax=0. Damit bleibt die induzierte Abbildung ker(U)→coker(U) identisch null. Die W-internen Relationen und insbesondere die zusätzliche Q-Relation können also in der verlangten ersten Ordnung nicht zu einem Ranggewinn von U führen. Dass W bereits die direkte Summe der drei Farbräume ist (17+17+18=52), erklärt, weshalb der Ansatz die W-Rangbilanz kontrolliert: die Tangentialbedingungen für die drei Farbblöcke sind hinreichend für die Tangentialbedingung des gestapelten W am Ausgangspunkt.

**Grenzen:** Dieser Test verwendet ausdrücklich die drei individuellen Farbrang-Tangentialbedingungen, wie beauftragt. Er behauptet nicht, dass die Bedingung allein für den Gesamtrang W dieselbe Tangente erzeugt. Eine reine W-Rangbedingung kann prinzipiell auch Störungen zulassen, bei denen Farbabhängigkeiten infinitesimal in andere Farbräume wandern. Außerdem beweist der Test nicht, dass alle höheren Ordnungen verschwinden, oder dass es keine endliche Änderung im GF(5)-Punktraum gibt. Es wurden weder andere Geometrien noch andere Körper noch weitere Koeffizientenfüllungen getestet. Das Zweierfächer-Lemma aus der Lesebasis setzt erhaltene Pappus-Gewichte voraus; hier wurde es nicht zur Abkürzung des Tests verwendet. Das Zertifikat gilt für beliebige rechte Störungen unter den angegebenen linearen Farbbedingungen, unabhängig von den ursprünglichen Gewichten.

Die Ergänzung aus M7 benötigt bei m=27 und ℓ=29 die Unabhängigkeit aller 29 Q-Klassen modulo W sowie eine Basis aus Q und 52 Eckvektoren; dann beträgt die Produktzahl 29+2·52=133. Am Ausgangspunkt ist dim(U/W)=28. Da kein Ranggewinn erster Ordnung existiert, wird kein Ergänzungsversuch gestartet. Die Abbruchregel ist erfüllt.

## 5. Vollständiger ausgeführter Code und unveränderte Rohausgabe

Reproduktion: Python 3 mit NumPy; den folgenden Code als `rang80_reparatur.py` speichern und `OPENBLAS_NUM_THREADS=1 python rang80_reparatur.py` ausführen. Alle Ränge und Gleichungen werden exakt modulo 5 berechnet, ohne Fließkomma-Rangtest und ohne Zufall. Eine eventuell vorhandene Verzweigung für den positiven Fall wurde nicht erreicht.

### Code

```python
import itertools as it
import numpy as np
import hashlib

p=5; ell=29; m=27
edges=np.array([[0,1,5],[0,12,11],[0,27,30],[6,1,11],[6,12,30],[6,18,30],[6,27,5],[8,4,11],[8,5,12],[8,5,16],[8,18,23],[8,22,11],[20,1,30],[20,5,11],[20,18,16],[20,18,17],[20,28,11],[24,5,11],[24,18,12],[25,1,30],[25,27,11],[27,1,17],[27,4,16],[27,5,23],[27,18,11],[27,18,11],[27,18,11],[27,22,12],[27,28,30]])
weights=np.array([[1,1,1,1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0],[0,0,0,1,0,1,0,0,0,0,0,0,1,0,0,1,1,0,0,0,0,1,0,0,1,0,0,0,1],[0,0,0,0,0,0,0,1,0,1,1,0,0,1,1,0,0,0,0,0,0,0,1,1,0,1,0,0,0],[0,0,0,0,0,0,0,0,1,0,1,1,0,0,0,0,0,1,1,0,0,0,0,1,0,0,1,1,0]])

def rref(a):
    a=np.array(a,dtype=np.int16,copy=True)%p
    piv=[]; r=0
    for j in range(a.shape[1]):
        if r==len(a): break
        hits=np.flatnonzero(a[r:,j])
        if not len(hits): continue
        k=r+hits[0]; a[[r,k]]=a[[k,r]]
        a[r]=a[r]*pow(int(a[r,j]),-1,p)%p
        f=a[:,j].copy(); f[r]=0
        ids=np.flatnonzero(f)
        a[ids,j:]=(a[ids,j:]-f[ids,None]*a[r,j:])%p
        piv.append(j); r+=1
    return a,piv

def rank(a): return len(rref(a)[1])
def null(a):
    R,P=rref(a); free=[i for i in range(a.shape[1]) if i not in P]
    T=np.zeros((a.shape[1],len(free)),dtype=np.int16)
    T[free]=np.eye(len(free),dtype=np.int16)
    T[P]=-R[:len(P),free]%p
    assert not np.any(a.astype(np.int64)@T%p)
    return T

def norm(v):
    v=np.asarray(v)%p; return tuple(v*pow(int(v[np.flatnonzero(v)[0]]),-1,p)%p)
points=np.array(sorted({norm(v) for v in it.product(range(p),repeat=3) if any(v)}))
g=np.array([points[a] for a,b,c in edges]); h=np.array([next(points[b]*k%p for k in range(1,p) if norm(points[a]+points[b]*k)==tuple(points[c])) for a,b,c in edges]); z=(g+h)%p
N=[]
for i in range(3):
    for x in sorted(set(edges[:,i])):
        ids=np.flatnonzero(edges[:,i]==x)
        red, piv=rref(weights[:,ids])
        for rr in red[:len(piv)]:
            a=np.zeros((ell,2),dtype=np.int16)
            if i==0: a[ids,1]=rr
            elif i==1: a[ids,0]=-rr
            else: a[ids,0]=rr; a[ids,1]=-rr
            N.append(a.ravel()%p)
N=np.array(N); T=null(N)
assert T.shape==(58,27)

def blocks(T):
    r,s=T[::2],T[1::2]
    def kr(x,y): return (x[:,:,None]*y[:,None,:]).reshape(ell,3*m)%p
    colors=[kr(g,s),kr(h,r),kr(z,r-s)]
    Q=kr(g,r); W=np.concatenate(colors); U=np.concatenate([W,Q])
    return colors,Q,W,U
colors,Q,W,U=blocks(T)
print('N rows, rank N, rank T:',len(N),rank(N),rank(T),flush=True)
print('P1,P2,P3,W,Q,U:',*[rank(c) for c in colors],rank(W),rank(Q),rank(U),flush=True)
print('minimum right pair rank:',min(rank(T[2*j:2*j+2]) for j in range(ell)),flush=True)
assert [rank(c) for c in colors]==[17,17,18] and rank(W)==52 and rank(U)==80
# Variables x[j, k, b], k=0 for dr, k=1 for ds.
# For a row coefficient vector l and a column kernel vector v,
# l^t dP v is linear, with contraction v reshaped to 3 x m.
frames=[g,h,z,g]; signs=[(0,1),(1,0),(1,-1),(1,0)]
def functional(l,v,which):
    f=np.zeros((ell,2,m),dtype=np.int16)
    for i,lc in which(l):
        y=frames[i]@v.reshape(3,m)%p
        for k in range(2): f[:,k,:]=(f[:,k,:]+signs[i][k]*lc[:,None]*y)%p
    return f.ravel()
A=[]; labels=[]
for i,C in enumerate(colors):
    L=null(C.T); R=null(C)
    print('color',i+1,'left/right null dimensions:',L.shape[1],R.shape[1],flush=True)
    for j,l in enumerate(L.T):
        for k,v in enumerate(R.T):
            A.append(functional(l,v,lambda a: [(i,a)])); labels.append((i+1,j,k))
A=np.array(A,dtype=np.int16)
L=null(U.T); R=null(U)
B=np.array([functional(l,v,lambda a: list(enumerate(a.reshape(4,ell)))) for l in L.T for v in R.T],dtype=np.int16)
print('A,B shapes:',A.shape,B.shape,flush=True)
print('U left/right null dimensions:',L.shape[1],R.shape[1],flush=True)
# Check the coefficient construction by probing every coordinate, via
# direct block formula for each left/right null vector (vectorized).
for i,C in enumerate(colors):
    Li=null(C.T); Ri=null(C); start=sum((ell-rank(c))*(3*m-rank(c)) for c in colors[:i]); stop=start+Li.shape[1]*Ri.shape[1]
    Y=np.einsum('ja,abk->jbk',frames[i],Ri.reshape(3,m,-1))%p
    direct=np.einsum('ju,jbk,v->ukjvb',Li,Y,np.array(signs[i])).reshape(stop-start,-1)%p
    assert np.array_equal(direct,A[start:stop])
Y=np.stack([f@R.reshape(3,m)%p for f in frames]); direct=np.einsum('iju,ijb,iv->ujvb',L.reshape(4,ell,-1),Y,np.array(signs)).reshape(len(B),-1)%p
assert np.array_equal(direct,B)
# Incremental echelon, retaining the original independent row indices.
# Track combinations only for selected rows, via an upper bound square
# matrix. Reduce each B row against the echelon and recover coefficients.
E=[]; piv=[]; selected=[]; comb=[]
for j,a in enumerate(A):
    v=a.copy(); coeff=np.zeros(len(A),dtype=np.int16)
    # Sparse row-by-row elimination (usually only a few nonzero pivots).
    for k,c in enumerate(piv):
        f=int(v[c])
        if f:
            v=(v-f*E[k])%p
            coeff=(coeff-f*comb[k])%p
    if np.any(v):
        c=int(np.flatnonzero(v)[0]); inv=pow(int(v[c]),-1,p)
        coeff[j]=1
        E.append(v*inv%p); comb.append(coeff*inv%p); piv.append(c); selected.append(j)
print('rank A:',len(E),'tangent dimension:',A.shape[1]-len(E),flush=True)
# E rows are in insertion order, not necessarily increasing pivot order;
# each new row vanishes at all earlier pivots. That is sufficient.
res=[]; cert=[]
for b in B:
    v=b.copy(); coeff=np.zeros(len(A),dtype=np.int16)
    for k,c in enumerate(piv):
        f=int(v[c])
        if f:
            v=(v-f*E[k])%p; coeff=(coeff+f*comb[k])%p
    assert np.array_equal((coeff.astype(np.int64)@A+v)%p,b)
    res.append(v); cert.append(coeff)
res=np.array(res); cert=np.array(cert)
print('rank of residual B:',rank(res),'rank stacked A,B:',len(E)+rank(res),flush=True)
if not np.any(res):
    print('CERTIFICATE B = C A:',np.array_equal(cert.astype(np.int64)@A%p,B),flush=True)
    for k,c in enumerate(cert):
        print('B',k,'=',[(int(j),int(c[j])) for j in np.flatnonzero(c)],flush=True)
    print('STOP: no first-order direction.',flush=True)
else:
    # Choose the lexicographically first nonzero residual row, and first
    # free coordinate on which it is nonzero. Back-substitute pivot values.
    b=next(i for i,v in enumerate(res) if np.any(v))
    j=int(np.flatnonzero(res[b])[0]); assert j not in piv
    delta=np.zeros(A.shape[1],dtype=np.int16); delta[j]=1
    for k,c in reversed(list(enumerate(piv))): delta[c]=-int(E[k].astype(np.int64)@delta)%p
    assert not np.any(A.astype(np.int64)@delta%p)
    assert np.any(B.astype(np.int64)@delta%p)
    print('direction B row, free variable:',b,j,flush=True)
    print('direction sparse:',[(int(j),int(delta[j])) for j in np.flatnonzero(delta)],flush=True)
    # One deterministic exact attempt: step 1 on this tangent.
    T1=(T+delta.reshape(2*ell,m))%p
    cs,qs,ws,us=blocks(T1)
    print('exact step ranks P1,P2,P3,W,Q,U:',*[rank(c) for c in cs],rank(ws),rank(qs),rank(us),flush=True)
    print('exact min right term rank:',min(rank(T1[2*j:2*j+2]) for j in range(ell)),flush=True)
    if rank(ws)>52: print('STOP: first failed condition W rank <=52.',flush=True)
    elif rank(us)!=81: print('STOP: first failed condition U rank 81.',flush=True)
    else: raise RuntimeError('Exact candidate requires completion checks.')
```

### Unveränderte Rohausgabe des erfolgreichen Rechenlaufs

```text
N rows, rank N, rank T: 35 31 27
P1,P2,P3,W,Q,U: 17 17 18 52 29 80
minimum right pair rank: 2
color 1 left/right null dimensions: 12 64
color 2 left/right null dimensions: 12 64
color 3 left/right null dimensions: 11 63
A,B shapes: (2229, 1566) (36, 1566)
U left/right null dimensions: 36 1
rank A: 804 tangent dimension: 762
rank of residual B: 0 rank stacked A,B: 804
CERTIFICATE B = C A: True
B 0 = [(41, 3), (45, 3), (46, 3), (53, 1), (56, 4), (57, 1), (58, 1), (59, 3), (61, 1)]
B 1 = [(72, 3), (73, 2), (96, 2), (98, 1), (100, 4), (105, 1), (109, 1), (110, 4)]
B 2 = [(136, 3), (137, 2), (160, 2), (162, 1), (164, 4), (169, 1), (173, 1), (174, 4)]
B 3 = [(198, 2), (200, 1), (201, 4), (224, 4), (226, 2), (228, 1)]
B 4 = [(262, 2), (264, 1), (265, 4), (288, 4), (290, 2), (292, 1)]
B 5 = [(326, 1), (328, 3), (329, 2), (336, 2), (341, 2), (352, 4), (354, 2), (356, 1)]
B 6 = [(390, 1), (392, 3), (393, 2), (400, 2), (405, 2), (416, 4), (418, 2), (420, 1)]
B 7 = [(454, 1), (456, 1), (457, 4), (468, 2), (469, 4), (480, 1), (482, 3), (484, 3)]
B 8 = [(518, 2), (528, 1), (532, 1), (533, 3), (548, 2)]
B 9 = [(592, 3), (596, 3), (597, 4)]
B 10 = [(656, 3), (660, 3), (661, 4)]
B 11 = [(720, 3), (724, 3), (725, 4)]
B 12 = [(770, 3), (773, 3), (779, 2), (781, 1), (782, 3), (797, 1), (799, 4)]
B 13 = [(855, 4), (861, 3), (862, 2), (863, 2), (864, 1), (866, 4)]
B 14 = [(919, 2), (925, 2), (926, 3), (927, 3), (928, 4), (937, 3), (941, 3), (949, 1)]
B 15 = [(962, 2), (965, 2), (983, 3)]
B 16 = [(1047, 2), (1053, 2), (1054, 3), (1055, 3), (1056, 4), (1065, 3), (1069, 3), (1077, 1)]
B 17 = [(1111, 1), (1117, 4), (1118, 1), (1119, 1), (1120, 3), (1122, 3), (1129, 3), (1133, 3), (1141, 1)]
B 18 = [(1175, 4), (1181, 3), (1182, 2), (1183, 2), (1184, 1), (1186, 4)]
B 19 = [(1218, 4), (1221, 4), (1227, 4), (1231, 1)]
B 20 = [(1282, 4), (1285, 4), (1291, 4), (1295, 1)]
B 21 = [(1346, 4), (1349, 4), (1355, 4), (1359, 1)]
B 22 = [(1410, 4), (1413, 4), (1419, 4), (1421, 2), (1422, 1), (1431, 4), (1437, 3), (1439, 2)]
B 23 = [(1483, 1), (1485, 1), (1486, 3), (1487, 1), (1495, 2), (1501, 2), (1503, 3)]
B 24 = [(1554, 4), (1564, 3), (1565, 2), (1566, 2), (1567, 1), (1569, 4)]
B 25 = [(1605, 3), (1606, 4), (1607, 3), (1613, 2), (1616, 2), (1623, 3), (1627, 3), (1629, 3), (1631, 4)]
B 26 = [(46, 1), (53, 3), (61, 2), (134, 3), (164, 2), (174, 2), (518, 3), (548, 3), (779, 1), (783, 4), (791, 3), (919, 4), (930, 3), (949, 2), (971, 2), (975, 3), (983, 2), (1554, 1), (1561, 3), (1569, 2), (1607, 2), (1612, 1), (1613, 4), (1617, 2), (1623, 4), (1631, 1)]
B 27 = [(1731, 4), (1732, 2), (1738, 1), (1742, 1), (1743, 2), (1753, 2), (1755, 2), (1776, 2)]
B 28 = [(1794, 3), (1795, 4), (1796, 4), (1801, 3), (1805, 3), (1806, 4), (1816, 4), (1818, 4), (1820, 1)]
B 29 = [(1857, 3), (1858, 4), (1859, 1), (1864, 3), (1865, 3), (1868, 1), (1869, 1), (1875, 3), (1879, 2), (1881, 2), (1883, 2)]
B 30 = [(1922, 4), (1928, 2), (1938, 4), (1959, 3), (1973, 4)]
B 31 = [(1985, 4), (1991, 2), (2001, 4), (2022, 3), (2036, 4)]
B 32 = [(2048, 4), (2054, 2), (2064, 4), (2085, 3), (2099, 4)]
B 33 = [(2109, 1), (2110, 3), (2117, 2), (2127, 2), (2143, 3), (2147, 3), (2158, 3), (2160, 3)]
B 34 = [(69, 3), (74, 1), (105, 4), (109, 3), (389, 3), (394, 1), (400, 1), (404, 2), (709, 3), (714, 1), (720, 3), (724, 1), (1057, 3), (1076, 2), (1226, 1), (1249, 3), (1482, 2), (1505, 4), (1757, 1), (1776, 3), (1938, 4), (1973, 3), (2172, 3), (2173, 4), (2174, 3), (2180, 2), (2183, 2), (2194, 3), (2196, 3)]
B 35 = [(292, 3), (328, 3), (329, 2), (336, 2), (341, 2), (352, 4), (354, 2), (356, 2), (456, 4), (457, 1), (468, 3), (469, 3), (480, 4), (482, 2), (582, 2), (597, 1), (646, 3), (656, 3), (660, 3), (661, 3), (861, 2), (862, 3), (863, 3), (864, 4), (1111, 3), (1141, 4), (1282, 1), (1285, 1), (1291, 4), (1346, 4), (1349, 4), (1355, 1), (1419, 2), (1431, 1), (1801, 3), (1805, 3), (1813, 3), (1991, 2), (2002, 3), (2022, 3), (2054, 3), (2065, 2), (2085, 2), (2128, 3), (2143, 1), (2147, 1)]
STOP: no first-order direction.
```
