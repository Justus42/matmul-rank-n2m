Außerhalb der Stufen, ungeprüft, kein Status.

# 4210, Länge 63, Schlupf null: freie Produktauswertung auf dem Spann der Sternkerne

## 0. Ergebnis zuerst

**hergeleitet — TEILAUSSCHLUSS, relativ zu den benannten Beweiseingängen.** Von den 25 Fünftupeln $(\rho,l,h,\delta,s)$ mit Yang-Schlupf null fallen zehn vollständig, über jedem Körper. Alle zehn haben $\rho=8$ und $\delta>0$. Es verbleiben genau die folgenden **15 Fünftupel nach den in diesem Bericht angewandten Tests**:

| $\rho$ | $l$ | $h$ | $\delta$ | $s$ |
|---:|---:|---:|---:|---:|
|8|10|19|0|2|
|8|11|20|0|2|
|8|12|21|0|2|
|8|13|22|0|2|
|9|9|18|0|1|
|9|10|19|0|1|
|9|11|20|0|1|
|9|11|20|1|0|
|9|12|21|0|1|
|9|12|21|1|0|
|9|13|22|0|1|
|9|13|22|1|0|
|9|13|22|2|0|
|10|12|21|0|0|
|10|13|22|0|0|

**hergeleitet.** Der neue Hebel ist eine Verstärkung von (FR) aus dem alten Sättigungsbeweis. Für eine konstante Produktsyzygie sei bei generischer Normierungsrichtung $x_0$

$$Y_N:=\operatorname{span}_x\ker F_x^{x_0}\subset Y$$

**hergeleitet.** der Spann der **vollen Kerne der generischen Einzelsterne**, nicht bloß der gemeinsame Kern $D$. Dann ist die Produktauswertung auf $X\otimes Y_N$ injektiv. Insbesondere, für $n_*=10-\rho$, $a_N=\dim Y_N$, $c_N=\dim\sum_x F_x^{x_0}(Y_N)$ und $j=n_*-s>0$,

$$\boxed{4a_N\le10+c_N,\qquad c_N\le3(a_N-n_*)-1,\qquad a_N\ge n_*+1.}\tag{KNF}$$

**hergeleitet.** Daraus und aus der Klassifikation eines Raums von Abbildungen vom Rang höchstens eins folgt sogar der längenunabhängige notwendige Schluss

$$\boxed{R_z\text{ konstant},\quad j>0\quad\Longrightarrow\quad\rho\ge9}\tag{K9}$$

**hergeleitet.** im Format $\langle4,2,10\rangle$. Der Beweis benutzt weder die Multiplikationssättigungen noch die alte Bedingung (R3*), sobald Konstanz hergestellt ist. Er erfasst damit auch andere Zweige mit tatsächlich konstantem Produktdualraum. Eine Neuauszählung der anderen Schlupfklassen ist nicht Gegenstand dieses Auftrags. Für die vier verbleibenden Profile mit $\rho=9,j=1$ erhält man kleine zusätzliche Strukturbedingungen für $(a_N,c_N)$ (§2.4).

**offen.** Der gesättigte Zweig ist nicht geschlossen. Ansatz II quantifiziert das verbleibende vektorwertige Polynomproblem für $s=2$, liefert aber keinen weiteren Ausschluss. Für $s=0,1$ kann der zweifache Q20-Unterraum weiterhin nicht vorausgesetzt werden. Die Liste oben ist keine Liste realisierbarer Zerlegungen. Keine neue Ranguntergrenze 64, keine Verfahrenssuche, kein Lean, keine Prüfung nach Abschnitt 5. Zwei Ansätze, danach Abbruch.

## 1. Lesestand und Eingänge

