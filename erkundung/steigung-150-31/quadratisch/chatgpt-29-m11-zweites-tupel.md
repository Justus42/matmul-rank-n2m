Außerhalb der Stufen, ungeprüft, kein Status.

# m=11, r=54: das d=0-Tupel (3,0,0,0,3,3,0)

## 0. Lesestand, Fehlerkontrolle und Ergebnis

**übernommen (Quelle)** — Main beim Abruf: `f4781c01d89ce85896d92c91960d7cde5f200587`. C-Dateien sind im Folgenden relativ zu `erkundung/steigung-150-31/quadratisch/` bezeichnet. Gelesen: `restliste/bericht.md` (Aufzählung, Zuordnung des d=0-Tupels), C12 §5, C16 §§1–3,6, C17 §§1–5,7, C13 B1–B4, C22 §§1.4,2.2–2.3, C23 §§1–2, C18 B1–B2, C4 §3 (K35), C24 §1.1, C25 §1.1, C26 §1, C27 §3, C28 §1 sowie die entsprechenden Stellen der `uebergabe-chatgpt.md` (§§1.1–1.2,2.2,3,5.1–5.4). Frühere Herleitungen werden nur an den unten genannten Fundstellen benutzt. Die ausgeschlossenen Dateien und Verzeichnisse wurden nicht aufgerufen. Links oder historische Dateinamen in den erlaubten Quellen werden nicht verfolgt, wenn sie zu einer ausgeschlossenen Datei führen. Ein gemeinsamer generischer Scherrahmen SC, FE, $2\ne0$, $F=F_0(z)$; bei Bedarf der in Übergabe §5.1 zulässige bezüglich z konstante Richtungsparameter T. Keine Repo-Änderung, keine Umnormierung, kein Lean.

