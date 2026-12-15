Außerhalb der Stufen, ungeprüft, kein Status.

# Ungleichung (H) bei ⟨3,3,m⟩ — zwei Angriffe

## 0. Ergebnis zuerst

**offen.** Weder ein allgemeiner Beweis von (H) noch ein vollständiges Gegenmodell zu (E1)–(E3), (SN), (N), (AS) ist gelungen. Die Abbruchregel ist erreicht. Die Frage für echte Zerlegungen und die schwächere Modellfrage bleiben offen.

**hergeleitet.** Eine zusätzliche, charakteristikfreie Zeilenraumbarriere: Setze \(S=\{\phi:\phi\otimes T^*\subseteq R\}\), \(\dim S=\sigma_R\), und \(t=2m+l-2\sigma_R\). Dann gilt

\[
 t\le1\quad\Longrightarrow\quad \sigma_R\ge m+2.
\tag{Z}
\]

**hergeleitet.** Ferner gilt bei \(t=0\), dass \(s\) gerade ist. Aus beiden Barrieren folgt: (H) gilt in jedem Modell mit \(l\le3\); insbesondere gibt es kein Gegenmodell für \(m\le2\). Der erste noch nicht ausgeschlossene Ort ist \(m=3,r=19\). Bei dieser Länge bleiben genau zwei Zahlenprofile nach den unten eingesetzten notwendigen Tests, beide mit \(\Delta=\eta_1=\eta_2=0\). „Bleiben“ bedeutet nicht, dass sie realisierbar sind.

**hergeleitet (exakte kleine Rechnung).** Zwei Auswertungsmodelle für \(m=3\) über \(\mathbb F_{101}\) erfüllen die Dimensionsbilanz mit \(2e-h=-2\), (SN) und die Rückkehrbedingung (AS), aber keine Wahl der noch fehlenden Formen kann (E2) und (E3) gemeinsam erfüllen. Für das erste Modell hat die notwendige Ausgabematrix stets Rang höchstens 5 statt 9, für das zweite sogar Rang 0. Die beiden Modelle sind ausdrücklich keine Gegenbeispiele zum Auftrag.

**hergeleitet.** Die direkte Ergänzung eines Pappus-Verfahrens für ⟨2,3,m⟩ um eine unabhängig berechnete dritte Zeile kann (H) nicht verletzen: Der neue gemeinsame Kern ist null und die Länge beträgt \(8m-\sigma\) für Pappus-Ersparnis \(\sigma\). Eine erfolgreiche Hebung müsste Produkte zeilenübergreifend teilen. Eine solche Hebung wurde nicht gefunden.

## 1. Lesestand und Notation

