Außerhalb der Stufen, ungeprüft, kein Status.

# m=11, r=54: Rohsteigungsbudget und der rechte Ω-Kern

## 0. Lesestand, Fehlerkontrolle und Ergebnis

**übernommen (Quelle)** — Main beim Abruf: `9e9065a1188d09d2d1245b1bec7cca8091f3e1eb`. Gelesen: `erkundung/astra-lage-8/m10-fall1.md` (A8) und `erkundung/steigung-150-31/quadratisch/chatgpt-29-m11-zweites-tupel.md` (C29). Die in C29 ausgeschriebenen Ausgangsidentitäten aus C16, C17, C22 und der Übergabe werden mit ihren dortigen Abschnittsnummern verwendet. Keine ausgeschlossenen Dateiarten oder anderen Astra-Dateien aufgerufen. Derselbe generische Scherrahmen SC, FE, $2\ne0$, $F=F_0(z)$. Eine algebraische Erweiterung des konstanten Körpers für projektive Nullstellen ändert die hier verwendeten Ränge nicht. Keine Repo-Änderung, kein Lean, keine erneute Defektenumeration.

**hergeleitet (Prosa)** — In Astras Argument für m=10 und den hier benutzten Eingängen C29 (29.1), (29.7)–(29.10), (29.14)–(29.16), (29.18)–(29.25) finde ich keinen weiteren algebraischen Fehler. Die Übertragung des Minorenschlusses ohne Zusatzbedingung wäre jedoch falsch begründet: Bei $\epsilon_C=1$ ist der Kern des Büschels auf $C_J$ zwölf- statt elfdimensional. Die komplementären Maximalminoren sind dann keine Koordinaten derselben Grassmannstelle. Dies ist eine Grenze der Übertragung, kein Fehler im m=10-Text A8.

**hergeleitet (Prosa)** — Ergebnis: Für $\epsilon_C=0$ stimmt die Hypothese des Begleitchats exakt. Für $\epsilon_C=1$ lässt sich der fehlende Betrag durch eine einzige nichtinvariante Rohsteigungskette der Länge $l\ge1$ bestimmen. Der genaue Überschuss ist dann $3t-24+3l$. Im Nullüberschusszweig $t=8,\epsilon_C=0$ erhält man zudem die genaue Ausgabespanne jeder Rohsteigungsgruppe, eine Teilbarkeitsbedingung für den Gesamtrang des Graphen und einen strikten Überlappungsfilter für Gruppenpaare. Ein vollständiger Ausschluss eines der neun allgemeinen Ranghaushalte folgt nicht. Die zusätzlichen Ausschlusskriterien sind unten getrennt angegeben.

## 1. Teil 1: Übertragung des Budgets

### 1.1 Zahlen und rechte Eingabe

**übernommen (Quelle)** — C29 §1, §2.1: $k=21$, $\dim J=11$, $\dim K''=33$, $|Y|=42$, $|\Omega|=12$, $Z=F^\Omega$, $K''=K'\oplus F^\Omega$, $U=D_{\rm err}=0$, $K'=JP_1$. Mit $W=K'|Y$ ist $K'$ ein Graph über W; $F^Y=W\oplus\beta W$, $\beta=b_0|Y$. Auf jeder a-Faser P gilt $|Y_P|=2d_P$, $d_P=\dim W_P$, $\sum_P d_P=21$. Der Raum $V=J|\Omega+\pi(J)|\Omega$ ist konstant und $t=\dim V\in\{8,9,10\}$. Die Fehlerabbildungen verschwinden.

**hergeleitet (Prosa)** — Schreibe $p=p_\beta$ für die rohe rechte Koeffizientenabbildung (nicht den Paarraumdefekt) und $q$ für die zweite rechte Koeffizientenabbildung im Ausgangsrahmen. Sei $I=F_0^{11}$ der rechte Zeilenraum der Eingabekoeffizienten. Die ganze rechte Eingabe ist $I\oplus I$ von Dimension 22. Die lineare Abbildung

$$\mathcal V:(\eta,\xi)\longmapsto p\eta+q\xi\in F_0^{54}$$

**hergeleitet (Prosa)** — ist injektiv: Bei sämtlichen Summandenwerten null wäre das Matrixprodukt mit jeder linken Matrix null; eine nichtnullige rechte Matrix kann das nicht erfüllen. Ihre Einschränkung auf Ω hat Rang t, weil die Spanne von $q|\Omega,p|\Omega$ gleich V ist. Setze

$$\mathcal K=\ker(\mathcal V|\Omega),\quad \mathcal E=\mathcal V(\mathcal K)|Y,\quad h_R=\dim\mathcal E=\dim\mathcal K=22-t.\tag{30.1}$$

**hergeleitet (Prosa)** — Die Bezeichnung $h_R$ ist nur die Dimension dieses rechten Kerns, nicht der numerische Defekt $h_*=3$. Der Raum $\mathcal E$ ist ein konstanter Unterraum von $F_0^Y$, den wir bei Bedarf nach F erweitern. Seine Dimension ist 12, 13 bzw. 14 für t=10,9,8. Die Injektivität der gesamten rechten Abbildung identifiziert jedes Element von $\mathcal E$ eindeutig mit seiner rechten Eingabe in $\mathcal K$. Die Aussage betrifft die rohe Tensorzerlegung; ein Wechsel der Normierungszeile ist nicht nötig. [A8, rechte Eingabe; C29 §1; Übergabe §5.1.]

### 1.2 Matrix X und lokale Nullstellen

**übernommen (Quelle)** — C29 §2.7, (29.15),(29.16), §3.3 (29.21): Setze für unabhängige binäre Variablen s,v (hier nicht die Defektgrößen)

$$D(s,v)=sA_0+vB_0,\qquad Q(s,v)=sq-vp,\qquad X(s,v)=(D(s,v)Q(s,v))|Y.$$

**hergeleitet (Prosa)** — In konstanten Koordinaten von $C_J$ lautet die 11-spaltige quadratische Matrix

$$X(s,v)=s^2 C_0+sv C_1+v^2 C_2,$$

