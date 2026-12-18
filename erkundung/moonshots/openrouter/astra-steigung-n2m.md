Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| **Über jedem unendlichen Körper gibt es eine explizite Familie exakter Zerlegungen mit \(r=(n+2)m+o(m)\).** Die gesuchte Steigung wäre damit in dieser Allgemeinheit falsch. | hergeleitet (§1–2), über die Produktregel für formale Ableitungen und Interpolation | Unabhängiges Gegenlesen der Konstruktion und der Termzählung. |
| Für \(m=\binom{d+2n-1}{2n-1}\) hat die Familie \(r=(n+2)m+\frac{2(2n-1)}{d+1}m\) Terme. | hergeleitet (§2) | Kein asymptotischer Grenzübergang in der Zerlegung selbst nötig. |
| **Die Familie realisiert Fables Hindernis:** \((n-2)m-O_n(m/d)\le\kappa_0\le(n-2)m\). Dabei gilt die volle Brent-Identität. | hergeleitet (§3), direkte Bestimmung von \(K_{\rm const}\) als Syzygienraum | Gegenlesen der Identifikation mit den Termen der Interpolation. |
| Yangs \(\operatorname{rk}L\) ist in dieser Familie \(O_n(m/d)=o(m)\). | hergeleitet (§4), direkte Berechnung des spurlosen Schnitts | Abgleich der Notation mit dem Original-PDF. |
| Auch für **minimale** Zerlegungen über unendlichen Körpern kann die gewünschte lineare Lücke bei \(\kappa_0\) nicht gelten. | hergeleitet (§5), zusätzlich mit einem elementaren Vier-Punkte-Argument anstelle der Bündelrechnung | Gegenlesen der Kombination mit Yang. |
| **Über einem festen endlichen Körper \(\mathbb F_q\) ergibt sich dagegen eine echt größere Steigung:** \(n+2+\frac{n-4}{2(n-1)}\frac{q^{n-2}-1}{q^n-1}\). | hergeleitet (§6), über die endliche Menge linker Richtungen | Unabhängige Prüfung, insbesondere der Körpererweiterung im Normalisierungsschritt. |
| Dots Reduktion der ungekürzten Brent-Identität auf aktive Terme enthält eine unzulässige Identifikation. Die neue Familie liefert dafür einen konkreten Test. | hergeleitet und gerechnet (§7) | Die Termzahlschranke selbst könnte noch auf anderem Weg gelten. |

**übernommen (Quelle).** Autorbezeichnung gemäß Auftrag: OpenAI GPT 6.3 Astra über OpenRouter, Denkstufe high (Modell- und Routingangaben nicht unabhängig verifiziert). Bezugsstand: `github.com/Justus42/matmul-rank-n2m`, Commit `4862177c`. Verwendet wurden die drei im Auftrag wiedergegebenen Dateien. Kein direkter Zugriff auf das Repo oder das Yang-PDF, keine externe Literaturprüfung, keine Repo-Änderung.

# Eine exakte Zerlegung aus der Produktregel

**hergeleitet.** Mein wichtigster Befund ist ein Gegenentwurf zur erhofften unteren Schranke. Die Konstruktion ist überraschend kurz. Sie braucht weder eine Degeneration noch eine Grenzwertrechnung mit den Tensoren noch eine Erweiterung des Grundkörpers, sofern dieser unendlich ist.

**hergeleitet.** Die Grundidee ist, die \(m\) Spalten als Koeffizienten homogener Polynome aufzufassen. Die linke Eingabematrix wird durch eine einzige Linearform \(a\) dargestellt. Dann ist die gewünschte Matrixmultiplikation der Kommutator zwischen der Multiplikation mit \(a\) und einem geeigneten Differentialoperator. Beide Teile des Kommutators lassen sich durch gewöhnliche skalare Auswertungsmultiplikationen berechnen.

---

## 1. Die Konstruktion

### 1.1 Polynome als Spaltenraum

**hergeleitet.** Sei \(F\) zunächst ein unendlicher Körper beliebiger Charakteristik. Betrachte den Polynomring in \(2n\) Variablen

\[
P=F[X_{10},X_{11},\ldots,X_{n0},X_{n1}]
\]

und seinen homogenen Grad-\(d\)-Teil \(P_d\). Schreibe

\[
N_d=\dim P_d=\binom{d+2n-1}{2n-1}.
\]

Wähle \(d\ge1\) und setze

\[
m=N_d.
\]

**hergeleitet.** Identifiziere \(F^m\) mittels der Monombasis mit \(P_d\). Eine rechte Eingabematrix \(B\in F^{2\times m}\) entspricht damit einem Paar

\[
(f_0,f_1)\in P_d^2.
\]

Eine Ausgabe in \(F^{n\times m}\) entspricht einem Tupel in \(P_d^n\).

**hergeleitet.** Der linken Eingabematrix \(A\in F^{n\times2}\) ordne die Linearform

\[
a=a_A(X)=\sum_{i=1}^n\sum_{k=0}^1 A_{ik}X_{ik}
\]

zu. Insbesondere gilt für die formalen Ableitungen

