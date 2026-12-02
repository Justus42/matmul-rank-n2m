Außerhalb der Stufen, ungeprüft, kein Status.

# Spurdualität und Abflachungsdefekt

**bewiesen in Prosa · Ergebnis.** Unter der Unabhängigkeit der $M_u$ modulo $W_0$ gilt im Allgemeinen **$\dim W_0\ge 2\ell$ nicht**. Über $\mathbb F_2$ gibt es bei $m=6$ sechs exakte Blöcke mit $\dim W_0=11$. Bei $m=4,5$ über $\mathbb F_2,\mathbb F_3$ erfüllen alle verträglichen Bahnen die Schranke. Für Defekt eins gilt $\ell\le m+1$ für vollständige Abflachungen bei $m=3,4$ über $\mathbb F_2$. Bei $m=4$ gibt es einen Sechserkern mit gemeinsamem Korrekturrang eins und zwei $B_u$ vom Rang eins. Der Kern lässt sich nicht durch Rang-eins-Terme ergänzen.

**Lücke · Reichweite.** Für allgemeines $m$ bleiben die Schranken $\ell\le m$ bei Defekt null und $\ell\le m+1$ für vollständige Abflachungen bei Defekt eins offen. Alle eigenen Herleitungen und Rechnungen dieses Berichts sind ungeprüft.

## A. Exakte Blöcke

### Spurdualität und Bahnsuche

