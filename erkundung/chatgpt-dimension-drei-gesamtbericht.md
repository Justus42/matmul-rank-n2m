Außerhalb der Stufen, ungeprüft, kein Status.

# Gesamtbericht: ⟨3,3,m⟩ — Zeilenraum, Stabilität und endliche Körper

**hergeleitet (Ergebnis zuerst).** Der ursprüngliche Auftrag zu (H) bleibt allgemein offen. Die Fortsetzungen dieses Chatfensters liefern jedoch einen unbedingten Satz über jedem festen endlichen Körper: mit L_q=q+1+(q³−1)(q³−q)/(q−1) gilt R_Fq(⟨3,3,m⟩) ≥ ⌈(6+3/(8L_q−11))m⌉, insbesondere über F₂ die Steigung 6+3/349≈6.008596 (Teil III.3). Dazu kommt eine bedingte körperuniforme Steigung 6+7/183≈6.038251 bei Δ=0 (Teil II), eine Stabilitätsschranke c≤(b+1)Δ für b bewegliche linke Auswertungsklassen (Teil III.1) und ein neues Pol-/Gradkriterium für den offenen allgemeinen Fall (Teil III.2). Der höhere Abschluss wird zusätzlich charakteristikfrei hergeleitet (Teil III.4).

**offen.** Alle neuen Sätze sind unbegutachtet, die Neuheit in der Literatur ist nicht geprüft. Keine unbedingte körperuniforme Steigung über 6. Der ursprüngliche Modellversuch ist kein Gegenbeispiel. Die erste Hälfte des Berichts enthält die ursprüngliche vollständige Datei einschließlich ihrer Rohrechnungen; anschließend folgen die beiden im Chat separat beauftragten Fortsetzungen. Die Gegenleseprioritäten stehen am Ende.

# Teil I — Ursprünglicher Auftrag (unveränderter Berichtstext)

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


# Teil II — Mehrpunktschnitt und bedingte Steigung

**hergeleitet (dieses Chatfenster, nicht gegengelesen).** Dieser Teil dokumentiert den zweiten Arbeitsgang nach dem ursprünglichen Auftrag. Ab hier werden echte Zerlegungen (die generische Familie aus Fables §2.1), nicht bloß ein isoliertes Punktschnittmodell, vorausgesetzt. Alle Dimensionen sind über dem generischen Funktionenkörper F zu verstehen. Bei Bedarf werden die Konstanten zunächst zu einem unendlichen Körper erweitert; die Ränge der Ausgangszerlegung und die generischen Dimensionen bleiben dabei unverändert. Wir verwenden t=2m+l−2σ_R und υ=Δ+η₁+η₂. Die Buchführung ergibt

\[
 t=l-2h+4e-2\upsilon,\qquad t+2\upsilon\le4e,\qquad l\le m+e. \tag{II.1}
\]

## II.1. Duale Normierung; Konstanz bei Δ=0

**hergeleitet.** Schreibe H₀=im Wᵀ (dieses H₀ ist nicht die Koszul-Abbildung H). H₀ ist die Skalenerweiterung eines festen Unterraums des Koordinatenraums. Sei a_x=a(x), u=a(x₀), q_x=a_x/u und

\[
 S_H=W^T(S),\qquad
 L=\{f\in H_0:q_x f\in H_0\ \forall x\in X\}.
\]

Hier und im Folgenden bezeichnet L einen **dualen** Raum, nicht Fables gemeinsame Rückkehr D in U. Multiplikation ist koordinatenweise. Die Äquivalenz L=u(A𝒦)^⊥ folgt direkt aus q_x f=a_x(f/u), aus H₀=𝒦^⊥ und q_{x₀}=1. Nach der vollen Inklusion (N) gilt

\[
 L\subseteq S_H,\qquad q_xL\subseteq S_H,\qquad
 d:=\dim L=\sigma_R-\Delta. \tag{II.2}
\]

**hergeleitet (Lemma A).** Bei Δ=0 gilt L=S_H, also ist S_H unter sämtlichen q_x invariant. Zerlege die Koordinaten nach identischen generischen normierten Auswertungsformen q_x(j) (für alle x). Sei I_g eine Klasse und H_g=H₀∩F^{I_g}. Alle diese Klassen und Räume sind konstant definiert. Über unendlichen Konstanten lässt sich ein einziges konstantes x wählen, dessen q_x die verschiedenen Klassen trennt: Die verbotenen x liegen in endlich vielen echten linearen Unterräumen. Polynomiale Interpolation in diesem Diagonaloperator liefert die Projektionen auf die Klassen. Daher S_H=⊕_g(S_H∩F^{I_g}). Umgekehrt liegt H_g in L, da alle q_x auf I_g skalar wirken. Somit

\[
 S_H=\bigoplus_g H_g\quad (\Delta=0). \tag{A}
\]