**übernommen (GitHub, main).** Lesestand: [`fe875779b22bd2db30d13f52ae3f3e15aec4f5ce`](https://github.com/Justus42/matmul-rank-n2m/commit/fe875779b22bd2db30d13f52ae3f3e15aec4f5ce), Merge #1241. Der Vergleich mit dem unmittelbar vorherigen main-Stand `b824afa2c756e1b5d6a3bc371acc28529e4b2868` zeigt die Auftragsdatei als neu hinzugefügt. Der Seitenbranch-Commit `36fcb2431508f0ffc2a7025a163b0b7755a2c599` enthält den identischen Auftrag; der genannte Merge ist der erste main-Stand. Nur lesender Zugriff.

**übernommen (Quellen am Lesestand).** Gelesen und als Eingänge benutzt:

- [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/fe875779b22bd2db30d13f52ae3f3e15aec4f5ce/erkundung/auftrag-chatgpt-dimension-drei-h.md).
- [Fable, innere Dimension drei](https://github.com/Justus42/matmul-rank-n2m/blob/fe875779b22bd2db30d13f52ae3f3e15aec4f5ce/erkundung/fable-innere-dimension-drei.md), §§2.1–2.5, 5, 6, 11.
- [Opus-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/fe875779b22bd2db30d13f52ae3f3e15aec4f5ce/erkundung/opus-gegenlesung-innere-dimension-drei.md), insbesondere §§3–6.
- [Lesenotiz Stapleton 24732045](https://github.com/Justus42/matmul-rank-n2m/blob/fe875779b22bd2db30d13f52ae3f3e15aec4f5ce/erkundung/literatur/begleitchat-pruefung-stapleton-24732045.md). Das Original und Lean wurden nicht unabhängig geprüft.

**übernommen (Fable §§2.1–2.4, Opus §§3–6).** Es sei \(X=F^3,Y=F^m,U=T\otimes Y\), \(\dim T=2\), \(r=6m+e\), \(\mathcal K=\ker W\), \(J=u b(U)\), \(P=A b(U)\), \(u=a(x_0)\) koordinatenweise invertierbar. Produkte sind Hadamard-Produkte. \(M:X\otimes U\to F^r\) ist \(M(x\otimes\eta)=a(x)b(\eta)\), \(R=(\ker M)^\perp\). Wie bei Fable seien \(l=\dim P/J\), \(\lambda=m+e-l\), \(D=\bigcap_x\ker F_x\), \(s=\dim D\), \(h=2m-s\). Die beiden Rückkehrabbildungen seien \(E_i\). Es gelten

\[
\begin{aligned}
\dim R&=2m+l,& l&\le\min(m+e,2h),\\
\dim A\mathcal K&=5m+3e-h-\eta_1-\eta_2,\\
\Delta&=\sigma_R-r+\dim A\mathcal K\ge0,\\
2e&=h+m-\sigma_R+\upsilon,&\upsilon&=\Delta+\eta_1+\eta_2\ge0,\\
\dim D_1&\ge s-(2h-l),&2\sigma_R&\le2m+l.
\end{aligned}
\]

**übernommen (Opus §3.3).** Die volle Dualinklusion (N) lautet \(A(A\mathcal K)^\perp\subseteq W^T(S)\). Die schwächere Dimensionsfassung genügt für die Bilanz. Die Zielungleichung ist \(2e\ge h\), äquivalent zu \(\sigma_R-m\le\upsilon\).

## 2. Ansatz I: Zeilenraum und Nullteilerfreiheit

### 2.1. Eine neue Nebenbedingung

**hergeleitet.** (SN) bleibt bei jeder Körpererweiterung gültig. Denn gäbe es über einer Erweiterung nichtnull \(x,\eta\) mit \(a(x)b(\eta)=0\), so partitioniere die Koordinaten in eine Menge \(I\), auf der \(a(x)\) verschwindet, und ihr Komplement, auf dem \(b(\eta)\) verschwindet. Die beiden homogenen linearen Systeme über dem Ausgangskörper haben auch dort nichttriviale Lösungen (der Rang ändert sich unter Erweiterung nicht). Das widerspricht (SN) über dem Ausgangskörper. Wir dürfen daher für die folgenden Rangargumente zum algebraischen Abschluss gehen, ohne Ableitungen fortsetzen zu müssen.

**hergeleitet.** Für jedes \(0\ne x\in X\) ist die Auswertung \(\operatorname{ev}_x:R\to U^*\) surjektiv. Ihr Dual ist die injektive Abbildung \(\eta\mapsto M(x\otimes\eta)\) auf das Bild, Injektivität nach (SN). Identifiziere \(U^*=T^*\otimes Y^*\) und setze \(S_x=\{\phi(x,-):\phi\in S\}\). Die Auswertung des Teilraums \(S\otimes T^*\subseteq R\) ist genau \(S_x\otimes T^*\). Daher

\[
2m=\dim\operatorname{ev}_x R\le 2\dim S_x+t,
\qquad t=\dim R-2\dim S.
\tag{Z0}
\]

**hergeleitet.** Falls \(t\le1\), folgt wegen Ganzzahligkeit \(\dim S_x=m\) für jedes \(x\ne0\). Also enthält \(S^\perp\subseteq X\otimes Y\) keinen von null verschiedenen reinen Tensor, auch nach Übergang zum algebraischen Abschluss. Die Segre-Varietät \(\mathbb P(X)\times\mathbb P(Y)\subseteq\mathbb P(X\otimes Y)\) hat Dimension \(m+1\). Wenn \(\sigma_R\le m+1\), ist \(\mathbb P(S^\perp)\) ein projektiver linearer Raum der Kodimension höchstens \(m+1\); nach dem projektiven Dimensionssatz muss er die Segre-Varietät treffen. Widerspruch. Das beweist (Z). Für \(m=1\) folgt dieselbe Aussage auch unmittelbar aus \(\dim S=3\) bei voller Auswertung.

**hergeleitet.** Im Spezialfall \(m=2\) kann man den projektiven Dimensionssatz vermeiden: Wäre \(\dim S\le3\) und \(S_x=Y^*\) für alle \(x\ne0\), wäre für jedes \(y\ne0\) die Abbildung \(X\to S^*,x\mapsto[\phi\mapsto\phi(x,y)]\) injektiv. Bei \(\dim S<3\) ist das unmöglich; bei Gleichheit ist ihre Determinante ein homogenes kubisches Polynom in zwei Variablen und besitzt über dem algebraischen Abschluss eine projektive Nullstelle.

### 2.2. Die Sättigung erzwingt geraden gemeinsamen Kern

**hergeleitet.** Bei \(t=0\) ist \(R=S\otimes T^*\) und damit, nach Umordnung der Tensorfaktoren, \(\ker M=S^\perp\otimes T\). Schreibe \(\eta=(y_1,y_2)\) in einer Basis von \(T\). Für festes \(x\) ist \(F_x\eta=0\) äquivalent zur Existenz von \(\eta'=(y_1',y_2')\) mit \(M(x\otimes\eta-x_0\otimes\eta')=0\). Das zerfällt genau in die beiden gleichen Bedingungen \(x\otimes y_i-x_0\otimes y_i'\in S^\perp\). Definiere \(D_Y=\{y:\forall x\ \exists y'\ (x\otimes y-x_0\otimes y'\in S^\perp)\}\). Dies ist ein Unterraum und \(D=D_Y\oplus D_Y\). Also ist \(s\) gerade. Diese Aussage erfordert keine Annahme an die Zerlegbarkeit einzelner Elemente von \(S\).

### 2.3. Konsequenzen für (H)

**hergeleitet.** Schreibe \(g=h-2e\). Für eine Verletzung von (H) gilt \(g\ge1\), und die Bilanz verlangt \(\sigma_R\ge m+g\). Damit \(l\ge 2g\). Ist \(\sigma_R=m+1\), so liefert (Z) zudem \(t\ge2\), also \(l\ge4\). Ist \(\sigma_R\ge m+2\), folgt \(l\ge4\) schon aus \(2\sigma_R\le2m+l\). Somit gilt die notwendige Bedingung

\[
 g>0\quad\Longrightarrow\quad l\ge\max(4,2g).
\tag{Z1}
\]

**hergeleitet.** Die Bilanz und \(l\le2h\) ergeben \(2e\ge h-l/2\ge0\). Bei \(e=0\) wäre \(l=2h\), und wegen \(l\le m\) wäre \(s=2m-h>0\). Das Rückkehrlemma liefert \(D_1=D\). Dann ist \(b(D)\) invariant unter den beiden kommutierenden Diagonaloperatoren \(a(x_i)/u\). Ihre Einschränkungen sind diagonalisierbar über \(F\), da die ursprünglichen Operatoren über \(F\) diagonal sind. Auf \(b(D)\ne0\) existiert ein gemeinsamer Eigenvektor \(b(\eta)\ne0\). Für den Eigenwert \(c\) des ersten Operators gilt \(a(x_1-c x_0)b(\eta)=0\), mit \(x_1-cx_0\ne0\), gegen (SN). Also \(e\ge1\), charakteristikfrei, bereits ohne (AS).

**übernommen (Stapleton-Lesenotiz, Punkte 2–4).** Die berichtete Hauptungleichung lautet bei \(n=k=3\) \(4e\ge 2\operatorname{rk}H-\operatorname{rk}L\); mit der Stern-/Augmentierungsnotation \(\operatorname{rk}H=h,\operatorname{rk}L=l\) ist das dieselbe skalare Schranke \(2e\ge h-l/2\). Die Notiz berichtet auch den charakteristikfreien Ausschluss von \(e=0\). Die obige unabhängige Herleitung benutzt nur die hier vorliegenden Modellaxiome, nicht Stapletons Original.

**hergeleitet.** Bei \(m=1\) ergibt \(e\ge1\) sofort (H), da \(h\le2\). Bei \(m=2\) wäre eine Verletzung nur bei \(e=1\) möglich, weil \(h\le4\). Dann gilt \(l\le m+e=3\), im Widerspruch zu (Z1). Das beweist die behauptete Minimalitätsbarriere über jedem Körper.

### 2.4. Kleinste verbleibende Zahlenprofile

**hergeleitet.** Bei \(m=3\) kommen für eine Verletzung nur \(e=1,2\) in Betracht. Die folgende Tabelle listet sämtliche Tupel \((e,h,l,\sigma_R)\), die die genannten Dimensionsbedingungen einschließlich (Z), (Z1) und der Parität bestehen. Es ist eine notwendige Liste, keine Klassifikation realisierbarer Modelle. \(s=6-h\), \(\lambda=3+e-l\), \(\upsilon=\sigma_R-3+2e-h\).

| r | e | h | s | l | σ_R | t | λ | υ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|19|1|3|3|4|4|2|0|0|
|19|1|4|2|4|5|0|0|0|
|20|2|5|1|4|4|2|1|0|
|20|2|5|1|5|4|3|0|0|
|20|2|5|1|5|5|1|0|1|
|20|2|6|0|4|5|0|1|0|
|20|2|6|0|5|5|1|0|0|

**hergeleitet.** Die Liste folgt direkt: \(h>2e\), \(h\le6\), \(4\le l\le3+e\), \(3+h-2e\le\sigma_R\le3+\lfloor l/2\rfloor\), mit (Z) und geradem \(s\) bei \(t=0\). Insbesondere sind bei Länge 19 sowohl \(\Delta\) als auch beide \(\eta_i\) null. (N) ergibt dort zusätzlich die Stabilität des normierten dualen Rückkehrraums unter den Diagonaloperatoren: nach Normierung \(u=1\) ist wegen \(\Delta=0\) der Raum \((A\mathcal K)^\perp=W^T(S)\), und (N) besagt seine Invarianz.

**offen.** Die Invarianz des dualen Raums ist kein Widerspruch zu (SN), das auf \(b(U)\) und nicht auf dem dualen Raum gilt. Eine weitere Verknüpfung der Zeilenraumgeometrie mit (E2) und (E3) wäre nötig, um die Tabelle vollständig zu schließen. Genau hier endet Ansatz I. Für große \(l\) liefert (Z0) allein keine Kontrolle der gewünschten Differenz \(\sigma_R-m-\upsilon\).

## 3. Ansatz II: Pappus-Hebung und kleine Auswertungsmodelle

### 3.1. Warum die disjunkte Zeilenergänzung nicht trägt

**übernommen (Fable §§5–6).** In der Lage ⟨2,3,m⟩ haben die angeführten Pappus-Verfahren Länge \(5m-\sigma\) mit \(\sigma=1,1,2\) für \(m=13,16,25\). Sie verletzen die n=2-Fassung von (H). Fable hat für die Ergänzung um eine triviale Zeile bei \(m=13\) bereits \(r=103\), \(s=0\) und \(2e-h=24\) gerechnet.

**hergeleitet.** Allgemein ergänze die beiden alten Ausgabezeilen unabhängig durch eine dritte, triviale Zeile mit \(3m\) Produkten. Die Produktkoordinaten der beiden Blöcke sind disjunkt; beide benutzen dasselbe \(B\). Im Punktschnitt ist die alte Abbildung \(b_{alt}:U\to F^{r_{alt}}\) injektiv (E2), ebenso die neue. Für \(\eta\in D\) muss bei der Richtung \(x\) der dritten Ausgabezeile \(a(x)b(\eta)=u b(E_\eta x)\) gelten. Auf den alten Koordinaten ist die linke Seite null, also \(E_\eta x=0\). Auf den neuen trivialen Koordinaten ist \(a(x)\) ohne Nullkoordinate (generischer Punkt), also \(b_{neu}(\eta)=0\) und \(\eta=0\). Somit \(s=0,h=2m\).

**hergeleitet.** Die Gesamtlänge ist \(r=8m-\sigma\), also \(e=2m-\sigma\) und \(2e-h=2(m-\sigma)\ge0\). Die letzte Ungleichung gilt für alle betrachteten Pappus-Verfahren; allgemeiner genügt für ⟨2,3,m⟩ die untere Schranke \(r_{alt}\ge4m\): sie folgt direkt aus \(\dim J=2m\), \(\dim\mathcal K=r_{alt}-2m\), \(J\subseteq\mathcal K\). Bei Beibehaltung von \(s=0\) müsste eine erfolgreiche Hebung weniger als \(2m+\sigma\) neue Produkte kosten, statt \(3m\). Das wäre kein disjunkter Zeilenblock mehr.

### 3.2. Zwei Kandidaten mit gesättigter Bilanz

**hergeleitet.** Für die beiden Gegenproben normieren wir \(u=1\). Sei \(m=3\), \(F=\mathbb F_{101}\). Die Spalten von \(A\) sind die Vektoren \(a(x_j)\), die Spalten von \(B\) sind die sechs Bilder der Basis von \(U=Y\oplus Y\). Beide Proben legen \(A,B,\mathcal K\) fest und lassen sämtliche unbekannten Formen \(a^i(x_j),\dot b(y_k)\) sowie die Identifikation des Ausgaberaums frei. Es werden keine echten Verfahren gesucht.

**hergeleitet.** Hankel-Kandidat (r=19): Sieben Gruppen \(t=0,\ldots,6\). Jede Gruppe hat zwei Koordinaten mit \(v=(1,0),(0,1)\), die ersten fünf zusätzlich \(v=(1,1)\). Setze auf Koordinate \((t,v)\)

\[
 a(x_j)_{t,v}=t^j,\qquad b(y_{i,k})_{t,v}=v_i t^k,\qquad j,k=0,1,2,
\]

**hergeleitet.** wobei \(t^0=1\), und \(\mathcal K=P=AB\). Der Rang von \(P\) ist 10 (zwei unabhängige Auswertungsräume von Polynomen vom Grad höchstens 4), derjenige von \(AP\) ist 14 (Grad höchstens 6). (SN) gilt auch über Erweiterungen: Ein nichtnull Polynom vom Grad höchstens 2 hat höchstens zwei Nullstellen unter den sieben Punkten; auf den übrigen mindestens fünf Punkten müssten beide Polynome von \(b(\eta)\) verschwinden, also wären sie null. Der Kern \(D\) besteht aus zwei konstanten Polynomen, denn Multiplikation mit \(t^2\) muss im Gradbereich bis 2 bleiben (die Auswertung von Grad bis 4 ist injektiv). Daher \(s=2\), \(D_1=0\). (AS) für nichtnull Kerne wird hier nur in der Stufe der linearen Produkte benötigt und folgt aus (SN); die höheren Stufen sind leer. Der Kandidat hat \(e=1,h=4,l=4,\sigma_R=5,\lambda=0,\Delta=\eta_1=\eta_2=0\) als reine Dimensionszahlen. Er gehört zum zweiten Tabellenprofil bei r=19.

**hergeleitet.** Gale-Kandidat (r=20): Sechs Gruppen mit je zwei Grundkoordinaten \(v=(1,0),(0,1)\); fünf Gruppen zusätzlich \((1,1)\), drei Gruppen zusätzlich \((1,2)\). Wähle die unten im Code feste 3×6-Matrix \(A_0\) und die Gale-duale Matrix \(Y_0\), deren Zeilen eine Basis von \(\ker A_0\) sind. Normiere die ersten Komponenten der Spalten \(a_g\) auf 1 und skaliere die Spalten \(y_g\) invers, sodass \(\sum_g a_g\otimes y_g=0\) erhalten bleibt. Auf \((g,v)\) setze \(a(x)_{g,v}=a_g(x)\) und \(b(y_1,y_2)_{g,v}=v_1y_g(y_1)+v_2y_g(y_2)\). \(\mathcal K\) sei \(P\) plus der Vektor, der auf den drei zusätzlichen \((1,2)\)-Koordinaten 1 und sonst 0 ist. Die Rechnung prüft, dass jede Dreierauswahl der Spalten von \(A_0\) und \(Y_0\) unabhängig ist (auch nach Normierung). Daher gilt (SN): Ein nichtnull \(x\) vernichtet höchstens zwei Gruppen, und auf den anderen mindestens vier müssten beide \(y_i\) von den jeweiligen \(y_g\) vernichtet werden. Die Rechnung liefert \(h=6\), also \(D=0\) und (AS) ist leer. Weiter \(e=2,l=4,\sigma_R=5,\lambda=1,\Delta=\eta_1=\eta_2=0\). Das ist das vorletzte Tabellenprofil.

**offen.** Ob die volle (N)-Inklusion für diese Kandidaten bezüglich irgendeiner Ausgabeidentifikation gelten könnte, wird nicht behauptet. Die Zahl \(\Delta=0\) allein belegt (N) nicht. Die nachstehende Probe scheitert bereits früher, an (E2)/(E3).

### 3.3. Vollständiger linearer Kompatibilitätstest für die festgelegten Kandidaten

**hergeleitet.** Sei \(W_0\) irgendeine volle Quotientenmatrix mit \(\ker W_0=\mathcal K\). Die gesuchte \(C=\dot b\) ist eine \(r\times m\)-Matrix, und \(c_{ij}=a^i(x_j)\in F^r\) sind sechs freie Vektoren. Die notwendigen Gleichungen

\[
 W_0\operatorname{diag}(B_{i',k})c_{ij}
 =\delta_{ii'} W_0\operatorname{diag}(A_j)C_k
\tag{L}
\]

**hergeleitet.** sind homogen linear in sämtlichen Unbekannten. Setze \(Q(C)=[W_0\operatorname{diag}(A_j)C_k]_{j,k}\) (Spalten nach \((j,k)\)). Gibt es eine Lösung mit \(\operatorname{rk}Q(C)=3m\), so macht \(W=Q(C)^{-1}W_0\) die Gleichungen (E2), (E3) exakt richtig; (E1) ist schon durch \(P\subseteq\mathcal K\) erfüllt. Umgekehrt muss jede Wahl von \(W\) mit diesem Kern und (E2), (E3) aus einer solchen Lösung stammen, da sich \(W\) und \(W_0\) nur um eine invertierbare Ausgabematrix unterscheiden. Der Test lässt also keine Freiheit der noch fehlenden Formen oder von \(W\) mit festem Kern aus.

**hergeleitet (Rechnung).** Wir berechnen eine Basis \(z_d\) des gesamten Lösungsraums von (L) über \(\mathbb F_{101}\). Jede Zeile von \(Q(C)\) liegt dann im Zeilenraum der vertikal gestapelten Matrizen \(Q(C_d)\). Dessen Rang ist eine obere Schranke für den Rang jeder möglichen Ausgabematrix. Die unten ausgegebene Zahl 5 bzw. 0 ist damit eine exakte universelle Schranke innerhalb des jeweiligen festgelegten Kandidaten, keine Stichprobe. In beiden Fällen wäre Rang 9 nötig. Insbesondere gibt es in diesen beiden Familien mit den angegebenen festen Daten keine Komplettierung zu (E1)–(E3).

**hergeleitet (Code, Python 3 + NumPy).** Vollständiger Code der kleinen Gegenprobe; die Gauß-Elimination arbeitet modulo 101. Die Zwischenprodukte der kleinen ganzzahligen Matrizen bleiben im int64-Bereich. Kein Zufall, keine externe Verfahrenssuche.

```python
import numpy as np
from itertools import combinations
p=101

def rref(A):
    A=np.array(A,dtype=np.int64)%p; i=0; piv=[]
    for j in range(A.shape[1]):
        z=np.flatnonzero(A[i:,j]);
        if not len(z): continue
        k=i+z[0]; A[[i,k]]=A[[k,i]]
        A[i]=A[i]*pow(int(A[i,j]),-1,p)%p
        v=A[:,j].copy(); v[i]=0
        A=(A-v[:,None]*A[i])%p; piv.append(j); i+=1
        if i==A.shape[0]: break
    return A,piv

def ns(A):
    R,piv=rref(A); f=[j for j in range(R.shape[1]) if j not in piv]
    N=np.zeros((R.shape[1],len(f)),dtype=np.int64)
    N[f,range(len(f))]=1; N[piv,:]=-R[:len(piv),f]%p
    return N

def rank(A): return len(rref(A)[1])

def check(name,A,B,extra):
    m=B.shape[1]//2; r=len(A)
    P=np.column_stack([A[:,j,None]*B for j in range(3)])%p
    K=np.column_stack([P,extra]); W=ns(K.T).T
    WB=ns(B.T).T
    h=rank(np.vstack([WB@(A[:,j,None]*B)%p for j in (1,2)]))
    AP=rank(np.column_stack([A[:,j,None]*P for j in range(3)]))
    AK=rank(np.column_stack([A[:,j,None]*K for j in range(3)]))
    # Row defect from both component projections of ker M.
    L=ns(P); Z=L.reshape(3,2,m,-1)
    sig=3*m-rank(np.column_stack([Z[:,i,:,:].reshape(3*m,-1) for i in range(2)]))
    l=rank(P)-2*m; e=r-6*m; lam=rank(K)-rank(P)
    eta1=2*m+3*l-h-AP; eta2=3*lam-(AK-AP)
    print(name, 'r,e,l,h,s,sigma,lambda,AP,AK,Delta,eta1,eta2=',
          (r,e,l,h,2*m-h,sig,lam,AP,AK,sig-r+AK,eta1,eta2))
    # Unknown C and c_i(x_j), columnwise. Require E2 relative to E3.
    eq=[]; n=r*m+6*r
    for i in range(2):
        for j in range(3):
            for k in range(2*m):
                R=np.zeros((W.shape[0],n),dtype=np.int64)
                R[:,r*m+(i*3+j)*r:r*m+(i*3+j+1)*r]=W*B[:,k]
                if k//m==i:
                    R[:,(k%m)*r:(k%m+1)*r]=-W*A[:,j]
                eq.extend(R)
    N=ns(np.array(eq)); Qs=[]
    for z in N.T:
        C=z[:r*m].reshape(m,r).T
        Qs.append(np.column_stack([W@(A[:,j,None]*C) for j in range(3)])%p)
    print('  W rank, solution dim, C dim, stacked row rank, stacked column rank=',
          (rank(W),N.shape[1],rank(N[:r*m]),rank(np.vstack(Qs)),rank(np.hstack(Qs))))

pairs=[(t,v) for t in range(7) for v in [(1,0),(0,1)]+([(1,1)] if t<5 else [])]
A=np.array([[pow(t,j,p) for j in range(3)] for t,v in pairs])
B=np.array([[v[i]*pow(t,k,p) for i in range(2) for k in range(3)] for t,v in pairs])
check('Hankel',A,B,np.zeros((len(A),0),dtype=np.int64))
AA=np.array([[9,77,65,44,44,86],[9,70,21,10,53,98],[74,77,72,79,52,13]])
# Fixed matrix; Y is a Gale dual, then normalize a_0 to 1.
YY=ns(AA).T; YY=YY*AA[0,:]%p
AA=AA*np.array([pow(int(x),-1,p) for x in AA[0,:]])%p
print('Gale: every triple independent (A,Y)=',tuple(all(rank(M[:,c])==3 for c in combinations(range(6),3)) for M in (AA,YY)))
pairs=[]; extra=[]
for g in range(6):
    vs=[(1,0),(0,1)]+([(1,1)] if g<5 else [])+([(1,2)] if g<3 else [])
    for idx,v in enumerate(vs):
        pairs.append((g,v)); extra.append(1 if g<3 and idx==3 else 0)
A=np.array([AA[:,g] for g,v in pairs])
B=np.array([[v[i]*YY[k,g] for i in range(2) for k in range(3)] for g,v in pairs])
check('Gale',A,B,np.array(extra)[:,None])
```

**hergeleitet (unveränderte Rohausgabe).**

```text
Hankel r,e,l,h,s,sigma,lambda,AP,AK,Delta,eta1,eta2= (19, 1, 4, 4, 2, 5, 0, 14, 14, 0, 0, 0)
  W rank, solution dim, C dim, stacked row rank, stacked column rank= (9, 37, 19, 5, 5)
Gale: every triple independent (A,Y)= (True, True)
Gale r,e,l,h,s,sigma,lambda,AP,AK,Delta,eta1,eta2= (20, 2, 4, 6, 0, 5, 1, 12, 15, 0, 0, 0)
  W rank, solution dim, C dim, stacked row rank, stacked column rank= (9, 36, 18, 0, 0)
```

**offen.** Ansatz II endet hier. Die Pappus-Erweiterung ohne Produktteilung ist ausgeschlossen, die beiden kleinen Modelle sind nicht komplettierbar. Weder wurden alle A,B,𝒦 des Profils r=19 klassifiziert noch sämtliche Profile r=20 getestet. Der Computertest gilt über F_101 (und, bei denselben Daten, dessen Erweiterungen); er ist keine körperübergreifende Unmöglichkeitsaussage für die Modellfamilien mit veränderlichen Daten.

## 4. Gegenlesepunkte und Grenzen

**hergeleitet (Prüfbitte).** Prüfen lassen:

1. Fortbestand von (SN) unter Körpererweiterung mittels Koordinatenpartition und Surjektivität der Auswertung von R.
2. (Z0), Anwendung des projektiven Dimensionssatzes in (Z), und insbesondere die Folgerung l≥4 bei einer Verletzung von (H).
3. Zerfall des gemeinsamen Kerns bei R=S⊗T* und damit die Paritätsfilterung; Vollständigkeit der Tabelle bezüglich der angegebenen notwendigen Tests.
4. Charakteristikfreier Ausschluss e=0 über D_1=D und gemeinsame Eigenvektoren der eingeschränkten Diagonaloperatoren.
5. Disjunkte Pappus-Zeilenergänzung: Injektivität des alten b und Normierung auf allen neuen Koordinaten.
6. Den Kompatibilitätstest (L), insbesondere die freie Ausgabeidentifikation Q(C), sowie die exakten Rangberechnungen und die Unterscheidung zwischen numerischer Δ=0-Bedingung und der vollen (N)-Inklusion.

**offen.** Kein Beweis von (H), kein Gegenmodell zum gesamten Axiomensystem, kein neuer allgemeiner Rangsatz. Der verwertbare Zwischenstand ist die neue Zeilenraumbedingung mit dem Ausschluss m≤2 und l≤3 sowie die präzise Lokalisierung der ersten übrigen Modellprofile. Keine Prüfung im Sinne der Projektstufen.

**hergeleitet (Arbeitsumfang).** Zwei Ansätze: (I) notwendige Bedingungen aus Zeilenraum/SN und Bilanz; (II) Modellversuch einschließlich disjunkter Pappus-Hebung und zwei kleinen, festgelegten Auswertungsproben. Kein Lean, keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung. Nur der vorliegende lokale Markdown-Bericht wurde erzeugt.
