Außerhalb der Stufen, ungeprüft, kein Status.

# 4210, Länge 62: Ausschluss der gesättigten Profile

## 0. Ergebnis zuerst

**hergeleitet — AUSSCHLUSS DER GESAMTEN GRUPPE (relativ zu den unten benannten Beweiseingängen).** Über keinem Körper gibt es eine echte Zerlegung von $\langle4,2,10\rangle$ der Länge 62 mit Yang-Schlupf $\upsilon=6+l-h=0$. Alle 139 gesättigten Profile des Filters aus der Vorarbeit sind damit ausgeschlossen. Der Beweis verlangt keine Veronese-Annahme, keinen festen rechten Rahmen nach Astra §4 und keine Suche nach Verfahren. Er benutzt die echten linearen Pencils und den konstanten Ausgabekanal mitsamt den Brent-Identitäten. Er gilt auch in Charakteristik 2.

**hergeleitet.** Ansatz 1 liefert aus dem gesättigten Dualspalt die beiden neuen Bedingungen

$$\boxed{\mu_D:X\otimes D\longrightarrow Y\text{ injektiv},\qquad 30-l<3(\rho-\delta).}\tag{A}$$

Die erste ist die freie Rückkehr (in der Notation des Auftrags $D_0=0$ folgt sogar aus ihr). Zusammen mit dem alten Sternbudget lassen sie nur $(\rho,l,h,\delta,s)=(8,12,18,0,2)$ übrig. Ansatz 2 schließt dieses Profil aus: Zwei freie Rückkehrkerne erzwingen die Injektivität der gemeinsamen quadratischen Auswertung auf $\operatorname{Sym}^2 X\otimes D$ (Dimension 20). Die beiden außerhalb der Rückkehr liegenden rechten Quotientendimensionen sind mit dem Koszul-Budget $h=18$ unvereinbar. Der entscheidende Schluss ist ein vektorwertiges Polynomlemma, nicht die Anwendung eines Veronese-Rahmenwechsels.

**offen.** Dies ist ein neuer, noch nicht unabhängig gegengelesener Ausschlussbeweis, kein geprüfter Status und keine Lean-Formalisierung. Die übrigen 75 Profile mit $\upsilon=1$ und 24 mit $\upsilon=2$ des alten Zahlenfilters werden nicht bearbeitet. Also wird insbesondere NICHT $R_K(\langle4,2,10\rangle)\ge63$ behauptet. Keine neue Zerlegung. Die Abbruchregel (zwei Ansätze) ist eingehalten.

## 1. Lesestand, Notation und Eingänge