Insbesondere ist S konstant, d. h. die Skalenerweiterung eines festen Unterraums des dualen Ausgaberaums. Keine Ableitung, keine Charakteristikannahme.

**hergeleitet.** Für φ mit Wᵀφ∈H_g liefert (E3), indem man die Summanden auf I_g beschränkt,

\[
 \phi(x\otimes y)=q_g(p,x)\phi(x_0\otimes y).
\]

Damit besteht Wᵀ⁻¹(H_g) aus Rang-eins-Ausgabeformen mit gemeinsamer linker Richtung (sowie 0). Ist H_g≠0, so ist q_g(p,x) für alle konstanten x unabhängig von p: Man kann φ und y konstant mit φ(x₀⊗y)≠0 wählen. Die linke Matrix der Produkte dieser Klasse hat dann Rang eins. Diese letzte Folgerung wird in Teil III wichtig.

## II.2. Lemma B: vier Punktschnitte

**hergeleitet.** Sei S₀⊂S ein fester, vom Schnitt unabhängiger Unterraum, c=σ_R−dim S₀. Dann

\[
 \boxed{3m-\dim S_0\le8(t+2c)+\lfloor m/3\rfloor.} \tag{B}
\]

**hergeleitet (Beweis, Schritt 1).** Der innere Raum V hat Dimension 3. Die ursprünglichen Faktoren geben lineare Abbildungen L_j:V*→X*, B_j:V→Y*. Die Zeilen des Schnitts p sind L_j(p)⊗B_j|_{p^⊥}. Im Quotienten Q=(X*⊗Y*)/S₀ haben diese Zeilen (mit dem verbleibenden T*-Faktor) generischen Rang t₀=2m+l−2dim S₀=t+2c. Der Rang kann an Spezialpunkten nicht steigen: auf jedem affinen Chart der projektiven Ebene die Minoren des mit lokalen Basen geschriebenen projizierten Zeilenraums betrachten. Diese Aussage erfordert nicht, dass die ursprüngliche Normierung u an Spezialpunkten zulässig bleibt. Für festes p erzeugen die Bilder aller L_j(p)⊗B_j(v), v∈p^⊥, somit einen Teilraum von Q der Dimension ≤2t₀, indem man in zwei Basisrichtungen v auswertet.

**hergeleitet (Schritt 2).** Vier Schnitte p₁=e₁*, p₂=e₂*, p₃=e₃*, p₄=e₁*+e₂*+e₃* genügen zur Erzeugung des spurfreien Unterraums von V*⊗V durch die dortigen p_i⊗v mit p_i v=0. Die ersten drei geben die sechs Nebendiagonalrichtungen; beim vierten ist v₁+v₂+v₃=0, was modulo den sechs Richtungen genau die zweidimensionale spurfreie Diagonale erzeugt. Das gilt auch in Charakteristik 2 und 3. Da die Abbildung p⊗v↦L_j(p)⊗B_j(v) für jedes j linear ist, wird der Raum Q₀⊂Q aller Bilder für pv=0 bereits aus diesen vier Schnitten erzeugt. Folglich dim Q₀≤8t₀.

**hergeleitet (Schritt 3).** In Q'=Q/Q₀ faktorisiert für jedes j die Abbildung durch die Spur: Es gibt z_j∈Q' mit