**hergeleitet (Prosa)** — wobei die Koeffizienten in der rohen Y-Darstellung $C_0=A_0q$, $C_1=B_0q-A_0p$, $C_2=-B_0p$ sind. Alle drei Ausdrücke sind auf Y eingeschränkt und gehören zum konstanten Rohraum $W^0$. Ihr gemeinsamer Spaltenraum ist $C_J$, dessen Dimension $c_J=11+t+\epsilon_C$ ist. Der generische Rang von X ist 11. Tatsächlich ist $q_z$ injektiv, $J\subseteq K'$ und die Y-Einschränkung auf $K'$ injektiv; $D_z=A_0+zB_0$ ist invertierbar. Der Rohgraph ist konstant. Für jedes i liegen auch $(sA_i+vB_i)Q(s,v)$ als Polynomvektoren im Roh-Ausgabekern: die drei Koeffizienten sind die Brent-Gruppen bzw. die dritte Gruppe mit umgekehrtem Vorzeichen. Das ist (29.15) in homogener Schreibweise.

**hergeleitet (Prosa)** — Die projektive Nullstelle $\theta=[s:v]$ parametrisiert die Rohsteigungsgruppe $Y_\theta=\{y:D_y(\theta)=0\}$. Die eigentliche Rohsteigung $[A_{0,y}:B_{0,y}]$ ist dazu dual; beide Parametrisierungen zählen genau dieselben Gruppen. Setze $N_\theta=|Y_\theta|$, $E_\theta=\ker X(\theta)\subset I$, $k_\theta=\dim E_\theta$. Sei $\xi\in E_\theta$. Auf Y sind die Rohzeilen $sA_i+vB_i$ gleich $P_iD(s,v)$ faserweise. Somit haben alle drei Graphlifts $(sA_i+vB_i)Q(s,v)\xi$ bei θ Y-Wert null und verschwinden auch auf Ω. An jeder Ω-Stelle sind A und B unabhängig, also ist $sA+vB\ne0$. Folglich ist $Q(\theta)\xi$ ganz auf $Y_\theta$ getragen. Die Abbildung $\xi\mapsto Q(\theta)\xi$ ist injektiv, denn sie ist die rechte Abbildung $\mathcal V$ auf $(-v,s)\otimes I$.

**hergeleitet (Prosa)** — Es gilt auch die Umkehrung in der richtigen Form: Sei $w\in\mathcal E\cap F^{Y_\theta}$ mit rechter Eingabe $(\eta,\xi)$. Für jede linke Matrix mit Spalten $s x,v x$ verschwinden alle Beiträge: auf Ω ist die rechte Eingabe null, auf $Y_\theta$ ist der linke Faktor wegen $D_y(\theta)=0$ null, sonst ist der rechte Faktor null. Das tatsächliche Produkt ist $x\otimes(s\eta+v\xi)$, also $s\eta+v\xi=0$. Daher ist die Eingabe von der Form $(-v,s)\otimes e$ und $e\in E_\theta$. Insbesondere

$$\boxed{\mathcal E\cap F^{Y_\theta}=Q(\theta)E_\theta,\qquad \dim(\mathcal E\cap F^{Y_\theta})=k_\theta.}\tag{30.2}$$

**hergeleitet (Prosa)** — Damit ist $k_\theta$ nicht bloß ein lokaler Rangabfall, sondern genau die Dimension des auf der einzelnen Steigungsgruppe getragenen rechten Wertes. Die Summe dieser Räume ist direkt (disjunkte Träger), also $\sum k_\theta\le22-t$. Punkte außerhalb der tatsächlichen Steigungsgruppen haben $k_\theta=0$.

### 1.3 Maximalminoren: genaue Ordnung und der Fall ε_C=0

**hergeleitet (Prosa)** — Bezeichne mit $g_X$ den homogenen ggT aller 11×11-Minoren von X. Ihre Grade sind 22. Bei einer projektiven Stelle θ gilt

$$\operatorname{ord}_\theta g_X=k_\theta.\tag{30.3}$$

**hergeleitet (Prosa)** — Rechnung wie A8, nun mit elf Spalten: Wähle eine konstante Eingangsbasis, deren letzte $k_\theta$ Spalten den Kern $E_\theta$ bilden. In einer lokalen Karte mit Parameter u, u(θ)=0, sind diese letzten X-Spalten durch u teilbar. Also ist jeder Maximalminor durch $u^{k_\theta}$ teilbar. Nach Division der Kernspalten ist auf $Y_\theta$ ihr Wert bei u=0 gleich $D'_y(\theta)Q_y(\theta)e_j$. Die Faktoren $D'_y(\theta)$ sind dort nichtnull, da $D_y$ eine nichtnullige Linearform mit einfacher projektiver Nullstelle ist. Nach §1.2 sind die Q-Werte unabhängig. Die übrigen $11-k_\theta$ Spalten haben dort Nullwert und sind global bei θ unabhängig. Die elf Spalten der dividierten Matrix sind also bei θ unabhängig: zuerst Restriktion auf $Y_\theta$, dann Benutzung der restlichen Spalten. Mindestens ein Minor hat exakt die behauptete Ordnung. Der konstante Basiswechsel auf $C_J$ und dessen Einbettung in $F_0^Y$ ändern die gemeinsame Minoridealordnung nicht (konstante linke Inverse). In der zweiten affinen Karte gilt dasselbe am unendlichen Punkt. Über dem algebraischen Abschluss folgt $\deg g_X=\sum k_\theta$.

**hergeleitet (Prosa)** — Aus C29 (29.16) folgt auf $C_J$ für $R(s,v)=sR_0+vR_1$:

$$\begin{array}{c|ccc}&C_0&C_1&C_2\\\hline R_0&0&q_\Omega&-p_\Omega\\ R_1&-q_\Omega&p_\Omega&0\end{array},\qquad R(s,v)X(s,v)=0.\tag{30.4}$$

**hergeleitet (Prosa)** — Das Büschel hat Rang t sogar an jeder projektiven Stelle. Auf den drei Spaltenfamilien lautet es $[-v q_\Omega,\ s q_\Omega+v p_\Omega,\ -s p_\Omega]$. Für $sv\ne0$ liefern erste und dritte Familie die beiden Bilder; bei s=0 oder v=0 übernehmen zweite und jeweils nichtverschwindende andere Familie diese Rolle. Daher ist der ggT der t×t-Minoren von R konstant (kein gemeinsamer projektiver Nullpunkt).

