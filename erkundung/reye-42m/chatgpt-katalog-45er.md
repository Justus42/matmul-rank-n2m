Außerhalb der Stufen, ungeprüft, kein Status.

# Katalogvergleich: der 45er für ⟨4,2,7⟩

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Der Lille-45er ist nach einem inneren Vorzeichenwechsel exakt eine Satz-A-Ergänzung: 11 Kernterme und 17 Paare. | gerechnet: über ℚ alle Dualbasis- und Korrekturausgaben verglichen; 3.136 Brent-Koeffizienten stimmen über ℤ | unabhängige Gegenlesung |
| Die 11 Kernterme markieren 10 geometrische Geraden und 14 Punkte. Sechs tragen den einzigen globalen Gewichtskanal und bilden ein 3×3-Gitter auf einer glatten Quadrik. | gerechnet: Inzidenzen, Gewichte, eindeutige Quadrik | kein allgemeines Fortsetzungsprinzip |
| Beim 45er sind D_lokal=16 und rk R_lokal=15; der eine globale Gewichtskanal allein liefert nur D_global=9 und rk R_global=8. | gerechnet; Trennung von Satz A und global gewichtetem Satz B | allgemeines Werkzeug für die zusätzlichen lokalen Relationen |
| Der 51er kombiniert zwei Quadrikgitter außerhalb von Reye. Die 11 Punkte des 70ers sind dagegen projektiv Reye minus einen Punkt. | gerechnet: glatte Quadriken bzw. expliziter projektiver Transformator; der 70er-Kern hat 10 der 12 verbleibenden Geraden | keine Folgerung auf Gleichheit der Gewichtssysteme |
| Für die gekoppelte Gitterlinie ist (ℓ,e,m,r)=(38,7,23,146) ein Ziel unter 108/17. | hergeleitet: Bilanzziel, kein Kandidat | Mehrkanalkopplung finden, D=60, rk R=53 und rk Ψ=152 belegen |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: [main 4aa0aab82bd40681d2377c4e2e916ae5832e14c8](https://github.com/Justus42/matmul-rank-n2m/tree/4aa0aab82bd40681d2377c4e2e916ae5832e14c8), insbesondere [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/4aa0aab82bd40681d2377c4e2e916ae5832e14c8/erkundung/reye-42m/auftrag-chatgpt-katalog-45er.md), [Fable §§2–5](https://github.com/Justus42/matmul-rank-n2m/blob/4aa0aab82bd40681d2377c4e2e916ae5832e14c8/erkundung/steigung-fuenf/pappus/claude/fable-pappus-p3.md), die dortigen Parser-/Analyseprogramme, die Reye-Lesenotiz und #1523 als Vergleich. Auswertung 17.12.2026. Keine Repo-Änderung, keine Suche nach 127, kein Lean und kein Bud-Export.

## 1. Quellen und Reproduktion

**Übernommen (Quelle).** Lille-Katalog, auf der [Startseite](https://fmm.univ-lille.fr/) ausgewiesene Version 38cceb4e4e4e2cffaabcea641dd7e3715c9eb311. Maßgeblich sind zur eindeutigen Identifikation die SHA-256 der tatsächlich heruntergeladenen komprimierten Bytes. Keine andere Variante desselben Formats wird mit diesen Dateien gleichgesetzt.

| r | Katalogbeschreibung | Gelesene Maple-Tensordatei | SHA-256 |
|---:|---|---|---|
| 45 | [Lille 2×4×7](https://fmm.univ-lille.fr/2x4x7.html), Novikov et al. (AlphaEvolve 2025) | [Tensor](https://fmm.univ-lille.fr/2x4x7_tensor.mpl.bz2) | c232b83311c059803b7124a8baf043c8a58b355714cd6363ea8bb00f40956c68 |
| 51 | [Lille 2×4×8](https://fmm.univ-lille.fr/2x4x8.html), Novikov et al. (AlphaEvolve 2025) | [Tensor](https://fmm.univ-lille.fr/2x4x8_tensor.mpl.bz2) | 8ca276bac004788f22fe35055150cdd8f76e91054008983a30f61069008adb53 |
| 70 | [Lille 2×4×11](https://fmm.univ-lille.fr/2x4x11.html), Perminov (Februar 2026) | [Tensor](https://fmm.univ-lille.fr/2x4x11_tensor.mpl.bz2) | 4aaa1b114557e3fa8d07483567fbfcb32f5736dc59a86436b85fe921890d24f6 |

**Gerechnet.** Die drei Dateien enthalten ganzzahlige Faktoren; alle 3.136, 4.096 bzw. 7.744 möglichen Brent-Koeffizienten der jeweiligen Formate stimmen exakt. Die Rang- und Geometrierechnung erfolgt über ℚ, ohne aus der Ganzzahligkeit eine unveränderte Geometrie nach Reduktion abzuleiten.

## 2. Der 45er ist ein Satz-A-Kern

**Hergeleitet.** Für eine Katalogtermtripel-Reihenfolge (U,V,W) in den Formaten 2×4, 4×m, m×2 ist die gewünschte Orientierung ⟨4,2,m⟩ (UᵀJ,JWᵀ,V) mit J=diag(1,−1). Das ist Transposition plus gemeinsamer Basiswechsel des inneren zweidimensionalen Raums; J²=I. Jetzt haben 11 Terme links und rechts Rang zwei. Die 34 übrigen haben links und rechts Rang eins. Die sechs normierten Paare innerer Richtungen stimmen exakt mit Fables drei (σ,τ)-Farben überein. Je Farbe werden die projektiven äußeren Faktoren [a] und [b] gemeinsam als Schlüssel verwendet; jedes Paar besitzt einmal σ und einmal τ.

**Gerechnet.** Für den linken Faktor [g h] und den rechten [ρᵀ;sᵀ] setze Q_t=gρᵀ und W_t^1=gsᵀ, W_t^2=hρᵀ, W_t^3=(g+h)(ρ−s)ᵀ. Die elf Q_t und die siebzehn X_j=a_j b_jᵀ sind eine Basis des 28-dimensionalen Ausgaberaums. Die farbigen Eckräume haben Dimensionen (6,5,6), und jede W_t^k liegt im richtigen Farbraum. Nach Berücksichtigung der Vorzeichen und Normskalare stimmen nicht nur die σ-Ausgabe X_j* und die Kernausgabe Q_t*, sondern auch jede katalogisierte τ-Ausgabe X_j*+ε_k Σ_t c_tj Q_t* mit Satz A überein. Alle 17 Paare stimmen einzeln. „Gemeinsame Dualbasismatrix“ bedeutet hier der gemeinsame Anteil X_j*, nicht Gleichheit der beiden vollständigen Ausgabematrizen.

**Gerechnet.** Punkte sind in der folgenden Tabelle bis auf Skalar angegeben. Die Farben sind Fables Eckfarben 1,2,3. Derselbe geometrische Punkt kann zwei farbige Marken haben. Die Kerntermnummerierung t0,…,t10 folgt der Reihenfolge der Rang-zwei-Terme in der Katalogdatei.

| Punkt | Repräsentant | Farben | Punkt | Repräsentant | Farben |
|---|---|---|---|---|---|
| P0 | (0,0,0,1) | 2,3 | P7 | (1,−1,0,0) | 3 |
| P1 | (0,0,1,−1) | 3 | P8 | (1,−1,1,−1) | 3 |
| P2 | (0,0,1,0) | 1,3 | P9 | (1,−1,1,0) | 2 |
| P3 | (0,1,−1,0) | 2 | P10 | (1,0,0,−1) | 1 |
| P4 | (0,1,0,−1) | 3 | P11 | (1,0,0,0) | 2 |
| P5 | (0,1,0,0) | 1 | P12 | (1,0,1,−1) | 1 |
| P6 | (0,1,0,1) | 2 | P13 | (1,0,1,0) | 1 |

| Term | P in Farben 1/2/3 | Globale Gewichtskoordinate |
|---:|---|---:|
| 0 | 10,11,0 | 1 |
| 1 | 12,9,4 | 0 |
| 2 | 13,11,2 | 1 |
| 3 | 10,3,8 | −1 |
| 4 | 2,0,1 | 0 |
| 5 | 2,9,7 | 0 |
| 6 | 5,0,4 | 0 |
| 7 | 5,3,2 | 1 |
| 8 | 5,11,7 | 0 |
| 9 | 5,6,0 | −1 |
| 10 | 13,6,8 | 1 |

**Gerechnet.** Die sechs nichtverschwindend gewichteten Geraden liegen auf der glatten Quadrik x₂x₃−x₀x₁=0 (Koordinaten nullbasiert). Die beiden Regelscharen bestehen aus {t0,t7,t10} und {t2,t3,t9}; die neun Kreuzungen sind genau die neun farbigen Marken der nichtverschwindenden Gewichte. Die fünf übrigen Geraden sind echte Kernterme, auch wenn sie in diesem globalen Vektor Gewicht null haben. Unter den 14 Punkten hat die Gerade (P0,P4,P5,P6) sogar vier markierte Punkte; die Kerninzidenz markiert je Term nur drei (t6 und t9 markieren dieselbe Gerade verschieden).

**Gerechnet (Präzisierung zur Zählweise).** Im 45er sind die 11 **farbig markierten** Tripel verschieden. Geometrisch liefern t6=(P5,P0,P4) und t9=(P5,P6,P0) dieselbe Gerade (P0,P4,P5,P6); daher sind es **zehn verschiedene geometrische Kerngeraden**. Diese Unterscheidung ist für den Vergleich mit Reye nötig. Entsprechend wird im Anhang zusätzlich nach dem zweidimensionalen Geradenspann dedupliziert.

## 3. Was globale Gewichte erfassen und was nicht

**Hergeleitet.** Für jede farbige Marke bestimme ich den gesamten Relationsraum der zugehörigen rechten Eckvektoren, mit den im Katalog tatsächlich vorliegenden Rahmen g,h. Direkt daraus entsteht R_lokal. Ein globaler Gewichtskanal muss in jeder Marke zu diesem Relationsraum einschränken; die gemeinsame Lösungsmenge ergibt R_global. Die Definition verwendet die unskalierten Vektoren s,−ρ,ρ−s: Ein normalisierter linker Punkt verschiebt nur den Skalar in die rechte Eckzeile und wird für die Gewichtsanbindung wieder ausgeglichen. Ψ benutzt für jeden Term zwei Normalen derselben Kerngeraden. e bezeichnet hier die Dimension des globalen Gewichtsraums; in allen drei Beispielen stimmt sie mit D_lokal−rk R_lokal überein. Das ist keine unterstellte allgemeine Gleichheit.

| r | ℓ | e | D_lokal / rk R_lokal / rk Ψ_lokal | D_global / rk R_global / rk Ψ_global | m aus R_lokal |
|---:|---:|---:|---|---|---:|
| 45 | 11 | 1 | 16 / 15 / 44 | 9 / 8 / 23 | 7 |
| 51 | 13 | 2 | 20 / 18 / 52 | 18 / 16 / 46 | 8 |
| 70 | 18 | 3 | 28 / 25 / 72 | 27 / 24 / 69 | 11 |

**Gerechnet.** Lokal stimmen 4ℓ+D_lokal=4 rk R_lokal und die volle Ψ-Spaltenzahl in allen drei Fällen. Global gehen dagegen 21, 6 und 3 Ψ-Rangpunkte verloren. Auch beim 70er fehlt im rein globalen Gewichtsmodell noch eine R-Zeile. Die Hauptlektion des 45ers ist daher nicht nur „anderes Punktmuster“, sondern: Der exakte Satz-A-Kern wäre unsichtbar, wenn die Suche nur starweise Einschränkungen eines einzigen globalen Gewichtsvektors zuließe. Ein Bestehen von Satz A ist keine Behauptung, dass dieselbe Datei allein durch das bisherige globale Satz-B-Gewichtsmodell rekonstruiert wird.

## 4. Geometrievergleich

**Gerechnet.** 45 und 51 haben je 14 verschiedene markierte Punkte und können damit als volle Katalogkonfigurationen weder Teilmengen noch lineare Projektionsbilder der zwölf Reye-Punkte sein. Ihre Punkte spannen jeweils den gesamten projektiven 3-Raum. Die zwei Gewichtskanäle des 51ers liegen auf zwei glatten Quadriken mit je zwei Regelscharen zu drei Geraden. Ihre Geradenfamilien teilen die Gerade (P0,P11,P12) in der eigenen Nummerierung des 51ers; sie erscheint als zwei verschiedene Kernterme. Ein weiterer Term hat Gewicht (0,0). Der 45er benutzt das einzelne Gittermotiv bereits, nicht aber dieselbe volle 14-Punkte-Konfiguration: Unter allen markierten Punkten finden sich beim 45er 20 Geraden mit ≥3 Punkten, beim 51er 15. Die ungewichtete Inzidenz unterscheidet die beiden vollständigen Katalogmuster bereits.

**Gerechnet.** Beim 70er ist die Situation überraschend anders. In seiner Katalognummerierung
(P0,…,P10)=((0,0,0,1),(0,0,1,0),(0,0,1,1),(0,1,−1,0),(0,1,0,0),(1,0,0,0),(1,0,1,0),(1,0,1,1),(1,1,0,0),(1,1,0,1),(1,1,1,1)).
Die Matrix mit Zeilen (0,0,1,−1), (−1,1,1,0), (0,−1,0,1), (−1,0,0,0) bildet diese elf Punkte projektiv auf alle Reye-Punkte e_i±e_j außer e₀−e₁ ab. Im Reye-Index „Paare (i,j) lexikographisch, Vorzeichen − vor +“ lauten die Bilder (2,1,7,3,6,9,4,10,11,5,8), nullbasiert. Die 12 intrinsischen Dreipunktgeraden gehen auf alle 12 verbliebenen Reye-Geraden; nur 10 werden im 18-Term-Kern markiert. Geometrisch also kein Motiv jenseits von Reye. Das Gewichtsmuster bleibt davon unberührt. Für den 70er bestätigen sich (Z1)/(Z2) aus den Rang-zwei-Termen, aber die konkrete Lille-Datei besteht im getesteten Rahmen nicht aus 26 wörtlichen σ/τ-Paaren: 21 sind vollständig, zehn Rang-eins-Terme haben keinen unmittelbaren Partner unter demselben Schlüssel. Der Kernsatz kann aus den Rang-zwei-Termen eine passende Ergänzung bauen; das ist eine andere Aussage als beim wörtlich rekonstruierten 45er und 51er.

## 5. Fortsetzung: ein Ziel, kein neuer Rekord

**Hergeleitet.** Bei der ausgeglichenen Bilanz m=(2ℓ−e)/3 und r=8m−ℓ gilt r/m<108/17 genau dann, wenn ℓ/e<28/5. Unveränderte unabhängige sechstermige Gitterrichtungen haben schon ℓ/e≥6, noch ohne Brückenterme. Daher ist „mehr 45er/51er aneinanderhängen“ keine Route zu besserer Steigung. Der 70er hilft als Vergleich für gemischte Gewichte und eine kleine lokale Ergänzung, nicht als neue Geometrie.

**Offen.** Mein konkretes Ziel für die Gitterlinie des 51ers wäre (ℓ,e,m,r)=(38,7,23,146), also D_lokal=60, rk R_lokal=53 und rk Ψ_lokal=152. 146/23≈6,3478 liegt unter 108/17. Als Bauaufgabe: überlappende Quadrikgitter mit lokal verschiedenen Relationsräumen so koppeln, dass gegenüber sieben isolierten sechstermigen Trägern netto mindestens vier Terme eingespart werden (einschließlich etwaiger neuer Brücken). Dafür müssen die Kanäle echte Terme gemeinsam tragen, nicht nur dieselbe Gerade belegen, oder ihre Stützstruktur muss sich ändern. Die beobachteten lokalen Mehrrelationen sind der konkrete Anhaltspunkt. Es gibt hier weder einen solchen Kern noch einen Beweis, dass diese Geometrie den Zielwert erreicht. Das Bilanzziel bleibt ein späterer Test, keine Suchrunde dieses Auftrags.

## Anhang: Programme

**Übernommen (Quelle).** Den folgenden Parser als parse_lille.py speichern (unverändert aus Fables Repo-Fassung am genannten Commit). Die zwei weiteren Programme als kataloganalyse.py und kataloggeometrie.py speichern. Benötigt werden Python und SymPy. Die drei oben verlinkten .bz2-Dateien in das Arbeitsverzeichnis laden, dann nacheinander ausführen: python kataloganalyse.py > full.txt und python kataloggeometrie.py.

### parse_lille.py

```python
import re, bz2, sys
from fractions import Fraction as Fr
def parse(path):
    t=bz2.open(path,'rt').read() if path.endswith('.bz2') else open(path).read()
    i=t.find('Tensor:=')
    body=t[i:t.find('map(expand')]
    mats=re.findall(r'Matrix\((\d+), (\d+), \[(.*?)\]\)',body,flags=re.S)
    out=[]
    for r,c,s in mats:
        rows=re.findall(r'\[([^\[\]]*)\]',s)
        M=[[Fr(x.strip()) for x in row.split(',')] for row in rows]
        assert len(M)==int(r) and all(len(x)==int(c) for x in M)
        out.append(M)
    assert len(out)%3==0
    return [(out[i],out[i+1],out[i+2]) for i in range(0,len(out),3)]
def rank(M):
    M=[row[:] for row in M]; r=0
    rows=len(M); cols=len(M[0])
    for c in range(cols):
        p=None
        for i in range(r,rows):
            if M[i][c]!=0: p=i;break
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(rows):
            if i!=r and M[i][c]!=0:
                f=M[i][c]/M[r][c]
                M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        r+=1
    return r
if __name__=='__main__':
    from collections import Counter
    for f in sys.argv[1:]:
        T=parse(f)
        print(f,len(T),sorted(Counter((rank(U),rank(V),rank(W)) for U,V,W in T).items()))

```

### kataloganalyse.py

```python
import sys, hashlib, itertools as it
from collections import Counter, defaultdict
from pathlib import Path
from sympy import Matrix, zeros
from parse_lille import parse

SLOTS = {
  ((1,0),(1,1)):(0,0), ((1,-1),(0,1)):(0,1),
  ((1,-1),(1,0)):(1,0), ((0,1),(1,1)):(1,1),
  ((1,0),(1,0)):(2,0), ((0,1),(0,1)):(2,1)}
def line(v):
    a=next(x for x in v if x)
    return tuple(x/a for x in v)
def mat(v):
    return Matrix(list(v))
def outer(a,b):
    return mat(a)*mat(b).T
def flat(A):
    return list(A)
def support(A):
    return [(i,x) for i,x in enumerate(A) if x]
def group(A,B):
    a=line(next(A[:,j] for j in range(2) if any(A[:,j])))
    b=line(next(B[i,:] for i in range(2) if any(B[i,:])))
    ia=next(i for i,x in enumerate(a) if x)
    ib=next(i for i,x in enumerate(b) if x)
    u=tuple(A[ia,:]); v=tuple(B[:,ib])
    scalar=next(x for x in u if x)*next(x for x in v if x)
    c,k=SLOTS[(line(u),line(v))]
    return c,k,a,b,(-scalar if (c,k)==(0,1) else scalar)
def brent(T,m):
    Z=Counter()
    for U,V,W in T:
      for i,x in support(U):
       for j,y in support(V):
        for k,z in support(W):
         Z[i,j,k]+=x*y*z
    for i in range(2):
      for j in range(4):
       for k in range(m): Z[4*i+j,m*j+k,2*k+i]-=1
    return sum(bool(x) for x in Z.values())
def geom(A):
    def rk(x): return Matrix([list(y) for y in x]).rank()
    n=len(A)
    lines={tuple(i for i in range(n) if rk([A[j],A[k],A[i]])==2)
           for j,k in it.combinations(range(n),2)}
    return {x for x in lines if len(x)>=3}
def calc(path,s):
    T=[tuple(Matrix(u) for u in t) for t in parse(path)]
    m=T[0][1].cols
    assert brent(T,m)==0
    assert all(x.q==1 for t in T for M in t for x in M)
    A0=[]; pairs=defaultdict(dict)
    for U,V,W in T:
        A=U.T*Matrix.diag(1,s); B=Matrix.diag(1,s)*W.T
        if A.rank()==2:
            A0.append((A[:,0],A[:,1],B[0,:].T,B[1,:].T,V))
        else:
            c,k,a,b,z=group(A,B)
            assert k not in pairs[c,a,b]
            pairs[c,a,b][k]=z*V
    complete=all(set(v)=={0,1} for v in pairs.values())
    N=len(A0)
    W=[[g*t.T,h*r.T,(g+h)*(r-t).T] for g,h,r,t,V in A0]
    Q=[g*r.T for g,h,r,t,V in A0]
    pk=[Matrix([flat(w[c]) for w in W]).rank() for c in range(3)]
    assert Matrix([flat(x) for x in Q+[a for w in W for a in w]]).rank()==N+sum(pk)==4*m
    if complete:
        N=len(A0); X=[outer(a,b) for c,a,b in pairs]
        Q=[g*r.T for g,h,r,t,V in A0]
        W=[[g*t.T,h*r.T,(g+h)*(r-t).T] for g,h,r,t,V in A0]
        H=Matrix([flat(q) for q in Q+X])
        assert H.rank()==4*m
        Hinv=H.inv()
        def coefs(A): return Hinv.T*mat(flat(A))
        cols=[(c,a,b) for c,a,b in pairs]
        for i,(g,h,r,t,V) in enumerate(A0):
            assert flat(V)==list(Hinv[:,i]), i
        for j,key in enumerate(cols):
            c,a,b=key; P=pairs[key]; E=Hinv[:,N+j]
            C=[coefs(w[c])[N+j] for w in W]
            delta=Hinv[:,:N]*mat(C)*(1 if c!=1 else -1)
            assert list(P[0])==list(E) and list(P[1])==list(E+delta), j
        for w in W:
            for c,B in enumerate(w):
                z=coefs(B)
                assert not any(z[:N])
                assert all(not x or cols[j][0]==c for j,x in enumerate(z[N:]))
    Y=defaultdict(list)
    for i,(g,h,r,t,V) in enumerate(A0):
        for c,(p,v) in enumerate(zip((g,h,g+h),(t,-r,r-t))):
            aa=line(p); lam=next(x for x in p if x)
            Y[c,aa].append((i,v,lam))
    local=[]; D=0
    for (c,a),ls in sorted(Y.items()):
        M=Matrix.hstack(*(v for i,v,_ in ls))
        rel=Matrix.hstack(*M.nullspace()).T if M.nullspace() else zeros(0,len(ls))
        D+=rel.rows
        for row in rel.tolist():
            z=[0]*(2*N)
            for x,(i,v,lam) in zip(row,ls):
                if c in (1,2): z[2*i]=x*(-1 if c==1 else 1)
                if c in (0,2): z[2*i+1]=x*(1 if c==0 else -1)
            local.append(z)
    # A global weight must satisfy every unscaled local relation.
    eq=[]
    for (c,a),ls in sorted(Y.items()):
        M=Matrix.hstack(*(v for i,v,lam in ls))
        for row in M.rowspace():
            z=[0]*N
            for x,(i,v,lam) in zip(row,ls): z[i]=x
            eq.append(z)
    E=Matrix(eq).nullspace()
    Gw=Matrix.hstack(*E) if E else zeros(N,0)
    shared=[]; D0=0
    for (c,a),ls in Y.items():
        rows=Matrix([[Gw[i,j] for j in range(Gw.cols)] for i,v,k in ls])
        D0+=rows.rank()
        for j in range(Gw.cols):
            z=[0]*(2*N)
            for i,v,lam in ls:
                x=Gw[i,j]
                if c in (1,2): z[2*i]=x*(-1 if c==1 else 1)
                if c in (0,2): z[2*i+1]=x*(1 if c==0 else -1)
            shared.append(z)
    # Correct R convention for local relations: coordinates above used unscaled v.
    assert Matrix(local).rank()==2*N-m
    Rm=Matrix(local)
    normals=[Matrix.vstack(g.T,h.T).nullspace() for g,h,r,t,V in A0]
    Psi=Matrix([[Rm[j,k//2]*normals[k//4][k%2][v] for k in range(4*N)]
                for j in range(Rm.rows) for v in range(4)])
    Rg=Matrix(shared)
    PsiG=Matrix([[Rg[j,k//2]*normals[k//4][k%2][v] for k in range(4*N)]
                 for j in range(Rg.rows) for v in range(4)])
    pts=sorted({a for c,a in Y}|{a for c,a,b in pairs})
    idx={a:j for j,a in enumerate(pts)}
    inc=[tuple(idx[line(v)] for v in (g,h,g+h)) for g,h,r,t,V in A0]
    C=geom(pts)
    return dict(m=m,n=N,brent=0,lHashes=hashlib.sha256(Path(path).read_bytes()).hexdigest(),
      complete=complete, incomplete=sum(set(z)!={0,1} for z in pairs.values()), pk=pk, D=D,Dshared=D0,e=Gw.cols,Rlocal=Rm.rank(), psiLocal=Psi.rank(),Rshared=Rg.rank(),psiShared=PsiG.rank(),
      vectors=Gw.tolist(),pts=pts,inc=inc,marked=len(Y),coreLines=len({tuple(sorted(x)) for x in inc}), geometricCoreLines=len({next(z for z in C if set(x)<=set(z)) for x in inc}),
      allLines=sorted(C),degree=sorted(Counter(x for l in C for x in l).values()),
      colors={i:sorted({c+1 for c,a in Y if a==p}) for i,p in enumerate(pts)},
      pairColors=Counter(c+1 for c,a,b in pairs))
if __name__=="__main__":
 for m,s in ((7,-1),(8,-1),(11,1)):
    print(calc(f"2x4x{m}_tensor.mpl.bz2",s))

```

### kataloggeometrie.py

```python
from kataloganalyse import *
import ast
def embeddings(A,B,n):
    def arr(L):
        adj=Counter(tuple(p) for t in L for p in it.combinations(sorted(t),2))
        deg=Counter(p for t in L for p in t)
        return adj,deg,{tuple(sorted(l)) for l in L}
    ca,da,la=arr(A);cb,db,lb=arr(B)
    order=sorted(range(n),key=lambda j:-da[j])
    def rec(mp,used):
        if len(mp)==n:
            yield mp;return
        x=order[len(mp)]
        for y in range(n):
            if y in used or da[x]!=db[y]:continue
            if any(ca[tuple(sorted((x,i)))]!=cb[tuple(sorted((y,j)))] for i,j in mp.items()):continue
            if any(((tuple(sorted((x,i,j))) in la)!=(tuple(sorted((y,mp[i],mp[j]))) in lb))
                   for i,j in it.combinations(mp,2)):continue
            yield from rec({**mp,x:y},used|{y})
    yield from rec({},set())
def find_frame(P):
    for ids in it.combinations(range(len(P)),4):
        A=Matrix.hstack(*(mat(P[k]) for k in ids))
        if not A.det(): continue
        for t in range(len(P)):
            v=A.inv()*mat(P[t])
            if all(v):return ids,t,A,v
def normalize_matrix(A):
    a=next(x for x in A if x)
    return A/a
def quadrics(P,inc,inds):
    rows=[]
    for i in inds:
        a,b=[P[j] for j in inc[i][:2]]
        for x in (a,b,tuple(a[j]+b[j] for j in range(4))):
            rows.append([x[j]*x[k] for j in range(4) for k in range(j,4)])
    Q=Matrix(rows).nullspace()
    ans=[]
    for v in Q:
        H=zeros(4);t=0
        for j in range(4):
            for k in range(j,4):
                H[j,k]=H[k,j]=v[t]/(1 if j==k else 2);t+=1
        ans.append((list(v),H.det()))
    return ans
P=[tuple(int(k==i)+sg*int(k==j) for k in range(4))
   for i,j in it.combinations(range(4),2) for sg in (-1,1)]
GR=geom(P)
print('REYE',len(GR),Counter(map(len,GR)))
D=[ast.literal_eval(x.replace('Counter({','dict({').split(", 'pairColors':")[0]+"}") for x in Path("full.txt").read_text().splitlines()]
print("45 quadric", quadrics(D[0]['pts'],D[0]['inc'],[0,2,3,7,9,10]))
print("51 quadrics",[(k,quadrics(D[1]['pts'],D[1]['inc'],[i for i,w in enumerate(D[1]['vectors']) if w[k]])) for k in range(2)])
print("70 full", quadrics(D[2]['pts'],D[2]['inc'],list(range(18))))
Q=D[2]['pts']
ids,t,A,v=find_frame(Q)
nc=0;good=0; sample=None
for delete in range(12):
    ids1=[j for j in range(12) if j!=delete]
    P1=[P[j] for j in ids1]
    L1=[tuple(ids1.index(i) for i in l) for l in GR if delete not in l]
    for mp in embeddings(D[2]['allLines'],L1,11):
        nc+=1
        B=Matrix.hstack(*(mat(P1[mp[s]]) for s in ids))
        if not B.det():continue
        w=B.inv()*mat(P1[mp[t]])
        X=normalize_matrix(B*Matrix.diag(*(w[i]/v[i] for i in range(4)))*A.inv())
        if all(line(X*mat(Q[i]))==line(mat(P1[mp[i]])) for i in range(11)):
            good+=1
            if sample is None:sample=(list(X),delete,[ids1[mp[i]] for i in range(11)])
print('70 embeddings',nc,good,sample)

```