\[
\partial_{ik}a=A_{ik},
\qquad
\partial_{ik}:=\frac{\partial}{\partial X_{ik}}.
\]

Die gesuchte Ausgabe besteht aus den \(n\) Polynomen

\[
(AB)_i=A_{i0}f_0+A_{i1}f_1.
\]

### 1.2 Die entscheidende Identität

**hergeleitet.** Definiere die linearen Differentialoperatoren

\[
D_i(f_0,f_1)=\partial_{i0}f_0+\partial_{i1}f_1.
\]

Die Produktregel gibt

\[
\begin{aligned}
D_i(af_0,af_1)
&=(\partial_{i0}a)f_0+(\partial_{i1}a)f_1\\
&\quad+a(\partial_{i0}f_0+\partial_{i1}f_1)\\
&=A_{i0}f_0+A_{i1}f_1+aD_i(f_0,f_1).
\end{aligned}
\]

Also:

\[
\boxed{
(AB)_i
=
D_i(af_0,af_1)-aD_i(f_0,f_1).
}
\tag{1}
\]

**hergeleitet.** Das ist eine exakte Identität im Polynomring. Insbesondere enthält sie keine Division durch \(d\), keine Fakultäten und keine Annahme über die Charakteristik.

**hergeleitet.** Für die gesamte Matrixmultiplikation genügen somit die folgenden \(n+2\) Polynommultiplikationen:

| Zu berechnendes Produkt | Anzahl | Ergebnisraum |
|---|---:|---|
| \(af_0,\ af_1\) | \(2\) | \(P_{d+1}\) |
| \(aD_i(f_0,f_1)\), \(1\le i\le n\) | \(n\) | \(P_d\) |

**hergeleitet.** Alle übrigen Operationen sind linear in den Eingaben beziehungsweise linear in den bereits berechneten Produkten. Insbesondere ist das gleichzeitige Auftreten aller \(n\) Ableitungen von \(af_0\) und \(af_1\) kostenlos im Sinn des Tensorrangs.

### 1.3 Auswertung und Interpolation

**hergeleitet.** Über einem unendlichen Körper spannen die Punktauswertungen auf \(P_e\) den gesamten Dualraum \(P_e^*\) auf. Andernfalls gäbe es ein von null verschiedenes Polynom aus \(P_e\), das auf ganz \(F^{2n}\) verschwindet.

Es lassen sich daher \(N_e\) Punkte \(p_1,\ldots,p_{N_e}\) wählen, sodass

\[
P_e\longrightarrow F^{N_e},
\qquad
g\longmapsto (g(p_j))_j
\]

ein linearer Isomorphismus ist.

**hergeleitet.** Ist \(g\in P_{e-1}\), dann lässt sich \(ag\in P_e\) mit genau \(N_e\) skalaren Produkten der Form

\[
a(p_j)\,g(p_j)
\]

und anschließender linearer Interpolation berechnen. Sowohl \(a(p_j)\) als auch \(g(p_j)\) sind Linearformen in der jeweils zugehörigen Eingabe.

**hergeleitet.** Auf (1) angewandt ergibt das unmittelbar

\[
\boxed{
R_F(\langle n,2,N_d\rangle)
\le 2N_{d+1}+nN_d.
}
\tag{2}
\]

Die Produkte mit Ergebnisgrad \(d+1\) verwenden eine Interpolationsbasis von \(P_{d+1}\), die Produkte mit Ergebnisgrad \(d\) eine von \(P_d\). Die beiden Punktmengen müssen nicht übereinstimmen.

---

## 2. Termzahl und asymptotische Steigung

**gerechnet.** Es gilt

\[
\frac{N_{d+1}}{N_d}
=
\frac{d+2n}{d+1}
=
1+\frac{2n-1}{d+1}.
\]

Einsetzen in (2) liefert für \(m=N_d\)

\[
\begin{aligned}
r
&=nm+2N_{d+1}\\
&=(n+2)m+\frac{2(2n-1)}{d+1}m.
\end{aligned}
\]

Damit:

\[
\boxed{
\frac{r}{m}=n+2+\frac{4n-2}{d+1}.
}
\tag{3}
\]

**gerechnet.** Insbesondere für das im Auftrag hervorgehobene \(n=5\):

\[
m=\binom{d+9}{9},
\qquad
r=7m+\frac{18m}{d+1}.
\]

| \(d\) | Obere Schranke für \(r/m\) |
|---:|---:|
| \(17\) | \(8\) |
| \(179\) | \(7{,}1\) |
| \(1799\) | \(7{,}01\) |
| \(17999\) | \(7{,}001\) |

**hergeleitet.** Bereits diese Teilfolge widerspricht jeder unteren Schranke der Form

\[
R_F(\langle n,2,m\rangle)
\ge(n+2+\varepsilon)m-O(1)
\]

mit festem \(\varepsilon>0\) über einem unendlichen Körper.

**hergeleitet.** Man kann auch die Lücken zwischen den \(N_d\) schließen. Wähle für beliebiges \(m\) das kleinste \(d\) mit \(N_d\ge m\), ergänze die rechte Eingabe durch Nullspalten und projiziere die Ausgabe zurück. Dann ist