**bewiesen in Prosa · Kriterium.** Sei $V=K^3$, $U=K^m$ und seien $A_u:K^2\to V$ und $B_u:U\to K^2$ vom Rang zwei. Setze $P_u=\operatorname{im}A_u$, $Q_u=\operatorname{row}B_u$ und $F=\sum_u P_u\otimes Q_u\subset\operatorname{Hom}(U,V)$. Verwende die nicht ausgeartete Paarung $\langle C,T\rangle=\operatorname{tr}(CT)$. Dann ist
$$
\langle C,A_u X B_u\rangle=\operatorname{tr}(X B_u C A_u).
$$
Der Annullator von $\mathfrak{sl}_2=\ker\operatorname{tr}$ im Raum der Zweiermatrizen ist $K I_2$. Auswerten auf $E_{12},E_{21},E_{11}-E_{22}$ zeigt dies auch in Charakteristik zwei. Daher ist $W_0^\perp$ genau der Raum der $C$, deren Blöcke $B_u C A_u$ sämtlich skalar sind. Die Paarung mit $M_u=A_u E_{11}B_u$ liest den jeweiligen Skalar ab. Die Exaktheit der Blöcke ist die Surjektivität der gemeinsamen Auswertung nach $K^\ell$. Dual ist dies die Unabhängigkeit der $M_u$ modulo $W_0$. [Einordnung der Spurdualität](../literatur/einordnung.md) · [Literaturbericht, S. 10–11](../literatur/gemini-deep-research.pdf#page=10)

**bewiesen in Prosa · Rang aus den Ebenen allein.** Da $\operatorname{tr}(E_{11})=1$, gilt $\operatorname{Mat}_2=\mathfrak{sl}_2\oplus K E_{11}$ über jedem Körper. Also ist $F=W_0+\langle M_u\rangle$. Bei exakten Blöcken folgt
$$
\dim W_0=\dim F-\ell .
$$
Die vier Zeilen aus `Solver.forms` für das Paar $(P_u,Q_u)$ sind die Koordinaten einer Basis von $P_u\otimes Q_u$ in der Spurpaarung. Es genügt, ihren Gesamtrang zu berechnen und $\ell$ abzuziehen. Verschiedene relative Basen, die dasselbe Ebenenpaar zu exakten Blöcken ergänzen, liefern denselben Wert. Die Bahnsuche braucht daher keine zusätzliche Enumeration relativer Basen. [Ursprüngliche Suche](../blocksuche.py) · [Rangzählung](w0_suche.py)

**bewiesen in Prosa · vollständige Zählungen.** In den Zellen stehen `Dimension: Anzahl geordneter Bahnen`. Die jeweilige Stufe $m+1$ ist leer und alle Fortsetzungen davon ebenfalls. Für $m=6$ über $\mathbb F_2$ wurde ergänzend derselbe Binärtest aus dem früheren Lauf verwendet. Die Bahnen und Gleichungszeilen stammen weiter aus `blocksuche.py`. [Lauf für $4,2$](w0_m4_f2.txt) · [Lauf für $4,3$](w0_m4_f3.txt) · [Lauf für $5,2$](w0_m5_f2.txt) · [Lauf für $5,3$](w0_m5_f3.txt) · [Lauf für $6,2$](w0_m6_f2.txt) · [Binärer Stapeltest](../m5/binaertest.c)

| $(m,q)$ | $\ell=1$ | $\ell=2$ | $\ell=3$ | $\ell=4$ | $\ell=5$ | $\ell=6$ |
|---|---|---|---|---|---|---|
| $(4,2),(4,3)$, je Lauf | 3:1 | 5:1, 6:2 | 6:1, 7:3, 8:3, 9:1 | 8:3 | leer | – |
| $(5,2)$ | 3:1 | 5:1, 6:2 | 6:1, 7:3, 8:19, 9:2 | 8:3, 9:118, 10:277, 11:39 | 10:240 | leer |
| $(5,3)$ | 3:1 | 5:1, 6:2 | 6:1, 7:3, 8:19, 9:2 | 8:3, 9:118, 10:277, 11:39 | 10:390 | leer |
| $(6,2)$ | 3:1 | 5:1, 6:2 | 6:1, 7:3, 8:19, 9:8 | 8:3, 9:118, 10:496, 11:339, 12:91 | 10:240, 11:5295, 12:26520, 13:23400 | **11:30**, 12:74460 |

### Gegenbeispiel zur Dimensionsschranke

**bewiesen in Prosa · explizite Matrizen.** Jede Zahl ist eine Bitmaske mit der niederwertigsten Stelle als erster Koordinate. Die Tupel geben die Spalten von $A_u$, die Zeilen von $B_u$ und die Spalten von $C_u$ an. Alle $A_u,B_u$ haben Rang zwei. Ausmultiplizieren über $\mathbb F_2$ ergibt alle 36 Blockgleichungen $B_u C_t A_u=\delta_{tu}I_2$. Gauß-Elimination auf den 18 Matrizen $A_u X B_u$ für $X=I_2,E_{12},E_{21}$ gibt Rang elf. Mit den sechs $M_u$ ist der Rang 17. Die Nachrechnung verwendet gewöhnliche Matrixmultiplikation und Gauß-Elimination, unabhängig vom Bahntest. [Nachrechnung](zeugen.py) · [Ausgabe](zeugen_ausgabe.txt)

| $u$ | $A_u$ | $B_u$ | $C_u$ |
|---:|---|---|---|
| 1 | (2,1) | (1,2) | (26,5,0) |
| 2 | (4,1) | (1,4) | (4,4,1) |
| 3 | (2,4) | (8,16) | (16,12,16) |
| 4 | (2,7) | (32,18) | (56,36,0) |
| 5 | (4,7) | (32,12) | (32,4,32) |
| 6 | (5,6) | (24,55) | (8,4,0) |

**bewiesen in Prosa · Auswirkung.** Die Dimension $\dim W_0$ kann sogar um beliebig viel unter $2\ell$ liegen. Nimm $k$ Kopien des Beispiels in disjunkten Spaltengruppen für $B_u$ und Zeilengruppen für $C_u$ und behalte den gemeinsamen Raum $V$. Kreuzblöcke sind null und die Räume $W_0$ addieren sich direkt. Das ergibt $m=\ell=6k$ und $\dim W_0=11k$. Der Schluss über $\dim W_0\ge 2\ell$ scheitert damit an seiner unteren Rangschranke. Die Beispiele erreichen jeweils $\ell=m$.

**bewiesen in Prosa · Grenzbeispiel.** Die Familie auf S. 13 des Literaturberichts hat $m=\ell=2$ und approximiert exakte Blockprodukte, obwohl bei $m=2$ exakt höchstens ein Block möglich ist. Im Grenzübergang gehen die vollen Ränge der $B_u$ und die Beschränktheit der $C_t$ verloren. Das Beispiel zeigt die Hürde für die schärfere Aussage bei $m=2$. Seine Parameter verletzen $\ell\le m$ nicht. [Literaturbericht, S. 13](../literatur/gemini-deep-research.pdf#page=13)

### Körperunabhängige Teilschlüsse und kleine Dimensionen

**bewiesen in Prosa · gemeinsame Gerade in den $P_u$.** Für einen Nichtnullvektor $x\in\bigcap_u P_u$ setze $v_t=C_t x$. Wähle $b_u,d_u\in Q_u$ mit $b_u(v_u)=1$ und $d_u(v_u)=0$, $d_u\ne0$. Beide Formen verschwinden auf $v_t$ für $t\ne u$, also sind die $b_u$ modulo $D=\langle d_u\rangle$ unabhängig. Der Spann aller $Q_u$ ist $\langle b_u\rangle\oplus D$. Der Raum $F$ enthält $x\otimes\sum_u Q_u$ der Dimension $\ell+\dim D$. Wähle $y_u\in P_u$ ergänzend zu $x$. Das Bild von $F$ nach $(V/Kx)\otimes U^*$ enthält die beiden Familien $\bar y_u\otimes b_u$ und $\bar y_u\otimes d_u$ in disjunkten rechten Summanden. Die erste Familie ist wegen der Unabhängigkeit der $b_u$ unabhängig. Für die zweite Familie isolieren die Paarungen mit den $C_t$ den Index $u=t$. Sie sind im Quotienten wohldefiniert, weil $D$ auf sämtlichen $v_t$ verschwindet. Die Eigenpaarung $d_u(C_u y_u)$ ist ungleich null, da $B_u C_u$ auf $P_u$ ein Isomorphismus nach $K^2$ ist. Folglich ist $\dim F\ge3\ell+\dim D$ und damit $\dim W_0\ge2\ell+\dim D$.

**bewiesen in Prosa · bis zu drei Blöcke.** Fehlt eine gemeinsame Gerade und gilt $\ell\le3$, so sind es genau drei Ebenen mit unabhängigen Normalen. In dualen Koordinaten gilt $P_i=\langle e_j:j\ne i\rangle$ und
$$
F=\bigoplus_{i=1}^3 e_i\otimes\sum_{j\ne i}Q_j .
$$
Die $Q_j$ sind paarweise verschieden. Wären zwei gleich, so würde $C_t^*$ auf demselben Raum für einen Index modulo seiner Normalen Rang zwei haben und für den anderen in einer Normalengeraden landen. Somit hat jeder Summand Dimension mindestens drei. Das beweist $\dim W_0\ge2\ell$ für $\ell\le3$ auch ohne Bedingung an $m$.

**bewiesen in Prosa · vier Spalten.** Das äußere Produkt aus dem Beweis für fünf Spalten liefert $d\le3m-2\ell$ und $\ell\le\binom{d+1}{2}$ für $d=\dim\langle S_t\rangle$. Dabei sind die $Q_u\otimes K n_u$ direkt durch ihre getrennten Bilder unter $(C_t^*b\wedge f)_t$, und die Determinanten $\det(B_u s)$ auf $V^*/K n_u$ trennen die $S_t$. Für $m=4,\ell=5$ wäre $d\le2$, also $5\le3$. Damit fällt die Rang- und Pfeilunterscheidung des älteren Vier-Spalten-Beweises weg. Dieser Schluss nutzt den Raum der alternierenden Auswertungen aus dem Fünf-Spalten-Beweis. [Herleitung der beiden Ungleichungen](../m5/beweis.md#1-inzidenzen-und-rangschranken)

**bewiesen in Prosa · kürzerer Rang-drei-Ausschluss.** Ist $C_t$ bei exakten Blöcken vom Rang drei, setze $N=\ker C_t^*$ und wähle für jedes $u\ne t$ eine Nichtnullform $b_u\in Q_u\cap N$. Das ist möglich, weil $C_t^*(Q_u)\subset K n_u$. In $V\otimes N$ ist jede Ebene $P_u\otimes K b_u$ wesentlich für die Summe dieser Ebenen. Die Paarung mit $C_u$ verschwindet auf allen anderen Ebenen und auf der eigenen nicht identisch. Sei $s=\dim\langle b_u:u\ne t\rangle$. Zuerst wählt man $s$ Ebenen mit unabhängigen $b_u$, deren Summe Dimension $2s$ hat. Jede der übrigen Ebenen erhöht die Dimension um mindestens eins. Der gesamte Spann hat Dimension höchstens $3s$. Also gilt
$$
\ell-1+s\le3s,\qquad \ell-1\le2(m-3).
$$
Für fünf Spalten und sechs Blöcke entsteht sofort ein Widerspruch. Der Rang-zwei-Teil des Fünf-Spalten-Beweises bleibt anwendbar. Seine Determinanten beschränken den Eingangsgrad, und die Matrix der Kernauswertungen erzwingt drei Zweierzyklen. [Rang-zwei-Teil](../m5/beweis.md#3-rang-zwei)

**Lücke · Schluss bei größerem $m$.** Die Dimensionsformel allein liefert $\dim W_0+\ell\le3m$. Die Gegenbeispiele verhindern, hier allgemein $\dim W_0\ge2\ell$ einzusetzen. Der kürzere Rang-drei-Ausschluss lässt bei $m=6$ bereits $\ell=7$ zu. Für diesen Fall liefert auch die Determinantenrechnung keinen Ausschluss. [Grenzen des Fünf-Spalten-Beweises](../m5/beweis.md#4-projektion-und-größere-dimensionen)

## B. Defekt eins

### Vollständige gekoppelte Matrixform

**bewiesen in Prosa · Abflachung.** Streiche etwaige Nullsummanden und schreibe jeden ersten Faktor als $A_t=X_tY_t$ mit innerer Dimension $\rho_t=\operatorname{rk} A_t$. Die $B_t$ haben Größe $2\times m$, die $C_t$ Größe $m\times3$. Sei $N=\sum_t\rho_t$ und $n=6m$. Die Blockspalten von $L\in K^{n\times N}$ und die Blockzeilen von $R\in K^{N\times n}$ sind
$$
L[(i,b,k),(t,z)]=X_t[i,z]B_t[b,k],\qquad
R[(t,z),(a,h,s)]=Y_t[z,a]C_t[s,h].
$$
Die Tensoridentität ist $LR=\Pi$, mit $\Pi[(i,b,k),(a,h,s)]=\delta_{ab}\delta_{ih}\delta_{ks}$. Jeder Koeffizient erscheint genau einmal in dieser Umordnung. Somit ist sie äquivalent zur Tensoridentität. Das Rückprodukt $\Gamma=R\Pi^{-1}L$ hat den $(t,u)$-Block $Y_t B_u C_t X_u$ und ist idempotent vom Rang $n$. Bei $N=n+1$ ist $I_N-\Gamma$ ein Idempotent vom Rang eins. Schreibe es als $p q^{\mathsf T}$ mit Blockvektoren $p_t,q_t\in K^{\rho_t}$. In Charakteristik zwei stimmen die Vorzeichen überein. Dies ist Tomars Gram-Form mit der hier verwendeten Aufteilung des ersten Faktors. [Tomar, Abschnitt 4.2, Gleichungen (4.1)–(4.2)](https://arxiv.org/pdf/2610.11823#page=6) · [Konvention der Abflachung](../antwort.md#a-tensoridentität-und-exakte-rechnung)

**bewiesen in Prosa · Kopplung aller Blockgrößen.** Die vollständigen Bedingungen lauten
$$
Y_t B_u C_t X_u =\delta_{tu} I_{\rho_t}-p_tq_u^{\mathsf T},\qquad
\sum_t q_t^{\mathsf T}p_t=1,\qquad Lp=0,\qquad q^{\mathsf T}R=0 .
$$
Für $t\ne u$ ist der erste Term rechts die Nullmatrix der Größe $\rho_t\times\rho_u$. Dieselben $p_t$ und $q_u$ gelten über sämtliche Blöcke, einschließlich $1\times2$, $2\times1$ und $1\times1$. Die beiden Nullbedingungen sind die Koeffizientengleichungen
$$
\sum_t (X_t p_t)[i]B_t[b,k]=0,\qquad
\sum_t(q_t^{\mathsf T}Y_t)[a] C_t[s,h]=0 .
$$
Bei $N=n+1$ folgen die drei Zusatzbedingungen schon aus **allen** Blockgleichungen. Die quadratischen Matrizen
$$
\widehat L=\begin{bmatrix}L\\ q^{\mathsf T}\end{bmatrix},\qquad
\widehat R=\begin{bmatrix}R\Pi^{-1}&p\end{bmatrix}
$$
erfüllen dann $\widehat R\widehat L=I_N$. Die umgekehrte Produktreihenfolge ergibt $LR\Pi^{-1}=I_n$ und die drei Kopplungsbedingungen. Umgekehrt liefert die Tensoridentität bei Defekt eins diese Faktorisierung des Komplements. Die Multiplikation der Blockgleichung links mit $X_t$ und rechts mit $Y_u$ ergibt die Tomar-Form mit $A_t B_u C_t A_u$ und der Korrektur $(X_t p_t)(q_u^{\mathsf T}Y_u)$.

**bewiesen in Prosa · Rang-zwei-Kern.** Für $\rho_t=2$ wähle $X_t=A_t,Y_t=I_2$. Der auf diese Indizes beschränkte Teil erfüllt
$$
B_u C_t A_u=\delta_{tu}I_2-p_t q_u^{\mathsf T}.
\tag{K}
$$
Das ist eine gemeinsame Korrektur vom Rang höchstens eins auf der gesamten Kernmatrix. Für die Teilsumme $\sum_{\rho_t=2}q_t^{\mathsf T}p_t$ gibt es keine separate Normierung, weil die übrigen Faktoren zur vollständigen Summe beitragen. In (K) zählt $\ell$ die Rang-zwei-$A_u$. Die Eigenblöcke haben Rang mindestens eins. Entsprechend muss $B_u$ Rang eins oder zwei haben. Rang eins kann auftreten, wenn $q_u^{\mathsf T}p_u=1$.

### Endliche Suche des Kerns

**bewiesen in Prosa · Eliminierung der Korrektur.** Sei $a=\dim\langle p_t\rangle\le2$ im Kern. Wähle $a$ Indizes als Basis der $p_t$. Subtrahiere von jedem übrigen $C_t$ die entsprechende Linearkombination der Basis-$C$ und streiche die Basisindizes. Die $\ell-a$ verbleibenden Blöcke sind exakt. Für $m=3,4$ gilt somit $\ell\le m+2$. Der einzige zu suchende Fall oberhalb $m+1$ hat $\ell=m+2$ und $a=2$. Allgemein impliziert eine Schranke für exakte Blöcke dieselbe Schranke mit einem Zuschlag von höchstens zwei für (K), bei $a\le1$ mit Zuschlag eins. [Exakte Schranken für kleine $m$](../antwort.md#b-körperunabhängiger-beweisversuch)

**bewiesen in Prosa · Anker und exakte Teilfamilie.** Nummeriere die zwei Basisindizes mit $0,1$. Über $\mathbb F_2$ lässt sich $p_0=e_1,p_1=e_2$ wählen. Dazu konjugiert man alle Zweierblöcke gleichzeitig durch einen Basiswechsel auf $K^2$, mittels $A_u\mapsto A_u G^{-1}$ und $B_u\mapsto G B_u$. Schreibe für jeden übrigen Index $t$
$$
D_t=C_t-p_{t,1}C_0-p_{t,2}C_1.
$$
Dann gilt auf **allen** Kernindizes
$$
B_u D_t A_u=(\delta_{tu}-p_{t,1}\delta_{0u}-p_{t,2}\delta_{1u})I_2.
$$
Das Skript durchläuft die exakten Ebenenbahnen der $m$ übrigen Indizes und alle $D_t$, die bei den ursprünglichen Ebenenbasen fremde Nullen sowie invertierbare Eigenblöcke liefern. Eine kompatible Kernfamilie kann durch Umnummerierung und Basiswechsel in $V,U,K^2$ auf einen solchen Suchzweig gebracht werden. Diese Änderungen erhalten auch Ergänzbarkeit, da die vollständigen Gleichungen unter denselben Änderungen der Abflachungsfaktoren erhalten bleiben. [Kernsuche](defekt_eins.py)

**bewiesen in Prosa · Ankertest und lineare Systeme.** Für einen Anker mit Rang zwei bei $B_u$ müssen in festen Ebenenbasen alle nichtnullen Auswertungen $B_u^\circ D_t A_u^\circ$ dieselbe invertierbare Matrix $M$ sein, da über $\mathbb F_2$ der einzige Nichtnullskalar eins ist. Für jede Zeilenbasis $H B_u^\circ$ erzwingt dann $H M J=I_2$ die Spaltenbasis $A_u^\circ J$. Sind alle Auswertungen null, werden beide Basen frei durchlaufen. Für einen Anker mit Rang eins bei $B_u$ müssen alle Auswertungen null sein. Das Skript durchläuft alle rechten Zeilengeraden, die drei nichtnullen Koeffizientenvektoren für $B_u$ und die sechs Spaltenbasen von $P_u$. Die Skalare an den beiden Ankern bestimmen die Komponenten von $p_t$ für die übrigen Indizes. Für feste Basen sind die verbleibenden Gleichungen linear in $C_0,C_1$. In $B_u C_0 A_u+\delta_{0u}I_2$ muss Zeile zwei null sein, in $B_u C_1 A_u+\delta_{1u}I_2$ Zeile eins. Die beiden anderen Zeilen müssen gleich sein und ergeben $q_u^{\mathsf T}$. Bei einer Lösung setzt das Skript die $C_t$ aus den $D_t$ und den Ankern zusammen und multipliziert alle Blöcke nach.

**bewiesen in Prosa · Kernresultate.** Bei $m=3$ gibt es keinen Fünferkern, auch wenn $B_u$ Rang eins haben darf. Bei $m=4$ gibt es keinen Sechserkern mit ausschließlich $B_u$ vom Rang zwei. Mit Rang eins erlaubt gibt es Sechserkerne. Die vollständige Enumeration im Ergänzungslauf zählt 3.168 Kerne in den verwendeten Koordinaten. Alle haben zwei $B_u$ vom Rang eins und $\sum_{\rho_t=2}q_t^{\mathsf T}p_t=0$. Diese Zählung faktorisiert die Anker- und Basissymmetrien nicht weiter aus. In der Tabelle steht ein Beispiel. Die Kodierung entspricht der aus Teil A, für $p_u,q_u$ jeweils in zwei Koordinaten. [Lauf für $m=3$](defekt_m3_f2.txt) · [Lauf für $m=4$ ohne Rang-eins-$B_u$](defekt_m4_f2_rang_b_zwei.txt) · [Ausgabe des Beispiels](defekt_m4_f2.txt) · [Nachrechnung](zeugen_ausgabe.txt)

| $u$ | $A_u$ | $B_u$ | $C_u$ | $p_u$ | $q_u$ |
|---:|---|---|---|---:|---:|
| 1 | (4,3) | (0,15) | (8,0,10) | 1 | 1 |
| 2 | (4,3) | (15,0) | (8,4,8) | 2 | 2 |
| 3 | (2,1) | (1,2) | (2,1,0) | 0 | 0 |
| 4 | (5,1) | (1,4) | (4,4,5) | 0 | 0 |
| 5 | (4,2) | (2,10) | (8,8,10) | 0 | 1 |
| 6 | (5,3) | (12,4) | (8,4,0) | 0 | 2 |

### Ergänzung zu einer vollständigen Abflachung

**bewiesen in Prosa · notwendiger Rangtest.** Für $m=4,\ell=6$ erfordert $N=25$ noch 13 Rang-eins-Terme. Ein solcher Term hat $X=x$, $Y=y^{\mathsf T}$, $x\ne0$ und $y\ne0$. Schreibe seine Korrekturfaktoren als Skalare $p,q$. Eine mögliche Spalte von $\widehat L$ ist $(x\otimes B,q)$ mit $B\ne0$, in der oben angegebenen Indexreihenfolge. Für jeden Kernindex $i$ muss sie $B C_i x=p_i q$ erfüllen. Der zugehörige Rang-eins-Term muss eine Zeile besitzen, die $y^{\mathsf T}B_i C A_i=p q_i^{\mathsf T}$ für alle Kernindizes erfüllt. An der eigenen Spalte muss diese Zeile $y^{\mathsf T} B C x+p q=1$ liefern. Die Formeln gelten hier über $\mathbb F_2$. Nach Festlegen von $x,B,q$ ist die letzte Gleichung für jedes $y$ ein linearer Test auf dem durch die fremden Bedingungen definierten Lösungskern in $(C,p)$. Eine Linearauswertung nimmt dort den Wert eins genau dann an, wenn sie auf einem Basisvektor eins ist.

**bewiesen in Prosa · vollständiger Ausschluss bei $m=4$.** Für jeden enumerierten Kern spannt das Skript alle möglichen Spalten $(x\otimes B,q)$ auf, die den vorigen notwendigen Test bestehen. Es erhält Rang vier bei 216 Kernen, Rang sechs bei 360 Kernen und Rang zehn bei 2.592 Kernen. Jede Ergänzung müsste 13 linear unabhängige Rang-eins-Spalten enthalten, weil $\widehat L$ invertierbar ist. Kein Kern besteht diesen Rangtest. Bei $m=3$ scheitert schon der Kern. Damit folgt $\ell\le m+1$ für die vollständige Abflachung mit Defekt eins bei $m=3,4$ über $\mathbb F_2$, auch mit Rang-eins-$B_u$ im Kern. [Vollständiger Ergänzungslauf](ergaenzung_m4_f2.txt)

**Lücke · allgemeines $m$.** Die Eliminierung liefert aus einer verletzenden Familie mindestens $\ell-2$ exakte Blöcke. Nach dem Streichen nur eines Index bleibt ein gemeinsamer Korrekturanteil, wenn die $p_t$ zwei Dimensionen aufspannen. Der Sechserkern zeigt, dass dieser Rest allein in (K) bereits bei vier Spalten mit Rang-eins-$B_u$ auftreten kann. Für größere $m$ fehlt eine allgemeine Schranke für den Spann ergänzbarer Rang-eins-Spalten. Auch für (K) mit ausschließlich Rang-zwei-$B_u$ bleibt die Schranke über die gerechneten Fälle hinaus offen.

## Wiederholung der Rechnungen

**bewiesen in Prosa · Aufrufe.** Vom Verzeichnis `erkundung/abflachung-bloecke/allgemein` aus. Die Standardbibliothek genügt für alle geforderten Läufe. Der zusätzliche Lauf für $m=6$ verwendet den vorhandenen C-Stapeltest. Jeder Aufruf begrenzt die Suchzeit auf höchstens 1.790 Sekunden.

```sh
python3 -I -B w0_suche.py 4 2 > w0_m4_f2.txt
python3 -I -B w0_suche.py 4 3 > w0_m4_f3.txt
python3 -I -B w0_suche.py 5 2 > w0_m5_f2.txt
python3 -I -B w0_suche.py 5 3 > w0_m5_f3.txt
cc -std=c99 -O3 -Wall -Wextra -Werror -fPIC -shared ../m5/binaertest.c -o /tmp/bloecke-w0.so
python3 -I -B w0_suche.py 6 2 --binaertest /tmp/bloecke-w0.so > w0_m6_f2.txt
python3 -I -B defekt_eins.py 3 > defekt_m3_f2.txt
python3 -I -B defekt_eins.py 4 > defekt_m4_f2.txt
python3 -I -B defekt_eins.py 4 --rang-b-zwei > defekt_m4_f2_rang_b_zwei.txt
python3 -I -B defekt_eins.py 4 --ergaenzung > ergaenzung_m4_f2.txt
python3 -I -B zeugen.py > zeugen_ausgabe.txt
```