**hergeleitet (Prosa)** — Wenn $\epsilon_C=0$, ist $c_J=11+t$. Der generische Kern von R ist genau das Bild von X. Die komplementären signierten t-Minoren von R und die 11-Minoren von X sind die Koordinaten derselben elfdimensionalen Grassmannstelle. Nach Herausdividieren des jeweiligen ggT unterscheiden sich die primitiven Koordinatenfamilien nur um einen konstanten Nichtnullskalar: rationale Proportionalität und gemeinsame Teilerfreiheit schließen alle Nenner und nichtkonstanten Zähler aus. Die primitiven R-Koordinaten haben Grad t, die X-Koordinaten Grad $22-\deg g_X$. Damit ergibt sich, sogar ohne die obere Schranke aus §1.2,

$$\boxed{\deg g_X=22-t=\sum_\theta k_\theta\quad(\epsilon_C=0).}\tag{30.5}$$

**hergeleitet (Prosa)** — Bei $\epsilon_C=1$ beträgt $c_J=12+t$. Die komplementären t-Minoren von R sind dann zwölf-dimensionale Plückerkoordinaten, die 11-Minoren von X dagegen elfdimensionale. Die Proportionalitätsrechnung in A8 ist nicht verfügbar. Insbesondere darf (30.5) nicht mit der zusätzlichen Dimension einfach unverändert übernommen werden. Der folgende Ersatz bestimmt den Grad in diesem Fall genauer.

### 1.4 ε_C als exakter Stabilitätsdefekt des rechten Kerns

**hergeleitet (Prosa)** — Setze $C=[C_0,C_1,C_2]:I^3\to C_J$. Nach (29.21) gilt

$$\dim\ker C=33-(11+t+\epsilon_C)=22-t-\epsilon_C=h_R-\epsilon_C.\tag{30.6}$$

**hergeleitet (Prosa)** — Für $(a,b,c)\in\ker C$ (in diesem Absatz drei Eingabevektoren, nicht die normierten Rohzeilen) setze $f=qa-pb$, $g=qb-pc$ als globale Summandenwerte. Aus (30.4) folgt $f|\Omega=g|\Omega=0$. Die Gleichung $C(a,b,c)=0$ lautet auf Y exakt

$$A_0 f+B_0 g=0.\tag{30.7}$$

**hergeleitet (Prosa)** — Umgekehrt seien $f,g\in\mathcal E$, durch null auf Ω fortgesetzt, mit (30.7). Schreibe ihre eindeutigen rechten Eingaben als $(\eta_f,\xi_f)$ und $(\eta_g,\xi_g)$. Die Summe der tatsächlichen Produkte der linken Matrizen mit Spalten $(x,0)$ bzw. $(0,x)$ auf diesen Eingaben ist $x\otimes(\eta_f+\xi_g)$. Die Summandenwerte auf Y sind wegen (30.7) null (Faserfaktor $P\cdot x$); auf Ω sind die beiden rechten Werte null. Also $\eta_f+\xi_g=0$. Setze $a=\xi_f$, $b=\xi_g=-\eta_f$, $c=-\eta_g$. Dann sind $f=qa-pb$, $g=qb-pc$ und $(a,b,c)\in\ker C$. Die Zuordnung ist bijektiv: Sind f,g beide null, folgt aus der Injektivität der rechten Abbildung $a=b=c=0$. Hier wird ausdrücklich die Identität des Matrixprodukts, nicht nur eine dimensionsgleiche abstrakte Graphdarstellung, verwendet.

**hergeleitet (Prosa)** — Im vorhandenen generischen Scherrahmen ist $D_z=A_0+zB_0$ auf Y invertierbar. Mit $w=g-zf$ wird (30.7) zu $f=-\beta w$, $g=(1-z\beta)w$, wobei $\beta=B_0/D_z$. Daher entsprechen ihre Paare bijektiv den $w\in\mathcal E$ mit $\beta w\in\mathcal E$. Zusammen mit (30.6):

$$\boxed{\dim\{w\in\mathcal E:\beta w\in\mathcal E\}=h_R-\epsilon_C.}\tag{30.8}$$

**hergeleitet (Prosa)** — Diese Identität ist für alle t und auch für die nicht vollständig guten Haushalte gültig. Die Eigenräume von β auf Y sind genau die Rohsteigungsgruppen (für zwei verschiedene projektive Paare sind die rationalen Werte $B_0/(A_0+zB_0)$ verschieden). Bei $\epsilon_C=0$ ist $\mathcal E$ invariant, also durch Spektralprojektion direkte Summe der Räume (30.2); das gibt erneut (30.5). Es wird keine Invarianz unter $a_i|Y$ für $\mathcal E$ behauptet.

### 1.5 Der Fall ε_C=1: genau eine Kette, tatsächlicher Minorengrad

**hergeleitet (Prosa)** — Definiere $\mathcal E_j=\{w\in\mathcal E:\beta^i w\in\mathcal E\ (0\le i\le j)\}$. Die Injektion $\mathcal E_{j+1}/\mathcal E_{j+2}\to\mathcal E_j/\mathcal E_{j+1}$, $w\mapsto\beta w$, folgt direkt aus der Definition. Nach (30.8) beträgt der erste Abfall eins, alle weiteren höchstens eins; nach dem ersten Abfall null sind sämtliche weiteren null. Der Endraum $\mathcal E_\infty$ ist β-invariant und enthält jeden invarianten Teilraum. Durch Spektralprojektion und (30.2) ist

$$\mathcal E_\infty=\bigoplus_\theta Q(\theta)E_\theta,\quad l:=h_R-\dim\mathcal E_\infty\ge1.\tag{30.9}$$