\[
N_d-m=O_n(d^{2n-2}),
\qquad
m=\Theta_n(d^{2n-1}).
\]

Daraus folgt

\[
\boxed{
R_F(\langle n,2,m\rangle)
\le
(n+2)m+
O_n\!\left(m^{1-\frac1{2n-1}}\right).
}
\tag{4}
\]

**übernommen (Quelle: Gemini-Nachlese zu Yang, Teil 1–2).** Für \(n\ge5\) steht dem die untere Schranke \(R_F(\langle n,2,m\rangle)\ge(n+2)m\) gegenüber. Die dafür benötigte Dimensionsrechnung wird in §6 noch einmal nachvollzogen.

**hergeleitet.** Zusammen ergäbe sich für jedes feste \(n\ge5\) über jedem unendlichen Körper

\[
\boxed{
\lim_{m\to\infty}
\frac{R_F(\langle n,2,m\rangle)}m
=n+2.
}
\tag{5}
\]

**hergeleitet.** Die Konstruktion aus §1 funktioniert sogar mit einer beliebigen festen inneren Dimension \(p\): Man nimmt \(np\) Variablen und \(p\) Polynome \(f_k\). Die identische Produktregel liefert

\[
R_F(\langle n,p,N_d\rangle)
\le nN_d+pN_{d+1},
\qquad
N_d=\binom{d+np-1}{np-1}.
\]

Damit wäre \(n+p\) über unendlichen Körpern allgemein eine asymptotische **obere** Schranke für die Steigung bei festem \(n,p\). Das könnte den Literaturbefund aus dem Auftrag strukturell erklären.

---

## 3. Direkte Bestimmung von \(K_{\rm const}\)

**hergeleitet.** Die Konstruktion lässt sich unmittelbar in Fables Termnotation übersetzen. Sie liefert damit nicht nur eine obere Rangschranke, sondern eine konkrete Antwort auf die Frage, wie ein großer Raum \(K_{\rm const}\) mit vollem Brent vereinbar sein kann.

### 3.1 Zwei Termklassen

**hergeleitet.** Wähle Interpolationspunktmengen

\[
\mathcal P\subset F^{2n},\quad |\mathcal P|=N_{d+1},
\qquad
\mathcal Q\subset F^{2n},\quad |\mathcal Q|=N_d,
\]

wie in §1.3.

Die Terme der Zerlegung sind:

| Klasse | Index | Linke Linearform | Rechte Linearform |
|---|---|---|---|
| I | \(p\in\mathcal P,\ j\in\{0,1\}\) | \(a(p)\) | \(f_j(p)\) |
| II | \(q\in\mathcal Q,\ 1\le b\le n\) | \(a(q)\) | \(-D_b(f_0,f_1)(q)\) |

**hergeleitet.** Die Ausgabematrizen \(C_r\) sind ebenfalls explizit. Bezeichne die Interpolationspolynome zu \(p\) mit \(\ell_p\in P_{d+1}\) und zu \(q\) mit \(u_q\in P_d\). Dann gilt

\[
C_{p,j}
=
(\partial_{1j}\ell_p,\ldots,\partial_{nj}\ell_p),
\]

und

\[
C_{q,b}=e_bu_q.
\]

Mit diesen Ausgaben ist die Summe der Produkttensoren genau (1).

### 3.2 Die skalaren Bedingungen

**hergeleitet.** Identifiziere eine Matrix \(t\in F^{n\times m}\) zeilenweise mit

\[
(t_1,\ldots,t_n)\in P_d^n
\]

und definiere

\[
G_k(t)=\sum_{i=1}^n X_{ik}t_i
\in P_{d+1},
\qquad k=0,1.
\]

**hergeleitet.** Für einen Term der Klasse I hat die Matrix \(A_r^TtB_r^T\) die Einträge

\[
(A_r^TtB_r^T)_{kl}
=
\delta_{lj}G_k(t)(p).
\]

Sie besitzt höchstens eine von null verschiedene Spalte. Ist sie skalar, muss sie daher null sein.

Über alle Punkte \(p\in\mathcal P\) folgt mittels Interpolation

\[
G_0(t)=G_1(t)=0.
\tag{6}
\]

**hergeleitet.** Für einen Term der Klasse II bekommt man dagegen

\[
\begin{aligned}
(A_r^TtB_r^T)_{kl}
&=-\sum_i q_{ik}\,(\partial_{bl}t_i)(q)\\
&=\delta_{kl}t_b(q)-(\partial_{bl}G_k(t))(q).
\end{aligned}
\]

Die zweite Zeile ist wieder nur die Produktregel.

Unter (6) vereinfacht sich die Matrix zu

\[
A_r^TtB_r^T=t_b(q)I_2.
\tag{7}
\]

**hergeleitet.** Die Bedingungen der Klasse II folgen somit vollständig aus denen der Klasse I. Insgesamt erhalten wir die exakte Beschreibung

