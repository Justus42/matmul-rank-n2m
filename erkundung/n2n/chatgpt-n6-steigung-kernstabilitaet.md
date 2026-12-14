Außerhalb der Stufen, ungeprüft, kein Status.

# n = 6: Kernstabilität, Steigung über festen endlichen Körpern und die offene universelle Brücke

**Arbeitsstand:** 14.12.2026. Nur gelesen; kein Lean, keine Repo-Änderung. Alle Rechnungen unten sind symbolische Handrechnungen. Keine Suche nach einzelnen Rängen.

**Lesestand:** `Justus42/matmul-rank-n2m`, `main`, fixiert auf [`3194e91556983249d6e1b5cb6834eaae0f3d74cb`](https://github.com/Justus42/matmul-rank-n2m/commit/3194e91556983249d6e1b5cb6834eaae0f3d74cb) (Merge PR #1141). Gelesen: [chatgpt-allgemeiner-gemeinsamer-kern.md](https://github.com/Justus42/matmul-rank-n2m/blob/3194e91556983249d6e1b5cb6834eaae0f3d74cb/erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md), [chatgpt-rechteck-dreierkette.md](https://github.com/Justus42/matmul-rank-n2m/blob/3194e91556983249d6e1b5cb6834eaae0f3d74cb/erkundung/n2n/chatgpt-rechteck-dreierkette.md), Jason Yang, [arXiv:2609.14393v3](https://arxiv.org/html/2609.14393v3), insbesondere Satz 2, Lemmata 6, 10, 11, 13, 14 und Gleichung (1).

## 0. Ergebnis und genaue Reichweite

**[hergeleitet, ungeprüfter Beweisvorschlag]** Für jeden festen endlichen Körper \(K=\mathbb F_q\) und jedes \(m\ge6\) gilt

\[
 \boxed{R_{\mathbb F_q}(\langle6,2,m\rangle)\ge
 \left\lceil\left(8+\frac{3}{5q^3}\right)m\right\rceil.}
\tag{S}
\]

Insbesondere erhält man über \(\mathbb F_2\) die Steigung \(323/40=8{,}075\), über \(\mathbb F_3\) die Steigung \(361/45=8{,}02222\ldots\). Die Schranke benutzt die Anzahl möglicher rationaler Quotienten zweier linker Auswertungen über dem festen endlichen Grundkörper und nicht eine charakterspezifische Vorzeichenidentität. Sie gilt auch für Zerlegungen über Erweiterungskörpern, sofern alle linken Koeffizientenformen bis auf Skalar in einem festen \(\mathbb F_q\) definiert sind. Ohne diese Zusatzannahme folgt keine gleichmäßige Schranke für Erweiterungen.

**[hergeleitet]** Die Defektbilanz bei \(r=8m+3+b\) erzwingt weiterhin einen großen gemeinsamen Kern \(D\), mit

\[
 \operatorname{codim}D\le \frac{25}{4}(r-8m).
\]

Der lokale Rückkehrschluss lässt sich sogar gegenüber der vorgeschlagenen Dreierkette verschärfen: Für zwei unabhängige \(y_0,y_1\in D\) müssen die Bilder der beiden zugehörigen Einbettungen höchstens eindimensional schneiden. In der Notation des Auftrags ist also \(\dim(\mathcal C+M\mathcal C)\ge11\); bereits eine obere Schranke 10 wäre ein Widerspruch. Der Schluss gilt in jeder Charakteristik.

**[offen]** Eine von \(K\) unabhängige positive Steigungsverbesserung ist nicht bewiesen. Die statischen Sternränge, die große gemeinsame Kerndimension und selbst der lokale Quadrikenausschluss erlauben Profile mit \(b=\lfloor\sqrt m\rfloor\) (explizites Auswertungsmodell in §5). Dieses Modell ist keine bilineare Zerlegung und erfüllt ausdrücklich nicht die vollständigen Brent-Rückkehridentitäten. §6 formuliert zwei quantitative Brücken mit expliziter Steigungsfolge. Die Abbruchregel wird nach den beiden Routen (gemeinsamer Kern/Quadriken und Spektralkette) für die universelle Aussage angewandt.

## 1. Normalform und Defektbilanz

Sei \(K\) beliebig und \(r\) die Länge einer minimalen Zerlegung

\[
 AB=\sum_{t=1}^r\alpha_t(A)\beta_t(B)C_t.
\]

Wir nehmen \(m\ge6\) an; Yangs Satz 2 ergibt \(r\ge8m+3\). Schreibe \(r=8m+3+b\), \(b\ge0\), und zusätzlich \(e=r-8m=3+b\). Minimalität erlaubt, Nullterme auszuschließen. Setze \(F=K(z)\), \(X=F^6\), \(Y=F^m\), \(p=(1,z)\), \(v=(-z,1)^T\),

\[
 a(x)_t=\alpha_t(xp),\quad b(y)_t=\beta_t(vy^T),\quad W(c)=\sum_t c_t C_t,\quad \Psi(x,y)=a(x)\odot b(y).
\]

Hier bezeichnet \(b(y)\) die Auswertung, während der unargumentierte Buchstabe \(b\) den ganzzahligen Überschuss meint. \(\odot\) ist koordinatenweise Multiplikation. Die Faktoren der ursprünglichen Zerlegung sind konstant bezüglich \(z\). Aus der Zerlegung folgen, für beliebige innere Zeile \(q_0\) und Spalte \(w_0\),

\[
 W((\alpha_t(xq_0)\beta_t(w_0y^T))_t)=(q_0w_0)xy^T.
\tag{B}
\]

Insbesondere ist \(W\Psi=0\), und \(W\) ist surjektiv auf \(F^{6\times m}\). Also \(\dim\ker W=2m+e\).

### 1.1 Starke Normalisierung über F

Für jedes nichtnull \(B\in F^{2\times m}\) sei \(I_B\) der Träger seiner \(\beta\)-Auswertungen. Wähle eine innere Zeile \(q_0\) mit \(q_0B\ne0\). Die Zerlegungsidentität erzwingt die Injektivität von \(x\mapsto(\alpha_t(xq_0))_{t\in I_B}\). Mindestens ein 6×6-Minor der entsprechenden Matrix in einer variablen inneren Zeile ist ein nichtnull homogenes Polynom über \(K\). Es bleibt bei \((1,z)\) nichtnull. Dieses Argument gilt gleichzeitig für alle Träger, auch wenn sie erst über \(F\) realisiert werden. Daher

\[
 \Psi(x,y)\ne0\qquad(x\ne0,\ y\ne0).
\tag{SN}
\]

Tatsächlich gilt die stärkere Aussage für beliebiges nichtnull \(B\). Da alle \(\alpha_t\ne0\) sind, ist jede \(a_t\) eine nichtnull Linearform. Wähle \(x_0\in X\) so, dass \(a(x_0)_t\ne0\) für alle \(t\); ergänze zur Basis \(x_0,\ldots,x_5\). Die Wahl kann zusätzlich generische Rangbedingungen erfüllen, die in §4 präzisiert werden. Dies ist Yangs Normalform: Mit \(S=(x_0,\ldots,x_5)\), \(T=\begin{pmatrix}1&-z\\0&1\end{pmatrix}\) transformiere \(\alpha'_t(A)=\alpha_t(SAT^{-1}),\ \beta'_t(B)=\beta_t(TB),\ C'_t=S^{-1}C_t\). Die erste Spalte links und zweite Zeile rechts geben die gewünschten Auswertungen, der Ausgabekern bleibt unverändert. Später wird nur an den ursprünglichen konstanten Faktoren differenziert.

### 1.2 Rangbudget und Stern

Setze \(f_i(y)=\Psi(x_i,y)\), \(J=f_0(Y)\), \(Q=\ker W/J\), \(F_i=f_i\bmod J\) für \(1\le i\le5\). Ferner

\[
 L(u)=\sum_{i=1}^5F_i(u_i),\quad H(C)_i=\sum_{j=1}^5F_j(c_{ij}),\quad
 l=\operatorname{rk}L,\ h=\operatorname{rk}H,\quad
 \rho=\max_{\gamma\in F^5}\operatorname{rk}(\sum_i\gamma_iF_i).
\]

Die Matrizen \(C\) sind alternierend, d.h. \(c_{ii}=0,c_{ji}=-c_{ij}\), auch in Charakteristik 2. Für \(P=\langle\Psi(X,Y)\rangle\) gilt

\[
 \dim J=m,\quad \dim Q=m+e,\quad \dim P=m+l,\quad \rho\le l\le m+e,\quad\rho\le m.
\]

Yangs Lemma 10 (Gleichung (1)) hat keine Gleichheitsvoraussetzung. Es gibt

\[
 5m+h\le l+5(m+e),\qquad h-l\le5e=15+5b.
\tag{1}
\]

Die Untergrenze \(\rho\ge5\) folgt weiterhin: Wähle fünf Koordinaten, auf die \(J\) surjektiv projiziert, und einen nichtnull \(x\) mit \(a(x)\) dort null. Das Bild \(\Psi(x,Y)\) hat nach (SN) Dimension \(m\) und projiziert dort auf null. Die Summe mit \(J\) hat Dimension mindestens \(m+5\). Der Quotientenrang von \(\Psi(x,\cdot)\) modulo \(J\) ist deshalb mindestens 5; er ist Rang einer Linearkombination der \(F_i\).

Wähle die übrigen Basisvektoren so, dass \(\operatorname{rk}F_1=\rho\), setze \(I=\operatorname{im}F_1\), \(N=\ker F_1\), und

\[
 \delta=\dim\bigl(F_2(N)+F_3(N)+F_4(N)+F_5(N)\bigr).
\]

Die Dimension wird in \(Q\) selbst gemessen. Auf dem Stern (nur erste Zeile/Spalte frei) lautet das Bild

\[
 H(\Gamma)=\{(\sum_{j=2}^5 F_j u_j,-F_1u_2,\ldots,-F_1u_5)\}.
\]

Die Projektion auf die letzten vier Komponenten hat Rang \(4\rho\), ihr Kern im Sternbild hat Dimension \(\delta\). Also \(\dim H(\Gamma)=4\rho+\delta\). Die Projektion der letzten vier Komponenten modulo \(I\) annihiliert den Stern; das projizierte Bild von \(H\) ist die alternierende Augmentation der vier Restabbildungen in \(Q/I\). Deren linearer Summenrang ist \(l-\rho\). Yangs Lemma 11 liefert dafür mindestens \(3(l-\rho)/2\) Dimensionen (Ungleichung ganzer Ränge; keine Division durch 2 im Grundkörper). Folglich

\[
 h-l\ge3\rho+\delta+\tfrac12(l-\rho).
\tag{2}
\]

Dies ist genau die verschärfte Sternabschätzung des Vorgängerberichts, ohne Gleichheitsannahme. Definiere die nichtnegativen Schlupfgrößen

\[
 u=5e-(h-l),\qquad w=h-l-3\rho-\delta-\tfrac12(l-\rho).
\]

Dann lautet die exakte Defektbilanz

\[
 \boxed{5b=3(\rho-5)+\delta+\tfrac12(l-\rho)+u+w.}
\tag{3}
\]

Insbesondere \(\rho\le5+5b/3\), \(\delta\le5b\), \(l-\rho\le10b\), \(l\le5+10b\). Die letzte Schranke folgt unmittelbar, indem man \(3(\rho-5)+\tfrac12(l-\rho)=\tfrac12(l-5)+\tfrac52(\rho-5)\) schreibt.

### 1.3 δ und die wirkliche Kodimension des gemeinsamen Kerns

Setze \(D=\bigcap_{i=1}^5\ker F_i\), \(d=\dim D\), \(k_D=m-d\). Exakt gilt

\[
 k_D=\rho+\operatorname{rk}\bigl(N\longrightarrow Q^4,\ y\mapsto(F_2y,\ldots,F_5y)\bigr).
\tag{4}
\]

Jede der vier Komponenten liegt in demselben Raum der Dimension \(\delta\); ihre gemeinsame Abbildung kann aber bis zu \(4\delta\) Rang haben. Also \(k_D\le\rho+4\delta\). Insbesondere ist \(\delta\) nicht die Kodimension des gemeinsamen Kerns, auch nicht automatisch \(\operatorname{codim}_N D\).

Ein zusätzlicher einfacher Maximalrangschluss verbessert die Abschätzung: Für alle \(i\) gilt \(F_i(N)\subseteq I\). In geeigneten Basen hat \(F_1\) einen Einheitsblock der Größe \(\rho\), sonst null. Da \(F_1+t F_i\) für jedes \(t\in F\) Rang höchstens \(\rho\) hat, verschwindet jeder (\(\rho+1\))-Minor identisch in \(t\). Wähle jeweils den Einheitsblock und eine zusätzliche untere Zeile und rechte Spalte. Der Koeffizient von \(t\) ist genau der entsprechende Eintrag des unteren rechten Blocks von \(F_i\). Er verschwindet. Ist einer dieser Restblöcke leer, gilt die Inklusion ohnehin. Somit \(\delta\le\rho\).

Aus (1)–(2) folgt nun

\[
 \boxed{k_D\le\rho+4\delta\le\tfrac54(3\rho+\delta)\le\tfrac{25}{4}e
 =\tfrac{75+25b}{4}.}
\tag{5}
\]

Die mittlere Ungleichung benutzt \(\delta\le\rho\). Für \(b=o(m)\) ist also \(d=m-o(m)\); für \(e\le\varepsilon m\) gilt \(d\ge(1-25\varepsilon/4)m\).

**Was nur bei b=0 erzwungen ist:** Aus (3) folgen dann \(\rho=l=5,\ \delta=u=w=0,\ h=20\), und aus \(\delta=0\) folgt \(D=N\), \(d=m-5\). Ferner sind Stern- und Restabschätzung scharf. Bei positivem \(b\) bleibt keine dieser Gleichheiten erzwungen. Die Implikation \(\delta=0\Rightarrow D=N\) selbst gilt weiterhin; sie setzt aber \(\delta=0\) voraus. Der gemeinsame Kern bleibt groß, seine Kodimension muss jedoch nicht beschränkt bleiben.

## 2. Erste Route: lokale Rückkehr, Verkürzung und ein stärkerer Quadrikenausschluss

### 2.1 Die Familie der exakten Einbettungen über D bleibt erhalten

Für jedes \(y\in D\) gilt \(\Psi(X,y)\subseteq J\). Definiere

\[
 E_y x=f_0^{-1}(\Psi(x,y)),\qquad \mu_y(t)=b(y)_t/a(x_0)_t.
\]

Die Inverse ist die Inverse auf \(J\). Es gilt \(b(E_y x)=\mu_y\odot a(x)\); \(E_y\) ist für \(y\ne0\) injektiv nach (SN). Die Konstruktion ist F-bilinear in \((x,y)\). Mit

\[
 \mathcal A=\{a(x)\oslash a(x_0):x\in X\},\qquad \mathcal B=b(Y),\qquad \mathcal D=b(D)
\]

gilt \(\dim\mathcal A=6\), \(1\in\mathcal A\), \(\dim\mathcal B=m\), und \(\mathcal A\odot\mathcal D\subseteq\mathcal B\). Produkte von Räumen bezeichnen hier und unten den linearen Spann aller Produkte. Keine Gleichheit dieses Produktspanns mit \(\mathcal B\) wird für \(b>0\) behauptet.

### 2.2 Polare Rückkehridentität und Quadriken über jedem Körper

Mit \(\partial=d/dz\) und den formalen Ableitungen der ursprünglichen Koeffizientenformen bei festem Argument erhält man aus (B)

\[
 W(a(x)\odot b(y))=0,\quad W(\dot a(x)\odot b(y))=xy^T,
 \quad W(a(x)\odot\dot b(y))=-xy^T,\quad W(\dot a(x)\odot\dot b(y))=0.
\tag{6}
\]

Für \(0\ne y\in D\) differenziere \(b(E_y x)=\mu_y\odot a(x)\) zunächst für konstante Standardbasisvektoren \(x\). Multipliziere mit \(a(x')\) und wende \(W\) an. Der Term \(b((\partial E_y)x)\) verschwindet nach Multiplikation und Anwendung von \(W\). Die beiden anderen gemischten Terme geben (6). Durch bilineare Fortsetzung gilt für alle \(x,x'\in X\)

\[
 W((\partial\mu_y)\odot a(x)\odot a(x'))
 =-x'(E_yx)^T-x(E_yx')^T.
\tag{R}
\]

Alle Wahlen sind über \(F\), nicht erst über einem inseparablen Abschluss. Die Argumente \(x,x'\) der fertigen Identität werden nicht mitdifferenziert.

**Quadrikenlemma.** Schreibe \(a(x)_t=A_t^Tx\), und \(S(y)=\{t:b(y)_t\ne0\}\). Es gibt kein nichtnull homogenes quadratisches Polynom \(q_2\) auf \(X^*\), das auf allen \(A_t\) für \(t\in S(y)\) verschwindet.

**Beweis.** Auf \(S(y)\) ist \(q_2(A_t)=0\); außerhalb ist \(\mu_y(t)=0\) als rationales Funktionenelement und folglich auch \(\partial\mu_y(t)=0\). Daher \(W((\partial\mu_y)\odot(q_2(A_t))_t)=0\). Schreibe \(q_2\) mit oberer Dreiecksmatrix \(Q_2\); (R) ergibt \((Q_2+Q_2^T)E_y^T=0\). Weil \(E_y\) injektiv ist, besitzt \(E_y^T\) eine Rechtsinverse. Somit \(Q_2+Q_2^T=0\). Die gemischten Koeffizienten verschwinden. In Charakteristik ungleich 2 verschwinden auch die diagonalen. In Charakteristik 2 bleibt ein additives Quadratpolynom \(\sum_i c_i X_i^2\). Die aktiven \(A_t\) spannen \(X^*\), sonst widerspräche ein gemeinsamer Annihilator (SN). Aus der Additivität und \(q_2(\lambda A)=\lambda^2 q_2(A)\) folgt das Verschwinden auf ganz \(X^*\), also sind auch die restlichen Koeffizienten null. Keine Perfektheit ist nötig. □

### 2.3 Exakte Verkürzungsrechnung für b>0

Für \(d\ge2\) wähle \(d-2\) Produktkoordinaten, auf die \(\mathcal D\) surjektiv projiziert. Der Nullschnitt \(D'\subset D\) hat Dimension 2, der entsprechende Nullschnitt \(\mathcal B'\subset\mathcal B\) hat Dimension \(m-d+2=k_D+2\). Nach wie vor gilt \(\mathcal A\odot b(D')\subseteq\mathcal B'\).

Sei \(S_*\) der gemeinsame Träger (die Vereinigung aller Träger) von \(b(D')\). Wähle eine Basis \(y_0,y_1\) von \(D'\), wobei \(b(y_0)_t\ne0\) auf ganz \(S_*\); dies ist über dem unendlichen \(F\) möglich. Definiere

\[
 \mathcal C=\mathcal A|_{S_*},\qquad M=\operatorname{diag}(b(y_1)_t/b(y_0)_t:t\in S_*).
\]

Die Einschränkung von \(\mathcal A\) ist injektiv nach (SN). Somit \(\dim\mathcal C=6\). Der Operator \(M\) besitzt in \(\mathcal C\) keinen nichtnull Eigenvektor: Andernfalls wäre \(a(x)\odot b(y_1-\lambda y_0)=0\) auf \(S_*\) und außerhalb automatisch, ein Widerspruch zu (SN). Ferner liefert der Nullschnitt genau die Abschätzung

\[
 \boxed{\dim(\mathcal C+M\mathcal C)\le k_D+2.}
\tag{7}
\]

Bei \(b=0\) ist die rechte Seite 7. Bei \(b=o(m)\) ist sie nur \(o(m)+2\), und natürlich gilt unabhängig davon die triviale obere Schranke 12. Weder 8 noch eine andere feste Schranke kleiner als 12 folgt aus (3)–(5). Der erste fehlende Schritt der bisherigen Methode ist daher die lokale Enge, nicht die Eigenvektor-Ausschlussbedingung und nicht die Existenz eines zweidimensionalen Kerns.

### 2.4 Verbesserung der vorgeschlagenen Dreierkette: zwei Rückkehrvektoren genügen

Der im Auftrag vorgeschlagene Dreierkettenschluss ist richtig. Ist \(g=\dim(\mathcal C+M\mathcal C)-6\le2\), dann hat \(\mathcal C_1=\{c\in\mathcal C:Mc\in\mathcal C\}\) Kodimension höchstens 2. Für \(\mathcal C_2=\{c\in\mathcal C_1:Mc\in\mathcal C_1\}\) kostet der zweite Schnitt höchstens weitere 2 Dimensionen. Es existiert also \(0\ne c\in\mathcal C_2\); \(c,Mc,M^2c\) sind unabhängig, weil eine kürzere Abhängigkeit einen nichtnull invarianten Unterraum in \(\mathcal C\) und damit einen Eigenvektor von \(M\) ergäbe. Daraus entsteht die verbotene Quadrik wie im Rechteckbericht.

Tatsächlich braucht man keine Dreierkette. **Behauptung:** \(\dim\mathcal C_1\le1\).

Angenommen, \(c,d_0\in\mathcal C_1\) seien unabhängig. Seien \(x,x',u,v_1\) die Urbilder von \(c,d_0,Mc,Md_0\) in \(X\). Dann gilt auf \(S_*\)

\[
 a(x)_t a(v_1)_t-a(x')_t a(u)_t=0,
\tag{8}
\]

denn \(c\odot Md_0=d_0\odot Mc\). Das Polynom \(Q(A)=A(x)A(v_1)-A(x')A(u)\) ist nichtnull. Wäre es als formales Polynom null, dann würde die Linearform \(A(x)\) die Linearform \(A(u)\) teilen (die unabhängigen Linearformen \(A(x),A(x')\) sind teilerfremd im Polynomring). Es folgte \(u=\lambda x\), also \(Mc=\lambda c\), im Widerspruch zum Eigenvektor-Ausschluss; der Fall \(u=0\) ist darin eingeschlossen. (8) ist damit eine verbotene Quadrik auf dem vollen Träger von \(y_0\). □

Durch Rang-Nullität von \(c\mapsto Mc\bmod\mathcal C\) ergibt sich

\[
 \boxed{\dim(\mathcal C+M\mathcal C)\ge11.}
\tag{9}
\]

Äquivalent, für **alle** unabhängigen \(y_0,y_1\in D\), gilt

\[
 \boxed{\dim(E_{y_0}X\cap E_{y_1}X)\le1.}
\tag{10}
\]

Zur Äquivalenz: Die Dimension der Summe der beiden Bilder ist nach der injektiven Auswertung \(b\) gleich der Dimension von \(\mathcal A\odot\langle b(y_0),b(y_1)\rangle\); nach Wahl einer voll getragenen Basis des Zweierraums und Division durch \(b(y_0)\) ist dies die Dimension in (9). Ein Basiswechsel des Zweierraums ändert die Summe nicht. Beide Bilder haben Dimension 6. Der neue Zielwert für einen Ausschluss ist also schon \(\dim(\mathcal C+M\mathcal C)\le10\) statt \(\le8\).

Aus (7) und (9) folgt bei \(d\ge2\) immerhin \(k_D\ge9\). Dies ist nur ein additives Hindernis. Es besagt nicht, dass die Rückkehrbedingungen eine kleine lokale Summe erzwingen. Im Gegenteil: Sie verbieten jede solche Summe, falls man sie anderweitig erzwingen könnte.

### 2.5 Kontrolle über den gesamten Quadratproduktspann (zweiter Versuch innerhalb der ersten Route)

Für \(0\ne y\in D\) hat der Raum \(\mathcal A^2\odot b(y)\) Dimension 21 nach dem Quadrikenlemma (die 21 quadratischen Monome in sechs Variablen sind unabhängig auf dem aktiven Träger). Wegen \(1\in\mathcal A\) enthält \(\mathcal A^2\odot\mathcal D\) den Raum \(\mathcal D\). Wähle \(d-1\) Koordinaten, auf die \(\mathcal D\) surjektiv projiziert, und \(0\ne y\in D\), das dort verschwindet. Der Quadratproduktspann hat dort mindestens Projektionsrang \(d-1\), im Projektionskern liegen die 21 Dimensionen von \(\mathcal A^2\odot b(y)\). Andererseits ist

\[
 \mathcal A^2\odot\mathcal D\subseteq\mathcal A\odot\mathcal B=a(x_0)^{-1}\odot P,
\]

also

\[
 \boxed{d+20\le m+l,\qquad k_D+l\ge20\quad(d\ge1).}
\tag{11}
\]

Diese zusätzliche globale Dimensionsbedingung skaliert nicht linear: Sie vergleicht den gemeinsamen Defekt mit einer festen Zahl von Monomen. Das Modell in §5 erfüllt sowohl (9)–(10) als auch (11). Damit ist ein rein statischer Versuch, die lokale Enge aus der großen Kerndimension und dem Quadrikenausschluss zu erzwingen, ausgeschöpft. Die vollständigen gemischten Rückkehrgleichungen (6) sind wesentlich stärker; ihre globale Nutzung ist damit nicht widerlegt.

## 3. Zweite Route: endliche Spektren und lange Diagonalketten

Der erste Versuch benutzt einen zweidimensionalen rechten Kern und einen Operator auf dem sechsdimensionalen linken Raum. Drehe jetzt die Rollen um: Fixiere zwei unabhängige linke Vektoren und betrachte einen Diagonaloperator auf einem rechten Auswertungsraum der Dimension \(m\). Der Defekt einer einzelnen Rückkehr hat dort höchstens Rang \(\rho\). Ein mit \(m\) wachsender Defekt kann dann nicht alle langen Ketten zerstören, wenn das Spektrum beschränkt bleibt.

### 3.1 Spektralkettenlemma

**Lemma.** Sei \(T\) ein Diagonaloperator über einem Körper mit höchstens \(s\) verschiedenen Eigenwerten, \(V\) ein nichtnull Unterraum der Dimension \(v_0\), und enthalte \(V\) keinen nichtnull Eigenvektor von \(T\). Schreibe \(k=\dim(V+TV)-\dim V\). Dann

\[
 \boxed{v_0\le(s-1)k.}
\tag{12}
\]

**Beweis.** Setze \(V_j=\{v\in V:T^i v\in V\ (0\le i\le j)\}\). Die erste Kodimension \(\dim V-\dim V_1\) ist exakt \(k\). Für \(v\in V_{j-1}\) gilt \(T^{j-1}v\in V\); der nächste Schnitt erfordert \(T^{j-1}v\in V_1\), kostet also höchstens \(k\) Dimensionen. Induktion gibt \(\dim V_j\ge v_0-jk\). Sei \(T\) tatsächlich mit \(s_0\le s\) verschiedenen Eigenwerten ausgestattet. Wenn \(v_0>(s-1)k\), existiert \(0\ne v\in V_{s_0-1}\). Der nichtnull Raum \(\langle v,Tv,\ldots,T^{s_0-1}v\rangle\subseteq V\) ist invariant, weil das Minimalpolynom von \(T\) das Produkt der \(s_0\) verschiedenen Linearfaktoren ist. Durch die polynomialen Spektralprojektionen besitzt dieser invariante Raum einen Eigenvektor über demselben Körper. Widerspruch. □

Das Lemma verlangt nicht, dass \(T\) invertierbar ist, und verwendet keine Ableitung oder Charakteristikannahme. Die Zahl der verschiedenen Eigenwerte, nicht die Anzahl der Koordinaten, ist entscheidend.

### 3.2 Anwendung auf ein beliebiges linkes Paar

Fixiere unabhängige \(u_0,u_1\in X\), und setze

\[
 S_0=\{t:a(u_0)_t\ne0\text{ oder }a(u_1)_t\ne0\}.
\]

Wähle \(\tau\in F\) so, dass \(a(u_0+\tau u_1)_t\ne0\) für jedes \(t\in S_0\). Es sind nur endlich viele Werte zu vermeiden. Setze \(u_*=u_0+\tau u_1\),

\[
 V=\Psi(u_*,Y)|_{S_0},\qquad
 T=\operatorname{diag}\bigl(a(u_1)_t/a(u_*)_t:t\in S_0\bigr).
\]

Dann \(\dim V=m\) nach (SN), und \(TV=\Psi(u_1,Y)|_{S_0}\). Beide ursprünglichen Bilder sind außerhalb \(S_0\) null. Der Raum \(V\) enthält keinen nichtnull Eigenvektor: Die Gleichung \(Tv=\lambda v\) impliziert \(\Psi(u_1-\lambda u_*,y)=0\) für ein nichtnull \(y\), obwohl \(u_1-\lambda u_*\ne0\). Widerspruch zu (SN).

Somit ist die Paarerweiterung

\[
 k(u_0,u_1)=\dim\bigl(\Psi(u_0,Y)+\Psi(u_1,Y)\bigr)-m=\dim(V+TV)-m
\]

bei höchstens \(s\) Eigenwerten mindestens \(m/(s-1)\). Die Gleichheit der beiden Summendimensionen folgt durch den invertierbaren Basiswechsel \((u_0,u_1)\mapsto(u_*,u_1)\).

### 3.3 Generische Wahl des Bezugspunktes

Für die Kombination mit (2) kann \(\rho\) mindestens so groß wie jede vorab fixierte Paarerweiterung gemacht werden, ohne Yangs Vollträgernormalisierung aufzugeben.

Sei \(k=k(u_0,u_1)\). Ein Minor der Größe \(m+k\) der Matrix \([\Psi(x,Y)\mid\Psi(u_1,Y)]\), mit \(x\) als variabler linke Vektor, ist bei \(x=u_0\) nichtnull. Sein Nichtverschwinden ist somit eine nichtleere offene Bedingung über \(F\). Gleichzeitig muss \(a(x)_t\ne0\) für alle \(t\) gelten; diese nichtleere offene Bedingung stammt von den nichtnull Linearformen \(a_t\). Über dem unendlichen \(F\) ist das Produkt der betreffenden Nichtnullpolynome nicht identisch null und besitzt einen Nichtnullwert. Wähle diesen als \(x_0\) in §1.1. Dann

\[
 \dim(\Psi(x_0,Y)+\Psi(u_1,Y))-m\ge k.
\]

Modulo \(J=\Psi(x_0,Y)\) ist die Abbildung \(\Psi(u_1,\cdot)\) eine Linearkombination der \(F_i\). Damit \(\rho\ge k\). Die Sternabschätzung (2) gilt für genau diese generische Wahl und nach der anschließenden Wahl von \(F_1\) mit Maximalrang. Folglich

\[
 \boxed{r-8m=e\ge \tfrac35\rho\ge \tfrac35 k(u_0,u_1).}
\tag{13}
\]

Wichtig: Ein Paar, dessen erster Vektor nicht voll getragen ist, wird nur für die Spektralkette verwendet, **nicht** direkt als Yangs Normalform. Der generische Minorenübergang ist notwendig.

## 4. Neue Steigung über jedem festen endlichen Körper

Sei \(K=\mathbb F_q\). Wähle in §3.2 \(u_0,u_1\) als zwei verschiedene Standardbasisvektoren von \(K^6\). Für jedes \(t\in S_0\) sind \(a(u_0)_t\) und \(a(u_1)_t\) zwei Polynome in \(z\) vom Grad höchstens 1 mit Koeffizienten in \(\mathbb F_q\), nicht beide null. Daher gibt es höchstens \(q^3+1\) verschiedene projektive Quotienten

\[
 [a(u_0)_t:a(u_1)_t]\in\mathbb P^1(\mathbb F_q(z)).
\tag{14}
\]

**Zählung.** Wenn die beiden Polynome proportional sind (einschließlich eines Nullpolynoms), ist der Quotient ein Punkt von \(\mathbb P^1(\mathbb F_q)\), also eine von \(q+1\) Möglichkeiten. Sind sie unabhängig, wird der Quotient durch eine invertierbare 2×2-Koeffizientenmatrix über \(\mathbb F_q\) beschrieben, modulo gemeinsame Multiplikation mit einem Nichtnullskalar. Es gibt höchstens

\[
 \frac{(q^2-1)(q^2-q)}{q-1}=q(q^2-1)
\]

solche Quotienten. Die Summe ist \(q+1+q(q^2-1)=q^3+1\). Unter dem Basiswechsel in §3.2 werden die Quotienten durch die projektive Transformation \([a_0:a_1]\mapsto[a_0+\tau a_1:a_1]\) injektiv abgebildet; die Wahl von \(\tau\) stellt sicher, dass alle resultierenden Eigenwerte endlich sind. Das Spektrum von \(T\) hat also höchstens \(q^3+1\) verschiedene Werte.

(12) liefert \(m\le q^3 k(u_0,u_1)\). Aus (13) folgt

\[
 r-8m\ge\frac{3m}{5q^3},
\]

womit (S) bewiesen ist. Keine Einschränkung an \(m\) außer \(m\ge6\) ist nötig; für kleine Breiten kann Yangs additive Untergrenze stärker sein. Man darf (S) und die bekannte additive Untergrenze gemeinsam verwenden (Maximum), aber nicht ihre Verbesserungen addieren.

**Beispielwerte (Handrechnung):** \(q=2\): \(q^3=8\), \(3/(5q^3)=3/40\); \(q=3\): \(q^3=27\), \(3/(5q^3)=1/45\). Die neue Schranke lautet für einen festen endlichen Körper also tatsächlich \((8+\varepsilon_q)m\) mit \(\varepsilon_q>0\), nicht nur \(8m+O(1)\).

**Wo die Körpertrennung entsteht.** Alles bis einschließlich (13) ist körperunabhängig. Nur die Zählung (14) benutzt einen festen endlichen Koeffizientenvorrat für das linke Paar. Wenn die linken Originalformen über einem Erweiterungskörper bis auf einzelne Nichtnullskalare aus \(\mathbb F_q\) stammen, bleiben die Quotienten (14) unverändert und dieselbe Schranke gilt. Für beliebige Zerlegungen über \(\overline{\mathbb F_p}\) ist dagegen die Größe des benötigten endlichen Teilkörpers nicht gleichmäßig in \(m\) beschränkt. Rank über einem Erweiterungskörper kann sinken. Daher ist es unzulässig, (S) von \(\mathbb F_p\) auf alle Körper der Charakteristik \(p\) zu übertragen. Auch eine Reduktion aus Charakteristik null liefert ohne gleichmäßige Kontrolle des Restkörpers kein festes \(\varepsilon\). Die erreichte Trennung ist eine nach Koeffizientenvorrat, keine Trennung nach Charakteristik 2 versus ungleich 2.

**Zusätzliche notwendige Bedingung für sublinearen Defekt.** Für jedes feste unabhängige linke Paar und jede voll getragene Paarbasis wie in §3.2 folgt bei tatsächlich \(s\) Eigenwerten aus (12) und (13)

\[
 s-1\ge\frac{m}{k(u_0,u_1)}\ge\frac{3m}{5e}.
\tag{15}
\]

Denn \(k(u_0,u_1)\le5e/3\) ist nach dem generischen Minorenübergang eine notwendige Bedingung für die ursprüngliche Zerlegung. Bei \(e=o(m)\) muss somit jedes linke Paar eine unbeschränkt wachsende Anzahl verschiedener projektiver Quotienten aufweisen. Dieses Hindernis gilt auch über unendlichen Körpern, genügt dort aber für sich allein nicht.

## 5. Barriere: wachsende Defektprofile und ein statisches Gegenmodell

Die folgenden Daten sind **kein bilineares Verfahren**, kein Gegenbeispiel zur gesuchten Rangschranke und kein Modell der vollständigen Brent-Gleichungen. Sie zeigen, dass eine Ableitung aus den bloßen Rängen und sogar aus der statischen Auswertungsgeometrie mit Quadrikenausschluss nicht genügt.

### 5.1 Zahlenfamilie

Für alle hinreichend großen \(m\) (z.B. \(m\ge676\)) setze

\[
 b=\lfloor\sqrt m\rfloor,\qquad L_*=5+b,\qquad
 \rho=l=L_*,\quad \delta=0,\quad h=4L_*,\quad d=m-L_*.
\tag{16}
\]

Hier ist \(L_*\) eine Zahl und nicht die Abbildung \(L\) aus §1. Die Schranken \(5\le\rho\le\min(m,l)\), \(l\le m+e\), \(\delta\le\rho\), \(h-l\le15+5b\) und (2) sind erfüllt. Die exakte Bilanz (3) hat \(w=0\), \(u=2b\), denn \(h-l=3L_*=15+3b\). Die Kodimension des gemeinsamen Kerns ist \(k_D=L_*\); auch (4)–(5) und die zusätzlichen notwendigen Ungleichungen \(k_D\ge9\), \(k_D+l\ge20\) sind erfüllt. Somit bleiben die Zahlenprofile bei wachsendem, aber sublinearem Überschuss zulässig.

### 5.2 Ein Modell der Auswertungsräume mit diesen exakten Rängen

Arbeite über einem beliebigen unendlichen Körper, beispielsweise \(\mathbb Q\), oder statisch über \(F=K(z)\). Wähle \(r=8m+3+b\) verschiedene Auswertungspunkte \(t_1,\ldots,t_r\). Identifiziere Polynome vom Grad kleiner als \(r\) mit ihrer Auswertungsfolge (injektiv nach der Nullstellenzahl). Sei \(T_0\) die Polynomvariable, und definiere

\[
 \mathcal A=\langle 1,T_0,T_0^3,T_0^7,T_0^{15},T_0^{L_*}\rangle,
 \qquad \mathcal B=\{f(T_0):\deg f<m\}.
\tag{17}
\]

Die Auswertungsfolgen werden koordinatenweise multipliziert. Für \(m\ge676\) ist \(31\le L_*<m\). (SN) gilt für diese Produkte: Ein Produkt zweier nichtnull Polynome ist nichtnull und hat Grad höchstens \(L_*+m-1<r\), also kann es nicht an allen Punkten verschwinden. Normierung mit \(a(x_0)=1\) ist möglich. Der Raum \(P=\mathcal A\odot\mathcal B\) besteht aus allen Polynomen vom Grad kleiner als \(m+L_*\): Die Exponentenintervalle \([0,m-1]\) und \([L_*,m+L_*-1]\) überlappen und decken zusammen das ganze Intervall ab. Daher \(l=L_*\).

Man kann \(P\) in einen beliebigen Raum der Dimension \(2m+e\) einbetten, der als hypothetischer Ausgabekern dient. Es existiert sogar eine lineare surjektive Abbildung \(W\) auf einen Raum der Dimension \(6m\), die \(P\) annihiliert (wähle den Kern entsprechend). Das konstruiert **keine** der gemischten Rückkehrgleichungen.

Modulo \(J=\mathcal B\) ist der Bildraum \(I=P/J\) der \(L_*\)-dimensionale Hochgradteil. Wähle \(F_1\) als Multiplikation mit \(T_0^{L_*}\) modulo \(\mathcal B\). Dann ist \(\rho=L_*\), \(F_1\) surjektiv auf \(I\), und \(N\) besteht aus Polynomen vom Grad kleiner als \(m-L_*\). Alle übrigen \(F_j\) verschwinden auf \(N\); somit \(D=N\), \(\delta=0\) und \(d=m-L_*\).

**Exakte Kontrolle von h.** Auf \(I\) sei \(S\) der Abwärtsshift \(T_0^{m+i}\mapsto T_0^{m+i-1}\) für \(i>0\), und \(T_0^m\mapsto0\). Für die vier übrigen Exponenten \(e_j\in\{1,3,7,15\}\) gilt \(F_j=S^{L_*-e_j}F_1\). Schreibe \(G_1=1\), \(G_j=S^{L_*-e_j}\). Die fünf \(G_j\) kommutieren. Für jedes alternierende \(C\) setze \(v_{ij}=F_1(c_{ij})\), dann \(H(C)_i=\sum_j G_jv_{ij}\). Folglich

\[
 \sum_i G_i H(C)_i=\sum_{i,j}G_iG_jv_{ij}=0,
\]

auch in Charakteristik 2, wegen Alternierung einschließlich der Nulldiagonale. Da \(G_1=1\), ist der Raum der möglichen H-Ausgänge höchstens \(4L_*\)-dimensional. Der Stern liefert genau \(4L_*\); somit \(h=4L_*\), wie in (16).

### 5.3 Das Modell erfüllt auch den lokalen Quadrikenausschluss

Die sechs Exponenten in (17) haben 21 verschiedene ungeordnete Paarsummen (Wiederholung eines Exponenten erlaubt). Für die ersten fünf lauten sie, nach kleinstem Summanden gruppiert:

```
0,1,3,7,15; 2,4,8,16; 6,10,18; 14,22; 30.
```

Für \(L_*\ge31\) kommen \(L_*,L_*+1,L_*+3,L_*+7,L_*+15,2L_*\) hinzu, alle verschieden und größer als 30. Daher ist jedes nichtnull quadratische Polynom in den sechs linken Auswertungskoordinaten, als Polynom in \(T_0\) ausgewertet, ein nichtnull Polynom vom Grad höchstens \(2L_*\).

Für \(0\ne y\in D\) hat das zugehörige Polynom Grad höchstens \(m-L_*-1\). Sein aktiver Träger enthält mindestens

\[
 r-(m-L_*-1)=7m+4+b+L_*>2L_*
\]

verschiedene Auswertungspunkte. Somit kann keine nichtnull linke Quadrik auf diesem Träger verschwinden. Das Modell erfüllt also die gesamte **Konsequenz** des Quadrikenlemmas, nicht nur den Stern. Die Einbettungen \(E_y\) sind hier einfach Polynomprodukte \(x\mapsto xy\) mit \(x\in\mathcal A\). Für jedes unabhängige Paar in \(D\) gelten die Eigenvektor-Ausschlussbedingung und (9)–(10) durch exakt das algebraische Argument in §2.4. Insbesondere findet die vorgeschlagene Verkürzung niemals einen Paarraum der Dimension höchstens 8 (oder auch nur 10). Als Positivkontrolle der Barriere ergibt das Paar \(y_0=1,y_1=T_0\) den Raum \(\mathcal A+T_0\mathcal A\) der Dimension genau 11: Die beiden Monomexponentenmengen überlappen in genau einem Exponenten, nämlich 1.

Auch (11) ist erfüllt; tatsächlich ist der Quadratproduktspann in diesem Modell von Dimension \(m+L_*\), da die Summenexponenten 0 und \(2L_*\) zusammen mit den Zwischenexponenten und den langen Intervallen aus \(D\) den Hochgradraum bis zum Grad \(m+L_*-1\) abdecken, sobald \(m-L_*\ge2L_*\), was für die gewählte Familie gilt. Für die Barriere genügt bereits die geprüfte Ungleichung \(d+20\le m+l\).

**Erste fehlende algebraische Bedingung.** Wählt man die Auswertungspunkte über \(\mathbb Q\) konstant in \(z\), sind alle linken und rechten Auswertungen im Modell konstant. Dann \(\dot a=\dot b=0\). Bereits \(W(\dot a(x)\odot b(y))=xy^T\) aus (6) scheitert. Allgemeiner muss in einer echten Zerlegung die gemischte Produktabbildung

\[
 X\otimes Y\longrightarrow F^r/P,\qquad x\otimes y\longmapsto[\dot a(x)\odot b(y)]
\tag{18}
\]

injektiv sein, weil ihre Komposition mit \(W\) die Identifikation mit \(F^{6\times m}\) ist. Gleichzeitig müssen die entgegengesetzte gemischte Rückkehr und die beiden Nullprodukte aus (6) gelten, und \(a,b\) müssen von ursprünglichen linearen Koeffizientenpencils stammen. Die fehlende universelle Brücke muss solche zusätzlichen globalen Bedingungen nutzen (oder eine andere Eigenschaft echter Zerlegungen, die das statische Modell verletzt). Der bloße lokale Quadrikenausschluss kann die statische Familie nicht unterscheiden. **Nicht gezeigt** ist, dass (6) oder (18) für sich allein zusammen mit der Defektbilanz keine lineare Steigung erzwingen könnten; das Modell beweist das ausdrücklich nicht.

## 6. Präzise quantitative Brücken für die weitere Arbeit

### Brücke A: kleiner Paar-Rang aus fast vollem gemeinsamen Kern

**Offenes Brückenlemma, konkrete Zielversion.** Für alle hinreichend großen \(m\) und jede echte Zerlegung über einem Körper in der Normalform von §1 gelte: Wenn \(\dim D\ge3m/4\), existieren unabhängige \(y_0,y_1\in D\) mit

\[
 \operatorname{rk}[E_{y_0}\mid E_{y_1}]\le10.
\tag{A*}
\]

Hier ist die Matrix \(m\times12\) über \(F\); ihre Spalten sind die Bilder der sechs linken Basisvektoren unter jeder Einbettung. Der Rang ist genau die Dimension des Paarproduktspanns, also invariant unter Basiswechsel des rechten Zweierraumes. Anders als eine bloße Zahlenschranke für den Gesamtdefekt ist (A*) eine konkrete Forderung nach einer Rangabsenkung für eine bilineare Familie. Aus den statischen Bedingungen folgt sie nach §5 nicht. Als Eingang dürfen insbesondere die gemischten Rückkehridentitäten (6), die Injektivität (18) und die gemeinsame Pencils-Struktur benutzt werden. Der Beweis dieses Brückenlemmas fehlt.

**Beweis der Steigungsfolge.** Angenommen, für hinreichend großes \(m\) gäbe es eine Zerlegung mit \(r<(8+1/25)m\). Dann \(e<m/25\), und (5) ergibt \(k_D< m/4\), somit \(\dim D>3m/4\). (A*) liefert ein Paar, dessen beide 6-dimensionalen Bilder mindestens zweidimensional schneiden. Das widerspricht (10). Also würde (A*) für alle Körper

\[
 \boxed{R_K(\langle6,2,m\rangle)\ge (8+1/25)m}
\]

ab der im Lemma geforderten festen Breite beweisen. Allgemein reicht eine Version mit \(\dim D\ge(1-\eta)m\) für ein festes \(0<\eta<1\); sie liefert \(\varepsilon=4\eta/25\). Der im Auftrag genannte Zielrang 8 wäre stärker als nötig. Es gibt keine Charakteristiktrennung in dieser Folgerung.

### Brücke B: spektral konzentrierter rechter Schnitt

**Offenes alternatives Brückenlemma.** Es existieren feste \(\theta>0\), \(s\ge2\) und \(m_0\), so dass bei jeder echten Zerlegung mit hinreichend kleinem linearem Defekt und \(m\ge m_0\) ein unabhängiges linkes Paar wie in §3.2 gewählt werden kann, für dessen Diagonaloperator \(T\) eine Menge von höchstens \(s\) Eigenwerten existiert, deren Koordinatenraum \(Z\) die Bedingung

\[
 \dim(V\cap Z)\ge\theta m
\tag{B*}
\]

erfüllt. Der Raum \(Z\) ist die direkte Summe der entsprechenden ganzen Koordinateneigenräume, nicht ein beliebiger Unterraum. Dieses Lemma ist für feste endliche Körper mit \(\theta=1,s=q^3+1\) bewiesen. Für beliebige Körper fehlt es; es ist nur eine mögliche, vermutlich starke zusätzliche Strukturforderung.

**Beweis der Steigungsfolge.** Setze \(V'=V\cap Z\). Da \(Z\) invariant ist, hat \(V'\) keinen nichtnull Eigenvektor, und \(TV'\subseteq Z\). Der natürliche Quotient \(Z/(V\cap Z)\to F^{S_0}/V\) ist injektiv. Deshalb gilt

\[
 \dim(V'+TV')-\dim V'\le\dim(V+TV)-\dim V=k(u_0,u_1).
\]

Auf \(Z\) hat \(T\) höchstens \(s\) Eigenwerte. (12) gibt \(\theta m\le(s-1)k(u_0,u_1)\). Mit (13) folgt \(e\ge3\theta m/[5(s-1)]\). Wenn (B*) nur für Defekte \(e<\varepsilon_0m\) beansprucht wird, folgt insgesamt die Steigung mit \(\varepsilon=\min\{\varepsilon_0,3\theta/[5(s-1)]\}\). Ohne eine solche Einschränkung genügt \(\varepsilon=3\theta/[5(s-1)]\). Diese Folgerung ist wieder charakteristikfrei.

## 7. Endpunkt, Prüfauftrag und Abbruch

1. Die exakte Defektbilanz (3) und die echte Kerndefektschranke (5) sind für alle Körper hergeleitet. Insbesondere ist \(b=o(m)\) mit einem großen gemeinsamen Kern verträglich; die Verkürzung auf zwei Dimensionen hat dann aber keinen konstant engen Zielraum mehr.
2. Die erste Route hat den lokalen Ausschluss (10) und die globale Quadratproduktabschätzung (11) geliefert. Beide tragen über jedem Körper. Für eine neue universelle Steigung fehlt gerade die aus echten gemischten Rückkehrbedingungen zu gewinnende strukturelle Rangabsenkung (A*) oder ein Ersatz. Das statische Modell zeigt präzise, warum bloße Kern- und Sternstabilität einschließlich des Quadrikenausschlusses nicht ausreicht.
3. Die zweite Route liefert die explizite lineare Schranke (S) über jedem **festen endlichen Körper**, über \(\mathbb F_2\) insbesondere 8,075. Sie erklärt, warum ein linear wachsender kleiner Defekt dort nicht alle langen Ketten zerstören kann: Das Spektrum ist durch \(q^3+1\) fest beschränkt. Eine gleichmäßige Spektralbegrenzung für unendliche Körper ist nicht bewiesen.
4. Kein universelles \(\varepsilon>0\) behauptet. Kein Ausweichen auf 425, 525 oder eine Reihe kleiner Breiten. Hier endet der Auftrag gemäß Abbruchregel.

**Unabhängig gegenzulesen:** insbesondere (i) die Wahl von \(x_0\) nach dem Minorenargument in §3.3 und die gleichzeitige Verfügbarkeit der starken Normalform; (ii) das Maximalrangargument \(F_i(N)\subset I\) und die Konstante \(25/4\); (iii) der neue lokale Quadrikenausschluss bei zwei Rückkehrvektoren, einschließlich des Körperfalls 2; (iv) das Spektralkettenlemma mit \(s-1\) Schnitten und die Zählung \(q^3+1\), insbesondere die Beschränkung auf ursprüngliche linke Formen; (v) die exakten Sternränge des statischen Modells und die Unterscheidung zwischen Quadrikenausschluss und voller Rückkehr. Keine Prioritätsaussage, keine externe Literaturprüfung über die vorgegebenen Quellen hinaus, kein Statuswechsel, keine Repo-Änderung.