**übernommen (Quelle: GitHub, main).** Fixierter Lesestand: [`49c7ea5e6f354e6403be5f8c05f1c579399d9716`](https://github.com/Justus42/matmul-rank-n2m/commit/49c7ea5e6f354e6403be5f8c05f1c579399d9716), Merge #1223. Gelesen: [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/49c7ea5e6f354e6403be5f8c05f1c579399d9716/erkundung/n2n/auftrag-chatgpt-4210-gesaettigt.md), [Moonshot 4210](https://github.com/Justus42/matmul-rank-n2m/blob/49c7ea5e6f354e6403be5f8c05f1c579399d9716/erkundung/n2n/chatgpt-moonshot-4210.md), insbesondere §§3–5, [Länge 6m+2, m=10](https://github.com/Justus42/matmul-rank-n2m/blob/49c7ea5e6f354e6403be5f8c05f1c579399d9716/erkundung/n2n/chatgpt-laenge-6m2-m10.md), und [n4-Beweisfassung §§2–3](https://github.com/Justus42/matmul-rank-n2m/blob/49c7ea5e6f354e6403be5f8c05f1c579399d9716/erkundung/n2n/chatgpt-n4-beweisfassung.md). Der Abruf der optionalen Datei `erkundung/n2n/opus-gegenlesung-ds.md` ergab an diesem Lesestand 404; sie konnte nicht mitgelesen werden. Die verwendeten Sättigungsfolgen werden nachstehend nochmals hergeleitet. Nur lesender Zugriff.

**übernommen (Quelle: Normalform in n4-Beweisfassung §2 und Länge 6m+2 §1).** Angenommen, eine Zerlegung mit 62 Produkten und $\upsilon=0$ existiert. Arbeite nach nötiger Erweiterung des Konstantenkörpers $k/K$ über $F=k(z)$, mit $z$ transzendent, $X=F^4,Y=F^{10}$, $a(z)=a^{(0)}+za^{(1)}$, $b(z)=b^{(0)}+zb^{(1)}$, konstantem $W:F^{62}\to X\otimes Y$. Alle Zeilen sind nichtnull; Nullterme könnten wegen der bekannten unteren Schranke 62 entfernt werden. Die Ableitungsstriche betreffen die Matrizen der Pencils, nicht ihre Argumente. Die vier Brent-Gleichungen sind

$$W(a(x)b(y))=0,\quad W(\dot a(x)b(y))=x\otimes y,\quad W(a(x)\dot b(y))=-x\otimes y,\quad W(\dot a(x)\dot b(y))=0.\tag{B4}$$

Insbesondere $W(a^{(1)}(x)b^{(0)}(y))=x\otimes y$ (zweite minus $z$ mal vierte Gleichung). Produkte von Koordinatenvektoren sind Hadamard-Produkte, Produkte von Räumen deren lineare Spannen. Alle Argumente bleiben in beliebiger Charakteristik gültig, auch die Vorzeichen bei Charakteristik 2.

**übernommen (Quelle: Moonshot 4210 §§2–3).** Wähle eine generische konstante Richtung $x_0$, $u=a(x_0)$ koordinatenweise invertierbar. Setze $q_x=a(x)/u$, $A=q_X$, $\mathcal B=b(Y)$, $P=A\mathcal B$, $\widehat W=W\operatorname{diag}(u)$, $\mathcal K=\ker\widehat W$. Der Stern ist $F_x(y)=[q_x b(y)]\in\mathcal K/\mathcal B$. Sei $D=\bigcap_x\ker F_x$, $s=\dim D$, $U=Y/D$, $k_U=10-s$. Für eine Ergänzung $x_1,x_2,x_3$ mit generisch maximalrangiger erster Richtung seien $f_i:U\to L$ die induzierten Sterne, $L=P/\mathcal B$, $l=\dim L$, $\rho=\operatorname{rk}f_1$, $N=\ker f_1$, $j=k_U-\rho$, $\delta=\dim(f_2(N)+f_3(N))$. Schreibe

$$H(v_1,v_2,v_3)=(f_2v_1+f_3v_2,-f_1v_1+f_3v_3,-f_1v_2-f_2v_3),\quad h=\operatorname{rk}H.$$

Es gelten $l\le12$, $h=l+6$, $3\rho+2\delta\le l+12$ (aus $2h\ge3\rho+l+2\delta$), $j\le2\delta$. Nur diese einfachen alten Sternbedingungen werden für den eigentlichen Ausschluss gebraucht; die weiteren Filter werden lediglich für die Zählkontrolle in §5 benutzt. Für $y\in D$ sei $E_y:X\to Y$ die Rückkehr, eindeutig bestimmt durch

$$b(E_y x)=q_x b(y),\qquad E_y x_0=y,\qquad \mu_D(x\otimes y)=E_y x.$$

Der innere Rückkehrkern ist $D_0=\{y\in D:E_y(X)\subseteq D\}$, wie in der Vorarbeit (nicht Fables Schichtennotation).

**hergeleitet (Wahlfreiheit der Normierung).** Der Produktsyzygienraum $\mathcal L=\ker M$, $M:X\otimes Y\to P$, $M(x\otimes y)=q_x b(y)$, hängt nicht von der Wahl des Einheitsnenners $u$ ab: Multiplikation mit $u$ ergibt die unnormierte Auswertung. Auch $l$ und $h$ hängen nicht von $x_0$ ab. Hier ist ein Beweis für $h$, damit später eine zweite generische Normierungsrichtung zulässig ist. Identifiziere $P$ mit $\bar P=(X\otimes Y)/\mathcal L$ und betrachte in $X\otimes P$ den Raum $C$ der Kommutationsrelationen $x\otimes M(x'\otimes y)-x'\otimes M(x\otimes y)$. Die Relationen der Paare $(x_0,x_i)$ spannen einen Raum $C_0$ der Dimension $3m$: in den drei $x_i$-Komponenten stehen unabhängige Kopien von $\mathcal B$ (Injektivität von $b$). In $(X\otimes P)/C_0$ hat die Projektion der drei $x_i$-Komponenten modulo $\mathcal B$ den Zielraum $L^3$; ihr Kern wird eindeutig durch $x_0\otimes P$ vertreten. Auf $C/C_0$ ist ihr Bild genau $\operatorname{im}H$, bis auf die Wahl der Vorzeichen bzw. Reihenfolge der Paare. Ihr Kern dort ist null: Die Multiplikation $X\otimes P\to AP$ annulliert $C$, während sie $x_0\otimes p$ auf $p$ abbildet. Also $\dim C=3m+h$. Der Raum $C$ in $X\otimes\bar P$ ist intrinsisch und unabhängig von $x_0$. Dies beweist die behauptete Invarianz. Die übrigen Profilzahlen können wir von Anfang an generisch wählen; auch $s$ ist auf einer nichtleeren offenen Menge konstant (Rang eines Systems linearer Gleichungen). Durch Erweiterung der Konstanten ist die Wahl gleichzeitig generischer konstanter Richtungen möglich.

## 2. Ansatz 1: vom Dualspalt zu freien Rückkehren und bewegten Nullstellen

### 2.1 Die gesättigte Syzygie ist konstant

**hergeleitet (Nachvollzug von DS/SB und eine direkte Variante von ZS).** Setze $D^\vee=(A\mathcal K)^\perp$, $H^\vee=\operatorname{row}(M\widehat W)$. Das Nennerargument liefert $D^\vee\subseteq AD^\vee\subseteq H^\vee$: Schreibe $c_x=\dot a(x)/u$, $d_y=\dot b(y)$. Für $\zeta=\sum_i x_i\otimes y_i\in\mathcal L$ und eine Richtung $v$ mit invertierbarem $q_v$ gilt

$$\sum_i(q_{x_i}/q_v)(c_v b(y_i)+q_v d_{y_i})=\sum_i q_{x_i}d_{y_i}.$$

Die Klammern liegen in $\mathcal K$, die Ausgabe der rechten Seite ist $-\zeta$, und $\mathcal K\subseteq(A\mathcal K)/q_v$. Folglich $\ker(M\widehat W)\subseteq (A\mathcal K)/q_v$ und nach Dualisierung $q_vD^\vee\subseteq H^\vee$. Solche Richtungen spannen $X$; außerdem $1\in A$.

**hergeleitet.** Andererseits $\dim(AP/P)\le3l-h$: Die surjektive Abbildung $L^3\to AP/P$, $(v_i)\mapsto\sum q_{x_i}\tilde v_i$ modulo $P$, ist wohldefiniert, weil $A\mathcal B=P$, und annulliert $\operatorname{im}H$ durch Kommutativität. Ferner $\dim(A\mathcal K/AP)\le4\lambda$, $\lambda=12-l$, durch Multiplikation auf $A\otimes(\mathcal K/P)$. Damit

$$\dim A\mathcal K\le (10+l)+(3l-h)+4(12-l)=58-h=52-l.$$

Wegen $D^\vee\subseteq H^\vee$, $\dim H^\vee=10+l$, gilt die umgekehrte Ungleichung. Also beide Multiplikationsdefekte null und $D^\vee=H^\vee=AH^\vee$. Das ist die in dieser Runde benötigte Sättigung.

**hergeleitet.** Gruppiere die Koordinaten nach identischen normierten Punkten $p_t=q(t)\in X^*$. Der stabile Raum $H^\vee$ zerfällt nach diesen Klassen: Ein generisches Element von $A$ trennt die verschiedenen Punkte; Polynominterpolation in diesem Diagonaloperator liefert die Klassenprojektionen. Schreibe $R=\mathcal L^\perp\subseteq (X\otimes Y)^*$. Ein Element $h^\vee\in H^\vee$ hat eindeutig die Form $\phi\widehat W$ mit $\phi\in R$ und erfüllt

$$\phi(x\otimes y)=\langle h^\vee,c_x b(y)\rangle.$$

Auf einer projektiv bewegten linken Klasse (die beiden Koeffizienten von $a_t(z)$ sind unabhängig) sind die ursprünglichen proportionalen linearen Zeilen konstante Vielfache voneinander: nach Wahl zweier konstanter Argumente mit Auswertungen $1,z$ müsste ein rationaler Proportionalitätsfaktor $f$ sowohl $f$ als auch $zf$ linear lassen, also konstant sein. Deshalb ist dort $c_x$ klassenkonstant. Ist $h^\vee$ auf einer solchen Klasse getragen, ist der letzte Ausdruck null, weil $h^\vee\perp\mathcal B$. Also kann kein nichtnull Summand von $H^\vee$ dort getragen sein. Es bleiben nur statische linke Klassen ($a_t(z)=u_t(z)p_t$ mit konstantem $p_t$).

**hergeleitet.** Jeder Ausgabefaktor $O_t=W(e_t)$ zu einer bewegten linken Zeile liegt daher in $\mathcal L$, weil jede Zeile von $M\widehat W$ auf seiner Koordinate null ist und $u_t$ eine Einheit in $F$ ist. Umgekehrt gilt für jedes $\zeta\in\mathcal L$, mit $C_z(x\otimes y)=c_x b(y)$, $\widehat W C_z\zeta=\zeta$. Auf statischen Koordinaten ist $C_z\zeta=(\dot u_t/u_t)M_z\zeta=0$ (koordinatenweise). Also

$$\boxed{\mathcal L=\operatorname{span}_F\{O_t:t\text{ links projektiv bewegt}\}.}\tag{KON}$$

Da alle $O_t$ konstant sind, ist $\mathcal L$ über $k$ definiert. Das zeigt ZS im gesättigten Fall unmittelbar, ohne zwei Schnitte vergleichen zu müssen. Folglich ist auch $R$ konstant. In den folgenden Rechnungen identifizieren wir konstante Räume mit ihren Skalarerweiterungen. $D$ und $E_y$ sind für konstantes $x_0$ ebenfalls über $k$ definiert: Die Gleichungen $x\otimes y-x_0\otimes E_y x\in\mathcal L$ für eine konstante Basis von $X$ sind über $k$ definiert und die Rückkehr ist eindeutig.

### 2.2 Wurzelauswertung der bewegten Zeilen

**hergeleitet.** Schreibe die ursprünglichen Zeilen zur Unterscheidung von den Räumen als

$$a_t(z)=A_t+z C_t\in X^*,\qquad b_t(z)=B_t+z J_t\in Y^*.$$

Alle vier Koeffizientenformen sind konstant. Weil $R$ konstant ist und $a_t(z)\otimes b_t(z)\in R$, liegen einzeln

$$A_t\otimes B_t,\quad A_t\otimes J_t+C_t\otimes B_t,\quad C_t\otimes J_t\quad\text{in }R.\tag{PEN}$$

Setze $g_t=C_t\otimes B_t\pmod R\in (X\otimes Y)^*/R=\mathcal L^*$. Aus der zweiten und vierten Brent-Gleichung folgt für jedes $\zeta\in\mathcal L$

$$\zeta=\sum_t g_t(\zeta)O_t.$$

Somit spannen die $g_t$ ganz $\mathcal L^*$. Ist die linke Zeile statisch, gilt $g_t=0$: ihr festes projektives $p_t$ erfüllt $p_t\otimes b_t(z)\in R$, folglich beide Koeffizientenformen einzeln. Wir nennen einen Index *aktiv*, wenn $g_t\ne0$; aktiv impliziert bewegt, insbesondere $A_t,C_t$ unabhängig. Auch die rechten Koeffizienten sind an einem aktiven Index unabhängig: Bei statischer rechter Zeile könnte man den gemeinsamen rationalen Faktor kürzen und beide linken Koeffizienten einzeln mit der festen rechten Richtung in $R$ finden.

**hergeleitet.** Wähle $x_0$ zusätzlich so generisch, dass $C_t(x_0)\ne0$ für alle bewegten Zeilen und dass verschiedene zweidimensionale linke Pencilebenen $\langle A_t,C_t\rangle$ verschiedene Schnittgeraden mit $x_0^\perp$ haben (ein gemeinsamer Schnitt wäre eine feste gemeinsame Gerade, die $x_0$ annullieren müsste; endlich viele zu vermeiden). Für jeden aktiven Index ist

$$z_t=-A_t(x_0)/C_t(x_0)\in k,\quad v_t=a_t(z_t)\ne0,\quad d_t=b_t(z_t)\ne0.$$

Beachte: Die Spezialisierung erfolgt nur in den **ursprünglichen polynomialen Zeilen** und in (PEN), nicht in der rational normierten Auswertung an einem Pol. Daher ist sie legitim. Wir haben

$$v_t(x_0)=0,\quad v_t\otimes d_t\in R_0:=\{r\in R:r(x_0,-)=0\},\qquad g_t=C_t\otimes d_t\pmod R.\tag{ROOT}$$

Die letzte Gleichheit benutzt $C_t\otimes J_t\in R$. Definiere $B_*=\operatorname{span}\{d_t:t\text{ aktiv}\}\subseteq Y^*$, $d=\dim B_*$. Der Buchstabe $d$ bezeichnet hier **nicht** die Dimension von $D_0$.

**hergeleitet.** Der Raum $R_0$ ist der Dualraum von $L=P/\mathcal B$. Für jede Richtung $x$ ist $\{r(x,-):r\in R_0\}=\operatorname{im}F_x^*\subseteq Y^*$: Dies folgt direkt aus $r\in P^*$, Annullierung von $M(x_0,Y)=\mathcal B$ und $F_x(y)=M(x,y)\bmod\mathcal B$. Daher liefert (ROOT) für jedes generische $x$ mit allen $v_t(x)\ne0$ die Inklusion $B_*\subseteq\operatorname{im}F_x^*$. Insbesondere $B_*\subseteq D^\perp$.

### 2.3 Zwei neue Ungleichungen und ihre strikte Fassung

**hergeleitet. Freie Rückkehr.** Weil die $g_t$ ganz $\mathcal L^*$ spannen, gilt $(X\otimes Y)^*=R+X^*\otimes B_*$. Wegen $B_*\subseteq D^\perp$ ist die Restriktion $R\to(X\otimes D)^*$ surjektiv. Äquivalent ist $\mathcal L\cap (X\otimes D)=0$. Aber $M|_{X\otimes D}=b\circ\mu_D$. Also $\mu_D$ injektiv, damit

$$4s\le10,\quad s\le2.\tag{FR}$$

Außerdem $D_0=0$ ohne den früheren Modell-Ausschluss: Wäre $0\ne y\in D_0$, dann läge für $x$ unabhängig von $x_0$ der Nichtnulltensor $x\otimes y-x_0\otimes E_y x\in X\otimes D$ im Kern von $\mu_D$.

**hergeleitet. Sternkernvariation.** Genauer gilt $d\le\rho-\delta$. Arbeite auf $U=Y/D$ und wähle $x_1$ generisch mit allen $v_t(x_1)\ne0$. In der üblichen Blockform ist $f_1=\operatorname{diag}(I_\rho,0)$, $f_i=\left(\begin{smallmatrix}A_i'&B_i'\\ C_i'&0\end{smallmatrix}\right)$ ($i=2,3$), wobei $N=\ker f_1$ die zweite Eingabekomponente ist. Der untere rechte Block ist null, da andernfalls der Schur-Komplement-Term erster Ordnung bei $f_1+T f_i$ den generischen Rang über $\rho$ erhöhte. Über $F(T)$ hat $f_1+T f_i$ Rang genau $\rho$ (der obere linke Block ist invertierbar und der maximale Rang wird nicht überschritten). Sein Kern ist daher der Graph

$$n\longmapsto (-(I+T A_i')^{-1}T B_i'n,n),\quad n\in N.$$

Jede Form in $B_*$ annulliert diesen Kern über $F(T)$, denn für alle aktiven $t$ ist $v_t(x_1+T x_i)\ne0$, und (ROOT) liefert $d_t\in\operatorname{im}F_{x_1+T x_i}^*$. Der konstante und lineare Koeffizient der Entwicklung bei $T=0$ zeigen, dass $B_*$ sowohl $N$ als auch $B_i'(N)$ in der ersten Eingabekomponente annulliert. Die Summe von $B_2'(N),B_3'(N)$ hat Dimension $\delta$ (identifiziere die erste Eingabekomponente mit $\operatorname{im}f_1$). Insgesamt annulliert $B_*$ einen Raum der Dimension $j+\delta$ in $U$. Folglich

$$d\le k_U-j-\delta=\rho-\delta.\tag{SV}$$

Dieses Argument benutzt keine Konstanz der einzelnen Sternkerne, sondern gerade deren Variation. Die Auswertung des formalen Parameters $T$ und die lineare Koeffizientenrechnung sind auch in kleiner Charakteristik zulässig.

**hergeleitet. Dimensionsschranke.** Schreibe $R_*=R\cap(X^*\otimes B_*)$. Es gilt $\dim R_*\ge d$: Für eine generische Richtung $x$ ist die Kontraktion der $v_t\otimes d_t$ mit $x$ der Spann ganz $B_*$. Weil $X^*\otimes B_*$ modulo $R$ ganz $\mathcal L^*$ erzeugt, folgt

$$30-l=\dim\mathcal L=4d-\dim R_*\le3d\le3(\rho-\delta).\tag{DIM}$$

**hergeleitet. Striktheit.** Gleichheit $\dim\mathcal L=3d$ ist unmöglich (hier $\dim\mathcal L=30-l\ge18>0$). Denn dann hat $R_*$ genau Dimension $d$. Wähle unter den $d_t$ eine Basis $d_1,\ldots,d_d$; die zugehörigen $v_i\otimes d_i$ sind unabhängig und somit eine Basis von $R_*$. Schreibe für einen beliebigen aktiven Index $d_t=\sum_i \alpha_i d_i$. Da $v_t\otimes d_t\in R_*$, folgt durch Koeffizientenvergleich bezüglich dieser rechten Basis: Für jedes $i$ mit $\alpha_i\ne0$ ist $v_i$ proportional zu $v_t$. Wegen der generischen Wahl von $x_0$ entspricht Gleichheit der Wurzelgeraden Gleichheit der ursprünglichen linken Pencilebenen $P_t^{\rm lin}=\langle A_t,C_t\rangle$. Also zerfällt $B_*$ als direkte Summe der rechten Teilräume $B_\ell$ zu diesen Pencilebenen $\ell$ (gruppiere die Basisvektoren), und jedes $d_t$ gehört zum Raum seiner Ebene. Der eindimensionale Schnitt $v_\ell=\ell\cap x_0^\perp$ erfüllt $v_\ell\otimes B_\ell\subseteq R_*$, weil die zugehörigen Basisprodukte in $R_*$ liegen. Die $g_t$ dieser Gruppe liegen im Bild von $\ell\otimes B_\ell$ modulo $R$, das deshalb Dimension höchstens $\dim B_\ell$ hat. Summiert über die Gruppen folgt $\dim\mathcal L\le\sum_\ell\dim B_\ell=d$, Widerspruch zu $3d> d$. Somit

$$\boxed{30-l<3d\le3(\rho-\delta).}\tag{STR}$$

### 2.4 Vollständige Reduktion der Profilgruppe

**hergeleitet.** Aus (STR) und dem Sternbudget $3\rho+2\delta\le l+12$ folgt $30-l< l+12-5\delta$, also $18+5\delta<2l\le24$. Mithin $\delta\le1$. Wäre $\delta=1$, dann $l=12$ (wegen $23<2l$), $\rho\ge8$ (wegen $18<3(\rho-1)$), aber $3\rho+2\le24$ liefert $\rho\le7$. Also $\delta=0$, damit $j=0$, $k_U=\rho$. Wegen (FR), $k_U=10-s\ge8$, und $3\rho\le l+12\le24$ folgt $\rho=k_U=8$, $s=2$, $l=12$, $h=18$. Der einzige verbleibende Fall ist

$$\boxed{(\rho,l,h,\delta,s)=(8,12,18,0,2).}\tag{LAST}$$

Dieser Schluss ist eine direkte Rechnung mit den einfachen Dimensionsschranken; er hängt nicht von der Vollständigkeit des alten ganzzahligen Filters ab. Der Kontrollcode in §5 zeigt auch den Abgleich mit den 139 Fünftupeln: ohne Striktheit drei, mit Striktheit eines. Damit ist Ansatz 1 abgeschlossen.

## 3. Ansatz 2: zwei freie Rückkehren erzwingen zu viele Koszul-Dimensionen

### 3.1 Gemeinsame quadratische Injektivität, auch in Charakteristik 2

**hergeleitet.** Arbeite nun im Profil (LAST). Nach (FR) ist $E=\mu_D:X\otimes D\to Y$ injektiv. Setze $Y_*=E(X\otimes D)$, Dimension 8, mit $D\subseteq Y_*$ und $E_y(x_0)=y$. Alle diese Daten sind konstant. Für $y\in D$ setze $\mu_y=b(y)/u$; die gleichnamige Familie von Koordinatenvektoren ist von der Abbildung $\mu_D$ zu unterscheiden. Betrachte die lineare Auswertung

$$Q_D:\operatorname{Sym}^2 X\otimes D\to F^{62},\quad xx'\otimes y\longmapsto\mu_y a(x)a(x')=a(x)b(E_y x').\tag{Q2D}$$

Die Symmetrie folgt aus der Rückkehridentität. Der Kern dieser Abbildung ist konstant: Sie faktorisiert über die konstante Abbildung $xx'\otimes y\mapsto[x\otimes E_y x']\in\bar P=(X\otimes Y)/\mathcal L$ und deren injektive unnormierte Produktauswertung. Daher genügt der Ausschluss einer nichtnull Relation mit konstanten Koeffizienten. Dies ist der Zusatz gegenüber dem alten Quadrikenschluss (QS), der nur einen einzelnen Kernvektor erfasst.

**hergeleitet.** An jedem links bewegten Index $t$ ist $\mu_{y,t}$ für konstantes $y$ konstant. Denn $b_t(z)(E_y x)=\mu_{y,t}(z)a_t(z)(x)$ ist für jedes konstante $x$ ein lineares Polynom in $z$. Wähle mittels Unabhängigkeit von $A_t,C_t$ zwei konstante Argumente mit Auswertungen $1,z$; dann sind $\mu_{y,t}$ und $z\mu_{y,t}$ linear, also $\mu_{y,t}$ konstant. Schreibe $\gamma_t(y)=\mu_{y,t}\in k$; dies ist eine lineare Form auf $D$ (auch bei inaktiven bewegten Zeilen). Insbesondere

$$B_t(E_y x)=\gamma_t(y)A_t(x),\qquad J_t(E_y x)=\gamma_t(y)C_t(x).\tag{GAM}$$

**hergeleitet.** Sei $C=\sum_{i\le j}e_i e_j\otimes y_{ij}$ eine konstante Relation in $\ker Q_D$, in einer konstanten Basis $(e_1,\ldots,e_4)$ von $X$, $y_{ij}\in D$. Auf bewegten Koordinaten verschwindet $\sum_{i\le j}\dot\mu_{y_{ij}} a(e_i)a(e_j)$, weil die Gewichte konstant sind. Auf statischen Koordinaten $a_t(z)=u_t(z)p_t$ ist die ursprüngliche Relation nach Division durch $u_t^2$ gleich $\sum_{i\le j}\mu_{y_{ij},t}(z)p_t(e_i)p_t(e_j)=0$. Differenzieren (die $p_t$ sind konstant) und Rückmultiplikation mit $u_t^2$ liefern dort dieselbe Nullrelation mit $\dot\mu$. Also ist sie auf allen Koordinaten null.

**übernommen (Quelle: n4-Beweisfassung §3.1, polare Identität (R)).** Für konstantes $y$ gilt

$$W(\dot\mu_y a(x)a(x'))=-x\otimes E_y x'-x'\otimes E_y x.$$

Sie folgt durch Differenzieren von $b(E_y x)=\mu_y a(x)$, Multiplikation mit $a(x')$ und die drei ersten Brent-Gleichungen (der Term mit $\dot E_y$ wird annulliert, hier ist $E_y$ sogar konstant).

**hergeleitet.** Anwendung von $W$ auf die vorige Nullrelation ergibt

$$\sum_{i\le j}(e_i\otimes E_{y_{ij}} e_j+e_j\otimes E_{y_{ij}} e_i)=0.$$

Da $E:X\otimes D\to Y$ injektiv ist, darf dies in $X\otimes X\otimes D$ zurückgezogen werden. Die Koeffizienten der beiden unterschiedlichen Tensorbasisvektoren erzwingen $y_{ij}=0$ für $i<j$, die Diagonalkoeffizienten $2y_{ii}=0$. Bei Charakteristik ungleich 2 ist $C=0$ bewiesen. Bei Charakteristik 2 bleibt genau eine mögliche reine Quadratrelation $C=\sum_i e_i^2\otimes y_i$.

**hergeleitet. Charakteristik 2.** Die Abbildung

$$\Lambda^2 X\otimes D\to\mathcal L,\quad (x\wedge x')\otimes y\longmapsto x\otimes E_y x'-x'\otimes E_y x$$

ist injektiv (wegen $E$ injektiv und der unabhängigen alternierenden Tensoren, auch in Charakteristik 2). Die $g_t$ spannen $\mathcal L^*$, ihre Restriktionen daher den ganzen Dualraum dieses 12-dimensionalen Teilraums. An statischen Zeilen ist $g_t=0$; an bewegten Zeilen ergibt (GAM) die Restriktion $w_t\otimes\gamma_t$, $w_t=C_t\wedge A_t\in(\Lambda^2 X)^*$. Folglich

$$\operatorname{span}\{w_t\otimes\gamma_t:t\text{ links bewegt}\}=(\Lambda^2 X\otimes D)^*.\tag{WEDGE}$$

Seien $y^{(1)},y^{(2)}$ eine konstante Basis von $D$, $y_i=\alpha_i y^{(1)}+\beta_i y^{(2)}$. Erweitere nötigenfalls den Konstantenkörper um Quadratwurzeln der Koeffizienten (oder zu seinem algebraischen Abschluss; kein Rangverlust bei Skalarerweiterung). Setze $v_1=\sum_i\sqrt{\alpha_i}e_i$, $v_2=\sum_i\sqrt{\beta_i}e_i$. An jeder bewegten Zeile bedeutet die reine Quadratrelation die Polynomidentität

$$\gamma_t(y^{(1)}) a_t(z)(v_1)^2+\gamma_t(y^{(2)}) a_t(z)(v_2)^2=0.$$

Sind $v_1,v_2$ unabhängig, dann müssen bei jedem $t$ mit $\gamma_t\ne0$ die beiden linearen Polynome $a_t(z)(v_1),a_t(z)(v_2)$ proportional oder eines null sein. (Vergleiche die konstanten und quadratischen Koeffizienten oder ziehe Quadratwurzeln nach weiterer Konstantenerweiterung.) Damit $w_t(v_1,v_2)=0$ für all diese Zeilen. Alle Funktionale in (WEDGE) annullierten also den Nichtnulltensor $(v_1\wedge v_2)\otimes y^{(1)}$, Widerspruch.

**hergeleitet.** Sind $v_1,v_2$ abhängig und nicht beide null, schreibe $v_i=c_i v$ mit $v\ne0$. Setze $y=c_1^2 y^{(1)}+c_2^2y^{(2)}\ne0$. Dann $\gamma_t(y)a_t(z)(v)^2=0$; wo $\gamma_t(y)\ne0$, annullieren beide linken Koeffizienten $v$. Also annullieren alle Funktionale in (WEDGE) den Nichtnulltensor $(v\wedge x)\otimes y$ für $x$ unabhängig von $v$, wiederum Widerspruch. Es bleibt $v_1=v_2=0$, also $C=0$.

**hergeleitet.** Somit gilt in jeder Charakteristik

$$\boxed{Q_D\text{ ist injektiv auf }\operatorname{Sym}^2 X\otimes D,\quad \dim Q_D=20.}\tag{Q20}$$

Hier war es wichtig, bei Charakteristik 2 nicht den alten Frobenius-Schluss für einen einzelnen Kernvektor unverändert zu übernehmen. (WEDGE) ersetzt ihn für die beiden freien Kernvektoren.

### 3.2 Die Normierungsrichtung nochmals generisch wählen

**hergeleitet.** In $\bar P=(X\otimes Y)/\mathcal L$ sei $\bar P_D$ das Bild von $X\otimes Y_*$. Nach (Q20) hat es Dimension 20; die Symmetrie der Rückkehr identifiziert es mit $\operatorname{Sym}^2 X\otimes D$. Der Gesamtraum $\bar P$ hat Dimension $10+l=22$. Wir dürfen nicht ohne Beweis behaupten, dass $\bar P_D\cap [x_0\otimes Y]$ nur Dimension 8 hat. Tatsächlich genügt, sie auf 8 oder 9 zu begrenzen. Dazu benutzen wir die Wahlfreiheit aus §1.

**hergeleitet.** Für eine weitere generische konstante Richtung $x_0'$ gilt $E_y(x_0')\in D(x_0')$: Die Identität $[x\otimes E_y(x_0')]=[x_0'\otimes E_y(x)]$ in $\bar P$ folgt aus der kommutativen Rückkehr. Die Abbildung $y\mapsto E_y(x_0')$ ist injektiv wegen (FR). Da die generische Dimension von $D(x_0')$ wieder $s=2$ ist, ist dies eine Bijektion auf den neuen Kern. Die neue Rückkehr von $E_y(x_0')$ ist genau $x\mapsto E_y(x)$ (Eindeutigkeit). Insbesondere bleiben $Y_*$ und $\bar P_D$ gleich. Auch $\upsilon=0$ und (LAST) bleiben bei generischer Wahl erhalten (§1 und Ansatz 1).

**hergeleitet.** Der lineare Operator $y\mapsto[x_0'\otimes y]\bmod\bar P_D$ ist für generisches $x_0'$ nicht null: Sonst lägen die Bilder aller $x\otimes y$ in $\bar P_D$, entgegen $\dim\bar P=22>20$. Wegen Injektivität von $y\mapsto[x_0'\otimes y]$ (SN) und weil $[x_0'\otimes Y_*]\subseteq\bar P_D$, folgt

$$8\le\dim(\bar P_D\cap[x_0'\otimes Y])\le9.$$

Ersetze $x_0$ durch eine solche Richtung und verwende die bisherigen Namen für die neue Normalform. Setze

$$a=\dim(\bar P_D\cap[x_0\otimes Y])-8\in\{0,1\}.$$

Der Buchstabe $a$ ist nur in §§3.3–3.5 diese ganze Zahl (nicht der linke Pencil). Die Bilder und Quotienten können im Folgenden wahlweise in $P$ oder in $\bar P$ gerechnet werden; beide sind isomorph. Dadurch ist auch der Fall einer zusätzlichen Überschneidung mit $\mathcal B$ erfasst.

### 3.3 Polynomräume und ein vektorwertiges Lemma

**hergeleitet.** Wähle eine Ergänzung $V=\langle x_1,x_2,x_3\rangle$ von $x_0$ in $X$ und setze $S_i=\operatorname{Sym}^i V\otimes D$ (Polynome mit Koeffizienten in dem zweidimensionalen Raum $D$). Wegen (FR) identifiziert sich $U_*=Y_*/D$ mit $S_1=V\otimes D$ (Dimension 6). Der Sternraum $L=P/\mathcal B$ hat Dimension 12. (Q20) identifiziert $\bar P_D/[x_0\otimes Y_*]$ mit $S_2$ (Dimension 12): Die acht Quadrikmonome mit Faktor $x_0$ einschließlich ihrer $D$-Koeffizienten entsprechen genau $[x_0\otimes Y_*]$. Die Abbildung $S_2\to L$ hat Kern $T$ von Dimension $a$, und ihr Bild $L_0$ ist $S_2/T$. Auf $U_*=S_1$ gelten genau

$$f_i(w)=x_i w\pmod T\in L_0.\tag{POL}$$

Dies ist erzwungen durch echte Rückkehr und (Q20), kein Polynommodell für das gesamte $Y$. Es bleiben $\dim(U/U_*)=8-6=2$.

**hergeleitet.** In $S_2^3$ sei $H_0$ das Bild der alten Koszul-Abbildung auf $S_1^3$ vor Reduktion modulo $T$. Es ist der Kern von $\theta:S_2^3\to S_3$, $\theta(g_1,g_2,g_3)=x_1g_1+x_2g_2+x_3g_3$. Tatsächlich ist $\theta$ surjektiv (jedes kubische Monom hat einen linearen Faktor) und $\dim\ker\theta=36-20=16$. Kommutativität liefert $H_0\subseteq\ker\theta$. Der Kern des Koszul-Operators auf $S_1^3$ besteht aus $(x_3d,-x_2d,x_1d)$, $d\in D$: komponentenweise folgt dies aus $x_2v_1=-x_3v_2$ durch Teilerfremdheit, danach aus der zweiten Gleichung. Also hat sein Bild Dimension $18-2=16$. Dies zeigt Gleichheit. Für $T=0$ oder $T=F G$ mit $G\ne0$ gilt außerdem $H_0\cap T^3=0$, denn $\theta(c_1G,c_2G,c_3G)=(c_1x_1+c_2x_2+c_3x_3)G=0$ erzwingt alle $c_i=0$. Das Bild von $H$ auf $U_*^3$ hat folglich in beiden Fällen genau Rang 16; bezeichne es nach Reduktion mit $\bar H_0\subseteq L^3$.

**hergeleitet. Polynomlemma (vektorwertig).** Sei $G\ne0$ in $S_2$ und $Q:V\to S_2$ linear, $Q_i=Q(x_i)$. Gelte

$$x_i Q_j-x_j Q_i\in V G\quad\text{für alle }i,j.$$

Dann gibt es $L_1\in S_1$ und $\lambda_1\in V^*$ mit

$$Q(x)=x L_1+\lambda_1(x)G\quad\text{für alle }x\in V.\tag{PL}$$

Beweis: Wähle eine nichtnull skalare Komponente von $G$ in einer Basis von $D$. Nach generischem Basiswechsel in $V$ ist diese Komponente nicht durch $x_1$ teilbar, und ihr Rest modulo $x_1$ nicht durch $\bar x_2$ (endlich viele lineare Faktoren zu vermeiden, $\dim V=3$). Aus $x_1Q_2-x_2Q_1=\ell G$ folgt modulo $x_1$ anhand dieser Komponente $\bar x_2\mid\bar\ell$, daher $Q_1=x_1L_1+c_1G$. Einsetzen in $x_1Q_i-x_iQ_1=\ell_iG$ ergibt $x_1(Q_i-x_iL_1)=(\ell_i+c_1x_i)G$. Die gewählte Komponente ist nicht durch $x_1$ teilbar; somit ist der lineare Skalar in Klammern ein Vielfaches von $x_1$, also $Q_i=x_iL_1+c_iG$. Dies gilt komponentenweise, und die Voraussetzung ist basisinvariant. Keine Irreduzibilität von $G$ als Quadrik vorausgesetzt. Bei der stärkeren Voraussetzung $x_iQ_j-x_jQ_i=0$ erhält man direkt $Q_i=x_iL_1$, indem man zuerst $x_1\mid Q_1$ zeigt und dann kürzt. Die Darstellung in (PL) ist eindeutig: Für eine Differenz zweier Darstellungen $x L_1=\lambda_1(x)G$ wähle einen Nichtnullvektor in $\ker\lambda_1$, dann $L_1=0$ und $\lambda_1=0$. Das Lemma ist die benötigte vektorwertige Variante des Teilbarkeitsgedankens aus Astra §5.

### 3.4 Fall a = 0

**hergeleitet.** Hier $L=L_0=S_2$, $U=U_*\oplus U_e$ mit $\dim U_e=2$. Für $u\in U_e$ setze $Q_i(u)=f_i(u)\in S_2$. Da $h=18$ und $\bar H_0=H_0=\ker\theta$ Rang 16 hat, spannen alle Kubiken

$$K_{ij}(u)=x_i Q_j(u)-x_j Q_i(u)\in S_3$$

einen festen Raum $Z=\theta(\operatorname{im}H)$ von Dimension genau 2. Ist für $u\ne0$ dieser alternierende Ausdruck identisch null, folgt $Q_i(u)=x_iL_1$ nach der Nullversion des Lemmas. Dann $f_i(u)=f_i(L_1)$ (über $U_*=S_1$) für alle $i$; dies widerspricht dem gemeinsamen Kern null der $f_i$ auf $U$, da $u$ außerhalb $U_*$ liegt.

**hergeleitet.** Wähle ein $u$ mit nichtnull alternierendem Ausdruck. In einer Basis $F_1,F_2$ von $Z$ geschrieben liefert die Dreierrelation

$$x_1K_{23}(u)-x_2K_{13}(u)+x_3K_{12}(u)=0$$

eine nichttriviale Syzygie $\ell_1F_1+\ell_2F_2=0$ mit linearen Formen $\ell_1,\ell_2$. Sie ist nichttrivial, da die Koeffizienten der drei unabhängigen Variablen nicht alle null sind. Wegen Unabhängigkeit von $F_1,F_2$ sind beide $\ell_i$ nichtnull und nichtproportional, also teilerfremd. Komponentenweises Kürzen gibt $F_1=-\ell_2 G,F_2=\ell_1 G$ für einen nichtnull vektorwertigen quadratischen Faktor $G\in S_2$. Also $Z=V_2G$ für den festen zweidimensionalen Raum $V_2=\langle\ell_1,\ell_2\rangle\subset V$.

**hergeleitet.** Für jedes $u\in U_e$ liegen nun alle $K_{ij}(u)$ in $VG$. Nach (PL) gilt $Q_i(u)=x_iL_1(u)+\lambda_u(x_i)G$, eindeutig und linear in $u$. Folglich $K_{ij}(u)=(x_i\lambda_u(x_j)-x_j\lambda_u(x_i))G$. Die skalaren linearen Formen in Klammern spannen bei $\lambda_u\ne0$ genau die Hyperebene $\ker\lambda_u\subset V$ (direkt in einer Basis, deren erster Vektor von $\lambda_u$ nicht annulliert wird). Sie liegen alle in $V_2$; also $\lambda_u\in V_2^\perp$, einem eindimensionalen Raum in $V^*$. Weil $\dim U_e=2$, hat die lineare Zuordnung $u\mapsto\lambda_u$ nichtnull Kern. Für solches $u\ne0$ ist $K_{ij}(u)=0$ für alle Paare, der oben ausgeschlossene Fall. Widerspruch.

### 3.5 Fall a = 1

**hergeleitet.** Hier $T=FG$ mit $0\ne G\in S_2$, $\dim L_0=11$ und $\dim L/L_0=1$. Fixiere eine Identifikation des letzten Quotienten mit $F$. Die Projektionen von $f_i(u)$ auf diesen Quotienten sind für $u$ modulo $U_*$ die Werte einer linearen Form $\ell_u\in V^*$; sie verschwinden auf $U_*$. Für festes $u$ erzeugen die drei Spalten des Koszul-Operators in $(L/L_0)^3\cong F^3$ bei $\ell_u\ne0$ einen zweidimensionalen Raum, nämlich die Hyperebene mit Normalvektor $(\ell_u(x_1),\ell_u(x_2),\ell_u(x_3))$. Dies folgt aus dem alternierenden $3\times3$-Operator: er hat Rang 2 für jeden nichtnull Vektor, auch in Charakteristik 2. Zwei unabhängige Formen $\ell_u$ ergäben verschiedene Hyperebenen, deren Summe Dimension 3 hätte.

**hergeleitet.** Da $\bar H_0$ Rang 16 hat und in der Projektionsnull liegt, ist der gesamte Projektionsrang höchstens $18-16=2$. Er ist nicht null, sonst wäre $L=\sum_i f_i(U)\subseteq L_0$. Also ist er genau 2, und die Zuordnung $U/U_*\to V^*$, $u\mapsto\ell_u$, hat Rang genau 1. Wähle eine nichtnull Klasse im Kern dieser Zuordnung und einen Vertreter $u\notin U_*$. Alle $f_i(u)$ liegen in $L_0$. Außerdem ist der Kern der Projektion auf $\operatorname{im}H$ genau $\bar H_0$ (Dimension $18-2=16$). Die drei Koszul-Spalten zu $u$ liegen somit in $\bar H_0$.

**hergeleitet.** Hebe $f_i(u)\in S_2/T$ zu $Q_i\in S_2$. Die letzte Aussage bedeutet, dass die entsprechenden drei Spalten in $S_2^3$ modulo $T^3$ im Bild von $H_0=\ker\theta$ liegen. Anwendung von $\theta$ liefert deshalb

$$x_i Q_j-x_j Q_i\in\theta(T^3)=VG\quad\text{für alle Paare}.$$

Nach (PL) gilt $Q_i=x_iL_1+\lambda_1(x_i)G$. Modulo $T=FG$ und wegen (POL) ist also $f_i(u)=f_i(L_1)$ für alle $i$, wobei $L_1$ in $U_*=S_1$ liegt. Dann liegt $u-L_1\ne0$ im gemeinsamen Kern der $f_i$ auf $U$, Widerspruch. Auch $a=1$ ist ausgeschlossen.

**hergeleitet — ENDE DES AUSSCHLUSSES.** Die beiden Fälle $a=0,1$ waren erschöpfend, nicht nur der Fall einer minimalen Überschneidung. Daher ist (LAST) unmöglich. Zusammen mit §2.4 schließt dies den gesamten gesättigten Zweig. □

## 4. Reichweite der vierten Brent-Gleichung und Prüfpflicht

**hergeleitet.** Die Konstanz des Ausgabekanals und die echten linearen Pencils sind zentral: (PEN) braucht die Konstanz der Produktsyzygie; (ROOT) braucht die Koeffizientenpolynome statt isolierter rationaler Zeilen; (GAM) braucht konstante Rückkehr und lineare Zeilen. Die zweite und vierte Brent-Gleichung ergeben $W(a^{(1)}b^{(0)})=I$ und damit die volle Spannung der bewegten $g_t$ auf $\mathcal L^*$, die sowohl (FR)/(STR) als auch den Charakteristik-2-Schluss (WEDGE) trägt. Für echte lineare Pencils mit konstantem $W$ ist die vierte Gleichung bereits der lineare Koeffizient der zweiten generischen Identität $W(a^{(1)}b(z))=I$; sie muss nicht als logisch unabhängiges Zusatzaxiom verwendet werden. Es wurde deshalb kein Widerspruch lediglich für eine isolierte vierte Gleichung behauptet, sondern einer für das gesamte echte Brent-System im gesättigten Fall. Das bloße statische Sternbüschel ohne Ableitungsfamilie rechtfertigt diese Schlüsse nicht.

**offen.** Vor einem Statuswechsel besonders unabhängig prüfen: (i) Konstanzargument (KON), inklusive der punktklassenweisen Träger; (ii) Sternkernvariation (SV) und die Gleichheitsklassifikation (STR), insbesondere die generische Wahl von $x_0$ für verschiedene Pencilebenen; (iii) vektorwertige quadratische Injektivität (Q20), ausdrücklich reine Quadrate in Charakteristik 2 und Konstanz der Relationen; (iv) Normierungswechsel in §3.2 und die mögliche zusätzliche Überschneidung $a=1$; (v) die beiden vektorwertigen Koszul-Schlüsse. Die optionale DS-Gegenlesung lag nicht vor, die benötigte Sättigungsbilanz wurde hier aber eigenständig nachvollzogen. Keine unabhängige Gegenlesung dieser neuen Kette und kein Lean-Build.

## 5. Kontrollrechnung der alten Profilgruppe (nur ganzzahlige Buchführung)

**übernommen (Quelle: Moonshot 4210 §5).** Der alte Filter für $D_0=0$ hat 238 Fünftupel, davon 139 gesättigt. Im folgenden Code werden die gesättigten Fünftupel direkt erzeugt; $t$ wird existenziell quantifiziert. Die Rechnung ist keine Suche nach Zerlegungen. Der analytische Ausschluss in §2.4 benutzt diese Zählung nicht.

**hergeleitet.** Python 3, exakte Ganzzahlarithmetik. Die zusätzliche Schranke (DIM) mit (FR) lässt drei übrig, (STR) lässt genau eines übrig. Code:

```python
from collections import Counter
P=[]
for rho in range(3,9):
 for delta in range(4):
  for k in range(5,11):
   s=10-k; j=k-rho; p=5 if s>=2 else 3 if s==1 else 0
   if not (delta<=2*j and j<=2*delta):continue
   for l in range(rho,min(12,3*rho-max(delta,j))+1):
    q=l-rho
    if delta==1 and s>=2 and q>2*rho-4:continue
    h=l+6
    if not 2*rho+delta<=h<=min(l+6,3*k,4*k-10):continue
    ts=[t for t in range(rho-max(0,j-delta)+1)
        if q<=2*t and h>=2*rho+delta+t
        and 2*q<=3*t+k-p and p<=3*(k-t)
        and (delta!=1 or t<=rho-1)]
    if ts:P.append((rho,l,h,delta,s,ts))
Q=[x for x in P if 4*x[4]<=10 and 30-x[1]<=3*(x[0]-x[3])]
S=[x for x in Q if 30-x[1]<3*(x[0]-x[3])]
print('saturated',len(P))
print('by l',sorted(Counter(x[1] for x in P).items()))
print('after FR and DIM',len(Q),Q)
print('after STR',len(S),S)
```

**hergeleitet.** Rohausgabe des ausgeführten Codes:

```text
saturated 139
by l [(3, 9), (4, 14), (5, 10), (6, 14), (7, 15), (8, 16), (9, 13), (10, 15), (11, 16), (12, 17)]
after FR and DIM 3 [(7, 12, 18, 1, 2, [3]), (7, 12, 18, 1, 1, [3]), (8, 12, 18, 0, 2, [2])]
after STR 1 [(8, 12, 18, 0, 2, [2])]
```

**hergeleitet.** Bilanz: Ansatz 1 schließt 138 der 139 gesättigten Zahlenprofile aus (136 über die nichtstrikte Schranke samt freier Rückkehr, zwei über Striktheit). Ansatz 2 schließt das letzte Profil aus. Damit 139/139, vorbehaltlich der angegebenen Prüfpflicht. Es bleiben 99 der ursprünglich 238 Profile in den nichtgesättigten Zweigen; dies ist keine Aussage über deren Realisierbarkeit.

## 6. Abbruch

**hergeleitet.** Zwei Ansätze, danach beendet: (1) konstante Syzygie, bewegte Wurzelauswertung, freier Rückkehrspann und striktes Sternbudget; (2) gemeinsame Quadrikeninjektivität und Koszul-Widerspruch im letzten Profil, mit beiden Überschneidungsfällen. Kein dritter Ansatz, keine Arbeit an anderen Formaten, keine Rechnersuche nach Verfahren. Der Bericht ist ein Ausschlussbeweis, kein Gegenmodell und keine neue Obergrenze.

**offen.** Der exakte Rang des Formats bleibt unbekannt; die nichtgesättigten Zweige sind nicht geprüft. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung, kein Statuswechsel.