**hergeleitet (Prosa)** — Wähle $w\in\mathcal E_{l-1}\setminus\mathcal E_\infty$. Dann bilden $w,\beta w,\ldots,\beta^{l-1}w$ eine Basis modulo $\mathcal E_\infty$. Zur Unabhängigkeit: Die j-te Potenz für $0\le j\le l-1$ liegt in $\mathcal E_{l-1-j}\setminus\mathcal E_{l-j}$, denn sonst läge w in $\mathcal E_l=\mathcal E_\infty$. In den l eindimensionalen Schichtquotienten ergibt sich somit eine Dreiecksform mit Nichtnulldiagonale. Daraus folgt die behauptete Basiseigenschaft. In $F^Y/\mathcal E_\infty$ ist der von w unter β erzeugte zyklische Raum diagonaliserbar und hat mindestens $l+1$ verschiedene Eigenwerte: Andernfalls wäre die Spanne der ersten l Potenzen invariant, und $\mathcal E$ selbst invariant, entgegen (30.8). Äquivalent hat w modulo den jeweiligen Gruppenräumen mindestens $l+1$ nichtnullige Rohsteigungsanteile. Dies ist eine zusätzliche Trägerbedingung für $\epsilon_C=1$.

**hergeleitet (Prosa)** — Aus (30.2),(30.3),(30.9) folgt die genaue Gradformel, mit l=0 im Fall $\epsilon_C=0$:

$$\boxed{\deg g_X=\sum k_\theta=22-t-l,\qquad l=0\Longleftrightarrow\epsilon_C=0.}\tag{30.10}$$

**hergeleitet (Prosa)** — Insbesondere ist bei $\epsilon_C=1$ der Grad strikt kleiner als $22-t$. Man kann nicht allein aus $\epsilon_C=1$ schließen, dass er genau $21-t$ sei: Dafür müsste die Kette Länge eins haben. Die Rechnung liefert $1\le l\le22-t$; die zusätzliche Trägerbedingung verlangt mindestens $l+1$ verschiedene Steigungen. Kein konkreter l-Wert wird aus der bloßen Abschlussdimension gefolgert.

### 1.6 Budget und Kollinearität

**hergeleitet (Prosa)** — Für die rechte Eingabe $(-v,s)\otimes E_\theta$ tragen ausschließlich die $N_\theta$ Stellen von $Y_\theta$ zum Produkt bei. Variiert man die linke Matrix, so spannen die tatsächlichen Produkte den Raum $F^3\otimes E_\theta$ der Dimension $3k_\theta$ auf (jede gewünschte linke Spalte kann durch eine Linearkombination mit $-v,s$ erreicht werden). Folglich $N_\theta\ge3k_\theta$. Dies verwendet keine Inzidenzannahme für Ω. Wenn alle Y-Punkte der Gruppe auf einer affinen Geraden liegen, besitzen ihre homogenen P einen gemeinsamen Nichtnullannullator x. Wähle die beiden linken Spalten als $a x,b x$ mit $-va+sb=1$. Alle Gruppenformen verschwinden, aber das tatsächliche Produkt für $0\ne\xi\in E_\theta$ wäre $x\otimes\xi\ne0$. Also ist $k_\theta=0$. Derselbe Schluss gilt insbesondere für Gruppen mit höchstens zwei verschiedenen Punkten. [A8, letzter Rechenabsatz.]

**hergeleitet (Prosa)** — Setze $e_\theta=N_\theta-3k_\theta\ge0$. Aus (30.10) ergibt sich das exakte Budget

$$\boxed{\sum_\theta\left\lfloor\frac{N_\theta}{3}\right\rfloor\ge22-t-l,\qquad \sum_\theta e_\theta=42-3(22-t-l)=3t-24+3l.}\tag{30.11}$$

**hergeleitet (Prosa)** — Insbesondere lautet die vermutete Überschussliste exakt 6,3,0 für t=10,9,8 **unter der Voraussetzung $\epsilon_C=0$**. Diese Voraussetzung gilt bei $h_K=11$ zwingend, also für t=10 und die entsprechenden kleinen Haushalte. Bei $h_K=12$ ist $\epsilon_C=0$ oder1 möglich (C29 (29.21)); im zweiten Fall ist l positiv und der Überschuss entsprechend größer. Eine Gruppe mit $k_\theta=0$ verbraucht ihre volle Anzahl $N_\theta$ aus dem Überschuss. Die Anzahl $s_Y$ der verschiedenen Steigungen ist höchstens

$$s_Y\le (22-t-l)+(3t-24+3l)=2t-2+2l.\tag{30.12}$$

**hergeleitet (Prosa)** — Bei l=0 schließen daher mindestens 19 Steigungen t=10 aus, mindestens 17 t=9 und mindestens 15 t=8. Diese Grenzen betreffen die globalen Rohsteigungen auf Y, nicht die Zahl der a-Faserpunkte P. Bei l>0 gilt stattdessen (30.12) und die Kettenträgerbedingung aus §1.5. Ein durch (30.12) nicht ausgeschlossener Zahlenhaushalt ist kein Nachweis seiner Realisierbarkeit.

## 2. Teil 2: Kopplung mit Faserdimensionen und Konkurrenz

### 2.1 Zählung mit zwei verschiedenen Partitionen von Y

**hergeleitet (Prosa)** — Es sind zwei verschiedene Partitionen auseinanderzuhalten: die a-Faserpunkte P und die Rohsteigungsgruppen θ. Setze $n_{\theta P}=|Y_\theta\cap Y_P|$. Es gilt exakt

$$\sum_P n_{\theta P}=N_\theta,\qquad \sum_\theta n_{\theta P}=2d_P,\qquad \sum_P d_P=21.\tag{30.13}$$

**übernommen (Quelle)** — C29 (29.8),(29.10): Mit der gemischten Relationsmatrix $\mathscr R$ (drei quadratische H-Zeilen, zwei lineare G-Zeilen) gilt $d_P\le5-\operatorname{rk}\mathscr R(P)$. Die Anzahl $c_P$ der Ω-Stellen, deren feste Rohgerade P trifft, ist höchstens $2(5-\operatorname{rk}\mathscr R(P))$. Nach (29.7) ist $\Gamma|W_P$ injektiv. In einem vollständig guten Block tragen nur jene Ω-Stellen, deren Gerade P trifft, zur Graphabbildung auf dem Block bei. In dieser Lage folgt $d_P\le c_P$. Es wird diese untere Inzidenzgrenze nicht für nichtgute Blöcke vorausgesetzt.

