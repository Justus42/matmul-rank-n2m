Außerhalb der Stufen, ungeprüft, kein Status.

# Zwei-v II — Bewegung des tiefen Diagonalkerns und die Grenze des Hasse-Ansatzes

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, fixierter Commit [`99e2a2d3adefc68c1b6feaa95f870d7c064c9df9`](https://github.com/Justus42/matmul-rank-n2m/tree/99e2a2d3adefc68c1b6feaa95f870d7c064c9df9). Auftrag `erkundung/char2-allgemein/auftrag-chatgpt-zweiv-2.md`, Blob `7068013cccd425b2a8d30a4834945a29f1c297c2`; zuerst gelesen, dann am fixierten Commit abgeglichen.

## 0. Urteil (drei Sätze)

**hergeleitet (Prosa)** — Die Bewegung liefert einen exakten Hasse-Test für das Verlassen des tiefen Normalenkerns; bei `CopyY(7)` gilt generisch sogar $\mathscr D_K=0$, gegenüber $\dim\mathscr D_K=1134>1080=2v$ am festen Wert $z=1$. **hergeleitet (Prosa)** — Der generische Nullschluss für $\ker F_K$ ist aber selbst im vollständig fehlerfreien Normalenteil falsch: In `AltS(1,1)` bleibt ein eindimensionaler solcher Kern erhalten, mit verschwindender erster und nichttrivialer zweiter Hasse-Ableitung modulo dem tiefen Kern; die vollständige rohe Brent-Lösbarkeit und die festen Profilränge werden durch exakte Polynomkoeffizientenrechnung kontrolliert. **offen** — Die gemeinsame extensive Zahlung $\dim\ker F_K\le2v-\dim\operatorname{im}F_K$ und damit die Kappe $2v+h^*$ sind nicht erreicht; gemäß Abbruchregel endet dieser Lauf ohne weiteres LP und ohne neue Verfahrensfamilie bei der bisherigen gemeinsamen Steigung $63/13$.

## 1. Rahmen und genaue Zerlegung der Restfrage

**übernommen (Quelle)** — ZV bezeichnet `chatgpt-zweiv.md`, DK und RET die beiden Diagonalkern-Berichte. Wir arbeiten durchgehend in **Charakteristik 2**, im bewegten SC/FE-Rahmen über $F=F_0(z)$. Es gelten die Bezeichnungen ZV §§1, 3, 4: konstante Rohzeilen $A_i,B_i$, $D=A_0+zB_0$, $a_i=(A_i+zB_i)/D$, $b_i=B_i/D$, $c_i=b_i+a_i b_0$; $a_0=1$, $c_0=0$. Auf $Y$ sind die $a_i$ konstant und die $c_i$ null. Die Ω-Stellen haben Roh-Rang zwei. Schreibe $q_z=q_{\rm raw}+zp$, $J=\operatorname{im}q_z$, $\pi(q_z\xi)=p\xi$, $\kappa(h)=\pi(h)+b_0h$, $\psi(h)=\kappa(h)|_\Omega$. Die vier Brent-Ausgaben (Br), die Injektivität von $q_z$, die Θ-Trennung, die c-Paar-Injektivität und die Hasse-Zugehörigkeiten aus DK/RET sind Eingänge, nicht neu formal geprüft.

**übernommen (Quelle)** — $H=\{h\in J:a_1h,a_2h\in J\}$, $W=\{h\in H:a_1h,a_2h\in H\}$, $V=H/W$, $v=\dim V$. $E=\ker(\psi|_H)$, $N=\dim E$. Der vollständige Dreieckszeugen-Kern ist der reine Diagonalraum

$$\mathscr D=\{f\in E^3:\ \sum_{i=0}^2 a_i^2 f_i=0,\ u_1(f_1)|_\Omega=u_2(f_2)|_\Omega=0,\ u_B(f_0,a_1 f_1,a_2 f_2)=0\},$$

mit $u_i(h)=\pi(a_i h)+a_i\pi(h)+c_i h$. Der zweite Fehler $w(f)=w_B(j(f))$, $j(f)=(f_0,a_1 f_1,a_2 f_2)$, hat auf Ω die Formel $\sum b_i^2 f_i$ und auf Y den Wert null. Im Koszulraum verwenden wir

$$\Delta(x,y,k)=(a_1x+a_2y,x+a_2k,y+a_1k),\qquad(x,y,k)\in H^3.$$

Es ist $\mathscr D_K=j^{-1}(\operatorname{im}\Delta)$, $\operatorname{codim}_{\mathscr D}\mathscr D_K\le h^*$ und $F_K(f)=([f_0],[k])\in V\oplus V$; die Klasse von k ist wohldefiniert. Das ist ZV §4.

**hergeleitet (Prosa)** — Setze $\mathcal L=\ker F_K$. Wir benötigen keine Wahl eines Koszul-Repräsentanten, um diesen Kern zu testen. Es gilt exakt

$$\boxed{\mathcal L=\{f\in\mathscr D:f_0\in W,\ a_1 f_1\in H,\ a_2 f_2\in H\}.}\tag{Z2-1}$$

Denn bei $[k]=0$ kann k mittels eines Koszul-Kernelements zu null gemacht werden. Die anderen beiden Koordinaten sind dann $x=a_1f_1,y=a_2f_2$; die erste Gleichung ist die Diagonalrelation. Umgekehrt liefern diese beiden Koordinaten in H und $k=0$ unmittelbar einen Koszul-Repräsentanten. Dies ist ein Äquivalenztest, keine neue Dimensionskappe.

**hergeleitet (Prosa)** — Die Restbedingung ist

$$\dim\mathcal L+\dim\operatorname{im}F_K\le 2v.\tag{Z2-2}$$

Sie kann richtig sein, auch wenn $\mathcal L\ne0$. Ein Nachweis allein für die erste Hasse-Ableitung des vollständig fehlerfreien Normalenteils kann nicht ohne Kosten auf ganz $\mathcal L$ übertragen werden. Insbesondere unterscheiden wir $\mathcal L$, $\mathcal L\cap E_0^3$ und $\mathcal L\cap E_0^3\cap\ker w$.

## 2. Die genauen ersten beiden Hasse-Gleichungen der Kette

### 2.1 Bewegte Liftdefekte

**hergeleitet (Prosa)** — Bezeichne mit $M=F^m$ den Eingaberaum und mit $\mathcal H=q_z^{-1}H$ dessen inneren Raum. Für $h=q_z\eta\in H$ und den eindeutigen Lift $q_z\zeta_j=a_j h$ seien $\eta^{[r]},\zeta_j^{[r]}$ die Hasse-Ableitungen der Eingabekoordinaten. Wir schreiben $h_{[r]}=q_z\eta^{[r]}$ (das ist ausdrücklich nicht die Hasse-Ableitung von h selbst). Es gilt bei $2=0$

$$q_z'=p,\quad a_j^{[1]}=c_j,\quad a_j^{[2]}=b_0c_j,$$

wie die Entwicklung $a_j(z+T)=a_j(z)+c_j(z)T/(1+b_0(z)T)$ zeigt. Die erste Ableitung der Liftgleichung ergibt daher

$$\boxed{q_z\zeta_j^{[1]}+a_jq_z\eta^{[1]}=u_j(h).}\tag{Z2-3}$$

Insbesondere ist die folgende Bedingung notwendig und hinreichend:

$$h_{[1]}\in H\quad\Longleftrightarrow\quad u_1(h),u_2(h)\in J.\tag{Z2-4}$$

Die rechte Seite fordert nicht, dass die beiden Fehler null sind. Die eindeutigen Lifts des abgeleiteten Eingangs sind nur dann die abgeleiteten Lifts des ursprünglichen Eingangs, wenn die Fehler selbst verschwinden.

**hergeleitet (Prosa)** — Die zweite Hasse-Ableitung liefert, ohne irgendeine Ableitungsstabilität von H zu unterstellen,

$$\begin{aligned}
q_z\zeta_j^{[2]}+a_jq_z\eta^{[2]}
 &=p\zeta_j^{[1]}+a_jp\eta^{[1]}+c_jq_z\eta^{[1]}+c_j\kappa(h).
\end{aligned}\tag{Z2-5}$$

Wenn $h_{[1]}\in H$, setze $e_j=q_z^{-1}u_j(h)$ (nach Z2-4 wohldefiniert). Dann ist $\zeta_j^{[1]}+e_j$ der Lift von $h_{[1]}$ für j. Daher erhält man den genauen zweiten Test

$$\boxed{h_{[2]}\in H\quad\Longleftrightarrow\quad u_j(h_{[1]})+p e_j+c_j\kappa(h)\in J\quad(j=1,2).}\tag{Z2-6}$$

Insbesondere ist der Term $p e_j$ nicht durch $u_j(h)\in J$ wegzudiskutieren. Die drei Summanden sind Vektoren im selben Umgebungsraum. Ein Term, der bei erster Fehlerfreiheit verschwindet, muss bei bloßer J-Zugehörigkeit nicht verschwinden.

### 2.2 Anwendung auf den vollständig fehlerfreien Normalenkern

**übernommen (Quelle)** — Setze $E_0=E\cap\ker u_1\cap\ker u_2=q_z(G_0\otimes F)$, mit konstantem Eingaberaum $G_0$ nach DK §3.2. Auf Ω gibt es die konstante Karte $\phi$ mit $q_z\xi=D\phi(\xi)$, $p\xi=B_0\phi(\xi)$. Die ersten Lifts der Eingabe $\xi\in G_0$ sind konstante lineare Karten $L_i:G_0\to F_0^m$; auf Ω haben sie die Rohwerte $A_i\phi(\xi),B_i\phi(\xi)$, auf Y sind beide Rohwerte zu denen von $\xi$ mit Faktor $a_i$ proportional. ZV (YI) liefert die Injektivität der rohen Y-Paarrestriktion auf $G_0$.

**hergeleitet (Prosa)** — Die Eingabetripel von $\mathscr D\cap E_0^3\cap\ker w$ bilden einen **konstant definierten** Raum $C_0\otimes F$. Seine Gleichungen sind nach ZV (Z0) und ZV1

$$\sum_i A_i^2\phi(\xi_i)=\sum_i B_i^2\phi(\xi_i)=0\ (\Omega),\qquad
\sum_i a_i^2(p\xi_i,q_{\rm raw}\xi_i)|_Y=0.$$

Daher verbleiben sämtliche Hasse-Ableitungen der Eingabetripel in $C_0\otimes F$. Definiere $\mathcal L_0$ als den Eingaberaum des tiefen Normalenteils $\mathcal L\cap E_0^3\cap\ker w$ in diesem konstanten Raum. Nach Z2-1 und den konstanten ersten Lifts ist die zusätzliche Bedingung für $\xi\in C_0\otimes F$ genau

$$L_1\xi_0,\ L_2\xi_0,\ L_1\xi_1,\ L_2\xi_2\in\mathcal H(z).\tag{Z2-7}$$

Für ein Tripel in $\mathcal L_0$ nenne die zugehörigen vier H-Vektoren $h_1=a_1f_0,h_2=a_2f_0,h_3=a_1f_1,h_4=a_2f_2$. Dies sind keine vier E-Vektoren; im Gegenteil ist auf Ω bei einem solchen ersten Lift $\psi(a_i f)=c_i f$.

**hergeleitet (Prosa)** — Der erste Hasse-Test von Z2-7 ist damit exakt

$$\boxed{\xi^{[1]}\in\mathcal L_0\quad\Longleftrightarrow\quad u_j(h_\ell)\in J\quad(\ell=1,2,3,4;\ j=1,2).}\tag{Z2-8}$$

Hier ist entscheidend, dass der Rest des Diagonalsystems auf $C_0$ konstant ist; es reicht deshalb, die vier zusätzlichen bewegten H-Bedingungen zu prüfen. Analog ergibt sich für $\xi,\xi^{[1]}\in\mathcal L_0$ der zweite Test durch acht Zugehörigkeiten aus Z2-6 an denselben vier H-Vektoren. Die Hasse-Rechnung benutzt die Bewegung ausdrücklich. Im Spezialwert ohne rational bewegte Eingaben sind Z2-3 bis Z2-8 keine zulässigen Schlüsse aus den dortigen Raumrängen.

**hergeleitet (Prosa)** — Die Quotientenabbildung $\xi\mapsto[\xi^{[1]}]$ von $\mathcal L_0$ nach $(C_0\otimes F)/\mathcal L_0$ ist F-linear: der Leibniz-Zusatz einer Skalarmultiplikation liegt in $\mathcal L_0$. Mit Z2-8 hat sie denselben Kern wie die gemeinsame Fehlerrestkarte $(u_j(h_\ell)\bmod J)_{\ell,j}$. Insbesondere ist deren Rang höchstens $\dim C_0-\dim\mathcal L_0$. Sie ist aber nicht notwendigerweise auf $\mathcal L_0$ injektiv (Abschnitt 4). Damit gibt es hier keine Zahlung des tiefen Kerns durch den unbenutzten Teil von $V\oplus V$. Die Zielquotienten der Restkarte und von $F_K$ sind verschieden.

**offen** — Der genaue algebraische Engpass in Z2-6/8 sind die Fehler auf den **ersten Multiplikaten**, nicht die Fehler auf E. Selbst wenn $R=\nu=0$, sind $u_j(a_i f)$, ihre Quotienten modulo J und $p q_z^{-1}u_j(a_i f)$ im Fall der J-Zugehörigkeit nicht durch diese beiden Zahlen kontrolliert. Für $h=a_i f$ mit $f\in E_0$ ist $c_j\kappa(h)|_\Omega=c_jc_i f$. Die Normalenrelation $w=0$ liefert nur $c_1^2f_1+c_2^2f_2=0$, nicht die einzelnen acht zweiten Liftbedingungen. Außerdem darf der Übergang zu $E_0^3\cap\ker w$ nicht kostenlos erfolgen. Weder Z2-8 noch eine formale Anwendung von Hasse-Ordnung zwei auf die nackte Diagonalrelation schließt diese Lücke.

### 2.3 Ein Ausschluss konstanter tiefer Schnitte bei zusätzlich generischer erster linker Zeile

**hergeleitet (Prosa)** — Folgender engerer Satz ist möglich; er ist keine Aussage über jeden beliebigen bereits fixierten SC/FE-Rahmen. Wähle die erste linke Zeile als generische konstante Linearkombination der drei ursprünglichen linken Zeilen (gegebenenfalls nach rein transzendenter Konstantenerweiterung). Dann gilt auf Ω $B_0\ne0$, und gleiche Pole $z_*=A_0/B_0$ von zwei Ω-Stellen implizieren proportional gleiche rohe $3\times2$-Formen: Wäre das Verhältnis für zwei Rang-zwei-Formen bei generischer linker Linearform $\ell$ gleich, so wäre $(\ell A)(\ell B')=(\ell A')(\ell B)$ als Polynomidentität. Da $\ell A$ und $\ell B$ unabhängige Linearformen sind, erzwingt Faktorisierung $A'=\lambda A,B'=\lambda B$. Das ist die zusätzliche Generizitätsbedingung in diesem Teilargument; die GA-Zahlen eines alten Rahmens werden nicht mit den Zahlen eines neu gewählten Rahmens vermischt.

**hergeleitet (Prosa)** — In diesem Rahmen gibt es keinen nichtnulligen **konstanten Eingangsvektor** $\xi\in G_0$ mit $q_z\xi\in W$ über $F_0(z)$. Denn dann liegen beide $a_i^2q_z\xi$ in J. Auf Ω sind diese Funktionen $A_i(z)^2\phi(\xi)/D$, wobei $A_i(z)=A_i+zB_i$; auf Y sind sie polynomiell in z. Ein möglicher Pol bei $z=z_*$ ist einfach und seine Residuenvektoren sind nur auf der jeweiligen Ω-Polgruppe getragen. Die rohe Brent-Ausgabe liefert eine konstante Linksinverse von $q_z$: extrahiere etwa die nullte linke Ausgabekomponente aus $W_{\rm out}B_0q_z\eta=e_0\otimes\eta$. Diese Formel gilt für alle z, auch bei $D(z_*)=0$, ohne Normierung durch D. Somit wäre jedes Residuum eines J-Vektors ein Element von $\operatorname{im}q_{z_*}$.

**hergeleitet (Prosa)** — Ein nichtnulliges Element von $\operatorname{im}q_{z_*}$ kann nicht auf einer Ω-Polgruppe proportionaler roher Formen getragen sein. Dort sind die drei Multiplikatoren $B_i$ Vielfache eines einzigen Koordinatenvektors, weshalb die drei Ausgaben $W_{\rm out}B_i q_{z_*}\eta$ proportional sind. Die drei Brent-Werte $e_i\otimes\eta$ sind dagegen für $\eta\ne0$ unabhängig. Folglich verschwinden alle Residuen, also auf jeder solchen Stelle $A_i(z_*)^2\phi(\xi)=0$ für i=1,2. Bei Roh-Rang zwei und $A_0(z_*)=0$ ist mindestens eines der beiden $A_i(z_*)$ nicht null. Daher $\phi(\xi)=0$ auf Ω, und c-Injektivität auf H liefert $\xi=0$.

**hergeleitet (Prosa)** — Als Folge hat $\mathcal L_0$ in diesem zusätzlich generischen Rahmen keinen nichtnulligen konstanten Eingabetripel. Denn die erste Komponente eines konstanten Tripels wäre nach Z2-1 ein konstanter E₀-Eingang in W; der Normalentest (DK, in ZV §1 übernommen) ist auf der ersten Komponentenprojektion injektiv. Insbesondere kann ein nichtnulliges rationales Tripel in $\mathcal L_0$ nicht mit *allen* seinen Hasse-Ableitungen darin verbleiben. Begründung: Beschreibe $\mathcal L_0$ als Kern einer rationalen Matrix $M(z)$ auf dem konstanten Raum $C_0$. Wären sämtliche Ableitungen von $\xi(z)$ darin, so wäre $M(z)\xi(z+T)=0$ als formale Reihenidentität, folglich $M(z)\xi(z')=0$ für eine zweite unabhängige Transzendente. Nach Nennerbeseitigung in $z'$ liegen alle konstanten Koeffizientenvektoren der nichtnulligen Polynomeingabe in $\mathcal L_0$. Das widerspricht dem Ausschluss konstanter Tripel.

**offen** — Dieser Ausschluss konstanter Schnitte ist schwächer als jede hier benötigte homogene Dimensionskappe. Eine bewegte Hyperebene $\sum_{i=0}^{k-1}z^{2i}X_i=0$ im konstanten k-dimensionalen Eingaberaum hat beispielsweise keinen nichtnulligen konstanten Vektor, ist unter erster Ableitung stabil und hat Kodimension eins bei beliebig großem k. Das ist nur ein linear-algebraischer Hinweis auf den fehlenden quantitativen Schritt, keine neue Brent-Familie. Ein uniformer, gemeinsamer Hasse-Abzug aus $2v-\dim\operatorname{im}F_K$ ist damit nicht verfügbar. Im folgenden echten Polynommodul ist bereits die erste Ableitung tatsächlich zu schwach.

## 3. CopyY: der tiefe Kern fällt generisch vollständig weg

### 3.1 Exakte Erklärung im Eingaberaum

**übernommen (Quelle)** — ZV §6.2–3 und Anhang C: Bei `CopyY(7)` ist $m=3300$. Die Ω-Seite verwendet den vollen geraden Polynomring in sechs Rohvariablen, $V_d=\operatorname{Sym}^d(x,y)$, $G_d=\operatorname{Sym}^{d-1}(x,y)$, $d=7$ hier der Polynomgrad, nicht der GA-Defekt. Für jedes M in $V_d$ gibt es drei V-Eingabespalten $(M,0),(M,1),(M,2)$ mit rohen Werten $(MA_i,MB_i)$. Die restlichen Spalten sind zwei Koeffizientenpaare aus $g\prod_i(A_i+zB_i)$ für $g\in G_d$. Auf Y sind $p_Y=0$ und $q_Y$ die unabhängige Kopie des Ω-Eingangs bei z=1. Die vollständige rohe Brent-Lösbarkeit ist in ZV Anhang C durch `badbasis=0` kontrolliert. Bei z=0 wurden $n=N=792,s=0,\delta_T=252$ gemessen; bei z=1 $n=2178,s=1638,N=792,\delta_T=1134$.

**hergeleitet (Prosa)** — Für alle z liegen die 792 konstanten V-Spalten des Indexes 0 in E₀: ihre ersten Lifts sind genau die gleich indizierten Spalten 1 und 2, auf Y wegen der bei z=1 kopierten Verhältniswerte, auf Ω wegen der rohen Multiplikationsformeln. Die H-Mitgliedschaft hat einen polynomialen linearen Lift-Test mit eindeutigen Lifts; daher ist der generische H-Rang höchstens die bei z=0 gemessene Nullität $792$. Folglich ist der generische H-Eingaberaum **exakt** der Koordinatenblock $V_d\otimes e_0$. Dasselbe gilt bei z=0. Die ersten Lifts in die Koordinatenblöcke 1 und 2 haben trivialen Schnitt mit diesem Block; deshalb ist W=0, ohne nochmals eine Semikontinuität für W anzuwenden.

**hergeleitet (Prosa)** — Mehr noch: Ist $f\in\mathscr D_K$, so ist in der zweiten Koszulkoordinate $a_1f_1=x+a_2k$ der linke Eingang im Block 1, während rechts nur die Blöcke 0 und 2 auftreten. Die drei Blöcke sind unabhängig, weil $q_z$ injektiv ist. Somit $f_1=x=k=0$, in der dritten Koordinate ebenso $f_2=y=0$ und schließlich $f_0=0$. Das liefert die neue, familienbezogene Aussage

$$\boxed{\mathscr D_K=0\quad\text{für CopyY(7) generisch und bei }z=0.}\tag{CY0}$$

Der Grund ist nicht eine allgemeine Injektivität von $F_K$, sondern die Verkleinerung der **Domäne** H zu einem konstanten Koordinatenblock. Das generische H wird hier durch die Spezialisierung bei einem anderen Wert vollständig bestimmt; allein die Brent-Ausgaben am Wert z=1 leisten dies nicht.

### 3.2 Der Gegenwert z=1: genaue Restkosten

**hergeleitet (Prosa)** — Am Wert z=1 schreibe $C_i=A_i+B_i$, $X_i=C_i^2$, $Y_i=B_i^2$. Diese sechs Quadratvariablen sind unabhängig. Sei $R_j$ der Raum homogener Polynome vom Grad j in ihnen, $\dim R_j=\binom{j+5}{5}$. Die Kopie auf Y erfüllt dieselben Multiplikationsgleichungen wie Ω, und $p_Y=0$. In der symbolischen Auswertung haben wir

$$H=C_0\left(R_d+\sum_{i<j}C_i C_j R_{d-1}\right),\qquad E=C_0R_d.$$

Die Inklusion von rechts in H folgt durch Multiplikation mit $a_k$: dreifache Produkte sind entweder der G-Dreifachterm oder ein Quadrat mal eine V-Spalte. Alle angegebenen Paritätsklassen sind unabhängig; damit stimmt die Dimension mit der in ZV gemessenen H-Dimension überein. E enthält die erste V-Spaltenfamilie und deren Dimension ist N. Die vollständig fehlerfreien Diagonaltripel $f_i=C_0M_i$, $M_i\in R_d$, sind genau die gewöhnlichen Syzygien der drei unabhängigen Variablen $X_0,X_1,X_2$. Sie besitzen die Koszul-Darstellung

$$M_0=X_1g_2+X_2g_1,\quad M_1=X_0g_2+X_2g_0,\quad M_2=X_0g_1+X_1g_0,\quad g_i\in R_{d-1}.$$

Hier und unten werden die Kopiewerte auf Y mitgemeint; Gleichungen in der Ω-Polynomschreibweise werden durch dieselben Kopiewerte auf Y erfüllt. Der Koszul-Kern hat Dimension $\dim R_{d-2}$ (die gemeinsame Multiplikation der drei $X_i$). Die gemessene Nullität ist daher $3\dim R_{d-1}-\dim R_{d-2}=1134$.

**hergeleitet (Prosa)** — Wähle $x=C_0^2C_1g_2,y=C_0^2C_2g_1,k=C_0C_1C_2g_0$, alle in H. Direktes Einsetzen in Δ ergibt $j(f)$. Somit $\mathscr D_K=\mathscr D$ bei z=1. Nach Z2-1 ist ein solches Tripel genau dann tief, wenn $X_0$ alle drei $M_i$ teilt: aus der H-Mitgliedschaft von $a_if_i=C_i M_i$ (und für i=0 aus $a_1 f_0\in H$) folgt die Teilbarkeit durch $C_0$ im Polynomring; für gerade M ist sie äquivalent zur Teilbarkeit durch $X_0$. Umgekehrt liefert $M_i=X_0h_i$ die Zugehörigkeiten in Z2-1, denn $C_0^3 h_i$ hat alle zweiten Multiplikate im J-Raum. Die tiefe Nullität ist daher $3\dim R_{d-2}-\dim R_{d-3}$.

**hergeleitet (Prosa)** — Der Normalenteil des tiefen Kerns fordert zusätzlich $\sum Y_i M_i=0$. Für die beiden Zeilen X,Y ist der polynomiale Normalenkern durch ihren Kreuzproduktvektor erzeugt: im Bruchkörper ist dies die einzige Richtung, und die drei Minoren haben ggT eins im Polynomring, also ist der gemeinsame Faktor polynomiell. Für die tiefen Tripel $M_i=X_0h_i$ liegt der Faktor der $h_i$ in $R_{d-3}$. Bei d=7 gilt $\dim R_{d-1}=462$, $\dim R_{d-2}=252$, $\dim R_{d-3}=126$. Damit erhalten wir folgende exakte neue Tabelle, unabhängig durch die Koeffizientenrechnung im Anhang bestätigt:

| CopyY(7) | z=1, fest | z=0, fest | generisch |
|---|---:|---:|---:|
| v | 540 | 792 | 792 |
| $\dim\mathscr D$ | 1134 | 252 | nicht erneut berechnet |
| $\dim\mathscr D_K$ | 1134 | 0 | 0 |
| $\dim\ker F_K$ | 630 | 0 | 0 |
| $\dim\operatorname{im}F_K$ | 504 | 0 | 0 |
| tiefer Normalenteil | 126 | 0 | 0 |
| $2v-\dim\operatorname{im}F_K$ | 576 | 1584 | 1584 |

**hergeleitet (Prosa)** — Die eigentliche Restkappe Z2-2 ist also bei z=1 um genau 54 Dimensionen verletzt; bei z=0 und generisch ist sie erfüllt. CY0 darf nicht am Sprungwert z=1 verwendet werden. Die Hasse-Tests aus §2 setzen rationale Identitäten für die Liftgleichungen voraus; eine Lösung nur nach Einsetzen von z=1 besitzt keinen dadurch definierten Jet. Das Beispiel zeigt exakt, an welcher Stelle die Semikontinuität im generischen Beweis verwendet wird. Es ist nicht erforderlich, eine nichttriviale Ableitung eines am Spezialwert gewählten Basisvektors zu fingieren.

## 4. AltS: der tiefe Kern muss auch generisch nicht verschwinden

### 4.1 Die gemeinsame Roh-Normalenrichtung im Bigrad

**übernommen (Quelle)** — Die geschlossene `AltS(a,b)`-Formel und die beiden getrennten Roh-Liftfamilien stammen aus ZV §3.3/5. Für die nachfolgende Kontrolle wird außerdem die im selben Chat bereits vorliegende Bauvorschrift der dort zitierten Antigravity-Messung, §3 (einschließlich der Y-Auswertung der beiden Bigrade), benutzt; diese Datei wurde in diesem Lauf nicht erneut geöffnet. Es sei $G=\operatorname{Sym}^a(x)\otimes\operatorname{Sym}^b(y)$, $t=\dim G$, $V_b=xG+yG$ in der Bedeutung des vollen direkten Bigrads $(a+1,b)\oplus(a,b+1)$, mit $x_i=A_i^2,y_i=B_i^2$. Schreibe $C_i=A_i+zB_i$, $Q_i=C_i^2=x_i+z^2y_i$, $D=C_0$. Die Ω-V-Spalten sind $MC_i$ für $M\in V_b$ und die beiden zusätzlichen Spalten je g repräsentieren gemeinsam $gC_0C_1C_2$. Auf Y ersetzt die Bauvorschrift im x-Bigrad $x\mapsto\alpha^2,y\mapsto u$ und im y-Bigrad $x\mapsto u,y\mapsto\alpha^2$, wo $\alpha$ der unnormierte linke Rang-eins-Vektor ist (nicht die normierten $a_i$). Die zwei rohen Koeffizientenpaare der G-Spalten benutzen entsprechend die beiden unabhängigen Y-Skalarkanäle. In der folgenden Herleitung bezeichnet $V_b$ einen Polynomraum, nicht $V=H/W$.

**hergeleitet (Prosa)** — Aus der Bauvorschrift folgen die folgenden Inklusionen im gemeinsamen Ω-/Y-Eingaberaum, geschrieben mit ihren Ω-Polynomen:

$$C_0 V_b\subset E_0,\qquad C_0 C_i C_j G\subset H\ (i<j),\qquad C_0^2 C_i G\subset W\ (i=0,1,2).\tag{AS1}$$

Die erste Inklusion benutzt die konstanten Liftspalten $MC_i$. Für die zweite liefern die Multiplikationen mit $a_k$ entweder das Dreifachprodukt oder einen wiederholten Index, also $Q_i g C_j$ aus den V-Spalten. Auf Y hat jede dieser Darstellungen denselben Wert: im x-Kanal ist $x_i g$ unter der Auswertung $\alpha_i^2$ mal dem g-Wert, im y-Kanal ebenso $y_i g$. Der Dreifachterm hat den entsprechenden Wert $\alpha_0\alpha_1\alpha_2$ mal der gemeinsamen Kanal-Kombination. Die dritte Inklusion folgt durch Multiplikation in die zweite bzw. in die erste, falls ein Index wiederholt ist. Insbesondere $C_0Q_0G\subset E_0\cap W$.

**hergeleitet (Prosa)** — Die bekannte geschlossene Formel ist $N=v=t(2+2/(a+1)+2/(b+1))$, $s=B=3t$, $h^*=0$, $\delta_T=3t$. Für die hier neue exakte Kernbeschreibung gilt unter dieser Formel (und in der polynomial treuen Realisierung) $E=E_0=C_0 V_b$. Alle Diagonaltripel sind von der Form $f_i=C_0 M_i$ mit

$$M_0=Q_1g_2+Q_2g_1,\quad M_1=Q_0g_2+Q_2g_0,\quad M_2=Q_0g_1+Q_1g_0,\quad g_i\in G.\tag{AS2}$$

Diese Tripel erfüllen die vollständigen Diagonalbedingungen: Auf Ω gilt die quadratische Koszulrelation, die ersten Fehler sind null; auf Y verschwindet die Relation getrennt in beiden Kanälen auch für die p-Rohwerte, daher auch $u_B|_Y$. Die Abbildung aus $G^3$ ist injektiv. Ein Koszul-Kernelement hätte $g_i=Q_i h$ mit einem gemeinsamen Polynom h, da die drei $Q_i$ unabhängige Linearformen in den Quadratvariablen sind. Für $z\ne0$ hat $Q_i h$ mindestens zwei x-Bigrade, wenn h nicht null ist: Multiplikation mit $x_i$ erhöht den maximalen x-Grad, Multiplikation mit $z^2y_i$ lässt den minimalen x-Grad bestehen. Beides kann am jeweiligen Extrem nicht durch einen anderen Term weggehoben werden. Also h=0. Die Dimension ist folglich $3t$, und nach der geschlossenen Formel wird der ganze Diagonalkern erfasst. Die gleiche Koszul-Repräsentation mit $x=C_0^2 C_1g_2,y=C_0^2 C_2g_1,k=C_0C_1C_2g_0$ wie in §3.2 zeigt $\mathscr D_K=\mathscr D$ sogar unmittelbar aus AS1–2.

**hergeleitet (Prosa)** — Jetzt lässt sich Z2-1 exakt auswerten. Weil sämtliche Ω-Eingabefunktionen Polynome sind, muss jeder H-Vektor durch $C_0$ teilbar sein: $a_1h$ ist ein Polynom, und $C_0,C_1$ sind teilerfremd. Bei den Tripeln AS2 verlangt Z2-1 daher, dass $Q_0=C_0^2$ jedes der drei geraden Polynome $M_i$ teilt. Für i=0 wird dabei $a_1 f_0\in H$ benutzt. Geradheit bedeutet hier, dass die Polynome im Ring der sechs Quadratvariablen liegen; im linear transformierten System $C,B$ ist die Teilbarkeit durch $C_0$ für solche Polynome äquivalent zur Teilbarkeit durch $Q_0$. Umgekehrt müssen die drei Quotienten $h_i=M_i/Q_0$ im Bigrad G liegen: Aus $M_i\in V_b$ und den beiden extremen x-Graden bei Multiplikation mit $Q_0=x_0+z^2y_0$ folgt, dass der Quotient nur den x-Grad a haben kann. Somit ist die tiefe Bedingung äquivalent zu

$$M_i=Q_0 h_i,\qquad h_i\in G,\qquad \sum_i x_i h_i=\sum_i y_i h_i=0.\tag{AS3}$$

Die letzten beiden Gleichungen folgen aus der Diagonalrelation durch Trennung der beiden Bigrade. Umgekehrt liefern sie ein Tripel aus AS2 mit $g_0=0,g_2=h_1,g_1=h_2$ und $f_i=C_0^3h_i\in W$ nach AS1. Also liegt es im tiefen Kern. Der zweite Fehler ist null: auf Ω folgt dies aus $\sum y_i h_i=0$, auf Y aus den proportionalen ersten Lifts und der verschwindenden p-Relation. Daher liegt der ganze so beschriebene Kern im vollständig fehlerfreien Normalenteil.

**hergeleitet (Prosa)** — Die polynomiale Lösungsmenge der beiden Zeilen x,y besteht aus

$$ (h_0,h_1,h_2)=(x\times y)\,g,\qquad g\in\operatorname{Sym}^{a-1}(x)\otimes\operatorname{Sym}^{b-1}(y).\tag{AS4}$$

Im Bruchkörper ist die Lösungsrichtung eindeutig. Der gemeinsame Faktor ist polynomiell, da die drei Minoren ggT eins haben (zum Beispiel ist $x_1y_2+x_2y_1$ als primitives lineares Polynom in $x_1$ irreduzibel und teilt den nicht von $x_1$ abhängigen zweiten Minor nicht). Mit den Bigraden folgt der angegebene Grad. Das liefert die neue Formel, unter der geschlossenen polynomial treuen AltS-Realisierung,

$$\boxed{\dim\ker F_K=\dim(\ker F_K\cap E_0^3\cap\ker w)=\binom{a+1}{2}\binom{b+1}{2}.}\tag{AS5}$$

Bei $a=0$ oder $b=0$ wird die entsprechende Dimension als null gelesen. Diese allgemeine Formel benutzt die aus der Quelle übernommene geschlossene Profilbeschreibung; für (1,1) wird sie im nächsten Abschnitt zusätzlich mit den tatsächlich ausgeführten Rangtests und den generischen Inklusionen abgesichert.

### 4.2 AltS(1,1): ein konkreter bewegter Hasse-Test

**hergeleitet (Prosa)** — Wähle $a=b=1$ und $g=1$ in AS4. Setze $h=x\times y$. Die drei Eingabekomponenten des Tripels AS3 sind

$$\xi_i(z)=X_0(h_i)+z^2Y_0(h_i),$$

wobei $X_0$ und $Y_0$ die konstanten V-Eingabekarten für die Monome $x_0h_i$ bzw. $y_0h_i$ mit Spaltenindex 0 bezeichnen. Das sind lineare Karten in den ursprünglichen Eingaberaum; die beiden Bigrade liegen in getrennten Koordinatenblöcken. Die Ω-Werte des Tripels sind $C_0Q_0h_i$. Durch AS1–4 liegt es in $\mathcal L_0$ und ist nicht null. Dies ist eine rationale Identität in z, keine aus dem festen Wert rekonstruierte Ableitung.

**hergeleitet (Prosa)** — Bei $2=0$ gilt exakt

$$\xi^{[1]}=0,\qquad (\xi^{[2]})_i=Y_0(h_i).\tag{AS6}$$

Die zweite Ableitung bleibt im konstanten Normaleneingaberaum $C_0\otimes F$ (die beiden Roh-Normalenrelationen und die Y-Gleichungen sind konstant), aber nicht in $\mathcal L_0$: Ihre Quadratkomponenten sind $y_0h_i$ und nicht alle durch $Q_0$ teilbar. Schon der nichtnullige $h_0=x_1 y_2+x_2 y_1$ ist unabhängig von $x_0,y_0$, und $x_0+z^2y_0$ teilt $y_0h_0$ nicht. Die erste Hasse-Restkarte aus Z2-8 hat hier folglich einen nichtnulligen Kern; die zweite Hasse-Ordnung entdeckt genau einen Ausstieg. Das ist eine explizite Verwirklichung der im allgemeinen Liftargument verbleibenden inseparablen Bewegung. Insbesondere wäre eine allgemeine Injektivität von $F_K$ oder der ersten Hasse-Restkarte auf dem tiefen Normalenteil falsch.

**hergeleitet (Prosa)** — Zur Absicherung dieses Beispiels wurde die polynomiale Roh-Brent-Lösbarkeit von `AltS(1,1)` neu exakt gerechnet. Der Test aus ZV Anhang B/C wird auf die zwei Bigrade angewandt, mit sechs unabhängigen Ω-Variablen, auf Y mit den drei linken Variablen, drei unabhängigen u-Variablen, zwei rohen rechten Rang-eins-Faktoren und vier unabhängigen Koeffizientenkanälen. Alle Relationen der $12m$ rohen Zeilenfunktionen werden auf die gewünschten $3m$-dimensionalen Brent-Zielwerte getestet. Ergebnis `m=126, brank=930, badbasis=0`. Wie in ZV §6.2 erlaubt dies über einem geeigneten unendlichen Körper eine endliche, polynomial treue Auswertung mit vollständiger Brent-Ausgabe: Die zulässigen Punkte auf den beiden Parameterräumen enthalten jeweils eine nichtleere offene Menge und spannen daher den relevanten Koeffizientenraum auf. Die Auswahl kann zugleich die endlich vielen für die Raumtests benutzten Polynome injektiv auswerten und SC sowie paarweise verschiedene a-Punkte bei z=1 erhalten. Das sichert FE auch generisch. Keine konkrete Liste von Faktoren oder Gamma-Koeffizienten wird behauptet.

**hergeleitet (Prosa)** — Der neue feste Koeffiziententest bei z=1 ergibt $(n,s,v,N,\delta_T)=(63,27,36,36,27)$, $\dim\mathscr D_K=27,\dim\ker F_K=1,\dim\operatorname{im}F_K=26$, Normalenteil des tiefen Kerns 1. Diese Werte gelten für die polynomial treue Realisierung auch generisch: AS1 liefert unabhängig von z die unteren Dimensionen $N+3t$ für H und $3t$ für W (die Paritätsklassen der angegebenen Produkte sind auf Ω unabhängig), N für E₀, und AS2 liefert $3t$ für $\mathscr D$. Die eindeutigen Liftgleichungen dieser Räume sind polynomial nach Nennerbeseitigung; ihre generischen Nullitäten sind höchstens die bei z=1 gemessenen Nullitäten. Die unteren Schranken stimmen sämtlich mit diesen Zahlen überein. Somit ist die Formel AS5 in diesem Fall nicht bloß eine Hochrechnung aus einer kleinen Messung. Ihre neue allgemeine Folgerung für alle a,b bleibt an die geschlossene Profilformel gebunden, soweit keine eigene Realisierung nachgerechnet wurde.

### 4.3 Vergleich mit der Zielkappe

**hergeleitet (Prosa)** — Unter der geschlossenen AltS-Formel gilt für alle a,b: $\dim\mathscr D_K=3t<2v$, obwohl AS5 für a,b≥1 positiv ist. Die gemeinsame Randreserve zahlt hier den tiefen Kern: $\dim\operatorname{im}F_K=3t-\dim\ker F_K$, also ist $2v-\dim\operatorname{im}F_K-\dim\ker F_K=2v-3t>0$. Für (1,1) beträgt die Reserve $72-26=46$ bei tiefem Kern 1, und die Kappe ist um 45 Dimensionen unterschritten. Die Beispiele (0,0), (1,0), (2,0) aus ZV haben nach AS5 einen trivialen tiefen Kern; die allgemeine Nullhypothese darf nicht aus ihnen extrapoliert werden.

**hergeleitet (Prosa)** — Kontrolle aller neuen Aussagen: Z2-1 und AS5 sind exakte Kerntests, keine universelle Nullforderung. Bei CopyY(7), z=1, liefert Z2-1 tatsächlich 630 und nicht null, CY0 ist dort verletzt; Z2-3–8 und der konstante Schnitt-Ausschluss aus §2.3 betreffen dagegen den rationalen Rahmen und sind am fest eingesetzten z=1 unanwendbar. Bei CopyY, z=0, und generisch sind die betreffenden tiefen Räume null. Bei AltS bleibt die allgemeine Dimensionskappe verträglich, Z2-8 hat jedoch gerade den in AS6 angegebenen nichttrivialen Kern; der zweite Test entdeckt den Austritt. Der Ausschluss konstanter tiefer Schnitte ist in diesem polynomialen Modell zusätzlich direkt sichtbar, denn ein konstantes, nichtnulliges $M_i$ kann nicht durch alle $Q_0(z)$ teilbar sein. AS5/6 sind familienbezogen und werden nicht auf CopyY übertragen.

## 5. Abbruch und präzise verbleibende Restlücke

**offen** — Die Restbedingung Z2-2 ist nicht hergeleitet. Insbesondere reicht es nicht, aus der Bewegung nachzuweisen, dass jeder tiefe Normaleneingang irgendwann bei einer Hasse-Ableitung die Kette verlässt: Der jeweils benötigte Austritt muss eine unabhängige **freie** Dimension im Ziel $V\oplus V$ bezahlen, und die erste Ableitung kann im tiefen Kern vollständig verschwinden. Bei höheren Ableitungen enthält der genaue Liftdefekt Z2-6 zusätzlich den nicht kontrollierten Term $p q_z^{-1}u_j(h)$ und Fehler auf den tieferen H-Vektoren. Die Hasse-Restkarte lebt zudem im Quotienten des konstanten Normaleneingaberaums, nicht im Koker von $F_K$. Es fehlt eine lineare Rangkopplung, die diese beiden Quotienten gemeinsam abrechnet und zugleich die nicht vollständig fehlerfreien Tripel erfasst. Ein bloßer Ausschluss konstanter Tripel oder eine weitere getrennte obere Kappe für $\ker w$ ist hierfür unzureichend.

**übernommen (Quelle)** — Nach ZV §2 reicht $\delta_T\le2v+h^*$ für $25x\ge6m$ und damit $125r\ge606m$. Keine der neuen Identitäten wird als diese homogene Zeile in das GA-LP eingefügt: Sie ist nicht daraus hergeleitet. Der bereits vorliegende RET-Weg zu $63/13$ ist von dieser Restlücke unabhängig. Dieser Bericht beansprucht keinen neuen Steigungswert und keine formale Abnahme der alten Eingänge.

**hergeleitet (Prosa)** — Gemäß Abbruchregel keine weiteren Familien, kein neues LP, kein Lean-Lauf. Die neuen Rechnungen betreffen ausschließlich die verlangten CopyY- und AltS-Kontrollen und die neuen Kernformeln CY0, AS5. Die Gegenprobe erklärt, warum CopyY generisch scheitert, und widerlegt zugleich die stärkere allgemeine Behauptung, dass der tiefe Kern durch die Bewegung stets verschwinde. Die Entscheidung über den vorhandenen Wert $63/13$ kann deshalb unabhängig von einer hypothetischen weiteren Verbesserung getroffen werden.

## 6. Lesestand

**übernommen (Quelle)** — Fixierte Blobs:

| Datei | Umfang | Blob |
|---|---|---|
| `erkundung/char2-allgemein/auftrag-chatgpt-zweiv-2.md` | ganz, zuerst | `7068013cccd425b2a8d30a4834945a29f1c297c2` |
| `CLAUDE.md` | ganz | `a50ce44b9114b81d01f26ba003c4298376d18aed` |
| `erkundung/char2-allgemein/chatgpt-zweiv.md` | ganz, Anhänge eingeschlossen | `5a02c9dbc5c2437ba20363ec159bbcc2be30cecc` |
| `erkundung/char2-allgemein/chatgpt-diagonalkern.md` | §3 | `ddfcede5f4d1b3de4813a3bbb5c1fe45addffdb8` |
| `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` | §2, relevante frühere blob-identische Lesung aus demselben Chat | `b6e601de27077ed8a4542b0765b27a37b2eb5695` |

**hergeleitet (Prosa)** — Die lokale Kopie von ZV ist mittels `git hash-object` mit dem genannten Blob abgeglichen; der für die Rechnung benutzte Python-Code aus ZV Anhang C stimmt zeichengetreu bis auf abschließenden Leerraum mit der dortigen Vorlage überein. Für die AltS-Kontrolle werden die bereits im selben Chat vorhandenen Baugleichungen der Antigravity-Messung verwendet, keine neue Datei außerhalb der Liste geöffnet. Keine Datei der Sperrliste geöffnet, keine Repository-Änderung, keine Subagenten, kein Fremdmodell. Alle neuen Rechnungen sind GF(2)-Koeffizientenrechnungen, keine erneute 81-Verfahren-Messung; die Existenzargumente für Auswertungen sind Prosa, nicht die Ausgabe endlicher Faktoren. Der Ausschluss konstanter Schnitte aus §2.3 ist eine zusätzliche bedingte Beobachtung mit ausdrücklich stärkerer Generizitätsvoraussetzung. Unabhängige Gegenlesung der neuen Rechnungen und Herleitungen steht aus.

## Anhang: ausgeführte neue Koeffiziententests

**hergeleitet (Prosa)** — Die folgenden Änderungen sind auf den vollständigen Python-Code aus ZV Anhang C anzuwenden, den man als `zv_copy.py` speichert. Sie berechnen die im alten Lauf nicht erhobenen neuen Größen $\dim\mathscr D_K,\dim\ker F_K,\dim(\ker F_K\cap\ker w)$ exakt über GF(2). Die Zeile `deepcols` benutzt Z2-1; `DKcols` ist die Koszul-Abbildung auf H³ in Eingabekoordinaten, `wc` berechnet den Ω-Teil des zweiten Fehlers nach Beseitigung des gemeinsamen Nenners. Alle Quotienten werden durch XOR-Elimination berechnet. Die schon vorhandene rohe Brent-Rechnung für CopyY wird nicht wiederholt; sie ist unverändert. Für AltS wird dieselbe Ausgabetestmethode auf die Bigrad-Konstruktion angewandt.

### A.1 CopyY — ausführbare Erweiterung der Vorlage

```python
from pathlib import Path
src=Path('zv_copy.py').read_text()
assert 'dT=len(elim(cols)[1])' in src
extra=''' Dker=elim(cols)[1]
 def residue(basis):
  bb,_=elim(basis)
  def proj(x):
   r=0
   while x:
    k=x.bit_length()-1
    if k in bb:x^=bb[k][0]
    else:r^=1<<k;x^=1<<k
   return r
  return proj
 PH,PW=residue(H),residue(W)
 H1=[toq(apply(qA[1],h)) for h in H];H2=[toq(apply(qA[2],h)) for h in H]
 assert all(a is not None for a in H1+H2)
 DKcols=[a^(h<<m) for h,a in zip(H,H1)]+[a^(h<<(2*m)) for h,a in zip(H,H2)]+[(b<<m)^(a<<(2*m)) for a,b in zip(H1,H2)]
 PJ=residue(DKcols)
 jcols=E+[h<<m for h in lift[1]]+[h<<(2*m) for h in lift[2]]
 kd=[apply(Dker,h) for h in elim([PJ(apply(jcols,b)) for b in Dker])[1]]
 deepcols=[PW(h) for h in E]+[PH(h)<<m for h in lift[1]]+[PH(h)<<(2*m) for h in lift[2]]
 deep=[apply(kd,h) for h in elim([apply(deepcols,b) for b in kd])[1]]
 wc=[ring.part(A(A(qi,i+3),i+3),0) for i in range(3) for qi in qE]
 norm=len(elim([apply(wc,b) for b in deep])[1])
 print('NEW',d,n,s,v,N,dT,'D_K',len(kd),'kerFK',len(deep),'imFK',len(kd)-len(deep),'normal-deep',norm,flush=True)
'''
src=src.replace(' dT=len(elim(cols)[1])',' dT=len(elim(cols)[1])\n'+extra)
src=src[:src.index(' raw=[];target=[]',src.index(' print(\'NEW\''))]+"\nif __name__=='__main__':\n poly(7,True,True)\n"
Path('zv2copy1.py').write_text(src)
Path('zv2copy0.py').write_text(src.replace(' Q=[x^y for x,y in zip(q,p)]\n def L(c,i):return A(c,i)^A(c,i+3)',' Q=q\n def L(c,i):return A(c,i)^A(ring.part(c,1),i+3)'))
```

**hergeleitet (Prosa)** — Als `zv2patch.py` speichern; ausführen mit `python zv2patch.py`, danach `python zv2copy1.py` und `python zv2copy0.py`. Rohausgabe:

```text
NEW 7 2178 1638 540 792 1134 D_K 1134 kerFK 630 imFK 504 normal-deep 126
NEW 7 792 0 792 792 252 D_K 0 kerFK 0 imFK 0 normal-deep 0
```

### A.2 AltS(1,1) — neue vollständige Roh-Brent- und Kernrechnung

**hergeleitet (Prosa)** — Der Code importiert ausschließlich die elementaren GF(2)-Hilfsfunktionen aus der abgeglichenen ZV-Vorlage `zv_copy.py`. Das Modul hat im Ω-Teil sechs Variablen und im Y-Teil zwölf Variablen; die Tags trennen beide Parameterräume. Die vier Y-Koeffizientenkanäle liegen an den Exponentenpositionen 8–11, die beiden Rang-eins-Rechtsfaktoren an Positionen 6–7. Bei der Profilrechnung wird auf Y direkt der gemeinsame rechte Faktor gekürzt (Multiplikation mit der linken v-Koordinate), nicht die Ω-Scherung auf den Y-Variablen durchgeführt. Der Profilteil ist am festen z=1 berechnet; die Übertragung auf den generischen Kern erfolgt durch AS1–6, nicht durch einen numerischen Scherwerttest.

```python
# GF(2) polynomial rows for AltS, followed by full Brent target test.
from itertools import product
from math import comb
from pathlib import Path
# use exact bitset Gaussian elimination from ZV Appendix C
# included in report as imports from the extracted old code
from zv_copy import mon3, xors, elim, bits, apply

class Ring:
 def __init__(self):self.ind={};self.mon=[]
 def bit(self,e):
  if e not in self.ind:self.ind[e]=len(self.mon);self.mon.append(e)
  return 1<<self.ind[e]
 def atom(self,tag,e,inds=()):
  e=list(e)
  for i in inds:e[i]+=1
  return self.bit((tag,*e))
 def mul(self,p,i):
  return xors(self.atom(tag,e,[i]) for k in bits(p) for tag,*e in [self.mon[k]])
 def part(self,p,tag):return xors(1<<k for k in bits(p) if self.mon[k][0]==tag)
 def raw(self,f,i,l):
  r=0
  for k in bits(f):
   tag,*e=self.mon[k]
   r^=self.atom(tag,e, [i+3*l] if tag==0 else [i,6+l])
  return r

def build(a,b):
 R=Ring();p=[];q=[]
 def mons(a,b):return list(product(mon3(a),mon3(b)))
 def omega(ma,mb,inds=()):return R.atom(0,[2*i for i in (*ma,*mb)],inds)
 def y(ma,mb,which,inds=(),k=0):
  e=([2*i for i in ma]+list(mb)) if which==0 else ([2*i for i in mb]+list(ma))
  return R.atom(1,e+[0]*6,[*inds,8+2*which+k])
 for which,deg in enumerate([(a+1,b),(a,b+1)]):
  for ma,mb in mons(*deg):
   for i in range(3):
    q.append(omega(ma,mb,[i])^y(ma,mb,which,[i],0))
    p.append(omega(ma,mb,[3+i])^y(ma,mb,which,[i],1))
 for ma,mb in mons(a,b):
  co=[0]*4
  for flags in product(range(2),repeat=3):
   co[sum(flags)]^=omega(ma,mb,[i+3*f for i,f in enumerate(flags)])
  for which in range(2):
   q.append(co[2*which]^y(ma,mb,which,[0,1,2],0))
   p.append(co[2*which+1]^y(ma,mb,which,[0,1,2],1))
 return R,p,q

def test(a,b):
 R,p,q=build(a,b);m=len(p)
 raw=[];target=[]
 for i in range(3):
  for l in range(2):
   for k,arr in enumerate([p,q]):
    for j,c in enumerate(arr):
     raw.append(R.raw(c,i,l));target.append(1<<(i*m+j) if l==k else 0)
 br,ker=elim(raw);bad=sum(bool(apply(target,b)) for b in ker)
 print('AltS raw',a,b,'m',m,'brank',len(br),'badbasis',bad)
 assert bad==0
from zv_copy import coords
def profile(a,b):
 ring,p,q=build(a,b)
 m=len(q)
 A=lambda c,i:ring.mul(c,i)
 Q=[x^y for x,y in zip(q,p)]
 def L(c,i):return A(c,i)^A(ring.part(c,0),i+3)
 qA=[[L(c,i) for c in Q] for i in range(3)]
 bas0,ker0=elim(qA[0]);assert not ker0
 def inner(basis):
  hq=[[apply(qA[i],h) for h in basis] for i in range(3)]
  bb,_=elim(hq[0]);
  def proj(x):
   r=0
   while x:
    k=x.bit_length()-1
    if k in bb:x^=bb[k][0]
    else:r^=1<<k;x^=1<<k
   return r
  shift=len(ring.mon)+1
  cols=[proj(hq[1][j])^(proj(hq[2][j])<<shift) for j in range(len(basis))]
  return [apply(basis,h) for h in elim(cols)[1]]
 H=inner([1<<j for j in range(m)]);W=inner(H)
 psi=[ring.part(A(pj,0)^A(qj,3),0) for pj,qj in zip(p,q)]
 E=[apply(H,h) for h in elim([apply(psi,h) for h in H])[1]]
 n=len(H);s=len(W);v=n-s;N=len(E)
 toq=coords(qA[0]);lift=[[toq(apply(qA[i],h)) for h in E] for i in range(3)]
 assert all(x is not None for arr in lift for x in arr)
 qE=[apply(Q,h) for h in E]
 dat=[]
 for i in range(3):
  for j in range(N):
   qi=qE[j];pi=apply(p,lift[i][j]);rel=L(L(qi,i),i)
   row=ring.part(L(pi,0)^A(qi,i+3),0) if i else 0
   ub=ring.part(L(pi,i),1)
   dat.append((rel,row if i==1 else 0,row if i==2 else 0,ub))
 sh=len(ring.mon)+1
 cols=[xors(c<<(j*sh) for j,c in enumerate(t)) for t in dat]
 dT=len(elim(cols)[1])
 Dker=elim(cols)[1]
 def residue(basis):
  bb,_=elim(basis)
  def proj(x):
   r=0
   while x:
    k=x.bit_length()-1
    if k in bb:x^=bb[k][0]
    else:r^=1<<k;x^=1<<k
   return r
  return proj
 PH,PW=residue(H),residue(W)
 H1=[toq(apply(qA[1],h)) for h in H];H2=[toq(apply(qA[2],h)) for h in H]
 assert all(a is not None for a in H1+H2)
 DKcols=[a^(h<<m) for h,a in zip(H,H1)]+[a^(h<<(2*m)) for h,a in zip(H,H2)]+[(b<<m)^(a<<(2*m)) for a,b in zip(H1,H2)]
 PJ=residue(DKcols)
 jcols=E+[h<<m for h in lift[1]]+[h<<(2*m) for h in lift[2]]
 kd=[apply(Dker,h) for h in elim([PJ(apply(jcols,b)) for b in Dker])[1]]
 deepcols=[PW(h) for h in E]+[PH(h)<<m for h in lift[1]]+[PH(h)<<(2*m) for h in lift[2]]
 deep=[apply(kd,h) for h in elim([apply(deepcols,b) for b in kd])[1]]
 wc=[ring.part(A(A(qi,i+3),i+3),0) for i in range(3) for qi in qE]
 norm=len(elim([apply(wc,b) for b in deep])[1])
 print('AltS profile',a,b,n,s,v,N,dT,'D_K',len(kd),'kerFK',len(deep),'imFK',len(kd)-len(deep),'normal-deep',norm,flush=True)


if __name__=='__main__':
 test(1,1)
 profile(1,1)

```

**hergeleitet (Prosa)** — Als `zv2alt.py` speichern und ausführen mit `python zv2alt.py`. Rohausgabe:

```text
AltS raw 1 1 m 126 brank 930 badbasis 0
AltS profile 1 1 63 27 36 36 27 D_K 27 kerFK 1 imFK 26 normal-deep 1
```

**offen** — Ende nach der vorgegebenen Abbruchregel. Die quantitative gemeinsame Zahlung Z2-2 bleibt der exakt benannte fehlende Schritt; die neue bewegte Nichtinjektivität AS6 verbietet, ihn durch einen allgemeinen Nullschluss zu ersetzen.