\[
\boxed{
K_{\rm const}
=
\ker\left(
P_d^n\longrightarrow P_{d+1}^2,\quad
t\longmapsto
\begin{pmatrix}
X_{10}&\cdots&X_{n0}\\
X_{11}&\cdots&X_{n1}
\end{pmatrix}t
\right).
}
\tag{8}
\]

**hergeleitet.** Das ist der Grad-\(d\)-Syzygienraum einer generischen \(2\times n\)-Matrix. Insbesondere ist \(\kappa_0\) hier kein abstrakter Parameter mehr, sondern die Dimension des Kerns einer konkret angegebenen linearen Abbildung.

### 3.3 Dimensionsschranken

**hergeleitet.** Die Zielraumdimension in (8) gibt sofort

\[
\kappa_0\ge nN_d-2N_{d+1}.
\]

**hergeleitet.** Umgekehrt ist die Einschränkung der Abbildung in (8) auf die ersten beiden Komponenten \(t_1,t_2\) injektiv. Die entsprechende quadratische Determinante

\[
X_{10}X_{21}-X_{11}X_{20}
\]

ist ein von null verschiedenes Polynom, und \(P\) ist ein Integritätsbereich. Die Abbildung in (8) hat damit Rang mindestens \(2N_d\).

**gerechnet.** Zusammengenommen:

\[
\boxed{
(n-2)m-\frac{4n-2}{d+1}m
\ \le\ \kappa_0\ \le\ (n-2)m.
}
\tag{9}
\]

Für \(n=5\) lautet das

\[
3m-\frac{18m}{d+1}
\le\kappa_0\le3m.
\]

**hergeleitet.** Genau die von Fable gesuchte lineare Lücke fehlt also in dieser Familie. Hier ist das nicht die Folge eines zu schwachen Abzählarguments: Der Raum selbst erreicht asymptotisch die kritische Dimension.

**hergeleitet.** Zugleich sieht man in (7), wo die aktiven Terme sitzen. Alle Terme der Klasse I sind inaktiv. Die Klasse II liefert die skalaren Auswertungen

\[
\lambda_{q,b}(t)=t_b(q).
\]

Sie rekonstruieren gemeinsam durch Interpolation jedes \(t\in K_{\rm const}\). Damit wird Fables skalare Rekonstruktionsidentität besonders einfach sichtbar.

---

## 4. Yangs \(\operatorname{rk}L\) in derselben Familie

**übernommen (Quelle: Fable, §1).** Für einen inneren Basispunkt \(x=(x_0,x_1)\) und die dazu spurlose Richtung \(y=(-x_1,x_0)\) gilt

\[
m+\operatorname{rk}L=\dim S_x
\]

am entsprechend normalisierten Basispunkt, wobei \(S_x\) von den spurlos ausgewerteten Produkttensoren erzeugt wird.

**hergeleitet.** Setze

\[
L_i(X)=x_0X_{i0}+x_1X_{i1},
\qquad
G_x(t)=\sum_iL_i(X)t_i.
\]

Die \(L_i\) sind für jedes \(x\ne0\) linear unabhängig.

**hergeleitet.** Für Klasse I ist die spurlose Auswertung auf \(t\) gleich

\[
y_jG_x(t)(p).
\]

Die Auswertungen der Klasse I verschwinden gemeinsam also genau dann, wenn \(G_x(t)=0\).

**hergeleitet.** Für Klasse II erhält man mit

\[
\partial_{b,y}=y_0\partial_{b0}+y_1\partial_{b1}
\]

den Ausdruck

\[
-\sum_iL_i(q)(\partial_{b,y}t_i)(q)
=
-(\partial_{b,y}G_x(t))(q),
\]

denn

\[
\partial_{b,y}L_i=\delta_{bi}(x_0y_0+x_1y_1)=0.
\]

Auch hier fügen die Terme der Klasse II dem gemeinsamen Kern keine Bedingung hinzu.

**hergeleitet.** Somit gilt exakt

\[
\dim S_x
=
\dim\left(\sum_iL_iP_d\right).
\]

Nach einem linearen Variablenwechsel sind die \(L_i\) die ersten \(n\) von \(2n\) Variablen. Ihr Ideal enthält im Grad \(d+1\) alle Monome außer denjenigen, die ausschließlich aus den übrigen \(n\) Variablen bestehen. Daher

\[
\dim S_x
=
N_{d+1}-\binom{d+n}{n-1}.
\]

**gerechnet.** Mit \(m=N_d\) folgt

\[
\boxed{
\operatorname{rk}L
=
\frac{2n-1}{d+1}m
-
\binom{d+n}{n-1}.
}
\tag{10}
\]

Insbesondere

\[
\operatorname{rk}L=o(m).
\]

**hergeleitet.** Die Berechnung gilt sogar für jeden von null verschiedenen Basispunkt \(x\), nicht nur generisch. Für die Identifikation mit Yangs normalisierter Abbildung genügt anschließend die Wahl eines zulässigen Basispunkts.

