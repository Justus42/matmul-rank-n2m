Außerhalb der Stufen, ungeprüft, kein Status.

# Zweikernbarriere für s-dimensionale Kerne bei ⟨4,2,m⟩

## 0. Ergebnis und Reichweite

**[hergeleitet]** Für jeden Teilkern $D$ der Dimension $s\ge2$ folgt aus den erlaubten Eingängen

$$
\boxed{\dim(\mathcal A\odot b(D))\ge s+5.}\tag{P_s}
$$

**[hergeleitet]** Diese Schranke ist im abstrakten System aus Linearität von $y\mapsto E_y$, $(S_y)$, (SN), (QS) für alle nichtnull $y\in D$ und Produktinklusion sogar scharf: Für jeden $s\ge2$ und jede Charakteristik wird unten ein endliches Koordinatenmodell mit Gleichheit konstruiert. Es erfüllt insbesondere (I1) und (P7) für jedes unabhängige Paar. Es ist **kein** Matrixmultiplikationsverfahren; (R) und die Brent-Gleichungen werden für dieses Modell nicht beansprucht. Es widerlegt daher keine Tensorrang-Untergrenze, sondern die Möglichkeit, die angestrebte stärkere Mehrkernschranke allein aus den genannten abstrakten Voraussetzungen herzuleiten.

**[offen]** Ob die zusätzlichen Bedingungen eines tatsächlichen Verfahrens eine stärkere Schranke erzwingen, bleibt offen. Gemäß Abbruchregel endet der Angriff bei (P_s); Teilfrage 2 entfällt. Keine Untersuchung von $\delta\ge1$, kein Abstieg, keine Rechnersuche, kein Lean, keine Arbeit an $m=5$.

## 1. Lesestand und Eingänge

**[übernommen (Quelle: Abstieg §1, §3; Lesenotiz)]** Repo `Justus42/matmul-rank-n2m`, fixierter Lesestand `15189db19744b97ee5f3eb3ea46ead7b5cf815df`, lesender Zugriff am 14.12.2026. Beide angeforderten Dateien wurden an diesem Commit gelesen. Ergänzend wurde §4.1–4.3 der geschlossenen 425-Beweisfassung am selben Commit zur Herkunft von (QS) gelesen; verwendet wird nur der für beliebiges $m$ gültige Quadrikenschluss, nicht ein Resultat oder Profil für $m=5$. Die Bestätigung durch Antigravity (Neon) wird entsprechend dem Auftrag übernommen, nicht als hier separat gelesener Gegenlesungsbericht ausgegeben.

**[übernommen (Quelle: Abstieg §1)]** Über $F=K(z)$ seien $X=F^4$, $Y=F^m$, $a:X\to F^r$, $b:Y\to F^r$ die Auswertungen der Faktoren und $u=a(x_0)$ eine koordinatenweise Einheit. Es seien

$$
\mathcal A=a(X)\oslash u,\qquad \mathcal B=b(Y),\qquad U=b(D),\qquad V_D=\mathcal A\odot U.
$$

Hier bezeichnet $\odot$ bei Teilräumen stets den linearen Spann aller koordinatenweisen Produkte. Es gilt $1\in\mathcal A$, $U\subseteq V_D\subseteq\mathcal B$, $\dim U=s$ und $\dim\mathcal B=m$. Für $y\in D$ gibt es die Rückkehrabbildung $E_y:X\to Y$ mit

$$
b(E_yx)=\mu_y\odot a(x),\qquad \mu_y=b(y)\oslash u.\tag{S_y}
$$

(SN) besagt $a(x)\odot b(y)=0\Rightarrow x=0$ oder $y=0$. Insbesondere sind $a,b$ injektiv und $E_y$ für $y\ne0$ injektiv.

**[hergeleitet]** Die rechte Seite von $(S_y)$ ist bilinear in $(x,y)$, und $b$ ist injektiv. Daher ist $y\mapsto E_y$ linear, wenn $E_0=0$ gesetzt wird. Insbesondere ist für jeden Teilraum $D'\subseteq D$

$$
\mathcal A\odot b(D')=b\left(\sum_{y\in D'} E_y(X)\right).
$$

**[übernommen (Quelle: Abstieg §1, §3.1–3.2; Gesamtfassung §4.3; Lesenotiz)]** Für jedes $y\ne0$ in $D$ ist

$$
\operatorname{Sym}^2 X\longrightarrow F^r,\quad
xx'\longmapsto\mu_y\odot a(x)\odot a(x')\tag{QS}
$$

injektiv. Dies gilt für beliebiges $m$, auch in Charakteristik 2. Die bekannte Kreuzmultiplikation aus (QS), $(S_y)$ und (SN) ergibt (I1): $\dim(E_{y_0}(X)\cap E_{y_1}(X))\le1$ für unabhängige $y_0,y_1$. Daher gilt für jeden zweidimensionalen Teilkern $D'$

