Außerhalb der Stufen, ungeprüft, kein Status.

# Atomtest: zweite Iteration und duale Ausschlussbedingungen

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, Commit [`468dcc2eeaf2c6014e369b0ed53c641a242a256f`](https://github.com/Justus42/matmul-rank-n2m/commit/468dcc2eeaf2c6014e369b0ed53c641a242a256f). Auftrag `erkundung/steigung-150-31/auftrag-chatgpt-atomtest-iteration.md`, Blob `66df118cbb73b96d0d8aaccb5097c28284cae4fd` (zuerst vollständig auf `main` gelesen, am fixierten Commit abgeglichen). Datum 07.12.2026.

## 0. Urteil

**hergeleitet (Prosa)** — **FP5-Grad 1 entfällt vollständig, über jedem Körper.** Im Profil $d=d_\Omega=1$, $g=d_Y=0$ gibt es keinen aktiven gerichteten Fehler auf einem Ausnahmeblock mit primitivem linkem Nullvektor vom Grad 1. Dort gilt $t_\lambda=0$ und damit der Inhalt von (AT3). Der Ausschluss benutzt die vollständigen Brent-Ausgabeidentitäten und die Minorenrelationen, nicht einen Wechsel in die möglicherweise auf Y unzulässige Spezialnormierung. Er ist unabhängig von der Anzahl der Fasern und Summanden des Blocks.

**hergeleitet (Prosa)** — **Grad 0: neue notwendige Bedingung, ebenfalls charakteristikfrei.** Auf dem Träger der dualen Form $L$ aus (AT5) müssen die Rohmatrizen $\alpha_t=(A_t,B_t)$ den gesamten vierdimensionalen Raum der Matrizen mit beiden Spalten in der festen linken Ebene aufspannen. Jede nichttriviale lineare Relation zwischen den vier Rohkomponenten auf diesem Träger schließt einen aktiven Fehler aus. Bei $2=0$ bleibt in einer Zwischenrechnung genau eine mögliche nichttriviale Rohfaser übrig, die wegen FE ebenfalls keinen Beitrag zu $t_\lambda$ liefert.

**hergeleitet (Prosa)** — **Drei einfache Ω-Fasern im Grad 0.** Wenn der Ausnahmeblock aus genau drei Summanden auf drei verschiedenen Fasern besteht, muss sein projizierter roher Quadratikraum konstant sein. Es gilt $\chi_B U=0$, und die Projektion des konstanten Brent-Kerns auf B ist dann eine Summe von Kopplungsabbildungen $F_y$ aus den einzelnen Y-Fasern der Ausnahmegeraden. Diese müssen das Budget

$$\boxed{\sum_{y\text{ auf der Geraden}}\operatorname{rk} F_y\ge 5} \tag{IT-Y}$$

tragen. Ist die eindeutige Rohrelation der drei Ω-Matrizen vom Rang zwei, ist $\operatorname{rk}F_y\le1$ für jede Y-Faser; daher sind mindestens fünf Y-Fasern nötig. Bei einer Rang-eins-Rohrelation ist höchstens eine Y-Faser von dieser Kappe ausgenommen, dort mit Kappe zwei. Insbesondere entfällt der minimale Versuch mit drei einfachen Ω- und genau vier einfachen Y-Fasern, unabhängig vom Rang der Rohrelation. Die Einfachheit des Ω-Blocks ist eine zusätzliche Annahme für diese Herleitung, nicht für den allgemeinen Grad-0-Satz oben.

**offen** — Die atomare Gesamtaussage und (AT3) bleiben im Grad 0 allgemein offen. Die neue Restlücke ist eine feste linke Ebene mit Rohspann vier auf dem relevanten Träger, sieben unabhängigen Momenten und gegebenenfalls genügend Y-Kopplung im Sinn von (IT-Y). Die zweite Iteration von K ist dort nicht allgemein geschlossen. Ein vollständiges Gegenverfahren wurde nicht gefunden. §6 enthält einen exakt gerechneten, aber ausdrücklich nicht vollständigen lokalen Drei-plus-vier-Versuch, der die Iteration bei einer Spezialisierung offen hält und generisch an der Quadratikdimension scheitert. Kein Steigungserfolg.

## 1. Rahmen und Rückgriff auf den Atomtest

**übernommen (Quelle)** — Notation aus `chatgpt-atomtest-rangschranke.md` (AT), Fable §§1–2.6, R8 B.1–B.5 und AG §§1, 2, 5. Alle Räume über $F=F_0(z)$, nach der vorgesehenen Konstantenkörpererweiterung bei Bedarf. Zur Unterscheidung zwischen der dualen Form L und der rohen Richtungszeile schreibe ich $E_i=A_i+zB_i$, $D=E_0$, $q_z=q-zp$, $J=\operatorname{im}q_z$, $a_i=D^{-1}E_i$, $b_i=D^{-1}B_i$, $c_i=b_i-a_i b_0$. Produkte von Koordinatenvektoren bezeichnen diagonale Multiplikationen. $\pi(q_z\xi)=p\xi$. In Rohkoordinaten ist $C=\ker W_{\rm out}$ und $\mathcal Q=\sum_i E_i C$; skaliert $S=K'=D^{-1}C=JP_1$ und $K''=D^{-2}\mathcal Q=JP_2$ wegen $g=0$. $P$ ist der Quotient modulo $K''$. Es gilt $K''=S\oplus Z\oplus F\omega$ und $M_\Omega=K''\cap F^\Omega=U\oplus Z\oplus F\omega$.

**hergeleitet (Prosa)** — (Brent/SC) Die hier entscheidenden vier **Ausgabeidentitäten** sind für alle $\xi$ und $i=0,1,2$:

$$W_{\rm out}(A_i p\xi)=W_{\rm out}(B_i q\xi)=e_i\otimes\xi,\qquad
W_{\rm out}(A_i q\xi)=W_{\rm out}(B_i p\xi)=0.\tag{IT-Br}$$

Daraus folgen $E_i J\subset C$, $B_i p\subset C$, $B_i q_z-E_i p\subset C$ und $W_{\rm out}(B_iq_z\xi)=e_i\otimes\xi$. Insbesondere ist $q_z$ injektiv. Die volle T7-Zerlegung in Rohkoordinaten lautet

$$F^r=C\oplus\left( B_0 J\oplus B_1 J\oplus B_2 J\right).\tag{IT-T7}$$

Die Summen in der zweiten Klammer sind direkt, weil die Ausgabe auf ihnen die drei unabhängigen Kopien des Eingabekoeffizientenraums identifiziert. Für jede Linearform, die C annulliert, genügt daher das Verschwinden auf allen $B_iJ$, um ihr identisches Verschwinden zu folgern. Das ist zusätzliche Information gegenüber einem Modell, das nur die Brent-Inklusionen oder Büschelsymmetrie besitzt.

**hergeleitet (Prosa)** — (Brent/SC/Symmetrie) Die Minorenrelation, R8 B.1, lautet

$$\Delta_{ik}J\subset\mathcal Q,\qquad \Delta_{ik}\operatorname{im}p\subset\mathcal Q,\qquad \Delta_{ik}=E_i B_k-E_k B_i=A_iB_k-A_kB_i.\tag{IT-M}$$

Beispielsweise $\Delta_{ik}q_z=E_i(B_kq_z-E_kp)-E_k(B_iq_z-E_ip)$; für p benutzt man $B_i p\subset C$. Da $\operatorname{im}q\subset J+\operatorname{im}p$, gilt auch $\Delta_{ik}\operatorname{im}q\subset\mathcal Q$. Alle diese Rechnungen sind charakteristikfrei.

**übernommen (Quelle)** — Unter der hypothetischen Annahme $t_\lambda>0$ geben Fable §2.4 und AT §§1–3 die Formen $\phi,\psi$ und eine Hebung K auf J. Für $h\in H_\lambda=\{h\in J:xh\in J\}$, $x=\ell=a_1+Ta_2$, $c=c_\lambda$, $b=b_0$, gilt

$$\phi=\psi K,\quad \psi(h)=\phi(h)=\psi(Kh)=0,\quad
P(bch)=-\tau_\lambda\psi(K^2h)w.\tag{IT-AT}$$

Hier ist $\tau_\lambda\ne0$, $w\ne0$. Der Vektor $h_0\in H_\lambda$ sei aktiv, also $P(bch_0)\ne0$. Nach FP4 gibt es einen Ausnahmeblock B, auf dessen Geraden alle $a_i$ affin in x sind. Nach AT4 stabilisiert eine dazu transversale Linearkombination $a_\mu$ das ganze $K''$, weshalb die duale Form $L$ aus AT5 so gewählt werden kann, dass

$$L(K'')=0,\quad L(bch_0)\ne0,\quad \operatorname{supp} L\subset B\cup\{t\in Y:a_\mu(t)=\theta\}.\tag{IT-L}$$

**hergeleitet (Prosa)** — (SC/FE/Symmetrie) Zur Vollständigkeit des letzten Schritts: Auf $S\oplus Z$ verschwindet $P a_\mu$ für jede Richtung; auf $F\omega$ verschwindet es, wenn $\mu_1\tau_1+\mu_2\tau_2=0$. Damit stabilisiert $a_\mu$ ganz $K''$. Die Projektion auf die Niveaufläche $a_\mu=\theta$ ist ein Polynom in $a_\mu$, stabilisiert also ebenfalls $K''$. Eine auf dem Ausnahmeblock gewählte duale Form, die $M_B=\chi_B M_\Omega$ annulliert, kann wegen der direkten FP3-Zerlegung zunächst auf $M_\Omega$ und dann auf $K''$ annullierend fortgesetzt und durch diese Niveauprojektion lokalisiert werden. Das ist die Konstruktion AT5; sie setzt weder eine Stabilität von $T_0$ unter Blockindikatoren noch eine Trennung von $\chi_B U$ und $\chi_B Z$ voraus.

## 2. Die zweite Iteration: dualer Brent-Hebel

### 2.1 Eine allgemeine Ausschlussregel

**hergeleitet (Prosa)** — (SC/Brent) Übertrage die Form L in Rohkoordinaten: $l=L D^{-2}\in\mathcal Q^\perp$. Definiere die drei Zeilenformen

$$R_i=lE_i\in C^\perp.\tag{IT1}$$

Die Inklusion folgt direkt aus $E_i C\subset\mathcal Q$. Auf J gilt die Symmetrie

$$R_i B_k j=R_k B_i j\qquad(j\in J).\tag{IT2}$$

Dies ist genau $l\Delta_{ik}j=0$ aus IT-M, nun kombiniert mit den vollständigen Ausgabeidentitäten. Auch nach einem konstanten invertierbaren Wechsel der drei linken Rohzeilen gelten IT1, IT2 und IT-T7: $\mathcal Q$ und C bleiben dieselben; die drei Ausgabekomponenten werden invertierbar transformiert. Die ursprüngliche Normierungszeile D, die Form l und der aktive Fehler bleiben für die folgende Rechnung fest. Wir verwenden nur neue Bezeichnungen für Rohzeilen, keine neue Skalierung.

**hergeleitet (Prosa)** — (Brent/IT-T7) Sei r eine konstante linke Richtung, für welche auf $\operatorname{supp}l$ die beiden Rohzeilen $A_r,B_r$ proportional sind, also $sA_r+tB_r=0$ mit $s,t\in F_0$ nicht beide null. Dann ist $B_r$ dort ein skalares Vielfaches von $E_r=A_r+zB_r$ über F. Im Fall $t=0$ ist das Vielfache $1/z$; im Fall $t\ne0$ folgt die Behauptung durch Auflösen der Relation, weil z transzendent ist. Die Identität gilt auch dann, wenn beide Zeilen auf einer Stelle null sind. Für jedes i folgt

$$R_r B_i J=R_i B_r J=0,$$

weil $R_i B_r J$ ein skalares Vielfaches von $R_i E_r J=0$ ist ($E_r J\subset C$). Also annulliert $R_r=lE_r$ den Raum C und sämtliche $B_iJ$. IT-T7 liefert

$$\boxed{lE_r=0.}\tag{IT3}$$

Damit ist $l_t=0$ auf jeder Stelle, an der die Richtung r die beiden Rohspalten nicht gemeinsam annulliert. Das ist eine Aussage über echte Brent-Ausgaben; aus den bloßen Nullinklusionen allein folgt IT3 nicht.

### 2.2 FP5-Grad 1 vollständig ausgeschlossen

**übernommen (Quelle)** — Die FP5-Normalform eines bewegten linken Ranges zwei ist nach konstantem linkem Basiswechsel

$$E(z)|_B=(-z\alpha,\ \alpha,\ \beta+z\gamma)^{\mathsf t}.$$

Die zugrunde liegende Gleichung der Ausnahmeebene lautet $E_0(z)+zE_1(z)=0$ in diesen neuen Rohkoordinaten. Alle Y-Stellen auf derselben Ebene erfüllen dieselbe polynomielle Gleichung, denn sie liegen auf derselben a-Geraden und D ist dort nach SC nicht null. Daher gilt die Normalform auf dem **gesamten Träger von l**, nicht nur auf B. In Charakteristik 2 ist das Minuszeichen entsprechend als Pluszeichen zu lesen.

**hergeleitet (Prosa)** — (SC/FE/Brent) Die neue Rohzeile 1 erfüllt $B_1=0$ auf dem Träger von l; $E_1(z)=\alpha$. Für jede Ω-Stelle des Trägers ist $\alpha_t\ne0$: Bei $\alpha_t=0$ wären beide Rohspalten Vielfache der dritten konstanten Basisrichtung und hätten Rang höchstens eins. Wende IT3 auf diese Zeile an. Es folgt $l\alpha=0$, somit verschwindet l auf allen Ω-Stellen. Die ursprüngliche gerichtete Syzygie liefert jedoch den auf Ω getragenen Vektor

$$v=D c h_0\in DZ,\qquad l B_0 v=L(bch_0)\ne0$$

mit den **ursprünglichen** B0 und D. Widerspruch. Das ergibt

$$\boxed{d=d_\Omega=1,\quad g=d_Y=0,\quad \text{FP5-Grad 1}\ \Longrightarrow\ t_\lambda=0.}\tag{IT4}$$

**hergeleitet (Prosa)** — Es wird weder ein Spezialrahmen gewählt noch eine Voraussetzung an die Nullstellen einer neuen Normierungszeile auf Y gestellt. Die Aussage gilt für die ursprüngliche generische Richtung. Der Schluss gilt auch bei $2=0$, da IT1–IT3, die Normalform und IT-T7 keinen Faktor zwei invertieren. Insbesondere schließt er die hypothetische aktive Iteration (IT-AT) aus. Das ist der Inhalt von (AT3) für diesen Zweig. Er sagt nichts über das Verschwinden von $H_\lambda$ aus.

## 3. FP5-Grad 0: die Rohspann-Bedingung

**hergeleitet (Prosa)** — (FE/FP5) Im Grad 0 liegen die beiden Rohspalten jeder Stelle auf dem Träger von l in einer festen zweidimensionalen linken Ebene $V_0\subset F_0^3$. Für Ω folgt dies aus dem konstanten linken Nullvektor und Transzendenz; für Y auf der Geraden aus der gleichen Gleichung und Rang eins. Wähle eine konstante Basis dieser Ebene, ohne D zu wechseln. Die Rohmatrizen auf dem Träger sind nun Elemente von $\operatorname{Mat}_{2\times2}(F_0)$. Angenommen, ihr Spann hat Dimension höchstens drei. Es gibt eine nichttriviale konstante Relation

$$u(A_t)+v(B_t)=0\quad(t\in\operatorname{supp}l),\qquad u,v\in V_0^*.\tag{IT5}$$

Die Relation kann über $F_0$ gewählt werden, weil alle Rohmatrizen konstant sind. Die beiden Fälle sind der Rang eins bzw. Rang zwei der durch u,v beschriebenen Matrix der Relation.

**hergeleitet (Prosa)** — (Brent/IT3) Sind u und v abhängig, ist IT5 eine einheitliche Proportionalitätsrelation $s A_r+t B_r=0$ für eine nichtnullte Richtung $r\in V_0^*$. IT3 impliziert $lE_r=0$. Auf jeder Ω-Stelle ist die Anwendung von r auf die beiden unabhängigen Spalten nicht zugleich null; wegen Transzendenz ist $E_r(z)$ dort nicht null. Also $l|_\Omega=0$, entgegen IT-L.

**hergeleitet (Prosa)** — (Brent/IT2/IT-T7) Sind u,v unabhängig, benenne zwei konstante Rohzeilen so um, dass $A_1=B_0$ auf dem Träger von l (Zeile 1 entspricht u, Zeile 0 entspricht $-v$). Dann gilt auf dem Träger $B_0+z B_1=E_1(z)$. Für alle i folgt aus $R_i\in C^\perp$ und $E_1 J\subset C$:

$$R_i(B_0+z B_1)J=0.$$

Nach IT2 ist dies $ (R_0+z R_1) B_i J=0$. Da auch $R_0+z R_1\in C^\perp$, folgt aus IT-T7:

$$0=R_0+z R_1=l(E_0+z E_1)=l(A_0+2zB_0+z^2B_1).\tag{IT6}$$

Auf jeder Stelle mit $l_t\ne0$ muss das letzte Polynom identisch null sein.

**hergeleitet (Prosa)** — (SC/FE; Charakteristiktrennung) Für $2\ne0$ liefert der Koeffizientenvergleich $A_0=B_0=A_1=B_1=0$ auf dem Träger. Das widerspricht der Existenz einer Ω-Stelle mit $l_t\ne0$. Für $2=0$ liefert er $A_0=B_1=0$, $A_1=B_0$. Auf nichtnullten Stellen ist dann die Rohmatrix ein Vielfaches von $\begin{pmatrix}0&1\\1&0\end{pmatrix}$; insbesondere Rang zwei, und alle solchen Stellen gehören zu **einer einzigen a-Faser** (FE; die konstanten linken Basiswechsel ändern die projektive Faser nicht). Es gibt keine Y-Stelle des Trägers mit nichtnullter Rohmatrix dieser Form. SC schließt Nullmatrizen aus. Auf dieser einen Ω-Faser ist das ursprüngliche b0 konstant, daher $L(b_0 c h_0)=b_0|_{\rm Faser} L(c h_0)=0$, weil $c h_0\in Z\subset K''$. Auch dies widerspricht IT-L. Genau hier unterscheidet sich die Rechnung in Charakteristik 2; ein unzulässiges Teilen durch 2 findet nicht statt.

**hergeleitet (Prosa)** — Wir erhalten somit die charakteristikfreie notwendige Bedingung

$$\boxed{t_\lambda>0\ \Longrightarrow\ \operatorname{span}_{F_0}\{\alpha_t:t\in\operatorname{supp}L\}=V_0\otimes F_0^2\quad\text{im Grad 0}.}\tag{IT7}$$

Insbesondere genügt in diesem Zweig jede gemeinsame Rohrelation auf allen relevanten Ω- und Y-Fasern zum Ausschluss. Eine Relation nur auf Ω genügt nicht: In IT5/IT6 werden Produkte auf dem ganzen Träger von l ausgewertet. Für drei Ω-Fasern gibt es stets eine Rohrelation auf Ω; IT7 erzwingt deshalb, dass die Y-Kopplung diese Relation verletzt. Das ist eine neue Bedingung über den Sieben-Faser-Test hinaus, aber noch kein allgemeiner Widerspruch.

## 4. Grad 0, drei einfache Ω-Fasern: konstante Quadratik und Y-Budget

### 4.1 Zusätzliche Annahme und Konstanz

**hergeleitet (Prosa)** — (FP3/FP4/FE) In diesem Abschnitt nehme ich an, dass der gesamte Ausnahmeblock B aus genau drei Koordinaten auf drei verschiedenen Ω-Fasern besteht. Sei $M_B=\chi_B M_\Omega$, $N_B=\{v\in M_B:a_1v,a_2v\in M_B\}$, $Z_B=\chi_B Z$, $U_B=\chi_B U$. Aus $\delta_B=1$, $t_\lambda>0$ und $Z_B\subset N_B$ folgt $\dim M_B=2$, $\dim N_B=1$, $Z_B=N_B$; denn $\dim M_B\le2$, $Z_B\ne0$. Der Vektor $(ch_0)|_B$ ist auf allen drei Stellen nichtnull: Andernfalls wäre b0 auf seinem Träger (höchstens zwei verschiedene x-Werte) affin in x, und $b_0(ch_0)|_B\in M_B$ wegen $Z_B,xZ_B\subset M_B$. Das widerspräche der Wahl von B und L.

**hergeleitet (Prosa)** — (Brent/SC/FE) Auf B ist c invertierbar (generische Richtung, Rang zwei). Setze $J_B=\chi_B J$. Da $h_0,xh_0\in J$ und $h_0|_B$ auf allen drei verschiedenen x-Werten nichtnull ist, sind ihre B-Restriktionen unabhängig. Weil $cJ\subset M_\Omega$, gilt $c|_B J_B\subset M_B$, somit Gleichheit und $\dim J_B=2$. Die zweite Brent-Relation $c\pi(J)=b_\lambda\pi(J)-x b_0\pi(J)\subset K''$ ist auf Ω getragen, also $c|_B\pi(J)|_B\subset M_B$. Daher $\pi(J)|_B\subset J_B$. Da $\pi(q_z\xi)=p\xi$, liegen die konstanten Räume $\operatorname{im}p_B,\operatorname{im}q_B$ in $J_B$, und ihr gemeinsamer F-Spann ist umgekehrt $J_B$. Somit ist $J_B$ die Erweiterung einer konstanten Ebene. Multiplikation mit $D_B^2$ liefert

$$\mathcal Q_B:=\chi_B(\mathcal Q\cap F^\Omega)=D_B^2 M_B=\Delta_{0\lambda}|_B\,J_B.\tag{IT8}$$

Der Minor $\Delta_{0\lambda}=A_0B_\lambda-A_\lambda B_0$ ist konstant. Also ist $\mathcal Q_B$ eine konstante zweidimensionale Ebene. Dies gilt im ursprünglichen SC-Rahmen.

**hergeleitet (Prosa)** — (Brent/FE/FP3) Weiter gilt $U_B=0$. Denn andernfalls $U_B=N_B=Z_B$. Da $DU_B=\chi_B(C\cap F^\Omega)$ konstant ist, wäre $DZ_B$ eine konstante Linie. Für ihren konstanten Erzeuger $v_0$ gilt $D v_0\in\mathcal Q_B$ (aus $Z_B\subset M_B$). Da $\mathcal Q_B$ konstant ist, liefert der Koeffizientenvergleich in $Dv_0=(A_0+zB_0)v_0$ auch $B_0v_0\in\mathcal Q_B$. Dann wäre $B_0D(ch_0)|_B\in\mathcal Q_B$ und der aktive lokale Beitrag verschwände. Widerspruch. Somit

$$\boxed{\chi_B(C\cap F^\Omega)=0.}\tag{IT9}$$

Dies ist eine eigenständige Herleitung; ich benutze nicht den im früheren Atomtest §4 beanstandeten Schluss aus $U\cap Z=0$ auf die Disjunktheit ihrer Blockprojektionen.

### 4.2 Konstante Y-Kopplungsabbildungen

**hergeleitet (Prosa)** — (SC/FE/$d_Y=0$) Sei $C_Y=C|_Y$ in Rohkoordinaten. Weil $K''|_Y=K'|_Y$, stabilisieren alle $a_i$ den Raum $K'|_Y$. Multiplikation mit $D_Y$ zeigt dasselbe für $C_Y$. Auf Y sind die Projektivpunkte konstant; insbesondere sind die $a_i$ dort faserkonstante Elemente von $F_0$ (SC). Interpolation liefert die Y-Faserindikatoren, welche $C_Y$ stabilisieren. Da C konstant ist, ist dies eine Zerlegung in konstante Räume

$$C_Y=\bigoplus_y C_y.$$

Auch über einem endlichen $F_0$ kann man die einzelnen Indikatoren als Produkte affiner Funktionen in den beiden Koordinaten konstruieren, indem man für jedes andere Wertepaar eine trennende Koordinate wählt.

**hergeleitet (Prosa)** — (IT9/lineare Algebra) Für jedes y definiere $F_y:C_y\to F_0^B$ durch Wahl eines konstanten Lifts $v\in C$ der Y-Komponente in $C_y$ und anschließende B-Restriktion. Der Wert ist liftunabhängig, denn die Differenz zweier Lifts liegt in $C\cap F^\Omega$, dessen B-Projektion nach IT9 null ist. Die Karten sind konstant und linear; für alle $v\in C$ ist $v|_B=\sum_y F_y(v|_y)$ (mit Skalarkörpererweiterung nach F).

**hergeleitet (Prosa)** — Wähle eine nichtnullte konstante Zeile $l_B$ mit $l_B(\mathcal Q_B)=0$, möglich wegen IT8. Alle ihre drei Komponenten sind nichtnull: Die skalierte Zeile $l_B D_B^2$ annulliert $Z_B$ und $xZ_B$; der Erzeuger von $Z_B$ ist auf allen drei Stellen nichtnull und die x-Werte sind verschieden. Eine Zeile mit höchstens zwei von null verschiedenen Komponenten könnte beide Momente nur annullieren, wenn sie null wäre. Die auf B eingeschränkte Zeile l aus IT-L ist ein nichtnulltes F-Vielfaches dieses $l_B$.

**hergeleitet (Prosa)** — (Brent/FE) Sei $a_i(y)$ der konstante normierte Wert einer Y-Faser. Für einen konstanten Lift $v$ aus $C_y$ gilt

$$(E_i-a_i(y)D)v\in\mathcal Q\cap F^\Omega.$$

Die Zugehörigkeit zu $\mathcal Q$ folgt aus $v\in C$, die verschwindende Y-Projektion aus der Faserwahl. Auf B ergibt sich

$$l_B(E_i-a_i(y)D)F_y=0.$$

Da $l_B$ und $F_y$ konstant sind, können die Koeffizienten von z separat verglichen werden:

$$l_B A_i F_y=a_i(y) l_B A_0 F_y,\qquad
l_B B_i F_y=a_i(y) l_B B_0 F_y.\tag{IT10}$$

Dies ist die neue konstante Kopplung, die in einem bloßen Momentenmodell bei festem z fehlt.

### 4.3 Dimensionskappe pro Y-Faser

**hergeleitet (Prosa)** — (FE/FP4) Die drei Rohmatrizen auf B sind linear unabhängig. Wäre ihr Spann höchstens zweidimensional, so wäre der Zeilenraum ihrer vier Rohkomponenten auf den drei Stellen höchstens zweidimensional. Die beiden unabhängigen Zeilen $D|_B,E_\lambda|_B$ liegen darin und würden den ganzen Raum aufspannen (x hat drei verschiedene Werte). Dann läge auch $B_0|_B$ in diesem Spann, und $b_0|_B$ wäre affin in x, gegen FP4. Unabhängigkeit über F und über $F_0$ sind hier gleichwertig.

**hergeleitet (Prosa)** — (IT10) Daher ist die konstante Abbildung

$$T_B:F_0^B\longrightarrow V_0\otimes F_0^2,\qquad v\longmapsto\sum_{t\in B} (l_B)_t v_t\alpha_t$$

injektiv und hat Bild eine Hyperebene $W_B$ der Dimension drei. Sei $\rho$ die bis auf Skalierung eindeutige nichtnullte lineare Rohrelation, die $W_B$ annulliert. Gleichung IT10 besagt exakt

$$T_B(F_y(C_y))\subset W_B\cap (F_0 y\otimes F_0^2).\tag{IT11}$$

Hier bezeichnet y einen konstanten linken Vertreter der Y-Faser, beispielsweise $(1,a_1(y),a_2(y))^{\mathsf t}$ im ursprünglichen Rahmen. Liegt y nicht in der festen linken Ebene $V_0$, ist der Schnitt null, somit $F_y=0$. Liegt y in $V_0$, ist der rechte Raum zweidimensional; die zusätzliche Gleichung $\rho(y\otimes v)=0$ reduziert ihn auf eine Dimension, außer wenn $\rho(y\otimes -)$ identisch null ist. Ist $\rho$ vom Rang zwei (als Bilinearform auf $V_0\times F_0^2$), gibt es keinen solchen projektiven Punkt. Ist sie vom Rang eins, gibt es genau einen, nämlich ihren linken Kern. Folglich

$$\operatorname{rk}F_y\le\begin{cases}
0 & y\notin V_0,\\
1 & y\in V_0,\ \rho(y\otimes -)\ne0,\\
2 & y\in V_0,\ \rho(y\otimes -)=0.
\end{cases}\tag{IT12}$$

Außerdem ist $\operatorname{rk}F_y\le\dim C_y$, insbesondere höchstens eins für eine einfache Y-Faser. Die Formel benutzt weder einen algebraischen Abschluss noch eine Einschränkung an die Charakteristik.

### 4.4 Die sieben Momente erzwingen fünf Kopplungsdimensionen

**hergeleitet (Prosa)** — (AT5–AT7/Brent/FE) Verwende die ursprüngliche Form L, den Faseraggregator G des Atomtests, $G(v)_e=\sum_{t\in e}L_t v_t$, und $V=G(J)$. Alle hier benutzten Faserfunktionen sind wohldefiniert: x ist faserkonstant, c und bc sind auf Y null, auf Ω gilt FE. Die vier Zeilen $1,x,x^2,c$ annullieren V. Die beiden Formen $x^3$ und $xc$ sind auf V unabhängig (AT §3.1). Ferner annullieren beide $G(h_0)$, während $bc$ dort nichtnull ist. Daher sind die drei Momentenformen $x^3,xc,bc$ auf V unabhängig, insbesondere $\dim V\ge3$.

Die lineare Abbildung $V\to F^E/V$, $u\mapsto xu\bmod V$, hat Rang mindestens zwei: Die auf V verschwindenden Zeilen $x^2$ und c liefern nach Multiplikation mit x genau die unabhängigen Formen $x^3$ und $xc$. Deshalb gilt

$$\dim G(S)=\dim(V+xV)\ge\dim V+2\ge5.\tag{IT13}$$

Die Gleichheit folgt aus $S=JP_1$ und der affinen Darstellung der beiden $a_i$ in x auf dem Träger von L. Dieses Argument ist auch dann gültig, wenn x auf einer Stelle null ist; es invertiert x nicht.

**hergeleitet (Prosa)** — (IT9–IT12/Brent/SC) Betrachte die Bilder unter G der skalierten konstanten Lifts aus einer einzelnen Y-Faser y. Auf B ist das Bild durch $D_B^{-1}F_y$ bestimmt. Auf Y hat es höchstens den Aggregatwert in Faser y. Dieser Wert ist aber durch das B-Bild bestimmt: Für jeden solchen Lift gilt $L(D^{-1}v)=0$, weil $D^{-1}v\in S$. Da L außer B und der Y-Geraden keine Unterstützung hat, ist der Y-Aggregatwert genau das Negative der Summe der B-Aggregatwerte (falls y nicht zum Träger gehört, ist er null). Somit hat der aggregierte Bildraum eines einzelnen Faserlifts Dimension höchstens $\operatorname{rk}F_y$. Der zusätzlich mögliche Liftkern $C\cap F^\Omega$ trägt nichts bei, weil seine B-Projektion nach IT9 null ist. Zusammen mit $F_y=0$ außerhalb der Ebene folgt

$$\dim G(S)\le\sum_{y\in V_0}\operatorname{rk}F_y.$$

Kombination mit IT13 ergibt (IT-Y). Sind $b_Y$ Y-Fasern auf der Geraden vorhanden, folgt die explizite neue Kappe

$$5\le\sum_y\operatorname{rk}F_y\le b_Y+\mathbf{1}_{\{\rho\text{ Rang eins und ihr linker Kern eine Y-Faser}\}}.\tag{IT14}$$

Der letzte zusätzliche Summand kann nur genutzt werden, wenn diese spezielle Faser tatsächlich zwei unabhängige Kopplungsrichtungen besitzt. Bei $b_Y=4$ und ausschließlich einfachen Y-Fasern ist das ausgeschlossen. Bei $b_Y=4$ und Rang-zwei-Relation ist es unabhängig von Fasergrößen ausgeschlossen. Auch bei einer Rang-eins-Relation ohne ihre Ausnahmefaser ist es ausgeschlossen. Für eine Rang-eins-Relation mit Ausnahmefaser und $\operatorname{rk}F_y=2$ bleibt der Vier-Faser-Fall offen. Bei fünf oder mehr Y-Fasern liefert IT14 im Allgemeinen keinen Widerspruch.

**offen** — Diese Herleitung setzt genau drei **Summanden** auf drei Ω-Fasern im Ausnahmeblock voraus. Bei mehrfach besetzten Ω-Fasern sind $\dim M_B=2$, Konstanz von $\mathcal Q_B$ und IT9 nicht automatisch verfügbar. Die offene allgemeine Drei-Faser-Frage darf daher nicht mit dem einfachen Fall identifiziert werden. Ebenso folgt nicht ohne einen weiteren Satz, dass $F_y$ im Rang-eins-Ausnahmefall höchstens eins hat.

## 5. K-Stabilität, Syzygien und die genaue zweite Restlücke

**hergeleitet (Prosa)** — (Brent/AT1a) Für jede Hebung $\kappa(j)=\pi(j)-b_0j=j_0+a_1j_1+a_2j_2$ gilt

$$c_i j-a_i\kappa(j)\in S,\qquad c_i\pi(j)\in K''.$$

Die Klasse von $a_i a_kj$ modulo $S\oplus Z$ ist $\tau_i\tau_k\psi(j)[\omega]$, die von $c_i j$ ist $\tau_i\phi(j)[\omega]$. Die erste Relation liefert $\phi=\psi K$ auf ganz J (AT2). Für $h\in H_\lambda$ gilt $x\kappa(h)\in S+Z$ und $x^2\kappa(h)\in K''$. Aus der Darstellung von $\kappa(h)$ folgt $\psi(Kh)=0$. Diese Aussage ist stärker als eine beliebige Dimensionsabschätzung, aber schwächer als $Kh\in H_\lambda$.

**hergeleitet (Prosa)** — (Symmetrie) Der neue Versuch über Kubiken ergibt im Quotienten exakt

$$P(a_l a_i a_k j)=\tau_l\tau_i\tau_k\psi(j)w,\qquad P(a_lc_i j)=\tau_l\tau_i\phi(j)w.\tag{IT15}$$

Daraus folgt $P(a_l a_i a_k Kh)=0$ für jedes $h\in H_\lambda$. Auch liegen alle $a_i a_kKh$ in $S+Z$, da $\psi(Kh)=0$. Dies ist eine tatsächlich verfügbare schwächere Stabilität:

$$K(H_\lambda)\subset\{j\in J:P_2(a)j\subset S+Z\}.\tag{IT16}$$

Die zusätzliche Aufnahme von Grad-null- und Grad-eins-Produkten ist gerechtfertigt durch $JP_1=S$. IT16 fordert nicht $xKh\in J$ und nicht $c_\lambda Kh\in S+Z$. Gerade der zweite dieser Schlüsse wäre zur zweiten Iteration nötig, denn $[c_\lambda Kh]=\tau_\lambda\phi(Kh)[\omega]$.

**hergeleitet (Prosa)** — (Brent/Symmetrie) Wenn eine Hebung K tatsächlich $K(H_\lambda)\subset H_\lambda$ erfüllte, wäre AT3 unmittelbar, ebenso bei der schwächeren Bedingung $K(H_\lambda)\subset\ker\phi$. Eine sinnvolle **lokale** hinreichende Stabilität ist die folgende: Für jede aktive L-Wahl sei $G(KH_\lambda)\subset\{u\in V:xu\in V\}$. Dann verschwindet $L(xcKh)$, da c V annulliert, und nach IT-AT/AT §3.1 der aktive projizierte Rang. Man muss also nicht zwingend eine globale Hebung in $H_\lambda$ finden. Der konkrete fehlende lokale Schritt ist

$$G(KH_\lambda)\subset\ker(xc|_V)\quad\text{(auf der Ausnahmegeraden)}.\tag{IT17}$$

Er ist äquivalent zur gesuchten Formfrage für diese aktive Form. IT16 gibt bislang nur $G(KH_\lambda)\subset\ker(x^3|_V)$.

**offen** — Ich konnte aus der Wirkung von K auf Syzygien keine stärkere Stabilität für Grad 0 ableiten. Die Hebung ist nicht eindeutig: Ihre Differenz ist die Kontraktion einer Syzygie. Die Identität $\psi K=\phi$ bleibt unabhängig von dieser Wahl, und $\psi K^2 h$ auf $H_\lambda$ ebenfalls (AT §1.1). Daraus folgt jedoch nicht, dass die Änderung der Hebung in $H_\lambda$ liegt oder dass eine geeignete Wahl $K(H_\lambda)\subset H_\lambda$ erzwingt. Im lokalen Modell des Anhangs kann $K(H_\lambda)\not\subset H_\lambda$ bei einer Spezialisierung sogar zusammen mit allen dortigen Nullinklusionen auftreten. Das Modell besitzt nicht die vollständigen Brent-Ausgaben und ist deshalb kein Widerlegungsbeleg für die Stabilität bei echten Verfahren.

**offen** — Die Suche im Grad 0 ist durch IT7 und IT14 zu fokussieren: (i) mehr als drei Ω-Summanden bzw. mehr als drei Ω-Fasern, oder (ii) drei einfache Ω-Fasern mit mindestens fünf gewöhnlichen Y-Kopplungsdimensionen, oder (iii) der verbleibende Rang-eins-Fall mit vier Y-Fasern einschließlich einer doppelt wirksamen Ausnahmefaser. Für (ii)/(iii) sind IT8–IT12 als konstante lineare Bedingungen hinzuzunehmen. Keine dieser Bedingungen darf ohne vollständiges (IT-Br) und die generischen Rangbedingungen als Konstruktionsnachweis gewertet werden.

## 6. Getrennter lokaler Drei-plus-vier-Versuch (kein Gegenverfahren)

**hergeleitet (Prosa)** — Ich habe den kleinsten vom Auftrag genannten Grad-0-Versuch über $\mathbb Q$ zunächst bei $z=0$ mit drei einfachen Ω-Fasern $x=0,1,2$ und vier einfachen Y-Fasern $x=3,4,5,6$ aufgebaut. Die Rohspalten sind

$$A_t=(1,x_t,0)^{\mathsf t},\qquad B_t=(b_t,x_t b_t+c_t,0)^{\mathsf t},$$

mit $c=(1,1,1,0,0,0,0)$ und $b=(0,1,4,0,0,0,0)$. Der Minor ist c, so dass genau die ersten drei Stellen Rang zwei haben. SC gilt generisch, da $D=1+zb$ nirgends das Nullpolynom ist. FE folgt aus den konstanten Rohmatrizen, und die Fasern sind verschieden, wie ihre Werte bei $z=0$ zeigen. Die Rohspalten auf den sieben Stellen spannen eine feste linke Ebene; ihre Rohmatrizen spannen zusammen vier Dimensionen. Die rohe FP5-Grad-0-Geometrie und IT7 allein verbieten diese Konfiguration daher nicht.

**hergeleitet (Prosa)** — Bei $z=0$ setze $L=(1,\ldots,1)$, $G=\mathrm{id}$ und R als Matrix der sieben Zeilen $(1,x,x^2,x^3,c,xc,bc)$. Ihr Determinant ist 24. Wähle $J=V$ mit Basis $j_3,j_5,h$, den Spalten von $R^{-1}$ zu den drei Indizes $3,5,6$ (nullbasierte Indizes). Dann ist $J=\ker(1,x,x^2,c)$, und $\psi=(1,0,0)$, $\phi=(0,1,0)$ sind die beiden unabhängigen Formen in dieser Basis. Mit

$$K=\begin{pmatrix}0&1&0\\0&0&-1\\0&0&0\end{pmatrix}$$

gilt $h,xh\in J$, $\psi K=\phi$, $\phi K=-(0,0,1)$ und $\psi K^2h=-1$. Hier ist also $Kh\notin H_\lambda$, weil $L(xcKh)=-1$ (ein Element von $H_\lambda$ muss dieses Moment null haben). Die ursprünglichen sieben Momente widersprechen AT3 für sich genommen nicht.

**hergeleitet (Prosa)** — Ich habe außerdem versucht, konstante p,q für diese lokale Konfiguration zu wählen, so dass die Nullinklusionen von Brent nicht nur als einzelne Momentenbedingungen, sondern vektoriell gelten. Schreibe $V$ jetzt auch für die $7\times3$-Basismatrix, $X=\operatorname{diag}(x)$, $B=\operatorname{diag}(b)$, $C_c=\operatorname{diag}(c)$. Setze $q=V$, $p=B V+XVK+VU_0$ und $S_0=V+XV$ (Spann der Spalten). Löse die linearen Bedingungen $Bp,(XB+C_c)p,(XB+C_c)V-Xp\subset S_0$. Die Rechnung liefert eine Lösungsfamilie; ich wähle die freien ersten drei Parameter null. Damit gilt $\kappa(j)$ tatsächlich in $S_0$, und die lokalen Nullinklusionen gelten als Vektorgleichungen. Die Rohspalten der drei Brent-Nullfamilien spannen den konstanten Raum $C_0=S_0$ vom Rang fünf. Da $S_{\rm raw}(0)=C_0$, gilt generisch $S_{\rm raw}(z)=C_0$ ebenfalls. Die Scherung ist hier also echt polynomiell mit konstanten p,q, nicht nur eine beliebige Wahl eines J bei jedem z.

**hergeleitet (Prosa)** — **Scheitern 1 (generischer Rang):** Bei $z=0$ hat $Q_0=S_0+xS_0$ Rang sechs, generisch hat aber $\mathcal Q(z)=D(z)C_0+E_1(z)C_0$ Rang sieben. Die Y-Projektion hat sowohl vor als auch nach Multiplikation Rang vier. Das gerichtete H bleibt generisch eindimensional, aber sein projizierter Fehler ist generisch null, weil $\mathcal Q(z)$ bereits der gesamte lokale Koordinatenraum ist. Somit kann die spezialisierte aktive Rechnung nicht als generische Konfiguration im gewünschten Profil verwendet werden. Dies illustriert konkret die fehlende Konstanz-/Kopplungsbedingung IT8–IT14.

**hergeleitet (Prosa)** — **Scheitern 2 (vollständige Ausgaben):** Selbst bei $z=0$ gibt es auf diesem lokalen Raum keinen Ausgabemorphismus für die vollständige Zweizeilen-Matrixmultiplikation mit $m=3$: Die Dimension von $C_0$ ist fünf, und $[C_0,B_0q,B_1q]$ hat Rang sieben statt der für die sechs unabhängigen Ausgabevektoren nötigen elf. Erst recht ist dies kein Verfahren für drei linke Zeilen. Eine Einbettung in einen größeren Tensor mit zusätzlichen gekoppelten Summanden, bei der das gewünschte globale Profil erhalten bleibt, ist nicht konstruiert worden. IT-T7 ist in diesem Modell gerade nicht erfüllt. Der lokale Rang von C0 und die obigen Bedingungen sind keine globalen d/g-Werte eines Verfahrens.

### 6.1 Ausgeführtes Skript (SymPy, exakte rationale Arithmetik)

```python
import sympy as s
x=s.Matrix([0,1,2,3,4,5,6]); b=s.Matrix([0,1,4,0,0,0,0]); c=s.Matrix([1,1,1,0,0,0,0]); X=s.diag(*x); B=s.diag(*b); C=s.diag(*c); one=s.ones(1,7)
R=s.Matrix.vstack(one,one*X,one*X**2,one*X**3,c.T,c.T*X,c.T*B)
V=R.inv()[:,[3,5,6]]; j3,j5,h=[V[:,i] for i in range(3)]
K=s.Matrix([[0,1,0],[0,0,-1],[0,0,0]])
S=V.row_join(X*V); M=S.row_join(X**2*V)
print('R =', R.tolist()); print('det =', R.det(), 'ranks R, V, S, M =', R.rank(),V.rank(),S.rank(),M.rank())
print('R*V =', (R*V).tolist());print('R*X*h =',list(R*X*h));print('K =',K.tolist(),'psi*K =',list(s.Matrix([[1,0,0]])*K),'phi*K =',list(s.Matrix([[0,1,0]])*K),'psi*K^2*h =',(K**2)[0,2])
# alpha entries (A0,A1,B0,B1), rows = summands
A=s.Matrix([[1,x[i],b[i],x[i]*b[i]+c[i]] for i in range(7)])
print('alpha ranks Omega/Y/all =',A[:3,:].rank(),A[3:,:].rank(),A.rank())
# Necessary scalar local conditions: pi = b*j + x*V*K*j + V*U*j.
U=s.Matrix(3,3,s.symbols('u0:9'));Pi=B*V+X*V*K+V*U; Bl=X*B+C
F=s.Matrix.vstack(one*B*Pi,one*X*B*Pi,one*Bl*Pi,one*X*Bl*Pi)
print('projected scalar second Brent solutions:',s.linsolve(list(F),list(U)))
# Stronger local Br requires b*pi, b_lambda*pi and b_lambda*j - x*pi all in S.
N=s.Matrix.hstack(*S.T.nullspace()).T
E=s.Matrix.vstack(N*B*Pi,N*Bl*Pi,N*(Bl*V-X*Pi))
print('full local S membership solutions:',s.linsolve(list(E),list(U)))
# Take a concrete solution and make p,q constant raw coefficient maps.
p=Pi.subs(dict(zip(list(U),[0,0,0,0,2,-3,0,6,-9])));q=V
A0=s.eye(7); A1=X; B0=B; B1=Bl
Craw=q.row_join(X*q).columnspace(); C0=s.Matrix.hstack(*Craw)
rawrel=A0*q
for Mi in [A1*q,B0*p,B1*p,B0*q-A0*p,B1*q-A1*p]:rawrel=rawrel.row_join(Mi)
print('raw relation span rank =',rawrel.rank(),'C0 rank =',C0.rank(),'combined =',C0.row_join(rawrel).rank())
z=s.symbols('z');D=A0+z*B0;L=A1+z*B1;Qz=q-z*p
# Polynomial matrices, use DomainMatrix for exact rank over Q(z).
def rk(M):return M.to_DM().to_field().rank()
Sraw=(D*Qz).row_join(L*Qz);Qraw=(D*C0).row_join(L*C0)
print('generic ranks Sraw,Qraw,C0|Y,Qraw|Y =',rk(Sraw),rk(Qraw),rk(C0[3:,:]),rk(Qraw[3:,:]))
Sy=(L*Qz).row_join(-D*Qz)
ns=Sy.nullspace();print('dim Hlambda =',len(ns))
for u in ns:
    hz=Qz*u[:3,:];f=D.inv()*hz; image=B0*C*f
    print('rank augmented Qraw =',rk(Qraw.row_join(image)))
# Full Brent feasibility test for plane rows, m=3.  Output map must kill C0 and map B_i q to 6 independent coordinates.
print('rank(C0, B0*q,B1*q) =',rk(C0.row_join(B0*q).row_join(B1*q)),'required =',C0.cols+6)
```

### 6.2 Tatsächliche Rohausgabe

```text
R = [[1, 1, 1, 1, 1, 1, 1], [0, 1, 2, 3, 4, 5, 6], [0, 1, 4, 9, 16, 25, 36], [0, 1, 8, 27, 64, 125, 216], [1, 1, 1, 0, 0, 0, 0], [0, 1, 2, 0, 0, 0, 0], [0, 1, 4, 0, 0, 0, 0]]
det = 24 ranks R, V, S, M = 7 3 5 6
R*V = [[0, 0, 0], [0, 0, 0], [0, 0, 0], [1, 0, 0], [0, 0, 0], [0, 1, 0], [0, 0, 1]]
R*X*h = [0, 0, 0, 72, 0, 1, 3]
K = [[0, 1, 0], [0, 0, -1], [0, 0, 0]] psi*K = [0, 1, 0] phi*K = [0, 0, -1] psi*K^2*h = -1
alpha ranks Omega/Y/all = 3 2 4
projected scalar second Brent solutions: {(u0, u1, u2, 0, 2, -3, 0, 6, -9)}
full local S membership solutions: {(u0, u1, u2, 0, 2, -3, 0, 6, -9)}
raw relation span rank = 5 C0 rank = 5 combined = 5
generic ranks Sraw,Qraw,C0|Y,Qraw|Y = 5 7 4 4
dim Hlambda = 1
rank augmented Qraw = 7
rank(C0, B0*q,B1*q) = 7 required = 11
```

**hergeleitet (Prosa)** — Die Rechnung benutzt ausschließlich exakte Ränge, Nullräume und lineares Lösen; bei den generischen Rängen `DomainMatrix.to_field()` über dem rationalen Funktionenkörper. Die Daten belegen die Grenzen des lokalen Ansatzes, nicht die Existenz eines Verfahrens. Der Ausschluss in §§2–4 hängt nicht von diesem Skript ab.

## 7. Charakteristik-2-Prüfstein und Abschlussbilanz

**übernommen (Quelle)** — AG-Kurzverfahren §3.2 enthält folgende vier gemessene gekoppelte Charakteristik-2-Profile in der untersuchten Schicht (alle über der Erweiterung $\mathbb F_{2^{12}}$, alle $d_\Omega=d=1$, $g=d_Y=0$):

| Profil | Häufigkeit | m | r | n | $\dim H_\lambda$ | $t_\lambda$ |
|---|---:|---:|---:|---:|---:|---:|
| #3 | 15 | 5 | 26 | 1 | 1 | 0 |
| #6 | 1 | 6 | 31 | 0 | 1 | 0 |
| #8 | 1 | 6 | 32 | 1 | 1 | 0 |
| #16 | 15 | 8 | 41 | 2 | 2 | 0 |

Die vier Kennungen sind `F_2:HK+St2(m=5):seed=1503:R=0:S=10`, `F_2:HK+HK(m=6):seed=1503:R=5:S=0`, `F_2:HK+St3(m=6):seed=1503:R=1:S=10`, `F_2:HK2+St2(m=8):seed=1503:R=0:S=20`. Die getrennten Reproduktionsskripte und Faktorlisten sind nicht auf der Leseliste und wurden nicht geöffnet.

**hergeleitet (Prosa)** — Alle neuen Ausschlüsse verwenden als Ausgangspunkt ausschließlich einen aktiven h0 und die zugehörige nichtnullte duale Form aus IT-L. Bei den vier Profilen gilt bereits $t_\lambda=0$; es gibt gerade kein solches h0. Keine der Herleitungen impliziert $H_\lambda=0$ oder $n>0$. Insbesondere bleibt Profil #6 mit $n=0$, $\dim H_\lambda=1$ zulässig. Die besondere Charakteristik-2-Stelle in IT6 wird mittels FE (eine einzige Faser) behandelt, nicht durch Division durch 2. Somit ist die logische Verträglichkeit mit allen vier Profilen gegeben. Die zugrunde liegenden Brent-Faktoren habe ich nicht erneut numerisch reproduziert. Die aus R8 B.5 bekannten nur bei $2\ne0$ verfügbaren Fehlerbudgets werden in diesem Bericht nicht auf $2=0$ übertragen.

| Kontrollpunkt | Ergebnis |
|---|---|
| 1: AT3/zweite Brent-Relation | **hergeleitet (Prosa)** — IT1–IT4 nutzen die vollen Ausgabeidentitäten; AT3 im Grad 1. **offen** — allgemeine K-Stabilität im Grad 0; schwächere IT16, genaue Restlücke IT17. |
| 2: beide Normalformen | **hergeleitet (Prosa)** — Grad 1 vollständig; Grad 0 Rohspann-Bedingung IT7 und konstantes Kopplungsbudget IT14 für drei einfache Ω-Fasern. |
| 3: Gegenverfahren | **offen** — keines gefunden. Der lokale Drei-plus-vier-Versuch in §6 scheitert sowohl an der generischen Quadratikdimension als auch an den Ausgabeidentitäten; kein Gegenbeispiel. |
| 4: Char.-2-Prüfstein | **hergeleitet (Prosa)** — logisch verträglich; keine erneute numerische Prüfung der vier übernommenen Verfahren. |

**offen** — Ein konkretes nächstes Teilziel im Grad 0 ist bei drei einfachen Ω-Fasern die zusätzliche Kappe $\sum_{y\in V_0}\operatorname{rk}F_y\le4$, oder eine andere Kopplungsbedingung, die IT-Y für aktive h ausschließt. Die isolierte Kappe $\operatorname{rk}F_y\le1$ auch für den Rang-eins-Ausnahmepunkt würde wenigstens den minimalen Vier-Y-Faser-Zweig vollständig ausschließen. Für mehr Ω-Fasern oder mehrfach besetzte Ω-Fasern wäre zunächst eine geeignete Version der Konstanz IT8 bzw. der dualen Kopplungsidentität IT10 zu finden. IT7 ist unabhängig von dieser Konstanz und gilt schon für beliebige Blockgrößen in der Einzeldefektschicht.

**hergeleitet (Prosa)** — Abbruchkriterium wie im Auftrag wiederholt: Ein Ausschluss nur für $d_\Omega=1$ ist ein Kleinfallresultat. Selbst der vollständige Grad-1-Ausschluss ist kein allgemeiner Satz (9) und kein Steigungserfolg; er enthält keine summierbare Verlustschranke für extensive $d_\Omega$. Die Aufgabe wurde deshalb nicht auf weitere Defektstrata ausgedehnt.

## 8. Leseprotokoll und Offenlegung

**übernommen (Quelle)** — Nach der Auftragsdatei wurden ausschließlich die folgenden freigegebenen Dateien bzw. Abschnitte am oben genannten Commit verwendet. Die Pfade der letzten fünf Einträge sind relativ zu `erkundung/steigung-150-31/quadratisch/`.

| Datei | Umfang | Blob |
|---|---|---|
| `CLAUDE.md` | ganz | `a50ce44b9114b81d01f26ba003c4298376d18aed` |
| `versuche/README.md` | ganz | `c98707232e41f9e2475a1ca9b5ad47c3f6b0ca6e` |
| `versuche/V-R9-relativer-rangverlust.md` | ganz | `c506359b000c2460f74ac511fc8ff7ddec0f305e` |
| `chatgpt-atomtest-rangschranke.md` | ganz | `494cbc60ad9c33c1be05a22dabb7fe2465717e71` |
| `fable-rangschranke.md` | §§1–2.6 | `2b959fda717b5ad915ccd87812ef6b7400e3f3bb` |
| `chatgpt-8-rangschranke.md` | B.1–B.5 | `64f617eb9b4c6c0747fce8ac881ebd4b44239537` |
| `antigravity-rangschranke.md` | §§1, 2, 5 | `e87a41eef078ec70724bd3b09b70373d48f54fb4` |
| `antigravity-kurzverfahren-tlambda.md` | §3 | `ed02ee84128a5db35b8d61cf09061d5d7aa3de0b` |

**hergeleitet (Prosa)** — Die längeren bereits im vorangegangenen Atomtest gelesenen Quellabschnitte wurden am fixierten Commit nochmals in den zulässigen Zeilenbereichen abgerufen; die Blob-Identitäten der unveränderten Quellen stimmen überein. Keine Datei der Sperrliste (einschließlich Opus-Gegenlesung) wurde geöffnet. Die Wegekarte wurde in dieser Sitzung nicht erneut geöffnet; ihr Abbruchkriterium ist im Auftrag ausdrücklich wiederholt und wurde übernommen. Kein Schreibzugriff auf GitHub, keine Subagenten, keine Fremdmodellaufrufe und keine Statusänderung. Nur diese eine Markdown-Datei wird ausgeliefert.

**übernommen (Quelle)** — Offenlegung nach `CLAUDE.md`: Allgemeiner früherer Projektkontext und der vorige Atomtest waren im Gespräch verfügbar. Die mathematischen Eingaben wurden auf die freigegebenen Quellen dieses Auftrags beschränkt; keine unzulässige Prüf- oder Statusdatei war Grundlage der Rechnungen. Die neuen Herleitungen sind Prosa, nicht unabhängig gegengelesen.