**hergeleitet.** Das ist die gesuchte Erweiterung des Krylov-Modells aus der Gemini-Nachlese zu einer vollständigen Matrixmultiplikationszerlegung. Der kleine Schnitt entsteht hier durch ein kommutatives Polynommodell; die zunächst fehlenden Gleichungen mit der zweiten inneren Richtung werden durch die Produktregel hergestellt.

---

## 5. Warum auch Minimalität die \(\kappa_0\)-Strategie nicht rettet

**hergeleitet.** Die Konstruktion aus §1 beansprucht nicht, für jedes \(d\) minimal zu sein. Deshalb ist zunächst noch denkbar, die gewünschte obere Schranke für \(\kappa_0\) ausschließlich für minimale Zerlegungen zu formulieren.

Das folgende Argument schließt auch diesen Ausweg aus, sofern die Yang-Ungleichung eingesetzt wird.

### 5.1 Fables Bündelungleichung durch vier Punkte

**hergeleitet.** Hier gibt es eine zusätzliche Vereinfachung: Für Fables Ungleichung (★) benötigt man weder die Zerfällung eines Vektorbündels noch eine Gradschranke.

Sei eine minimale Zerlegung gegeben. Setze

\[
s=\operatorname{rk}L,\qquad
Y=K_{\rm const}^{\perp},\qquad
\delta=r-(n+2)m.
\]

Wir arbeiten gegebenenfalls über einer unendlichen Erweiterung.

**übernommen (Quelle: Fable, §2–3).** Die Produkttensoren einer minimalen Zerlegung sind linear unabhängig. Ihre spurlosen Auswertungen bilden einen Raum \(\mathcal T\) von quadratischen, matrixwertigen Formen mit

\[
\dim\mathcal T=r-nm.
\]

Für \(x\in\mathbb P^1\) ist der Auswertungsraum \(S_x\); der Spann aller Koeffizienten der Formen aus \(\mathcal T\) ist \(Y\).

**hergeleitet.** Wähle vier verschiedene generische Punkte \(x_1,x_2,x_3,x_4\) und setze \(S_i=S_{x_i}\). Dann gilt

\[
\dim S_i=m+s.
\]

Die Auswertung an den ersten drei Punkten liefert eine injektive Abbildung

\[
\mathcal T\hookrightarrow S_1\oplus S_2\oplus S_3.
\]

Bezeichne das Bild mit \(T\).

**hergeleitet.** Durch quadratische Interpolation ist die Auswertung am vierten Punkt eine feste Linearkombination der ersten drei Auswertungen:

\[
\psi(v_1,v_2,v_3)=c_1v_1+c_2v_2+c_3v_3.
\]

Alle drei Koeffizienten sind von null verschieden. Daher ist

\[
\operatorname{im}\psi
=S_1+S_2+S_3=Y.
\]

Die letzte Gleichheit folgt ebenfalls durch Interpolation der Koeffizienten.

Auf dem Unterraum \(T\) gilt dagegen

\[
\psi(T)=S_4.
\]

**hergeleitet.** Mit dem Rangsatz folgt

\[
\begin{aligned}
r-nm
=\dim T
&\le \dim\ker\psi+\dim S_4\\
&=3(m+s)-\dim Y+(m+s).
\end{aligned}
\]

Also genau

\[
\boxed{
\dim Y+(r-nm)\le4(m+s).
}
\tag{11}
\]

**hergeleitet.** Mit \(\dim Y=nm-\kappa_0\) ist dies Fables (★):

\[
\kappa_0\ge(n-2)m+\delta-4s.
\tag{12}
\]

Das Vier-Punkte-Argument beseitigt insbesondere die im Fable-Bericht noch zum Gegenlesen gestellte Bündelfrage.

### 5.2 Anwendung auf minimale Zerlegungen

**übernommen (Quelle: Gemini-Nachlese, Yang Gleichung (2) und Lemma 11).** Für \(n\ge5\) gilt

\[
\delta\ge c_ns,
\qquad
c_n=\frac{n-4}{2(n-1)}>0.
\tag{13}
\]

**hergeleitet.** Über einem unendlichen Körper liefert §2 für den minimalen Rang

\[
0\le\delta
=O_n\!\left(m^{1-\frac1{2n-1}}\right).
\]

Aus (13) folgt damit für jede minimale Zerlegung am generischen Basispunkt

\[
s=o(m).
\]

Einsetzen in (12) ergibt sogar

\[
\boxed{
\kappa_0\ge
(n-2)m-
\frac{7n-4}{n-4}\,\delta.
}
\tag{14}
\]

Insbesondere ist für minimale Zerlegungen

\[
\boxed{
\kappa_0\ge(n-2)m-o(m).
}
\tag{15}
\]

**hergeleitet.** Eine universelle obere Schranke \(\kappa_0\le(n-2-\varepsilon)m\) für minimale Zerlegungen wäre daher mit der expliziten oberen Rangschranke aus §1 unvereinbar.

---

## 6. Der andere Befund: Über festen endlichen Körpern wächst \(\operatorname{rk}L\) linear

**hergeleitet.** Die Unendlichkeit des Körpers in §1 ist keine bloße Bequemlichkeit. Sie wird für die Auswertung in genügend vielen verschiedenen Punkten verwendet. Bei einem festen endlichen Körper lässt sich die endliche Zahl der linken Richtungen umgekehrt für eine untere Schranke ausnutzen.