\[
 [L_j(p)\otimes B_j(v)]_{Q'}=(pv)z_j.
\]

Für ein beliebiges Paar mit pv=1 liefert die dualisierte Zerlegungsgleichung \(\phi=\sum_j\phi(C_j)L_j(p)\otimes B_j(v)\) für jede Ausgabeform φ. Also erzeugen die z_j ganz Q'.

**hergeleitet (Schritt 4).** Für z_j≠0 sind L_j und B_j injektiv, denn zu einem nichtnull Element ihres Kerns kann ein Gegenargument der Paarung mit pv=1 gewählt werden. L_j ist ein Isomorphismus auf X*, Y_j=im B_j hat Dimension 3. Die Quotientenabbildung auf X*⊗Y_j ist daher die nichtausgeartete Paarung (nach den beiden Isomorphismen) mal z_j. Wähle eine Basis z_{j₁},…,z_{j_k} von Q'. Aus einer Relation Σ_i y_i=0, y_i∈Y_{j_i}, folgt bei Paarung mit beliebigem x* die Relation Σ_i ⟨L_{j_i}^{−1}x*,B_{j_i}^{−1}y_i⟩ z_{j_i}=0. Unabhängigkeit der z und Nichtausgeartetheit liefern y_i=0 für jedes i. Damit 3k≤m und dim Q'≤⌊m/3⌋. Addition mit dim Q₀ beweist (B).

## II.3. Bedingter Steigungssatz und Minimalprofile

**hergeleitet.** Aus (B) mit σ_R=m+(l−t)/2 und dim S₀=σ_R−c folgt

\[
 10m\le3l+45t+90c.
\]

Einsetzen von (II.1) ergibt die zentrale Ungleichung

\[
 \boxed{183e\ge7m+90(\upsilon-c).} \tag{M}
\]

Bei Δ=0 können wir nach (A) c=0 wählen. Somit gilt für jede echte Zerlegung mit Δ=0

\[
 r\ge\left(6+\frac7{183}\right)m\approx6.038251366m. \tag{S0}
\]

**hergeleitet.** Falls zusätzlich t=0, liefert (B) sogar σ_R≥3m−⌊m/3⌋. Wegen l=2σ_R−2m≤m+e folgt e≥3m−2⌊m/3⌋≥7m/3, also insbesondere (H), da h≤2m. Das schließt das zweite Minimalprofil m=3,r=19 (l=4,h=4,s=2,σ_R=5,t=0,υ=0) für eine echte generische Zerlegung aus. Das erste Profil (l=4,h=3,s=3,σ_R=4,t=2,υ=0) ist mit diesen Tests nicht ausgeschlossen. Der Ausschluss des zweiten Profils benutzt die generische Familie und ist kein Ausschluss des isolierten Modellaxiomensystems aus Teil I.

**hergeleitet.** Bezeichne N_hi die Anzahl der einzelnen Produktkoordinaten, deren linke Matrix Rang ≥2 besitzt. Wähle konstante Basis x₀,x₁,x₂ nach Erweiterung der Konstanten. Auf den übrigen Koordinaten sind die q_x konstant. Der Teil von L, der auf den Rang-eins-Koordinaten getragen ist, hat Dimension ≥d−N_hi und ist konstant definiert (H₀ konstant, die Bedingung q_xf∈H₀ auf diesem Träger konstant). Er liegt in S_H. Also kann in (M) c≤Δ+N_hi gewählt werden. Es folgt

\[
 183e+90N_{\rm hi}\ge7m. \tag{S1}
\]

Insbesondere gilt (S0) auch ohne Δ=0, falls alle linken Matrizen Rang eins haben. Ferner würde jede gleichmäßige Schranke c≤CΔ (C≥1) aus (M) und Δ≤υ≤2e die unbedingte Steigung 6+7/(183+180(C−1)) liefern. Dies war das Angriffsziel von Teil III.

# Teil III — Stabilität bei Δ>0, Pole und ein unbedingter Satz über endlichen Körpern

**hergeleitet (dieses Chatfenster, nicht gegengelesen).** Die vollständige Stabilitätsfrage c≤CΔ mit universellem C bleibt offen. Es gibt jedoch eine quantitative Schranke in Abhängigkeit von der Anzahl beweglicher linker Auswertungsrichtungen, ein neues Pol-/Gradkriterium und eine unabhängige, charakteristikfreie Produktschranke über jedem festen endlichen Körper. Die letztere ist unbedingt (kein Δ=0, keine freie Rückkehr, kein (H)).

## III.1. Spektralfilter: eine Schranke mit der Anzahl der beweglichen Klassen

**hergeleitet (Notation).** Wie in II.1 seien H₀,S_H,L festgelegt. Eine Klasse ist eine Klasse identischer q_x(j) für sämtliche x. Bei einer Rang-eins-Matrix ist die linke Auswertungsrichtung konstant in p. Eine Klasse, die eine Matrix vom Rang ≥2 enthält, besteht ausschließlich aus zueinander proportionalen linken Matrizen vom Rang ≥2. Bezeichne die Anzahl solcher verschiedenen Klassen mit b (nicht zu verwechseln mit der Abbildung b:U→F^r). Ein Beweis der Proportionalitätsaussage: Für zwei lineare Abbildungen L_j,L_k mit L_j vom Rang ≥2 und mit stets kollinearen L_j(p),L_k(p) wähle p₁,p₂ mit unabhängigen L_j-Bildern. Die Auswertung an p₁+p₂ erzwingt gleiche Proportionalitätsfaktoren. Jedes p mit L_j(p)≠0 kann mit einem unabhängigen der beiden Bilder verglichen werden; für p im Kern vergleiche p+p₁ und p+p₂. Dann L_k=cL_j. Somit ist eine Rang-≥2-Klasse beweglich und enthält keine Rang-eins-Koordinate. Nach (E3) und dem Argument in II.1 gilt H_g=0 für jede bewegliche Klasse, auch wenn Δ>0.

**hergeleitet (einparametrige Rückkehr auf dem dualen Raum).** Wähle einen konstanten x, so dass q=q_x die verschiedenen Klassen trennt. Definiere L_k=⋂_{i=0}^k q^{−i}L, L₀=L. Weil qL⊂S_H und L⊂S_H mit Kodimension Δ, ist dim L−dim L₁≤Δ. Für k≥1 gilt qL_k⊂L_{k−1}; die lineare Abbildung L_k→L_{k−1}/L_k, f↦[qf], hat Kern L_{k+1}. Daher sind die aufeinanderfolgenden Dimensionsverluste nicht zunehmend. Insbesondere

\[
 \dim L_k\ge d-k\Delta. \tag{F1}
\]

**hergeleitet (Filter).** Sei λ_g=q(j) auf Klasse g. Setze P(T)=∏_{g\,\mathrm{beweglich}}(T−λ_g), ein Polynom vom Grad b über F. Für f∈L_b ist P(q)f∈L und auf den Rang-eins-Koordinaten getragen. Die Abbildung P(q)|_{L_b} ist injektiv: Ein Kernelement ist wegen der unterschiedlichen λ_g auf den beweglichen Klassen getragen. Für jede dieser b Klassen isoliert die Lagrange-Interpolation unter diesen b Werten ihren Anteil mittels eines Polynoms vom Grad ≤b−1. Dieser Anteil liegt in H₀, da q^i f∈L⊂H₀ für i≤b. Aber H_g=0 auf jeder beweglichen Klasse; also f=0. Für b=0 ist der Filter die Identität und der Schluss trivial.

**hergeleitet (Stabilitätslemma C).** Sei L_lo=L∩F^{I_lo}, wobei I_lo die Rang-eins-Koordinaten sind. Dieser Unterraum ist konstant definiert, wie in II.3. Aus dem Filter und (F1) folgt dim L_lo≥d−bΔ. Wähle S₀=(Wᵀ)⁻¹(L_lo). Dann

\[
 \boxed{c=\sigma_R-\dim L_{\rm lo}\le(b+1)\Delta.} \tag{C}
\]

Mit der Koordinatenzählung aus II.3 sogar c≤Δ+min(N_hi,bΔ). Einsetzen in (M) liefert

\[
 \boxed{183e+90\min(N_{\rm hi},b\Delta)\ge7m,}\qquad
 \boxed{r\ge\left(6+\frac7{183+180b}\right)m.} \tag{S2}
\]

Die zweite Aussage gilt für Zerlegungen mit höchstens b beweglichen Klassen. Sie ist unabhängig von der Anzahl Rang-eins-Klassen und von der Multiplizität der beweglichen Klassen. Bei b=0 bzw. Δ=0 erhält man den Satz aus Teil II zurück. Für b=1 reicht c≤2Δ. Für allgemeine K und wachsendes m ist b aber nicht a priori beschränkt.

**offen.** Der Filter darf nicht einfach durch ein Polynom konstanten Grades ersetzt werden. Die lokale Dimension Δ kontrolliert die Zahl der Schritte, nicht die Zahl der verschiedenen Eigenwerte. Das ist der erste genaue Engpass des Stabilitätsangriffs. Als bloße Diagonalraumwarnung (kein Matrixmultiplikationsmodell): In einem Auswertungscode von Polynomen vom Grad ≤d auf mehr als d+1 verschiedenen Punkten vergrößert Multiplikation mit der Auswertungsvariablen den Raum nur um 1, während kein einzelner Koordinateneigenvektor im Code liegt. Lange Ketten mit Defekt 1 sind also algebraisch möglich. Dies widerlegt weder (C) noch die vermutete Konstanzschranke für echte Zerlegungen; es zeigt nur, warum ein Argument über die Anzahl der Kettenschritte allein nicht genügt.

## III.2. Pol-/Gradkriterium auf einer generischen inneren Geraden

**hergeleitet.** Beschränke p auf eine generische projektive Gerade mit affinem Parameter z. Die Parameter der Geraden und die Wahl einer konstanten Basis x₀,x₁,x₂ dürfen unabhängige Konstanten sein. Wir wählen sie so, dass für einen klassenunterscheidenden q=q_{x₁} die beweglichen Klassen verschiedene einfache endliche Pole haben, an denen keine andere Klasse einen Pol hat. Dies ist möglich: Für zwei nichtproportionale Matrizen mit mindestens einer vom Rang ≥2 sind die linearen Nenner p↦L_j(p)(x₀) und p↦L_k(p)(x₀) für generisches x₀ nicht proportional (dieselbe Kollinearitätsaussage wie in III.1, auf die transponierten Abbildungen angewandt). Für jede bewegliche Klasse vermeidet generisches x₁ einen gemeinsamen Nullpunkt von Zähler und Nenner auf der Geraden. Man kann die Gerade und den affinen Parameter ferner so wählen, dass sämtliche beweglichen Nenner Grad 1 haben. Rang-eins-Quotienten sind ohnehin konstant. Alle Behauptungen werden hier über der entsprechend erweiterten Konstantenkörperbasis verstanden; die generischen Dimensionen d,σ_R,Δ ändern sich nicht.

**hergeleitet (Pollemma).** Ist f(z) ein H₀-wertiger Polynomvektor und q(z)^k f(z)∈H₀⊗K(z), so hat f_j(z) für jede Koordinate j einer beweglichen Klasse an deren Pol eine Nullstelle mindestens der Ordnung k. Beweis: Jeder Koeffizient des Hauptteils der Laurententwicklung von q^k f an diesem Pol liegt in H₀ (H₀ konstant) und ist auf der betreffenden Klasse getragen (keine anderen Pole dort). Weil H_g=0, verschwinden alle diese Koeffizienten. Der Pol von q ist einfach, also muss f_j die behauptete Nullstellenordnung haben. Insbesondere ist für deg f<k jeder solche f auf den Rang-eins-Koordinaten getragen. Dies ist eine Charakteristik-freie Aussage über rationale Funktionen, keine Ableitungsrechnung.

**hergeleitet (polynomielle Räume).** Setze für einen Gradgrenzwert a≥0

\[
 \begin{aligned}
 \mathscr S_a&=\{f\in H_0[z]_{\le a}: f(z)\in S_H(z)\},\\
 \mathscr L_a&=\{f\in H_0[z]_{\le a}: f(z)\in L(z)\},\\
 \delta_a&=\dim_{\rm Konst}\mathscr S_a-\dim_{\rm Konst}\mathscr L_a.
 \end{aligned}
\]

Die Zugehörigkeiten auf der rechten Seite sind über dem Funktionenkörper gemeint. Der Polschluss mit k=1 und (II.2) zeigt q\mathscr L_a⊂\mathscr S_a: qf hat keinen endlichen Pol und bei z=∞ keinen höheren Grad (q ist dort beschränkt). Dasselbe Kettenargument wie in (F1), nun über dem Konstantenkörper, liefert einen Raum von Dimension ≥dim \mathscr L_a−(a+1)δ_a, dessen Vektoren nach a+1 Multiplikationen mit q noch in \mathscr L_a liegen. Nach dem Pollemma ist dieser Raum auf I_lo getragen. Weil L_lo konstant ist, hat der Rang-eins-Teil von \mathscr L_a exakt Dimension (a+1)dim L_lo. Somit

\[
 \dim\mathscr L_a-(a+1)\dim L_{\rm lo}\le(a+1)\delta_a. \tag{P1}
\]

**hergeleitet (Gradzählung).** Für a≥1 hat \mathscr L_a die untere Schranke d(a+1)−r. Denn \(\widetilde L(z)=\{w:a_x(z)w\in H_0\ \forall x\}=u(z)^{-1}L(z)\) ist der Kern eines linearen Matrixbüschels mit r Spalten, generischem Rang r−d. Man braucht nur r−d rational unabhängige Zeilen des Büschels (die übrigen folgen über dem Funktionenkörper). Für w vom Grad ≤a−1 gibt es ra skalare Unbekannte und höchstens (r−d)(a+1) skalare Koeffizientengleichungen. Multiplikation mit u(z) injiziert die polynomialen Lösungen in \mathscr L_a. Also dim \mathscr L_a≥ra−(r−d)(a+1)=d(a+1)−r. Zusammen mit (P1) ergibt dies für denselben festen S₀=(Wᵀ)⁻¹(L_lo)

\[
 \boxed{c\le\Delta+\delta_a+\frac r{a+1}\qquad(a\ge1).} \tag{P2}
\]

**hergeleitet (neue Hauptaufgabe).** Mit (M) und Δ≤υ folgt

\[
 \boxed{183e+90\delta_a+\frac{90r}{a+1}\ge7m.} \tag{P3}
\]

Beispielsweise mit a=200 und r=6m+e erhält man die notwendige Bedingung

\[
 90\delta_{200}\ge (7-540/201)m-(183+90/201)e.
\]

Für eine hypothetische Folge e=o(m) muss somit liminf δ₂₀₀/m≥(7−540/201)/90≈0.04793 gelten, obwohl Δ≤2e=o(m). Die normale generische Kodimension ist dann klein, die polynomielle Kodimension bei festem Grad aber linear groß. Damit ist das Problem weiter lokalisiert: Es genügte z.B., für einen fest gewählten a mit a+1>540/7 (etwa a=200), aus der ursprünglichen Zerlegung δ_a≤C_a e mit einem von m und K unabhängigen C_a herzuleiten. Dann ergäbe (P3) unmittelbar eine unbedingte positive Steigung über 6. Das Ziel ist schwächer als c≤CΔ und erfordert keine Kontrolle beliebig vieler Schritte.

**offen (exakte Bruchstelle).** Aus generischer Kodimension Δ allein folgt keine Schranke für δ_a: Die rationalen Zeilen können große Nennergrade bzw. hohe minimale Indizes haben. Eine direkte Linearisierung der q_x-Bedingungen durch Hilfsvariablen g_i∈H₀, a₀g_i=a_i f, erzeugt beim Koeffizientenvergleich einen additiven Randverlust von bis zu 2dim H₀=6m; damit geht der positive Term in (P3) verloren. Ohne weitere Struktur aus E2/E3 oder dem globalen Zeilenraum wurde keine bessere Kontrolle gefunden. Insbesondere behaupte ich weder δ_a=O(e) noch die allgemeine c≤CΔ-Schranke. Die Gradrechnung/P2 liefert einen konkreten Gegenlese- und späteren Forschungsauftrag, nicht die Lösung dieser Brücke.

## III.3. Unbedingter Satz über jedem festen endlichen Körper

**hergeleitet (unabhängiger Seitengewinn).** Die ursprüngliche Rückkehr D⊂U, D₁⊂D genügt hier; kein Teil von II, III.1 oder III.2 ist Voraussetzung. Es sei

\[
 g=2h-l\ge0,\qquad C=b(D),\qquad C_1=b(D_1),\qquad B=b(U).
\]

Nach Fable/Opus gilt dim D₁≥s−g. Für jedes nichtnull x ist der Diagonaloperator T_x=diag(q_x) auf B injektiv (SN); T_x C⊂B und T_x C₁⊂C. Außerdem folgt aus (II.1) g≤4e und aus l≤m+e, h=(l+g)/2,

\[
 s=2m-h\ge (3m-e-g)/2\ge(3m-5e)/2. \tag{F2}
\]

**hergeleitet (Produktlemma).** Gibt es L_*≥2 nichtnull Richtungen x^{(1)},…,x^{(L_*)} mit ∏_i T_{x^{(i)}}=0 auf F^r, so

\[
 s\le(L_*-2)g,\qquad (8L_*-11)e\ge3m. \tag{F3}
\]

Beweis: Beginne mit C der Dimension s. Für jede der ersten L_*−2 Multiplikationen beschränke den bisherigen Bildraum (Teilraum von C) auf C₁. Pro Schritt gehen höchstens g Dimensionen verloren. T_x ist auf diesem Raum injektiv und sein Bild bleibt in C. Vor den letzten zwei Schritten existiert also ein über das bisherige Produkt injektiv erreichter Teilraum von C mit Dimension ≥s−(L_*−2)g. Die vorletzte Multiplikation ist auf C injektiv und bringt den Raum in B; die letzte ist auf B injektiv. Da das Gesamtprodukt null ist, muss der überlebende Raum null sein. Das ergibt die erste Ungleichung. Mit (F2), g≤4e ergibt sich 3m≤e+(2L_*−3)g≤(8L_*−11)e. Kein (AS), keine Charakteristikannahme, keine Invertierbarkeit der Operatoren außerhalb B erforderlich.

**hergeleitet (endlicher Körper F_q).** Am generischen Punkt p=(1,z₁,z₂) schreibe die linke Auswertung der j-ten Produktkoordinate als

\[
 a(x)_j=x_1\ell_{j,1}+x_2\ell_{j,2}+x_3\ell_{j,3},
 \quad \ell_{j,i}\in V_q=\operatorname{span}_{\mathbb F_q}(1,z_1,z_2).
\]

V_q hat q³ Elemente. Für jedes nichtnull Paar (A,B)∈V_q² wähle die projektive Richtung x=(B,−A,0) in X (über F=F_q(z₁,z₂)). Die Menge enthält eine Richtung, die jede Produktkoordinate annulliert: Falls (ℓ_{j,1},ℓ_{j,2})≠(0,0), verwende das zugehörige Paar; sonst annulliert jede Richtung der gewählten Koordinatenebene diese Koordinate. Die Normierung u hat am generischen Schnitt keine Nullkoordinate, daher ist ∏ T_x=0 auf F^r. Es ist nicht erforderlich, dass x über F_q konstant ist. (SN) gilt gerade über dem Funktionenkörper, in dem diese Richtungen liegen.

**hergeleitet (genaue Zählung).** Abhängige nichtnull Paare liefern q+1 konstante projektive Richtungen. Es gibt (q³−1)(q³−q) geordnete unabhängige Paare. Zwei solche Paare sind über F proportional genau dann, wenn sie über F_q proportional sind: Homogenisiere zu zwei unabhängigen linearen Formen in P₀,P₁,P₂; die Gleichheit der rationalen Verhältnisse bedeutet Kreuzmultiplikation im Polynomring. Die beiden unabhängigen linearen Formen sind teilerfremd, also unterscheiden sich die Paare nur durch einen gemeinsamen von null verschiedenen konstanten Faktor aus F_q. Somit ist die Anzahl der Richtungen exakt

\[
 L_q=q+1+\frac{(q^3-1)(q^3-q)}{q-1}. \tag{F4}
\]

**hergeleitet (Satz F).** Für jeden endlichen Körper F_q und jedes m≥1 gilt daher

\[
 \boxed{R_{\mathbb F_q}(\langle3,3,m\rangle)\ge
 \left\lceil\left(6+\frac3{8L_q-11}\right)m\right\rceil.} \tag{F}
\]

Insbesondere L₂=45 und

\[
 \boxed{R_{\mathbb F_2}(\langle3,3,m\rangle)\ge
 \left\lceil\frac{2097}{349}m\right\rceil.}
\]

ACHTUNG: Die ausgeschriebene Steigung ist 6+3/349 = 2097/349 ≈6.008595989. Für q=3 ist L₃=316, also 6+3/2517=6+1/839. Die Konstante ist positiv für jeden festen q; sie geht mit q gegen null. (F) ist damit kein körperuniformer Satz über beliebige Körper. Er gilt auch über Erweiterungen, sofern alle linken Matrizen einer betrachteten Zerlegung bereits aus F_q stammen (das ist eine Bedingung an die Zerlegung, nicht an den minimalen Rang über dem Erweiterungskörper). Für beliebige K kann (F3) verwendet werden, sobald eine entsprechend kleine Menge annullierender Richtungen gefunden wird.

**offen (Literatur).** Diese konkrete Schranke ist in diesem Chat hergeleitet, nicht als weltweit neue Schranke verifiziert. Die Literaturprüfung zu ⟨3,3,m⟩ über endlichen Körpern und insbesondere ein Vergleich mit stärkeren bekannten Schranken sind nötig. Die frühere Stapleton-Lesenotiz liefert hier nur die Eingangsungleichung 6m+1, nicht eine unabhängige Neuheitsprüfung. Für q=2 übertrifft (F) diese additive Schranke erst ab m=117. Keine Aussage über die beste bekannte Schranke oder eine Einreichung.

## III.4. Zusatz: höherer Abschluss ohne Charakteristikbeschränkung

**hergeleitet (separates kleines Lemma, nicht für Satz F benötigt).** Der in Fables §2.2 angesprochene Frobenius-Abstieg lässt sich am generischen Punktschnitt wie folgt formulieren. Sei 0≠η∈D_k, k≥0. Für jedes homogene Polynom P in drei formalen Variablen vom Grad j≤k+1 gibt es eine eindeutige Rückkehr ε_j(P)∈U mit b(ε_j(P))=b(η)P(q_{x₀},q_{x₁},q_{x₂}). Denn jede Folge von höchstens k+1 Multiplikationen bleibt in b(U), die ersten k in b(D); Linearität und Injektivität von b geben die eindeutige Rückkehr. Ich zeige, dass kein nichtnull homogenes P vom Grad ≤k+2 auf dem Träger von b(η) an (a(x₀),a(x₁),a(x₂)) identisch null auswertet.

**hergeleitet (Minimalgrad und Ableitung).** Wäre dies falsch, wähle eine solche Relation P von minimalem positivem Grad j≤k+2. Setze ν=b(η)/u^{j−1}. Für die beiden generischen Ableitungen ∂_i verschwindet ν∂_i(P(a)) koordinatenweise, weil P(a) auf dem Träger von b(η) als rationale Funktion null ist. Entwickle die Ableitung in Koeffizientenableitung und die drei formalen partiellen Ableitungen P_c. Die Beiträge aus den Koeffizienten sowie aus a(∂_i x_c) verschwinden nach Anwenden von W: Sie bestehen aus Produkten mit j−1 Rückkehrschritten, gefolgt von einem a-Faktor, also (E1). Die übrigen Terme geben nach (E2)

\[
 0=\sum_{c=0}^2 x_c\otimes\pi_i\epsilon_{j-1}(P_c),\qquad i=1,2.
\]

Da x₀,x₁,x₂ eine Basis und π₁,π₂ gemeinsam injektiv sind, gilt ε_{j−1}(P_c)=0 für alle c. Eine nichtnull formale partielle Ableitung wäre eine Relation kleineren Grades. (Bei j=1 wäre sie ein nichtnull konstantes Polynom, was auf dem nichtleeren Träger unmöglich ist.)

**hergeleitet (Frobenius ohne Ableitungserweiterung).** Sind sämtliche P_c null, so ist in Charakteristik 0 P konstant, Widerspruch. In Charakteristik p>0 hat P die Form Σ_ν c_ν X^{pν}. Die Auswertung auf dem Träger von b(η) ist ein homogenes lineares System für die c_ν mit Matrixeinträgen aus F^p, denn a(x_c)∈F^r. Sein nichttrivialer Kern über F impliziert wegen Ranginvarianz einen nichttrivialen Kern über F^p. Wähle daraus Koeffizienten d_ν^p, d_ν∈F. Die Relation ist die p-te Potenz von Σ_ν d_ν X^ν; in einem Körper folgt das Verschwinden dieser Relation kleineren Grades auf demselben Träger. Das widerspricht wiederum der Minimalität. Keine Erweiterung der Ableitungen auf inseparable Körper ist nötig.

**hergeleitet (Folgerung).** Insbesondere ist der Rückkehrraum vom Grad k+1 eine injektive Kopie von Sym^{k+1}X in U, also

\[
 0\ne\eta\in D_k\ \Longrightarrow\ \binom{k+3}{2}\le2m
\]

in jeder Charakteristik. Das präzisiert Fables (AS) im generischen Punktschnitt. Die stärkere Aussage über Grad k+2 betrifft die Injektivität der Auswertung in F^r, nicht die Rückkehr nach U. Dieser Zusatz ist kein Beweis von (H) und liefert für sich keine lineare Steigung über 6 über unendlichen Körpern.

# Teil IV — Gesamturteil, Abbruch und Gegenlesung

**hergeleitet (Arbeitsstand).** Teil I ist der unveränderte ursprüngliche Bericht (einschließlich Code und unveränderter Rohausgabe). Teil II dokumentiert den Mehrpunktschnitt-Angriff des folgenden Chatturns. Teil III ist der nächste Angriff auf die Stabilitätsfrage. Die vollständige Frage (H), die körperuniforme unbedingte Steigung über 6 und das verbliebene Minimalprofil m=3,r=19 sind offen. Die Resultate S0, S1, S2, P2/P3, F und der Frobenius-Zusatz sind Herleitungen dieses Chatfensters; sie wurden nicht unabhängig gegengelesen. In den Teilen II–III wurde nicht numerisch nach Verfahren gesucht. Die einzigen Rechnungen sind algebraische Dimensionszählungen und das Einsetzen ganzzahliger Werte in Formeln. Das ursprüngliche Lesedatum und der gelesene Commit stehen in Teil I; für die Fortsetzungen wurden keine neuen Repo-Stände verwendet. Kein Lean, keine Änderung des Repos, keine Kontaktaufnahme, keine Einreichung.

**hergeleitet (Gegenlesepriorität).** Zuerst Satz F: (SN) über F_q(z₁,z₂), Charakteristikfreiheit der D₁-Bilanz, die letzten zwei kostenfreien Multiplikationen im Produktlemma, die exakte Anzahl L_q und die Schlussarithmetik. Dies ist die unbedingte, am besten isolierte neue Behauptung. Danach Lemma A (volle N-Inklusion), Lemma B (Spezialisierung auf vier Punkte, Spurquotient, Direktsumme der Y_j) und M. Sodann C (Konstanz der Rang-eins-Träger, Verschwinden der H_g bei beweglichen Klassen, Filterinjektivität). Schließlich P2/P3 (Generizität der Pole, Polynomgrad an ∞, Büschel-Rangzählung) sowie III.4 (beide Ableitungsrichtungen, Koeffizientenableitung und Frobenius-Minimalgrad). Die Gegenlesepunkte aus Teil I gelten weiter.

**offen (nächster möglicher Angriff nach Gegenlesung).** Nicht blind weitere Kleinstmodelle suchen. Der nächste konkrete Brückensatz wäre δ_a≤C_a e für einen festen a≥77 (z.B. 200), oder allgemeiner eine Kontrolle der polynomialen Kodimensionslücke, die P3 eine positive Steigung entnehmen lässt. Das Problem ist die additive lineare Grad-/Randlücke bei der Elimination der normierten Diagonalbedingungen; hier müssen E2/E3 und der globale Zeilenraum zusätzliche Information liefern. Alternative: die Produktschranke F über endlichen Körpern literarisch abgleichen und ihre Konstante verbessern. Eine Prioritätsverlagerung im Gesamtprojekt folgt aus diesem Zwischenstand noch nicht.

**hergeleitet (Empfehlung).** Jetzt Übergabe und Gegenlesung statt eines weiteren ungelesenen Angriffs im selben Fenster. Es liegen ein unbedingter Satz über jedem festen endlichen Körper, eine bedingte körperuniforme Steigung, eine präzisierte Stabilitätsbrücke und ein charakteristikfreier Abschluss vor. Ein Fehler in der zentralen Bilanz oder im Mehrpunktschnitt soll vor weiteren darauf aufbauenden Arbeiten gefunden werden. Die ursprüngliche Abbruchregel des ersten Auftrags bleibt dokumentiert; die späteren Fortsetzungen wurden jeweils ausdrücklich im Chat beauftragt.