**hergeleitet (Prosa)** — Die direkte Paarzerlegung auf Y liefert zusätzlich

$$n_{\theta P}\le d_P.\tag{30.14}$$

**hergeleitet (Prosa)** — Denn die Einschränkung von $W_P^0$ auf das Komplement von $Y_\theta$ innerhalb $Y_P$ ist injektiv: Ein Kernelement wäre ganz auf einer einzigen β-Eigenwertgruppe getragen und läge wegen $W_P^0\cap\beta W_P^0=0$ bereits in null. (Alternativ gilt der gleiche Schluss bei Eigenwert null aus der Injektivität von β auf W.) Daher $d_P\le 2d_P-n_{\theta P}$. Das ist die Steigungsmultiplizitätsschranke aus (29.14), diesmal ohne Annahme eines einfachen gemeinsamen Spektralpaars. Sie gilt auch für nichtgute Blöcke. Insbesondere braucht jeder nichtleere a-Faserblock mindestens zwei verschiedene Steigungen. An regulären Punkten von $\mathscr R$ beträgt die Kapazität pro Gruppe höchstens zwei und die Ω-Konkurrenz höchstens vier. An Rang-zwei-Punkten lauten diese Grenzen drei und sechs, an Rang-eins-Punkten vier und acht, an Rang-null-Punkten fünf und zehn.

**hergeleitet (Prosa)** — Die neue Budgetbedingung auf den ganzen Blockmatrizen ist folglich das gleichzeitige System (30.11), (30.13), (30.14), (29.8),(29.10), zusammen mit Nichtkollinearität jedes Trägers mit $k_\theta>0$. Ein Überschuss von null ist nicht gleichbedeutend mit einer eindimensionalen Faserverteilung. Bei $d_P>1$ darf insbesondere eine Steigung mehrmals vorkommen; die zulässigen Größen werden durch $n_{\theta P}\le d_P$ und, im gesättigten Fall, durch die folgende zusätzliche Ungleichung bestimmt.

### 2.2 Der gesättigte Fall einer einzelnen Steigungsgruppe

**hergeleitet (Prosa)** — Schreibe $T_{\rm out}:F^r\to F^3\otimes I$ für die rohe konstante Ausgabeabbildung (Kern $C^{out}$ in der Notation C29 §2.7). Ist $N_\theta=3k_\theta$, so ist die Ausgabespanne auf der Gruppe genau

$$T_{\rm out}(F^{Y_\theta})=F^3\otimes E_\theta,\qquad T_{\rm out}|F^{Y_\theta}\text{ injektiv}.\tag{30.15}$$

**hergeleitet (Prosa)** — Grund: Die tatsächlichen Produkte auf der zugehörigen rechten Eingabe spannen $F^3\otimes E_\theta$ auf und werden ausschließlich von den $N_\theta$ Ausgabespalten der Gruppe geliefert. Bei Gleichheit reicht ihre Anzahl gerade für diese Dimension. Somit sind die Spalten unabhängig und jede einzelne gehört zur angezeigten Spanne. Dieses Argument betrifft die unskalierten Ausgabespalten; eine invertierbare zeilenweise Normierung an generischem z ändert die Spanne und Injektivität nicht.

**hergeleitet (Prosa)** — Wähle wie in §1.6 eine feste Kombination der beiden linken Spalten $a x,b x$ mit $-va+sb=1$. Für die rechte Eingabe $(-v,s)\otimes\xi$ mit $\xi\in E_\theta$ ist dann das tatsächliche Produkt $x\otimes\xi$. Die eingeschränkten Koeffizientenformen auf $F^3\otimes E_\theta$ sind, bis auf Nichtnullfaktoren, $P_y\otimes r_y$ mit $r_y=Q_y(\theta)|E_\theta$. Da sie in (30.15) die Identität des $3k_\theta$-dimensionalen Raums faktorisieren, sind sämtliche $N_\theta=3k_\theta$ Zeilen unabhängig. In expliziten Zwischenmatrizen: Für eine Basis $e_j$ von $E_\theta$ ist die y-te Zeile, bis auf einen Nichtnullfaktor,

$$[\,r_y(e_1),\ldots,r_y(e_k)\mid P_{y,1}r_y(e_1),\ldots,P_{y,1}r_y(e_k)\mid P_{y,2}r_y(e_1),\ldots,P_{y,2}r_y(e_k)\,],\quad k=k_\theta.$$

**hergeleitet (Prosa)** — Die ganze $3k\times3k$-Matrix hat Rang $3k$; die Zeilen an einem einzelnen Punkt P liegen in einem k-dimensionalen Unterraum, und die Zeilen an Punkten einer festen projektiven Geraden L in einem höchstens $2k$-dimensionalen Unterraum. Deshalb

$$\boxed{n_{\theta P}\le k_\theta,\qquad \sum_{P\in L}n_{\theta P}\le2k_\theta\quad(N_\theta=3k_\theta).}\tag{30.16}$$

**hergeleitet (Prosa)** — Insbesondere braucht eine gesättigte Gruppe mindestens drei verschiedene nichtkollineare Punkte. Bei genau drei Punkten stehen an jedem genau $k_\theta$ Stellen, und die drei Punktspalten sind unabhängig. An regulären Punkten ist ihre individuelle Kapazität $\min(k_\theta,2)$, allgemein $\min(k_\theta,d_P,5-\operatorname{rk}\mathscr R(P))$. Dies kombiniert Astras Kollinearitätsfilter mit (29.8), ohne eine globale Grenze für k aus einer lokalen Fasergröße abzuleiten.

### 2.3 Überlappungsfilter aus der Graphinjektivität

**hergeleitet (Prosa)** — Es sei $\mathcal I$ eine beliebige Menge ausschließlich gesättigter Gruppen. Setze $Y_{\mathcal I}=\bigcup_{\theta\in\mathcal I}Y_\theta$, $K_{\mathcal I}=\sum_{\theta\in\mathcal I}k_\theta$, $e_{\mathcal I}=\dim\sum_{\theta\in\mathcal I}E_\theta$ (nicht der Defekt e), $n_{\mathcal I,P}=\sum_{\theta\in\mathcal I}n_{\theta P}$. Aus (30.15) folgt durch Addition der Ausgabespannen exakt

