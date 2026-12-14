Außerhalb der Stufen, ungeprüft, kein Status.

# Rechteckige Formate: ein Produkt über Yangs Schranke durch Kernverkürzung und eine Dreierkette

**[hergeleitet] Ergebnis zur Gegenlese (14.12.2026).** Für jeden Körper \(K\) und alle ganzen Zahlen \(m>n\ge5\) ergibt sich der folgende vollständige Beweisvorschlag:
\[
\boxed{R_K(\langle n,2,m\rangle)\ge (n+2)m+n-2.}
\]
Der gemeinsame Kern aus der Stern-Gleichheit ist im Rechteck nicht eindimensional. Gerade diese zusätzliche Dimension erlaubt aber eine Reparatur des Quadrikenschlusses: Durch Verkürzung auf \(m-n-1\) Produktkoordinaten bleibt ein zweidimensionaler Teilraum des Kerns. Seine beiden Multiplikationsbilder liegen in einem Raum von Dimension höchstens \(n+1\). Ein enger Paarraum dieser Art erzwingt drei unabhängige aufeinanderfolgende Glieder einer diagonalen Multiplikationskette. Ihre explizite Quadrikenrelation widerspricht der polaren Rückkehridentität. Die Argumentation benötigt weder eine Fallklassifikation noch einen Vergleich der Anzahl aller Quadriken mit dem wachsenden Ausgabekern. Sie gilt insbesondere in Charakteristik 2.

