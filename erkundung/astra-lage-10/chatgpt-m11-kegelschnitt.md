Außerhalb der Stufen, ungeprüft, kein Status.

> Abgelegt vom Begleitchat. Antwort von ChatGPT (neues Fenster) zur Erweiterung des Kegelschnitt-Arguments, von Justus übergeben.

# Erweiterung des Kegelschnitt-Arguments für m = 11, u = 3

**übernommen (Quelle)** — Lesestand: `Justus42/matmul-rank-n2m`, `main`, SHA [`66810086f0abeb575e9fab51e2c7b817c0e8e4c1`](https://github.com/Justus42/matmul-rank-n2m/commit/66810086f0abeb575e9fab51e2c7b817c0e8e4c1). Ausschließlich die drei vorgegebenen Dateien:

- [Astra: astra-m11-rho.md](https://github.com/Justus42/matmul-rank-n2m/blob/66810086f0abeb575e9fab51e2c7b817c0e8e4c1/erkundung/astra-lage-10/openrouter/astra-m11-rho.md)
- [Rechnerkontrollen: m11-kontrollen.md](https://github.com/Justus42/matmul-rank-n2m/blob/66810086f0abeb575e9fab51e2c7b817c0e8e4c1/erkundung/astra-lage-10/m11-kontrollen.md)
- [Fable: fable-m11-rho-antwort.md](https://github.com/Justus42/matmul-rank-n2m/blob/66810086f0abeb575e9fab51e2c7b817c0e8e4c1/erkundung/fable-m11/fable-m11-rho-antwort.md)

## 0. Hauptergebnis

**hergeleitet (Prosa)** — **Astras Kegelschnitt-Argument lässt sich auf elf Normalen auf einem glatten Kegelschnitt und eine beliebige zwölfte Normale erweitern.** Dazu muss weder ein neuer Kegelschnitt konstruiert noch eine Zerlegung in dichte Stellenmengen vorausgesetzt werden. Dieselbe $2\times2$-Matrixkombination wie bei Astra bleibt injektiv. Der zusätzliche Schritt besteht darin, den nach elf lokalen Auswertungen verbleibenden zweidimensionalen Eingangsraum gesondert zu behandeln. Das funktioniert in jeder Charakteristik, insbesondere in Charakteristik 2.

## 1. Eine Ausnahme außerhalb des Kegelschnitts

**übernommen (Quelle)** — Es sei $E=F^{12}$, $D=D_{\rm inv}$ und $\mathcal L:V^3\to E^2$ bijektiv. Für die Stellenvektoren $\delta_\nu$ verwenden wir Astras Bezeichnungen

$$
g^\nu=\mathcal L^{-1}(\delta_\nu,0),\qquad
h^\nu=\mathcal L^{-1}(0,\delta_\nu).
$$

**hergeleitet (Prosa)** — Aus der Definition von $\mathcal L$ folgen zwei lokale Eigenschaften, die für die gesamte Erweiterung entscheidend sind:

$$
\begin{aligned}
g^\nu(\omega),h^\nu(\omega)&\in Fn^\omega &&(\nu\ne\omega),\\
\{n^\omega,g^\omega(\omega),h^\omega(\omega)\}&\text{ ist eine Basis von }F^3.
\end{aligned}
\tag{1}
$$

**hergeleitet (Prosa)** — Nach Körpererweiterung und Koordinatenwahl sei der glatte Kegelschnitt durch $v_0v_2=v_1^2$ gegeben. Setze wie bei Astra

$$
C(v)=\begin{pmatrix}v_0&v_1\\v_1&v_2\end{pmatrix},\qquad
\Xi_C=\sum_{i=0}^2\Theta_i\otimes C(e_i).
$$

Damit gilt

$$\Xi_C:E\otimes F^2\longrightarrow D\otimes F^2.$$

**hergeleitet (Prosa)** — Sei

$$z=\sum_\nu\delta_\nu\otimes z_\nu\in\ker\Xi_C.$$

An jeder der elf Kegelschnittstellen $\omega$ wählen wir einen Linksnullvektor $\lambda_\omega\ne0$ von $C(n^\omega)$. Die beiden Auswertungen von $\Xi_C(z)=0$ liefern nach Multiplikation mit $\lambda_\omega$

$$
\begin{aligned}
\lambda_\omega C(g^\omega(\omega))z_\omega&=0,\\
\lambda_\omega C(h^\omega(\omega))z_\omega&=0.
\end{aligned}
$$

Alle Summanden mit $\nu\ne\omega$ verschwinden aufgrund von (1).

**hergeleitet (Prosa)** — Wie bei Astra hat $v\mapsto\lambda_\omega C(v)$ Rang zwei und Kern $Fn^\omega$. Die beiden Zeilen bilden daher eine Basis des Dualraums von $F^2$. Folglich ist $z_\omega=0$ an sämtlichen elf Kegelschnittstellen.

**hergeleitet (Prosa)** — Bezeichne die verbleibende Stelle mit $\beta$. Jetzt ist nur noch $z_\beta$ möglicherweise von null verschieden. Die ursprüngliche, nicht mit einem Linksnullvektor projizierte Gleichung an dieser Stelle ergibt

$$
C(g^\beta(\beta))z_\beta=0,\qquad
C(h^\beta(\beta))z_\beta=0.
\tag{2}
$$

**hergeleitet (Prosa)** — Hier greift eine neue elementare Eigenschaft symmetrischer $2\times2$-Matrizen: Für jeden Vektor $z\ne0$ gilt

$$
\dim\{M\in\operatorname{SymMat}_2(F):Mz=0\}=1.
\tag{3}
$$

Denn für $z=(a,b)^{\mathsf T}$ hat die Abbildung $v\mapsto C(v)z$ die Matrix

$$\begin{pmatrix}a&b&0\\0&a&b\end{pmatrix},$$

die in jeder Charakteristik Rang zwei besitzt.

**hergeleitet (Prosa)** — Wäre $z_\beta\ne0$, müssten nach (2) und (3) die beiden symmetrischen Matrizen $C(g^\beta(\beta))$ und $C(h^\beta(\beta))$ linear abhängig sein. Da $C$ injektiv ist, widerspricht dies (1). Somit ist auch $z_\beta=0$.

**hergeleitet (Prosa)** — Insgesamt folgt

$$\boxed{\ker\Xi_C=0}$$

und damit

$$24=\operatorname{rk}\Xi_C\le 2\dim D_{\rm inv}.$$

Bei $u=3$ liefert die Dimensionsformel schließlich

$$\boxed{\operatorname{rk}\rho\ge3.}$$

**hergeleitet (Prosa)** — Die gesamte Argumentation verwendet keine Division durch zwei und keine Voraussetzung an die Größe des Grundkörpers. Eine Körpererweiterung ändert die beteiligten Ränge nicht.

### Anwendung auf Fables scharfe Instanz

**übernommen (Quelle)** — In Fables §2 sind die neun Normalen des ersten Blocks

$$(1,-x_\omega^3,x_\omega^6).$$

Die drei weiteren Normalen sind proportional zu $e_0,e_1,e_2$. Genau die zu $e_1$ proportionale Normale liegt außerhalb des glatten Kegelschnitts $n_0n_2=n_1^2$.

**hergeleitet (Prosa)** — Die vorstehende Erweiterung erfasst somit Fables gesamte zulässige Familie unmittelbar. Insbesondere benötigt sie dafür nicht die in Fables Konstruktion vorhandene direkte Blocksumme.

**übernommen (Quelle)** — Die Rechnerkontrollen in §2 von `m11-kontrollen.md` liefern für die dort geprüfte Instanz über den vier geprüften Körpern

$$(u,\dim D_{\rm inv},\operatorname{rk}\rho)=(3,12,3).$$

**hergeleitet (Prosa)** — Die Erweiterung erreicht bei Fables Instanz also genau die scharfe Schranke.

## 2. Stärkere Erweiterung: Zwei Ausnahmen sind ebenfalls zulässig

**hergeleitet (Prosa)** — Tatsächlich kann man noch einen Schritt weitergehen. Sei nun allgemeiner $N=|\Omega|$, und mögen mindestens $N-2$ Normalen auf einem glatten Kegelschnitt liegen. Die beiden möglichen Ausnahmen heißen $\alpha,\beta$. Dann gilt

$$\boxed{\dim D_{\rm inv}\ge N.}\tag{4}$$

**hergeleitet (Prosa)** — Die lokalen Linksnullvektoren zeigen wie in §1, dass jeder Kernvektor von $\Xi_C$ ausschließlich auf $\alpha,\beta$ getragen ist. An der Stelle $\alpha$ bleiben die Gleichungen

$$
\begin{aligned}
C(g^\alpha(\alpha))z_\alpha+aC(n^\alpha)z_\beta&=0,\\
C(h^\alpha(\alpha))z_\alpha+bC(n^\alpha)z_\beta&=0
\end{aligned}
\tag{5}
$$

mit geeigneten Skalaren $a,b\in F$.

**hergeleitet (Prosa)** — Wähle ein Paar $(s,t)\ne(0,0)$ mit $sa+tb=0$. Die entsprechende Linearkombination von (5) ergibt

$$C\bigl(sg^\alpha(\alpha)+th^\alpha(\alpha)\bigr)z_\alpha=0.\tag{6}$$

Der Vektor im Argument von $C$ ist nach (1) nicht null. Daher ist die Matrix in (6) nicht null und ihr Kern höchstens eindimensional.

**hergeleitet (Prosa)** — Außerdem ist die Projektion

$$\ker\Xi_C\longrightarrow F^2,\qquad z\longmapsto z_\alpha$$

injektiv. Anderenfalls gäbe es einen nichttrivialen Kernvektor, der nur auf $\beta$ getragen ist. Genau dies wurde in §1 mithilfe von (3) ausgeschlossen.

**hergeleitet (Prosa)** — Zusammen mit (6) folgt

$$\dim\ker\Xi_C\le1.$$

Damit ergibt sich

$$2N-1\le\operatorname{rk}\Xi_C\le 2\dim D_{\rm inv}.$$

Wegen der Ganzzahligkeit der Dimension ist (4) die Folge.

**hergeleitet (Prosa)** — Für den Auftrag mit zwölf Stellen genügt daher bereits, dass **zehn Normalen auf einem glatten Kegelschnitt liegen**. Die beiden übrigen Normalen dürfen beliebig liegen.

**hergeleitet (Prosa)** — Allgemeiner erhält man bei $k\ge2$ Ausnahmen durch Einschränkung des Eingangs auf die Kegelschnittstellen und zwei beliebige Ausnahmen noch

$$\dim D_{\rm inv}\ge N-k+2.\tag{7}$$

Insbesondere ergeben neun Kegelschnittstellen bei $N=12$ immerhin $\dim D_{\rm inv}\ge11$, also $\operatorname{rk}\rho\ge2$.

## 3. Konsequenz: Fables offenes Sechs-Stellen-System

**übernommen (Quelle)** — Fable identifiziert in §§3 und 5 die Aussage $(2,1)$ als kleinste noch offene Teilaussage: sechs Stellen, $\dim V=4$, $u=1$, bijektives $\mathcal L$. Gefordert ist dort ebenfalls $\operatorname{rk}\rho\ge3$. Die Rechnerkontrollen §5 lassen diese Aussage ausdrücklich offen.

**hergeleitet (Prosa)** — Die Erweiterung aus §2 reicht aus, um diese kleinere Aussage für sämtliche zulässigen Systeme herzuleiten. Dazu genügt folgendes geometrische Argument.

### 3.1 Beschränkung der Normalenverteilung

**hergeleitet (Prosa)** — Setze $M=V^\perp$, also $\dim M=2$. Die Abbildung

$$\kappa:M^3\longrightarrow F^6,\qquad
(m_0,m_1,m_2)\longmapsto\sum_i n_i m_i$$

ist bijektiv.

**hergeleitet (Prosa)** — Zur Begründung: Liegt $m\in\ker\kappa$, dann liegt $m^\omega$ stellenweise in der von $A^\omega,B^\omega$ aufgespannten Ebene. Es gibt also $\alpha,\beta\in F^6$ mit $m=\alpha A+\beta B$. Weil sämtliche Komponenten von $m$ in $M$ liegen, ist $(\alpha,\beta)$ im Kern der dualen Abbildung $\mathcal L^*$. Deren Injektivität ergibt $m=0$. Die Dimensionen von Quelle und Ziel sind gleich.

**hergeleitet (Prosa)** — Liegen die Normalen einer Stellenmenge $S$ in einem zweidimensionalen Unterraum von $F^3$, dann hat die Einschränkung von $\kappa$ auf die Ausgabekoordinaten $S$ Rang höchstens

$$2\dim M=4.$$

Da $\kappa$ surjektiv ist, folgt

$$\boxed{|S|\le4.}\tag{8}$$

Projektiv bedeutet dies: Keine Gerade enthält fünf der sechs Normalen, wobei Wiederholungen mitgezählt werden. Insbesondere spannen die Normalen den gesamten dreidimensionalen Raum auf.

### 3.2 Vier der sechs Normalen liegen stets auf einem glatten Kegelschnitt

**hergeleitet (Prosa)** — Wir arbeiten über dem algebraischen Abschluss. Falls eine projektive Normale mehrfach vorkommt, ergänzen wir sie zu drei linear unabhängigen Normalen. Durch diese drei projektiven Punkte verläuft ein glatter Kegelschnitt. Wegen der Wiederholung enthält er mindestens vier Stellen.

**hergeleitet (Prosa)** — Anderenfalls sind die sechs projektiven Normalen verschieden. Wähle drei nichtkollineare Punkte $P_0,P_1,P_2$. Gibt es einen weiteren Punkt außerhalb der drei Verbindungsgeraden, bilden diese vier Punkte bereits ein Viereck ohne drei kollineare Punkte.

**hergeleitet (Prosa)** — Liegen alle weiteren Punkte auf den drei Verbindungsgeraden, können sie nicht sämtlich auf derselben Seite liegen: Anderenfalls enthielte diese Gerade fünf Punkte, entgegen (8). Wähle daher beispielsweise $Q$ auf $P_0P_1$ und $R$ auf $P_0P_2$, jeweils verschieden von den Eckpunkten. Dann bilden $P_1,P_2,Q,R$ ein Viereck ohne drei kollineare Punkte.

**hergeleitet (Prosa)** — Durch jedes solche Viereck verläuft über dem algebraischen Abschluss ein glatter Kegelschnitt, auch in Charakteristik zwei. Nach Koordinatenwahl sind die vier Punkte $e_0,e_1,e_2,(1,1,1)$. Man kann den Kegelschnitt als

$$aXY+bXZ+cYZ=0$$

mit $a,b,c\ne0$ und $a+b+c=0$ wählen. Seine halbe Diskriminante ist $abc\ne0$.

**hergeleitet (Prosa)** — Somit liegen in jedem zulässigen Sechs-Stellen-System mindestens vier Normalen auf einem glatten Kegelschnitt.

### 3.3 Anwendung des erweiterten Arguments

**hergeleitet (Prosa)** — Nach §2 sind zwei Ausnahmen zulässig. Für $N=6$ folgt unmittelbar

$$\boxed{\dim D_{\rm inv}\ge6.}$$

Bei $u=1$ ergibt die Dimensionsformel

$$\boxed{\operatorname{rk}\rho=\dim D_{\rm inv}-3\ge3.}$$

**hergeleitet (Prosa)** — Dieses Argument erfasst auch Systeme, in denen der Erzeuger des eindimensionalen $U$ Nullkoordinaten besitzt. Die entsprechende Einschränkung der Rechnerstichprobe aus `m11-kontrollen.md` §5 wird hier nicht benötigt.

### 3.4 Konsequenz für zwölf Stellen

**übernommen (Quelle)** — Fables Blockungleichung (§3) lautet für eine dichte Stellenmenge und das zugehörige Restquotientensystem

$$\dim D_{\rm inv}\ge\dim D_{\rm inv}^{(1)}+\dim D_{\rm inv}^{(2)}.$$

**hergeleitet (Prosa)** — Besitzt ein zulässiges Zwölf-Stellen-System eine dichte Teilmenge mit sechs Stellen, so haben beide Teilsysteme jeweils sechs Stellen und einen vierdimensionalen Raum $V_i$. Die Schranke aus §3.3 setzt keine bestimmte Dimension von $U_i$ voraus. Damit folgt

$$\dim D_{\rm inv}\ge6+6=12.$$

**hergeleitet (Prosa)** — Somit entfällt insbesondere Fables in §6 genannter Kandidat **6+6** für ein Gegenbeispiel. Allgemeiner kann kein System mit einer dichten Sechs-Stellen-Menge die Zielschranke verletzen.

## 4. Allgemeine Matrixdarstellungen F³ → Mat_d(F)

**hergeleitet (Prosa)** — Der strukturelle Kern von Astras Argument lässt sich unabhängig von der Wahl der Darstellung formulieren. Sei

$$C:F^3\longrightarrow\operatorname{Mat}_d(F)$$

eine beliebige lineare Abbildung und

$$\Xi_C=\sum_{i=0}^2\Theta_i\otimes C(e_i).$$

Für die gewünschte Schranke bei zwölf Stellen genügt

$$\boxed{\dim\ker\Xi_C\le d-1.}\tag{9}$$

Denn dann gilt

$$12d-(d-1)\le\operatorname{rk}\Xi_C\le d\dim D_{\rm inv}.$$

**hergeleitet (Prosa)** — Die vollständige Injektivität von $\Xi_C$ ist also nicht notwendig. Konkret genügen für die verschiedenen Matrixgrößen folgende Ränge:

| Matrixgröße $d$ | Eingangsdimension | Hinreichender Rang | Erlaubte Kerndimension |
|---:|---:|---:|---:|
| 1 | 12 | 12 | 0 |
| 2 | 24 | 23 | 1 |
| 3 | 36 | 34 | 2 |
| 4 | 48 | 45 | 3 |
| $d$ | $12d$ | $11d+1$ | $d-1$ |

### 4.1 Die allgemeine lokale Bedingung

**hergeleitet (Prosa)** — Für jede Stelle definiere

$$R_\omega=\operatorname{im}C(n^\omega)$$

und die lokale Abbildung

$$P_\omega:F^d\longrightarrow(F^d/R_\omega)^2$$

durch

$$P_\omega(z)=\begin{pmatrix}
C(g^\omega(\omega))z+R_\omega\\
C(h^\omega(\omega))z+R_\omega
\end{pmatrix}.\tag{10}$$

**hergeleitet (Prosa)** — Die Beiträge aller anderen Eingangsstellen verschwinden in diesem Quotienten. Somit gilt stets

$$\boxed{\ker\Xi_C\subseteq\bigoplus_\omega\ker P_\omega.}\tag{11}$$

Dies ist die allgemeine Fassung von Astras Linksnullvektor-Trick.

**hergeleitet (Prosa)** — Bezeichnet $r_\omega=\operatorname{rk}C(n^\omega)$ den lokalen Matrixrang, so gilt aufgrund der Zieldimension

$$\operatorname{rk}P_\omega\le\min\{d,2(d-r_\omega)\}.\tag{12}$$

Lokale Injektivität setzt daher notwendig voraus, dass

$$r_\omega\le\left\lfloor\frac d2\right\rfloor.\tag{13}$$

**hergeleitet (Prosa)** — Die Bedingung (13) zeigt, weshalb eine bloße Erhöhung der Matrixgröße das geometrische Problem nicht automatisch beseitigt.

### 4.2 Andere 2×2-Darstellungen

**hergeleitet (Prosa)** — Für $d=2$ verlangt die vollständige lokale Injektivität

$$\det C(n^\omega)=0.$$

Da $C$ linear ist, ist $\det C(v)$ ein homogenes quadratisches Polynom in den drei Koordinaten von $v$.

**hergeleitet (Prosa)** — Ist dieses Polynom nicht identisch null, bleibt das ursprüngliche geometrische Hindernis bestehen: Sämtliche Normalen, die lokal vollständig eliminiert werden sollen, müssen auf demselben, möglicherweise singulären Kegelschnitt liegen.

**hergeleitet (Prosa)** — Auch die Wahl einer Darstellung mit identisch verschwindender Determinante umgeht das Hindernis nicht. Ein linearer Raum von Matrizen vom Rang höchstens eins besitzt entweder einen gemeinsamen eindimensionalen Bildraum oder einen gemeinsamen Kern von Kodimension eins. Anderenfalls ergäbe die Summe zweier Rang-eins-Matrizen mit unabhängigen Bild- und Zeilenräumen eine Rang-zwei-Matrix.

**hergeleitet (Prosa)** — Im ersten Fall verschwinden die lokalen Quotientenabbildungen an Stellen mit $C(n^\omega)\ne0$. Im zweiten Fall haben sämtliche $\Xi_C$ einen gemeinsamen nichttrivialen Kern in der zusätzlichen Matrixkomponente. Damit erhält man keinen universellen Ersatz für Astras Darstellung.

### 4.3 Andere 3×3-Darstellungen

**hergeleitet (Prosa)** — Für $d=3$ verlangt (13) ebenfalls

$$\operatorname{rk}C(n^\omega)\le1,$$

wenn die betreffende Stelle lokal vollständig eliminiert werden soll. Also müssen sämtliche $2\times2$-Minoren von $C(n^\omega)$ verschwinden.

**hergeleitet (Prosa)** — Diese Minoren sind wiederum quadratische Polynome in den Koordinaten der Normalen. Liegen die zwölf Normalen auf keinem Kegelschnitt, müssen bei einer überall lokal injektiven Darstellung alle diese Minoren identisch verschwinden.

**hergeleitet (Prosa)** — Dann besteht der gesamte Matrixraum $C(F^3)$ aus Matrizen vom Rang höchstens eins. Wie in §4.2 besitzt er einen gemeinsamen Bildraum oder einen gemeinsamen Kern. Beide Alternativen sind mit vollständiger lokaler Elimination an allen Stellen unvereinbar.

**hergeleitet (Prosa)** — Damit ist die unveränderte Übertragung von Astras lokalem Blockdiagonalargument auf $3\times3$-Matrizen für beliebige Normalen ausgeschlossen. Nicht ausgeschlossen sind Darstellungen, bei denen zunächst lokale Restkerne verbleiben und diese anschließend global miteinander gekoppelt werden.

## 5. Die natürliche Kreuzproduktdarstellung und ihr Hindernis in Charakteristik 2

**hergeleitet (Prosa)** — Eine besonders naheliegende alternative Darstellung ist

$$C_\times(v)=[v]_\times=\begin{pmatrix}
0&-v_2&v_1\\
v_2&0&-v_0\\
-v_1&v_0&0
\end{pmatrix}.\tag{14}$$

Für jeden Vektor $v\ne0$ besitzt diese Matrix in jeder Charakteristik Rang zwei.

**hergeleitet (Prosa)** — Die lokale Projektion mit dem Linksnullvektor $(n^\omega)^{\mathsf T}$ liefert an jeder Stelle zwei unabhängige Bedingungen. Aufgrund von (1) bleibt genau der eindimensionale Restkern

$$\ker P_\omega=Fn^\omega.$$

Damit gilt

$$\ker\Xi_{C_\times}\subseteq\{(a_\omega n^\omega)_\omega:a\in E\}.\tag{15}$$

**hergeleitet (Prosa)** — Dies wäre zunächst eine interessante Reduktion: Statt 36 Eingangskoordinaten verbleiben höchstens zwölf skalare Unbekannte.

### Ein unvermeidbarer Kern in Charakteristik 2

**hergeleitet (Prosa)** — Für jedes $a\in U$ betrachten wir den Eingangsvektor

$$z(a)_\omega=a_\omega n^\omega.$$

Für dessen $j$-te Matrixkomponente ist der zugehörige Stellenvektor $n_j a$. Wegen $a\in U$ gehört $t=ae_j$ zu $\mathcal T$, und aus der Identifikation über $n\cdot t$ folgt

$$\begin{aligned}
\mathcal L^{-1}(n_ja,0)&=-ae_j\times B,\\
\mathcal L^{-1}(0,n_ja)&=ae_j\times A.
\end{aligned}\tag{16}$$

**hergeleitet (Prosa)** — Die Matrizen, deren Einträge durch die Komponenten dieser Tripel gebildet werden, sind alternierend in den Indizes $i,j$. In Charakteristik zwei sind sie daher symmetrisch. Bei der Kombination mit $C_\times(e_i)e_j=e_i\times e_j$ heben sich die paarweise auftretenden Summanden auf; die Diagonalterme verschwinden ebenfalls.

**hergeleitet (Prosa)** — Es folgt in Charakteristik zwei

$$z(a)\in\ker\Xi_{C_\times}\qquad\text{für jedes }a\in U.$$

Da keine Normale null ist, ist die Abbildung $a\mapsto z(a)$ injektiv. Insbesondere gilt bei $u=3$

$$\boxed{\dim\ker\Xi_{C_\times}\ge3.}\tag{17}$$

**hergeleitet (Prosa)** — Folglich ist

$$\operatorname{rk}\Xi_{C_\times}\le33.$$

Für die Zielschranke wäre nach (9) aber mindestens Rang 34 erforderlich.

**hergeleitet (Prosa)** — Die natürliche $3\times3$-Kreuzproduktdarstellung scheitert somit in Charakteristik zwei an einem konkreten, durch $U$ erzwungenen Kern. Das ist kein bloßes Fehlen einer geeigneten Abschätzung: Der erforderliche Rang ist für diese Darstellung tatsächlich unerreichbar.

## 6. Mehrere Kegelschnitte als Überdeckung

**hergeleitet (Prosa)** — Sei $C_1,\ldots,C_s$ eine Familie von $2\times2$-Darstellungen, deren Determinanten verschiedene Kegelschnitte definieren. Die naheliegende gemeinsame Darstellung ist

$$C(v)=\operatorname{diag}(C_1(v),\ldots,C_s(v)).$$

Bis auf eine Permutation der Koordinaten gilt dann

$$\Xi_C=\bigoplus_{\ell=1}^s\Xi_{C_\ell}.$$

**hergeleitet (Prosa)** — Insbesondere addieren sich die Ränge:

$$\operatorname{rk}\Xi_C=\sum_{\ell=1}^s\operatorname{rk}\Xi_{C_\ell}.$$

Für die gewünschte Schranke ist

$$\operatorname{rk}\Xi_C>22s$$

notwendig, wenn man sie über diese Rangabschätzung erhalten möchte.

**hergeleitet (Prosa)** — Dies setzt voraus, dass wenigstens eine der einzelnen Matrixkombinationen bereits Rang mindestens 23 besitzt. Eine direkte Summe mehrerer Darstellungen kann also nicht erfolgreicher sein als ihre beste einzelne Darstellung.

**hergeleitet (Prosa)** — Schematisches Beispiel zur Überdeckung (das Diagramm der Chatfassung ist hier als Texttabelle wiedergegeben). Ein `+` bezeichnet lokale Elimination, ein `–` eine Stelle ohne garantierte lokale Elimination:

| Darstellung / Stelle | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $C_1$ | + | + | + | + | – | – | – | – | – | – | – | – |
| $C_2$ | – | – | – | – | + | + | + | + | – | – | – | – |
| $C_3$ | – | – | – | – | – | – | – | – | + | + | + | + |
| Vereinigung | + | + | + | + | + | + | + | + | + | + | + | + |

Die Überdeckung der zwölf Stellen beseitigt nicht die Restkerne in den jeweils anderen Matrixkomponenten.

**hergeleitet (Prosa)** — Eine echte Verbesserung würde eine Kopplung der Matrixkomponenten erfordern, etwa durch zusätzliche nichtdiagonale Blöcke. Diese müssten die Restkerne beseitigen, ohne die bereits vorhandenen lokalen Eliminationsbedingungen zu zerstören.

**offen** — Eine solche gekoppelte Konstruktion, die alle zulässigen Normalenverteilungen erfasst, habe ich nicht gefunden.

## 7. Wo genau scheitert die Verallgemeinerung auf beliebige Normalen?

### 7.1 Drei Ausnahmen: Das erste Hindernis beim neuen Argument

**hergeleitet (Prosa)** — Bei zwei Ausnahmen konnten in (5) sämtliche fremden Eingangsbeiträge durch eine einzige Linearkombination der beiden Ausgabegleichungen beseitigt werden. Bei drei Ausnahmen bleiben dagegen beispielsweise an der Stelle $\alpha$

$$\begin{aligned}
C(g^\alpha(\alpha))z_\alpha+C(n^\alpha)(a z_\beta+b z_\gamma)&=0,\\
C(h^\alpha(\alpha))z_\alpha+C(n^\alpha)(c z_\beta+d z_\gamma)&=0.
\end{aligned}\tag{18}$$

**hergeleitet (Prosa)** — Eine nichttriviale Linearkombination, welche beide fremden Beiträge gleichzeitig beseitigt, existiert genau dann, wenn

$$ad-bc=0.\tag{19}$$

Diese zusätzliche Abhängigkeit ist durch die lokalen Eigenschaften (1) nicht erzwungen.

### 7.2 Ein konkretes algebraisches Hindernismodell

**hergeleitet (Prosa)** — Dass hier tatsächlich zusätzliche globale Information benötigt wird, lässt sich an einem Modell der lokalen Gleichungen demonstrieren. Wähle drei Normalen außerhalb des Standardkegelschnitts:

$$n_1=(0,1,0),\qquad n_2=(1,1,0),\qquad n_3=(0,1,1).$$

Setze $N_i=C(n_i)$, wobei $C$ die symmetrische Darstellung aus §1 bezeichnet. Alle drei Matrizen sind invertierbar, denn ihre Determinante ist jeweils $-1$. Ihre Inversen sind linear unabhängig, auch in Charakteristik zwei.

**hergeleitet (Prosa)** — Wähle für zyklisch verschiedene $i,j,k$ die lokalen Diagonalmatrizen

$$G_i=N_iN_j^{-1}N_i,\qquad H_i=N_iN_k^{-1}N_i.$$

Diese sind symmetrisch. Außerdem bilden $N_i,G_i,H_i$ eine Basis von $\operatorname{SymMat}_2(F)$. Somit ist die lokale Basisbedingung (1) erfüllt.

**hergeleitet (Prosa)** — Wähle die übrigen lokalen Beiträge so, dass die Restgleichungen lauten

$$G_i z_i-N_i z_j=0,\qquad H_i z_i-N_i z_k=0.\tag{20}$$

Die fremden Beiträge sind wie gefordert skalare Vielfache der jeweiligen Normalenmatrix $N_i$.

**hergeleitet (Prosa)** — Für jeden Vektor $w\in F^2$ ist

$$z_i=N_i^{-1}w$$

eine Lösung sämtlicher Gleichungen (20). Das lokale Restgleichungssystem hat damit einen mindestens zweidimensionalen Kern.

**hergeleitet (Prosa)** — Bei drei Ausnahmen reichen die lokalen Eigenschaften (1) folglich nicht mehr aus, um die notwendige Kerndimension höchstens eins für die symmetrische Matrixkombination herzuleiten.

**offen** — Dieses Hindernismodell ist ausdrücklich **kein zulässiges Gegenbeispiel zur Zielaussage**. Es fehlt die Realisierung aller lokalen Daten durch einen gemeinsamen Raum $V$, eine bijektive Abbildung $\mathcal L$ und die vorgeschriebene Dimension von $U$. Gerade diese globalen Bedingungen müssten für eine weitere Verallgemeinerung eingesetzt werden.

### 7.3 Rechnerisch prüfbare Fassung des verbleibenden Ansatzes

**hergeleitet (Prosa)** — Für eine konkrete zulässige Instanz lassen sich beliebige Matrixdarstellungen durch die universelle Matrixkombination

$$\mathscr X_d=\Theta_0\otimes X_0+\Theta_1\otimes X_1+\Theta_2\otimes X_2\tag{21}$$

untersuchen, wobei die Einträge der drei $d\times d$-Matrizen $X_i$ unabhängige Unbestimmte sind.

**hergeleitet (Prosa)** — Es genügt, für $d=2$ einen nicht identisch verschwindenden $23\times23$-Minor oder für $d=3$ einen nicht identisch verschwindenden $34\times34$-Minor zu finden. Ein solcher Minor liefert die Dimensionsschranke über dem rationalen Funktionenkörper und damit auch über dem ursprünglichen Grundkörper.

**hergeleitet (Prosa)** — Für eine Suche nach dem exakten Hindernis kann man die Matrixgröße zunächst auf $d=2$ beschränken und zwischen symmetrischen und beliebigen Koeffizientenmatrizen unterscheiden. Anschließend wäre $d=3$ mit allgemeinen, nicht notwendig alternierenden Koeffizientenmatrizen zu untersuchen. Die Kreuzproduktdarstellung sollte dabei in Charakteristik zwei als Negativkontrolle für das Rangziel 34 dienen.

**offen** — Die universelle Aussage, dass für jede zulässige Instanz wenigstens einer dieser Minoren nicht identisch verschwindet, bleibt aus den drei gelesenen Dateien und den hier hergeleiteten Argumenten offen.

## 8. Einordnung der neuen Ergebnisse

**hergeleitet (Prosa)** — Gegenüber Astras ursprünglichem Kegelschnitt-Argument sind die wesentlichen Erweiterungen:

- Eine Ausnahme: vollständige Injektivität derselben Matrixkombination.
- Zwei Ausnahmen: höchstens eindimensionaler Kern, daher weiterhin die volle Dimensionsschranke.
- Sechs-Stellen-Systeme: Vier Normalen auf einem glatten Kegelschnitt lassen sich stets auswählen, weshalb Fables Teilaussage $(2,1)$ folgt.
- Zwölf-Stellen-Systeme: Eine dichte Sechs-Stellen-Menge genügt für die Zielschranke.
- Kreuzproduktdarstellung: In Charakteristik zwei verhindert ein mindestens dreidimensionaler, durch $U$ erzeugter Kern die erforderliche Rangabschätzung.

**übernommen (Quelle)** — Die bisherigen Rechnerkontrollen in `m11-kontrollen.md` §5 hatten bei 1269 zulässigen Sechs-Stellen-Systemen keine Verletzung von $(2,1)$ gefunden, aber die allgemeine Herleitung offengelassen. §3 der vorliegenden Ausarbeitung schließt diese konkrete Lücke auf der Ebene der Prosa.

**offen** — Für den allgemeinen Zwölf-Stellen-Fall fehlt weiterhin der Ausschluss von Rang zwei bei Normalenverteilungen, die weder mindestens zehn Stellen auf einem glatten Kegelschnitt besitzen noch eine geeignete dichte Blockzerlegung zulassen. Auch die allgemeine Neun-Stellen-Aussage $(3,2)$ ist mit dem vorliegenden Argument nicht entschieden.

**hergeleitet (Prosa)** — Ich habe keine zusätzlichen Python-Rechnungen vorgenommen. Die neuen Aussagen beruhen ausschließlich auf den ausgeschriebenen algebraischen und geometrischen Argumenten. Es wurden keine weiteren Repo-Dateien gelesen und keine Änderungen am Repository vorgenommen. Insbesondere §3 sollte unabhängig gegengelesen werden, da er eine bislang offene Teilaussage betrifft. Die Chatfassung wurde hier vollständig in Markdown mit LaTeX-Formeln zusammengeführt; das schematische Diagramm in §6 wurde durch eine inhaltsgleiche Tabelle ersetzt. Keine neue mathematische Prüfung bei der Zusammenführung.

## 9. Abschlusstabelle

| Frage | Ergebnis | Offene Stelle |
|---|---|---|
| (1) Elf Normalen auf glattem Kegelschnitt | **hergeleitet (Prosa):** $\operatorname{rk}\rho\ge3$ | Keine im angegebenen Argument |
| Fables scharfe Instanz | **hergeleitet (Prosa):** unmittelbar erfasst | Keine zusätzliche Blockannahme nötig |
| Zehn Normalen auf glattem Kegelschnitt | **hergeleitet (Prosa):** $\operatorname{rk}\rho\ge3$ | Keine im angegebenen Argument |
| Neun Normalen auf glattem Kegelschnitt | **hergeleitet (Prosa):** $\operatorname{rk}\rho\ge2$ | Ausschluss von Rang zwei |
| Fables Teilaussage $(2,1)$ | **hergeleitet (Prosa):** allgemein $\operatorname{rk}\rho\ge3$ | Unabhängige Gegenlesung |
| Fables Kandidat 6+6 | **hergeleitet (Prosa):** Zielschranke folgt | Unabhängige Gegenlesung |
| (2) Andere $2\times2$-Darstellungen | **offen:** kein universeller Ersatz | Globale Kopplung der Restkerne |
| Andere $3\times3$-Darstellungen | **hergeleitet (Prosa):** rein lokale Verallgemeinerung unzureichend | Allgemeine Matrixkombination |
| Kreuzproduktdarstellung | **hergeleitet (Prosa):** in Char. 2 Rang höchstens 33 | Alternative Darstellung notwendig |
| Mehrere Kegelschnitte | **hergeleitet (Prosa):** direkte Summe bringt keinen zusätzlichen Ranggewinn | Nichtdiagonale Kopplung |
| (3) Exakter fehlender Schritt | **hergeleitet (Prosa):** ab drei Ausnahmen reicht die lokale Elimination nicht mehr | Nutzung der globalen Zulässigkeitsbedingungen |
| Allgemeines Ziel für $m=11,\ u=3$ | **offen** | Insbesondere unzerlegbare Lagen und verbleibende Neun-Stellen-Systeme |