$$\dim(C^{out}\cap F^{Y_{\mathcal I}})=3K_{\mathcal I}-3e_{\mathcal I}.\tag{30.17}$$

**hergeleitet (Prosa)** — Auf der Graphseite setze $W^0(\mathcal I)=W^0\cap F^{Y_{\mathcal I}}$, $a_P=\dim(W_P^0\cap F^{Y_{\mathcal I}\cap Y_P})$. Weil W unter den a-Faserprojektoren invariant ist, zerfällt dieser Raum direkt in die angegebenen lokalen Räume. Der in (30.17) beschriebene Rohkern ist genau der Kern von $\Gamma^0$ auf $W^0(\mathcal I)$, durch null auf Ω fortgesetzt. Nach C29 (29.7) ist die Einschränkung von $\Gamma^0$ auf jeden lokalen Summanden injektiv. Folglich

$$3(K_{\mathcal I}-e_{\mathcal I})=\sum_P a_P-\operatorname{rk}(\Gamma^0|W^0(\mathcal I))\le\sum_P a_P-\max_P a_P.\tag{30.18}$$

**hergeleitet (Prosa)** — Die direkte Paarzerlegung gibt $2a_P\le n_{\mathcal I,P}$, weil der lokale Raum und sein β-Bild beide auf den bezeichneten Stellen getragen sind. Noch stärker gilt $a_P\le n_{\mathcal I,P}-\max_{\theta\in\mathcal I}n_{\theta P}$: Die Projektion auf alle bis auf eine Steigungsgruppe ist injektiv (wie in (30.14)). Setze deshalb

$$b_{\mathcal I,P}=\min\left(d_P,\lfloor n_{\mathcal I,P}/2\rfloor,\ n_{\mathcal I,P}-\max_{\theta\in\mathcal I}n_{\theta P}\right).$$

**hergeleitet (Prosa)** — Für nichtleeres $\mathcal I$ folgt aus (30.18) der reine Kapazitätsfilter

$$\boxed{3(K_{\mathcal I}-e_{\mathcal I})\le \sum_P b_{\mathcal I,P}-\max_P b_{\mathcal I,P}.}\tag{30.19}$$

**hergeleitet (Prosa)** — Zur letzten Ungleichung wähle einen Punkt, an dem $b_{\mathcal I,P}$ maximal ist. Die Summe der a_P abzüglich ihres Maximums ist höchstens ihre Summe ohne diesen Punkt, und diese ist höchstens die entsprechende Summe der b. Insbesondere für zwei gesättigte verschiedene Gruppen θ,φ lautet (30.19)

$$3\dim(E_\theta\cap E_\phi)\le\sum_P\min(n_{\theta P},n_{\phi P})-\max_P\min(n_{\theta P},n_{\phi P}).\tag{30.20}$$

**hergeleitet (Prosa)** — Dabei ist im Zweig mit positivem Schnitt der abgezogene Maximalterm zwingend positiv. **Zwei gesättigte Gruppen dürfen daher nicht denselben nichtnulligen Eingaberaum besitzen.** Wäre $E_\theta=E_\phi$ von Dimension k>0, wäre die linke Seite 3k, die erste Summe rechts höchstens $N_\theta=3k$; bei Nichtnullheit müsste noch mindestens eins abgezogen werden. Das widerspricht (30.20). Insbesondere im Fall ausschließlich k=1 müssen alle zu gesättigten Gruppen gehörigen Eingabelinien verschieden sein. Hier geht C29 (29.7) wesentlich ein; allein aus dem Rohsteigungsbudget folgt der Satz nicht. Diese Folgerung setzt weder (V1) noch $h_K=11$ voraus.

### 2.4 Zuerst der echte Nullüberschuss bei t=8, ε_C=0

**hergeleitet (Prosa)** — In diesem Zweig gilt $h_R=14$, $\sum k_\theta=14$, $\sum N_\theta=42$, $\sum e_\theta=0$. Daher ist jede nichtleere Gruppe gesättigt, jede hat $k_\theta\ge1$, und jede $N_\theta$ ist ein positives Vielfaches von drei. Die Zahl der verschiedenen Steigungen ist höchstens 14. Es gibt keine Gruppe mit einem kollinearen Punktträger und insbesondere keine Ein- oder Zweipunktgruppe. Auf jeder Geraden L gilt aus Summation von (30.16)

$$\sum_{P\in L}d_P=\tfrac12\sum_\theta\sum_{P\in L}n_{\theta P}\le\sum_\theta k_\theta=14.\tag{30.21}$$

**hergeleitet (Prosa)** — Alle Gruppenpaare und Teilmengen erfüllen (30.19),(30.20). Setze $I_*=\sum_\theta E_\theta\subseteq I$ (hier ein Eingaberaum, nicht die dünne Ω-Trägermenge in C29), $e_*=\dim I_*$. Die gesamte rechte Ω-Kerneingabe ist nach (30.2),(30.5) die direkte Summe der $(-v,s)\otimes E_\theta$, somit in $I_*\oplus I_*$ enthalten. Also $e_*\ge7$. Der Y-Ausgaberaum ist nach (30.15) genau $F^3\otimes I_*$. Wegen des Rohgraphen ist sein Rang zugleich $42-(21-r_\Gamma)=21+r_\Gamma$. Deshalb

$$r_\Gamma=3(e_*-7).\tag{30.22}$$