**[übernommen] Lesestand.** `Justus42/matmul-rank-n2m`, `main`, fixiert beim Abruf auf Commit [`5f6fcc38fbed65b09b76869812616f530040e0a7`](https://github.com/Justus42/matmul-rank-n2m/commit/5f6fcc38fbed65b09b76869812616f530040e0a7). Gelesen: [`erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md`](https://github.com/Justus42/matmul-rank-n2m/blob/5f6fcc38fbed65b09b76869812616f530040e0a7/erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md), insbesondere §§1–2 und die Rechteck-Einordnung in §4; Jason Yang, [arXiv:2609.14393v3, 12.10.2026](https://arxiv.org/html/2609.14393v3), Satz 2, Lemma 6, Korollar 7, Lemmas 10–11, Gleichung (1) und §4.2 (Abruf 14.12.2026). Die generische Symmetrie- und Ableitungsmethode stammt aus der genannten Repo-Datei und mittelbar aus Satz C des 424-Beweises. Die Verkürzung des Kerns und der daraus gewonnene rechteckige Quadrikenabschluss werden hier neu hergeleitet.

**[hergeleitet] Arbeitsumfang.** Nur gelesen, keine Repo-Änderung, keine Suche nach Verfahren, kein Lean und keine numerische Enumeration. Alle folgenden Rechnungen sind symbolische Handrechnungen. Die Abbruchregel wird durch den nachstehenden Beweis nicht ausgelöst. Es wird kein formal verifizierter oder unabhängig geprüfter Status beansprucht.

## 1. Schritt 1: Gleichheit im rechteckigen Rangbudget

### 1.1 Normalform und Notation

**[übernommen]** Yangs Satz 2 gilt für \(m\ge n\ge4\) und liefert \(R_K(\langle n,2,m\rangle)\ge(n+2)m+n-3\). Es genügt deshalb, eine Zerlegung der Länge
\[
 r=(n+2)m+n-3
\tag{A}
\]
auszuschließen. Angenommen, eine solche existiert über \(K\), mit ursprünglichen, konstanten Faktoren
\[
 AB=\sum_{t=1}^r\alpha_t(A)\beta_t(B)C_t.
\]
Keiner der drei Faktoren eines Terms ist null, da andernfalls Yangs Schranke verletzt würde.

**[hergeleitet]** Arbeite über \(F=K(z)\) mit \(z\) transzendent. Setze \(X=F^n\), \(Y=F^m\), \(p=(1,z)\), \(v=(-z,1)^T\). Für \(x\in X,y\in Y\) seien
\[
 a(x)_t=\alpha_t(xp),\quad b(y)_t=\beta_t(vy^T),\quad W(c)=\sum_t c_t C_t,\quad
 \Psi(x,y)=a(x)\odot b(y).
\]
Alle ursprünglichen Faktoren bleiben über \(K\) konstant; \(\odot\) bezeichnet das koordinatenweise Produkt. Die Brent-Identität lautet auf Rang-eins-Eingaben für beliebige innere Zeilen \(q\) und Spalten \(w\):
\[
 W\big((\alpha_t(xq)\beta_t(wy^T))_t\big)=(qw)xy^T.
\tag{D}
\]
Aus \(pv=0\) folgt \(W\Psi=0\). Die Ausgabematrizen spannen den Raum \(F^{n\times m}\) (jede Matrixeinheit ist ein Produkt), daher
\[
 \dim\ker W=r-nm=2m+n-3.
\tag{B}
\]

**[übernommen / hergeleitet]** Yangs starke Normalisierung (Lemma 6, Korollar 7) gilt an diesem generischen inneren Punkt: Für jedes nichtnull \(B\in F^{2\times m}\) ist \(x\mapsto(\alpha_t(xp)\beta_t(B))_t\) injektiv. Zur Kontrolle über \(F\) selbst: Für den Träger \(I\) der Folge \((\beta_t(B))\) wähle eine innere Zeile \(q\) mit \(qB\ne0\). Wegen der Zerlegungsidentität ist \(x\mapsto(\alpha_t(xq))_{t\in I}\) injektiv. Ein maximaler Minor der von einer variablen inneren Zeile abhängigen Matrix ist daher ein nichtnull homogenes Polynom über \(K\). Es bleibt bei \(q=(1,z)\) nichtnull. Dieses Argument gilt gleichzeitig für jeden realisierten Träger; es benötigt keine Spezialisierung von \(z\). Insbesondere gilt
\[
 \Psi(x,y)=0,\ y\ne0\ \Longrightarrow\ x=0.
\tag{SN}
\]
Dies impliziert auch die Injektivität von \(y\mapsto\Psi(x,y)\) für jedes \(x\ne0\) und von \(a,b\). Diese Aussagen gelten sogar nach Erweiterung von \(F\); im neuen Dreierkettenargument genügt jedoch \(F\) selbst.

**[hergeleitet]** Jede Linearform \(a_t,b_t\) ist ungleich null, weil ihr identisches Verschwinden bei transzendentem \(z\) beide ursprünglichen inneren Koeffizientenspalten bzw. -zeilen zum Verschwinden brächte. Wähle über dem unendlichen Körper \(F\) einen Vektor \(x_0\) mit \(a(x_0)_t\ne0\) für alle \(t\), ergänze ihn zu einer Basis \(x_0,\ldots,x_{n-1}\) von \(X\). Dies ist Yangs Normalform: Mit \(S=(x_0,\ldots,x_{n-1})\), \(T=\begin{pmatrix}1&-z\\0&1\end{pmatrix}\) sind die neuen Faktoren \(\alpha'_t(A)=\alpha_t(SAT^{-1}),\ \beta'_t(B)=\beta_t(TB),\ C'_t=S^{-1}C_t\). Erste Spalte links und zweite Zeile rechts geben die Auswertungen \(a(Su),b(y)\), und der Ausgabekern bleibt unverändert. Später wird ausdrücklich nur mit den ursprünglichen konstanten Faktoren differenziert.

### 1.2 Ränge und Stern

**[hergeleitet]** Identifiziere Yangs \(U\) mit \(Y\), setze \(d=n-1\), \(f_i(y)=\Psi(x_i,y)\), \(J=f_0(Y)\), \(Q=\ker W/J\), \(F_i=f_i\bmod J\) für \(1\le i\le d\). Schreibe
\[
 L(u)=\sum_iF_i(u_i),\quad H(C)_i=\sum_j F_j(c_{ij}),
 \quad l=\operatorname{rk}L,\ h=\operatorname{rk}H,
 \quad \rho=\max_{\gamma\in F^d}\operatorname{rk}(\sum_i\gamma_iF_i).
\]
Hier ist \(C\) alternierend, also \(c_{ii}=0,c_{ji}=-c_{ij}\), auch in Charakteristik 2. Für den Produktspann \(P=\langle\Psi(X,Y)\rangle\) gilt
\[
 \dim U=\dim J=m,\quad \dim Q=m+n-3,\quad \dim P=m+l,\quad \rho\le l\le m+n-3.
\tag{C}
\]

**[übernommen / hergeleitet]** Yangs Gleichung (1), aus Lemma 10, liefert in dieser Normalform
\[
 (n-1)m+h\le l+(n-1)(m+n-3),
 \qquad h-l\le(n-1)(n-3).
\tag{1}
\]
Die Obergrenze für \(h-l\) hängt also nicht von \(m\) ab. Weiter gilt \(\rho\ge n-1\) (Yang Lemma 14): Wähle \(n-1\) Produktkoordinaten, auf die \(J\) surjektiv projiziert. Es existiert ein nichtnull \(x\in X\), dessen \(a(x)\) dort verschwindet. \(\Psi(x,Y)\) hat nach (SN) Dimension \(m\) und liegt im Kern dieser Projektion. Daher hat \(J+\Psi(x,Y)\) Dimension mindestens \(m+n-1\). Die Quotientenabbildung \(\Psi(x,\cdot)\bmod J\) ist eine Linearkombination der \(F_i\), vom Rang mindestens \(n-1\).

**[übernommen / hergeleitet]** Die präzisierte Sternabschätzung der Quadrat-Datei trägt unverändert: Wähle die Basis ohne Änderung von \(x_0\) so, dass \(\operatorname{rk}F_1=\rho\). Alle Wahlen liegen in \(F\). Sei \(I=\operatorname{im}F_1\), \(N=\ker F_1\), \(\pi:Q\to Q/I\),
\[
 \delta=\dim\big(\sum_{j=2}^d F_j(N)\big).
\]
Der Stern \(\Gamma\) besteht aus alternierenden Matrizen, deren Einträge außerhalb der ersten Zeile und Spalte null sind. Seine \(n-2\) freien Einträge sind \(u_j=c_{1j}\), \(j\ge2\). Dann
\[
 H(\Gamma)=\{(\sum_{j=2}^d F_j u_j,-F_1u_2,\ldots,-F_1u_d)\}.
\]
Die Projektion auf die letzten \(d-1\) Koordinaten hat Bild \(I^{d-1}\); ihr Kern innerhalb \(H(\Gamma)\) ist genau der Raum der Tupel \((s,0,\ldots,0)\) mit \(s\in\sum_{j\ge2}F_j(N)\). Somit
\[
 \dim H(\Gamma)=(n-2)\rho+\delta.
\tag{2}
\]

**[hergeleitet]** Projiziere nun \(H\) auf die letzten \(d-1\) Komponenten modulo \(I\). Der Stern liegt im Kern dieser Projektion. Das Bild ist genau das Bild der alternierenden Augmentation \(\bar H\) von \(\bar L=(\pi F_2,\ldots,\pi F_d)\), denn die erste Spalte fällt modulo \(I\) weg und jede Restmatrix lässt sich durch Nullen erweitern. Es gilt \(\operatorname{rk}\bar L=l-\rho\). Yangs Lemma 11, angewendet auf \(n-2\) Komponenten, ergibt \(\operatorname{rk}\bar H\ge\frac{n-3}{2}(l-\rho)\). Dies ist eine Ungleichung ganzer Dimensionen und gilt auch in Charakteristik 2. Rang-Nullität liefert
\[
 \boxed{h-l\ge(n-3)\rho+\delta+\frac{n-5}{2}(l-\rho).}
\tag{3}
\]
Das ist exakt dieselbe verschärfte Sternabschätzung wie im Quadrat. In der Definition von \(\delta\) werden die Bilder in \(Q\) selbst gemessen, nicht modulo \(I\).

### 1.3 Erzwungene Gleichheit

**[hergeleitet]** Kombiniere (1), (3), \(\rho\ge n-1\), \(\delta\ge0\), \(l\ge\rho\) und \(n\ge5\). Es folgt
\[
 0\ge(n-3)(\rho-(n-1))+\delta+\frac{n-5}{2}(l-\rho)\ge0.
\]
Somit zwingend
\[
 \boxed{\rho=n-1,\quad\delta=0,\quad h-l=(n-1)(n-3).}
\tag{4}
\]
Für \(n\ge6\) gilt zusätzlich \(l=\rho=n-1\). Die Sternprojektion hat Gleichheit in beiden Dimensionsabschätzungen. Aus \(\delta=0\) folgt \(F_j(N)=0\) für alle \(j\), also
\[
 \boxed{N=\bigcap_{i=1}^{n-1}\ker F_i,\qquad s:=\dim N=m-n+1.}
\tag{5}
\]

**[hergeleitet]** Die notwendigen Zahlenprofile sind bei \(n=5\): \(\rho=4,4\le l\le m+2,h=l+8,\dim N=m-4\); bei \(n\ge6\): \(\rho=l=n-1,h=(n-1)(n-2),\dim N=m-n+1\). Dies sind keine Realisierbarkeitsaussagen. Schritt 1 ist abgeschlossen, die erste Abbruchbedingung greift nicht.

## 2. Die gemeinsame Familie anstelle eines Isomorphismus

**[hergeleitet]** Für jedes \(y\in N\) gilt \(\Psi(X,y)\subseteq J\). Da \(f_0:Y\to J\) ein Isomorphismus auf sein Bild ist, ist
\[
 E_y:X\to Y,\qquad E_y x=f_0^{-1}(\Psi(x,y))
\tag{6}
\]
wohldefiniert. Für \(y\ne0\) ist \(E_y\) injektiv nach (SN), aber bei \(m>n\) nicht surjektiv. Die Zuordnung \((x,y)\mapsto E_yx\) ist bilinear über \(F\), und \(E_yx_0=y\). Koordinatenweise folgt
\[
 \mu_y(t)=\frac{b(y)_t}{a(x_0)_t},\qquad
 \boxed{b(E_y x)=\mu_y\odot a(x).}
\tag{S_y}
\]
Ein einzelnes \(\mu_y\) kann Nullkoordinaten haben. Es ist nicht zulässig, hier den vollen Träger oder einen Isomorphismus \(X\cong Y\) zu behaupten. Alle \(E_y\) und \(\mu_y\) entstehen durch lineare Operationen über \(F\), weshalb die Ableitung später wohldefiniert ist.

**[hergeleitet]** Zur gemeinsamen Struktur normiere den linken Auswertungsraum:
\[
 \mathcal A=\{a(x)\oslash a(x_0):x\in X\}\subset F^r,
 \qquad \mathcal B=b(Y),\quad \mathcal N=b(N),
\]
mit koordinatenweiser Division \(\oslash\). Dann \(\dim\mathcal A=n\), \(1\in\mathcal A\), \(\dim\mathcal N=s\) und
\[
 \mathcal A\odot\mathcal N\subseteq\mathcal B,
\tag{7}
\]
wobei hier und im Folgenden für Produkte von Unterräumen deren linearer Spann gemeint ist. Für jedes nichtnull \(c\in\mathcal A\), \(w\in\mathcal N\) gilt \(c\odot w\ne0\) nach (SN). Die Familie besteht also aus Einschränkungen derselben koordinatenweisen Multiplikation, nicht aus beliebig zusammengewürfelten Einbettungen.

**[hergeleitet]** Tatsächlich gilt Gleichheit in (7). Wähle \(s-1\) Koordinaten, auf die \(\mathcal N\) surjektiv projiziert, und ein nichtnull \(w\in\mathcal N\), das dort verschwindet. Der Spann \(\mathcal A\odot w\) hat Dimension \(n\) und projiziert dort auf null, während der gesamte Produktspann wegen \(1\in\mathcal A\) den Raum \(\mathcal N\) enthält und daher dort Rang \(s-1\) hat. Somit hat der Produktspann mindestens Dimension \(n+s-1=m\). Da er in \(\mathcal B\) liegt, ist er genau \(\mathcal B\). Äquivalent spannen die Bilder aller \(E_y\) gemeinsam \(Y\). Dies ist die rechteckige Form der gemeinsamen Inzidenz, ohne fälschlich einen einzelnen Isomorphismus anzunehmen. Der folgende Beweis braucht sogar nur die Inklusion (7).

## 3. Schritt 2: Reparatur der Quadrikenmethode

### 3.1 Die polare Rückkehridentität für eine Einbettung

**[übernommen / hergeleitet]** Schreibe \(\partial=d/dz\) auf \(F=K(z)\). Mit \(\dot a(x)_t=\alpha_t(x\partial p)\), \(\dot b(y)_t=\beta_t((\partial v)y^T)\), \((\partial p)v=1\), \(p(\partial v)=-1\) folgt aus (D)
\[
 W(a(x)\odot b(y))=0,\quad W(\dot a(x)\odot b(y))=xy^T,\quad W(a(x)\odot\dot b(y))=-xy^T.
\tag{8}
\]
Hier sind \(x,y\) Argumente linearer Abbildungen, ihre Koeffizienten werden in (8) nicht abgeleitet. Fixiere ein nichtnull \(y\in N\) über \(F\), setze \(E=E_y\), \(\mu=\mu_y\). Für konstantes \(x\in K^n\) differenziere (\(S_y\)):
\[
 \dot b(Ex)+b((\partial E)x)=(\partial\mu)\odot a(x)+\mu\odot\dot a(x).
\]
Multipliziere mit \(a(x')\) und wende \(W\) an. Unter Verwendung von (8) und (\(S_y\)) ergibt sich
\[
 \boxed{W((\partial\mu)\odot a(x)\odot a(x'))=-[x'(Ex)^T+x(Ex')^T].}
\tag{R}
\]
Da beide Seiten \(F\)-bilinear sind, genügt die Herleitung für konstante Standardbasisvektoren; danach gilt (R) für beliebige \(x,x'\in F^n\). Das gilt auch, wenn später die eingesetzten Vektoren selbst von \(z\) abhängen. Die Formel verlangt keine Invertierbarkeit von \(E\) als quadratische Matrix, und keine Nichtnullbedingung für die einzelnen \(\mu_t\).

**[hergeleitet]** Insbesondere lässt sich die alte Quadrikenmethode auf eine Einbettung übertragen, wenn eine Quadrik nur auf den aktiven Koordinaten von \(\mu\) verschwindet. Für ein homogenes quadratisches Polynom \(q\) auf \(X^*\) sei \(A_t\) der Koeffizientenvektor der Form \(a_t\). Aus \(\mu_tq(A_t)=0\) für alle \(t\) folgt auch \((\partial\mu_t)q(A_t)=0\): bei \(\mu_t\ne0\) verschwindet \(q(A_t)\), und bei \(\mu_t=0\) als Element von \(F\) gilt \(\partial\mu_t=0\). Es werden keine Nullstellen nach Spezialisierung von \(z\) benutzt. Mit (R) folgt wie im Quadrat \((Q_0+Q_0^T)E^T=0\), wenn \(Q_0\) die obere Dreiecksmatrix von \(q\) ist. \(E^T\) hat vollen Zeilenrang \(n\) und besitzt eine Rechtsinverse, also \(Q_0+Q_0^T=0\). In Charakteristik 2 spannen die aktiven \(A_t\) den Raum \(X^*\), da sonst die injektive Abbildung \(bE=\operatorname{diag}(\mu)a\) einen nichtnull Kern hätte. Der additive Quadrikenschluss gilt deshalb auch hier. Folglich ist keine nichtnull Quadrik möglich, die auf allen aktiven \(A_t\) verschwindet.

**[hergeleitet]** Die naive Zählung dagegen reicht nicht für alle Rechtecke: Sie vergleicht \(n(n+1)/2\) mit \(2m+n-3\), was für festes \(n\) und großes \(m\) fehlschlägt. Beispielsweise bei \(n=5,m=8\) stehen 15 Quadrikendimensionen 18 Ausgabekerndimensionen gegenüber. Eine bloße Einbettung \(E_y\) löst dieses Problem nicht. Die folgende Verkürzung liefert eine konkrete Quadrik statt einer solchen Zählung.

### 3.2 Der neue Hebel: auf zwei Kerndimensionen verkürzen

**[hergeleitet]** Da \(m>n\), ist \(s=m-n+1\ge2\). Wähle eine Menge \(Z\) von \(s-2=m-n-1\) Produktkoordinaten, auf die \(\mathcal N\) surjektiv projiziert. Das ist möglich, weil \(\dim\mathcal N=s\). Für \(s=2\) ist \(Z=\varnothing\). Setze
\[
 N'=\{y\in N:b(y)_t=0\ \forall t\in Z\},\qquad
 \mathcal B'=\{c\in\mathcal B:c_t=0\ \forall t\in Z\}.
\]
Da \(\mathcal N\subseteq\mathcal B\), ist dieselbe Projektion auch auf \(\mathcal B\) surjektiv. Rang-Nullität ergibt exakt
\[
 \boxed{\dim N'=2,\qquad \dim\mathcal B'=m-(s-2)=n+1.}
\tag{9}
\]
Die Normierung in (7) ist koordinatenweise und erhält Nullkoordinaten. Deshalb
\[
 \mathcal A\odot b(N')\subseteq\mathcal B'.
\tag{10}
\]
Wichtig: Dies ist keine Verkürzung des Matrixmultiplikationsproblems zu einem anderen Format und keine Entfernung von Produkten aus einer Zerlegung. Es ist lediglich eine lineare Verkürzung der Auswertungsräume im ursprünglichen Produktkoordinatenraum.

**[hergeleitet]** Sei \(S_*\) die Vereinigung der Träger aller \(b(y)\), \(y\in N'\). Wähle eine Basis \(y_0,y_1\) von \(N'\) mit \(b(y_0)_t\ne0\) für alle \(t\in S_*\). Da \(F\) unendlich ist und diese Linearformen auf \(N'\) nicht identisch null sind, ist eine solche Wahl möglich. Außerhalb \(S_*\) verschwinden beide Auswertungen identisch. Setze
\[
 \mathcal C=\mathcal A|_{S_*},\qquad
 M=\operatorname{diag}\big(b(y_1)_t/b(y_0)_t:t\in S_*\big).
\]
Die Einschränkung \(X\to\mathcal C\), \(x\mapsto (a(x)/a(x_0))|_{S_*}\), ist injektiv: Ein Vektor in ihrem Kern hätte \(\Psi(x,y_0)=0\) auch außerhalb \(S_*\) und wäre nach (SN) null. Somit \(\dim\mathcal C=n\).

**[hergeleitet]** Durch Einschränken von (10) auf \(S_*\) und anschließende koordinatenweise Division durch \(b(y_0)|_{S_*}\) erhält man
\[
 \boxed{\dim(\mathcal C+M\mathcal C)\le n+1.}
\tag{11}
\]
Für jede \(\lambda\in F\) gilt ferner
\[
 c\in\mathcal C,\quad Mc=\lambda c\quad\Longrightarrow\quad c=0.
\tag{12}
\]
Denn schreibe \(c=(a(x)/a(x_0))|_{S_*}\). Die Eigenvektorgleichung besagt \(a(x)\odot b(y_1-\lambda y_0)=0\) auf \(S_*\), und außerhalb \(S_*\) gilt sie automatisch. Weil \(y_1-\lambda y_0\ne0\), liefert (SN) \(x=0\). Das Diagonalargument funktioniert über \(F\) selbst, einschließlich Charakteristik 2.

### 3.3 Aus dem engen Paar folgt eine unabhängige Dreierkette

**[hergeleitet]** Das folgende kurze lineare Lemma ersetzt eine Klassifikation aller möglichen engen Paarformen. Sei \(M\) ein diagonaler Operator über einem Körper, \(\mathcal C\) ein Unterraum der Dimension \(n\ge3\), der (11) und (12) erfüllt. Setze
\[
 \mathcal C_1=\{c\in\mathcal C:Mc\in\mathcal C\},\qquad
 \mathcal C_2=\{c\in\mathcal C_1:Mc\in\mathcal C_1\}.
\]
Die Abbildung \(\mathcal C\to(\mathcal C+M\mathcal C)/\mathcal C\) durch \(M\) hat Rang höchstens 1, also \(\dim\mathcal C_1\ge n-1\). Da \(M\mathcal C_1\subseteq\mathcal C\), hat die Abbildung \(\mathcal C_1\to\mathcal C/\mathcal C_1\) durch \(M\) ebenfalls Rang höchstens 1. Damit \(\dim\mathcal C_2\ge n-2>0\).

**[hergeleitet]** Wähle \(0\ne c\in\mathcal C_2\). Dann liegen \(c,Mc,M^2c\) in \(\mathcal C\) und sind linear unabhängig. Andernfalls wäre für ein kleinstes \(k\in\{1,2\}\) der Vektor \(M^kc\) eine Linearkombination von \(c,\ldots,M^{k-1}c\). Deren nichtnull Spann wäre \(M\)-invariant und in \(\mathcal C\) enthalten. Da \(M\) diagonal über \(F\) ist, besitzt jeder nichtnull invariante Unterraum einen Eigenvektor über \(F\): Die Spektralprojektionen auf die verschiedenen Diagonaleigenwerte sind Polynome in \(M\), also erhalten sie den invarianten Unterraum; mindestens eine Projektion eines nichtnull Vektors ist nichtnull. Das widerspricht (12). Es ist kein algebraischer Abschluss und keine Annahme verschiedener Diagonaleinträge nötig.

**[hergeleitet]** Seien nun \(\xi_0,\xi_1,\xi_2\in X\) die Urbilder von \(c,Mc,M^2c\) unter dem Isomorphismus \(X\to\mathcal C\). Sie sind unabhängig. Für jedes \(t\in S_*\) gilt nach der Definition von \(M\)
\[
 \frac{a(\xi_0)_t}{a(x_0)_t}\frac{a(\xi_2)_t}{a(x_0)_t}
 =\left(\frac{a(\xi_1)_t}{a(x_0)_t}\right)^2.
\]
Die Nenner sind ungleich null. Daher liegt die konkrete Quadrikenrelation
\[
 q_t:=a(\xi_0)_t a(\xi_2)_t-a(\xi_1)_t^2=0\qquad(t\in S_*)
\tag{13}
\]
vor. Als Polynom auf \(X^*\) ist \(q(A)=A(\xi_0)A(\xi_2)-A(\xi_1)^2\) nichtnull, weil die drei \(\xi_i\) unabhängig sind. Diese Relation ist keine Konsequenz einer zufälligen Überzahl von Monomen, sondern der erzwungenen gemeinsamen Struktur (10). Sie ist der gesuchte Ersatz für die Zählung im Quadrat.

### 3.4 Widerspruch, direkt auch in Charakteristik 2

**[hergeleitet]** Verwende jetzt (R) mit \(y=y_0\), \(E=E_{y_0}\), \(\mu=\mu_{y_0}\). Auf \(S_*\) gilt (13); außerhalb \(S_*\) gilt \(\mu_t=0\) identisch in \(F\), also \(\partial\mu_t=0\). Deshalb ist \((\partial\mu)\odot q=0\) koordinatenweise. Wende \(W\) an und benutze (R) zweimal:
\[
 \begin{aligned}
 0&=W((\partial\mu)\odot[a(\xi_0)\odot a(\xi_2)-a(\xi_1)\odot a(\xi_1)])\\
 &=-\xi_2(E\xi_0)^T-\xi_0(E\xi_2)^T+2\xi_1(E\xi_1)^T.
 \end{aligned}
\tag{14}
\]
Alle \(\xi_i\) sind Argumente der bereits bewiesenen bilinearen Identität (R); ihre Koordinaten werden hier nicht differenziert.

**[hergeleitet]** Wähle eine Linearform \(\ell\in X^*\) mit \(\ell(\xi_0)=1\), \(\ell(\xi_1)=\ell(\xi_2)=0\), möglich wegen der Unabhängigkeit. Linksmultiplikation von (14) mit \(\ell\) ergibt \(0=-(E\xi_2)^T\). Das widerspricht \(E\) injektiv und \(\xi_2\ne0\). Insbesondere bleibt der Widerspruch bestehen, wenn in Charakteristik 2 der mittlere Quadratterm mit Faktor 2 verschwindet. Es wird durch keine Körpercharakteristik geteilt und keine Quadratwurzel gezogen.

## 4. Kleine Handrechnung zur Reichweite

**[hergeleitet]** Die Dimensionen für \(n=5,m=6\) und für \(n=5,m=8\), bei dem die einfache Quadrikenzählung gegen den Ausgabekern nicht mehr trägt, sind:

| Größe | 5 × 2 × 6 | 5 × 2 × 8 |
|---|---:|---:|
| hypothetische Länge \(r\) | 44 | 58 |
| \(\dim\ker W\) | 14 | 18 |
| \(\dim Q\) | 8 | 10 |
| \(\rho\), \(\delta\) | 4, 0 | 4, 0 |
| notwendiges Budget \(h-l\) | 8 | 8 |
| \(s=\dim N\) | 2 | 4 |
| Zahl der Verkürzungskoordinaten \(s-2\) | 0 | 2 |
| \(\dim N'\) | 2 | 2 |
| \(\dim\mathcal B'\) | 6 | 6 |
| \(\dim\mathcal C\) | 5 | 5 |
| Mindestdimension \(\mathcal C_1,\mathcal C_2\) | 4, 3 | 4, 3 |
| Quadrikendimension | 15 | 15 |

**[hergeleitet]** Bei 526 wäre selbst die alte Zählung (15 > 14) nach Reparatur der Einbettungsidentität ausreichend. Bereits bei 527 ist sie unzureichend (15 ≤ 16), ebenso bei 528 (15 ≤ 18); die neue Verkürzung erzeugt aber weiterhin eine konkrete Quadrik. Für beliebig große \(m\) bleibt die verkürzte Zieldimension exakt \(n+1\). Dies sind nur notwendige Dimensionsrechnungen unter der hypothetischen Zerlegung, keine Beispiele tatsächlicher Verfahren. Ein Gegenmodell zur schwächeren Zählung ist nicht erforderlich, weil der Beweis nicht an dieser Zählung stehenbleibt.

## 5. Schluss und Prüfauftrag

**[hergeleitet]** Die hypothetische Länge (A) erzwingt durch (1)–(5) den gemeinsamen Kern der Dimension \(m-n+1\). Für \(m>n\) liefert seine Verkürzung (9) den engen Paarraum (11), der zusammen mit (SN) die unabhängige Dreierkette und die Quadrikenrelation (13) erzwingt. Diese widerspricht (R) durch (14). Damit schließt sich der Beweisvorschlag für alle \(m>n\ge5\) über jedem Körper. Zusammen mit der Quadrat-Datei ergibt sich vorbehaltlich der Prüfung die einheitliche Aussage für \(m\ge n\ge5\):
\[
 \boxed{R_K(\langle n,2,m\rangle)\ge(n+2)m+n-2.}
\]
Die Rechteckargumentation benutzt den Quadratbeweis nicht als Schwarzbox, sondern übernimmt seine Stern- und Ableitungsmethode. Für \(m=n\) ist \(s=1\) und der neue Zweierkern nicht verfügbar; dort gilt der frühere Quadriken-Dimensionsschluss. Für \(n=4\) liefert die verwendete Sternabschätzung nicht die nötige Gleichheit; dieser Fall wird hier nicht behandelt.

**[offen] Prüfstatus.** Keine im Text identifizierte mathematische Restlücke, aber die neue Verkürzung und der Dreierkettenabschluss sind unabhängig gegenzulesen. Besonders prüfen: (i) Yangs Gleichung (1) in der über \(F\) gewählten Normalform; (ii) exakter Sternzusatz in \(Q\) und gemeinsamer Kern; (iii) Rang der Verkürzungsprojektion gleichzeitig auf \(N\) und \(Y\), einschließlich \(s=2\); (iv) Wahl von \(y_0\) mit vollem Träger relativ zu \(N'\), die Injektivität der Einschränkung \(X\to\mathcal C\) und (12); (v) die beiden Kodimensionen im Dreierkettenlemma und das Diagonalspektrum über \(K(z)\); (vi) die Ableitungsidentität bei nur injektivem \(E\), insbesondere \(\partial\mu_t=0\) für identisch verschwindende Koordinaten und die bilineare Fortsetzung auf die \(\xi_i\). Keine Prioritätsaussage, keine Formalisierung und kein Statuswechsel aus diesem Auftrag.