### 6.1 Eine Injektivität für alle rationalen linken Richtungen gleichzeitig

**hergeleitet.** Sei nun \(F=\mathbb F_q\), und sei eine Zerlegung über \(F\) gegeben. Nullterme seien entfernt. Erweitere die Skalare auf einen unendlichen Körper \(K\supseteq F\), behalte aber die ursprünglichen Termmatrizen \(A_r\) über \(F\).

Für \(v\in F^n\setminus\{0\}\) und \(x\in K^2\) schreibe

\[
M_v(x)=\operatorname{diag}_r(v^TA_rx).
\]

Wähle \(x\) so, dass gleichzeitig für alle Terme und alle \(v\in F^n\setminus\{0\}\) gilt:

\[
v^TA_rx=0
\quad\Longleftrightarrow\quad
v^TA_r=0.
\tag{16}
\]

Das ist möglich, weil nur endlich viele echte lineare Unterräume von \(K^2\) vermieden werden müssen.

**hergeleitet.** Behauptung: Für jedes solche \(v\) ist die Abbildung

\[
M_v(x)\mathcal B:K^{2\times m}\longrightarrow K^r
\]

injektiv.

Denn aus \(M_v(x)\mathcal B(B)=0\) folgt durch (16) für beide inneren Standardrichtungen \(e_k\)

\[
M_v(e_k)\mathcal B(B)=0.
\]

Anwendung von \(W\) und Brent gibt

\[
(ve_k^T)B=0
\qquad(k=0,1).
\]

Da \(v\ne0\), verschwinden beide Zeilen von \(B\).

**hergeleitet.** Das Argument benutzt die volle Brent-Identität und die Tatsache, dass die \(A_r\) ursprünglich über \(\mathbb F_q\) definiert sind. Es verlangt nicht, dass die Zerlegung über \(K\) minimal bleibt.

### 6.2 Viele Nullkoordinaten auf einer Informationsmenge

**hergeleitet.** Setze \(y=(-x_1,x_0)\) und

\[
U=\{\mathcal B(yu^T):u\in K^m\}\subseteq K^r.
\]

Wähle \(v_0\in K^n\) so, dass \(M_{v_0}(x)\) invertierbar ist, und setze

\[
J=M_{v_0}(x)U.
\]

Dann gilt \(\dim J=m\). Wähle eine Koordinatenmenge \(I\subseteq\{1,\ldots,r\}\) mit \(|I|=m\), sodass

\[
J\longrightarrow K^I
\]

ein Isomorphismus ist.

**hergeleitet.** Für \(v\in F^n\setminus\{0\}\) definiere

\[
Z_v=\{r\in I:v^TA_r=0\}.
\]

Der Raum \(M_v(x)U\) besitzt nach §6.1 Dimension \(m\), verschwindet aber auf allen Koordinaten in \(Z_v\).

Dagegen projiziert \(J\) surjektiv auf diese Koordinaten. Deshalb

\[
\dim(J+M_v(x)U)\ge m+|Z_v|.
\]

Da beide Räume im vollständigen spurlosen Schnittbild liegen, folgt

\[
\boxed{
\operatorname{rk}L\ge |Z_v|.
}
\tag{17}
\]

### 6.3 Mittelung über den endlichen Körper

**gerechnet.** Für jeden festen Term \(r\in I\) hat \(A_r^T:F^n\to F^2\) Rang höchstens zwei. Folglich gibt es mindestens

\[
q^{n-2}-1
\]

von null verschiedene Vektoren \(v\in F^n\), für die \(v^TA_r=0\) gilt.

Durch Summieren über \(r\in I\) erhält man

\[
\sum_{v\in F^n\setminus\{0\}}|Z_v|
\ge m(q^{n-2}-1).
\]

Für mindestens ein \(v\) gilt daher

\[
|Z_v|\ge m\frac{q^{n-2}-1}{q^n-1}.
\]

Mit (17):

\[
\boxed{
\operatorname{rk}L
\ge
\frac{q^{n-2}-1}{q^n-1}\,m.
}
\tag{18}
\]

### 6.4 Kontrolle der verwendeten Yang-Ungleichung