**hergeleitet (Prosa)** — Die Ranggleichheit ist mit einem weiteren bereits verfügbaren t=8-Filter kompatibel: Setze $j_\Omega=\dim J|\Omega$. Die Ω-Paarabbildung $\mathcal L$ ist bei t=8 ein Isomorphismus (C29 §2.1). Auf $(J|\Omega)^3$ ist sie also injektiv. Die Projektion auf den ersten Ausgang hat Rang $r_\Gamma=\dim K'|\Omega$ (wegen $K'=JP_1$); der Kern dieses ersten Ausgangs hat als zweites Bild den ganzen $Z=F^\Omega$ der Dimension zwölf (T7). Damit $3j_\Omega=r_\Gamma+12$. Zusammen mit (30.22) folgt $e_*=j_\Omega+3$. Das ist ausdrücklich kein zusätzlicher Widerspruch allein aus der Teilbarkeit des Graphrangs; die Teilbarkeit durch drei folgt bei t=8 schon aus der Paarabbildung. Aus dem t=8-Paarisomorphismus folgt auch $K'\cap F^Y=\{j\in J:j|\Omega=0\}P_1$: Die rechte Seite hat nach T7 (Syzygien auf Y hätten Θ null) Dimension $3(11-j_\Omega)=21-r_\Gamma$, ist in der linken enthalten und hat deren Dimension. Dieser zusätzliche Abschluss kann für spätere Überlappungstests genutzt werden.

**hergeleitet (Prosa)** — Bei $\epsilon_C=0$ erhält man also einen sehr engen Gruppenhaushalt, aber nicht aus bloßer Zählung eine unmögliche Zahl. Beispielsweise verlangt die rechnerische Alternative $k_\theta=1$ auf 14 Gruppen jeweils drei nichtkollineare Punkte, genau eine Stelle pro Punkt und Gruppe. Falls außerdem $d_P=1$ auf allen 21 Punkten gilt, entsteht ein Inzidenzgraph mit 14 Steigungsknoten vom Grad drei und 21 a-Faserpunkten als Kanten zwischen je zwei verschiedenen Steigungen. Die 14 Eingabelinien müssen verschieden sein und (30.19) auf jeder Teilmenge erfüllen. Das ist eine weitere präzise Restbeschreibung, kein konstruiertes Verfahren. Bei größeren k oder d gelten die vollen Kapazitäten (30.13)–(30.20), nicht diese spezielle Graphbeschreibung. Insbesondere ist die alte Mehrfachspektralobstruktion aus C23 nicht durch das Nullbudget allein beseitigt: n_{θP} kann bei k_θ≥2 mehr als eins betragen.

**hergeleitet (Prosa)** — Die Konkurrenz- und dünnen Filter bleiben gleichzeitig aktiv. Für vollständig gute Blöcke gilt $d_P\le c_P\le2(5-\operatorname{rk}\mathscr R(P))$; bei $c_V=0$ darf nach C29 (29.23) kein solcher Block genau $d_P$ aktive Ω-Zeilen besitzen (der gesamte Paarabbildungskern ist null). Bei $c_V>0$ dürfen die Vereinigungen der dünnen vollständig guten Blöcke höchstens $3c_V$ Ω-Stellen abdecken. Bei den vollständig guten Haushalten fordert C29 (29.11) mindestens 35 (bzw. 36) Y-Punkt–Ω-Zeilen-Inzidenzen je nach L-Typ. Die Steigungsinzidenzen in (30.13) sind dagegen Y-Punkt–Steigungsgruppen-Inzidenzen. Ein direktes Gleichsetzen dieser beiden Zählungen wäre nicht zulässig. Eine scharfe Kopplung zwischen den $E_\theta$ in (30.19) und den Ω-Zeilen der gemischten Relationsmatrix fehlt.

**offen** — Hinreichend für einen Ausschluss des Nullüberschusszweigs wäre, aus (29.8)–(29.16) und den vollständigen Graphbedingungen eine der folgenden Verletzungen herzuleiten: eine positive Überschussgruppe, eine kollineare Gruppe, mehr als 14 Steigungen, eine Verletzung von (30.19) für irgendeine Teilmenge, oder eine Verletzung der Drittminor-Rangbedingung in C29 §4. Keines davon wird allein aus den angegebenen Kapazitäten hergeleitet. Insbesondere wird aus dem Nullbudget nicht die Gleichheit der Eingaberäume zweier Gruppen unterstellt. Der erste neue Ausschluss nach einer solchen Gleichheit wäre (30.20), aber ihr Auftreten ist nicht erzwungen.

### 2.5 t=8 mit ε_C=1 und die höheren t

**hergeleitet (Prosa)** — Bei $h_K=12,\epsilon_C=1$ ist der t=8-Haushalt nicht im Nullüberschuss. Seine zusätzliche Kette aus (30.9) hat Länge l≥1. Es bleiben $14-l$ Dimensionen im invarianten Gruppenkern; die Überschusszahl ist $3l$. Eine Gruppe mit positivem k kann jetzt ungesättigt sein. Die Gleichungen (30.15)–(30.20) gelten weiterhin für jede Teilmenge tatsächlich gesättigter Gruppen, nicht für alle Gruppen. Der nichtinvariante Kettenanteil muss mindestens $l+1$ verschiedene Steigungen modulo den invariant getragenen Räumen treffen. Die beiden h_K=12-Haushalte bei t=8 verlangen außerdem den binären Abschlusskern aus (29.17),(29.18) und die Fünfdimension von $J_H$ nach (29.20). Die kleinste zusätzlich fehlende Aussage für die Wiedergewinnung des Nullbudgets wäre $\epsilon_C=0$, äquivalent zur β-Invarianz von $\mathcal E$ nach (30.8). Auch dann wäre aber noch der offene Kopplungsschritt in §2.4 erforderlich.

**hergeleitet (Prosa)** — Bei t=9 mit $\epsilon_C=0$ ist $\sum k_\theta=13$, der Überschuss drei. Es gibt höchstens 16 Steigungen, höchstens drei Stellen in k=0-Gruppen und höchstens drei Gruppen mit positivem Überschuss (jede solche Gruppe verbraucht mindestens eins). Jede andere Gruppe erfüllt (30.15),(30.16), und (30.19) gilt für deren Teilmengen. Der h_K=12-Fall mit $\epsilon_C=1$ hat dagegen $\sum k=13-l$, Überschuss $3+3l$, höchstens $16+2l$ Steigungen und mindestens $l+1$ Kettensteigungen. Für den vollständig guten Rang-eins-Quotientenfall bzw. den Rang-eins-Off-Line-Fall bleiben die nichtkollinearen Funktionalträger aus (29.22) zusätzlich erforderlich. Das Rohsteigungsbudget liefert nicht, dass die Träger dieser Funktionale genau eine Rohsteigungsgruppe seien.

