Außerhalb der Stufen, ungeprüft, kein Status.

# Eine Untergrenze von 32 für den Tensorrang von ⟨4,2,5⟩ über jedem Körper

**[übernommen] Lesestand und Arbeitsgrenze.** Repository `Justus42/matmul-rank-n2m`, `main`, fixiert auf [`3d590175fe7c4eaed267b46a96579825d5bd8407`](https://github.com/Justus42/matmul-rank-n2m/commit/3d590175fe7c4eaed267b46a96579825d5bd8407), 14.12.2026. Nur lesender Zugriff. Dies ist eine redaktionelle Zusammenführung vorhandener Beweise und Gegenlesungen, keine neue mathematische Erkundung. Die Markierung **[übernommen]** bezeichnet einen aus den Quellen reproduzierten Beweisschritt (auch wenn er dort als „hergeleitet“ markiert ist); **[hergeleitet]** bezeichnet die unmittelbare Spezialisierung oder Verknüpfung solcher Schritte in dieser Fassung; **[offen]** bezeichnet die Grenzen der Prüfung. Die Quellenkürzel am Ende jedes Beweisabsatzes sind unten aufgelöst. Die externen Resultate von Yang und die gewöhnlichen algebraisch-geometrischen Grundsätze werden als Literaturwerkzeuge verwendet.

## 1. Aussage

**[hergeleitet] Satz.** Für jeden Körper $K$ gilt

$$
\boxed{R_K(\langle4,2,5\rangle)\ge 32.}
$$

Hier bezeichnet $R_K(\langle n,2,m\rangle)$ den Tensorrang der bilinearen Abbildung $K^{n\times2}\times K^{2\times m}\to K^{n\times m}$, $(A,B)\mapsto AB$. Der Beweis gilt auch in Charakteristik 2 und für endliche Körper. Er schließt alle Zerlegungen der Länge 31 aus; kleinere Längen sind bereits durch Yang ausgeschlossen. (TP §7; GL §5; OP §§1–2.)

**[übernommen] Literatur-Eingang.** Yang, [arXiv:2609.14393v3](https://arxiv.org/abs/2609.14393v3), Satz 2, liefert für jeden Körper und $m\ge n\ge4$ die Untergrenze $(n+2)m+n-3$. Für $(n,m)=(4,5)$ ist dies $31$. Im Repository lautet die entsprechende Lean-Aussage `YangBounds.yang_theorem_two` in `lean/YangBounds/Statements.lean`; die Spezialisierung ist dort bereits `YangBounds.rank_four_two_five_ge`. Yangs Gleichung (1) (aus Lemma 10) wird zusätzlich als Rangbudget benutzt, in §3 in die hier einheitliche Notation übersetzt. (YR; RK §§1.1–1.2; OP §§0–1, 2.1.)

## 2. Normalform und starke Normalisierung (SN)

**[übernommen]** Angenommen, es existiere über $K$ eine bilineare Zerlegung der Länge $r=31$:

$$
AB=\sum_{t=1}^{31}\alpha_t(A)\beta_t(B)C_t.
$$

Keiner der drei Faktoren eines Terms ist identisch null, da andernfalls eine Zerlegung mit höchstens 30 Termen existierte. Die ursprünglichen Faktoren bleiben über $K$ konstant. Arbeite zunächst über dem rationalen Funktionenkörper $F=K(z)$ mit $z$ transzendent. Setze $X=F^4$, $Y=F^5$, $p=(1,z)$, $v=(-z,1)^T$. Definiere die linearen Abbildungen

$$
a(x)_t=\alpha_t(xp)=A_t(x),\qquad
b(y)_t=\beta_t(vy^T)=B_t(y),\qquad
W(c)=\sum_t c_t C_t,
$$

sowie $\Psi(x,y)=a(x)\odot b(y)$, wobei $\odot$ die koordinatenweise Multiplikation in $F^{31}$ bezeichnet und $A_t\in X^*$, $B_t\in Y^*$ Linearformen sind. Jede dieser Formen ist nichtnull: Andernfalls würden wegen der Transzendenz von $z$ beide ursprünglichen inneren Koeffizientenspalten bzw. -zeilen des entsprechenden Faktors verschwinden. Für beliebige innere Zeilen $q$ und Spalten $w$ lautet die Zerlegungsidentität

$$
W\big((\alpha_t(xq)\beta_t(wy^T))_t\big)=(qw)xy^T.\tag{Br}
$$

Aus $pv=0$ folgt $W\Psi=0$. Da alle Matrixeinheiten durch Produkte erzeugt werden, ist $W$ surjektiv auf $F^{4\times5}$, also $\dim\ker W=31-20=11$. (RK §1.1; DK §2.1; TP §1.)

**[übernommen] (SN), einschließlich Skalarerweiterung.** Sei $k$ eine beliebige Körpererweiterung von $F$ und $0\ne B\in k^{2\times5}$. Sei $I$ der Träger der Folge $(\beta_t(B))_t$. Wähle eine innere Zeile $q$ mit $qB\ne0$. Wenn $\alpha_t(xq)=0$ für alle $t\in I$, liefert die Zerlegungsidentität $x(qB)=0$, mithin $x=0$. Daher besitzt die Matrix $(\alpha_t(e_i q))_{t\in I,\,1\le i\le4}$ einen nichtverschwindenden maximalen Minor. Vor Einsetzen von $q$ ist dieser Minor ein homogenes Polynom in den beiden inneren Zeilenkoordinaten über $K$. Er ist nicht identisch null; seine Auswertung bei $(1,z)$ bleibt nichtnull, weil Dehomogenisierung eines homogenen Polynoms festen Grades injektiv ist und $z$ transzendent ist. Das gilt für jeden realisierten Träger $I$, auch wenn er erst über $k$ entsteht. Folglich ist $x\mapsto(\alpha_t(xp)\beta_t(B))_t$ injektiv. Für $B=vy^T$ mit $y\ne0$ ergibt sich

$$
\boxed{\Psi(x,y)=0\quad\Longrightarrow\quad x=0\ \text{oder}\ y=0.}\tag{SN}
$$

Insbesondere sind $a,b$ injektiv, und $y\mapsto\Psi(x,y)$ ist für jedes $x\ne0$ injektiv. Dies gilt auch über $k=\overline F$. (RK §1.1; DK §2.1; TP §1; GL §2; AG §2.)

**[übernommen] Transporterräume und generische Wahl des Basispunktes (L1).** Schreibe $\mathcal B=b(Y)$. Für jeden Teilraum $V\subseteq X$ definiere basispunktfrei

$$
\mathfrak M(V)=\{\mu\in F^{31}:\mu\odot a(V)\subseteq\mathcal B\}.
$$

Es gilt $\mathfrak M(V+V')=\mathfrak M(V)\cap\mathfrak M(V')$. Wir wählen $x_0\in X$ **von Anfang an generisch**, nicht nur mit $u=a(x_0)$ koordinatenweise invertierbar. Die Einheitsbedingung ist offen und nichtleer, weil jede $A_t\ne0$. Die Dimension von $\mathfrak M(P_2)$ für zweidimensionale Teilräume $P_2\subseteq X$ ist generisch konstant (Kern einer Matrix auf einem Grassmann-Chart). Auf dem offenen konstanten Kernrang ist auch der Rang des Produktspanns $\langle\mu\odot a(x):\mu\in\mathfrak M(P_2),\ x\in X\rangle$ modulo $\mathcal B$ generisch konstant. Auf der irreduziblen Inzidenzmenge der Paare $(x_0,P_2)$ mit $0\ne x_0\in P_2$ liefern diese Bedingungen eine dichte offene Menge; beide Projektionen sind dominant. Für generisches $x_0$ liegen deshalb generische Ebenen durch $x_0$ in der offenen Menge der generischen Ebenen des Grassmannraums. Da $F$ unendlich ist und die Rangbedingungen über $F$ definiert sind, lässt sich $x_0$ über $F$ so wählen. Weitere offene Bedingungen auf $x_0$ werden in §7.3 innerhalb derselben generischen Wahl bzw. durch zulässige Neuwahl erfüllt. (TP §2 Lemma 2.1; GL §1; OP §2.2, L1.)

**[übernommen]** Ergänze $x_0$ zu einer Basis $(x_0,x_1,x_2,x_3)$ und setze

$$
J=\Psi(x_0,Y)=u\odot\mathcal B,\quad Q=\ker W/J,\quad
F_x(y)=\Psi(x,y)\bmod J,\quad F_i=F_{x_i}\ (i=1,2,3).
$$

Hier ist $F_{x_0}=0$, und $\dim J=5$, $\dim Q=6$. Die Schreibweise $F_x$ bezeichnet eine Abbildung, nicht den Grundkörper $F$. Für einen Teilraum $V$ mit $x_0\in V$ ist

$$
\mathfrak M(V)\longrightarrow\bigcap_{x\in V}\ker F_x,
\qquad \mu\longmapsto b^{-1}(\mu\odot u)
\tag{T}
$$

ein Isomorphismus: $b$ ist injektiv und $u$ eine Einheit; die inverse Zuordnung ist $y\mapsto b(y)\oslash u$ (koordinatenweise Division). Tatsächlich entspricht $F_{x'}(y)$ unter Division durch $u$ genau $\mu\odot a(x')$ modulo $\mathcal B$. Insbesondere ist der gemeinsame Kern

$$
D=\bigcap_{x\in X}\ker F_x=\bigcap_{i=1}^3\ker F_i
$$

isomorph zu $\mathfrak M(X)$, seine Dimension also unabhängig vom Basispunkt. Für $x\notin Fx_0$ entspricht $\ker F_x$ dem Raum $\mathfrak M(\langle x_0,x\rangle)$. (TP §2 Lemma 2.1; GL §1.)

## 3. Profilliste mit Herleitung

**[übernommen]** In der folgenden Notation seien

$$
\begin{aligned}
L(u_1,u_2,u_3)&=F_1u_1+F_2u_2+F_3u_3,\\
H(s,t,w)&=(F_2s+F_3t,-F_1s+F_3w,-F_1t-F_2w),\\
l&=\operatorname{rk}L,\qquad h=\operatorname{rk}H,\\
\rho&=\max_{x\in X}\operatorname{rk}F_x.
\end{aligned}
$$

$H$ ist die alternierende Augmentation: die freien Einträge sind $c_{12}=s,c_{13}=t,c_{23}=w$, mit $c_{ji}=-c_{ij}$ und ausdrücklich $c_{ii}=0$ auch in Charakteristik 2. Für den Produktspann $P=\langle\Psi(X,Y)\rangle$ gilt $\dim P=5+l$, weil $J\subseteq P$ und $P/J=\operatorname{im}L$. Es ist $\rho\le l\le6$. (SP §2; RK §1.2; QK §1.2.)

**[übernommen] Yangs Rangbudget.** Die Normalisierung passt exakt zu Yangs erster linker Spalte und zweiter rechter Zeile: mit $S=(x_0,x_1,x_2,x_3)$ und $T=\begin{pmatrix}1&-z\\0&1\end{pmatrix}$ sind die neuen Faktoren $\alpha'_t(A)=\alpha_t(SAT^{-1})$, $\beta'_t(B)=\beta_t(TB)$, $C'_t=S^{-1}C_t$. Es gilt $e_1^TT^{-1}=p$, $Te_2=v$ und $\alpha'_t(E_{11})\ne0$ (mit $E_{11}$ der ersten Matrixeinheit in $F^{4\times2}$). Die starke Normalisierung wurde in §2 gezeigt. Der Ausgabekern bleibt unverändert. Damit gibt Yangs Gleichung (1)

$$
(n-1)m+h\le l+(n-1)\dim Q\quad\Longrightarrow\quad
15+h\le l+18,\qquad h\le l+3.\tag{1}
$$

Außerdem ist $\rho\ge3$ (Yang Lemma 14): Wähle drei Koordinaten, auf die $J$ surjektiv projiziert. Es existiert $x\ne0$ mit $a(x)$ null auf diesen drei Koordinaten. Dann hat $\Psi(x,Y)$ Dimension 5 und projiziert dort auf null, während $J$ surjektiv projiziert. Also $\dim(J+\Psi(x,Y))\ge8$ und $\operatorname{rk}F_x\ge3$. (RK §§1.1–1.2; QK §1.2; GL §5; OP §§1, 2.1.)

**[übernommen] Sternabschätzung.** Wähle $x_1$ als generische Richtung maximalen Rangs und ergänze die Basis (der Basispunkt bleibt fest). Definiere

$$
I=\operatorname{im}F_1,\qquad N=\ker F_1,\qquad
\delta=\dim(F_2(N)+F_3(N)).
$$

Die Größe $\delta$ wird in $Q$ gemessen, nicht modulo $I$. Der Stern $w=0$ hat Bilddimension $2\rho+\delta$: Seine Projektion auf die letzten zwei Komponenten hat Bild $I^2$ und der Kern dieser Projektion im Sternbild ist $(F_2(N)+F_3(N),0,0)$. Projiziert man das gesamte $H$ auf die letzten zwei Komponenten modulo $I$, ist das Bild der Rang der gestapelten Abbildung $w\mapsto(\bar F_3w,-\bar F_2w)$, wobei der Balken Quotientierung modulo $I$ bedeutet. Dieser Rang ist mindestens $(l-\rho)/2$, weil die Summe der beiden Einzelbilder Dimension $l-\rho$ hat. Der Stern liegt im Kern dieser Projektion. Daher

$$
h\ge2\rho+\delta+\frac{l-\rho}{2},\qquad
\boxed{2h\ge3\rho+l+2\delta.}\tag{S}
$$

Die generische Richtung ist zulässig: auf maximalem Rang bilden die Kerne ein Vektorbündel; der Rang der auf ihnen eingeschränkten gemeinsamen Bildabbildung ist generisch konstant. Nach (T) und der Basispunktwahl in §2 sind die so gemessenen $5-\rho$ und $\delta$ zugleich die Transporterdimension und die Dimension des Produktspanns modulo $\mathcal B$ auf einer generischen Ebene $P_2\subset X$. Es wird keine Konstanz von $\delta$ auf *allen* maximalrangigen Richtungen behauptet. (SP §2; RK §1.2; QK §1.3; GL §§1,5; OP §2.2.)

**[hergeleitet] Enumeration.** Aus (1), (S) und $l\le6$ folgt $3\rho+2\delta\le l+6\le12$. Da $\rho\ge3$ und $\delta\ge0$, gibt es nur $\rho=3,4$. Für $\rho=3$ ist $3\le l\le6$ und $\delta\le1$. Für $\delta=0$ ergeben sich aus $\lceil(9+l)/2\rceil\le h\le l+3$ die Mengen $\{6\},\{7\},\{7,8\},\{8,9\}$ in der Reihenfolge $l=3,4,5,6$. Für $\delta=1$ ergibt $\lceil(11+l)/2\rceil\le h\le l+3$ nur $(l,h)=(5,8),(6,9)$. Für $\rho=4$ gilt zwingend $l=6,\delta=0,h=9$. (SP §§2–3; GL §5; OP §1.)

**[übernommen]** Die gemeinsame Kerndimension folgt aus

$$
D=\ker\big(N\to Q^2,\ y\mapsto(F_2y,F_3y)\big).
$$

Bei $\delta=0$ ist $D=N$, also $\dim D=5-\rho$. Bei $\delta=1,\rho=3$ hat $N$ Dimension 2, und die gestapelte Abbildung landet in $T_0\oplus T_0$ für die gemeinsame Bildgerade $T_0=F_2(N)+F_3(N)$. Sie hat Rang 1 oder 2, also $\dim D=1$ oder $0$. Es ist insbesondere falsch, aus $\delta=1$ einen nichttrivialen gemeinsamen Kern abzuleiten. (SP §§3–4; GL §5.)

**[hergeleitet] Vollständige notwendige Profilliste.** Die neun Zahlenprofile sind (keine Realisierbarkeitsaussage): (SP §3; GL §5; OP §1.)

| Profil | $\rho$ | $l$ | $h$ | $\delta$ | $\dim N$ | $\dim D$ |
|---|---:|---:|---:|---:|---:|---:|
| 5-1 | 3 | 3 | 6 | 0 | 2 | 2 |
| 5-2 | 3 | 4 | 7 | 0 | 2 | 2 |
| 5-3 | 3 | 5 | 7 | 0 | 2 | 2 |
| 5-4a | 3 | 5 | 8 | 0 | 2 | 2 |
| 5-4b | 3 | 5 | 8 | 1 | 2 | 0 oder 1 |
| 5-5 | 3 | 6 | 8 | 0 | 2 | 2 |
| 5-6a | 3 | 6 | 9 | 0 | 2 | 2 |
| 5-6b | 3 | 6 | 9 | 1 | 2 | 0 oder 1 |
| 5-7 | 4 | 6 | 9 | 0 | 1 | 1 |

**[übernommen]** Die zusätzliche alte Koszul-Dimensionsbedingung $3\dim D+1\le15-h$ für $\dim D>0$ entfernt 5-6a bereits an dieser Stelle. Sie wird für die vorliegende Kette nicht benötigt: §5 schließt das Profil ebenfalls aus. So kann die gesamte Neunerliste ohne Rückgriff auf die alte Fallanalyse geführt werden. (SP §5; GL §5; OP §1.)

## 4. Gemeinsames Werkzeug: Rückkehridentität und Quadrikenschluss

### 4.1 Multiplikator aus einem gemeinsamen Kern

**[übernommen]** Für $0\ne y\in D$ sei $E_y:X\to Y$ durch $E_yx=(\Psi(x_0,\cdot))^{-1}(\Psi(x,y))$ definiert. Das ist wohldefiniert, da $\Psi(X,y)\subseteq J$, und nach (SN) injektiv. Es gilt $E_yx_0=y$. Mit $\mu_y=b(y)\oslash u$ ergibt sich

$$
b(E_yx)=\mu_y\odot a(x).\tag{S_y}
$$

Umgekehrt liefert jeder nichtnull $\mu\in\mathfrak M(X)$ über (T) ein solches $y$. $E_y$ ist eine Einbettung $F^4\hookrightarrow F^5$, kein Isomorphismus; $\mu_y$ muss keinen vollen Träger haben. (DK §3.1; RK §2; TP §1. Die quadratische Fassung QK §2.1 wird hier nur in ihrer rechteckig gültigen Form verwendet.)

### 4.2 Polare Rückkehridentität (R)

**[übernommen]** Fixiere $0\ne y\in D$ über $F$, schreibe $E=E_y$, $\mu=\mu_y$. Sei $\partial=d/dz$ auf $F$. Definiere $\dot a(x)_t=\alpha_t(x\partial p)$ und $\dot b(y')_t=\beta_t((\partial v)(y')^T)$; die Punkte bedeuten Ableitungen der Abbildungsmatrizen, nicht der übergebenen Argumente. Aus $(\partial p)v=1$, $p(\partial v)=-1$ und (Br) folgt für beliebige $x,y'$:

$$
W(a(x)\odot b(y'))=0,\quad
W(\dot a(x)\odot b(y'))=x(y')^T,\quad
W(a(x)\odot\dot b(y'))=-x(y')^T.\tag{8}
$$

Differenziere $(S_y)$ zunächst für konstantes $x\in K^4$:

$$
\dot b(Ex)+b((\partial E)x)=(\partial\mu)\odot a(x)+\mu\odot\dot a(x).
$$

Multiplikation mit $a(x')$ und Anwendung von $W$ ergeben links $-x'(Ex)^T$ (der zweite Term ist null), rechts neben dem Ableitungsterm den Wert $W(b(Ex')\odot\dot a(x))=x(Ex')^T$. Also

$$
\boxed{W((\partial\mu)\odot a(x)\odot a(x'))=-x'(Ex)^T-x(Ex')^T.}\tag{R}
$$

Beide Seiten sind $F$-bilinear, daher gilt die aus konstanten Standardbasisvektoren bewiesene Identität für beliebige $x,x'\in X$. Die ursprünglichen, nicht die normalisierten Faktoren werden differenziert. Keine Ableitung auf $\overline F$ wird vorgenommen. (QK §2.2; RK §3.1; DK §3.4; GL §3.)

### 4.3 Quadrikenschluss (QS)

**[übernommen]** Sei $q\in\operatorname{Sym}^2 X$ ein homogenes quadratisches Polynom auf $X^*$ mit $\mu_t q(A_t)=0$ für alle $t$. Dann ist auch $(\partial\mu_t)q(A_t)=0$ für alle $t$: Für jede Koordinate ist entweder $q(A_t)=0$ oder $\mu_t=0$ identisch in $F$ und somit $\partial\mu_t=0$. Dies ist keine Differentiation der Quadrik. Schreibe $q=\sum_{i\le j}q_{ij}e_ie_j$ in einer Basis von $X$ und $Q_0$ für die obere Dreiecksmatrix der Koeffizienten. Wende $W$ auf die gewichtete quadratische Auswertung mit $\partial\mu$ an und setze (R) ein. Es ergibt sich $(Q_0+Q_0^T)E^T=0$. Da $E$ injektiv ist, besitzt $E^T$ eine Rechtsinverse, also $Q_0+Q_0^T=0$. In Charakteristik ungleich 2 ist damit $q=0$. In Charakteristik 2 ist $q=\sum_i q_{ii}e_i^2$ additiv und erfüllt $q(\lambda A)=\lambda^2 q(A)$. Die aktiven Formen $A_t$ ($\mu_t\ne0$) spannen $X^*$, weil $bE=\operatorname{diag}(\mu)a$ injektiv ist. Somit verschwindet $q$ auch in Charakteristik 2 auf ganz $X^*$, also ist $q=0$ (insbesondere auf den dualen Basisvektoren). Keine Quadratwurzel ist erforderlich. Äquivalent ist die Auswertung

$$
\boxed{\operatorname{Sym}^2X\longrightarrow F^{31},\quad xx'\longmapsto\mu\odot a(x)\odot a(x')\ \text{injektiv}.}\tag{QS}
$$

Diese lineare Injektivität bleibt bei beliebiger Skalarerweiterung, insbesondere nach $k=\overline F$, erhalten. Auch dort sind also Quadriken mit Koeffizienten in $k$ ausgeschlossen, sofern der verwendete volle Multiplikator $\mu$ über $F$ gewählt wurde. (QK §2.4; RK §3.1; TP §1; GL §3; OP §2.1.)

## 5. Ausschluss der Profile mit gemeinsamem Kern der Dimension mindestens zwei

**[übernommen] Dreierkette.** Angenommen $\dim D\ge2$. Wähle einen zweidimensionalen Teilraum $D'\subseteq D$ über $F$. Setze $\mathcal A=\{a(x)\oslash u:x\in X\}$. Aus $(S_y)$ folgt die Inklusion $\mathcal A\odot b(D')\subseteq\mathcal B$ (der lineare Spann der Produkte ist gemeint). Hier ist $\dim\mathcal B=5=4+1$; in der allgemeinen Rechteckdatei wäre die Menge der Verkürzungskoordinaten leer. Wir brauchen weder eine Gleichheit des Produktspanns noch einen Vergleich der gesamten Quadrikendimension mit $\dim\ker W$. (DK §§3.1–3.2; RK §§2,3.2; GL §3; OP §2.3.)

**[übernommen]** Sei $S_*$ die Vereinigung der Träger von $b(y)$ für $y\in D'$. Wähle eine Basis $y_0,y_1$ von $D'$ mit $b(y_0)_t\ne0$ für alle $t\in S_*$; dies ist über dem unendlichen $F$ durch Vermeiden endlich vieler echter Hyperebenen möglich. Außerhalb $S_*$ verschwinden beide Vektoren. Setze

$$
\mathcal C=\mathcal A|_{S_*},\qquad M=\operatorname{diag}(b(y_1)_t/b(y_0)_t:t\in S_*).
$$

Die Abbildung $X\to\mathcal C$ ist nach (SN) injektiv: Ein Vektor in ihrem Kern liefert $a(x)\odot b(y_0)=0$ auf allen Koordinaten. Daher $\dim\mathcal C=4$. Beschränkung der beiden Produkträume $\mathcal A\odot b(y_i)\subseteq\mathcal B$ auf $S_*$ und Division durch $b(y_0)|_{S_*}$ ergeben $\dim(\mathcal C+M\mathcal C)\le5$. Ferner gibt es in $\mathcal C$ keinen nichtnull Eigenvektor von $M$: Für $c=(a(x)\oslash u)|_{S_*}$ impliziert $Mc=\lambda c$ die Gleichung $a(x)\odot b(y_1-\lambda y_0)=0$ auf allen Koordinaten. Wegen der Unabhängigkeit von $y_0,y_1$ folgt $x=0$. (DK §3.2; RK §3.2, (11)–(12).)

**[übernommen]** Setze $\mathcal C_1=\{c\in\mathcal C:Mc\in\mathcal C\}$ und $\mathcal C_2=\{c\in\mathcal C_1:Mc\in\mathcal C_1\}$. Die Abbildung $c\mapsto Mc\bmod\mathcal C$ hat Rang höchstens 1, also $\dim\mathcal C_1\ge3$. Ebenso hat die Abbildung $\mathcal C_1\to\mathcal C/\mathcal C_1$ durch $M$ Rang höchstens 1, somit $\dim\mathcal C_2\ge2$. Für $0\ne c\in\mathcal C_2$ liegen $c,Mc,M^2c$ in $\mathcal C$ und sind unabhängig: Andernfalls erzeugte die kürzeste Abhängigkeit einen nichtnull $M$-invarianten Teilraum in $\mathcal C$. Jeder solche Teilraum eines diagonalen Operators enthält einen Eigenvektor. Tatsächlich erhalten die Spektralprojektionen $\prod_{\nu\ne\lambda}(M-\nu I)/(\lambda-\nu)$ (Produkt über verschiedene Eigenwerte) den invarianten Teilraum; mindestens eine Projektion eines Nichtnullvektors ist nichtnull. Dies widerspricht dem Eigenvektorausschluss. (DK §3.3; RK §3.3.)

**[übernommen]** Bezeichne die unabhängigen Urbilder von $c,Mc,M^2c$ in $X$ durch $\xi_0,\xi_1,\xi_2$. Auf $S_*$ gilt die Kettenrelation $a(\xi_0)_t a(\xi_2)_t=a(\xi_1)_t^2$. Die Quadrik $q(A)=A(\xi_0)A(\xi_2)-A(\xi_1)^2$ ist nichtnull wegen der Unabhängigkeit der drei Vektoren. Mit $\mu=b(y_0)\oslash u$ ist $\mu_t q(A_t)=0$ für alle $t$. Das widerspricht (QS). Dies ist genau der in OP §2.3 genannte äquivalente Abschluss der Dreierkette; der direkte Schluss in DK §3.4/RK §3.4 verwendet stattdessen (R) und eine duale Linearform, die $\xi_0$ auf 1 und $\xi_1,\xi_2$ auf null abbildet. Beide Fassungen gelten in Charakteristik 2. Damit

$$
\boxed{\dim D\le1.}\tag{DK}
$$

(DK §§3.3–4; RK §§3.3–3.4; OP §2.3; GL §3.)

**[hergeleitet]** Ausgeschlossen sind 5-1, 5-2, 5-3, 5-4a, 5-5 sowie 5-6a. Der letzte Fall wird ebenso wie die anderen durch $\dim D=2$ ausgeschlossen. Weder $h$ noch $l$ noch eine Gleichheit im Sternbudget wurde in §5 benutzt. (GL §5; OP §1.)

## 6. Transporterwerkzeuge und Nullteilerschranke (Satz Z)

**[übernommen] Körperkonvention.** In §§6–7.2 arbeiten wir über $k=\overline F$; alle Räume und Abbildungen werden skalarerweitert und mit denselben Symbolen bezeichnet. (SN) gilt über $k$ nach §2. Transporterräume sind Kerne linearer Systeme, so dass ihre Dimensionen bei Skalarerweiterung erhalten bleiben. Falls $\dim D=1$, wird ein Erzeuger $\mu_D\in\mathfrak M(X)$ bereits über $F$ gewählt und anschließend skalarerweitert. (QS) für diesen Erzeuger gilt daher über $k$, ohne dass eine Ableitung auf $k$ nötig wäre. (GL §§1–4; OP §2.1.)

### 6.1 Drei Hilfslemmata

**[übernommen] Linearitätslemma.** Sei $f:\mathbb P^d\dashrightarrow\mathbb P^R$ eine rationale Abbildung über $k$, $d\ge2$, deren Einschränkung auf eine generische Gerade ein projektiver linearer Isomorphismus auf eine Gerade ist. Dann wird $f$ von einer linearen Abbildung $k^{d+1}\to k^{R+1}$ induziert. Schreibe $f=(f_0:\cdots:f_R)$ mit gleichgradigen homogenen Formen vom Grad $e$ ohne gemeinsamen Faktor. Ihr gemeinsamer Nullort hat Kodimension mindestens 2. Eine generische Gerade verfehlt ihn: die Geraden durch einen Punkt haben Dimension $d-1$, daher hat die Inzidenz der Geraden mit dem Basisort Dimension höchstens $(d-2)+(d-1)=2d-3$, während der Geradenraum Dimension $2d-2$ hat. Auf einer solchen Geraden ist der Rückzug von $\mathcal O(1)$ gleich $\mathcal O(e)$. Da die Abbildung dort ein linearer Isomorphismus auf eine Gerade ist, gilt $e=1$. Eine bloße mengenmäßige Bijektion würde nicht genügen; insbesondere wird in positiver Charakteristik kein Frobeniusargument vorausgesetzt. (TP §2 Lemma 2.2; GL §1; OP §2.4.)

**[übernommen] Spurlemma.** Sei $V'\subseteq X^*$ und $\beta:V'\times X\to U$ bilinear mit $\beta(\xi,x)=0$ bei $\xi(x)=0$. Dann ist $\beta(\xi,x)=\xi(x)u_0$ für ein festes $u_0\in U$. Für $\xi\ne0$ faktorisiert $\beta(\xi,\cdot)$ durch $\xi$, also $\beta(\xi,x)=\xi(x)u(\xi)$. Sind $\xi_1,\xi_2$ unabhängig, wähle $x$ mit $\xi_1(x)=1$, $\xi_2(x)=-1$. Dann folgt aus $0=\beta(\xi_1+\xi_2,x)$ die Gleichheit $u(\xi_1)=u(\xi_2)$. Für proportionale Formen folgt sie aus Bilinearität; für $V'=0$ ist die Aussage trivial. (TP §2 Lemma 2.3; GL §1.)

**[übernommen] Bilineare Dimensionsschranke (mit korrigierter Randvoraussetzung).** Seien $p_0,q_0\ge1$ und $\beta:k^{p_0}\times k^{q_0}\to k^N$ bilinear. Ist $N\le p_0+q_0-2$, so existieren $u,w\ne0$ mit $\beta(u,w)=0$. Denn der affine Segre-Kegel der Tensoren vom Rang höchstens 1 in $k^{p_0}\otimes k^{q_0}$ ist irreduzibel von Dimension $p_0+q_0-1$. Der Kern der linearisierten Abbildung hat Kodimension höchstens $N$. Beide enthalten den Ursprung, und ihr Schnitt hat dort nach dem Dimensionssatz für Schnitte durch Hyperebenen Dimension mindestens $p_0+q_0-1-N\ge1$. Er enthält also einen nichtnull einfachen Tensor. Äquivalent: Eine nichtsinguläre bilineare Abbildung (kein Nullprodukt bei zwei Nichtnullargumenten) benötigt mindestens $p_0+q_0-1$ Zieldimensionen. Die Positivität beider Argumentdimensionen ist wesentlich. (TP §2 Lemma 2.4; GL §2; AG §1.)

### 6.2 Satz Z in korrigierter Reichweite

**[übernommen] Satz Z.** In der generischen Scheibe eines Formats $\langle n,2,m\rangle$ mit $n\ge3$, $m\ge n-1$, mit (SN) über dem algebraischen Abschluss und sämtlichen $A_t\ne0$, sei $\widehat{\mathfrak M}\subseteq k^r$ ein Multiplikatorraum und $\vartheta\in k^r$ mit

$$
\mu\odot a(x)\in b(Y)+k\vartheta\qquad(\mu\in\widehat{\mathfrak M},\ x\in X).
$$

Dann ist $\dim\widehat{\mathfrak M}\le m-n+2$; falls $\vartheta\in b(Y)$, ist $\dim\widehat{\mathfrak M}\le m-n+1$. Für den vorliegenden Beweis ist nur $(n,m)=(4,5)$ nötig, also die Schranke 3 bzw. 2. Die Einschränkung $m\ge n-1$ beseitigt den Randfehler im ursprünglichen allgemeinen Wortlaut: Der Nullraum muss separat behandelt werden, und die bilineare Dimensionsschranke darf nicht auf einen null-dimensionalen Argumentraum angewandt werden. Bei $m\le n-2$ kann auch ein eindimensionaler auf einer Produktkoordinate getragener Multiplikatorraum die ursprüngliche Schranke verletzen. Diese Fälle werden nicht beansprucht. (TP §3; AG §1; GL §2.)

**[übernommen] Z0 (trivialer bzw. voller Transporter).** Ist $\widehat{\mathfrak M}=0$, gelten beide Schranken wegen $m\ge n-1$. Sei nun $\vartheta\in b(Y)$ und $\widehat{\mathfrak M}\ne0$. Die Abbildung $(\mu,x)\mapsto b^{-1}(\mu\odot a(x))$ nach $Y$ ist bilinear und nichtsingulär: Falls $\mu\odot a(x)=0$ mit $x\ne0$, gilt für jedes $x'$ mit $b(y')=\mu\odot a(x')$ die Gleichung $a(x)\odot b(y')=0$. Nach (SN) ist $y'=0$. Also ist $\mu\odot a(X)=0$, woraus $\mu=0$ folgt, weil kein $A_t$ null ist. Die bilineare Schranke ergibt $m\ge\dim\widehat{\mathfrak M}+n-1$. (TP §3 Z0; GL §2; AG §§1–2.)

**[übernommen] Z1–Z2 (Struktur eines Nullteilers).** Sei $\vartheta\notin\mathcal B=b(Y)$. Zum Widerspruch genügt, einen Teilraum der Dimension $d_0=m-n+3\ge2$ in $\widehat{\mathfrak M}$ zu betrachten, falls diese Schranke erreicht oder überschritten wird. Nenne diesen Teilraum wieder $\widehat{\mathfrak M}$. Schreibe eindeutig

$$
\mu\odot a(x)=b(E(\mu,x))+\tau(\mu,x)\vartheta
\tag{Z1}
$$

mit bilinearen $E,\tau$ nach $Y$ bzw. $k$. Für einen Nullteiler $(\mu^*,x^*)$ mit beiden Argumenten nichtnull und $\mu^*\odot a(x^*)=0$ setze $\xi^*=\tau(\mu^*,\cdot)$. Für $x\in\ker\xi^*$ gilt $\mu^*\odot a(x)=b(y_x)$ und $a(x^*)\odot b(y_x)=a(x)\odot\mu^*\odot a(x^*)=0$. (SN) ergibt $y_x=0$. Wäre $\xi^*=0$, so wäre $\mu^*\odot a(X)=0$, also $\mu^*=0$. Deshalb ist $\xi^*\ne0$. Auf dem Träger $T^*$ von $\mu^*$ sind alle $A_t=c_t\xi^*$ mit $c_t\ne0$. Definiere $\nu_t=\mu^*_t c_t$ auf $T^*$, sonst null. Dann gilt

$$
\mu^*\odot a(x)=\xi^*(x)\nu,
\qquad \operatorname{supp}\nu=T^*,\qquad \nu-\vartheta\in\mathcal B,
\tag{Z2}
$$

wobei die letzte Aussage durch Einsetzen eines $x$ mit $\xi^*(x)=1$ in (Z1) folgt. (TP §3 Z1–Z2; GL §2; AG §2.)

**[übernommen] Z3 (Existenz und Normierung).** Die bilineare Produktabbildung $\widehat{\mathfrak M}\times X\to\mathcal B\oplus k\vartheta$ hat Zieldimension $m+1=d_0+n-2$. Die Dimensionsschranke liefert einen Nullteiler $(\mu^*,x^*)$. Ersetze $\vartheta$ durch das zugehörige $\nu$ aus (Z2). Wegen $\nu-\vartheta\in\mathcal B$ ändert sich $\tau$ nicht, und nach dieser Ersetzung gilt $E(\mu^*,x)=0$ für alle $x$. (TP §3 Z3; GL §2.)

**[übernommen] Z4 (Eindeutigkeit der Nullteilermultiplikatorgeraden).** Gäbe es einen weiteren Nullteiler $(\mu',x')$ mit $\mu'\notin k\mu^*$, so gehörten dazu nach Z2 die Form $\xi'=\tau(\mu',\cdot)\ne0$, der Träger $T'$ und $\nu'$ mit $\nu'-\nu\in\mathcal B$. Falls $\xi'=\lambda\xi^*$, ist $\mu''=\mu'-\lambda\mu^*\ne0$, und alle $A_t$ auf seinem Träger sind proportional zu $\xi^*$. Für ein nichtnull $x\in\ker\xi^*$ ist daher $\mu''\odot a(x)=0$, aber $\tau(\mu'',\cdot)=0$; Widerspruch zu Z2. Falls $\xi',\xi^*$ unabhängig sind, müssen $T',T^*$ disjunkt sein, da keine nichtnull Form zu beiden proportional sein kann. Daher ist $\nu'-\nu=b(y'')\ne0$. Wegen $n\ge3$ gibt es $0\ne x''\in\ker\xi'\cap\ker\xi^*$. Dann ist $a(x'')$ null auf $T'\cup T^*$, mithin $\Psi(x'',y'')=0$, im Widerspruch zu (SN). Jeder Nullteiler hat folglich seinen Multiplikator in $k\mu^*$. (TP §3 Z4; GL §2; AG §2.)

**[übernommen] Z5–Z6 (nichtsingulärer Rest).** Die Abbildung $\bar E:(\widehat{\mathfrak M}/k\mu^*)\times X\to Y$ ist nach Z3 wohldefiniert. Angenommen, $E(\mu',x)=0$ für $\mu'\notin k\mu^*$ und $x\ne0$. Dann ist $\mu'\odot a(x)=\tau(\mu',x)\nu$. Falls $\tau(\mu',x)=0$, widerspricht dies Z4. Falls $\tau(\mu',x)\ne0$ und $\xi^*(x)\ne0$, liefert $\mu'-\tau(\mu',x)\mu^*/\xi^*(x)$ einen Nullteiler außerhalb $k\mu^*$, wieder gegen Z4. Falls $\tau(\mu',x)\ne0$ und $\xi^*(x)=0$, verschwindet die linke Seite auf $T^*$, die rechte dagegen nicht, da $\operatorname{supp}\nu=T^*$. Also ist $\bar E$ nichtsingulär. Ihre Argumentdimensionen sind $d_0-1\ge1$ und $n\ge3$. Nach der bilinearen Schranke müsste $m\ge(d_0-1)+n-1=m+1$ gelten. Widerspruch. Satz Z ist bewiesen. (TP §3 Z5–Z6; GL §2; AG §§1–2.)

## 7. Ausschluss der verbleibenden Profilgruppen

### 7.1 Satz A: $\rho=3$, $\delta=1$, $D=0$

**[übernommen] A1.** Angenommen, die genannten generischen Profilwerte gelten. Nach (T) ist $\mathfrak M(X)=0$. Für eine generische Ebene (zweidimensionaler Vektorraum) $P_2\subset X$ gilt $\dim\mathfrak M(P_2)=2$, und die Klassen der Produkte $\mu\odot a(x')$ modulo $\mathcal B$ spannen eine Gerade. Dies folgt aus §2 (L1), §3 und (T). Nach Wahl eines Erzeugers dieser Geraden entspricht der Produktabbildung eine skalare bilineare Paarung

$$
(X/P_2)\times\mathfrak M(P_2)\longrightarrow k.
$$

Beide Argumenträume haben Dimension 2. Der rechte Kern ist $\mathfrak M(X)=0$, also ist die Paarung nichtausgeartet. Für $0\ne\xi\in P_2^\perp$ ist $\mathfrak M(\ker\xi)$ der Annullator der Geraden $\ker\xi/P_2$ bezüglich dieser Paarung. Er ist eindimensional; die Zuordnung $[\xi]\mapsto\mathfrak M(\ker\xi)$ auf $\mathbb P(P_2^\perp)$ ist ein projektiver linearer Isomorphismus auf $\mathbb P(\mathfrak M(P_2))$ (über die nichtausgeartete Paarung, nicht nur eine Punktbijektion). (TP §4 A1; GL §4; OP §2.4.)

**[übernommen] A2–A3.** Die Zuordnung $[\xi]\mapsto\mathfrak M(\ker\xi)$ ist eine rationale Abbildung $\mathbb P(X^*)\dashrightarrow\mathbb P(k^{31})$: Der generisch eindimensionale Kern wird durch Minoren eines polynomialen linearen Systems gegeben, etwa indem man $\ker\xi$ mit den Vektoren $\xi_je_i-\xi_ie_j$ aufspannt. Generische Geraden sind genau $\mathbb P(P_2^\perp)$ für generische $P_2$. Nach dem Linearitätslemma wird die Abbildung von einer linearen Abbildung $M:X^*\to k^{31}$ induziert. Die Bedingung $M(\xi)\odot a(x)\in\mathcal B$ ist polynomial und gilt für generisches $\xi$ und $x\in\ker\xi$. Die Inzidenz $\xi(x)=0$ ist irreduzibel: Über $\xi\ne0$ ist sie ein Vektorraumbündel, und die Punkte mit $\xi=0$ liegen in dessen Abschluss. Also gilt die Bedingung auf der ganzen Inzidenz. Wäre $M(\xi_1)=0$ für $\xi_1\ne0$, könnte man generisches $\xi$ wählen, so dass $\xi,\xi+\xi_1$ unabhängig sind und beide im Definitionsbereich der generischen Zuordnung liegen. Dann wäre $M(\xi)=M(\xi+\xi_1)\ne0$ im Schnitt der Transporter der beiden verschiedenen Hyperebenen. Dieser Schnitt ist $\mathfrak M(X)=0$. Somit ist $M$ injektiv. (TP §4 A2–A3; GL §§1,4; OP §2.4.)

**[übernommen] A4.** Das Spurlemma auf $X^*\times X$ mit der bilinearen Abbildung $(\xi,x)\mapsto M(\xi)\odot a(x)\bmod\mathcal B$ liefert eine feste Klasse $[\vartheta]$ mit

$$
M(\xi)\odot a(x)\equiv\xi(x)\vartheta\pmod{\mathcal B}.
$$

Der Raum $\widehat{\mathfrak M}=M(X^*)$ ist vierdimensional und erfüllt die Voraussetzung von Satz Z. Dieser verlangt $\dim\widehat{\mathfrak M}\le5-4+2=3$. Widerspruch. (TP §4 A4; GL §4.)

**[hergeleitet]** Damit sind 5-4b und 5-6b im Zweig $D=0$ ausgeschlossen. (TP §4 Anwendung; GL §5.)

### 7.2 Satz B: $\rho=3$, $\delta=1$, $\dim D=1$

**[übernommen] B1.** Nun sei $\mathfrak M(X)=k\mu_D$, wobei $\mu_D$ aus $F^{31}$ stammt und nichtnull ist. Für diesen Multiplikator gilt (QS) nach §4. Für generisches $P_2$ ist $\mathfrak M(P_2)$ zweidimensional, und die Paarung modulo dem gemeinsamen Transporter ist eine nichtnull skalare $2\times1$-Paarung

$$
(X/P_2)\times(\mathfrak M(P_2)/k\mu_D)\longrightarrow k.
$$

Sie wäre genau dann null, wenn $\mathfrak M(P_2)\subseteq\mathfrak M(X)$, was unmöglich ist. Ihr linker Kern ist eine Gerade. Auf der projektiven Geraden $\mathbb P(P_2^\perp)$ gibt es folglich genau einen Punkt $[\xi]$ mit $\mathfrak M(\ker\xi)=\mathfrak M(P_2)$; für alle anderen Punkte gilt $\mathfrak M(\ker\xi)=k\mu_D$. Da jede dieser Hyperebenen $P_2$ enthält, ist kein Transporter größer als zweidimensional. (TP §5 B1; GL §4; OP §2.4.)

**[übernommen] B2 (mit L2: Transversalität auch in positiver Charakteristik).** Betrachte die abgeschlossene determinantiell definierte Menge

$$
\mathcal S=\{[\xi]\in\mathbb P(X^*):\dim\mathfrak M(\ker\xi)\ge2\}.
$$

Nach B1 trifft eine generische Gerade diese Menge in genau einem Punkt. Daher ist $\mathcal S$ keine ganze $\mathbb P^3$ und besitzt mindestens eine zweidimensionale Komponente; Komponenten von Dimension höchstens 1 werden von einer generischen Geraden verfehlt. Betrachte die reduzierte Vereinigung der Flächenkomponenten. Über dem algebraisch abgeschlossenen, also perfekten $k$ ist jede reduzierte irreduzible Flächenkomponente generisch glatt. Die singulären Orte und die Schnittorte verschiedener Komponenten haben Dimension höchstens 1; eine generische Gerade verfehlt sie. Sie ist auch an jedem übrigen Schnittpunkt transversal: Für einen glatten Punkt der Fläche haben die durch ihn in seiner projektiven Tangentialebene verlaufenden Geraden Dimension 1. Die Inzidenz solcher tangentialen Geraden hat folglich Dimension höchstens $2+1=3$, während der Geradenraum in $\mathbb P^3$ Dimension 4 hat. Eine generische Gerade liegt nicht in diesem Ort (bzw. dessen Abschluss). Die reduzierte Fläche wird also nur in glatten, verschiedenen Punkten mit Schnittmultiplizität 1 getroffen. Die Anzahl dieser Punkte ist der Grad der Fläche. Nach B1 ist er 1. Da jede Flächenkomponente positiven Grad hat und eine Fläche vom Grad 1 in $\mathbb P^3$ eine Ebene ist, besteht der zweidimensionale Teil von $\mathcal S$ aus genau einer Ebene $\Pi=\mathbb P(x_\infty^\perp)$ mit $0\ne x_\infty\in X$. Kleinere Komponenten sind unschädlich. Auf $\Pi$ ist der Transporter generisch genau zweidimensional: Sonst träfe eine generische Gerade die Ebene in einem Punkt mit Transporterdimension mindestens 3, gegen B1. Dieses Argument begründet die erforderliche Transversalität in jeder Charakteristik; es setzt keine Separabilität einer rationalen Abbildung voraus. (TP §5 B2; GL §4 B2; OP §2.4 L2.)

**[übernommen] B3.** Wähle einen generischen Basispunkt mit $a(x_0)$ invertierbar und $x_0\notin kx_\infty$; die folgende Argumentation ist basispunktfrei bis auf die Verwendung von (T), und $\mathfrak M(X)=k\mu_D$ und (QS) bleiben unverändert. Hier darf die Hilfswahl über $k$ erfolgen. Setze $P_2^\infty=\langle x_0,x_\infty\rangle$ und $s=\operatorname{rk}F_{x_\infty}$ für diesen Basispunkt. Die Geraden $\mathbb P((P_2^\infty)^\perp)$ sind für generisches $x_0$ generische Geraden in $\Pi$, weil $X\to X/kx_\infty$ surjektiv ist. Nach B2 enthalten die Transporter generischer Hyperebenen auf solch einer Geraden $\mu_D$ und sind zweidimensional. Sie sind in $\mathfrak M(P_2^\infty)$ enthalten. Dieser Raum muss mindestens Dimension 3 haben: Wäre er zweidimensional, so wären zwei verschiedene dieser Hyperebenentransporter identisch und ihr Schnitt zweidimensional, obwohl die Hyperebenen zusammen $X$ spannen und der Schnitt daher $\mathfrak M(X)$ ist. Nach (T) ist $5-s=\dim\mathfrak M(P_2^\infty)\ge3$, also $s\le2$. Falls $s=0$, ist $\mathcal B$ unter dem Diagonaloperator $g=a(x_\infty)\oslash a(x_0)$ invariant. Ein nichtnull solcher Raum enthält einen Eigenvektor $b(y)$, $y\ne0$, durch die Spektralprojektion aus §5. Dann $(a(x_\infty)-\lambda a(x_0))\odot b(y)=0$, gegen (SN), da $x_0,x_\infty$ unabhängig sind. Also ist $s=1$ oder $s=2$. (TP §5 B3; GL §4; OP §2.4.)

**[übernommen] B4: $s=1$.** Es gilt $\dim(\mathcal B+g\mathcal B)=6$, denn $F_{x_\infty}$ entspricht modulo $\mathcal B$ der Abbildung $b(y)\mapsto g\odot b(y)$. Setze $\mathcal B_0=\mathcal B$ und $\mathcal B_j=\{w\in\mathcal B_{j-1}:gw\in\mathcal B_{j-1}\}$. Dann ist $\dim\mathcal B_1=4$. Für $j\ge2$ landet die Abbildung $w\mapsto gw\bmod\mathcal B_{j-1}$ auf $\mathcal B_{j-1}$ in $\mathcal B_{j-2}/\mathcal B_{j-1}$, der induktiv Dimension höchstens 1 hat. Somit $\dim\mathcal B_j\ge5-j$. Für $0\ne w\in\mathcal B_4$ liegen $w,gw,g^2w,g^3w,g^4w$ in $\mathcal B$. Sie sind unabhängig: Andernfalls erzeugte die kürzeste Abhängigkeit einen nichtnull $g$-invarianten Teilraum in $\mathcal B$, also einen Eigenvektor, wie in B3 ausgeschlossen. Daher ist $\mathcal B=w\odot\langle 1,g,g^2,g^3,g^4\rangle$. Für jedes $x$ existiert wegen $\mu_D\in\mathfrak M(X)$ ein eindeutig bestimmtes Polynom $p_x$ vom Grad höchstens 4 mit $\mu_D\odot a(x)=w\odot p_x(g)$; seine Koeffizienten sind linear in $x$. Für eine Basis $e_1,\ldots,e_4$ von $X$ liegen die zehn Produkte $p_{e_i}p_{e_j}$ ($i\le j$) im neundimensionalen Raum der Polynome vom Grad höchstens 8. Also gibt es eine nichtnull formale quadratische Relation $q(p_{e_1},\ldots,p_{e_4})=0$. An jeder aktiven Koordinate $t$ mit $\mu_{D,t}\ne0$ folgt aus $\mu_{D,t}A_t(e_i)=w_t p_{e_i}(g_t)$ das Verschwinden von $q(A_t)$: Man darf durch $\mu_{D,t}$ teilen, braucht aber nicht durch $w_t$ zu teilen. Dies widerspricht (QS) über $k$. (TP §5 B4; GL §4; OP §2.4.)

**[übernommen] B5: $s=2$.** Für die generische Wahl in B3 ist jetzt $\dim\mathfrak M(P_2^\infty)=3$. Betrachte die lineare Familie von Abbildungen

$$
\varphi_{x'}:\mathfrak M(P_2^\infty)/k\mu_D\longrightarrow k^{31}/\mathcal B,
\quad [\mu]\longmapsto[\mu\odot a(x')],\qquad x'\in X/P_2^\infty.
$$

Für generisches $x'$ ist der Kern $\mathfrak M(P_2^\infty+kx')/k\mu_D$ nach B2 eindimensional; damit ist der Rang 1. Alle $2\times2$-Minoren verschwinden auf einer dichten Menge von $x'$, also ist der Rang überall höchstens 1. Eine lineare Familie aus einem zweidimensionalen Parameterraum von Abbildungen aus einem zweidimensionalen Raum, alle vom Rang höchstens 1, hat einen gemeinsamen nichtnull Kernvektor oder eine gemeinsame Bildgerade: Bei zwei unabhängigen Rang-1-Abbildungen $u\otimes f,v\otimes g$ hätte ihre Summe Rang 2, falls sowohl $u,v$ als auch $f,g$ unabhängig wären. Andernfalls sind Bildgerade oder Kern gemeinsam. Wird die Familie nur von einer Rang-1-Abbildung erzeugt, gilt die Aussage ebenfalls. Ein gemeinsamer nichtnull Kernvektor würde einen zusätzlichen vollen Transporter liefern, entgegen $\mathfrak M(X)=k\mu_D$. Daher gibt es eine gemeinsame Bildgerade. Nach Wahl eines Erzeugers ist die Paarung auf $(X/P_2^\infty)\times(\mathfrak M(P_2^\infty)/k\mu_D)$ eine nichtausgeartete skalare $2\times2$-Paarung (rechter Kern null). Wie in A1 ist $[\xi]\mapsto\mathfrak M(\ker\xi)/k\mu_D$ auf der Geraden $\mathbb P((P_2^\infty)^\perp)$ ein projektiver linearer Isomorphismus auf die projektivierte Transporterquotientengerade (Vektorraumdimension 2). (TP §5 B5; GL §4; OP §2.4.)

**[übernommen] B6.** Der Fall $s=1$ ist bereits ausgeschlossen. B3–B5 gelten somit für generische Hilfsbasispunkte, und die dortigen Geraden sind die generischen Geraden von $\Pi$. Die rationale Zuordnung auf $\Pi\cong\mathbb P^2$ wird (wie in A2 durch Minoren, jetzt modulo $k\mu_D$) nach dem Linearitätslemma induziert von

$$
\bar M:x_\infty^\perp\to k^{31}/k\mu_D.
$$

Sie ist injektiv: Hätte sie einen nichtnull Kernvektor $\xi_1$, wären für generisches $\xi$ die beiden zusätzlichen Transportergeraden zu $\xi$ und $\xi+\xi_1$ gleich. Dann wären die vollen zweidimensionalen Transporterräume (die beide $k\mu_D$ enthalten) identisch. Ihr Schnitt kann aber nur $\mathfrak M(X)$ sein, da die beiden Hyperebenen verschieden sind. (TP §5 B6; GL §4; OP §2.4.)

**[übernommen] B7.** Wähle eine lineare Hochhebung $M:x_\infty^\perp\to k^{31}$ von $\bar M$. Für generische $\xi\in x_\infty^\perp$ ist $M(\xi)$ tatsächlich ein Transporter von $\ker\xi$, denn die Hochhebung ist nur bis auf $k\mu_D$ bestimmt, das ohnehin im Transporter liegt. Wie in A2 gilt nach Abschluss der irreduziblen Inzidenz für alle $\xi,x$ mit $\xi(x)=0$ die Inklusion $M(\xi)\odot a(x)\in\mathcal B$. Das Spurlemma liefert ein festes $\vartheta$ mit $M(\xi)\odot a(x)\equiv\xi(x)\vartheta\pmod{\mathcal B}$. Weil $\bar M$ injektiv ist, hat $\widehat{\mathfrak M}=M(x_\infty^\perp)\oplus k\mu_D$ Dimension $3+1=4$. Da $\mu_D\odot a(X)\subseteq\mathcal B$, erfüllt dieser Raum die Voraussetzung von Satz Z. Die Schranke 3 widerspricht seiner Dimension. (TP §5 B7; GL §4; OP §2.4.)

**[hergeleitet]** Satz B schließt 5-4b und 5-6b im Zweig $\dim D=1$ aus. Damit sind alle Profile mit $\rho=3$ erledigt. (TP §5 Anwendung; GL §5.)

### 7.3 Satz C: $\dim D\ge1$ und $l=6$ bei Länge 31

**[übernommen] C1.** Arbeite wieder über $F$ (kein algebraischer Abschluss ist nötig). Angenommen, $\dim D\ge1$ und $l=6$. Nach (DK) ist $\dim D=1$. Wähle den nichtnull vollen Multiplikator $\mu$ über $F$ und die Einbettung $E:X\hookrightarrow Y$ aus §4. Dann $D=FEx_0$. Der Quadrikenraum

$$
\mathfrak Q=\langle\Psi(X,EX)\rangle=\langle\mu\odot a(x)\odot a(x'):x,x'\in X\rangle
$$

liegt in $P$. Nach (QS) ist die Abbildung $\operatorname{Sym}^2X\to\mathfrak Q$, $xx'\mapsto\mu\odot a(x)\odot a(x')$, ein Isomorphismus, also $\dim\mathfrak Q=10$. (TP §6 C1; GL §3; OP §2.4.)

**[übernommen] C2.** Wähle $y'\in Y\setminus EX$, $\beta=b(y')$. Dann ist $P=\mathfrak Q+a(X)\odot\beta$. Weil $l=6$, gilt $\dim P=5+l=11=\dim\ker W$, somit $P=\ker W$. Der Raum

$$
X'=\{x\in X:a(x)\odot\beta\in\mathfrak Q\}
$$

hat Dimension 3, da er der Kern der Rang-1-Abbildung $X\to P/\mathfrak Q$ ist. Für $x\in X'$ existiert ein eindeutig bestimmtes $q_x\in\operatorname{Sym}^2X$ mit $a(x)\odot\beta=\mu\odot q_x(a)$; die Zuordnung ist linear. Der volle Multiplikatorraum ist basispunktfrei eindimensional, also sind $\mu$ bis auf Skalar, $EX=b^{-1}(\mu\odot a(X))$ und $\mathfrak Q$ unabhängig von $x_0$. Ein Ersatz von $y'$ durch $cy'+Ev$ mit $c\ne0$ ändert die Abbildung nach $P/\mathfrak Q$ nur um den Skalar $c$; daher ist auch $X'$ basispunktfrei. Wähle $x_0$ generisch außerhalb $X'$ und weiterhin mit $a(x_0)$ invertierbar. Falls nötig, wird der Basispunkt hier neu gewählt. Dies lässt die Voraussetzungen $l=\dim P-5=6$ und $\dim D=\dim\mathfrak M(X)=1$ unverändert, und (1) gilt an jedem solchen Basispunkt. Damit ist die zusätzliche offene Bedingung aus L1 erfüllt. (TP §6 C2; GL §3; OP §§2.2,2.4.)

**[übernommen] C3.** Für diesen Basispunkt gelten die direkten Summen

$$
J=\mu\odot a(x_0)\odot a(X)\ \oplus\ F(a(x_0)\odot\beta),\qquad
\ker W=\mathfrak Q\ \oplus\ F(a(x_0)\odot\beta).
$$

Die Zusatzgerade liegt außerhalb $\mathfrak Q$; die anderen Summanden haben Dimension 4 bzw. 10. Setze $\bar X=X/Fx_0$ und schreibe $\bar x_i$ für die Bilder der Basisvektoren $x_i$. Dann induziert der Isomorphismus aus C1 den Isomorphismus

$$
Q=\ker W/J\cong\operatorname{Sym}^2X/(x_0X)\cong\operatorname{Sym}^2\bar X.
$$

Unter ihm gilt $F_i(Ex)=\bar x_i\bar x$. Wähle eindeutig $c_i$ mit $x_i-c_ix_0\in X'$; dann ist $F_i(y')=\bar q_i$, die Klasse von $q_{x_i-c_ix_0}$ modulo $x_0X$. Auf $Y/D\cong\bar X\oplus F\bar y'$ sind die $F_i$ damit vollständig beschrieben. (TP §6 C3; GL §3.)

**[übernommen] C4.** Die Einschränkung von $H$ auf die drei Kopien von $EX$ ist modulo $D^3$ das Grad-3-Stück des Koszul-Differentials

$$
\Lambda^2\bar X\otimes\bar X\longrightarrow\bar X\otimes\operatorname{Sym}^2\bar X,\qquad
(e_i\wedge e_j)\otimes w\longmapsto e_i\otimes\bar x_jw-e_j\otimes\bar x_iw.
$$

Dabei bezeichnet $e_i$ in den äußeren Faktoren die Basis zu $\bar x_i$. Die drei unabhängigen Variablen $\bar x_1,\bar x_2,\bar x_3$ bilden im Polynomring eine reguläre Folge. Der entsprechende Koszul-Komplex ist exakt in jeder Charakteristik; in Grad 3 lauten die Dimensionen $1\to9\to18\to10$. Also hat das angegebene Differential Rang 8, und sein Kokern ist über $e_i\otimes q\mapsto\bar x_iq$ der Raum $\operatorname{Sym}^3\bar X$. Die drei weiteren Beiträge von $y'$ in den freien Eingaben $c_{ij}$ projizieren auf die Minoren

$$
M_{ij}=\bar x_i\bar q_j-\bar x_j\bar q_i\quad(1\le i<j\le3).
$$

Folglich

$$
h=8+\dim\langle M_{12},M_{13},M_{23}\rangle.\tag{C4}
$$

(TP §6 C4; GL §3; OP §2.4.)

**[übernommen] C5.** Identisch gilt die Syzygie

$$
\bar x_1 M_{23}-\bar x_2 M_{13}+\bar x_3 M_{12}=0.
$$

Wäre der Minorenraum eindimensional, gäbe es eine nichtnull Kubik $C$ mit $M_{ij}=\gamma_{ij}C$, nicht alle $\gamma_{ij}=0$. Die Syzygie würde $(\gamma_{23}\bar x_1-\gamma_{13}\bar x_2+\gamma_{12}\bar x_3)C=0$ ergeben. Der Polynomring ist ein Integritätsbereich, und die drei Variablen sind unabhängig. Also müssten alle $\gamma_{ij}=0$ sein, Widerspruch. Damit gilt notwendig $h\in\{8,10,11\}$ (keine Behauptung, dass alle Werte tatsächlich realisiert werden). (TP §6 C5; GL §3; OP §2.4.)

**[übernommen] C6.** Yangs (1) gibt $h\le l+3=9$. Also bleibt $h=8$, alle Minoren verschwinden. Aus $\bar x_i\bar q_j=\bar x_j\bar q_i$ und der Teilerfremdheit der verschiedenen Variablen folgt $\bar x_i\mid\bar q_i$ und anschließend $\bar q_i=\bar x_i\bar v$ für ein gemeinsames $\bar v\in\bar X$. Für einen Lift $v\in X$ von $\bar v$ gilt dann $F_i(y'-Ev)=0$ für alle $i$, also $y'-Ev\in D$. Dieser Vektor liegt außerhalb $EX$, weil $y'$ außerhalb $EX$ gewählt wurde; er ist insbesondere unabhängig von $Ex_0$. Das widerspricht (DK). Satz C ist bewiesen. (TP §6 C6; GL §3; OP §2.4.)

**[hergeleitet]** Satz C schließt 5-7 aus, da dieses Profil $l=6$ und $\dim D=1$ hat. Er schließt auch 5-6b mit $\dim D=1$ unabhängig von Satz B aus. Die Neuwahl des Basispunktes in C2 ist zulässig, weil nur die basispunktfreien Voraussetzungen von C transportiert werden; weder ein alter $\rho$- noch ein alter $h$-Wert muss erhalten bleiben. (TP §6 Anwendung; GL §§3,5; OP §2.2.)

## 8. Fallbilanz und Abschluss

**[hergeleitet]** Sämtliche in §3 hergeleiteten notwendigen Profile der Länge 31 sind in der folgenden Bilanz erfasst. (SP §3; DK §4; TP §7; GL §5; OP §§1–2.)

| Profil | $(\rho,l,h,\delta)$ | $\dim D$ | Widerspruch in dieser Fassung |
|---|---|---:|---|
| 5-1 | (3,3,6,0) | 2 | §5 Dreierkette |
| 5-2 | (3,4,7,0) | 2 | §5 Dreierkette |
| 5-3 | (3,5,7,0) | 2 | §5 Dreierkette |
| 5-4a | (3,5,8,0) | 2 | §5 Dreierkette |
| 5-4b | (3,5,8,1) | 0 | §7.1 Satz A |
| 5-4b | (3,5,8,1) | 1 | §7.2 Satz B |
| 5-5 | (3,6,8,0) | 2 | §5 Dreierkette |
| 5-6a | (3,6,9,0) | 2 | §5 Dreierkette (alte Koszul-Bedingung entbehrlich) |
| 5-6b | (3,6,9,1) | 0 | §7.1 Satz A |
| 5-6b | (3,6,9,1) | 1 | §7.2 Satz B; auch §7.3 Satz C |
| 5-7 | (4,6,9,0) | 1 | §7.3 Satz C |

**[hergeleitet] Schluss.** Die Annahme einer Zerlegung mit 31 Termen führt in jeder Profilgruppe zu einem Widerspruch. Yangs Satz 2 schließt alle kleineren Längen aus. Damit gilt $R_K(\langle4,2,5\rangle)\ge32$ für jeden Körper $K$. $\square$

**[hergeleitet] Charakteristik und Körper.** (SN) gilt durch das homogene Minorargument auch nach Skalarerweiterung. (R) benutzt nur die formale Ableitung auf $K(z)$; (QS) behandelt die Quadrate in Charakteristik 2 durch Additivität und den Spann der aktiven Formen. Die Diagonalargumente verwenden nur Differenzen verschiedener Eigenwerte. Z, A und B verwenden algebraische Geometrie über dem algebraischen Abschluss, insbesondere den charakteristikunabhängigen Transversalitätsnachweis in B2; die benötigte Injektivität wird skalarerweitert, nicht neu differenziert. C verwendet Alternierung mit Nulldiagonale und Koszul-Exaktheit über jedem Körper. Kein Schritt teilt durch 2. (GL §§2–5; AG §2; OP §2.)

**[hergeleitet] Abbruchentscheidung.** Kein Widerspruch zwischen den Quellen innerhalb des benötigten Anwendungsbereichs gefunden. Die früheren offenen Fallmeldungen in SP §6 und DK §4 betreffen den Stand vor A, B und C und widersprechen deren späteren Ausschlüssen nicht. Der bekannte allgemeine Randfehler von Z ist durch $m\ge n-1$ und die separate Behandlung des Nullraums behoben; er betrifft nicht $(4,5)$. L1 ist in §§2–3 und C2 explizit eingearbeitet; L2 in B2. Die Abbruchregel wird daher nicht ausgelöst. Es werden weder die älteren Transferlemmata noch neue Ausschlussmethoden als zusätzliche Beweise benötigt. (GL §§1–6; AG §1; OP §2.)

**[offen] Prüfgrenze.** Diese Fassung ist eine zusammenhängende mathematische Prosa-Beweiskette relativ zu Yangs Satz 2 und Gleichung (1) sowie den benannten Standardresultaten (Dimensionssatz, reguläre Folge/Koszul-Komplex, projektive Geometrie). Yangs vollständiger Beweis wird nicht erneut reproduziert. Es wurde kein neuer Lean-Lauf, keine Verfahrenssuche, keine numerische Reproduktion und keine Prioritätsprüfung durchgeführt; die Lean-Aussage für die Schranke 31 wurde im Quelltext gelesen. Die neue Schranke 32 ist in dieser Arbeit nicht formalisiert. Die Obergrenze ist nicht Teil dieser Fassung: OP §3a berichtet die exakte Prüfung des 32er-Verfahrens mit Nenner 2 für Charakteristik ungleich 2; eine Gleichheit in Charakteristik 2 wird nicht behauptet. Keine Änderung des Repositories oder des Projektstatus.

## 9. Quellenverzeichnis (fixierter Lesestand)

**[übernommen]** Alle Repository-Verweise beziehen sich auf Commit `3d590175fe7c4eaed267b46a96579825d5bd8407`. Die in den Quelldokumenten genannten früheren Lesestände sind deren jeweilige Entstehungsstände, nicht der Lesestand dieser Zusammenführung. Abschnittsangaben im Text sind die Abschnittsnummern der nachstehenden Dateien.

- **SP** — [`erkundung/chatgpt-425-sternprofile.md`](https://github.com/Justus42/matmul-rank-n2m/blob/3d590175fe7c4eaed267b46a96579825d5bd8407/erkundung/chatgpt-425-sternprofile.md): §§2–5 (Notation, Stern, Neunerliste, Kern und optionale Koszul-Bedingung).
- **DK** — [`erkundung/chatgpt-425-dreierkette.md`](https://github.com/Justus42/matmul-rank-n2m/blob/3d590175fe7c4eaed267b46a96579825d5bd8407/erkundung/chatgpt-425-dreierkette.md): §§2–4 (starke Normalisierung, Familie, Dreierkette und Reichweite).
- **TP** — [`erkundung/claude-425-teilsymmetrien.md`](https://github.com/Justus42/matmul-rank-n2m/blob/3d590175fe7c4eaed267b46a96579825d5bd8407/erkundung/claude-425-teilsymmetrien.md): §§1–7 (Eingänge, Transporter, Z, A, B, C und Bilanz).
- **RK** — [`erkundung/n2n/chatgpt-rechteck-dreierkette.md`](https://github.com/Justus42/matmul-rank-n2m/blob/3d590175fe7c4eaed267b46a96579825d5bd8407/erkundung/n2n/chatgpt-rechteck-dreierkette.md): §§1.1–1.2, 2, 3.1–3.4 (Normalform, Stern, Familie, Rückkehr und Kettenlemma). Die Gleichheit aus §1.3 für $n\ge5$ wird nicht auf $n=4$ übertragen.
- **QK** — [`erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md`](https://github.com/Justus42/matmul-rank-n2m/blob/3d590175fe7c4eaed267b46a96579825d5bd8407/erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md): §§1.1–1.3, 2.2–2.4 (Normalform, Stern, polare Rückkehr und additive Quadrik). Die quadratspezifische Surjektivität und der volle Multiplikatorträger werden nicht übernommen.
- **GL** — [`erkundung/chatgpt-gegenlesung-425-teilsymmetrien.md`](https://github.com/Justus42/matmul-rank-n2m/blob/3d590175fe7c4eaed267b46a96579825d5bd8407/erkundung/chatgpt-gegenlesung-425-teilsymmetrien.md): §§1–6 (generischer Basispunkt, Korrektur des Randes, C, A/B einschließlich B2 und Bilanz).
- **AG** — [`erkundung/antigravity-gegenlesung-425-satz-z.md`](https://github.com/Justus42/matmul-rank-n2m/blob/3d590175fe7c4eaed267b46a96579825d5bd8407/erkundung/antigravity-gegenlesung-425-satz-z.md): §§1–2 (Randfehler und korrigierte Voraussetzungen von Z).
- **OP** — [`erkundung/claude-425-pruefung/bericht.md`](https://github.com/Justus42/matmul-rank-n2m/blob/3d590175fe7c4eaed267b46a96579825d5bd8407/erkundung/claude-425-pruefung/bericht.md): §§1, 2.1–2.4 (Neunerliste, L1, L2, Dreierkette und Z/A/B/C); §3a nur für die Abgrenzung der Obergrenze.
- **YR** — Jason Yang, [arXiv:2609.14393v3, 12.10.2026](https://arxiv.org/html/2609.14393v3), Satz 2, Lemma 6/Korollar 7, Lemma 10/Gleichung (1), Lemma 14; Lean: [`lean/YangBounds/Statements.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/3d590175fe7c4eaed267b46a96579825d5bd8407/lean/YangBounds/Statements.lean), `YangBounds.yang_theorem_two`, `YangBounds.rank_four_two_five_ge`. Die Literaturformeln sind über die gelesenen Repo-Quellen übernommen.