**übernommen (Quelle: Gemini-Nachlese, Teil 1, Yang Lemma 10 und 11).** Nach dem Basiswechsel auf \(x\) und \(v_0\) ist \(D(e_{0,0})\) invertierbar. Bezeichne die zugehörigen Diagonalmatrizen mit \(D_i=D(e_{i,0})\) und \(D'_0=D(e_{0,1})\). Schreibe \(U(u)\) beziehungsweise \(V(u)\) für die Bilder der unteren beziehungsweise oberen Zeileneingabe unter \(\mathcal B\). Dann ist

\[
J=D_0U(K^m),
\]

\[
l(u)=\sum_{i=1}^{n-1}D_iU(u_i),
\qquad
g(w)=D'_0U(w)-D_0V(w).
\]

**hergeleitet.** Zur Kontrolle des entscheidenden Schritts: Liegt \((u,c)\) im Kern von Yangs \(\Phi\), so gelten

\[
l(u)\in J,\qquad
g(u_i)-h(c)_i\in J.
\]

Die kommutierenden Diagonalmatrizen und die Alterniertheit von \(c\) liefern

\[
D'_0l(u)-\sum_iD_i(g(u_i)-h(c)_i)
=
D_0\sum_iD_iV(u_i).
\]

Die linke Seite liegt in \(D'_0J+\sum_iD_iJ\). Nach Anwendung von \(WD_0^{-1}\) folgt aus Brent

\[
\sum_{i=1}^{n-1}e_i u_i^T
\in e_0K^{1\times m}.
\]

Somit sind alle \(u_i=0\). Der verbleibende Kern ist genau der Kern der schiefen Erweiterung \(H\).

**hergeleitet.** Der Dimensionsvergleich gibt deshalb für \(s=\operatorname{rk}L\)

\[
(n-1)m+\operatorname{rk}H
\le
s+(n-1)(r-(n+1)m),
\]

also

\[
r\ge(n+2)m+\frac{\operatorname{rk}H-s}{n-1}.
\tag{19}
\]

**übernommen (Quelle: Gemini-Nachlese, Teil 1, Yang Lemma 11).** Die elementare Abschätzung für die schiefe Erweiterung ist

\[
2\operatorname{rk}H\ge(n-2)s.
\]

Sie folgt aus der im Auftrag wiedergegebenen Isomorphie der Abbildung auf zwei alternierenden Matrizen mit Zeilensummen \(c_{i,:}+c'_{i+1,:}\). Die Division durch zwei findet nur auf Ebene der ganzzahligen Dimensionen statt.

**hergeleitet.** Damit gilt aus (19) tatsächlich die in §5 eingesetzte Schranke

\[
r\ge(n+2)m+\frac{n-4}{2(n-1)}s.
\]

Hierfür wird keine zusätzliche starke Normalisierung benötigt.

### 6.5 Die Steigung über \(\mathbb F_q\)

**hergeleitet.** Kombination mit (18) liefert

\[
\boxed{
R_{\mathbb F_q}(\langle n,2,m\rangle)
\ge
\left(
n+2+
\frac{n-4}{2(n-1)}
\frac{q^{n-2}-1}{q^n-1}
\right)m.
}
\tag{20}
\]

Der Zusatz ist für jedes feste \(q\) und \(n\ge5\) strikt positiv.

**gerechnet.** Für \(n=5\) erhält man:

| Grundkörper | Zusatz zur Steigung \(7\) | Untere Schranke für \(R/m\) |
|---|---:|---:|
| \(\mathbb F_2\) | \(\frac7{248}\) | \(7{,}0282258\ldots\) |
| \(\mathbb F_3\) | \(\frac{13}{968}\) | \(7{,}0134297\ldots\) |
| \(\mathbb F_5\) | \(\frac{31}{6248}\) | \(7{,}0049615\ldots\) |

**hergeleitet.** Insbesondere ergäbe sich für das kleinste angefragte \(n\) über dem kleinsten Körper

\[
\boxed{
R_{\mathbb F_2}(\langle5,2,m\rangle)
\ge\left(7+\frac7{248}\right)m.
}
\tag{21}
\]

**hergeleitet.** Es gibt keinen Widerspruch zu §1. Bei der oberen Schranke müssen die Auswertungsprodukte selbst über dem Grundkörper stattfinden. Bei der unteren Schranke darf man dagegen eine bereits vorhandene Zerlegung zur Analyse in einen größeren Körper übertragen und sich weiterhin zunutze machen, dass ihre ursprünglichen Koeffizienten aus \(\mathbb F_q\) stammen.

---

## 7. Eine Korrektur zu Dots Argument über aktive Terme

**übernommen (Quelle: `chatgpt-kappa0.md`, §1).** Dots Bericht verwendet die Identität

\[
t\otimes\operatorname{tr}
=
\sum_{r\ {\rm aktiv}}
t(C_r)\,\alpha_r\otimes\beta_r
\qquad(t\in K_{\rm const}).
\tag{22}
\]

**hergeleitet.** Hier sehe ich einen eigenständigen Fehler. Aus der Inaktivität eines Terms folgt

\[
A_r^TtB_r^T=0
\qquad\text{für alle }t\in K_{\rm const}.
\]

Daraus folgt nicht

\[
t(C_r)=0
\qquad\text{für alle }t\in K_{\rm const}.
\]

Die erste Bedingung betrifft die beiden Eingabefaktoren des Terms, die zweite den Ausgabefaktor. Die volle Brent-Identität verbindet diese Informationen über eine Summe, nicht termweise.

**hergeleitet.** Die Differentialkonstruktion erlaubt sogar einen expliziten Test, bei dem (22) als Summenidentität scheitert.

### 7.1 Ein Test in Grad drei

**gerechnet.** Arbeite über einem unendlichen Körper, mit \(n\ge3\) und \(d=3\). Die Paarung zwischen den Koeffizientenvektoren sei die gewöhnliche Koordinatenpaarung in der Monombasis.

Schreibe

\[
\Delta_{ij}=X_{i0}X_{j1}-X_{i1}X_{j0}
\]

und wähle

\[
t=X_{20}(\Delta_{23},-\Delta_{13},\Delta_{12},0,\ldots,0).
\]

Die beiden Determinantenrelationen ergeben

\[
\sum_iX_{i0}t_i=\sum_iX_{i1}t_i=0.
\]

Also liegt \(t\) nach (8) in \(K_{\rm const}\).

**gerechnet.** Setze ferner

\[
L_0=X_{20}+X_{30},
\qquad
L_1=X_{21}+X_{31},
\]

\[
f_0=L_0^2L_1,
\qquad
f_1=-L_0L_1^2.
\]

Für \(i=2,3\) gilt

\[
\partial_{i0}f_0=2L_0L_1,
\qquad
\partial_{i1}f_1=-2L_0L_1.
\]

Für die übrigen \(i\) sind beide Ableitungen null. Folglich

\[
D_i(f_0,f_1)=0
\qquad\text{für alle }i.
\tag{23}
\]

**hergeleitet.** Damit verschwinden auf dieser rechten Eingabe sämtliche Terme der Klasse II. Da alle aktiven Terme in Klasse II liegen, verschwindet insbesondere die rechte Seite von (22) auf dieser Eingabe, unabhängig von der linken Eingabe.

**gerechnet.** Wähle nun \(A=e_{1,0}\). Die tatsächliche Ausgabe hat in der ersten Zeile das Polynom \(f_0\), sonst null. Ihre Paarung mit \(t\) ist

\[
\begin{aligned}
\langle t_1,f_0\rangle
&=
\left\langle
X_{20}^2X_{31}-X_{20}X_{21}X_{30},
\ (X_{20}+X_{30})^2(X_{21}+X_{31})
\right\rangle\\
&=1-2\\
&=-1\ne0.
\end{aligned}
\]

Die linke Seite von (22) verschwindet also nicht. Das gilt auch in Charakteristik zwei.

**hergeleitet.** Die Beschränkung auf aktive Terme in (22) ist damit nicht zulässig. Insbesondere würde ich Dots darauf aufbauende Herleitung von \(h\ge\kappa_0+\max(a,b)\) vorerst nicht als Eingang für weitere Rechnungen verwenden.

**offen.** Ob dieselbe numerische Termzahlschranke durch ein anderes Argument erreichbar ist, folgt aus diesem Test nicht. Getroffen wird die verwendete Zwischenidentität, nicht notwendigerweise die numerische Aussage.

---

## 8. Einordnung und nächste Prüfungen

**hergeleitet.** Die beiden wichtigsten Aussagen des Berichts sind voneinander weitgehend unabhängig:

1. Über unendlichen Körpern liefert die Produktregel eine explizite obere Rangschranke mit Steigung \(n+2\). Dafür sind weder Yang noch Fables Reduktion erforderlich.
2. Über festen endlichen Körpern liefert die Mittelung der Nullkoordinaten eine lineare untere Schranke für Yangs \(L\). Dafür ist die Differentialkonstruktion nicht erforderlich.

**hergeleitet.** Falls beide Rechnungen dem Gegenlesen standhalten, ist die Körperabhängigkeit nicht nur eine technische Frage der Normalisierung. Sie betrifft den führenden linearen Koeffizienten des exakten Rangs selbst.

| Priorität | Zu prüfender Punkt | Umfang |
|---:|---|---|
| 1 | Produktregel (1), Interpolation und Termzählung (2) | Nur elementare lineare Algebra und Polynomrechnung |
| 2 | Gleichzeitige Wahl von \(x\) in (16), Injektivität und Informationsmenge in (17) | Nur Brent und endliche Mittelung |
| 3 | Direkte Identifikation von \(K_{\rm const}\) in (8) und Schnittdimension (10) | Vergleich der Koeffizienten mit Fables Notation |
| 4 | Vier-Punkte-Argument (11) und Anwendung auf minimale Zerlegungen | Unabhängige Kontrolle der Quotientendimension |
| 5 | Literaturabgleich zur Differentialkonstruktion, insbesondere für allgemeines \(\langle n,p,m\rangle\) | Externe Recherche erforderlich |

**offen.** Der Literaturstatus der Konstruktion ist ungeprüft. Insbesondere beanspruche ich keine Priorität für die Idee, Matrixmultiplikation über den Kommutator eines Differentialoperators mit einer Polynommultiplikation darzustellen.

**hergeleitet.** Meine Antwort auf den eigentlichen Moonshot lautet daher: **Über unendlichen Körpern würde ich die Suche nach einer Steigung über \(n+2\) zunächst aussetzen und die obere Schranke aus §1 prüfen. Über festen endlichen Körpern würde ich dagegen die Nullkoordinatenmittelung aus §6 unmittelbar weiterverfolgen.** Sie erreicht gerade diejenige lineare Größe in Yangs Rahmen, die über unendlichen Körpern durch die Differentialkonstruktion klein gehalten wird.