**hergeleitet (Prosa)** — Bei t=10 ist $\epsilon_C=0$ zwingend. Somit $\sum k=12$, Überschuss sechs, höchstens 18 verschiedene Steigungen, höchstens sechs Stellen in k=0-Gruppen und höchstens sechs Überschussgruppen. Für die gesättigten Gruppen gelten (30.15)–(30.20). Zusätzlich gelten alle vollständigen Inzidenzbedingungen aus C29 §2, insbesondere der dünne Filter sechs. Der bekannte bedingte Ausschluss bei vollständiger Ausrichtung und einfachen gemeinsamen Eigenräumen bleibt unverändert. Die bloße Begrenzung der Rohsteigungen impliziert diese Ausrichtung oder Einfachheit nicht. Insbesondere erlaubt die Steigungsschranke (30.14) weiterhin mehrfach auftretende Steigungen im selben Block.

## 3. Status und Quellen

**hergeleitet (Prosa)** — Die eigentliche Übertragung von A8 ist bei $\epsilon_C=0$ exakt, mit 42 Y-Stellen, 22 rechten Eingangsdimensionen, Ω-Kern der Dimension $22-t$ und X-Minoren vom Grad 22. Das R-Büschel besitzt Rang t an jeder projektiven Stelle. Der neue Abschluss (30.8) beschreibt die zusätzliche Dimension $\epsilon_C$ vollständig als einen Stabilitätsverlust des rechten Ω-Kerns. Bei Verlust eins ist der tatsächliche Minorengrad durch eine nichtinvariante Kette bestimmt und das Budget entsprechend zu korrigieren. In der Nullüberschusslage wurde zusätzlich die Ausgabespanne jeder Gruppe sowie der Überlappungsfilter (30.19),(30.20) hergeleitet. Diese neuen Aussagen gelten für beliebige Faserdimensionen und auch für nicht vollständig gute Haushalte.

**offen** — Kein allgemeiner t-Haushalt ist vollständig ausgeschlossen. Der wesentliche noch fehlende Schritt ist bei $t=8,\epsilon_C=0$ ein Widerspruch zwischen den gesättigten Steigungsträgern (30.15)–(30.21), der durch (29.8),(29.10) begrenzten a-Faserstruktur und der vollen Graph-/Θ-Kopplung. Bei $\epsilon_C=1$ fehlt zunächst die Kontrolle der Kettenlänge l (oder der Ausschluss des Stabilitätsverlustes selbst). Eine vollständige Feldsuche, eine konkrete Realisierung oder ein Ausschluss des Tupels werden nicht beansprucht.

**übernommen (Quelle)** — Quellen am in §0 genannten Main-SHA: `erkundung/astra-lage-8/m10-fall1.md`, vollständig, insbesondere rechte Eingabe, komplementäre Minorengrade, lokale Minorordnung, Nichtkollinearität und Rohsteigungsbudget; `erkundung/steigung-150-31/quadratisch/chatgpt-29-m11-zweites-tupel.md`, §§1–4, insbesondere (29.1),(29.7)–(29.16),(29.18)–(29.25), und die dort ausgeschriebenen Identitäten der Übergabe §§1.1–1.2,3,5.1 (T7, T8, K1, D1, FE), C16 §§2–3,6, C17 §3.3/§5.1, C22 (22.9)–(22.13). Die zugrunde liegende Tupelzuordnung aus der Restliste wird wie in C29 übernommen; keine zusätzliche Enumeration. Keine ausgeschlossenen Dateien oder Verzeichnisse aufgerufen. Keine Repository-Änderung, kein Rahmenwechsel, kein Lean.

| Marke | t | h_K | (b_g,c_V) | ε_C | Überschuss; Steigungsgrenze | Ergebnis / fehlende Aussage |
|---|---:|---:|---|---|---|---|
| **offen** | 10 | 11 | (0,0) | 0 | 6; ≤18 | ≥19 Steigungen ausgeschlossen. Volle Graph-/Konkurrenzkopplung mit gesättigten Gruppen fehlt. Dünner Filter 6. |
| **offen** | 9 | 11 | (0,1) | 0 | 3; ≤16 | ≥17 Steigungen ausgeschlossen; nichtkollinearer Quotiententräger und (30.19). Dünner Filter 6. |
| **offen** | 9 | 11 | (1,0) | 0 | 3; ≤16 | ≥17 Steigungen ausgeschlossen; nichtkollinearer Off-Line-Träger und (30.19). Dünner Filter 3. |
| **offen** | 9 | 12 | (0,0) | 0 oder 1 | 3+3l; ≤16+2l | l=0 bei ε_C=0, sonst l≥1; binärer Abschluss und Kontrolle der Kette fehlen. Dünner Filter 3. |
| **offen** | 8 | 11 | (0,2) | 0 | 0; ≤14 | Alle Gruppen gesättigt; ≥15 Steigungen ausgeschlossen. (30.19) und volle gute Graphstruktur koppeln. Dünner Filter 6. |
| **offen** | 8 | 11 | (1,1) | 0 | 0; ≤14 | Dieselbe Sättigung; zusätzlich nichtkollinearer Off-Line-/Quotiententräger. Dünner Filter 3. |
| **offen** | 8 | 11 | (2,0) | 0 | 0; ≤14 | Dieselbe Sättigung; Rang-zwei-Off-Line-Form und keine dünnen vollständig guten Blöcke. |
| **offen** | 8 | 12 | (0,1) | 0 oder 1 | 3l; ≤14+2l | Bei l=0 alle Gruppen gesättigt, sonst zusätzliche Kette. Binärer Abschluss und Quotientenbüschel koppeln. Dünner Filter 3. |
| **offen** | 8 | 12 | (1,0) | 0 oder 1 | 3l; ≤14+2l | Bei l=0 alle Gruppen gesättigt, sonst zusätzliche Kette. Binärer Abschluss und Off-Line-Form; keine dünnen vollständig guten Blöcke. |