**hergeleitet (Prosa)** — In den hier verwendeten Gleichungen C16 (16.3)–(16.8), C17 (17.1),(17.8), C22 (22.9)–(22.13) und den Quotienten-/Ableitungsidentitäten C24–C28 finde ich keinen neuen algebraischen Fehler. Eine notwendige Einschränkung ist ausdrücklich beizubehalten: C17 §7 überträgt für $t=10$ die guten Graphfilter, nicht die einzige Kubikrelation oder die Faserschranke aus der Ein-Ergänzungs-Lage bei m=10. Für die kleinen t ist der Abschluss $H_{K'}=J$ nicht als Eingang verfügbar. Die neue Rechnung verwendet deshalb drei gemischte Relationen für zwei Ergänzungsvektoren. Ein vollständiger Ausschluss eines der drei allgemeinen t-Haushalte folgt nicht; insbesondere wird aus den neuen Dimensionsfiltern keine Realisierbarkeit behauptet.

**hergeleitet (Prosa)** — Neue Resultate: (i) Die drei gemischten Relationsspalten und ihre linearen Vielfachen liefern eine exakte Präsentation bis Grad drei. Die volle gemischte Matrix hat Rang drei über dem Polynomquotientenkörper; für $HP_3$ bleiben nur die Dimensionen 27,29,30. (ii) Die Graphabbildung auf jedem einzelnen Y-Faserblock ist injektiv, unabhängig von $t$ und vom gemeinsamen Richtungsabschluss. (iii) Der Abschluss $H_{K'}$ besitzt höchstens eine zusätzliche Dimension über J. (iv) Der Zweiminerkern besitzt exakt Dimension $2t-12$; der passende Abschluss auf J schöpft diese Kapazität für alle t aus. (v) Eine gemeinsame Konkurrenzschranke je festem Punkt ergibt sich direkt aus der gesamten konstanten Syzygienmatrix. Daraus und aus der Spektralrechnung folgen bedingte Ausschlüsse in $t=10$ sowie verschärfte Restlisten bei $t=9,8$.

## 1. Teil 1: welche Hebel bleiben bei d=0?

**übernommen (Quelle)** — Ausgangsdaten: $m=11$, $r=54$, $k=21$, $g=d=e=s=0$, $h_*=3$, $n=v=3$, $K'=S=JP_1$, $\dim J=11$, $\dim K''=33$, $\dim Z=12$. K52 und C12 §5 liefern die injektive quadratische Auswertung auf H; die homogenen formalen Formen vom Grad j heißen $\mathcal P_j=F[X_0,X_1,X_2]_j$, ihre Auswertung bei $a=(1,a_1,a_2)$ erzeugt $P_j$. Somit $\dim HP_1=9$, $\dim HP_2=18$. [Restliste, Aufzählung; C12 §5; C16 §6; Übergabe §1.2.] 

**hergeleitet (Prosa)** — Nach der Faserinklusion in Übergabe §3 (Master-Ungleichung) gilt $F^\Omega\subseteq K''$. T8 liefert die surjektive Abbildung $B(x)=P(b_0x)$ von $K'$ nach $F^r/K''$, $P$ die Quotientenprojektion. Beide Dimensionen sind 21, daher $B$ bijektiv. Für $U=K'\cap F^\Omega$ ist $b_0U\subseteq K''$, folglich $U=0$. Für $(u,w)\in D$ ist $b_0u-w\in F^\Omega\subseteq K''$, also $B(u)=0$, $u=0$, danach $w\in U=0$. Somit $D=0$, $p=\dim D=0$, und aus D1 folgen $|Y|=42$, $|\Omega|=12$, $Z=F^\Omega$, $K''=K'\oplus F^\Omega$. Die Fehlerabbildungen $u,Q$ auf $J^3_0$ und sämtliche gerichteten $u_\gamma,w_\gamma$ auf ihrem jeweiligen Definitionsbereich verschwinden. D2* ergibt $\psi(H)=0$. [C16 §6; Übergabe §§1.1–1.2,2.2.]

**hergeleitet (Prosa)** — Quotient und Niveauhebel: Da $d=0$, ist $K''=K'+Z$ unter allen $a_i$ invariant (K1). Jeder diagonale Richtungsmultiplikator $a_\gamma$ induziert einen diagonaliserbaren Quotientenoperator, wie in C24 (24.1), auch für bewegte $\gamma$. Jedoch sind hier $P(F^\Omega)=0$ und $\ker B=0$. Es existieren keine ausgezeichnete Nullrichtung μ, kein Niveau $t_*$, kein $B_*$ und kein projizierender Fehlervektor wie in C28. Alle Richtungen haben Projektionsrang null auf $K''$. Die im d=1-Fall benutzte Nichtnullklasse aus Ω fehlt. Insbesondere darf C28 (28.7) nicht auf einen einzelnen ausgezeichneten Y-Punkt übertragen werden.

**hergeleitet (Prosa)** — Setze $W=K'|Y$, $\beta=b_0|Y$, $A_i^Y=a_i|Y$, $A_0^Y=1$. Weil $U=0$, gibt es einen eindeutigen Graphen $\Gamma:W\to F^\Omega$. Die Abbildung $P(f)\mapsto[f|Y]$ ist ein Isomorphismus $F^r/K''\simeq F^Y/W$. Der Raum W ist invariant unter $A_i^Y$, und $D=0$ gibt

$$F^Y=W\oplus\beta W,\qquad \dim W=21.\tag{29.1}$$

**hergeleitet (Prosa)** — Die Y-Punkte sind konstant in den ursprünglichen a-Koordinaten. Für eine bezüglich z konstante generische Richtung lassen sich alle verschiedenen Y-Punkte durch ihre Niveaus trennen (die endlich vielen zu vermeidenden Richtungsgeraden). Auch die Zweizeilenrechnung C27 (27.16) gilt für jede echt bewegte Richtung mit unabhängiger Ableitung. Die gemeinsame Eigenraumzerlegung ist nun gerade $W=\bigoplus_P W_P$, mit $W_P=W\cap F^{Y_P}$ und $|Y_P|=2d_P$, $d_P=\dim W_P$. Via B entspricht $W_P$ dem Quotientenblock $F^{Y_P}/W_P$. Weil $W_P\cap\beta W_P=0$, gilt auf jeder Faser $y\in W_P$ und $P(b_0y)=0\Rightarrow y=0$. Dieser Nullklassenschluss ist stärker als bei d=1, liefert aber keine a-priori Nullklasse der Y-Anteile eines allgemeinen Vektors aus $K'$. Dessen B-Bild ist gerade seine nichtverschwindende Klasse, falls der Vektor nichtnull ist.

**hergeleitet (Prosa)** — Die Eingabeableitung aus C25 §1.1/C26 §1 bleibt verfügbar und vereinfacht sich: $\nabla(q_z\xi)=q_z\dot\xi$ mit $q_z=q-zp_\beta$, $\pi(q_z\xi)=p_\beta\xi$. In der Produktregel für $x,a_\gamma x\in J$ entfällt $u_\gamma(x)$. Für ein Tripel $j_i=q_z\xi_i$ in $J^3_0$ sind nach Übergabe L4 sämtliche drei Taylorwerte des Rohpolynoms

$$R(X;\xi)=\sum_i(A_i+XB_i)(q-Xp_\beta)\xi_i$$

**hergeleitet (Prosa)** — null. Wegen $\deg_X R\le2$, $2\ne0$ folgt die Identität $R(X;\xi)\equiv0$ bei eingefrorenen Eingabekoeffizienten. Also ist der gesamte 12-dimensionale Syzygienraum in Eingabekoordinaten der erweiterte Kern des konstanten Systems

$$\sum_i A_i q\xi_i=0,\qquad\sum_i(B_i q-A_i p_\beta)\xi_i=0,\qquad\sum_i B_i p_\beta\xi_i=0.\tag{29.2}$$

**hergeleitet (Prosa)** — Dasselbe Argument für beide gerichteten Rohrelationen liefert eine konstante Eingabebasis von H samt den konstanten Fortsetzungen $a_i h$. Der gemeinsame Kern der drei Taylorwerte wird hier nicht nur auf einem Fehlerhyperraum erreicht, sondern auf ganz H und dem gesamten Syzygienraum. Insbesondere $\nabla H\subseteq H$ und $\nabla(J^3_0)\subseteq J^3_0$. Dies folgt aus einem konstanten Koeffizientensystem, nicht aus einer Umkehrung des Schlusses „konstant ⇒ Ableitung null“. [C17 §4.1; C26 §1; Übergabe L4.]

**hergeleitet (Prosa)** — L4 für den zweiten Tripelfehler ist zwar anwendbar, aber $Q(\ker u)=Q(J^3_0)=0$ ohnehin, da D=0. Eine Fehlergerade wie in C26 (26.16) kann hier nicht entstehen. Der Nutzen der zweiten Ableitung ist statt dessen die konstante Präsentation (29.2) und die Polarisierung der Ergänzungsrelationen. In diesem Sinn sind die Hebel wie folgt einzustufen:

| Marke | Hebel | Verfügbarkeit bei d=0 |
|---|---|---|
| **hergeleitet (Prosa)** | Quotientenoperator C24 (24.1) | verfügbar; sogar alle a-Richtungen wirken. |
| **hergeleitet (Prosa)** | Eigenlagen C27/C28 | verfügbar mit Änderung: vollständige Y-Blockzerlegung, keine ausgezeichnete Ω-Klasse. |
| **hergeleitet (Prosa)** | Nichtnullige Ω-Kopplung C28 | nicht verfügbar: $P(F^\Omega)=0$, B bijektiv, kein Ausnahmeblock. |
| **hergeleitet (Prosa)** | Eingabeableitung C25/C26 | verfügbar; konstante Koeffizienten von ganz H und $J^3_0$. |
| **hergeleitet (Prosa)** | L4 / zweiter Fehler C26 §3 | verfügbar mit Änderung: alle Fehler schon null; stattdessen vollständige Rohpolarisierung. |

## 2. Teil 2, zuerst t=10: gemeinsamer Rang- und Relationsrahmen

### 2.1 Der vollständig gute Haushalt

**übernommen (Quelle)** — C16 §§2–3,6 und C17 §7: $V=J|\Omega+\pi(J)|\Omega$, $t=\dim V\in\{8,9,10\}$. Definiere $D_i(x)=\Gamma(A_i^Yx_Y)-a_ix_\Omega$ für $x\in K'$, den guten Raum $K'_g=\{x\in K':D_i(x)=c_i\rho(x),\ i=1,2\}$, die eindeutige Abbildung $\rho:K'_g\to F^\Omega$, sowie $H_K=H_{K'}=\ker\rho=\{x\in K':a_1x,a_2x\in K'\}$. Es gilt $J\subset H_K$, $V\subseteq\operatorname{im}\rho$, wegen $\rho(\kappa(j))=-j_\Omega$, $\rho(b_0\pi(j))=\pi(j)_\Omega$. Die Paarabbildung

$$\mathcal L:V^3\to(F^\Omega)^2,\quad(f_i)\mapsto(\sum_i a_i f_i,\sum_i b_i f_i)$$

**übernommen (Quelle)** — ist surjektiv und besitzt Kern der Dimension $3t-24$. Insbesondere $11+t\le\dim H_K+t\le\dim K'_g\le21$. Bei $t=10$ gilt zwingend $K'_g=K'$, $H_K=J$, $\operatorname{im}\rho=V$; die Graphzeile bei ω ist auf den konstanten Y-Punkten der Rohgeraden $L_\omega=\mathbb P\langle A^\omega,B^\omega\rangle$ getragen. [C16 (16.6)–(16.8), §6; C17 (17.3),(17.8), §7.]

**hergeleitet (Prosa)** — Die rohe Paarabbildung mit Zeilen A,B hat denselben Kern und ist surjektiv, weil die normierte und rohe Ausgabe durch eine invertierbare punktweise Zweiermatrix verbunden sind. Auf Ω setze $D_z=A_0+zB_0$, $\Delta_{ij}=A_iB_j-A_jB_i$, $n_\omega=(\Delta_{12},-\Delta_{02},\Delta_{01})_\omega$. Dann $c_i=\Delta_{0i}/D_z^2$. Der Raum V ist konstant als Spanne von $q|\Omega,p_\beta|\Omega$; die drei Minoren sind konstant. Es gilt $\dim\{f:n_i f\in V\ (i=0,1,2)\}=6$ bei $t=10$. Diese Zahl ersetzt den Kernrang fünf aus dem m=10-Haushalt. Eine Erhöhung von t über zehn ist weiterhin ein hinreichendes, aber nicht erreichtes Ausschlussziel.

### 2.2 Drei konstante Ergänzungsrelationen: Präsentation bis Grad drei

**hergeleitet (Prosa)** — Wähle die drei konstanten H-Eingabevektoren $h_l$, $l=1,2,3$, und ihre neun unabhängigen Eingabespalten $a_i h_l$, $i=0,1,2$. Ergänze sie durch zwei konstante Eingabevektoren $j_1^*,j_2^*$; $G=\langle j_1^*,j_2^*\rangle$, $J=HP_1\oplus G$. Die neun Koszul-Syzygien auf H haben Rang neun ($s=0$); alternativ ergibt sich dies aus der Injektivität der quadratischen H-Auswertung und der formalen Koszulabbildung. Ihre Ergänzung im konstanten 12-dimensionalen Syzygienraum (29.2) kann konstant gewählt werden. In den letzten drei Relationen entstehen eine $2\times3$-Matrix $L=(L_{ai})$ von homogenen Linearformen und eine $3\times3$-Matrix $F=(F_{li})$ von homogenen Quadriken (F bezeichnet in dieser gemischten Matrixnotation nicht den Körper), so dass für $i=1,2,3$

$$\sum_{a=1}^2 L_{ai}(a)j_a^*=\sum_{l=1}^3 F_{li}(a)h_l.\tag{29.3}$$

**hergeleitet (Prosa)** — Die drei Spalten von L sind über dem konstanten Feld unabhängig: Eine konstante Relation zwischen ihnen würde eine Relation allein auf $HP_1^3$ ergeben, dessen Kern gerade neun Dimensionen hat ($27-18=9$). In (29.3) wurden die drei quadratischen H-Seiten in der eindeutigen symmetrischen Darstellung aus C16 §1 gewonnen. Auf der Ebene formaler Module setze

$$\begin{aligned}
\mathcal M_1&=(H\otimes\mathcal P_1)\oplus G,\\
\mathcal M_2&=(H\otimes\mathcal P_2)\oplus(G\otimes\mathcal P_1),\\
\mathcal M_3&=(H\otimes\mathcal P_3)\oplus(G\otimes\mathcal P_2),\qquad
\mathscr R=\binom{F}{-L}.
\end{aligned}$$

**hergeleitet (Prosa)** — Die Auswertung hat Bild J, K′ bzw. K″; die formalen Dimensionen sind 11,24,42 und die Auswertungsränge 11,21,33. Also sind die Kerndimensionen 0,3,9. Die drei Spalten von $\mathscr R$ bilden die Basis des zweiten Kerns. Sie werden bei gemischten Graden wie üblich durch X_i multipliziert. Die neun Produkte $X_i\mathscr R_j$ bilden die Basis des dritten Kerns, und zwar nicht nur einen Teil davon:

**hergeleitet (Prosa)** — Sei $Q\in\mathcal M_3$ mit Nullauswertung. Schreibe $Q=\sum_{i=0}^2 X_i Q_i$ mit $Q_i\in\mathcal M_2$. Die Auswertungen $x_i$ liegen in $K'$ und bilden ein lineares Syzygientripel. Wegen $e=0$ ist die Koszul-Abbildung auf $J^3$ auf diesen ganzen Syzygienraum surjektiv: Ihr Rang $3m-n=30$ ist gleich $3\dim K'-\dim K''=30$. Schreibe daher das Tripel $x_i$ als Koszul-Bild und hebe seine drei J-Koeffizienten über die bijektive Auswertung von $\mathcal M_1$. Das formale Koszul-Tripel $\widetilde Q_i$ besitzt $\sum X_i\widetilde Q_i=0$, und die Differenzen $Q_i-\widetilde Q_i$ werten null aus, gehören also zur Spanne der drei Relationsspalten. Somit $Q=\mathscr R A$ für $A\in\mathcal P_1^3$. Beide Räume haben Dimension neun; insbesondere ist diese Darstellung eindeutig:

$$\boxed{\ker\operatorname{ev}_{\mathcal M_3}=\mathscr R\mathcal P_1^3,\qquad \mathscr R A=0,\ A\in\mathcal P_1^3\ \Rightarrow\ A=0.}\tag{29.4}$$

**hergeleitet (Prosa)** — Dies benutzt die Koszul-Sättigung bei e=0 auf J, nicht die hier falsche Sättigung bei $h_*=0$ auf H. Fundstellen für die Ausgangsdimensionen und die Koszulabbildung: C13 B1–B4, C17 §2.3/§7, SOL2 „Rahmen und Richtungsabschlüsse“ (nur das allgemeine Koszul-Rangargument), Übergabe §1.2. Die gemischte Präsentation (29.3)–(29.4) ist die neue Rechnung für dieses Tupel.

### 2.3 Polarisierung und mögliche Kubikdimensionen

**hergeleitet (Prosa)** — Auf Ω gilt für die konstante Eingabebasis von H $h_l|\Omega=D_z\widetilde h_l$ mit konstantem $\widetilde h_l$ (D2*, $\psi(H)=0$, C17 §4.1). Für die neun J-Eingabespalten $a_i h_l$ sind die Rohwerte $q_{li}=A_i\widetilde h_l$, $p_{li}=-B_i\widetilde h_l$. Für die beiden Ergänzungen schreibe an einer Ω-Stelle $G_{a,\omega}(s,v)=s q_a^*-v p_a^*$ in zwei unabhängigen formalen Variablen s,v. Setze $u_\omega=(\widetilde h_1,\widetilde h_2,\widetilde h_3)_\omega$. Die Rechnung C16 (16.1) gilt für (29.3) summenweise über beide Ergänzungsvektoren: Die Syzygienkomponenten sind $\sum_a l_{ai,j}j_a^*-\sum_l a_l h_{jl}$, und $u=Q=0$ ergibt die beiden polaren Koeffizienten. In Rohkoordinaten ist das exakt

$$L(sA^\omega+vB^\omega)^t\binom{G_{1,\omega}(s,v)}{G_{2,\omega}(s,v)}=F(sA^\omega+vB^\omega)^t u_\omega^t.\tag{29.5}$$

**hergeleitet (Prosa)** — Zur Kontrolle der Polarisation: Ist $F_i=\sum_{j,l} X_jX_l h_{jl}$ mit $h_{jl}=h_{lj}\in H$, so liefert die Nullheit des ersten und zweiten Fehlers der i-ten Syzygie die Koeffizienten $\sum_a[L_{ai}(b)j_a^*-L_{ai}(a)\pi(j_a^*)]=2\sum a_jb_l h_{jl}$ und $-\sum_a L_{ai}(b)\pi(j_a^*)=F_i(b)$. Zusammen mit (29.3) sind dies die Koeffizienten von $\sum_a L_{ai}(a+Xb)(j_a^*-X\pi(j_a^*))=F_i(a+Xb)$. Homogenisieren und $h_l=D_z\widetilde h_l$ einsetzen ergibt (29.5). Es wird keine Division durch die möglicherweise verschwindenden Linearformen in L benutzt. Auf Y gilt zusätzlich der beliebiggradige Transfer C16 (16.4), weil (29.1) direkt ist.

**hergeleitet (Prosa)** — Die Kubikrelationen auf H entsprechen nach (29.4) genau den $A\in\mathcal P_1^3$ mit $LA=0$; das Bild $FA$ ist wegen (29.4) injektiv auf diesem Kern. Es gibt folgende vollständige Unterscheidung der *formalen* L-Typen (nicht der realisierbaren Verfahren):

**hergeleitet (Prosa)** — Rang eins von L über dem Polynomquotientenkörper: Eine primitive gemeinsame Spalte ist entweder vom Grad eins oder null. Bei Grad eins wären alle drei Spalten konstante Vielfache, entgegen ihrer konstanten Unabhängigkeit. Bei Grad null sind sie ein konstanter Nichtnullvektor mal drei unabhängigen Linearformen. Durch konstante Basiswahl in G und im Relationsraum (keine Änderung von a,b) erhält man

$$L=\begin{pmatrix}X_0&X_1&X_2\\0&0&0\end{pmatrix}.\tag{29.6}$$

**hergeleitet (Prosa)** — In (29.6) hat der lineare Kern von L genau Dimension drei (die drei formalen Koszul-Syzygien der X_i). Also besitzt der Kubikkern auf H Dimension drei, $\dim HP_3=27$. Hier hat eine Ergänzung $j_1^*$ alle drei Produkte in $HP_2$, die andere Ergänzung taucht in keiner der zwölf Syzygien auf. Dies ist eine neue zulässige Typbeschreibung, kein Beleg eines Verfahrens.

**hergeleitet (Prosa)** — Rang zwei von L: Die drei vorzeichenbehafteten $2\times2$-Minoren bilden einen homogenen Grad-zwei-Kernvektor. Division durch ihren gemeinsamen Teiler $g_L$ ergibt den primitiven Kernvektor $M$ vom Grad $2-\deg g_L$. Jeder Polynomkernvektor ist ein polynomialer Vielfaches von M (rationale Proportionalität und Primitivität im faktoriellen Polynomring). $\deg g_L=2$ würde einen konstanten Nichtnullkern von L liefern und ist unmöglich. Bei $\deg g_L=1$ erhält man genau einen linearen Kernvektor, also eine H-wertige Kubikrelation $FM\ne0$ und $\dim HP_3=29$. Bei $\deg g_L=0$ gibt es keine lineare Kernrelation, also $\dim HP_3=30$. Es gibt dann eine formale H-wertige quartische Relation $FM$; ihre Nichtnullheit wird im nächsten Abschnitt hergeleitet.

| Marke | Typ L | $\dim\ker(H\otimes\mathcal P_3\to HP_3)$ | $\dim HP_3$ |
|---|---|---:|---:|
| **hergeleitet (Prosa)** | Rang 1, (29.6) | 3 | 27 |
| **hergeleitet (Prosa)** | Rang 2, $\deg g_L=1$ | 1 | 29 |
| **hergeleitet (Prosa)** | Rang 2, $\deg g_L=0$ | 0 | 30 |

**hergeleitet (Prosa)** — Insbesondere ist Dimension 28 ausgeschlossen. Die alte Einzelkubik-Rechnung C17 §4 kann hier nur in der mittleren Zeile und mit zusätzlichen Bedingungen an M verwendet werden. Die drei Typen wurden aus der neuen Präsentation erhalten, nicht aus einer neuen Defektenumeration.

### 2.4 Die volle gemischte Matrix hat Rang drei

**hergeleitet (Prosa)** — Zunächst Rang zwei von L mit $\deg g_L=1$: Rang kleiner als drei von $\mathscr R$ würde $FM=0$ für den linearen primitiven Kernvektor M liefern. Das widerspricht (29.4).

**hergeleitet (Prosa)** — Rang zwei von L mit $\deg g_L=0$: Hätte $\mathscr R$ Rang zwei, wäre $F=UL$ mit einer rationalen $3\times2$-Matrix U. Jeder Eintrag von U ist homogen vom Grad eins. Für jeden irreduziblen Faktor eines möglichen Nenners kann man wegen der teilerfreien Minoren von L ein Zweierspaltenpaar mit Determinante nicht durch diesen Faktor teilbar wählen. Die Cramer-Formel für $U=F_{ij}L_{ij}^{-1}$ zeigt, dass an diesem Faktor kein Pol vorliegt. Daher hat U polynomiale Einträge vom Grad eins. Weil keine Gerade sämtliche Minoren von L teilt, hat L auf jeder Rohgeraden über deren Quotientenkörper Rang zwei. Mit (29.5) folgt dort eindeutig $G_{a,\omega}(s,v)=\sum_l u_{\omega,l}U_{la}(sA+vB)$. Also liegen die beiden Vektoren

$$x_a=j_a^*-\sum_l U_{la}(a)h_l\in J\quad(a=1,2)$$

**hergeleitet (Prosa)** — ganz auf Y; sie sind unabhängig modulo $HP_1$. Aus (29.3) folgt $\sum_a L_{ai}(a)x_a=0$ für jede Spalte i. Schreibe $L_{ai}=\sum_j l_{ai,j}X_j$. Dann liegt das Tripel mit Komponenten $\sum_a l_{ai,j}x_a$ in $J^3_0$ und ist auf Y getragen. Sein Θ-Bild verschwindet, weil auf Y $b=b_0a$ gilt und seine σ-Summe null ist. T7 erzwingt alle Komponenten null. Die Unabhängigkeit der x_a erzwingt sämtliche l-Koeffizienten dieser Spalte null, entgegen der Unabhängigkeit der L-Spalten. Somit hat auch hier $\mathscr R$ Rang drei. Insbesondere ist die quartische Relation $FM\ne0$.

**hergeleitet (Prosa)** — Rang eins von L, in der Fassung (29.6): Schreibe $X=(X_0,X_1,X_2)$ und die l-te Zeile von F als $F_l$ (Zeile dreier Quadriken). Wäre $\mathscr R$ von Rang höchstens zwei, lägen die $F_l$ zusammen mit X in einem höchstens zweidimensionalen Raum über dem Polynomquotientenkörper. Der Fall Rang eins würde jede lineare Koszul-Syzygie von X zu einer formalen Nullsyzygie von $\mathscr R$ machen und widerspräche (29.4). Bei Rang zwei sind alle nichtnulligen Kreuzprodukte $X\times F_l$ proportional. Wähle ihre gemeinsame primitive homogene Vektorspalte K, so dass $X\times F_l=R_l K$ mit polynomialen $R_l$. Ihre Komponentengrade sind $\deg K=j$, $\deg R_l=3-j$. Es gilt $X\cdot K=F_l\cdot K=0$ für alle l. $j=0$ ist wegen $X\cdot K=0$ unmöglich; $j=1$ widerspricht (29.4). Es verbleiben j=2 oder3.

**hergeleitet (Prosa)** — Aus (29.5),(29.6) folgt $F_{i,u_\omega}|L_\omega=X_iG_{1,\omega}$, also $(\sum_l u_{\omega,l}R_l)K$ verschwindet auf der Rohgeraden. Da K primitiv ist, verschwindet K dort nicht identisch. Folglich teilt die Linearform $n_\omega$ das Polynom $\sum_l u_{\omega,l}R_l$. Bei j=3 sind die $R_l$ konstant, nicht alle null: Dann verschwindet die zugehörige nichtnullige H-Kombination auf ganz Ω. Das widerspricht Θ-Injektivität auf ihren drei Koszul-Syzygien. Bei j=2 ist $\sum_l h_l R_l$ eine nichtnullige H-wertige Linearform, deren Koeffizientenrang r zwischen eins und drei liegt. Schreibe sie $\sum_{j'=1}^r \widehat h_{j'}\ell_{j'}$ mit unabhängigen $\widehat h_{j'}$ und unabhängigen Linearformen $\ell_{j'}$. Auf jeder Ω-Zeile mit nichtnulligem $\widehat u=(\widetilde{\widehat h}_{j'})$ ist $n_\omega$ proportional zu $\sum_{j'}\widehat u_{j'}\ell_{j'}$. Für die 3r Koszul-Spalten dieser H-Vektoren sind daher sämtliche Zeilen $\widehat u\otimes n_\omega$ Bilder symmetrischer Quadrattensoren, Rang höchstens $r(r+1)/2<3r$. Auf einer Zeile mit $\widehat u=0$ ist ihr Beitrag null. Das widerspricht wiederum Θ-Injektivität. (Dieselbe lineare Symmetrierechnung findet sich für die Einzelkubik in C17 §4.3; hier wird sie auf die gemeinsame primitive Vektorspalte angewandt.)

**hergeleitet (Prosa)** — Damit gilt in allen drei Typen

$$\boxed{\operatorname{rk}_{F(X_0,X_1,X_2)}\mathscr R=3.}\tag{29.7}$$

**hergeleitet (Prosa)** — Eine wichtige Konsequenz ist unabhängig von t: Kein Nichtnullvektor $x\in K'$ kann zwei unabhängige homogene Linearformen $D_1,D_2$ als Annullatoren besitzen. Wähle einen formalen Vertreter $Q\in\mathcal M_2$ von x. Dann $D_iQ=\mathscr R A_i$ mit $A_i\in\mathcal P_1^3$ nach (29.4). Subtraktion der beiden weiteren Multiplikationen liefert $\mathscr R(D_2A_1-D_1A_2)=0$. Nach (29.7) folgt $D_2A_1=D_1A_2$. Wegen Teilerfremdheit $A_i=D_i c$ mit konstantem c; somit $Q=\mathscr R c$, $x=0$. Insbesondere ist $\Gamma|W_P$ injektiv für jede einzelne Y-Faser, auch wenn $H_K$ größer als J sein sollte: Ein Kernelement würde als K′-Vektor auf dieser Faser getragen sein und hätte die beiden unabhängigen Annullatoren $X_i-P_i X_0$. Dies ist eine echte Erweiterung von C17 §3.3, das dort $H_K=J$ voraussetzt. Keine Freiheit von *einem* Annullator auf K′ wird hier beansprucht.

### 2.5 Rohsyzygien und neue Konkurrenzschranke

**hergeleitet (Prosa)** — Bezeichne den konstanten Eingaberaum der Dimension elf mit $J^0$ und den konstanten Kern (29.2) mit $\mathcal S^0\subset (J^0)^3$. Für einen festen homogenen Punkt $P\in F_0^3\setminus\{0\}$ definiere

$$E_P^{\max}=\{\ell\in(J^0)^*: \sum_i P_i\ell(\xi_i)=0\ \forall (\xi_i)\in\mathcal S^0\}.$$

**hergeleitet (Prosa)** — Auf den neun H-Produkt-Eingabespalten müssen die Werte wegen der neun Koszul-Syzygien von der Form $P_i u_l$ sein: Für jedes l sind $P_i\ell(e_{lj})-P_j\ell(e_{li})=0$ für alle i,j, und mindestens ein $P_i$ ist nichtnull. Mit den zwei übrigen Eingabewerten $v_a$ sind die drei weiteren Bedingungen gerade $F(P)^t u^t=L(P)^t v$. Somit

$$d_P^{\max}:=\dim E_P^{\max}=5-\operatorname{rk}\mathscr R(P),\qquad d_P\le d_P^{\max}\quad(P\text{ eine Y-Faser}).\tag{29.8}$$

**hergeleitet (Prosa)** — Die letzte Ungleichung benutzt, dass J durch $JP_1=K'$ auf jeder Y-Faser den ganzen Block erzeugt: Alle a-Multiplikatoren sind auf dieser Faser skalar. Die Zeilen der lokalen J-Auswertung erfüllen das konstante Syzygiensystem am Punkt P. Ihre Rangzahl ist $d_P$.

**hergeleitet (Prosa)** — Für eine Ω-Stelle ω bezeichne $q_\omega,p_\omega$ die beiden rohen Eingabezeilen auf $J^0$. Die Θ-Zeile nach Skalierung mit $D_z$ ist auf $\mathcal S^0$ die konstante Funktionalzeile

$$\theta_\omega(\xi)=\sum_i B_i^\omega q_\omega\xi_i=\sum_i A_i^\omega p_\omega\xi_i.$$

**hergeleitet (Prosa)** — Die 12 Zeilen $\theta_\omega$ sind unabhängig, weil $Z=F^\Omega$ und T7 die Θ-Abbildung auf dem 12-dimensionalen Syzygienraum injektiv macht. Sei $P=sA^\omega+vB^\omega$ ein fester Punkt auf $L_\omega$ und $Q=s'A^\omega+v'B^\omega$ ein zweiter unabhängiger Punkt. Setze $\ell_\omega(P)=s q_\omega-v p_\omega$. Aus (29.2) folgt durch direkte Ausmultiplikation

$$\begin{aligned}
\sum_i P_i\ell_\omega(P)(\xi_i)&=0,\\
\sum_i Q_i\ell_\omega(P)(\xi_i)&=(sv'-vs')\theta_\omega(\xi).
\end{aligned}\tag{29.9}$$

**hergeleitet (Prosa)** — Also $\ell_\omega(P)\in E_P^{\max}$. Für alle Ω-Zeilen, deren Rohgerade P trifft, liegen die Θ-Zeilen im Bild von $E_P^{\max}\otimes(F_0^3/F_0P)$ auf $\mathcal S^0$, denn der Term mit Q proportional P verschwindet. Die volle Zeilenunabhängigkeit liefert die Konkurrenzschranke

$$\boxed{|\{\omega:P\in L_\omega\}|\le 2(5-\operatorname{rk}\mathscr R(P)).}\tag{29.10}$$

**hergeleitet (Prosa)** — Für eine Gruppe $I_L$ identischer Rohgeraden kann man P und Q fest wählen. Dann erhält man sogar $|I_L|\le\min_{P\in L}(5-\operatorname{rk}\mathscr R(P))$ (der generische Punkt der Geraden darf über einer konstanten Körpererweiterung genommen werden). An einem regulären Punkt von $\mathscr R$ mit Rang drei laufen also höchstens vier Ω-Stellen zusammen; eine reguläre Gerade hat höchstens zwei Stellen. An Rang-zwei-Punkten beträgt die Konkurrenzgrenze sechs, bei Rang eins acht, bei Rang null zehn. Diese Aussagen betreffen wirkliche Ω-Zeilen, nicht bloß eine Anzahl verschiedener Geraden. Sie benötigen weder vollständige Ausrichtung auf H noch gute Graphzeilen. Anders als C22/C23 benutzen sie die gesamte Syzygienmatrix; die zusätzliche H-Klassenrechnung kann daneben angewandt werden.

**hergeleitet (Prosa)** — Ferner sind $q_\omega,p_\omega$ als Eingabezeilen auf jeder Ω-Stelle unabhängig. Andernfalls wäre $\ell_\omega(P)=0$ für einen Punkt auf $L_\omega$, und (29.9) würde $\theta_\omega=0$ liefern. Dies schränkt die H-inaktiven Zeilen ($u_\omega=0$) ein: Bei solchen Zeilen verschwinden q,p auf allen neun H-Produktspalten. In (29.5) ist also der Zweiervektor der linearen G-Formen ein nichtdegenerierter binärer Vektor im Kern von $L^t|L_\omega$. Bei L-Rang eins global liegt dieser Vektor wegen (29.6) in einer festen eindimensionalen Linie, was der Unabhängigkeit von q,p widerspricht. Bei L-Rang zwei und $\deg g_L=0$ hat L auf jeder Geraden Rang zwei. Bei $\deg g_L=1$ ist nur die Faktorgerade $g_L=0$ als Rangabfallgerade möglich. Dort kann L nicht Rang null besitzen, weil sonst alle drei L-Spalten konstante Zweiervektoren mal g wären und daher konstant abhängig. Der primitive Kernvektor auf dieser Geraden hat Grad null oder eins. Grad null erlaubt keinen nichtdegenerierten linearen Zweiervektor. Bei Grad eins ist der Raum der linearen Lösungen genau eindimensional, so dass zwei H-inaktive Zeilen auf dieser Geraden proportionalen Θ-Zeilen entsprächen. Ergebnis:

$$\begin{array}{c|c}
\text{Typ L}&\text{Zahl H-aktiver Ω-Zeilen mindestens}\\\hline
\text{Rang 1}&12\\
\text{Rang 2, }\deg g_L=0&12\\
\text{Rang 2, }\deg g_L=1&11
\end{array}\tag{29.11}$$

**hergeleitet (Prosa)** — Damit werden die mindestens neun H-aktiven Zeilen aus C17 §7 verschärft. Auch jede H-inaktive Zeile im möglichen Ausnahmefall muss nichtnulligen J-Wert besitzen (die Unabhängigkeit q,p impliziert $q-zp\ne0$). Im vollständig guten Fall muss eine solche Zeile mindestens zwei Y-Faserpunkte tragen: Die drei Graphgleichungen für $a_i j\in K'$ würden bei nur einem Punkt P und einem j mit $j_\omega\ne0$ die Gleichheit $a^\omega=P$ erzwingen, entgegen FE. Für jede H-aktive Zeile bleibt die Drei-Punkte-Folgerung aus C17 (17.1),(17.3) gültig. Somit braucht $t=10$ mindestens 36 Y-Punkt–Ω-Zeilen-Inzidenzen in den Typen mit zwölf aktiven H-Zeilen, mindestens 35 im letzten Typ. Das ist eine notwendige Anzahl, noch kein Widerspruch zu (29.10) oder $\sum_P d_P=21$.

### 2.6 Der Zweiminerkern: exakte Sättigung in t=10

**hergeleitet (Prosa)** — Die folgende zusätzliche Rechnung nutzt die Quotientenblockstruktur ohne Ausnahmeblock. Setze

$$\mathcal T_V=\{f\in F^\Omega:\Delta_{01} f,\Delta_{02} f\in V\}.$$

**hergeleitet (Prosa)** — Die lineare Abbildung $V^2\to F^\Omega$, $(f_1,f_2)\mapsto \Delta_{01}f_1+\Delta_{02}f_2$ ist surjektiv. Tatsächlich bildet die rohe Paarabbildung $V^3$ auf beliebige $(u,v)$ ab. Dann $A_0v-B_0u=\Delta_{01}f_1+\Delta_{02}f_2$; der linke Ausdruck durchläuft ganz $F^\Omega$, weil $(A_0,B_0)$ an jeder Stelle nicht gemeinsam null ist. Da $(\Delta_{01},\Delta_{02})$ auf Ω ebenfalls nicht gemeinsam null ist, parametrisiert $f\mapsto(-\Delta_{02}f,\Delta_{01}f)$ den ganzen Kern dieser Abbildung. Also

$$\boxed{\dim\mathcal T_V=2t-12.}\tag{29.12}$$

**hergeleitet (Prosa)** — Für $j\in J$ und $t=10$ liegen $a_i j\in K'=K'_g$. Aus der Kommutativität der Y-Multiplikatoren folgt

$$\begin{aligned}
\Gamma(A_2^Y A_1^Y j_Y)&=a_2a_1j_\Omega+c_2\rho(a_1j),\\
\Gamma(A_1^Y A_2^Y j_Y)&=a_1a_2j_\Omega+c_1\rho(a_2j).
\end{aligned}$$

**hergeleitet (Prosa)** — Daher $\Delta_{02}\rho(a_1j)=\Delta_{01}\rho(a_2j)$. Es gibt einen eindeutigen $\tau(j)\in\mathcal T_V$ mit $\rho(a_i j)=\Delta_{0i}\tau(j)$. Kern dieser Abbildung auf J ist H, weil $H_K=J$. Also hat sie Rang $11-3=8$, exakt die Dimension aus (29.12):

$$\boxed{J/H\ \xrightarrow{\tau}\ \mathcal T_V\ \text{ist ein Isomorphismus bei }t=10.}\tag{29.13}$$

**hergeleitet (Prosa)** — Insbesondere ist die dritte-Minor-Bedingung $\Delta_{12}f\in V$ auf diesem Bild keine automatische Inklusion: Sie ist genau die zusätzliche Bedingung, die den Kern von der Dimension acht auf die Dimension sechs aus (16.8) verkleinert. Auf $\tau(J)$ hat die Abbildung $f\mapsto[\Delta_{12}f]$ modulo V daher Rang genau zwei. Es wäre ein Ausschluss, wenn die ganze dritte-Minor-Inklusion auf $\tau(J)$ hergeleitet werden könnte. Der gegenwärtige Kommutator liefert nur die beiden Minoren mit Index 0. Das ist ein neues, enges Rangziel für t=10, das nicht einfach (16.8) wiederholt.

**hergeleitet (Prosa)** — Zusatz zu (29.13): Für $h\in H$ liegt $a_i h\in J$. Symmetrie der Produkte ergibt $\Delta_{01}\tau(a_2h)=\Delta_{02}\tau(a_1h)$. Somit existiert ein eindeutiger $\chi(h)$ mit $\tau(a_i h)=\Delta_{0i}\chi(h)$. Die sechs Vektoren $\tau(a_1h_l),\tau(a_2h_l)$ sind unabhängig, weil die sechs H-Produktklassen modulo H unabhängig sind und (29.13) gilt. Also ist $\chi:H\to F^\Omega$ injektiv und es gelten die zusätzlichen Bedingungen $\Delta_{0i}\Delta_{0j}\chi(H)\subseteq V$ für i,j=1,2. Insbesondere müssen die beiden Dreierbilder $\Delta_{01}\chi(H)$, $\Delta_{02}\chi(H)$ direkte Summe in $\mathcal T_V$ bilden. Die zweidimensionale Restbreite ist genau für die beiden Ergänzungsklassen verfügbar. Keine Inklusion mit $\Delta_{12}$ folgt aus dieser Symmetrie allein.

### 2.7 Graph-, Spektral- und Kapazitätsfilter in t=10

**hergeleitet (Prosa)** — Die konstanten Rohgraphen und Faserquadriken aus C17 §5.1/C22 §1.4 lassen sich mit elf statt zehn Eingabespalten übernehmen. Schreibe $K'=D_z^{-1}C^{out}$ für den konstanten Roh-Ausgabekern, $W^0=C^{out}|Y$, $\Gamma^0$ für seinen Graphen. Für jeden Y-Block P der Dimension $d_P$ sei $G_P$ eine konstante $2d_P\times d_P$-Basismatrix; $D_A,D_B$ sind die Diagonalen der Rohzeilen $A_0,B_0$ auf dem Block. Aus (29.1) folgt

$$\det[D_A G_P,D_B G_P]\ne0,\qquad \dim\ker[D_B^2G_P,-D_AD_BG_P,D_A^2G_P]=d_P.\tag{29.14}$$

**hergeleitet (Prosa)** — Für die zweite Aussage ist die Matrix der linearen Auswertung $[-D_B G_P,D_A G_P]$ invertierbar. Multiplikation der linearen Vektorformen mit einer gemeinsamen Linearform, die an keiner der endlich vielen Auswertungsstellen null ist, zeigt Rang $2d_P$ für die quadratische Matrix. Die Auswertung ihrer Kernquadriken bei $(1,z)$ ist bijektiv: Ein Kernelement der Auswertung wäre komponentenweise durch $v-zs$ teilbar, danach bliebe eine lineare Vektorform im Kern der invertierbaren linearen Matrix. Mit den lokalen Koeffizientenmatrizen $C_{i,P}$ der rohen J-Quadriken $X_P(s,v)=C_{0,P}s^2+C_{1,P}sv+C_{2,P}v^2$ erhält man die C22-Gleichungen, nun mit zwei Ergänzungen: Auf den H-Produktspalten $X_P(e_{li})=P_i X_P(e_{l0})$, und für jede Spalte i von (29.3) gilt $\sum_a L_{ai}(P)X_P(e_a^*)=\sum_l F_{li}(P)X_P(e_{l0})$. Der lokale Koeffizientenrang ist $d_P$.

**hergeleitet (Prosa)** — Für alle elf J-Eingabespalten gelten die folgenden drei konstanten Graphgleichungen mit den rohen Ω-Zeilen $q_\omega,p_\omega$ und der ω-Zeile $m_{\omega P}$ von $\Gamma^0_P$:

$$\begin{aligned}
\sum_P P_i m_{\omega P} C_{0,P}&=A_i^\omega q_\omega,\\
\sum_P P_i m_{\omega P} C_{1,P}&=B_i^\omega q_\omega-A_i^\omega p_\omega,\\
\sum_P P_i m_{\omega P} C_{2,P}&=-B_i^\omega p_\omega\quad(i=0,1,2).
\end{aligned}\tag{29.15}$$

**hergeleitet (Prosa)** — Der Grund ist der Koeffizientenvergleich im rohen Lift von $a_i q_z\xi$. Das ist die vollständige Zwischenmatrix C22 (22.12) mit neuer Spaltenzahl, nicht nur der erste Moment auf H. Für t=10 ist zusätzlich $m_{\omega P}=0$, wenn $n_\omega(P)\ne0$. Die Koeffizientenform der Graphabbildung $\rho$ lautet auf dem guten Rohraum $G^0$ wie C17 (17.8)

$$\rho(D_z^{-1}w)=(R_0+zR_1)w,\quad (R_0w)_\omega=\frac{A_0^\omega\Gamma^0(A_i^Y w)_\omega-A_i^\omega\Gamma^0(w)_\omega}{\Delta_{0i}^\omega},$$

**hergeleitet (Prosa)** — und entsprechend $R_1$ mit B statt A im Zähler (wähle pro Zeile ein nichtnulliges $\Delta_{0i}$). Auf guten Blöcken gilt $P=\theta_{\omega P}B^\omega-\eta_{\omega P}A^\omega$, $B_0\theta-A_0\eta=1$, $R_0|_{P,\omega}=\theta m_{\omega P}$, $R_1|_{P,\omega}=\eta m_{\omega P}$, sowie $\Gamma^0=B_0R_0-A_0R_1$ auf $G^0$. Bei t=10 ist $G^0=W^0$ und $R_0,R_1$ bilden ganz $W^0$ nach V ab.

**hergeleitet (Prosa)** — Staple die drei lokalen Koeffizientenmatrizen zu $C_i$. Der rohe Raum $C_J=\operatorname{im}[C_0,C_1,C_2]$ ist konstant und entspricht am generischen z der Spanne von $J,\kappa(J),b_0\pi(J)$ (Dreieckswechsel: $X(z)$, $-X'(z)$, $-C_2$). Es gilt $C_J\subseteq G^0$, $\rho(C_J)=V$. Bei t=10 zwingt $H_K=J$ die Dimension 21, also $C_J=W^0$. Koeffizientenvergleich liefert den ganzen Block, mit q,p hier auf Ω:

$$\begin{array}{c|ccc}
 &C_0&C_1&C_2\\\hline
R_0&0&q&-p_\beta\\
R_1&-q&p_\beta&0
\end{array}\tag{29.16}$$

**hergeleitet (Prosa)** — Zum Nachvollziehen: $R(z)X(z)=0$, $R(z)X'(z)=q-zp_\beta$, $R(z)C_2=-p_\beta$ aus C16 §3; die Koeffizienten liefern genau (29.16). Daraus folgt bei t=10 die Rangformel $r_\Gamma=\operatorname{rk}[A_0q,B_0q-A_0p_\beta,-B_0p_\beta]|\Omega$ (C18 (18.13) mit neuer Dimension). Die formale Paarmatrix auf V hat Rang 24, Kernrang sechs. Jeder dünne Block, d.h. ein vollständig guter Block mit genau $d_P$ aktiven Ω-Zeilen, hat wegen der neuen Injektivität von $\Gamma_P$ das ganze Koordinatenbild auf seinem Träger. Die nichtnulligen Faktoren $\theta+z\eta$ der ρ-Abbildung zeigen $F^{I_P}\subseteq V$. Die Vereinigung $I_*$ solcher Träger liefert unabhängige Koordinatenparameter im Kern der Paarabbildung, also $|I_*|\le6$. Nicht jede Ω-Zeile kann auf einem dünnen Block liegen. In der Tat ist jede Graphzeile nichtnull: Wäre ganz $K'$ an ω null, gäben die Brent-Gruppen $\pi(j)=b_0j$, $b_i\pi(j)=0$, $a_i\pi(j)-b_i j=0$ dort für alle j. Da b an einer Rang-zwei-Stelle nichtnull ist, folgten $\pi(j)=j=0$ dort, entgegen $Z=F^\Omega$. Insbesondere entfällt die vollständig dünne Blocklage bei t=10.

**hergeleitet (Prosa)** — Die Operatoren $T,S_0$ aus C16 §2.1 kommutieren mit den Y-Multiplikatoren. T ist wie in C18 (18.10) am generischen z invertierbar, unabhängig von der Blockgröße: Die Bedingung $Tw=0$ entspricht $\beta^2w\in W_P$. In rohen Koordinaten ist die betreffende Testmatrix $[(D_A+zD_B)^2G_P,D_B^2G_P]$. Nach Abzug von $z^2$-mal der zweiten Spaltenfamilie lautet der erste Teil $(D_A^2+2zD_AD_B)G_P$. Wenn $D_B$ invertierbar ist, ist der höchste Koeffizient der Determinante $2^{d_P}\det(D_B)\det[D_A G_P,D_B G_P]\ne0$. Bei q Nullstellen von $D_B$ hat $G_P$ auf diesen Zeilen Rang q (aus (29.14)); wähle q Basisspalten mit invertierbarem Minor dort, die übrigen verschwinden auf diesen Zeilen. Entwicklung entlang dieser Zeilen reduziert auf den nichtnulligen $D_B$-Block, und der höchste Koeffizient vom Grad $d_P-q$ ist ein Nichtnullfaktor mal den zugehörigen Minor aus (29.14). Das wiederholt die Determinantenrechnung für die neue Blockgröße. Somit $\operatorname{im}\Gamma T=\operatorname{im}\Gamma$, $W_P\cap\ker(\Gamma T)=0$. Weil $HP_2|Y$ Kodimension drei in W hat, gilt für die C18-Mischmatrix der H-Quadriken jetzt $r_\Gamma-3\le\operatorname{rk}(M_1+2zM_2)\le r_\Gamma$ statt der alten Kodimension eins. [C16 (16.5); C18 B1–B2.]

### 2.8 Ein bedingter Ausschluss in t=10 und seine genaue Grenze

**hergeleitet (Prosa)** — Im Rang-eins-Typ (29.6) sind alle zwölf Ω-Zeilen H-aktiv. Jede projektive H-Klasse $[u_\omega]$ kommt auf höchstens drei Ω-Zeilen vor, und ihre Rohgeraden sind verschieden. Zur Rechnung: Auf einer festen Geraden ist $G_{1,\omega}$ aus $X_iG_1=F_{i,u}$ eindeutig; $j_2^*$ taucht in keiner Syzygie auf. Zwei Zeilen gleicher Geraden und gleicher H-Klasse hätten daher proportionale Θ-Zeilen, wie aus (29.9) direkt ersichtlich ist. Ist für die Klasse u mindestens eine Kubik $X_iF_{j,u}-X_jF_{i,u}$ nichtnull, muss jede zugehörige Gerade diese Kubik teilen, also höchstens drei Geraden. Sind alle diese Kubiken null, ergibt Teilerfremdheit $F_{i,u}=X_iG_u$ mit einer globalen Linearform $G_u$. Für diese Klasse wird die Eingabeauswertung in (29.9) auf allen in Syzygien vorkommenden Spalten durch dieselbe lineare Funktion des Geradenpunktes beschrieben: auf H-Produkten durch $P_i u_l$, auf $j_1^*$ durch $G_u(P)$. Die Θ-Zeilen sind dann Bilder der alternierenden Bilinearformen in den beiden Rohspalten; ihr Rang ist höchstens $\dim\bigwedge^2 F_0^3=3$. Damit gilt die Klassenschranke auch in diesem Nullkubikfall.

**hergeleitet (Prosa)** — Für den Rang-zwei-Typ mit $\deg g_L=1$ besitzt die H-wertige Kubik $FM$ die analoge Klassenschranke drei auf den regulären Rohgeraden, sofern sie H-Koeffizientenrang drei hat: Dann ist jede Nichtnullauswertung durch u eine nichtnullige Kubik; auf regulären Geraden ist die Paarlösung in (29.5) eindeutig. Die Faktorgerade $g_L=0$ kann zusätzliche Freiheit haben, so dass die Schranke nicht pauschal für ihre Zeilen gilt. Bei $\deg g_L=0$ ist die relevante Relation quartisch, nicht kubisch: In einer Klasse mit nichtnulligem $u FM$ sind bis zu vier Geraden möglich. Die alte Doppelzählung mit höchstens drei je Klasse kann dort nicht einfach benutzt werden.

**hergeleitet (Prosa)** — Nenne eine H-aktive Zeile auf einem H-aktiven Block P ausgerichtet, wenn ihr lokaler roher H-Wert $m_{\omega P}X_{H,P}(s,v)$ ein binäres skalares Quadrikvielfaches von $u_\omega$ ist (C23 (23.5)). Nehme für diesen Absatz vollständige Ausrichtung an. Bei ausschließlich eindimensionalen Blöcken kann ein Punkt höchstens eine H-Klasse bedienen. Allgemeiner gilt die Kapazität höchstens $d_P$, wenn alle H-aktiven Blöcke H-erzeugt sind und alle belegten gemeinsamen Linkseigenräume von $T_P,S_{0,P}$ eindimensional sind. Denn die Rohfassungen von $T(j_Y)=-\kappa(j)_Y$ und $S_0(j_Y)=(b_0\pi(j))_Y$ liefern lokal $T X_H(1,z)=C_{1,H}+2z C_{2,H}$ und $S_0 X_H(1,z)=-C_{2,H}$ in der Basis $D_z^{-1}G_P$ (C23 (23.4)). Aus der Ausrichtung $mX_H=f(s,v)u_\omega$ folgt daher auf der ganzen H-erzeugten Faser $mT_P=f'(1,z)m/f(1,z)$ und $mS_{0,P}=-[v^2]f\,m/f(1,z)$. Ein eindimensionaler gemeinsamer Linkseigenraum gibt nur eine H-Klasse; verschiedene Paare haben unabhängige Eigenräume. Damit stehen insgesamt höchstens $\sum d_P=21$ Klassen-Punkt-Inzidenzen zur Verfügung (vgl. C23 §§1.2–1.3). Bei mehrfachen Spektralräumen ist diese Kapazität nicht gegeben; C23 §1.5 enthält gerade ein lokales Gegenmodell zur pauschalen Schranke $d_P$.

**hergeleitet (Prosa)** — Im Rang-eins-Typ braucht jede der zwölf guten Ω-Zeilen nach (17.3) mindestens drei H-aktive ausgerichtete Punkte. Für eine Klasse mit k Zeilen ($1\le k\le3$) sind deren Geraden verschieden; die Punktmengen schneiden sich paarweise in höchstens einem Punkt. Somit hat die Klasse mindestens $3k-\binom{k}{2}\ge2k$ verschiedene Punkte. Summation über alle Klassen ergibt mindestens 24 Klassen-Punkt-Inzidenzen, im Widerspruch zu 21 unter der genannten Kapazitätsvoraussetzung. **Bedingter Ausschluss für t=10, L-Rang eins:** vollständig ausgerichtet und alle Blöcke eindimensional, oder vollständig ausgerichtet und alle H-aktiven Blöcke H-erzeugt mit einfachen gemeinsamen Eigenräumen. Im Rang-zwei-Kubiktyp mit H-Koeffizientenrang drei gilt derselbe bedingte Ausschluss bei derselben Blockkapazitätsvoraussetzung bereits, wenn mindestens elf Ω-Zeilen auf regulären Geraden liegen und diese vollständig ausgerichtet sind; sie brauchen mindestens 22 Klassen-Punkt-Inzidenzen. Dieser zweite Ausschluss verlangt ausdrücklich die Zusatzbedingung über die Anzahl regulärer Zeilen. Die allgemeine Paarmatrix (29.5) liefert diese Zusatzbedingungen nicht.

**offen** — Für t=10 ohne die genannten Zusatzvoraussetzungen liegt kein Ausschluss vor. Der neue kleine Ranghebel (29.13) wäre eine Kopplung, die $\Delta_{12}\tau(J)\subseteq V$ (oder schon Rang höchstens eins modulo V) erzwingt. Im L-Rang-eins-Typ wäre alternativ eine aus den drei gemischten Relationen hergeleitete allgemeine Ausrichtungs-/Klassenkapazität hilfreich. Im Rang-zwei-Quartikkern-Typ fehlt sogar die entsprechende globale Drei-Geraden-Klassenschranke. Die zulässigen höheren Faserdimensionen und mehrfachen Spektralpaare werden nicht künstlich durch eine Eindimensionalitätsannahme ersetzt.

## 3. Danach t=9: gemeinsamer Richtungsabschluss und Sättigungsrechnung

### 3.1 Exakte obere Grenze für den Abschlussraum H_K

**hergeleitet (Prosa)** — Die Präsentation (29.3)–(29.7) ist unabhängig vom Haushalt t. Sie erlaubt nun eine Kontrolle des bisher bei kleineren t fehlenden Abschlusses $H_K=H_{K'}$. Schreibe $h_K=\dim H_K$, und einen Querstrich für Reduktion formal modulo $X_0$ (binäre Formen in $X_1,X_2$). Es gilt die genaue Beschreibung

$$H_K/J\simeq \{A\in F[X_1,X_2]_2^3:\overline{\mathscr R}A=0\}.\tag{29.17}$$

**hergeleitet (Prosa)** — Vollständige Rechnung: Sei $x\in H_K$. Wähle $Q,Q_1,Q_2\in\mathcal M_2$ als formale Vertreter von $x,a_1x,a_2x$. Nach (29.4) existieren eindeutige $A_i\in\mathcal P_1^3$ mit

$$X_i Q-X_0 Q_i=\mathscr R A_i\quad(i=1,2).$$

**hergeleitet (Prosa)** — Reduktion modulo $X_0$ ergibt $X_i\bar Q=\overline{\mathscr R}\bar A_i$. Damit liegt $K_x=X_2\bar A_1-X_1\bar A_2$ im quadratischen Kern von $\overline{\mathscr R}$. Ändert man die formalen Vertreter um $\mathscr R c,\mathscr R c_i$ mit konstanten c, c_i, so ändern sich die $A_i$ um $X_i c-X_0c_i$; der Ausdruck $K_x$ bleibt unverändert. Für $x\in J$ kann man $Q=X_0 Q^{(1)}$, $Q_i=X_i Q^{(1)}$ wählen, $Q^{(1)}\in\mathcal M_1$; dann ist $K_x=0$. Umgekehrt folgt aus $K_x=0$ wegen Teilerfremdheit $\bar A_i=X_i c$ mit konstantem c, also $\bar Q=\overline{\mathscr R}c$. Die Differenz $Q-\mathscr R c$ ist komponentenweise durch $X_0$ teilbar und der Quotient liegt in $\mathcal M_1$. Also $x\in J$. Damit ist der Abbildungskern genau J.

**hergeleitet (Prosa)** — Zur Surjektivität sei $K$ ein beliebiger quadratischer Kernvektor von $\overline{\mathscr R}$. Schreibe komponentenweise $K=X_2 A_1^b-X_1 A_2^b$ mit binären linearen $A_i^b$. Aus $\overline{\mathscr R}K=0$ folgt $X_2\overline{\mathscr R}A_1^b=X_1\overline{\mathscr R}A_2^b$. Wegen Teilerfremdheit existiert ein gemeinsamer binärer formaler Vertreter $Q^b=\overline{\mathscr R}A_1^b/X_1=\overline{\mathscr R}A_2^b/X_2$ (H-Komponenten quadratisch, G-Komponenten linear). Hebe ihn und die beiden $A_i^b$ zu Q und $A_i$ an. Dann liegen $Q_i=(X_iQ-\mathscr R A_i)/X_0$ in $\mathcal M_2$. Ihre Auswertungen sind $a_i x$ für $x=\operatorname{ev}Q$. Somit $x\in H_K$, $K_x=K$. Das ergibt (29.17) einschließlich beider Richtungen.

**hergeleitet (Prosa)** — Es gibt keine lineare Kernsyzygie von $\overline{\mathscr R}$: Eine solche binäre Spalte A würde $\mathscr R A=X_0 Q$ mit $Q\in\mathcal M_2$ liefern. Wegen $X_0(a)=1$ hätte Q Nullauswertung, also $Q=\mathscr R c$ für einen konstanten c. Nach (29.4) wäre $A=X_0 c$, damit $\bar A=0$. Konstante Kernsyzygien sind ebenso ausgeschlossen, denn sie würden durch Multiplikation mit $X_1$ eine lineare liefern. Rang null oder eins von $\overline{\mathscr R}$ über dem binären Quotientenkörper ist deshalb unmöglich: Bei Rang eins genügt eine nichtnullige Zeile (Grad höchstens zwei); die sechs Koeffizienten eines Vektors aus drei binären Linearformen bilden eine Abbildung in homogene binäre Formen eines festen Grades höchstens drei (Dimension höchstens vier). Ein nichtnulliger linearer Kern dieser einen Zeile wäre wegen Rang eins ein Kern aller Zeilen. Bei Rang zwei ist der Polynomkern frei vom Rang eins mit einem primitiven homogenen Erzeuger (Minorenvektor geteilt durch seinen gemeinsamen Teiler), dessen Grad mindestens zwei sein muss. Sein quadratisches Stück hat höchstens Dimension eins. Bei Rang drei ist der Kern null. Somit

$$\boxed{11\le h_K\le12.}\tag{29.18}$$

**hergeleitet (Prosa)** — Genauer: $h_K=12$ gilt genau dann, wenn $\overline{\mathscr R}$ Rang zwei und einen primitiven Kernvektor vom Grad zwei hat. Das ist eine explizite binäre Matrixbedingung. Die generische Rangdrei-Aussage (29.7) für die volle dreivariate Matrix darf nicht mit Rang drei modulo $X_0$ verwechselt werden. Der neue Beweis braucht keine pauschale Gleichheit $H_K=J$ aus C17 §2.3. Insbesondere wird auch bei $t=8$ der bisher nach C16 §6 rechnerisch mögliche Abschlussraum der Dimension 13 ausgeschlossen. Die Injektivität der Fasergraphen folgt bereits aus (29.7), nicht erst aus (29.18).

### 3.2 Zweiminer-Sättigung bei beliebigem t

**hergeleitet (Prosa)** — Für die kleinen Haushalte sei $K_V=\{x\in K'_g:\rho(x)\in V\}$, ein Zwischenraum mit $J\subseteq H_K\subseteq K_V\subseteq K'_g\subseteq K'$. Setze $q_*=21-h_K-t=\operatorname{codim}_{K'}K_V$, sowie

$$J_V=\{j\in J:a_i j\in K_V\ (i=1,2)\},\qquad J_H=\{j\in J:a_i j\in H_K\ (i=1,2)\}.$$

**hergeleitet (Prosa)** — (16.6) liefert $q_*\ge0$. Aus dem gemeinsamen Abschluss folgen zunächst die beiden Ungleichungen

$$\dim J_V\ge11-2q_*,\qquad \dim J_H\le3+2(h_K-11).\tag{29.19}$$

**hergeleitet (Prosa)** — Die erste ist der Kernschranke der Paarabbildung $J\to(K'/K_V)^2$ entnommen. Die zweite folgt durch Abbildung von $J_H$ nach $(H_K/J)^2$, mit Kern genau H. Da $J_H\subseteq J_V$, kann für jedes j in $J_V$ die Rechnung aus §2.6 auf $a_1j,a_2j$ angewandt werden: Beide sind gut, ihre ρ-Werte liegen in V, und die auf Y kommutierenden beiden Graphmultiplikationen geben $\Delta_{02}\rho(a_1j)=\Delta_{01}\rho(a_2j)$. Es existiert also die lineare Abbildung $\tau:J_V\to\mathcal T_V$, $\rho(a_i j)=\Delta_{0i}\tau(j)$, mit Kern $J_H$. Ihre Ranguntergrenze aus (29.19) lautet

$$\begin{aligned}
\operatorname{rk}\tau&=\dim J_V-\dim J_H\\
&\ge 11-2(21-h_K-t)-[3+2(h_K-11)]\\
&=2t-12.
\end{aligned}$$

**hergeleitet (Prosa)** — Das ist genau die Obergrenze (29.12). Somit sind beide Ungleichungen in (29.19) Gleichheiten und es gilt die gemeinsame Sättigung

$$\boxed{\begin{aligned}
\dim J_V&=11-2q_*,&\dim J_H&=3+2(h_K-11),\\
J_V/J_H&\simeq \mathcal T_V,&\operatorname{rk}\tau&=2t-12,\\
J/J_V&\simeq(K'/K_V)^2,&J_H/H&\simeq(H_K/J)^2.
\end{aligned}}\tag{29.20}$$

**hergeleitet (Prosa)** — Die beiden letzten Isomorphismen sind die natürlichen Paarabbildungen $j\mapsto(a_1j,a_2j)$ modulo dem jeweiligen Zwischenraum; ihre Surjektivität folgt aus der Dimensionsgleichheit. Dies ist ein durchgängiger Quotientenabschluss für sämtliche t, nicht bloß eine Schranke für den Rang eines Einzelblocks. Die folgende Tabelle schreibt die Zahlen vollständig aus:

| Marke | t | $h_K$ | $q_*$ | $\dim J_V$ | $\dim J_H$ | $\operatorname{rk}\tau$ |
|---|---:|---:|---:|---:|---:|---:|
| **hergeleitet (Prosa)** | 10 | 11 | 0 | 11 | 3 | 8 |
| **hergeleitet (Prosa)** | 9 | 11 | 1 | 9 | 3 | 6 |
| **hergeleitet (Prosa)** | 9 | 12 | 0 | 11 | 5 | 6 |
| **hergeleitet (Prosa)** | 8 | 11 | 2 | 7 | 3 | 4 |
| **hergeleitet (Prosa)** | 8 | 12 | 1 | 9 | 5 | 4 |

**hergeleitet (Prosa)** — Auf $\tau(J_V)$ hat $f\mapsto\Delta_{12}f\bmod V$ in allen Fällen Rang $\dim\mathcal T_V-(3t-24)=12-t$. Das sind 2,3,4. Schon eine um eins kleinere Rangzahl dieser Abbildung würde dem jeweiligen Haushalt widersprechen. Insbesondere ist nicht etwa $\tau(J_V)$ als Teil des ganzen Minorenkerns bekannt. Die beiden ersten Minoren entstehen aus der Graphkommutation, während die dritte Bedingung tatsächlich eine zusätzliche Rangobstruktion ist. In t=9 wäre Rang höchstens zwei, in t=8 Rang höchstens drei jeweils ein hinreichendes neues Ausschlussziel. Dies präzisiert die fehlende Aussage auch ohne vollständiges (V1).

**hergeleitet (Prosa)** — Bei $h_K=12$ ist außerdem der neue Abschluss auf J vollständig aufgespannt: Für jeden $x\in H_K\setminus J$ existieren $j_1,j_2\in J_H$ mit $(a_1j_1,a_2j_1)\equiv(x,0)\pmod J$ und $(a_1j_2,a_2j_2)\equiv(0,x)\pmod J$. Die zwei Klassen der j_i bilden mit H den Raum $J_H$ der Dimension fünf. Insbesondere gehören $a_2 j_1,a_1 j_2,a_1j_1-a_2j_2$ zu J. Diese drei tatsächlichen Richtungsrelationen müssen in (29.2) und (29.3) passen. Sie sind zusätzliche Kettenbedingungen, kein Beleg dafür, dass der eine neue H_K-Vektor in J liegt.

### 3.3 Konsequenz für die kleinen guten bzw. nichtguten Räume

**hergeleitet (Prosa)** — Verwende die konstante Rohdarstellung $W^0$, $G^0$ und $C_J$ aus §2.7. Auf dem guten Raum ist $R(z)=R_0+zR_1$ und die Tabelle (29.16) gilt auf $C_J$ für jeden t. Es gilt $C_J\subseteq G^0$, und nach Rückskalierung $C_J\subseteq K_V$ (ρ-Bild genau V). Setze $\epsilon_C=\dim(C_J\cap D_z H_K)-11$ am generischen z. Dann

$$\dim C_J=11+t+\epsilon_C,\qquad 0\le\epsilon_C\le h_K-11.\tag{29.21}$$

**hergeleitet (Prosa)** — Bei $h_K=11$ folgt $D_z K_V|Y=C_J$, insbesondere ein konstanter Rohraum (die Y-Identifikation wird im Folgenden still mitgeführt). Bei $h_K=12$ kann $C_J$ entweder der ganze entsprechende Raum oder eine Hyperebene darin sein. Es wäre nicht zulässig, in allen kleinen Haushalten (17.9) mit $\dim C_J=11+t$ oder $G^0=C_J$ ohne diese Unterscheidung einzusetzen.

**hergeleitet (Prosa)** — Definiere $b_g=21-\dim K'_g$ und $c_V=\operatorname{rk}\rho-t$. Dann ist $b_g+c_V=q_*$, und die genaue Rangliste für t=9 lautet:

| Marke | t | $h_K$ | $b_g$ | $c_V$ | $\dim K'_g$ | $\operatorname{rk}\rho$ | $\dim C_J$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| **hergeleitet (Prosa)** | 9 | 11 | 0 | 1 | 21 | 10 | 20 |
| **hergeleitet (Prosa)** | 9 | 11 | 1 | 0 | 20 | 9 | 20 |
| **hergeleitet (Prosa)** | 9 | 12 | 0 | 0 | 21 | 9 | 20 oder 21 |

**hergeleitet (Prosa)** — Im ersten Haushalt hat $R_i$ modulo V auf $W^0$ exakt die gemeinsame Form $R_imod V=u_i\phi$ mit konstantem Funktional φ, $\ker\phi=C_J$, $u_0,u_1$ nicht beide null. Denn $R_i(C_J)\subseteq V$ nach dem Koeffizientenvergleich; der Rohraumquotient hat Dimension eins. Das ist die Analogie von C17 (17.10) mit neuer Dimension. Im zweiten Haushalt ist $G^0=C_J$ eine konstante Hyperebene. Der Fehler der Geradenbedingung ist die konstante Rang-eins-Matrix

$$\mathcal N(w)_\omega=\Gamma^0(n_\omega(A^Y)w)_\omega=u_\omega\phi(w),$$

**hergeleitet (Prosa)** — somit auf jedem Faserblock $n_\omega(P)m_{\omega P}=u_\omega\phi_P$. Bei $u_\omega\ne0$ liegt der gemeinsame Off-Line-Träger $P_\phi=\{P:\phi_P\ne0\}$ vollständig außerhalb $L_\omega$ und $m_{\omega P}=u_\omega\phi_P/n_\omega(P)$ auf ihm. Dies ist exakt die Rang-eins-Form C17 (17.11), diesmal bei t=9. Im dritten Haushalt sind alle Zeilen gut und $\operatorname{im}\rho=V$, aber die neue gemeinsame Abschlussdimension ist zwölf; (29.17) und die fünf-dimensionale Kettenlage aus (29.20) müssen gleichzeitig erfüllt sein.

**hergeleitet (Prosa)** — Ein zusätzlicher gemeinsamer Filter für die beiden ersten Haushalte folgt aus der neuen Sättigung, nicht aus der Anzahl der Ergänzungen. Allgemein kann kein Nichtnullfunktional $\phi$ auf W, welches $K_V|Y$ annihiliert, einen kollinearen Faserträger besitzen. Denn wäre er auf einer affinen Geraden $L_\phi$ getragen, so wäre $\phi L_\phi(A^Y)=0$ auf W. Wegen $\phi(J|Y)=0$ ergäbe sich eine nichttriviale lineare Abhängigkeit von $\phi A_1^Y|J_Y$ und $\phi A_2^Y|J_Y$. Das ist wegen der Surjektivität $J/J_V\simeq(K'/K_V)^2$ in (29.20) unmöglich. Die Rohskalierung ändert diesen Träger nicht. Folglich

$$\boxed{P_\phi\text{ enthält mindestens drei nichtkollineare Punkte.}}\tag{29.22}$$

**hergeleitet (Prosa)** — Bei genau drei nichtkollinearen Punkten muss zusätzlich $\phi_P$ jeweils das ganze lokale H-Bild annihilieren. Denn $h,a_1h,a_2h\in J$ liefern für jedes h die drei Gleichungen $\sum_P P_i\phi_P(h_P)=0$; die $3\times3$-Matrix der drei homogenen Punktspalten ist invertierbar. Ein Punkt in $P_\phi$ kann daher nicht H-erzeugt sein. In der neuen gemischten Präsentation ist dies nur an Stellen mit $\operatorname{rk}L(P)\le1$ möglich (bei Rang zwei sind beide Ergänzungswerte durch H bestimmt). Ist der Träger vollständig H-erzeugt, muss jedes solche Nichtnullfunktional mindestens vier Punkte und einen nichtkollinearen Träger besitzen. Insbesondere ist die kollineare Dreipunkt-Alternative der älteren Rang-eins-Zählungen jetzt nicht mehr zulässig. Eine solche Ausnahme von vier Punkten oder drei nichtkollinearen Rangabfallpunkten ist dagegen noch nicht ausgeschlossen.

**hergeleitet (Prosa)** — Der dünne Faserfilter und der Gruppenfilter gelten ebenfalls in den kleineren Haushalten. Für eine Rohgeradengruppe $I_L$ gilt $V|I_L=F^{I_L}$ durch die surjektive Paarabbildung (auf dieser Gruppe sind nur zwei unabhängige Rohkomponenten nötig, siehe C17 §4.2). Jedes $f\in V\cap F^{I_L}$ liefert einen unabhängigen Kernelparameter für die Paarabbildung, indem man mit der festen Normalen der Gruppe multipliziert. Daher $\sum_L\dim(V\cap F^{I_L})\le3t-24$, insbesondere $|I_L|\le2t-12$ durch $\dim(V\cap F^{I_L})\ge |I_L|-(12-t)$. Diese Schranke gilt zusätzlich zu (29.10).

**hergeleitet (Prosa)** — Für vollständig gute Blöcke mit genau $d_P$ aktiven Ω-Zeilen gilt $F^{I_P}\subseteq\operatorname{im}\rho$ wie in §2.7. Die Vereinigung $I_*$ ihrer Träger erfüllt $\dim(V\cap F^{I_*})\ge|I_*|-c_V$. Auf $F^{I_*}$ kosten die drei Bedingungen $n_i f\in V$ höchstens je $c_V$ Dimensionen, da alle drei Produkte auf $I_*$ getragen sind. Also

$$|I_*|\le3t-24+3c_V.\tag{29.23}$$

**hergeleitet (Prosa)** — Für t=9 lauten die Grenzen der drei Tabellenzeilen 6,3,3. Dies verwendet die vollständige Injektivität der Graphen auf den einzelnen Fasern aus (29.7). Die früher nicht gesicherte Injektivität bei größerem $H_K$ ist damit kein Hindernis. Beim nicht vollständig guten Haushalt darf dieser Filter nur für tatsächlich vollständig gute Blöcke verwendet werden; die gemeinsamen Off-Line-Bedingungen bleiben zusätzlich bestehen.

**offen** — Alle drei t=9-Haushalte der Tabelle bleiben allgemein offen. In der Rang-eins-Quotientenlage bzw. der Rang-eins-Off-Line-Lage fehlt ein Widerspruch zur gemeinsamen nichtkollinearen Trägerbedingung (29.22) und zu den konstanten Graphgleichungen (29.15)–(29.16). In der Abschlusslage $h_K=12$ fehlt ein Widerspruch zwischen dem binären Kern (29.17), dem zweidimensionalen zusätzlichen Richtungsbild $J_H/H$ aus (29.20) und der vollen Θ-Matrix. Für jeden Haushalt wäre auch die oben bezeichnete kleinere Drittminor-Rangzahl ein hinreichender Ausschluss. Aus keiner dieser Formeln folgt bislang ein allgemeiner Ausschluss.

## 4. Danach t=8: exakte Resthaushalte und Filter

**hergeleitet (Prosa)** — Bei t=8 bleibt nach (29.18) nur $h_K=11$ oder12, und die fünf Ranghaushalte sind genau die nichtnegativen Verteilungen von $b_g+c_V=21-h_K-8$. Der ganze Paarabbildungskern ist null. Die vollständige Liste lautet:

| Marke | t | $h_K$ | $b_g$ | $c_V$ | $\dim K'_g$ | $\operatorname{rk}\rho$ | $\dim C_J$ | $|I_*|$ höchstens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **hergeleitet (Prosa)** | 8 | 11 | 0 | 2 | 21 | 10 | 19 | 6 |
| **hergeleitet (Prosa)** | 8 | 11 | 1 | 1 | 20 | 9 | 19 | 3 |
| **hergeleitet (Prosa)** | 8 | 11 | 2 | 0 | 19 | 8 | 19 | 0 |
| **hergeleitet (Prosa)** | 8 | 12 | 0 | 1 | 21 | 9 | 19 oder 20 | 3 |
| **hergeleitet (Prosa)** | 8 | 12 | 1 | 0 | 20 | 8 | 19 oder 20 | 0 |

**hergeleitet (Prosa)** — Insbesondere entfällt die früher nach den reinen Dimensionen zulässige Alternative $h_K=13$, $K'_g=K'$, $\operatorname{im}\rho=V$. Die neuen Zeilen mit $c_V=0$ verbieten vollständig gute dünne Blöcke: Jeder solche Block benötigt strikt mehr als $d_P$ aktive Ω-Zeilen. Weil der Paarabbildungskern null ist, gilt zusätzlich $V\cap F^{I_L}=0$ für jede einzelne Geradengruppe und daher $|I_L|\le4$. Dies gilt sogar ohne (V1). Die untere Ranggrenze t≥8 ist hier gesättigt; sie darf nicht ein zweites Mal als strenge Ungleichung verwendet werden.

**hergeleitet (Prosa)** — Die konstanten Off-Line-Formen für $b_g=1,2$ und die Quotientenbilder für $c_V=1,2$ sind kleine Verallgemeinerungen der beiden Rang-eins-Haushalte von C17 §5.3–5.4. Setze $\mathcal N(w)_\omega=\Gamma^0(n_\omega(A^Y)w)_\omega$. Dann ist $G^0=\ker\mathcal N$, $\operatorname{rk}\mathcal N=b_g$. Faktorisiere konstant $\mathcal N=U_N\Phi_N$, $U_N:F_0^{b_g}\to F_0^{12}$ injektiv, $\Phi_N:W^0\to F_0^{b_g}$ surjektiv. Auf einer Y-Faser lautet dies genau

$$n_\omega(P)m_{\omega P}=(U_N)_{\omega,\bullet}(\Phi_N)_P.\tag{29.24}$$

**hergeleitet (Prosa)** — Zeilen mit $(U_N)_{\omega,\bullet}=0$ sind vollständig gut. Bei $b_g=1$ ergibt sich die Rang-eins-Form aus §3.3, bei $b_g=2$ dieselbe Formel mit zwei gemeinsamen Trägerfunktionalen. Jede nichtnullige Zeilenkombination in der Zeilenschar von $\Phi_N$ annihiliert $K_V$ und hat daher nach (29.22) einen nichtkollinearen Träger. Auf jeder schlechten Zeile mit $n_\omega(P)=0$ muss die rechte Seite in (29.24) null sein. Auf den übrigen Punkten ist $m_{\omega P}$ durch die Division in (29.24) exakt festgelegt. Diese Bedingungen behandeln die drei nicht vollständig guten Fälle, ohne eine für alle Zeilen falsche Geradeninzidenz zu unterstellen.

**hergeleitet (Prosa)** — Für das Quotientenbild wähle eine konstante Matrix $C_V$ mit Kern V, Rang $12-t=4$. Auf dem guten Raum gilt $C_VR_0(C_J)=C_VR_1(C_J)=0$, und $\operatorname{rk}(C_V(R_0+zR_1)|G^0)=c_V$. Wenn $h_K=11$, entspricht $C_J$ genau dem Rohraum zu $K_V$; es gibt auf $G^0$ eine konstante surjektive Abbildung $\Phi_V:G^0\to F_0^{c_V}$ mit Kern $C_J$ und konstante Matrizen $U_0,U_1$ der Größe $4\times c_V$, so dass

$$C_V R_i|G^0=U_i\Phi_V\quad(i=0,1),\qquad \operatorname{rk}(U_0+zU_1)=c_V.\tag{29.25}$$

**hergeleitet (Prosa)** — Der Beweis ist der Koeffizientenvergleich auf der konstanten Untermenge $C_J$ und die Wahl einer Basis im Quotienten; dies gilt auch für $c_V=2$. Bei $h_K=12$ und $\dim C_J=20$ erhält man dieselbe Darstellung; bei $\dim C_J=19$ ist der konstante Quotient $G^0/C_J$ dagegen um eine Dimension größer als $c_V$. Dann ist nur die jeweilige Rangbedingung des Büschels bekannt, sein zusätzlicher Kern muss als Variable erhalten bleiben. Eine konstante Hyperebene wird dort nicht einfach vorausgesetzt. Für $c_V=0$ verschwindet die ganze Projektion auf V-Quotienten, auch wenn $C_J$ eine echte Untermenge des guten Raums sein sollte.

**hergeleitet (Prosa)** — Zusammen mit (29.15) und (29.16) liefert dies eine vollständig konstante Fassung der benötigten Graph- und Rohraumgleichungen (die Ränge von Büscheln sind generisch in z auszuwerten). In allen Fällen sind zusätzlich (29.3)–(29.5), der volle Θ-Rang zwölf, die Fasergrenzen (29.8)–(29.11), die Graphinjektivität (29.7), die Abschluss-/Drittminor-Bedingungen (29.17)–(29.20) und die Spektralmatrix aus §2.7 zu erfüllen. Für t=8 ist $\tau(J_V)$ die volle vierdimensionale Zweiminerlösung und ihre dritte-Minor-Projektion auf $F^\Omega/V$ ein Isomorphismus. Das ist die besonders enge Form der noch fehlenden Obstruktion in diesem Haushalt. Eine einzige Nichtnullrichtung in diesem Kern mit $\Delta_{12}f\in V$ würde bereits widersprechen. Die vollständige Paarabbildung allein kann sie nicht liefern, denn deren Kern ist hier gerade null.

**offen** — Keiner der fünf allgemeinen t=8-Haushalte ist hier ausgeschlossen. Für $c_V=0$ und vollständig gute Blöcke müssen sämtliche dieser Blöcke strikt dick sein; ein Widerspruch zum nötigen globalen Graph- und Θ-Rang fehlt. Für $c_V>0$ fehlt die Unverträglichkeit der Büschelform (29.25) mit der gemischten Relations- und Faserstruktur; in den $b_g>0$-Lagen muss zusätzlich der nichtkollineare gemeinsame Träger aus (29.22),(29.24) kontrolliert werden. Bei $h_K=12$ bleibt der binäre Grad-zwei-Kern ein unabhängiger Test. Insbesondere sind die lokal möglichen mehrfachen Spektralräume aus C23 nicht durch eine bloße Kapazitätszahl ausgeschlossen.

## 5. Teil 3 und Status

**offen** — Da Teil 2 keinen vollständigen Ausschluss eines allgemeinen t-Haushalts liefert, wird Teil 3 nicht als neuer Ausschluss des m=10-Falls ausgeführt. Die allgemeine Sättigungsrechnung (29.19)–(29.20) hängt allerdings nur von den d=0-Zahlen, dem Paarabbildungsrang und dem gemeinsamen Graphabschluss ab: Setzt man die Eingänge C16–C17 für m=10 ein ($m=10,k=19,n=3,|\Omega|=11,h_K=10$), ergibt dieselbe Subtraktion $\dim\mathcal T_V=2t-11$, $\dim J_V=10-2(9-t)$ und $J_H=H$. Damit hätte auch dort die entsprechende gemeinsame Paarabbildung vollen Rang; der nichtkollineare Trägerfilter (29.22) gilt entsprechend bei t=8. Diese kurze algebraische Übertragungsnotiz ist kein Ausschluss des kubischen Falles; die neue gemischte Rangmatrix (29.3) ist gerade für m=11 angepasst. Eine eigenständige Bearbeitung des m=10-Restfalls wird nicht beansprucht.

**hergeleitet (Prosa)** — Status dieser Datei: Die neuen Ausschlüsse sind bedingt (§2.8) bzw. betreffen einzelne Dimensions-/Trägerlagen (§§2.3,3.1,4). Alle drei allgemeinen t-Werte bleiben offen. Die drei wesentlichen neuen Angriffspunkte sind (29.7) und (29.10) (volle gemischte Matrix und Konkurrenz), (29.17) (binärer Abschluss) und (29.20) (saturierte Zweiminerabbildung). Besonders der Drittminor-Test ist nun zahlenmäßig genau: Rang $12-t$ modulo V ist auf der aus J gewonnenen ganzen Zweiminerlösung zwingend. Für t=8 wäre bereits ein einziges Nichtnullelement im vollen Minorenkern ein Widerspruch. Dass solche Elemente aus der H- oder Ergänzungsstruktur entstehen müssen, ist noch offen. Keine vollständige Feldsuche, keine neue Enumeration der Defekttupel, kein vollständiger Ausschluss des Tupels.

**übernommen (Quelle)** — Fundstellen am Main-SHA aus §0: `erkundung/steigung-150-31/restliste/bericht.md` (Aufzählung und Zuordnung), `chatgpt-12-d1-vier-luecken.md` §5 (K52 und d=0-Resttupel); `chatgpt-13-m16-m10-restfaelle.md` B1–B4 (Ein-Ergänzungs-Kubik und Grenze bei zwei Ergänzungen); `chatgpt-16-m10-kubische-relation-y-transfer.md` (16.1)–(16.8), §6; `chatgpt-17-m10-inzidenzen-richtungsabschluss.md` §§2–5,7, besonders (17.1),(17.3),(17.4),(17.8); `chatgpt-18-m10-korrektur-fehlerzweige-graph.md` B1–B2 (Determinante, T, Rangformel); `chatgpt-22-m10-fall1-haushalte.md` (22.9)–(22.13); `chatgpt-23-m10-fall1-zweidimensionale-fasern.md` §§1–2 (Ausrichtung, Spektralklassen, Grenze bei mehrfachen Eigenräumen); `chatgpt-24-m11-restprofile.md` §1.1; `chatgpt-25-m11-bewegte-restprofile.md` §1.1; `chatgpt-26-m11-zweite-relation.md` §§1,3; `chatgpt-27-m11-profil-rho-zwei.md` §3; `chatgpt-28-m11-lift-und-rangabfall.md` §1; `erkundung/sol-m11-zwei/herleitung.md`, „Rahmen und Richtungsabschlüsse“ (allgemeine Koszul-Sättigung, nicht die d=1-Profile); `erkundung/steigung-150-31/uebergabe-chatgpt.md` §§1.1–1.2 (T7,T8,K1,T17,D1), §2.2 (D2*), §3 (FE, d=0), §§5.1–5.4 (Rohrahmen und L4). Keine ausgeschlossenen Dateien oder Verzeichnisse aufgerufen. Kein Rahmenwechsel, keine Repository-Änderung, kein Lean.

| Marke | Teilfall | Ergebnis / kleinste fehlende Aussage |
|---|---|---|
| **hergeleitet (Prosa)** | Teil 1, d=0 | Alle a-Quotientenoperatoren verfügbar; Ausnahmeblock- und Nichtnull-Ω-Kopplung entfallen; ∇ und konstante Syzygien verfügbar, zweiter Fehler selbst null. |
| **hergeleitet (Prosa)** | Alle t, gemischte Matrix mit $\dim HP_3=28$ oder Rang kleiner drei von $\mathscr R$ | Ausgeschlossen durch (29.4)–(29.7). |
| **hergeleitet (Prosa)** | t=10, vollständig dünne Blocklage | Ausgeschlossen: alle Ω-Zeilen sind Graph-aktiv, aber $|I_*|\le6$. |
| **hergeleitet (Prosa)** | t=10, Rang-eins-Typ L, vollständige Ausrichtung und Kapazität $d_P$ je Klasse gemäß §2.8 | Ausgeschlossen durch 24>21 Klassen-Punkt-Inzidenzen; beim regulären Rang-zwei-Kubiktyp unter den dort genannten Zusatzbedingungen ebenso. |
| **offen** | t=10 allgemein | Drei L-Typen; volle gute Graphstruktur; (29.13) hat Drittminor-Rang zwei modulo V. Hinreichend wäre Rang höchstens eins oder ein allgemeiner Inzidenz-/Spektralwiderspruch. |
| **offen** | t=9, $h_K=11$, $(b_g,c_V)=(0,1)$ | Rang-eins-Quotientenbüschel, nichtkollinearer Träger, dünner Filter sechs, Drittminor-Rang drei. |
| **offen** | t=9, $h_K=11$, $(b_g,c_V)=(1,0)$ | Rang-eins-Off-Line-Form, gemeinsamer nichtkollinearer Träger, dünner Filter drei, Drittminor-Rang drei. |
| **offen** | t=9, $h_K=12$, $(b_g,c_V)=(0,0)$ | Binärer Grad-zwei-Kern, $\dim J_H=5$, vollständig gute Graphen, Drittminor-Rang drei. |
| **hergeleitet (Prosa)** | t=8, $h_K=13$ | Ausgeschlossen durch (29.17)–(29.18). |
| **offen** | t=8, $h_K=11$, $(b_g,c_V)=(0,2),(1,1),(2,0)$ | Drei gemeinsame konstante Ranghaushalte (29.24)–(29.25); $\dim J_V=7$, $\dim J_H=3$; Drittminor-Rang vier. |
| **offen** | t=8, $h_K=12$, $(b_g,c_V)=(0,1),(1,0)$ | Binärer Kern und $\dim J_H=5$, $\dim J_V=9$; Drittminor-Rang vier; im letzten Zweig kein dünner guter Block. |
| **offen** | Teil 3, m=10 Fall 1 | Kein vollständiger neuer Ausschluss; nur algebraischer Übertragungshinweis der Zweiminer-Sättigung. |