**übernommen (Quelle: GitHub).** Lesestand: [`4e558924fbe9646346d063f6827c761766ef440a`](https://github.com/Justus42/matmul-rank-n2m/commit/4e558924fbe9646346d063f6827c761766ef440a), Merge #1280 („Ablage Kettenlesung, Länge 63, zwei Aufträge“), der Aufnahme-Merge des vorliegenden Auftrags auf main. Der beim ersten Abruf sichtbare Kopf war bereits #1281 (`19b02f1dad071a96764a134e3d85331eafba9f3a`). Ich beziehe mich auf #1280; die Auftragsdatei ist dort vorhanden und ihr Blob stimmt mit dem ersten Abruf überein. Nur lesender Zugriff.

**übernommen (Quelle: Repo am Auftragsstand).** Gelesene Eingänge: [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/4e558924fbe9646346d063f6827c761766ef440a/erkundung/n2n/auftrag-chatgpt-4210-laenge63-schlupf0.md), [Länge 63](https://github.com/Justus42/matmul-rank-n2m/blob/4e558924fbe9646346d063f6827c761766ef440a/erkundung/n2n/chatgpt-4210-laenge63.md) §§2.3–2.4, 3, 4 und 5; [Gesättigt, Länge 62](https://github.com/Justus42/matmul-rank-n2m/blob/4e558924fbe9646346d063f6827c761766ef440a/erkundung/n2n/chatgpt-4210-gesaettigt.md) §§1–3. Die Kennzeichen (KON), (ROOT), (FR), (STR), (Q20), (POL), (PL), (SB63), (SN), (B4) haben die Bedeutung dieser Vorberichte. Die alten Filterbedingungen werden relativ zur Kette übernommen, nicht nochmals vollständig gegengelesen. Keine neue externe mathematische Quelle.

**übernommen (Quelle: Länge 63 §§2.1, 2.3–2.4).** Für eine hypothetische Zerlegung der Länge 63 mit Schlupf null arbeite über $F=k(z)$ nach geeigneter Erweiterung des Konstantenkörpers $k/K$. Wir dürfen $k$ algebraisch abgeschlossen annehmen. $X=F^4,Y=F^{10}$. Die originalen Zeilen sind $a_t(z)=A_t+z C_t\in X^*$, $b_t(z)=B_t+z J_t\in Y^*$, mit konstanten Koeffizienten und konstantem Ausgabekanal $W$. Die unnormierte Produktauswertung ist $M_z(x\otimes y)=(a_t(z)(x)b_t(z)(y))_t$. Die vier Brent-Gleichungen lauten

$$W(ab)=0,\qquad W(\dot a b)=I,\qquad W(a\dot b)=-I,\qquad W(\dot a\dot b)=0.\tag{B4}$$

**übernommen (Quelle: dieselbe).** Schreibe $\mathcal L_z=\ker M_z$, $R_z=\mathcal L_z^\perp\subset X^*\otimes Y^*$. Der Rang von $M_z$ ist $10+l$; $\dim\mathcal L_z=30-l$. Der Schlupf ist $\upsilon=9+l-h$. Bei $\upsilon=0$ liefert (SB63) $\Delta=\eta_1=\eta_2=0$, also beide Sättigungen. Aus (KON) folgt Konstanz von $\mathcal L_z$ und $R_z$ im strengen Sinn: definiert über $k$, nicht bloß mit verschwindender Ableitung. Wir schreiben fortan $R,\mathcal L$ und benutzen den konstanten Quotienten

$$\overline P=(X\otimes Y)/\mathcal L,\qquad \overline M:X\otimes Y\longrightarrow\overline P.$$

**hergeleitet.** Die echte Auswertung $M_z$ faktorisiert über $\overline M$ mit einer injektiven Abbildung $\overline P\to F^{63}$. Die folgende Rechnung kann daher im konstanten Quotienten statt im variablen Koordinatenbild ausgeführt werden. (SN) bleibt in Kraft: $\overline M(x\otimes y)\ne0$ für $x,y\ne0$, auch nach Körpererweiterung. Insbesondere hat $\overline M(x\otimes Y)$ für jede Nichtnullrichtung $x$ Dimension zehn.

**übernommen (Quelle: Länge 63 §2.1).** Wähle $x_0$ generisch konstant, $u=a(x_0)$ koordinatenweise nichtnull, und eine Ergänzung $V$ von $Fx_0$ in $X$ (Dimension drei). Setze $\overline B=\overline M(x_0\otimes Y)$, $L=\overline P/\overline B$, $F_x(y)=\overline M(x\otimes y)\bmod\overline B$. $D=\bigcap_{x\in V}\ker F_x$, $s=\dim D$, $U=Y/D$, $\rho$ der generische Sternrang, $j=10-s-\rho$, $\delta=\dim\sum_{w\in V} F_w(\ker F_x)$ für generisches $x\in V$. Die Sternränge, $D$ und $\delta$ stimmen mit der koordinatenweise normierten Fassung überein. Der Koszulrang $h$ ist der Rang der Abbildung

$$H(v_1,v_2,v_3)=(f_2v_1+f_3v_2,-f_1v_1+f_3v_3,-f_1v_2-f_2v_3)$$

**übernommen (Quelle: dieselbe).** auf $U^3$, wobei $f_i$ die induzierten Sterne für eine Basis von $V$ sind. Alle Sterne sind in $x$ linear, und $F_{x_0}=0$.

## 2. Ansatz I: freie Produktauswertung auf dem generischen Kernspann

### 2.1 Die Wurzelfunktionale erfassen mehr als den gemeinsamen Kern

**übernommen (Quelle: Gesättigt §2.2, (PEN) und (ROOT)).** Weil $R$ konstant ist, liegen die drei Koeffizienten von $a_t(z)\otimes b_t(z)$ einzeln in $R$:

$$A_t\otimes B_t,\qquad A_t\otimes J_t+C_t\otimes B_t,\qquad C_t\otimes J_t\in R.$$

**hergeleitet (Nachvollzug).** Setze $g_t=C_t\otimes B_t\bmod R\in\mathcal L^*$. Aus der zweiten und vierten Brent-Gleichung folgt durch Koeffizientenvergleich $W(CB)=I$. Also spannen die $g_t$ ganz $\mathcal L^*$: Ein Element $\zeta\in\mathcal L$, das von allen $g_t$ annulliert wird, hat $(CB)(\zeta)=0$ und damit $\zeta=0$. Nenne $t$ aktiv, wenn $g_t\ne0$. Dann sind $A_t,C_t$ unabhängig: Bei statischer linker Zeile wäre nach Kürzen des gemeinsamen linearen Skalars sowohl der konstante als auch der lineare Koeffizient der verbleibenden Produktzeile in $R$, somit $g_t=0$. Analog ist auch der rechte Pencil an einem aktiven Index echt bewegt.

**hergeleitet (Nachvollzug).** Wähle $x_0$ zusätzlich so generisch, dass $C_t(x_0)\ne0$ für jeden aktiven Index. Dies ist neben der Einheitsbedingung und den generischen Profilbedingungen möglich, da nur endlich viele zusätzliche nichtleere offene Bedingungen vorkommen. Für aktives $t$ setze

$$z_t=-A_t(x_0)/C_t(x_0),\qquad v_t=a_t(z_t),\qquad d_t=b_t(z_t).$$

**hergeleitet.** Dann $v_t\ne0$, $v_t(x_0)=0$ und $d_t\ne0$, letzteres auch deshalb, weil $g_t=C_t\otimes d_t\bmod R$ aus $C_t\otimes J_t\in R$ folgt. Der Tensor $v_t\otimes d_t$ liegt in $R_0=\{r\in R:r(x_0,-)=0\}$. Für eine Richtung $x$ mit $v_t(x)\ne0$ ist deshalb

$$d_t\in R_0(x,-)=\operatorname{im} F_x^*=(\ker F_x)^\perp.$$

**hergeleitet.** Die Gleichheit der beiden Räume folgt durch Dualisierung von $F_x:Y\to\overline P/\overline B$, denn $R_0$ ist der Dualraum von $\overline P/\overline B$. Es wird nur eine polynomiale Originalzeile an $z_t$ ausgewertet, kein rationaler Nenner an seinem Pol.

**hergeleitet.** Definiere $B_{\rm W}=\operatorname{span}_F\{d_t:t\text{ aktiv}\}$ und $Y_{\rm W}=B_{\rm W}^\perp\subset Y$. Für jedes $x$ aus einer dichten offenen Richtungsmenge gilt $\ker F_x\subset Y_{\rm W}$. Die offene Menge kann man als Schnitt der generischen Profilmenge mit den endlich vielen Bedingungen $v_t(x)\ne0$ wählen. Sei $Y_N$ der Spann der Kerne auf dieser Menge. Er hängt nicht von der Verkleinerung der Menge ab: Auf der Maximalrangmenge sind die Kerne ein rational beschriebenes Unterraumbündel; jedes feste lineare Funktional, das sie auf einer dichten offenen Menge annulliert, annulliert sie auf der ganzen Maximalrangmenge. Dies folgt z.B. durch Minoren der gestapelten Matrix aus $F_x$ und dem Funktional. Insbesondere darf man nach Festlegung von $Y_N$ weiterhin generische Richtungen und generische Basen wählen.

**hergeleitet (Lemma KNF-I).** Die Einschränkung von $\overline M$ auf $X\otimes Y_{\rm W}$ ist injektiv. Denn jedes $g_t$ annulliert $(X\otimes Y_{\rm W})\cap\mathcal L$: Für einen aktiven Index folgt dies aus dem Vertreter $C_t\otimes d_t$; ein inaktiver Index liefert ohnehin das Nullfunktional auf $\mathcal L$. Da die $g_t$ ganz $\mathcal L^*$ aufspannen, ist der Schnitt null. Wegen $Y_N\subset Y_{\rm W}$ gilt insbesondere

$$\boxed{\overline M|_{X\otimes Y_N}\text{ injektiv}.}\tag{KNF-I}$$

**hergeleitet.** Dies ist die gesuchte Verstärkung des alten (FR). Dort wurde nur die Inklusion $D\subset B_{\rm W}^\perp$ verwendet. Die Wurzelauswertung liefert tatsächlich die Inklusion jedes generischen Sternkerns. Für $D\subset Y_N$ erhält man den alten Schluss $4s\le10$ zurück, da $\overline M(X\otimes D)\subset\overline B$. Für $Y_N$ liegt das Bild nicht notwendig in $\overline B$, sodass man im folgenden Schritt seine zusätzliche Bilddimension mitzählen muss. (KNF-I) ist keine Aussage, dass $Y_N$ selbst ein voller Rückkehrkern wäre.

### 2.2 Die freie Kernspann-Bilanz und ihre Striktheit

**hergeleitet.** Schreibe $n_*=10-\rho$ für die generische Dimension der vollen Sternkerne, $a_N=\dim Y_N$, $C_N=\sum_{x\in V} F_x(Y_N)$ und $c_N=\dim C_N$. Man hat $D\subset Y_N$ und $a_N\ge n_*$. Falls $j=n_*-s>0$, gilt sogar $a_N\ge n_*+1$: Bei Gleichheit wäre jeder generische Kern gleich $Y_N$, also würden alle generischen $F_x$ diesen Raum annullieren. Durch Linearität in $x$ täten dies alle Richtungen, im Widerspruch zu $s<n_*$. Für generisches $x$ ist $\ker(F_x|_{Y_N})=\ker F_x$; folglich ist der generische Rang der eingeschränkten Sterne $a_N-n_*$.

**hergeleitet.** Wegen (KNF-I) hat $\overline M(X\otimes Y_N)$ Dimension $4a_N$. Sein Bild in $\overline P/\overline B$ ist genau $C_N$, sein Schnitt mit $\overline B$ hat Dimension höchstens zehn. Also

$$4a_N\le10+c_N.\tag{KNF-II}$$

**hergeleitet.** Für eine generische Basis $x_1,x_2,x_3$ von $V$ haben die Bilder $F_{x_i}(Y_N)$ jeweils Dimension $a_N-n_*$ und ihre Summe ist $C_N$. Deshalb $c_N\le3(a_N-n_*)$. Bei $j>0$ ist Gleichheit ausgeschlossen. Wäre Gleichheit, lägen die drei Bilder direkt. Für $x=\alpha_1x_1+\alpha_2x_2+\alpha_3x_3$ mit sämtlichen $\alpha_i\ne0$ wäre dann

$$\ker(F_x|_{Y_N})=\bigcap_{i=1}^3\ker(F_{x_i}|_{Y_N})=D.$$

**hergeleitet.** Die letzte Gleichheit benutzt, dass die drei Richtungen eine Basis von $V$ bilden und $D\subset Y_N$. Auf der zusätzlich generischen Menge dieser $x$ müsste die linke Seite jedoch Dimension $n_*>s$ haben. Widerspruch. Somit

$$j>0\quad\Longrightarrow\quad c_N\le3(a_N-n_*)-1.\tag{KNF-III}$$

**hergeleitet.** Zusammen mit (KNF-II) ergibt sich $a_N+3n_*\le9$. Das ist die in §0 angekündigte Bilanz (KNF). Man kann die nichtstrikte Fassung $a_N+3n_*\le10$ auch unmittelbar durch die direkten Tensorunterräume $x_0\otimes Y_N$ und $x_i\otimes\ker F_{x_i}$ im Urbild von $\overline B$ unter der injektiven Produktauswertung gewinnen. Der zusätzliche Verlust eins stammt gerade aus der Variation des Kerns.

### 2.3 Ausschluss aller variablen Sternkerne bei rho höchstens acht

**hergeleitet.** Bei $j>0$ gilt $n_*+1\le a_N\le9-3n_*$. Für $n_*\ge3$ ist das unmöglich. Für $n_*=2$ bleibt nur $a_N=3$. Die eingeschränkten Sterne $F_x|_{Y_N}$ haben dann generischen Rang eins, mithin Rang höchstens eins für jede Richtung (Rangminoren). Ihr gemeinsamer Kern hat Dimension $s<n_*=2$.

**hergeleitet (elementares Rang-eins-Lemma).** Ein linearer Raum von Abbildungen vom Rang höchstens eins hat entweder eine gemeinsame Bildgerade oder einen gemeinsamen Kern von Kodimension höchstens eins. Beweis: Fixiere eine nichtnull Abbildung $p\otimes\lambda$. Jede andere nichtnull Abbildung teilt mit ihr mindestens einen proportionalen Faktor, denn die Summe hätte sonst Rang zwei. Existierten sowohl eine Abbildung mit nur gemeinsamem Bildfaktor als auch eine mit nur gemeinsamem Funktionalfaktor, hätte deren Summe Rang zwei. Also teilt die ganze Familie einen Faktor. Dies gilt auch in Charakteristik zwei, da die beiden unabhängigen Funktionale auf geeigneten Argumenten die zwei unabhängigen Bilder getrennt erzeugen.

**hergeleitet.** Im vorliegenden dreidimensionalen Definitionsraum $Y_N$ kann der gemeinsame Kern nicht Kodimension höchstens eins haben, weil er genau $D$ ist und $s\le1$. Also haben die eingeschränkten Sterne eine gemeinsame Bildgerade, somit $c_N=1$. Aber (KNF-II) verlangt $12\le11$. Widerspruch. Insgesamt ist bei $j>0$ notwendigerweise $n_*\le1$, das heißt $\rho\ge9$. Damit ist (K9) bewiesen. □

**hergeleitet.** Die alten Profile mit $\rho=8$, $\delta=1,2$ besitzen alle $s=0$ oder $s=1$, somit $j>0$. Sie fallen unabhängig von $h,l$ und ohne die alten Speziallemmata KL/SL oder eine Konduktor-Gleichheit. Dies sind genau zehn der 25 Ausgangsprofile (§4). Bei $\rho=8$, $\delta=0$, $s=2$ ist $j=0$, $Y_N=D$ und (K9) nicht anwendbar; diese vier Fälle fallen nicht durch den neuen Schluss.

### 2.4 Reststruktur für rho neun mit variablem Einzelkern

**hergeleitet.** Die übrigen variablen Kernprofile haben $\rho=9$, $s=0$, $j=1$, also generische Kernlinien und $n_*=1$. Hier folgt $2\le a_N\le6$. Man kann diese Schranke weiter verbessern, ohne KL oder SL vorauszusetzen: Wähle eine Basis von $Y_N$ aus $a_N$ generischen Kernlinien. Zu jeder solchen Linie $Fy_i$ ist $\sum_{x\in V}F_x(Fy_i)$ ein Raum der Dimension $\delta$, da $\ker F_{w_i}=Fy_i$ für eine generische Richtung $w_i$. Diese Räume spannen zusammen $C_N$. Daher $c_N\le\delta a_N$.

**hergeleitet.** Auch diese Schranke ist strikt. Bei Gleichheit wären die $a_N$ Bildräume in direkter Summe, sodass $F_x|_{Y_N}$ für generisches $x$ injektiv wäre: Jedes $F_x(y_i)$ ist generisch nichtnull, weil $D=0$, und diese Vektoren lägen in getrennten Summanden. Dies widerspricht der generischen Kernlinie. Also $c_N\le\delta a_N-1$. Zusammen mit (KNF-II) und (KNF-III) erhält man

$$4a_N-10\le c_N\le\min\{3(a_N-1)-1,\delta a_N-1\},\qquad c_N\ge\delta.\tag{N9}$$

**hergeleitet.** Für $\delta=1$ erzwingt dies $a_N\le3$. Da bei $a_N=2$ der Bildspann mindestens eine Dimension und bei $a_N=3$ mindestens zwei Dimensionen hat, bleiben nur $(a_N,c_N)=(2,1)$ oder $(3,2)$. Das betrifft die drei Restprofile $(9,l,l+9,1,0)$ für $l=11,12,13$.

**hergeleitet.** Für $\delta=2$ folgt $a_N\le4$. Der Fall $a_N=2$ wäre eine Rang-eins-Sternfamilie auf einem zweidimensionalen Raum mit gemeinsamem Kern null. Nach dem Rang-eins-Lemma hätte sie eine gemeinsame Bildgerade, gegen $\delta=2$. Also $a_N=3$ oder 4. Für $a_N=3$ gibt (N9) $2\le c_N\le5$ und für $a_N=4$ $6\le c_N\le7$. Das betrifft $(9,13,22,2,0)$. Diese Zahlen sind notwendige Bedingungen, keine Klassifikation aller Kernfamilien. Insbesondere ist für $a_N=3,\delta=1$ die Gleichheit $4a_N=10+c_N$ erzwungen, also $\overline B\subset\overline M(X\otimes Y_N)$; für $a_N=4,\delta=2,c_N=6$ gilt dieselbe Schnittgleichheit. Eine Ausnutzung dieser Gleichheit bei Wechsel der Normierungsrichtung bleibt ein möglicher Anschluss.

**offen.** Für diese vier $\rho=9$-Profile reichen die neuen Ungleichungen nicht zum Widerspruch. Bei $j=0$ ist $Y_N=D$ (generische Kerne sind dann alle der gemeinsame Kern), und die Rechnung reduziert sich auf freie Rückkehr. Ich behaupte deshalb weder eine Konstanz von $Y_N$ beim Wechsel von $x_0$ noch eine Rückkehr auf ganz $Y_N$ in die physische Eingabe für alle Richtungen. Letzteres würde gerade die Sternbilder $C_N$ unzulässig vernichten.

## 3. Ansatz II: Polynom- und Konduktorbudgets der gesättigten Restfälle

### 3.1 Zwei freie Rückkehren: der genaue Koszulspielraum

**übernommen (Quelle: Gesättigt §§3.1–3.3; Länge 63 §2.4).** Betrachte die vier Restprofile mit $s=2$, $\rho=8$, $\delta=0$. Aus (FR) ist die Rückkehr $E:X\otimes D\to Y$ injektiv; ihr Bild $Y_*$ hat Dimension acht. (Q20) liefert, in jeder Charakteristik, die injektive gemeinsame Quadrikenauswertung auf $\operatorname{Sym}^2 X\otimes D$. Der Raum $P_D=\overline M(X\otimes Y_*)\subset\overline P$ ist damit zwanzigdimensional und durch diese Polynome identifiziert. Für generisches konstantes $v$ darf man die Normierungsrichtung von $x_0$ zu $v$ wechseln: Der Transport $E(v,D)=D(v)$ aus der alten Rechnung gilt durch Kommutativität der Rückkehr und gleiche generische Dimension zwei. $Y_*$ und $P_D$ bleiben unverändert. Wir benutzen die Beweiseingänge der alten Q20-Rechnung, nicht ihren späteren Koszulwiderspruch bei $h=18$.

**hergeleitet.** Bei einer solchen generischen Normierungsrichtung schreibe

$$a=\dim(P_D\cap\overline M(v\otimes Y))-8.$$

**hergeleitet.** Es gilt exakt $a=2-\operatorname{rk}T_v$, wobei $T_v:Y/Y_*\to\overline P/P_D$ die von $\overline M(v,-)$ induzierte Abbildung ist. Die Formel folgt aus Injektivität von $\overline M(v,-)$ und der Inklusion $\overline M(v\otimes Y_*)\subset P_D$. Der Zielraum von $T_v$ hat Dimension $l-10$. Falls $l>10$, ist der generische Rang von $T_v$ positiv: Ansonsten würden die Bilder aller $v\otimes Y$ in $P_D$ liegen, im Widerspruch zu $\dim\overline P>20$. Folglich ist $a=2$ für $l=10$, $a=1$ für $l=11$ und $a\in\{0,1\}$ für $l=12,13$. Die Fassung aus Länge 62 ($a=0,1$) darf also bei $l=10$ gerade nicht unverändert benutzt werden.

**hergeleitet.** Wähle $v=x_0$ nach diesem Wechsel, $V$ eine dreidimensionale Ergänzung. Setze $S_i=\operatorname{Sym}^i V\otimes D$, $U_*=Y_*/D=S_1$ (Dimension sechs), und $T\subset S_2$ den $a$-dimensionalen Raum der zusätzlichen Schnittrelationen mit $\overline B$. Das Bild $L_0$ von $S_2$ in $L$ ist $S_2/T$, Dimension $12-a$. Auf $U_*$ sind die Sterne nach (POL) tatsächlich Multiplikationen mit $x_i$ modulo $T$; $U/U_*$ hat Dimension zwei.

**hergeleitet.** Vor der Reduktion nach $T$ ist das Koszulbild auf $S_1^3$ der 16-dimensionale Kern von

$$\theta:S_2^3\to S_3,\qquad(g_1,g_2,g_3)\mapsto\sum_i x_i g_i.$$

**hergeleitet.** Begründung: $\theta$ ist surjektiv (jedes kubische Monom besitzt einen linearen Faktor), sein Kern hat Dimension $36-20=16$. Die Koszulabbildung auf $S_1^3$ hat Kern $(x_3d,-x_2d,x_1d)$, $d\in D$, also Bilddimension $18-2=16$; das Bild liegt durch Kommutativität in $\ker\theta$. Nach Reduktion nach $T^3$ beträgt der Rang $16-b_T$ mit $b_T=\dim(\ker\theta\cap T^3)$.

**hergeleitet.** Für $a=0,1$ ist $b_T=0$ wie im alten Beweis (ein nichtnuller vektorwertiger Polynomvektor kann nicht von einer Nichtnull-Linearform annulliert werden). Auch bei $a=2$ ist die mögliche Verlustdimension präzise beschränkt: Wähle eine Basis $G_1,G_2$ von $T$. Ein Element von $\ker\theta\cap T^3$ entspricht einer linearen Relation $\ell_1G_1+\ell_2G_2=0$ mit $\ell_i\in V$. Bei einer nichtnullen Relation sind beide Linearformen unabhängig, sonst wäre eine der $G_i$ null oder wären sie proportional. Daher sind sie teilerfremd. Komponentenweise folgt $G_1=\ell_2 G$, $G_2=-\ell_1 G$ für einen nichtnullen vektorwertigen linearen Polynomvektor $G\in S_1$. Jede weitere lineare Relation ist dann ein skalares Vielfaches der ersten, durch gewöhnliches Kürzen der teilerfremden Linearformen. Dies zeigt $b_T\in\{0,1\}$. Der Schluss setzt keine Division durch zwei und keine irreduzible quadratische Form voraus.

**hergeleitet.** Damit ergeben sich die folgenden exakten Budgets. „Zusatzrang“ bedeutet die Dimension des Bildes von $H$ modulo seinem Bild auf $U_*^3$, nicht notwendig eine reine Alternationsdimension in $S_3$ (falls $L_0$ echt kleiner als $L$ ist).

| $l$ | $h=l+9$ | $a$ | $\dim L_0$ | Rang auf $U_*^3$ | Zusatzrang |
|---:|---:|---:|---:|---:|---:|
|10|19|2|10|15 oder 16|4 oder 3|
|11|20|1|11|16|4|
|12|21|0 oder 1|12 oder 11|16|5|
|13|22|0 oder 1|12 oder 11|16|6|

**hergeleitet.** Für $l=10,11$ ist $L=L_0$, sodass der Zusatzrang genau die Dimension des Alternationsbildes modulo $VT$ ist (über die von $\theta$ induzierte Abbildung $S_2^3/T^3\to S_3/(VT)$). Für $l=12,a=0$ gilt dasselbe ohne Reduktion. In keinem dieser Fälle ist ein Alternationsbild von Dimension höchstens zwei mehr erzwungen. Bei $l=12,a=1$ und bei $l=13$ steht zudem ein externer Zielquotient $L/L_0$ zur Verfügung. Beim alten Polynomlemma (PL) braucht man eine einzelne Quadrik $G$ mit allen Alternationen in $VG$; bloß eine Dimensionsschranke drei oder vier für ein allgemeines Alternationsbild liefert diesen gemeinsamen Faktor nicht. Ein solcher Schluss wird hier ausdrücklich nicht gezogen.

**offen.** Der alte Ausschluss aus Gesättigt §§3.4–3.5 verwendete $h=18$, also bei Kernbildrang 16 genau zwei zusätzliche Dimensionen. Das obige Budget ist die präzise Stelle, an der er auch nach Behandlung der bislang fehlenden Überschneidung $a=2$ scheitert. Für $l=13$ besteht sogar das numerische Maximum von sechs Zusatzdimensionen für sechs Eingabedimensionen. Es ist nicht gezeigt, dass dieser Fall in einer echten Zerlegung möglich ist; er widerspricht nur den hier eingesetzten Koszulrangschranken nicht. Eine Klassifikation höherdimensionaler Alternationsbilder oder ein neues Argument mit der zweiten Familie wäre nötig. Für $s=1$ ist nur die einzelne freie Rückkehr (vierdimensionales $Y_*$) mit der einfachen Quadrikenauswertung verfügbar; für $s=0$ keine. Die 20-dimensionale gemeinsame Quadrikenauswertung darf dort nicht eingesetzt werden.

### 3.2 Warum die vorhandene Konduktorkette im Rest nicht automatisch greift

**übernommen (Quelle: Länge 63 §§3.2–3.4).** Das frühere K63-Kriterium fordert neben den beiden Sättigungen $\delta=1$, entweder $j=2$ oder den gemeinsamen Bildgeradenfall $j=1,c=1$, die exakte Zweierschnittgleichheit (R3*)

$$h-2\rho-1=\left\lceil(l-\rho)/2\right\rceil,$$

**übernommen (Quelle: dieselbe).** und den kleinen Koszulverlust $\kappa=3\rho-h$ mit $\kappa\le1$ oder $\kappa=2,\rho\le6$. Erst daraus wurden der erweiterte Konduktor in Kodimension eins, die genaue Peng–Wu-Bilanz und die W2/K7-Kette gewonnen.

**hergeleitet.** Die beiden Sättigungen sind im gesamten vorliegenden Zweig gegeben. Die meisten Restprofile haben aber $\delta=0$; dann ist die benötigte zusätzliche Bildgerade nicht durch KL/SL hergestellt. Für das einzelne $\delta=2$-Profil fehlt ebenso diese Eingangsstruktur. Bei den drei verbliebenen $\delta=1$-Profilen gilt $\rho=9$, $h=l+9$. Somit $h-2\rho-1=l-10$, während die rechte Seite von (R3*) $\lceil(l-9)/2\rceil$ ist. Für $l=11$ stimmen die Seiten zwar überein (1), für $l=12$ ebenfalls (2), für $l=13$ dagegen nicht (3 gegenüber 2). Aber selbst in den beiden ersten Fällen und selbst unter $c=1$ ist $\kappa=18-l\in\{7,6\}$; beim dritten ist $\kappa=5$. Dies ist weit außerhalb des kleinen Verlustbudgets der W2-Iteration. Außerdem ist $c=2$ in der Zahlenrechnung von §2.4 für alle drei Fälle nicht ausgeschlossen.

**offen.** Daher wird aus der vollen Sättigung hier nicht pauschal $\dim E_0/B=1$ und eine Konduktorkette mit Zweierschritten abgeleitet. Für $l=11,12$ kann bei tatsächlichem gemeinsamen Bildgeradenfall die erste alte Konduktorbilanz durchaus wieder exakt sein, doch die anschließende untere Schranke $\dim E_2\ge12-\rho-\kappa=3-\kappa$ ist negativ und liefert keinen Ansatz für (W2) oder (K7). Damit ist der Abbruchpunkt dieses zweiten Ansatzes erreicht, nicht ein Gegenbeweis gegen jede denkbare Konduktormethode.

## 4. Reproduzierbare Restzählung

**hergeleitet.** Der folgende kurze Python-3-Code enthält die Schlupf-null-Spezialisierung des Grundfilters und der bisherigen zusätzlichen Tests aus Länge 63 §5, anschließend (K9). Er braucht keine Bibliothek außer der Standardbibliothek und keinen Repo-Zugriff. Die übrigen Defektaufteilungen sind bei Schlupf null leer. Der Code zählt nur Fünftupel; keine Sternbüschel, keine Brent-Lösungen und keine Verfahren.

```python
from collections import Counter

def start():
    out = []
    for rho in range(3, 11):
        for delta in range(6):
            for k in range(5, 11):
                s = 10-k
                j = k-rho
                p = 5 if s >= 2 else 3 if s == 1 else 0
                if not (delta <= 2*j and j <= 2*delta):
                    continue
                for l in range(rho, min(13, 3*rho-max(delta,j))+1):
                    h = l+9
                    q = l-rho
                    if delta == 1 and s >= 2 and q > 2*rho-4:
                        continue
                    if not (2*rho+delta <= h <= min(3*k,3*l,4*k-10)):
                        continue
                    ts = [t for t in range(rho-max(0,j-delta)+1)
                          if q <= 2*t and h >= 2*rho+delta+t
                          and 2*q <= 3*t+k-p and p <= 3*(k-t)
                          and (delta != 1 or t <= rho-1)]
                    if ts:
                        out.append((rho,l,h,delta,s))
    return out

def old_pass(P):
    r,l,h,d,s=P
    j=10-s-r
    if d==1 and h>3*r:
        return False
    if d==1 and j==1:
        cvals=[c for c in range(1,r-(l-r+1)//2+1)
               if s==0 or (l-r+1)//2<r-c]
        if not cvals:
            return False
    if not (s<=2 and 30-l<3*(r-d) and (s!=2 or l>=10)):
        return False
    if not (r>=5 and l<=5*r-20):
        return False
    # K63 kann auch bei Schlupf null numerisch abgefragt werden.
    if d==1 and (j==2 or (j==1 and cvals==[1])) \
       and h-2*r-1==(l-r+1)//2:
        kap=3*r-h
        if kap<=1 or (kap==2 and r<=6):
            return False
    return True

def new_pass(P):
    r,l,h,d,s=P
    return not (10-s-r>0 and r<=8)

P=start()
Q=sorted(p for p in P if old_pass(p))
A=[p for p in Q if not new_pass(p)]
B=[p for p in Q if new_pass(p)]
print('Grundfilter',len(P))
print('Alter Rest',len(Q),sorted(Counter(p[-1] for p in Q).items()))
print('Neue Ausschluesse',len(A))
for p in A: print(p)
print('Neuer Rest',len(B),sorted(Counter(p[-1] for p in B).items()))
for p in B: print(p)
```

**hergeleitet.** Die explizite Veronese-Ausnahme des alten allgemeinen Filters muss hier nicht aufgenommen werden, da $(6,10,15,0,4)$ Schlupf vier hat. Der RH-X-Test bei $\Delta=0$ ist durch die strengere Wurzelschranke bereits enthalten. Die übrigen Kapazitätsgrenzen sind bei den Nullwerten aller Defekte automatisch erfüllt. Der folgende Ausgabeblock stammt aus dem tatsächlichen Lauf des Codes; die alte Liste wurde zusätzlich durch Ausführen des vorherigen vollständigen Programms gegengeprüft.

```text
Grundfilter 331
Alter Rest 25 [(0, 11), (1, 10), (2, 4)]
Neue Ausschluesse 10
(8, 10, 19, 1, 0)
(8, 10, 19, 1, 1)
(8, 11, 20, 1, 0)
(8, 11, 20, 1, 1)
(8, 12, 21, 1, 0)
(8, 12, 21, 1, 1)
(8, 13, 22, 1, 0)
(8, 13, 22, 1, 1)
(8, 13, 22, 2, 0)
(8, 13, 22, 2, 1)
Neuer Rest 15 [(0, 6), (1, 5), (2, 4)]
(8, 10, 19, 0, 2)
(8, 11, 20, 0, 2)
(8, 12, 21, 0, 2)
(8, 13, 22, 0, 2)
(9, 9, 18, 0, 1)
(9, 10, 19, 0, 1)
(9, 11, 20, 0, 1)
(9, 11, 20, 1, 0)
(9, 12, 21, 0, 1)
(9, 12, 21, 1, 0)
(9, 13, 22, 0, 1)
(9, 13, 22, 1, 0)
(9, 13, 22, 2, 0)
(10, 12, 21, 0, 0)
(10, 13, 22, 0, 0)
```

## 5. Prüfstellen für eine unabhängige Gegenlesung

**offen.** Die prioritären Prüfstellen sind die folgenden. Insbesondere KNF-I bis K9 sollten als ein zusammenhängender neuer Beweis geprüft werden; der alte (FR)-Schluss allein ist nicht das neue Resultat.

1. (ROOT) und KNF-I: konstante Produktsyzygie, Spezialisierung der Originalpolynome, Spannung der $g_t$ auf $\mathcal L^*$ und die Inklusion aller generischen Sternkerne in $B_{\rm W}^\perp$. Ist die volle Injektivität auf $X\otimes Y_N$ ohne zusätzliche Sättigungshypothese gesichert?
2. Generische Wahlen: Unabhängigkeit des Kernspanns von der Verkleinerung der offenen Richtungsmenge; gleichzeitige Wahl von $x_0$ und den generischen Sternrichtungen. Die volle Kerndimension ist $10-\rho$, nicht $j$.
3. KNF-II und KNF-III: dimensionsrichtiger Schnitt mit $\overline B$ und die Striktheit für $j>0$. Insbesondere die Verwendung einer generischen Basis und einer generischen Linearkombination mit allen drei Koeffizienten nichtnull.
4. K9: Rang-eins-Lemma im Fall $n_*=2,a_N=3$, Ausschluss der Alternative eines gemeinsamen Kerns der Kodimension eins, Widerspruch $12\le11$. Gilt die ganze Herleitung auch in Charakteristik zwei?
5. N9: Basis aus generischen Kernlinien, Striktheit bei direkten Bildräumen; die Fälle $(a_N,c_N)$ für $\rho=9,j=1$. Die Schnittgleichheiten sind nur für einen festen generischen Normalisierer behauptet.
6. Ansatz II: generischer Normierungswechsel bei Q20, Formel für $a$, besonders $a=2$ bei $l=10$, und die höchstens eindimensionale lineare Syzygie zwischen zwei unabhängigen vektorwertigen Quadriken. Kontrolle der vier Zusatzrangbudgets und der Unterscheidung zwischen Zusatzrang und Alternationsbild.
7. Restzählung und Reichweite: Abgleich der zehn Ausschlüsse mit der 25er-Liste des Vorberichts; keine Verwendung von K9 bei $j=0$ oder bei einer bloßen konstanten Hülle statt eines konstanten Produktdualraums. Prüfe getrennt die übernommenen Voraussetzungen des alten Filters.

**offen.** Abbruchregel eingehalten: Ansatz I (Kernspann) liefert zehn vollständige Ausschlüsse und die verbleibenden Strukturbedingungen; Ansatz II (Polynom- und Konduktorbudgets) liefert keinen weiteren Ausschluss. Keine Rechnersuche nach Verfahren. Nur lesender Repo-Zugriff, keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung. Kein Statuswechsel.
