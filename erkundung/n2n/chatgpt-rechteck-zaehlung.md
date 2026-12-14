Außerhalb der Stufen, ungeprüft, kein Status.

# Rechteckige Formate: ein Produkt über Yangs Untergrenze

**[hergeleitet] Ergebnis.** Für jeden Körper \(K\) gilt

\[
 R_K(\langle n,2,m\rangle)\ge (n+2)m+n-2
\]

in den beiden verlangten Bereichen (a) \(n=5,m=6\) und (b) \(n\ge6,\ n\le m<(n^2-n+2)/2\). Alle vier Hinweise des Begleitchats tragen. Der Quadratbeweis lässt sich ohne Surjektivität von \(E:X\to Y\) und ohne die Voraussetzung \(\mu_t\ne0\) für alle \(t\) abschließen. Entscheidend sind die Surjektivität von \(E^T\), das identische Verschwinden der Ableitungen der Nullgewichte im Funktionenkörper und der volle Spann der *aktiven* Koeffizienten. Kein Abbruch erforderlich.

**[übernommen] Quellen und Lesestand.** `Justus42/matmul-rank-n2m`, `main`, fixiert auf Commit [`5f6fcc38fbed65b09b76869812616f530040e0a7`](https://github.com/Justus42/matmul-rank-n2m/commit/5f6fcc38fbed65b09b76869812616f530040e0a7). Gelesen: [`erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md`](https://github.com/Justus42/matmul-rank-n2m/blob/5f6fcc38fbed65b09b76869812616f530040e0a7/erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md), Blob `5cf2427e7c33b3e574dc05b2360ee7864392ff5e` (im Folgenden Quadratbeweis); Jason Yang, [arXiv:2609.14393v3](https://arxiv.org/html/2609.14393v3), Fassung vom 12.10.2026, Satz 2, Lemmas 6, 10, 11 und Gleichung (1). Die HTML-Fassung wurde direkt gelesen. Der Beweis unten überprüft die für das Rechteck benötigten Dimensionsschritte und schreibt den Rückkehrabschluss vollständig aus.

**[hergeleitet] Arbeitsumfang.** Nur gelesen, keine Repo-Änderung, kein Lean, keine numerische Suche. Alle Rechnungen sind symbolisch. Die beiden verlangten Testformate werden ausdrücklich durchgerechnet. Die gemeinsame-Kern-Methode wird nicht auf weitere Formate ausgeweitet, außer wo die allgemeine Dimensionsrechnung ohnehin gilt.

## 1. Normalform über dem Funktionenkörper

**[übernommen]** Yangs Satz 2 gibt für \(m\ge n\ge4\) die Untergrenze \((n+2)m+n-3\). Zum Beweis der Verbesserung um eins genügt daher der Ausschluss einer Zerlegung der Länge

\[
 r=(n+2)m+n-3.\tag{A}
\]

**[hergeleitet]** Angenommen, eine solche Zerlegung existiert:

\[
 AB=\sum_{t=1}^r\alpha_t(A)\beta_t(B)C_t.
\]

Kein Faktor ist null, da andernfalls ein Term gestrichen werden könnte, im Widerspruch zu Yangs Untergrenze. Erweitere nach \(F=K(z)\) mit transzendentem \(z\). Die ursprünglichen Faktoren bleiben über \(K\) definiert. Setze \(X=F^n,\ Y=F^m\), \(p=(1,z)\), \(v=(-z,1)^T\), und

\[
 a(x)_t=\alpha_t(xp),\qquad b(y)_t=\beta_t(vy^T),\qquad
 W(c)=\sum_t c_t C_t,\qquad \Psi(x,y)=a(x)\odot b(y).
\]

Dabei bezeichnet \(\odot\) das koordinatenweise Produkt. Für jede innere Zeile \(q\) und innere Spalte \(w\) gilt die Brent-Identität

\[
 W((\alpha_t(xq)\beta_t(wy^T))_t)=(qw)xy^T.\tag{B}
\]

Insbesondere \(W\Psi=0\), da \(pv=0\). Die Matrixeinheiten liegen im Bild von \(W\), also ist \(W\) surjektiv auf \(F^{n\times m}\). Setze \(P=\operatorname{span}_F\{\Psi(x,y):x\in X,y\in Y\}\). Damit

\[
 P\subseteq\ker W,\qquad \dim\ker W=r-nm=2m+n-3.\tag{C}
\]

**[hergeleitet] Starke Normalisierung für genau dieses \(p\).** Für jedes nichtnull \(B\in F^{2\times m}\) sei \(S\) der Träger von \((\beta_t(B))_t\). Wähle eine Zeile \(q\in F^{1\times2}\) mit \(qB\ne0\). Die Abbildung \(x\mapsto(\alpha_t(xq))_{t\in S}\) ist injektiv: Ein Kernelement würde über (B) das Produkt \(x(qB)=0\) ergeben. Also existiert ein nichtnull \(n\times n\)-Minor der Matrix der entsprechenden Abbildung für eine variable innere Zeile \((u_1,u_2)\). Dieser Minor ist ein homogenes Polynom über \(K\), und die Substitution \((1,z)\) lässt es nicht verschwinden. Das Argument gilt für jeden vorkommenden Träger, auch wenn \(B\) selbst von \(z\) abhängt. Daher ist für alle \(B\ne0\) die Abbildung \(x\mapsto(\alpha_t(xp)\beta_t(B))_t\) injektiv. Insbesondere

\[
 \Psi(x,y)\ne0\quad(x\ne0,\ y\ne0).\tag{SN}
\]

Das liefert beide benötigten Injektivitäten von \(\Psi\) bei Fixierung eines nichtnull Arguments. Kein algebraischer Abschluss und keine Einschränkung der Charakteristik sind nötig.

**[hergeleitet]** Jedes \(a_t,b_t\) ist eine nichtnull Linearform, da die ursprünglichen Faktoren nichtnull sind und \(z\) transzendent ist. Wähle über dem unendlichen Körper \(F\) ein \(x_0\) mit allen \(a(x_0)_t\ne0\), ergänze zur Basis \(x_0,\dots,x_{n-1}\) von \(X\), und setze \(f_i(y)=\Psi(x_i,y)\), \(J=f_0(Y)\). Dann \(\dim J=m\). Für die Anwendung von Yangs Gleichung (1) ist dies seine Normalform: Mit \(S_X=(x_0,\dots,x_{n-1})\) und \(T=\begin{pmatrix}1&-z\\0&1\end{pmatrix}\) transformiere die Faktoren durch

\[
 \alpha'_t(A)=\alpha_t(S_X A T^{-1}),\quad
 \beta'_t(B)=\beta_t(TB),\quad C'_t=S_X^{-1}C_t.
\]

Die erste innere Spalte links und die zweite innere Zeile rechts geben genau \(a(S_X x)\) und \(b(y)\); die erste Bezugsdiagonale ist invertierbar und (SN) bleibt in Yangs starker Form erhalten. Der Ausgabekern ändert sich nicht. Die Ableitungen in §4 werden ausdrücklich an der ursprünglichen, nicht der transformierten Zerlegung gebildet.

## 2. Gleichheit im Sternbudget (Hinweis 1)

**[übernommen / hergeleitet]** Setze \(d=n-1\), \(U=Y\), \(V=\ker W/J\), \(F_i=f_i\bmod J\) für \(1\le i\le d\), und

\[
 L:U^d\to V,\quad L(u)=\sum_iF_i(u_i),\qquad
 H:U^{\wedge d}\to V^d,\quad H(C)_i=\sum_j F_j(c_{ij}).
\]

Hier bedeutet \(U^{\wedge d}\) die Matrizen mit Nulldiagonale und \(c_{ji}=-c_{ij}\), ausdrücklich auch in Charakteristik 2. Schreibe \(l=\operatorname{rk}L\), \(h=\operatorname{rk}H\) und \(\rho=\max_{\gamma\in F^d}\operatorname{rk}(\sum_i\gamma_iF_i)\). Wegen der Definition von \(P\) gilt

\[
 \dim U=m,\quad\dim V=m+n-3,\quad\dim P=m+l,\quad \rho\le l\le m+n-3.\tag{1a}
\]

Yangs Gl. (1), die aus seinem Lemma 10 folgt, ist hier

\[
 (n-1)m+h\le l+(n-1)(m+n-3).
\]

Also gilt genau das behauptete, von \(m\) unabhängige Budget

\[
 h-l\le(n-1)(n-3).\tag{1}
\]

**[hergeleitet]** Zur Kontrolle der Anwendung von Lemma 10: In der transformierten Normalform sei \(D(A)\) die Diagonalmatrix der \(\alpha'_t(A)\), \(\mathcal B(B)=(\beta'_t(B))_t\), \(W'\) die transformierte Ausgabe. Für \(u\) in der zweiten inneren Zeile setze \(g(u)=D(e_{0,1})\mathcal B(u)-D(e_{0,0})\mathcal B(e_{0,1}u)\). Die Matrixeinheiten haben hier jeweils die passende Form; die Indizes beginnen bei 0. Dann \(g(u)\in\ker W'\). Der Kern der Abbildung mit Ausgängen \(L(u)\) und \((-g(u_i)+\sum_j f_j(c_{ij}))\bmod J\) ist genau \(0\oplus\ker H\): Multipliziere die erste Ausgangsrelation mit \(D(e_{0,1})\) und die weiteren mit \(D(e_{i,0})\), summiere. Die alternierenden Beiträge heben sich wegen kommutierender Diagonalen und Nulldiagonale auf. Nach Ausklammern der invertierbaren Diagonale \(D(e_{0,0})\) und Anwendung von \(W'\) bleibt \(\sum_{i=1}^{n-1}e_{i,1}u_i\in e_{0,1}U\). Die Zeilenträger sind disjunkt; daher \(u_i=0\) für alle \(i\). Dann verbleibt genau \(H(C)=0\). Die Dimensionsrechnung ergibt (1). Kein Schritt verlangt \(m=n\).

**[hergeleitet] Untergrenze für \(\rho\).** Wähle \(n-1\) Koordinaten, auf die \(J\) surjektiv projiziert; möglich, da \(\dim J=m\ge n-1\). Es gibt ein \(x\ne0\), dessen \(a(x)\) in diesen \(n-1\) Koordinaten verschwindet. Nach (SN) hat \(\Psi(x,Y)\) Dimension \(m\) und liegt im Kern dieser Projektion. Sein Schnitt mit \(J\) hat also höchstens Dimension \(m-(n-1)\). Die Quotientenabbildung \(y\mapsto\Psi(x,y)\bmod J\) hat Rang mindestens \(n-1\); sie ist eine Linearkombination der \(F_i\). Daher

\[
 \rho\ge n-1.\tag{2}
\]

**[hergeleitet] Exakter Stern.** Wähle die Basis hinter \(x_0\) so, dass \(\operatorname{rk}F_1=\rho\); (1) gilt in dieser Basis erneut. Setze \(I=\operatorname{im}F_1\), \(N=\ker F_1\) und \(\delta=\dim\sum_{j=2}^dF_j(N)\). Der Stern \(\Gamma\subset U^{\wedge d}\) hat nur die freien Einträge \(c_{1j}=u_j\), \(c_{j1}=-u_j\) für \(j\ge2\). Also

\[
 H(\Gamma)=\{(\sum_{j=2}^d F_j u_j,-F_1u_2,\ldots,-F_1u_d)\}.
\]

Die Projektion auf die hinteren Komponenten hat Bild \(I^{d-1}\); ihr Kern innerhalb des Sternbildes ist die erste Komponente \(\sum_{j=2}^dF_j(N)\). Daher

\[
 \dim H(\Gamma)=(n-2)\rho+\delta.\tag{3}
\]

Wichtig: \(\delta\) wird in \(V\) gemessen, nicht modulo \(I\).

**[hergeleitet]** Projiziere das gesamte Bild von \(H\) auf die hinteren Komponenten modulo \(I\). Das Sternbild verschwindet; das projizierte Bild ist genau die alternierende Augmentation \(\bar H\) von \(\bar L(u_2,\ldots,u_d)=\sum_{j=2}^d(F_j(u_j)\bmod I)\). Denn die Einträge der ersten Zeile und Spalte tragen nach der Projektion nichts bei, und jede alternierende Restmatrix kann mit Nullen erweitert werden. Es gilt \(\operatorname{rk}\bar L=l-\rho\). Yangs Lemma 11 liefert bei \(d-1=n-2\) Komponenten

\[
 \operatorname{rk}\bar H\ge\frac{n-3}{2}(l-\rho).
\]

**[übernommen / hergeleitet]** Die verwendete Augmentationsabschätzung ist charakteristikunabhängig: Bei \(k\) Komponenten ist die Abbildung zweier alternierender Matrizen \((C,C')\mapsto(C_{i,:}+C'_{i+1,:})_{1\le i<k}\) ein Isomorphismus auf \(k-1\) beliebige Zeilen. Bei verschwindendem Bild ergibt die Alternierung \(c_{ij}=c_{i+1,j-1}\) für \(i<j\) mit \(j-i\ge2\); die Diagonale und die benachbarten Einträge verschwinden (letztere aus \(c'_{i+1,i+1}=0\)). Induktion über den Abstand ergibt \(C=0\); danach \(C'=0\). Die Dimensionen sind gleich. Zeilenweise Anwendung der zugrunde liegenden linearen Abbildung liefert deshalb \(2\operatorname{rk}\bar H\ge(k-1)\operatorname{rk}\bar L\). Das Halbieren betrifft nur ganze Rangzahlen. Damit ist auch die in der HTML-Fassung von Lemma 11 typographisch uneinheitliche erste Formel eindeutig interpretiert.

**[hergeleitet]** Rang-Nullität und (3) geben

\[
 h-l\ge(n-3)\rho+\delta+\frac{n-5}{2}(l-\rho).\tag{4}
\]

Mit (1) und (2) folgt

\[
 0\ge(n-3)(\rho-(n-1))+\delta+\frac{n-5}{2}(l-\rho)\ge0
\]

für \(n\ge5\). Alle Summanden sind nichtnegativ. Somit

\[
 \boxed{\rho=n-1,\quad\delta=0,\quad h-l=(n-1)(n-3).}\tag{5}
\]

Für \(n\ge6\) kommt zwingend \(l=\rho=n-1\) hinzu, und folglich

\[
 \boxed{\dim P=m+n-1\quad(n\ge6).}\tag{6}
\]

Weil \(\delta=0\), verschwindet jedes \(F_j\) auf \(N\); wegen \(N=\ker F_1\) ist also

\[
 N=\bigcap_{i=1}^{n-1}\ker F_i,\qquad \dim N=m-n+1\ge1.\tag{7}
\]

Hinweis 1 trägt vollständig. Der gemeinsame Kern muss im Rechteck nicht eindimensional sein. Für den Abschluss wird nur ein nichtnull Vektor benötigt.

## 3. Gemeinsamer Kern, injektives E und aktive Gewichte (Hinweis 2)

**[hergeleitet]** Wähle \(0\ne y_*\in N\) über \(F\). Dann \(\Psi(X,y_*)\subseteq J\), da alle Basisbilder in \(J\) liegen. Nach (SN) ist \(x\mapsto\Psi(x,y_*)\) injektiv und sein Bild hat Dimension \(n\), während \(J\) Dimension \(m\) hat. Im echten Rechteck ist die Inklusion daher strikt. Die Abbildung \(f_0:Y\to J\) ist ein Isomorphismus *auf J*, sodass

\[
 E=f_0^{-1}\circ\Psi(\cdot,y_*):X\longrightarrow Y
\]

wohldefiniert und injektiv ist. Im Rechteck ist \(E\) keine surjektive Abbildung. In den ursprünglichen Standardbasen ist \(E\) eine \(m\times n\)-Matrix über \(F\) von Rang \(n\). Koordinatenweise folgt

\[
 a(x_0)_t b(Ex)_t=b(y_*)_t a(x)_t,
 \qquad \mu_t=\frac{b(y_*)_t}{a(x_0)_t},
 \qquad b(Ex)=\mu\odot a(x).\tag{8}
\]

Die Division ist zulässig; der Zähler kann null sein. Anders als im Quadrat ist nicht bewiesen, dass alle \(\mu_t\ne0\). Alle Einträge von \(E\) und \(\mu\) gehören zu \(F=K(z)\), weil die Kernwahl und die Inversion auf \(J\) lineare Algebra über \(F\) sind. Insbesondere ist keine Ableitung über eine inseparable Erweiterung erforderlich.

**[hergeleitet] Aktiver Spann (für Hinweis 3).** Schreibe \(a(x)_t=A_t^Tx\), \(A_t\in F^n\), und sei \(S_*=\{t:\mu_t\ne0\}\). Die Abbildung \(x\mapsto\Psi(x,y_*)\) ist injektiv und hat außerhalb \(S_*\) nur Nullkoordinaten, denn \(a(x_0)_t\ne0\) und \(\mu_t=0\) genau dann, wenn \(b(y_*)_t=0\). Auf \(S_*\) sind ihre Zeilen nichtnull skalierte Zeilen \(A_t^T\). Somit

\[
 \boxed{\operatorname{span}_F\{A_t:t\in S_*\}=F^n.}\tag{9}
\]

Dies ersetzt die im Quadrat aus vollem Träger gewonnene Spannbedingung. Hinweis 2 trägt; die Nichtnullheit aller Gewichte ist weder erforderlich noch als Folgerung benutzt.

## 4. Polare Rückkehr mit Rechteckmatrix (Hinweis 3)

**[hergeleitet]** Benutze die formale Ableitung \(D=d/dz\) auf \(F\). Bezeichne mit \(\dot a(x)_t=\alpha_t(xDp)\), \(\dot b(y)_t=\beta_t((Dv)y^T)\) die Ableitungen der Koeffizientenmatrizen, nicht der Argumente. Weil die ursprünglichen Zerlegungsfaktoren über \(K\) definiert sind und \((Dp)v=1,\ p(Dv)=-1\), folgt aus (B) in jeder Charakteristik

\[
 W(a(x)\odot b(y))=0,\quad
 W(\dot a(x)\odot b(y))=xy^T,\quad
 W(a(x)\odot\dot b(y))=-xy^T.\tag{10}
\]

**[hergeleitet]** Differenziere (8) für konstantes \(x\in K^n\):

\[
 \dot b(Ex)+b((DE)x)=(D\mu)\odot a(x)+\mu\odot\dot a(x).
\]

Multipliziere mit \(a(x')\) und wende \(W\) an. Links ergibt (10) den Wert \(-x'(Ex)^T\), da der zweite Term in \(\ker W\) liegt. Der letzte Term rechts ergibt mittels (8) und (10) den Wert \(x(Ex')^T\). Also

\[
 W((D\mu)\odot a(x)\odot a(x'))=-\big[x'(Ex)^T+x(Ex')^T\big].\tag{11}
\]

Beide Seiten sind \(F\)-bilinear in \(x,x'\), sodass die Identität auf alle \(x,x'\in F^n\) erweitert wird. Die Ausgabe hat Größe \(n\times m\); keinerlei Invertierbarkeit von \(E\) oder der Gewichte wurde vorausgesetzt. Auch in Charakteristik 2 gilt (11), mit dem dort üblichen Vorzeichen.

**[hergeleitet] Nullgewichte.** Wenn \(\mu_t=0\), bedeutet das Gleichheit mit dem Nullelement von \(K(z)\), nicht Verschwinden nur bei einem spezialisierten \(z\). Daher zwingend \(D\mu_t=0\). Umgekehrt wird keine Implikation behauptet. Insbesondere bleibt diese Aussage bei positiver Charakteristik gültig, auch wenn dort nichtnull Konstanten der Ableitung existieren, die nicht in \(K\) liegen.

## 5. Der Quadrikenabschluss (Hinweise 3 und 4)

**[hergeleitet]** Sei \(\mathcal Q_2\) der Raum homogener quadratischer Polynome in \(n\) Variablen über \(F\), von Dimension \(n(n+1)/2\) in jeder Charakteristik. Betrachte die lineare Abbildung

\[
 \Theta:\mathcal Q_2\to F^r,\qquad q\longmapsto(\mu_t q(A_t))_t.
\]

Ein Monom \(X_iX_j\) wird auf \(a(e_i)\odot b(Ee_j)=\Psi(e_i,Ee_j)\) abgebildet. Deshalb \(\operatorname{im}\Theta\subseteq P\subseteq\ker W\). Wenn \(n(n+1)/2>\dim P\) (oder schon \(>\dim\ker W\)), existiert eine nichtnull Quadrik \(q\in\ker\Theta\).

**[hergeleitet]** Wir zeigen zunächst unabhängig von der Zählung, dass \(\Theta\) injektiv sein muss. Sei \(q\in\ker\Theta\). Dann \(q(A_t)=0\) für \(t\in S_*\). Für \(t\notin S_*\) ist dagegen \(D\mu_t=0\). In beiden Fällen folgt

\[
 (D\mu_t)q(A_t)=0\quad\text{für jedes }t.\tag{12}
\]

Dies ist keine Differentiation der Gleichung \(\mu_t q(A_t)=0\); es ist eine punktweise Fallunterscheidung im Funktionenkörper. Die Koeffizienten der Quadrik dürfen von \(z\) abhängen.

**[hergeleitet]** Schreibe eindeutig \(q(X)=\sum_{i\le j}Q_{ij}X_iX_j\) mit oberer Dreiecksmatrix \(Q\in F^{n\times n}\) und \(Q_{ij}=0\) für \(i>j\). Aus (12) und (11) mit den Standardbasisvektoren ergibt sich

\[
\begin{aligned}
 0&=W(((D\mu_t)q(A_t))_t)\\
  &=\sum_{i\le j}Q_{ij}W((D\mu)\odot a(e_i)\odot a(e_j))\\
  &=-\sum_{i\le j}Q_{ij}(e_j e_i^T+e_i e_j^T)E^T\\
  &=-(Q+Q^T)E^T.
\end{aligned}\tag{13}
\]

Die rechte Seite ist \(n\times m\). Weil \(\operatorname{rk}E=n\), ist \(E^T:F^m\to F^n\) surjektiv. Somit hat \(E^T\) eine Rechtsinverse \(R\in F^{m\times n}\) mit \(E^TR=I_n\), und (13) liefert

\[
 Q+Q^T=0.\tag{14}
\]

Es ist ausdrücklich die Rechtsinverse von \(E^T\), nicht eine zweiseitige Inverse von \(E\), die benutzt wird. In der oberen Dreiecksdarstellung verschwinden deshalb alle gemischten Koeffizienten \(Q_{ij}\) für \(i<j\).

**[hergeleitet] Charakteristik ungleich 2.** Die Diagonalgleichungen \(2Q_{ii}=0\) liefern \(Q_{ii}=0\), also \(q=0\).

**[hergeleitet] Charakteristik 2.** Es verbleibt \(q(X)=\sum_i Q_{ii}X_i^2\). Diese Quadrik ist additiv und erfüllt \(q(cx)=c^2q(x)\). Nach (9) spannen die aktiven \(A_t\) den gesamten Raum auf, und auf diesen gilt \(q(A_t)=0\). Für jedes \(x=\sum_{t\in S_*}c_tA_t\) folgt daher \(q(x)=\sum_{t\in S_*}c_t^2q(A_t)=0\). Insbesondere ist \(Q_{ii}=q(e_i)=0\). Auch hier \(q=0\), ohne Perfektheit oder Quadratwurzeln.

**[hergeleitet]** Damit ist \(\Theta\) injektiv. Der eigentliche strukturelle Abschluss in beiden Charakteristiken lautet also

\[
 \boxed{\frac{n(n+1)}2\le\dim P\le\dim\ker W.}\tag{15}
\]

Diese notwendige Bedingung wurde aus der hypothetischen Yang-Gleichheitszerlegung hergeleitet. Sie ist keine allgemeine Rangschranke für beliebige Zerlegungen ohne gemeinsamen Kern. Hinweis 3 trägt vollständig.

## 6. Zählung und beide Testformate (Hinweis 4)

**[hergeleitet] (a) n=5, m=6.** Angenommen \(r=7\cdot6+2=44\). Dann \(\dim\ker W=44-30=14=2m+2\). Es gibt 15 quadratische Monome. (15) fordert \(15\le\dim P\le14\), Widerspruch. Daher

\[
 \boxed{R_K(\langle5,2,6\rangle)\ge45.}
\]

**[hergeleitet] (b) n≥6.** Wegen (6) und (15) müsste gelten

\[
 \frac{n(n+1)}2\le m+n-1
 \quad\Longleftrightarrow\quad
 m\ge\frac{n^2-n+2}{2}.
\]

Das widerspricht genau der verlangten strikten Obergrenze für \(m\). Also

\[
 \boxed{R_K(\langle n,2,m\rangle)\ge(n+2)m+n-2
 \quad(n\ge6,\ n\le m<(n^2-n+2)/2).}
\]

**[hergeleitet]** Die konkreten Prüfprofile, jeweils unter der widerlegten Annahme (A):

| Größe | n=5, m=6 | n=6, m=15 |
|---|---:|---:|
| hypothetisches r | 44 | 123 |
| nm | 30 | 90 |
| dim ker W | 14 | 33 |
| dim J | 6 | 15 |
| dim V | 8 | 18 |
| h−l | 8 | 15 |
| ρ | 4 | 5 |
| δ | 0 | 0 |
| l | 4 bis 8 | 5 |
| h | l+8 | 20 |
| dim N | 2 | 10 |
| dim P | 6+l ≤14 | 20 |
| E: Matrixgröße und Rang | 6×5, Rang 5 | 15×6, Rang 6 |
| Eᵀ: Dimension des Kerns | 1 | 9 |
| Quadrikendimension | 15 | 21 |
| Defizit gegenüber dim P | mindestens 1 | 1 |
| bewiesene Untergrenze | 45 | 124 |

Die Wertebereiche sind notwendige Budgetprofile vor dem Widerspruch, nicht als realisierbar behauptet. Für \(n=6,m=15\) ist die strikte Schwelle \(m<16\) erfüllt, und erst die stärkere Schranke über \(P\) liefert den Abschluss (21 ist nicht größer als 33). Hinweis 4 trägt.

## 7. Vollständiger Abgleich mit den dimensionsabhängigen Schritten des Quadratbeweises

**[hergeleitet]** Die folgende Tabelle folgt den Abschnitten des gelesenen Quadratbeweises. Sie trennt bloße numerische Änderungen von den Stellen, an denen die Gleichheit der beiden äußeren Dimensionen wirklich verwendet wird.

| Quadratbeweis | Verwendung der Dimensionen dort | Ersatz im Rechteck |
|---|---|---|
| §1.1, Zerlegungslänge und Ausgabekern (A),(B) | r=n²+3n−3; Ausgabe n×n, Kern 3n−3 | r=(n+2)m+n−3; Ausgabe n×m, Kern 2m+n−3 |
| §1.1, Normalform und Basiswahl | X,Y beide n-dimensional; dim J=n | X hat Dimension n, Y und J haben Dimension m. Die Träger-Minoren bleiben n×n. Innere Transformation unverändert. |
| §1.2, (C) und (1) | dim U=n, dim Quotient=2n−3, dim P=n+l | m, m+n−3, m+l. Die Subtraktion im Rangbudget beseitigt m exakt. |
| §1.2, ρ-Untergrenze | n−1 unabhängige Koordinaten von J; dim Ψ(x,Y)=n | m≥n−1 genügt für die Projektion; dim Ψ(x,Y)=m. Der Quotientenrang bleibt ≥n−1. |
| §1.3, Stern und Restprojektion | n−1 Komponenten; U hat Dimension n | Komponentenzahl unverändert; Rang-Nullität und Lemma 11 gelten für jedes U. Die δ-Definition bleibt unverändert. |
| §1.4, Gleichheit und Profil | l≤2n−3; für n≥6 dim P=2n−1 | l≤m+n−3; für n≥6 dim P=m+n−1. ρ, δ und h−l bleiben gleich. |
| §1.4, (6), gemeinsamer Kern | dim N=n−(n−1)=1 | dim N=m−n+1; nur Existenz eines nichtnull y* nötig. |
| §2.1, (7), **Bildgleichheit** | Gleichheit der Dimensionen n erzwingt Ψ(X,y*)=J | Nur Inklusion; im echten Rechteck strikt. |
| §2.1, **voller Träger** | Bildgleichheit überträgt den vollen Träger von J auf Ψ(X,y*), also μ_t≠0 für alle t | Nicht übernommen. μ darf Nullen haben; aktiver Spann folgt direkt aus (SN), (9). |
| §2.1, **Isomorphismus E** | E:X→Y bijektiv wegen gleicher Dimensionen | E ist injektiv; f₀⁻¹ ist nur auf J definiert. (8) braucht nicht mehr. |
| §2.2, Rückkehr (8),(9) | Ausgabe n×n, E quadratisch | Ausgabe n×m, E ist m×n. Ableitung, Leibnizregel, Vorzeichen und Bilinearität bleiben unverändert. |
| §2.3, (10), Quadrikenzählung | n(n+1)/2 > 3n−3 | Im Fall (a) 15>14; im Fall (b) n(n+1)/2>m+n−1=dim P. |
| §2.3, (11), **Entfernen der Gewichte** | μ_t≠0 für alle t ⇒ q(A_t)=0 für alle t | Nur auf S*; auf dem Komplement Dμ_t=0. Beide liefern (12). |
| §2.4, (12), **Invertierbarkeit** | (Q+Qᵀ)Eᵀ=0 und E invertierbar | Eᵀ surjektiv; Multiplikation mit einer Rechtsinversen reicht. |
| §2.4, **Spann in Charakteristik 2** | alle A_t spannen F^n und q verschwindet auf allen | die aktiven A_t spannen F^n per (SN); q verschwindet auf ihnen. Additivität reicht wie zuvor. |
| §3, Abgleich 525 und historische Transposition | Quadratische Symmetrie / zweite Sicht im Hintergrund | Keine Transpositionsidentifikation, keine 424-Kubiken, keine neue Voraussetzung. |
| §4, offener Rechteckabsatz | benennt fehlende Bildgleichheit, Träger und neues Kernbudget | Alle drei Barrieren in §§3–6 ersetzt. |

**[hergeleitet]** Die wesentlichen Reparaturen sind also (i) Inklusion statt Bildgleichheit, (ii) injektives E statt Isomorphismus, (iii) Nullgewichte über ihre identisch verschwindende Ableitung, (iv) aktiver Spann statt voller Träger und (v) die neue Quadrikenzählung. Die übrigen Änderungen sind Rang- und Größenanpassungen. Es ist an keiner Stelle nötig, die hypothetische Zerlegung zu transponieren oder E, x₀ oder y* unabhängig von z zu wählen.

## 8. Schluss und Prüfstatus

**[hergeleitet]** Für beide Zielbereiche ist die Existenz einer Zerlegung der Länge (A) widerlegt. Yangs Satz 2 und Ganzzahligkeit des Rangs geben die behauptete Verbesserung über jedem Körper. Alle Argumente bleiben für endliche Körper und Charakteristik 2 gültig, da eine Zerlegung über K auch über K(z) existierte. Die Abbruchregel wurde geprüft und nicht ausgelöst.

**[offen]** Der Beweis ist noch nicht unabhängig gegengelesen oder formalisiert. Die kritischen Kontrollstellen sind (5), (9), (12) und die Rechtsinverse in (13)–(14). Keine mathematische Lücke innerhalb des verlangten Bereichs identifiziert. Bei n≥6 und m=(n²−n+2)/2 wird die Zählung zur Gleichheit, nicht zum Widerspruch; für größere m liefert sie ebenfalls keinen Ausschluss. Für n=5, m≥7 reicht das verwendete grobe Kernbudget nicht. Das sind Grenzen dieses Beweises, keine Gegenbeispiele zur Rangbehauptung. Keine Prioritätsrecherche, keine Aussage zum exakten Rang, keine Statusänderung.