$$
\dim(\mathcal A\odot b(D'))\ge7.\tag{P7}
$$

## 2. Mehrkernlemma durch Verkürzung im tatsächlichen Produktraum

**[hergeleitet]** Wähle $s-2$ Koordinaten $Z$, so dass die Koordinatenprojektion $\pi_Z:U\to F^{s-2}$ surjektiv ist. Dies ist möglich, weil $\dim U=s$: Eine Matrix für eine Basis von $U$ besitzt $s$ linear unabhängige Koordinatenzeilen; man wählt $s-2$ davon. Bei $s=2$ ist $Z$ leer.

**[hergeleitet]** Setze $D'=\ker(\pi_Z\circ b|_D)$. Dann hat $D'$ Dimension zwei. Weil $U\subseteq V_D$, ist auch $\pi_Z|_{V_D}$ surjektiv, und folglich

$$
\dim\ker(\pi_Z|_{V_D})=\dim V_D-(s-2).
$$

Alle Produkte mit einem Faktor aus $b(D')$ verschwinden auf $Z$, also

$$
\mathcal A\odot b(D')\subseteq\ker(\pi_Z|_{V_D}).
$$

Mit (P7) ergibt sich

$$
7\le \dim V_D-(s-2),\qquad \dim V_D\ge s+5.
$$

Damit ist (P_s) bewiesen. $\square$

**[hergeleitet]** Anders als in der früheren Verkürzung (V) wurde hier direkt im Produktraum $V_D$ und nicht bloß im Oberraum $\mathcal B$ verkürzt. Dies ergibt die verlangte Dimensionsschranke. Die numerische Folgerung für $s$ gegenüber $m$ ist dennoch nur die bekannte (K5), da $V_D\subseteq\mathcal B$.

**[hergeleitet]** Vergleich mit der Zielschwelle: 

$$
(s+5)-\frac{3s+7}{2}=\frac{3-s}{2}.
$$

Somit ist die Ungleichung strikt für $s=2$, bei $s=3$ besteht Gleichheit, für $s\ge4$ reicht sie nicht. Insbesondere ergibt sich keine allgemeine Schließung des Zweiges $\delta=0$.

## 3. Warum die Linearität und sämtliche (QS) allein nicht mehr liefern

**[hergeleitet]** Das folgende Modell ist keine weitere Beweisroute für den Rang, sondern ein Schärfebeispiel für die Eingänge des ersten Ansatzes. Es vermeidet die bloße Berufung auf eine abstrakte Familie von Unterräumen mit kleinen Paarschnitten: Es realisiert tatsächlich gemeinsame koordinatenweise Multiplikation, eine lineare Familie von Rückkehrabbildungen und alle gewichteten Quadrikeninjektivitäten. Die Konstruktion und sämtliche Überprüfungen sind symbolisch, ohne Rechnersuche.

### 3.1 Definition des Modells

**[hergeleitet]** Sei $s\ge2$ beliebig, $F=K(z)$, und sei $T$ eine von $z$ verschiedene Polynomvariable. Schreibe $P_d=F[T]_{\le d}$. Wähle

$$
A_0=\langle 1,T^2,T^4+T,T^5\rangle_F,\quad
D_0=P_{s-1},\quad B_0=P_{s+4}.
$$

Damit sind $\dim A_0=4$, $\dim D_0=s$, $\dim B_0=s+5$. Setze für das Modell $m=s+5$, $r=6m+1$. Da $F$ unendlich ist, wähle $r$ verschiedene Elemente $c_1,\ldots,c_r\in F$ (beispielsweise $c_j=z^j$). Sei

$$
\operatorname{ev}(p)=(p(c_1),\ldots,p(c_r)).
$$

Diese Auswertung ist auf $P_{s+9}$ injektiv: Ein nichtnull Polynom vom Grad höchstens $s+9$ kann nicht an den $r>s+9$ verschiedenen Stellen verschwinden. Dies gilt in jeder Charakteristik. Ferner respektiert die Auswertung die Multiplikation, also $\operatorname{ev}(pq)=\operatorname{ev}(p)\odot\operatorname{ev}(q)$.

**[hergeleitet]** Identifiziere $X=F^4$ über die geordnete Basis $1,T^2,T^4+T,T^5$ mit $A_0$, und $Y=F^m$ mit $B_0$. Definiere $a=\operatorname{ev}|_{A_0}$, $b=\operatorname{ev}|_{B_0}$. Wähle $x_0=1$, also $u=a(x_0)=\mathbf1$. Setze $D=D_0\subseteq Y$. Folglich sind $\mathcal A=\operatorname{ev}(A_0)$, $\mathcal B=\operatorname{ev}(B_0)$ und $b(D)=\operatorname{ev}(D_0)$.

### 3.2 Linearität, (SN) und Rückkehr

**[hergeleitet]** Für $y\in D_0$ und $x\in A_0$ gilt $\deg(yx)\le(s-1)+5=s+4$. Die Abbildung

$$
E_y:A_0\to B_0,\qquad E_y(x)=yx
$$

ist somit wohldefiniert. Sie hängt linear von $y$ ab, erfüllt $E_y(1)=y$ und ist für jedes $y\ne0$ injektiv, da $F[T]$ ein Integritätsbereich ist. Für alle $y\in D_0$ gilt genau $(S_y)$ mit $\mu_y=b(y)$.

**[hergeleitet]** Auch (SN) gilt für alle $x\in X$ und alle $y'\in Y$, nicht nur für $y'\in D$: Sind beide Polynome nichtnull, ist $xy'$ nichtnull und hat Grad höchstens $5+(s+4)=s+9$. Seine Auswertung ist also nichtnull. Beide Auswertungen sind injektiv und $\mathcal A\odot b(D)\subseteq\mathcal B$.

**[hergeleitet]** Der Kern ist sogar maximal in dem abstrakten Sinn, dass $D_0=\{y'\in B_0:a(X)\odot b(y')\subseteq\mathcal B\}$. Für $y'\ne0$ in dieser Menge muss $\operatorname{ev}(T^5y')$ in $\operatorname{ev}(B_0)$ liegen. Aus der Injektivität der Auswertung auf $P_{s+9}$ folgt $T^5y'\in B_0$, also $\deg(y')\le s-1$. Die umgekehrte Inklusion wurde bereits gezeigt. Dies ist eine Aussage über das abstrakte Multiplikationssystem, keine Yang-Normalform eines Verfahrens.

### 3.3 Sämtliche Quadrikenschlüsse gleichzeitig

**[hergeleitet]** Die zehn symmetrischen Produkte der vier Basispolynome von $A_0$ sind linear unabhängig. Dazu ersetze in der Liste der zehn Produkte nur das Produkt $1\cdot(T^4+T)$ durch seine Differenz mit $(T^2)^2$. Sortiert nach dem Grad ergibt sich folgende Basis des Produktspanns:

$$
\begin{array}{c|l}
\text{Grad}&\text{Polynom}\\\hline
0&1\\
1&T=(T^4+T)-(T^2)^2\\
2&T^2\\
4&T^4\\
5&T^5\\
6&T^6+T^3\\
7&T^7\\
8&(T^4+T)^2\\
9&(T^4+T)T^5\\
10&T^{10}
\end{array}
$$

Die führenden Koeffizienten sind sämtlich 1; die Grade sind paarweise verschieden. Also sind diese zehn Polynome unabhängig über jedem $F$, auch in Charakteristik 2. Die vorgenommene Ersetzung ist eine invertierbare elementare Basisoperation auf der Liste der Produkte. Damit ist die formale Multiplikationsabbildung $\operatorname{Sym}^2X\to P_{10}$ injektiv.

**[hergeleitet]** Für jedes $0\ne y\in D_0$ und jede nichtnull Quadrik $q\in\operatorname{Sym}^2 X$ ist das zugehörige Polynom $q_A(T)$ aus den zehn Produkten nichtnull. Somit ist auch $y(T)q_A(T)$ nichtnull und hat Grad höchstens $(s-1)+10=s+9$. Die Auswertung ist daher nichtnull:

$$
\mu_y\odot q(a_t)_{t=1}^r
=\operatorname{ev}(yq_A)\ne0.
$$

Dies ist genau (QS), für **alle** nichtnull Multiplikatoren $\mu_y$ gleichzeitig. Der Beweis benötigt weder Division durch 2 noch Division durch einzelne Produktkoordinaten. Insbesondere gelten auch (I1) und (P7) nach den bereits bewiesenen Implikationen. Eine Skalarerweiterung ändert diese Argumente ebenfalls nicht, da die Auswertungsstellen verschieden bleiben und die führenden Koeffizienten der zehn Polynome weiterhin 1 sind.

### 3.4 Exakter gemeinsamer Produktrang

**[hergeleitet]** Der Polynomproduktspann $A_0 D_0$ ist in $P_{s+4}$ enthalten. Umgekehrt enthält er alle Monome $T^j$ für $0\le j\le s+4$. Dazu genügen zunächst die drei Basispolynome $1,T^2,T^5$ und die Monome $1,T,\dots,T^{s-1}$ in $D_0$: Ihre Produkte decken die ganzzahligen Exponentenintervalle $[0,s-1]$, $[2,s+1]$ und $[5,s+4]$ ab. Für $s\ge3$ ist deren Vereinigung das gesamte Intervall $[0,s+4]$. Für $s=2$ fehlt lediglich der Exponent 4; dann liefert $(T^4+T)\cdot1-T^1=T^4$ das fehlende Monom, da $T^1$ bereits im Spann liegt. Folglich gilt für alle $s\ge2$

$$
A_0D_0=P_{s+4}.
$$

Nach Auswertung und Injektivität ist daher

$$
\boxed{\mathcal A\odot b(D)=\mathcal B,\qquad
\dim(\mathcal A\odot b(D))=s+5.}\tag{E_s}
$$

Dies beweist die Schärfe von (P_s) im angegebenen abstrakten Rahmen. $\square$

## 4. Offene Stelle und Abbruch

**[hergeleitet]** Die erhoffte Mehrkernschranke $f(s)>(3s+7)/2$ kann für $s\ge3$ nicht aus (SN), $(S_y)$, der Linearität, den gleichzeitigen (QS), der Produktinklusion und (I1) allein folgen: Das Modell (E_s) erfüllt all diese Bedingungen und erreicht exakt $s+5\le(3s+7)/2$. Auch die zusätzliche Maximalität des abstrakten Kerns beseitigt das Hindernis nicht. Damit sind insbesondere die vorgeschlagenen allgemeinen Wachstumsformeln $3s+1$ und $2s+3$ für $s\ge3$ in diesem abstrakten Rahmen falsch (bei $s=2$ stimmen beide mit (P7) überein).

**[offen]** Die fehlende Eingangsinformation ist eine Bedingung, die das abstrakte Multiplikationsmodell von einem tatsächlichen Matrixmultiplikationsverfahren trennt. Beispielsweise ist nicht nur die aus (R) abgeleitete Quadrikeninjektivität bekannt, sondern auch die stärkere polare Rückkehridentität (R) mit Ableitung und Ausgabekanal. Diese Identität wird hier nicht erneut ausgewertet. Das Modell postuliert weder ursprüngliche Brent-Faktoren noch einen Ausgabekanal $W$ mit den geforderten Identitäten. Daher ist ausdrücklich nicht gezeigt, dass $s+5$ bei einem tatsächlichen Verfahren erreicht werden kann, oder dass der Zweig $\delta=0$ realisierbar ist. Eine stärkere Untergrenze unter den vollständigen Verfahrensannahmen bleibt offen.

**[hergeleitet]** Abbruch gemäß Auftrag: Der erste Ansatz liefert nichts über $s+5$ hinaus; das Schärfebeispiel erklärt, warum eine Fortsetzung ausschließlich mit denselben abstrakten Eingängen nicht helfen kann. Teilfrage 2 wird nicht bearbeitet. Kein numerischer Profiltest, keine Rechnersuche, kein Lean, kein Abstieg, keine Untersuchung der anderen Zweige. Die einzige neue Beweisaussage für tatsächliche Verfahren ist (P_s), relativ zu den übernommenen Eingängen. Keine unabhängige Gegenlesung dieses Berichts, keine Statusänderung, keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.

## 5. Quellen

**[übernommen (Quellenliste)]** Alle nachstehenden Repo-Dateien wurden am 14.12.2026 am fixierten Commit `15189db19744b97ee5f3eb3ea46ead7b5cf815df` lesend abgerufen:

- [chatgpt-n4-abstieg.md](https://github.com/Justus42/matmul-rank-n2m/blob/15189db19744b97ee5f3eb3ea46ead7b5cf815df/erkundung/n2n/chatgpt-n4-abstieg.md), §1 und §3: Notation, (SN), $(S_y)$, (QS), (I1), (P7), (V), (K5). Git-Blob `872bd4c1c41e4798ff5b856167d0a8f5bb80915d`.
- [begleitchat-lesenotiz-n4-abstieg.md](https://github.com/Justus42/matmul-rank-n2m/blob/15189db19744b97ee5f3eb3ea46ead7b5cf815df/erkundung/n2n/begleitchat-lesenotiz-n4-abstieg.md): Nachrechnung und offene Mehrkernfrage. Git-Blob `d46df58b5283ecfd3f8fcf8264740fd82aa82abb`.
- [chatgpt-425-geschlossene-beweisfassung.md](https://github.com/Justus42/matmul-rank-n2m/blob/15189db19744b97ee5f3eb3ea46ead7b5cf815df/erkundung/chatgpt-425-geschlossene-beweisfassung.md), §4.1–4.3: ausschließlich Herkunft und Reichweite der allgemeinen Identitäten $(S_y)$, (R), (QS); keine neue Arbeit am Format mit $m=5$.

**[hergeleitet]** Das Polynommodell in §3 ist eine eigenständige Konstruktion dieses Auftrags, ohne externe Literatur oder Rechnerexperimente.
