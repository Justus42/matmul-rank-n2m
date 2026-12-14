Außerhalb der Stufen, ungeprüft, kein Status.

# Quadratische Formate: ein Produkt über Yangs Untergrenze für alle n ≥ 5

**[hergeleitet] Hauptaussage (Beweisvorschlag, 14.12.2026).** Für jeden Körper K und jede ganze Zahl n ≥ 5 gilt
\[
 R_K(\langle n,2,n\rangle)\ge n^2+3n-2.
\]
Der 525-Beweis verallgemeinert sich. Die Sternabschätzung erzwingt im Gleichheitsfall von Yangs Untergrenze einen gemeinsamen eindimensionalen Kern; die so erhaltene generische projektive Symmetrie ist durch die polare Rückkehridentität ausgeschlossen. Für n ≥ 6 ergibt sich sogar ein einziges notwendiges Rangprofil. Keine Transposition, Fallklassifikation oder Suche ist für den Widerspruch nötig.

**[übernommen] Lesestand und Quellen.** `Justus42/matmul-rank-n2m`, `main`, beim Abruf fixiert auf [`379ea8caa014ef3976e8191597e6b0434013aaf8`](https://github.com/Justus42/matmul-rank-n2m/commit/379ea8caa014ef3976e8191597e6b0434013aaf8). Gelesen: [`erkundung/n2n/chatgpt-525-gemeinsamer-kern.md`](https://github.com/Justus42/matmul-rank-n2m/blob/379ea8caa014ef3976e8191597e6b0434013aaf8/erkundung/n2n/chatgpt-525-gemeinsamer-kern.md), insbesondere §§2–4 (Blob `087c854807334c079d5fa3781eb82a2b97f2d169`); Jason Yang, [arXiv:2609.14393v3](https://arxiv.org/html/2609.14393v3), Satz 2, Lemma 6, Korollar 7, Lemma 10, Gleichung (1), Lemmas 11, 13, 14. Der Quadrikenabschluss ist die allgemeine Fassung von §4 der 525-Datei, die ihrerseits auf Satz C des 424-Beweises beruht. Der folgende Beweis schreibt die dimensionsabhängigen Schritte vollständig aus.

**[hergeleitet] Arbeitsumfang.** Nur gelesen; kein Lean, keine Repo-Änderung, keine numerische Suche, keine Programmberechnungen. Alle Rechnungen sind symbolische Handrechnungen. Das Rechteck wird nur im abschließenden Absatz eingeordnet.

## 1. Schritt 1: allgemeine Sternabschätzung und Gleichheit

### 1.1 Voraussetzungen und generische Normalform

**[übernommen]** Yangs Satz 2 besagt für m ≥ n ≥ 4, dass \(R_K(\langle n,2,m\rangle)\ge(n+2)m+n-3\). Für das Quadrat ist deshalb nur noch eine Zerlegung der Länge
\[
 r=n^2+3n-3
\tag{A}
\]
auszuschließen. Angenommen, eine solche existiert über K:
\[
 AB=\sum_{t=1}^r\alpha_t(A)\beta_t(B)C_t.
\]
Alle Faktoren jedes Terms sind nichtnull, da ein Nullterm die Zerlegung unter Yangs Schranke verkürzen würde.

**[hergeleitet]** Arbeite über dem rationalen Funktionenkörper F=K(z), mit z transzendent; X=F^n und Y=F^n sind zwei verschiedene äußere Räume. Setze p=(1,z), v=(-z,1)^T, sodass pv=0. Die ursprünglichen Koeffizienten der Zerlegung liegen weiterhin in K. Definiere die linearen Abbildungen
\[
 a(x)_t=\alpha_t(xp),\qquad b(y)_t=\beta_t(vy^T),\qquad W(c)=\sum_t c_t C_t,
 \qquad \Psi(x,y)=a(x)\odot b(y).
\]
Dabei ist ⊙ das koordinatenweise Produkt. Die Brent-Identität liefert für beliebige innere Zeilen q und Spalten w
\[
 W\big((\alpha_t(xq)\beta_t(wy^T))_t\big)=(qw)xy^T.
\tag{D}
\]
Insbesondere gilt WΨ=0. W ist surjektiv, weil die Matrixeinheiten durch Produkte erzeugt werden. Daher
\[
 \dim\ker W=r-n^2=3n-3.
\tag{B}
\]

**[übernommen / hergeleitet]** Wir benötigen Yangs starke Normalisierung (Lemma 6, Korollar 7) gerade über F, damit später nach z differenziert werden kann. Sie besagt hier insbesondere, dass für jedes B≠0 die Abbildung x↦(α_t(xp)β_t(B))_t injektiv ist. Das Trägerargument lässt sich wie in §1.1 der 525-Datei direkt über F rechtfertigen: Sei I der Träger der β-Auswertungen eines nichtnull B über F. Wähle eine innere Zeile q über F mit qB≠0. Aus der Zerlegungsidentität folgt, dass x↦(α_t(xq))_{t∈I} injektiv ist. Folglich ist mindestens ein n×n-Minor der entsprechenden, von einer variablen inneren Zeile abhängigen Matrix ein nichtnull homogenes Polynom in zwei Variablen über K. Durch Einsetzen (1,z) bleibt es nichtnull, da ein homogenes Polynom durch diese Dehomogenisierung nicht verloren geht. Das gilt für jeden möglichen Träger I (auch über Erweiterungen von F), also gleichzeitig für alle nichtnull B. Insbesondere ist Ψ(x,y)≠0 für x≠0 und y≠0. Für die spätere Symmetrie benötigen wir nur diese einseitige Normalisierung; eine zweite Transpositionssicht ist entbehrlich.

**[hergeleitet]** Für jedes t sind a_t und b_t als Linearformen nichtnull: ihr Verschwinden würde bei transzendentem z das Verschwinden beider ursprünglichen Koeffizientenspalten bzw. -zeilen bedeuten. Weil F unendlich ist, existiert x_0∈X mit a(x_0)_t≠0 für alle t. Ergänze x_0 zu einer Basis x_0,…,x_{n−1} von X. Die Abbildung b ist injektiv (alternativ folgt das schon aus Ψ-Nichtsingularität), daher hat J=Ψ(x_0,Y) Dimension n. Ebenso ist a injektiv.

**[hergeleitet]** Für die Anwendung von Yangs Gleichung (1) entspricht diese Wahl exakt seiner Normalform: Mit S=(x_0,…,x_{n−1}), T=[[1,−z],[0,1]] und den transformierten Faktoren α'_t(A)=α_t(SAT^{-1}), β'_t(B)=β_t(TB), C'_t=S^{-1}C_t sind erste Spalte links und zweite Zeile rechts die Auswertungen a(Su), b(y). Die Zerlegungsidentität bleibt erhalten und der Ausgabekern unverändert; α'_t(e_{0,0})≠0. Die stärkere SN-Bedingung gilt über F, wie gerade gezeigt. Es bedarf keines algebraischen Abschlusses für Lemma 10 oder Lemma 11. Die Koeffizienten der ursprünglichen, nicht der transformierten Zerlegung werden später differenziert.

### 1.2 Yangs Rangbudget und untere Schranke für ρ

**[übernommen / hergeleitet]** Identifiziere Yangs U (nur zweite Zeile) mit Y; setze d=n−1, f_i(y)=Ψ(x_i,y), J=im f_0, Q=ker W/J, F_i=f_i mod J (1≤i≤d). Sei
\[
 L:U^d\to Q,\quad L(u)=\sum_i F_i(u_i),
 \qquad H:U^{\wedge d}\to Q^d,\quad H(C)_i=\sum_j F_j(c_{ij}),
\]
mit \(U^{\wedge d}=\{C:c_{ii}=0,\ c_{ji}=-c_{ij}\}\). Insbesondere wird auch in Charakteristik 2 die Nulldiagonale ausdrücklich verlangt. Schreibe l=rk L, h=rk H und \(\rho=\max_{\gamma\in F^d}\operatorname{rk}(\sum_i\gamma_iF_i)\). Sei ferner P der lineare Spann aller Ψ(x,y). Dann
\[
 \dim U=n,\quad \dim Q=2n-3,\quad \dim P=n+l,\quad \rho\le l\le2n-3.
\tag{C}
\]
Yangs Lemma 10 und Gleichung (1) liefern
\[
 (n-1)n+h\le l+(n-1)(2n-3),
 \qquad h-l\le(n-1)(n-3).
\tag{1}
\]

**[übernommen / hergeleitet]** Lemma 14 gibt ρ≥n−1. Zur direkten Kontrolle: Wähle n−1 Produktkoordinaten, auf die J surjektiv projiziert (n−1 unabhängige Zeilen einer Matrix von f_0). Es existiert ein nichtnull x∈X, dessen a(x) in diesen Koordinaten verschwindet. Die Abbildung Ψ(x,·) ist injektiv, ihr Bild hat Dimension n und ist in allen gewählten Koordinaten null. Somit hat die Summe dieses Bildes mit J Dimension mindestens n+(n−1). Im Quotienten modulo J hat Ψ(x,·) mindestens Rang n−1, und diese Quotientenabbildung ist eine Linearkombination der F_i, da f_0 mod J null ist. Dies beweist die behauptete Schranke über F.

### 1.3 Der allgemeine Stern mit exaktem Zusatz δ

**[hergeleitet]** Wähle die Basis x_1,…,x_d so, dass rk F_1=ρ. Die maximale Linearkombination hat einen nichtnull Koeffizientenvektor (ρ≥n−1>0), kann deshalb zur Basis ergänzt werden, ohne x_0 zu ändern. l und h bleiben invariant (für H durch Kongruenz der alternierenden Matrizen, wie in Yangs Lemma 13); man kann äquivalent Gleichung (1) erneut in der gewählten Basis anwenden. Alle Wahlen liegen in F. Setze
\[
 I=\operatorname{im} F_1,\qquad N=\ker F_1,\qquad \pi:Q\to Q/I.
\]
Definiere den Stern Γ durch c_{ij}=0 für i,j≥2, mit den n−2 freien U-Einträgen c_{1j}=u_j und c_{j1}=−u_j (2≤j≤d). Diese Definition korrigiert die wörtlich gelesene Sternraumdefinition in Yangs §4.2, die wegen der Alternierung sonst nur den Nullraum zuließe; auch der erste H-Ausgang des Sterns ist im Allgemeinen nichtnull.

**[hergeleitet]** Auf dem Stern gilt genau
\[
 H(\Gamma)=\left\{\left(\sum_{j=2}^{d}F_j u_j,-F_1u_2,\ldots,-F_1u_d\right):u_j\in U\right\}.
\]
Die Projektion auf die letzten d−1=n−2 Komponenten hat Bild I^{d−1}, also Dimension (n−2)ρ. Ihr Kern innerhalb H(Γ) besteht genau aus den Tupeln (s,0,…,0) mit \(s\in\sum_{j=2}^dF_j(N)\): Die hinteren Komponenten verschwinden genau dann, wenn alle u_j∈N. Definiere
\[
 \delta=\dim\left(\sum_{j=2}^{d}F_j(N)\right)\ge0.
\]
Dann ist die exakte Sternformel
\[
 \boxed{\dim H(\Gamma)=(n-2)\rho+\delta.}
\tag{2}
\]
Wichtig: δ misst die Summe der Bilder von N in Q selbst, nicht in Q/I. Daher bedeutet δ=0 tatsächlich F_j(N)=0, nicht nur F_j(N)⊆I.

**[hergeleitet]** Projiziere Q^d auf die hinteren d−1 Komponenten modulo I:
\[
 \mathcal T(q_1,\ldots,q_d)=(\pi q_2,\ldots,\pi q_d).
\]
Dann H(Γ)⊆ker \(\mathcal T\). Für i≥2 fällt πF_1(c_{i1}) weg, sodass \(\mathcal T H\) genau das Bild der alternierenden Augmentation \(\bar H\) von
\[
 \bar L:U^{d-1}\to Q/I,\qquad \bar L(u_2,\ldots,u_d)=\sum_{j=2}^d\pi F_j(u_j)
\]
erzeugt. Jede alternierende Restmatrix lässt sich durch Nullen in erster Zeile und Spalte erweitern, daher gilt Gleichheit der Bilder, nicht nur eine Inklusion. Da I⊆im L und πF_1=0, ist im \(\bar L=\pi(\operatorname{im}L)\) und rk \(\bar L=l-\rho\).

**[übernommen / hergeleitet]** Yangs Lemma 11, angewendet auf d−1=n−2 statt auf d=n−1 Komponenten, ergibt
\[
 \operatorname{rk}\bar H\ge\frac{n-3}{2}(l-\rho).
\tag{3}
\]
Zur unabhängigen Kontrolle von Lemma 11 über beliebiger Charakteristik: Für k Komponenten und alternierende C,C' betrachtet man die lineare Abbildung auf k−1 Zeilen C_{i,:}+C'_{i+1,:} (1≤i<k). Wenn alle diese Zeilen null sind, liefert c'_{i+1,j}=−c_{ij} zusammen mit der Alternierung für i<j die Beziehung c_{ij}=c_{i+1,j−1}; bei benachbarten Indizes folgt c_{i,i+1}=0 direkt aus c'_{i+1,i+1}=0, und die Diagonale ist null. Induktion über den Abstand ergibt C=0, danach C'=0. Die beiden Räume haben gleiche Dimension k(k−1)dim U; daher ist die Abbildung surjektiv. Nach zeilenweiser Anwendung von \(\bar L\) ergibt sich eine Surjektion aus zwei Kopien von im \(\bar H\) auf (im \(\bar L\))^{k−1}. Also 2 rk \(\bar H\)≥(k−1)rk \(\bar L\). Für k=n−2 ist das (3). Die Division durch 2 erfolgt in einer Ungleichung ganzer Dimensionen, nicht im Körper F.

**[hergeleitet]** Rang-Nullität von \(\mathcal T|_{\operatorname{im}H}\), (2) und (3) geben
\[
 \begin{aligned}
 h&\ge(n-2)\rho+\delta+\frac{n-3}{2}(l-\rho)\\
  &=\frac{n-1}{2}\rho+\frac{n-3}{2}l+\delta,\\
 \boxed{h-l&\ge(n-3)\rho+\delta+\frac{n-5}{2}(l-\rho).}
 \end{aligned}
\tag{4}
\]
Dies ist die gewünschte Präzisierung von Yangs Lemma 13. Ohne δ ergibt sich genau seine Rangabschätzung. Keine Annahme der Schärfe wurde gemacht.

### 1.4 Gleichheit und gemeinsame Kerne

**[hergeleitet]** Setze (4) in (1) ein. Für n≥5 sind n−3>0, n−5≥0, ρ≥n−1, δ≥0 und l−ρ≥0. Somit
\[
 \begin{aligned}
 (n-1)(n-3)&\ge h-l\\
 &\ge(n-3)\rho+\delta+\frac{n-5}{2}(l-\rho)\\
 &\ge(n-3)(n-1).
 \end{aligned}
\]
Beide äußeren Ausdrücke sind identisch. Äquivalent muss die Summe dreier nichtnegativer Größen verschwinden:
\[
 (n-3)(\rho-(n-1))+\delta+\frac{n-5}{2}(l-\rho)=0.
\]
Daher gilt zwingend
\[
 \boxed{\rho=n-1,\quad\delta=0,\quad h-l=(n-1)(n-3).}
\tag{5}
\]
Für n≥6 muss zusätzlich l=ρ gelten. Ferner erzwingen die Gleichheiten in (4), dass \(\ker(\mathcal T|_{\operatorname{im}H})=H(\Gamma)\) und \(\operatorname{rk}\bar H=\frac{n-3}{2}(l-\rho)\). Diese zusätzlichen Bedingungen werden im Folgenden nicht benötigt.

**[hergeleitet]** Notwendige, nicht als realisierbar behauptete Rangprofile:

| n | ρ | l | h | dim P | dim N |
|---|---:|---:|---:|---:|---:|
| 5 | 4 | 4,5,6,7 | l+8 | 5+l | 1 |
| ≥6 | n−1 | n−1 | (n−1)(n−2) | 2n−1 | 1 |

**[hergeleitet]** Weil δ=0, verschwindet F_j auf N für jedes j≥2. Da F_1 per Definition auf N verschwindet, folgt exakt
\[
 N=\bigcap_{i=1}^{n-1}\ker F_i,\qquad \dim N=n-\rho=1.
\tag{6}
\]
Damit ist Schritt 1 abgeschlossen. Die Abbruchregel greift nicht. Insbesondere brauchen wir keinen Ausschluss der einzelnen Rangprofile durch zusätzliche Inzidenzbedingungen.

## 2. Schritt 2: Prüfung von §3 und §4 der 525-Datei

### 2.1 Der Isomorphismus E aus dem gemeinsamen Kern (§3.2)

**[hergeleitet]** Wähle 0≠y_*∈N über F. Aus (6) folgt Ψ(x_i,y_*)∈J für jedes i, auch i=0. Somit Ψ(X,y_*)⊆J. Die Abbildung x↦Ψ(x,y_*) ist injektiv durch starke Normalisierung, also hat ihr Bild Dimension n. Da dim J=n, folgt Gleichheit:
\[
 \boxed{\Psi(X,y_*)=J=\Psi(x_0,Y).}
\tag{7}
\]
Das ist der Schritt, an dem die quadratische Form n=m wesentlich ist. Der Wert n=5 ist dagegen nicht wesentlich.

**[hergeleitet]** J hat vollen Koordinatenträger: Für jedes t gilt a(x_0)_t≠0 und b_t ist keine Nullform, also besitzt ein Element von J in dieser Koordinate einen Nichtnullwert. Nach (7) muss b(y_*)_t≠0 für alle t gelten. Beide Abbildungen auf J sind Isomorphismen; daraus entsteht der eindeutige Isomorphismus
\[
 E=(\Psi(x_0,\cdot))^{-1}\circ\Psi(\cdot,y_*):X\longrightarrow Y.
\]
Hier ist die erste Inverse die Inverse auf J. Koordinatenweise folgt
\[
 a(x_0)_t b(Ex)_t=b(y_*)_t a(x)_t,
 \qquad \mu_t=\frac{b(y_*)_t}{a(x_0)_t}\ne0,
 \qquad \boxed{b(Ex)=\mu\odot a(x).}
\tag{S}
\]
Dies ist genau die generische Symmetrie von §3.2 der 525-Datei; E muss weder die Identität sein noch eine Symmetrie des gesamten Algorithmus ausdrücken.

**[hergeleitet]** E, y_* und μ sind tatsächlich über F=K(z) definiert: N ist ein Kern von linearen Abbildungen über F, und E entsteht durch lineare Inversion über F. Es ist keine Ableitung einer nur über einem möglicherweise inseparablen algebraischen Abschluss vorhandenen Lösung nötig. Die 424-Positivkontrolle (§3.1) ist historischer Hintergrund, keine Voraussetzung. Die Transpositionsidentifikation (§3.3) entfällt im Beweis, weil (S) schon aus einer Sicht gewonnen wurde; sie kann keine zusätzliche notwendige Bedingung für diesen Widerspruch liefern.

### 2.2 Polare Rückkehridentität (§4.1)

**[übernommen / hergeleitet]** Wie in §4 der 525-Datei benutzen wir die ursprünglichen, z-unabhängigen Faktoren der Zerlegung und die formale Ableitung D=d/dz auf F. Setze \(\dot a(x)_t=\alpha_t(xDp)\), \(\dot b(y)_t=\beta_t((Dv)y^T)\), wobei Dp=(0,1), Dv=(−1,0)^T. Somit (Dp)v=1 und p(Dv)=−1, auch in Charakteristik 2. Aus (D) folgt für alle x∈X und y∈Y
\[
 \begin{aligned}
 W(a(x)\odot b(y))&=0,\\
 W(\dot a(x)\odot b(y))&=xy^T,\\
 W(a(x)\odot\dot b(y))&=-xy^T.
 \end{aligned}
\tag{8}
\]
Die Punkte x,y sind hier Argumente linearer Abbildungen; ihre Koordinaten werden in (8) nicht abgeleitet.

**[hergeleitet]** Differenziere (S) zunächst für konstante x∈K^n. Leibniz liefert
\[
 \dot b(Ex)+b((DE)x)=(D\mu)\odot a(x)+\mu\odot\dot a(x).
\]
Multipliziere mit a(x') und wende W an. Links ergibt (8) den Wert −x'(Ex)^T; der zweite Term links ist null. Der letzte Term rechts ergibt mit (S) den Wert W(b(Ex')⊙\dot a(x))=x(Ex')^T. Folglich
\[
 \boxed{W((D\mu)\odot a(x)\odot a(x'))=-[x'(Ex)^T+x(Ex')^T].}
\tag{9}
\]
Die Ableitung ist nur für konstante x,x' nötig; weil beide Seiten F-bilinear sind, gilt (9) anschließend für beliebige x,x'∈F^n. Keine Division durch 2 und keine dimensionsabhängige Identität wird benutzt. Die Matrix rechts hat Größe n×n.

### 2.3 Die Dimension der Quadriken (§4.2)

**[hergeleitet]** Schreibe a(x)_t=A_t^T x mit A_t∈F^n. Sei \(\mathcal Q_2\) der Vektorraum homogener quadratischer Polynome in n Variablen. Er hat in jeder Charakteristik Dimension n(n+1)/2. Betrachte die F-lineare Abbildung
\[
 \mathcal Q_2\to F^r,\qquad q\mapsto(\mu_t q(A_t))_t.
\]
Ein Monom X_iX_j wird auf a(e_i)⊙b(Ee_j) abgebildet und liegt daher in P⊆ker W. Folglich hat die Abbildung Rang höchstens 3n−3. Nun gilt für n≥5
\[
 \frac{n(n+1)}2-(3n-3)=\frac{(n-2)(n-3)}2>0.
\tag{10}
\]
Damit existiert ein nichtnull q∈\(\mathcal Q_2\), dessen Bild null ist. Weil alle μ_t≠0 sind,
\[
 q(A_t)=0\quad\text{für alle }t.
\tag{11}
\]
Für n≥6 ist sogar dim P=2n−1 aus Schritt 1 bekannt; die daraus folgende stärkere Dimensionsabschätzung ist nicht nötig. Die n=5-Zahlen 15 und 12 werden also durch n(n+1)/2 und 3n−3 ersetzt. (10) allein gilt bereits für n=4; der Stern-Gleichheitsschritt jedoch erst ab n=5.

### 2.4 Die Quadrik ist unmöglich (§4.3), auch in Charakteristik 2

**[hergeleitet]** Schreibe q(X)=Σ_{i≤j} Q_{ij}X_iX_j mit einer oberen Dreiecksmatrix Q (Q_{ij}=0 für i>j). Diese Darstellung ist über jedem Körper eindeutig; es wird keine symmetrische Matrixdarstellung mit Halbierung der gemischten Koeffizienten benutzt. Multipliziere die Nullfolge (11) mit Dμ, wende W an und benutze (9) für Standardbasisvektoren:
\[
 \begin{aligned}
 0&=\sum_{i\le j}Q_{ij} W((D\mu)\odot a(e_i)\odot a(e_j))\\
 &=-\sum_{i\le j}Q_{ij}(e_j e_i^T+e_i e_j^T)E^T\\
 &=-(Q+Q^T)E^T.
 \end{aligned}
\tag{12}
\]
Die Koeffizienten Q_{ij} werden dabei nicht differenziert. E ist invertierbar, daher Q+Q^T=0. Wegen der oberen Dreiecksform verschwinden sämtliche gemischten Koeffizienten Q_{ij} (i<j).

**[hergeleitet]** In Charakteristik ≠2 verschwinden auch alle Diagonaleinträge, und q=0. In Charakteristik 2 bleibt zunächst q(X)=Σ_i Q_{ii}X_i²; dieses Polynom ist als Funktion additiv und erfüllt q(cX)=c²q(X). Da a:X→F^r injektiv ist, spannen die Zeilenkoeffizienten A_t den ganzen Raum F^n auf. Für jedes x=Σ_t c_t A_t liefert (11) daher q(x)=Σ_t c_t²q(A_t)=0. Insbesondere Q_{ii}=q(e_i)=0 für jedes i. Dies benutzt keine Perfektheit von F oder K, keine Quadratwurzeln und keine Division durch 2. In beiden Charakteristiken folgt der Widerspruch q=0 zum gewählten nichtnull Polynom.

## 3. Abgleich: Wo wurde n=5 in der Vorlage benutzt?

**[hergeleitet]** Die folgende Tabelle deckt die numerischen und strukturellen Spezialisierungen der verwendeten 525-Argumentation ab. Die auf 424 zugeschnittenen Kubiken und Kurvenzahlen aus dem historischen §3.1 der Vorlage werden nicht übertragen.

| Stelle der 525-Vorlage | Dort n=5 | Allgemeine Fassung / Prüfung |
|---|---|---|
| §1, Länge und Ausgabekern | r=37, dim ker W=12 | r=n²+3n−3, dim ker W=3n−3 |
| §1.1–1.2, äußere Basen | zwei 5er-Basen, 37 Koordinaten | zwei n-Basen, r Koordinaten; innere 2×2-Matrix bleibt gleich |
| §2, U,J,Q | 5,5,7 | n,n,2n−3 |
| §2, Rangbudget | 20+h≤l+28, h−l≤8 | (1), h−l≤(n−1)(n−3) |
| §2, ρ-Untergrenze | vier Koordinaten | n−1 Koordinaten, ρ≥n−1 |
| §2.1, Stern | drei freie U-Einträge | n−2 freie U-Einträge, exakte Formel (2) |
| §2.1, Rest | 3×3-Alternierung, rk H̄≥l−ρ | (n−2)×(n−2)-Alternierung, Faktor (n−3)/2 aus Lemma 11 |
| §2.2, Gleichheit | ρ=4, δ=0, vier l-Profile | ρ=n−1, δ=0; bei n≥6 zusätzlich l=ρ |
| §2.2, Kern | 5−4=1 | n−(n−1)=1 |
| §3.2, gemeinsame Inzidenz und E | zwei 5-dimensionale Bilder | zwei n-dimensionale Bilder; Gleichheit n=m bleibt unverzichtbar für genau diesen Isomorphismus-Schluss |
| §3.3, Transposition | zweiter 525-Rangabgleich | logisch entbehrlich wie in 525; kein neues Argument nötig |
| §4.1, Ableitung | 5×5-Ausgabe | n×n-Ausgabe; p,v und alle Vorzeichen unverändert |
| §4.2, Quadriken | 15 Monome, Ausgabekern ≤12 | n(n+1)/2 Monome, Ausgabekern 3n−3; (10) |
| §4.3, Rückkehr | obere 5×5-Dreiecksmatrix und Spann von F^5 | obere n×n-Dreiecksmatrix und Spann von F^n; beide Charakteristikfälle unverändert |

**[hergeleitet]** Fazit des Abgleichs: Der entscheidende allgemeine Schwellwert liegt in (4), weil n−5 erst ab n=5 nichtnegativ ist. Der Wert n=5 ist zugleich genau der Sonderfall, in dem das zusätzliche l−ρ-Gewicht verschwindet. Die übrigen Schritte nutzen nur die Dimensionsgleichheit der äußeren Räume und die strikte Quadrikendimensionsungleichung. Ein Rückgriff auf den Vierer-Fall oder auf dessen Kurvenparameter wäre nicht erforderlich und ist nicht erfolgt.

## 4. Schluss, Reichweite und offene Prüfung

**[hergeleitet]** Unter Annahme (A) erzwingt Schritt 1 den gemeinsamen eindimensionalen Kern (6). Schritt 2 liefert (S), die polare Rückkehridentität (9) und eine nichtnull Quadrik (11), die durch (12) in jeder Charakteristik ausgeschlossen wird. Somit existiert keine Zerlegung der Länge n²+3n−3. Zusammen mit Yangs Satz 2 und der Ganzzahligkeit des Tensorrangs folgt
\[
 \boxed{R_K(\langle n,2,n\rangle)\ge n^2+3n-2\qquad(n\ge5,\ K\text{ beliebig}).}
\]
Die Argumentation gilt für endliche wie unendliche Körper, da die Erweiterung nach K(z) die Existenz einer hypothetischen Zerlegung erhält. Der Beweisvorschlag verbessert Yangs Untergrenze um genau ein Produkt; weder der exakte Rang noch eine neue Konstruktion oder Priorität gegenüber der Literatur wird behauptet.

**[offen] Rechteck m>n (nur Einordnung).** Das Sternbudget hat an der Yang-Grenze dieselbe Form, aber der gemeinsame Kern hätte Dimension m−n+1 statt 1, und J hätte Dimension m. Die hier zentrale Gleichsetzung Ψ(X,y_*)=J folgt aus der bloßen Inklusion dann nicht: Die linke Seite hat Dimension n, die rechte m. Insbesondere kann man nicht unverändert einen Isomorphismus E:X→Y und die volle Koordinatenträgeraussage für b(y_*) gewinnen. Auch die Quadrikendimension ist gegen ein anderes Ausgabekernbudget abzuwägen. Der quadratische Beweis allein liefert deshalb keinen behaupteten rechteckigen Ausschluss; dieser Auftrag untersucht keine Reparatur und beweist keinen Rechtecksatz.

**[offen] Prüfstatus / Übergabe an Claude.** Keine im vorliegenden Beweis identifizierte Restlücke. Unabhängige Gegenlese ist dennoch ausstehend; Schwerpunkt: (i) genaue Sternprojektion und Definition von δ in Q, (ii) Nichtnegativität aller drei Summanden im Gleichheitsbudget, (iii) Anwendung von Yangs Gleichung (1) in der über K(z) gewählten Normalform, (iv) Konstruktion von E über demselben Funktionenkörper, (v) Vorzeichen in (9) und der additive Quadrikenschluss in Charakteristik 2. Es wurde keine neue formale Verifikation und keine Prioritätsrecherche vorgenommen. Die Dokumentation ist ein handschriftlicher Beweisvorschlag, kein Statuswechsel.
