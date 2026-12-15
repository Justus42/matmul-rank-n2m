Außerhalb der Stufen, ungeprüft, kein Status.

# 4210, Länge 62: Ausschluss der beiden letzten Profile mit Schlupf eins

## 0. Ergebnis zuerst

**hergeleitet — AUSSCHLUSS BEIDER RESTPROFILE (relativ zu den unten benannten Beweiseingängen).** Über keinem Körper ist eine echte Zerlegung von $\langle4,2,10\rangle$ der Länge 62 mit $\Delta=1$ und einem der Profile

$$(\rho,l,h,\delta,s)=(7,11,16,0,3),\qquad (7,12,17,0,3)$$

möglich. Alle vier offenen Paare $(q,l)=(5,11),(5,12),(6,11),(6,12)$ fallen. Die Argumente gelten auch in Charakteristik 2 und 3. Es wird keine Veronese-Struktur für das Gesamtformat angenommen.

**hergeleitet.** Ansatz 1 schließt den Fall aus, in dem beide Dualräume nicht stabil sind und die Ausnahmeebene konstant ist: Ein allgemeines Lemma für linear-polynomiale rechte Zeilen erzwingt einen **konstanten rechten Träger** des Ausnahmeraums. Damit greift der lokalisierte freie Rückkehrschluss bei $s=3$. Ansatz 2 behandelt den Fall mit stabilem $D^\vee$. Eine verschärfte Trägerbilanz reduziert ihn auf genau eine Struktur bei $(q,l)=(6,11)$. Dort ist der variable Anteil des Produktdualraums nach Einschränkung auf den achtdimensionalen Rückkehrraum ein einzelner bewegter rechter Pencil. Hat dieser als Form auf $Z\otimes k^4$ Rang eins, entsteht ein konstanter voller Rückkehrkern; bei Rang zwei faktorisiert die gemischte Brent-Ausgabe auf einem mindestens sechsdimensionalen Raum über $X/Z$ von Dimension zwei. Beides ist unmöglich.

**hergeleitet — SCHLUPF EINS GESCHLOSSEN.** Zusammen mit `chatgpt-4210-schlupf-eins.md` sind damit alle 75 Fünftupel mit $\upsilon=1$ ausgeschlossen; zusammen mit `chatgpt-4210-gesaettigt.md` alle 214 Fünftupel mit $\upsilon\le1$ im bisherigen 238er-Filter. Nur die 24 mit $\upsilon=2$ verbleiben dort. Diese Gesamtfolgerung steht unter der Voraussetzung, dass auch die noch nicht unabhängig gegengelesenen Teile des Schlupf-eins-Berichts tragen. Sie ist keine neue allgemeine Ranguntergrenze 63.

**offen.** Die vorliegende Kette ist noch nicht unabhängig gegengelesen oder Lean-geprüft. Keine Behauptung, eines der 24 übrigen Profile sei realisierbar. Keine Arbeit an diesen Profilen, keine Suche nach Verfahren, keine weitere Obergrenze. Zwei Ansätze, Abbruchregel eingehalten.

## 1. Lesestand, Eingänge und Notation

**übernommen (Quelle: GitHub, main).** Lesestand [`6119200d1641ebdae3568a415b42a69256bcb34c`](https://github.com/Justus42/matmul-rank-n2m/commit/6119200d1641ebdae3568a415b42a69256bcb34c), Merge #1236. Die Commit-Dateiliste zeigt die Auftragsdatei als neu angelegte Datei (Patch `@@ -0,0 +1,25 @@`), also die Aufnahme auf main in diesem Merge. Alle folgenden Repo-Quellen sind auf diesen Lesestand bezogen. Nur lesender Zugriff.

**übernommen (Quelle: Auftragsdatei und benannte Eingänge).** Gelesene Quellen: [Auftrag rho7](https://github.com/Justus42/matmul-rank-n2m/blob/6119200d1641ebdae3568a415b42a69256bcb34c/erkundung/n2n/auftrag-chatgpt-4210-rho7.md), [Schlupf eins](https://github.com/Justus42/matmul-rank-n2m/blob/6119200d1641ebdae3568a415b42a69256bcb34c/erkundung/n2n/chatgpt-4210-schlupf-eins.md), insbesondere §§1, 2.1, 3.1–3.6; [Gesättigt](https://github.com/Justus42/matmul-rank-n2m/blob/6119200d1641ebdae3568a415b42a69256bcb34c/erkundung/n2n/chatgpt-4210-gesaettigt.md), insbesondere §§1–3; [Opus-Gegenlesung gesättigt](https://github.com/Justus42/matmul-rank-n2m/blob/6119200d1641ebdae3568a415b42a69256bcb34c/erkundung/n2n/opus-gegenlesung-4210-gesaettigt.md), [Opus-Gegenlesung DS](https://github.com/Justus42/matmul-rank-n2m/blob/6119200d1641ebdae3568a415b42a69256bcb34c/erkundung/n2n/opus-gegenlesung-ds.md). Beide Gegenlesungen urteilen „trägt“ in ihrer jeweiligen Reichweite. Insbesondere deckt die DS-Gegenlesung die nichtstabile Ausnahmefaser und die vorherige Schlupf-eins-Reduktion nicht ab. Die in den Gegenlesungen enthaltenen Kontrollskripte werden nicht erneut ausgeführt; hier wird ausschließlich algebraisch argumentiert.

**übernommen (Quelle: Schlupf eins §§1, 3.1–3.6).** Erweitere den Konstantenkörper nötigenfalls zum algebraischen Abschluss $k$ und arbeite über $F=k(z)$; Rang und Identitäten bleiben bei Skalarerweiterung erhalten. Konstante Räume und ihre Erweiterungen werden nach Bedarf identifiziert. $X=F^4,Y=F^{10}$. Die ursprünglichen Faktoren sind lineare Pencils $a_t(z)=A_t+z C_t\in X^*$, $b_t(z)=B_t+z J_t\in Y^*$, mit nichtnull Zeilen und konstantem Ausgabekanal $W$. Die Schreibweise $ab$ bzw. $\dot a b$ steht für die lineare Abbildung auf $X\otimes Y$ aus den komponentenweisen Produkten. Es gilt

$$W(ab)=0,\qquad W(\dot a b)=I,\qquad W(a\dot b)=-I,\qquad W(\dot a\dot b)=0.\tag{B4}$$

Die Punkte sind Ableitungen der ursprünglichen Pencils, nicht der übergebenen Argumente. Insbesondere gilt $W(C B)=I$ durch Koeffizientenvergleich. Nach (SN) ist $M_z(v,-):Y\to F^{62}$ für jedes $v\ne0$ injektiv, auch nach Skalarerweiterung, wobei $M_z(x\otimes y)=a(x)b(y)$ die unnormierte Produktauswertung ist.

**übernommen (Quelle: Schlupf eins §§1, 3.1, Gesättigt §1).** Setze $P_z=\operatorname{im} M_z$, $\mathcal L_z=\ker M_z$, $R_z=\mathcal L_z^\perp\subset X^*\otimes Y^*$. Der Raum $R^c$ ist der konstante gemeinsame Anteil aller $R_z$, d.h. die Erweiterung nach $F$ des Raums aller konstanten Funktionale, die $\mathcal L_z$ annullieren. Er ist konstant, und $\dim R_z=10+l$. Für einen beliebigen Nichtnullvektor $v$ darf man auch bei Nullkoordinaten von $a(v)$ die intrinsische Sternabbildung

$$F_x^v(y)=[M_z(x\otimes y)]\in P_z/M_z(v\otimes Y)$$

verwenden. Der gemeinsame Kern $D(v)=\bigcap_x\ker F_x^v$ hat für jedes $v\ne0$ Dimension mindestens der generischen Dimension $s=3$. Jeder Sternrang ist höchstens der generische maximale Rang $\rho=7$. Die Aussagen folgen aus Rangminoren, da $M_z(v,-)$ überall injektiv ist. Die Gleichheit $M_z(x,y)=M_z(v,E_y x)$ für $y\in D(v)$ bestimmt die volle Rückkehr eindeutig.

**übernommen (Quelle: Schlupf eins §3.1).** Für $\Delta=1$ und die beiden Restprofile ist $R_z$ nicht konstant; $H^\vee$ ist nicht stabil. Bei stabilem $D^\vee$ (Fall 2a der Vorarbeit) gilt $\dim R^c=\dim R_z-1$, und es gibt eine originale Produktzeile $a_*(z)\otimes b_*(z)$ außerhalb $R^c$, so dass

$$R_z=R^c+F(a_*(z)\otimes b_*(z)).\tag{C1}$$

Der konstante linke Träger dieser Zeile hat Dimension höchstens zwei. Bei Nichtstabilität beider Dualräume (Fall 2b) darf nach dem Ausschluss der echt bewegten Ausnahmegerade in Schlupf eins §3.3 die Ausnahmeebene $S\subset X^*$ als **konstant** und zweidimensional angenommen werden. Alle originalen linken Zeilen auf der Ausnahmeindexmenge $I_*$ liegen in $S$. Die zu $H^\vee$ gehörigen Funktionale zerfallen in die statischen Nichtausnahmeanteile (in $R^c$) und den Ausnahmeanteil $R_I\subset R_z\cap(S\otimes Y^*)$. Also $R_z=R^c+R_I$. Dies ist der Eingang aus der noch nicht unabhängig gegengelesenen Schlupf-eins-Vorarbeit; die DS-Gegenlesung wird dafür nicht als Beleg ausgegeben.

**übernommen (Quelle: Schlupf eins §§3.2, 3.6).** In beiden Fällen gibt es eine konstante zweidimensionale Scheibe $Z\subset X$ und, mit $S=Z^\perp$ (falls nötig im Fall 2a den linken Träger auf zwei Dimensionen vergrößern),

$$G_z=R_z\cap(S\otimes Y^*),\qquad R_z=R^c+G_z,\qquad R_Z=R_z|_{Z\otimes Y}=R^c|_{Z\otimes Y}.\tag{Z2}$$

Hier ist $R_Z$ konstant, $q=\dim R_Z-10\in\{5,6\}$ und $g=\dim G_z=l-q$. Der Raum $R_Z$ ist der Produktdualraum der eingeschränkten Pencils, nicht ein zusätzlicher Ausgaberaum. Für $v\in Z\setminus\{0\}$ sei $N_v=D_Z(v)$ der gemeinsame Kern auf der Scheibe, Dimension $10-q$. Die Rückkehr auf $Z\otimes N_v$ ist frei (FR-V der Vorarbeit). Der Fall $q=7$ ist bereits in §3.6 ausgeschlossen. In dieser Runde wird nicht zu anderen Profilen gewechselt.

## 2. Ansatz 1 — Konstanz des rechten Trägers im Ausnahmefall

### 2.1 Ein allgemeines Lemma für lineare Pencils

**hergeleitet. Lemma (RP).** Sei $V$ ein endlichdimensionaler konstanter Vektorraum über dem algebraisch abgeschlossenen $k$. Seien $p_t(z)\in V^*\otimes k[z]_{\le1}$ endlich viele linear-polynomiale Zeilen, $J_z=\operatorname{span}_F\{p_t(z)\}$, und $J_c$ der über $F$ aufgespannte Raum aller konstanten Vektoren in $J_z$. Dann existiert ein $F$-linearer Endomorphismus $T$ von $V_F$ mit

$$\dot p_t-p_tT\in J_c\qquad\text{für alle }t.\tag{RP}$$

**hergeleitet. Beweis.** Gehe zum konstanten Quotienten $V_k^*/(J_c\cap V_k^*)$ über. Das Bild von $J_z$ enthält keinen nichtnull konstanten Vektor: Ein konstanter Vertreter eines solchen Vektors läge, nach Addition eines Elements von $J_c\subset J_z$, bereits selbst in $J_z$. Wähle aus den projizierten Zeilen eine $F$-Basis $f_1(z),\ldots,f_d(z)$ des Bildes. Ihre führenden Koeffizienten (Koeffizienten von $z$) sind unabhängig über $k$. Andernfalls wäre eine nichttriviale konstante Linearkombination ein konstanter Vektor, der nicht null sein kann wegen $F$-Unabhängigkeit. Ebenso sind die $f_i$ an jeder endlichen Stelle $z_0\in k$ unabhängig: Eine konstante Linearkombination, die dort null ist, ergäbe nach Division durch $z-z_0$ einen nichtnull konstanten Vektor im Bild von $J_z$. Für jede weitere projizierte lineare Zeile $f(z)=\sum_i\alpha_i(z)f_i(z)$ können die rationalen $\alpha_i$ folglich keinen endlichen Pol haben (nehme am Pol die Koeffizienten höchster Polordnung); also sind sie Polynome. Unabhängigkeit der führenden Koeffizienten und $\deg f\le1$ erzwingen $\alpha_i\in k$. Das gilt auch bei $d=0$ mit leerer Basis.

**hergeleitet.** Hebe die Basis zu originalen Zeilen $\tilde f_i$ an und ergänze durch eine konstante Basis $c_j$ von $J_c$. Diese Zeilen sind unabhängig über $F$. Wähle $T$ so, dass $\tilde f_i T=\dot{\tilde f}_i$ und $c_jT=0$; ein linearer Operator mit diesen Werten auf unabhängigen Formen existiert durch Basisergänzung im Dualraum. Jede ursprüngliche Zeile ist eine konstante Kombination der $\tilde f_i$ plus ein linear-polynomialer Vektor in $J_c$ (die Differenz ist polynomial und $J_c$ ist konstant). Ihre Ableitung minus $p_tT$ liegt deshalb in $J_c$. □

**hergeleitet.** Das Lemma setzt keine Konstanz von $J_z$ voraus. Es ist auch in positiver Charakteristik gültig: Der Pol- und Gradbeweis verwendet keine gewöhnliche Ableitung zur Erkennung von Konstantheit, keine Division durch die Charakteristik und keine separabilitätsbezogene Voraussetzung. Die Ableitung wird erst nach der Konstanz der Koeffizienten eingesetzt.

### 2.2 Konstante Rückkehr bei konstantem projizierten Träger

**hergeleitet.** Für beide Dualfälle definiere den rechten Träger $B_z\subset Y^*$ als die Summe aller rechten Kontraktionen von $G_z$ mit $x\in X$. Also $G_z\subset S\otimes B_z$. Für $v\in Z\setminus\{0\}$ gilt

$$D(v)\subset N_v\cap B_z^\perp.\tag{ANN}$$

Denn für $y\in D(v)$ und $r\in G_z$ ist $r(x,y)=r(v,E_y x)=0$ für alle $x$, da $r$ links $Z$ annulliert. Das Argument benötigt keinen Einheitsnenner.

**hergeleitet.** Die freie Rückkehr auf der konstanten Scheibe liefert einen festen Raum $Y_0$ der Dimension $2(10-q)$ und eine konstante Identifikation

$$Y_0=Z\otimes D_q,\qquad \dim D_q=10-q,\qquad N_v=v\otimes D_q.\tag{SLICE}$$

Dazu wähle eine generische konstante Ausgangsrichtung $v_0\in Z$ und setze $D_q=N_{v_0}$; der Isomorphismus auf $Y_0$ ist die freie Scheibenrückkehr $Z\otimes N_{v_0}\to Y$. Die Aussage über $N_v$ gilt sogar für jeden $v\ne0$ in $Z_F$: Die kommutative Rückkehr gibt $M_z(x,E_y^Z v)=M_z(v,E_y^Z x)$ für $x\in Z$; die Bilddimension ist $10-q$. Der Scheibenstern hat für jedes unabhängige Paar in $Z$ Rang $q$, weil seine beiden Bilder zusammen genau $M_z(Z\otimes Y)$ aufspannen (Dimension $10+q$), und $M_z(v,Y)$ Dimension zehn hat. Somit $\dim N_v=10-q$ überall, was die Inklusion zur Gleichheit macht. Auch die Auswahl der Identifikation ist konstant, da $R_Z$ konstant ist.

**hergeleitet.** Setze $P^c=(X\otimes Y)/(R^c)^\perp$ mit der konstanten Quotientenabbildung $M^c$. Für eine konstante Richtung $v\in Z\setminus\{0\}$ definiere

$$D^c(v)=\{y:M^c(X\otimes y)\subset M^c(v\otimes Y)\}.$$

Dies ist ein konstanter Raum. Da $R^c$ und $R_z$ dieselbe Restriktion auf $Z\otimes Y$ haben, ist $M^c(v,-)$ injektiv (SN) und $D^c(v)\subset N_v$. Die Rückkehr $E_y^c(x)$ modulo $R^c$ ist auf $D^c(v)$ eindeutig und konstant. Wegen $R_z=R^c+G_z$ und $G_z(v,Y)=0$ gilt exakt

$$D(v)=D^c(v)\cap B_z^\perp,\qquad E_y=E_y^c\quad(y\in D(v)).\tag{DC}$$

In der Richtung von rechts nach links annulliert die Relation $x\otimes y-v\otimes E_y^c x$ sowohl $R^c$ als auch $G_z$; sie liegt deshalb in $\mathcal L_z$. Die Gegenrichtung folgt aus (ANN) und den $R^c$-Gleichungen.

**hergeleitet. Lemma (FR-proj).** Falls für irgendeine konstante Nichtnullrichtung $v\in Z$ der Raum $D(v)$ konstant ist, liegt ein Widerspruch vor. Insbesondere kann der projizierte rechte Träger

$$\bar B_z=B_z|_{Y_0}\subset Y_0^*$$

nicht konstant sein.

**hergeleitet. Beweis.** Aus (DC) ist bei konstantem $D(v)$ auch die volle Rückkehr auf ihm konstant. Bezeichne sie mit $E:X\otimes D(v)\to Y$. Es genügt, konstante Relationen $\zeta=\sum_i x_i\otimes y_i\in\ker E$ zu betrachten, da der Kern von $E$ konstant ist. Für solche Relationen gilt $M_z\zeta=0$. Auf einer Zeile mit $a_t(v)=0$ identisch folgt aus der Rückkehr $a_t(x)b_t(y)=a_t(v)b_t(E_yx)$, dass $b_t(y)=0$ für alle $y\in D(v)$. Dort verschwindet $(\dot a b)(\zeta)$. Bei einer statischen linken Zeile verschwindet er ebenfalls, da $\dot a_t$ proportional zu $a_t$ ist. An jeder verbleibenden bewegten Zeile ist für konstantes $y\in D(v)$ das Verhältnis $\gamma_t(y)=b_t(y)/a_t(v)$ konstant: $b_t(E_yx)=\gamma_t(y)a_t(x)$ ist linear-polynomial für konstante $x$, und wegen der unabhängigen linken Koeffizienten kann man Auswertungen $1,z$ wählen; $\gamma_t$ und $z\gamma_t$ sind daher beide Polynome vom Grad höchstens eins. Aus $M_z\zeta=0$ folgt $a_t(z)(\sum_i\gamma_t(y_i)x_i)=0$. Das Argument ist konstant, sodass auch $\dot a_t$ darauf verschwindet. Damit $W(\dot a b)\zeta=0$; nach (B4) ist $\zeta=0$. Also ist $E$ injektiv, was $4\dim D(v)\le10$ erzwingt. Wegen $\dim D(v)\ge3$ Widerspruch. Falls $\bar B_z$ konstant ist, ist $D(v)$ für jedes konstante $v$ konstant, denn $D^c(v)\subset N_v\subset Y_0$ und (DC) beschreibt es durch konstante Gleichungen. □

### 2.3 Vollständig nichtstabiler Dualfall (Fall 2b)

**übernommen (Quelle: Schlupf eins §§3.1 und 3.3).** Bei beiden nichtstabilen Dualräumen bleibt für die Zielprofile nur die konstante Ausnahmeebene $S=Z^\perp$ übrig. Für die Ausnahmeindexmenge $I_*$ gilt: $a_t(z)\in S$ für $t\in I_*$; $R_I\subset G_z$; $R_z=R^c+R_I$. Ein Funktional $\phi\in R_I$ entspricht einem auf $I_*$ getragenen $h^\vee=\phi\widehat W\in H^\vee$. Bei einem generischen Einheitsnenner $u=a(x_0)$ (hier wird nicht $x_0\in Z$ verlangt) gilt aus den gemischten Brent-Identitäten

$$\phi(x\otimes y)=-\langle h^\vee,q_x\dot b(y)\rangle,\qquad h^\vee\perp P,\quad q_x=a(x)/u,\quad P=\operatorname{span}\{q_xb(y)\}.$$

**hergeleitet.** Für jeden Ausnahmeindex ist $a_t(z)\otimes b_t(z)\in G_z$, weil es eine originale Produktzeile ist und links in $S$ liegt. Da $a_t(z)\ne0$, liegt $b_t(z)$ im rechten Träger $B_z$. Wende (RP) auf die Zeilen $b_t(z)$, $t\in I_*$, an. Sei $C_*$ der konstante Teil ihres rechten Spanns, also $C_*$ konstant und $C_*\subset B_z$. Es gibt $T:Y\to Y$ mit $\dot b_t-b_tT\in C_*$ auf $I_*$. Für $h^\vee$ mit Träger in $I_*$ folgt

$$\phi(x\otimes y)=-\sum_{t\in I_*}h_t^\vee q_x(t)(\dot b_t-b_tT)(y),$$

weil der abgezogene Anteil $\langle h^\vee,q_xb(Ty)\rangle$ null ist. Somit $\phi\in X^*\otimes C_*$; da $\phi\in S\otimes Y^*$, sogar $\phi\in S\otimes C_*$. Dies gilt für ganz $R_I$.

**hergeleitet.** Schreibe $G^c=R^c\cap(S\otimes Y^*)$, einen konstanten Raum. Weil $R_z=R^c+R_I$ und $R_I\subset G_z$, gilt $G_z=G^c+R_I$. Sein rechter Träger ist folglich genau die Summe des konstanten rechten Trägers von $G^c$ und $C_*$: Die Inklusion in diese Summe folgt aus dem letzten Absatz; umgekehrt liegen beide Teilräume in $B_z$ (der erste wegen $G^c\subset G_z$, der zweite wegen $b_t\in B_z$ auf $I_*$). Also ist $B_z$ konstant. Nach (FR-proj) Widerspruch. **Der gesamte noch offene Fall 2b fällt, für beide Zielprofile und beide $q$.**

**hergeleitet.** Der neue Schritt über die rechte Ableitung ist das Lemma (RP) mit konstantem Quotienten, nicht die Behauptung, dass beliebige bewegte rechte Pencils selbst konstant seien. Die gemeinsame Korrektur $T$ existiert modulo den konstanten Teil des Spanns, und genau dieser Teil verbleibt nach der gemischten Brent-Ausgabe. Keine Einschränkung an die Dimension des rechten Spanns der Ausnahmezeilen ist notwendig.

## 3. Ansatz 2 — Stabiles $D^\vee$, Kodimension eins und der letzte bewegte Pencil

### 3.1 Verschärfte Trägerbilanz

**übernommen (Quelle: Schlupf eins §3.1, Fall 2a).** Nun ist $D^\vee$ stabil und $H^\vee$ nicht stabil. Es gilt (C1) und (Z2), insbesondere

$$G_z=G^c+F(a_*(z)\otimes b_*(z)),\qquad \dim G^c=g-1,\tag{G1}$$

weil der Erzeuger außerhalb $R^c$ liegt und links in $S$. Für unabhängige Transzendente $z,w$ enthält $G_z\cap G_w$ stets $G^c$, nach gemeinsamer Skalarerweiterung. Konstanz eines rational definierten Unterraums folgt aus Gleichheit an zwei unabhängigen generischen Schnitten, z.B. mittels der eindeutigen reduzierten Zeilenstufenform und $k(z)\cap k(w)=k$.

**hergeleitet.** Schreibe $b=\dim B_z$, $p=\dim\bar B_z$ und $E_0=Y_0^\perp$, sodass $\dim E_0=2q-10$. (Hier ist die Zahl $b$ nicht der rechte Pencil.) Da $D(v)\subset N_v$ Dimension mindestens drei hat und den **gesamten** rechten Träger $B_z$ annulliert, folgt für jedes Nichtnull-$v\in Z_F$

$$\dim\bar B_z|_{v\otimes D_q}\le (10-q)-3=7-q.\tag{EVAL}$$

Aus zwei unabhängigen Richtungen in $Z$ und (SLICE) folgt $p\le2(7-q)$. Damit

$$\left\lceil\frac g2\right\rceil\le b\le p+\dim E_0\le4.\tag{B4dim}$$

Die untere Schranke ist $G_z\subset S\otimes B_z$, $\dim S=2$. Die obere Schranke verwendet (EVAL) gleichzeitig für den ganzen rechten Träger, im Unterschied zur einzelnen Sternvariation (VZ) der Vorarbeit. $p>0$, weil andernfalls $\bar B_z=0$ konstant wäre, und (FR-proj) schon einen Widerspruch gäbe.

**hergeleitet. Lemma (EXT).** Sei $C\subset Z^*\otimes D_q^*$ und gelte $\dim C|_{v\otimes D_q}\le d$ für alle $v\in Z$. Wenn $\dim C=2d$, dann $C=Z^*\otimes T$ für einen Raum $T\subset D_q^*$ der Dimension $d$. Beweis: Auswertung an einer Basis $v_1,v_2$ von $Z$ ist injektiv und hat Bild in $T_1\oplus T_2$ mit $\dim T_i\le d$. Die Gleichheit der Dimensionen erzwingt das gesamte direkte Produkt, beide Dimensionen $d$. Auswertung bei $v_1+v_2$ hat Bild $T_1+T_2$; die Schranke $d$ erzwingt $T_1=T_2=T$. □

**hergeleitet.** Weiter gilt an einer speziellen konstanten Scheibenrichtung $v\in Z$ mit einer Ergänzung $x_1\in Z,x_2,x_3\in X$ (also $v,x_1,x_2,x_3$ Basis) die zusätzliche Schranke

$$h\ge 2q+\delta_v+b,\qquad \delta_v=\dim(F_{x_2}^v(N_v)+F_{x_3}^v(N_v)).\tag{K-B}$$

Dabei ist $I=\operatorname{im}F_{x_1}^v$ von Dimension $q$ und $N_v=\ker F_{x_1}^v$. Für den speziellen Koszul-Operator $H_v$ ist der Rang des Sternteils $H_v(Y,Y,0)$ genau $2q+\delta_v$: Die Projektion auf die letzten beiden Komponenten hat Bild $I^2$ und der Projektionskern besteht aus dem angegebenen Summenraum in der ersten Komponente. Die Projektion des gesamten $\operatorname{im}H_v$ auf die letzten beiden Komponenten modulo $I$ hat Rang $b$. Denn sie wird durch $(\bar F_{x_3}^v,-\bar F_{x_2}^v)$ erzeugt; dessen duale Bildsumme ist der Spann aller Kontraktionen von $G_z$, also $B_z$. Hier wird der duale Raum von $(P_z/M_z(v,Y))/I$ mit $G_z$ identifiziert, weil $G_z$ genau die Funktionale auf $P_z$ sind, die $M_z(Z,Y)$ annullieren. Die Projektion vernichtet den Sternteil. Das liefert die Schranke zunächst für $\operatorname{rk}H_v$.

**hergeleitet. Präzisierung für spezielle Richtungen mit Nullkoordinaten.** Man braucht nicht anzunehmen, dass $h$ bei solchen Richtungen invariant bleibt. Der intrinsische Kommutationsraum $C\subset X\otimes P_z$, erzeugt durch $x\otimes M_z(x',y)-x'\otimes M_z(x,y)$, hat nach Gesättigt §1 (mit einer generischen Einheitsrichtung) Dimension $30+h$. Für jedes $v\ne0$ spannen die Relationen der Paare $(v,x_i)$ einen Teilraum $C_0$ der Dimension 30, wegen Injektivität von $M_z(v,-)$. Die Projektion von $C$ in die drei $x_i$-Komponenten modulo $M_z(v,Y)$ vernichtet $C_0$ und hat Bild $\operatorname{im}H_v$; daher $\operatorname{rk}H_v\le h$. Das beweist (K-B) auch bei identisch verschwindenden Koordinaten von $a(v)$. Schließlich gilt $\delta_v\ge1$ für generisches konstantes $v\in Z$, wenn $p>0$: Andernfalls würde $N_v$ vom vollen Stern und damit von $B_z$ annulliert, im Widerspruch zur nichtnull Projektion $\bar B_z$ bei generischem $v$. Keine Division durch $a_t(v)$ wird für diese Rangrechnung benutzt.

### 3.2 Ausschluss von q = 5, l = 11 oder 12

**hergeleitet.** Bei $q=5$ ist $Y_0=Y$, $E_0=0$, und $g=l-5\in\{6,7\}$. Aus (B4dim) gilt $b=3$ oder 4. Bei $b=3$ muss $g=6$ gelten und $G_z=S\otimes B_z$. Dann

$$G^c\subset G_z\cap G_w=S\otimes(B_z\cap B_w),\qquad \dim G^c=5.$$

Somit $\dim(B_z\cap B_w)\ge3$, also Gleichheit der beiden dreidimensionalen Räume; $B_z$ ist konstant. Nach (FR-proj) unmöglich.

**hergeleitet.** Bei $b=4$ liefert (EXT) mit $d=2$ aus (EVAL) die Form $B_z=Z^*\otimes T_z$, $\dim T_z=2$. Wenn $T_z$ nicht konstant ist, gilt an unabhängigen Schnitten $\dim(T_z\cap T_w)\le1$. Dann

$$\dim G^c\le\dim\bigl((S\otimes B_z)\cap(S\otimes B_w)\bigr)\le 2\cdot2\cdot1=4,$$

im Widerspruch zu $g-1\ge5$. Also $T_z$ und damit $B_z$ konstant, wiederum (FR-proj). **Beide Paare mit $q=5$ sind ausgeschlossen.**

### 3.3 Ausschluss von q = 6, l = 12 und Reduktion bei l = 11

**hergeleitet.** Bei $q=6$ ist $\dim Y_0=8$, $\dim E_0=2$, $p\le2$ und $g=l-6\in\{5,6\}$. Es gilt $b=3$ oder 4. Ist $p=2$, dann $\bar B_z=Z^*\otimes F\gamma_z$ nach (EXT) mit $d=1$. Die Gerade $F\gamma_z$ muss sich bewegen, sonst wäre $\bar B_z$ konstant und (FR-proj) widersprüchlich. An unabhängigen Schnitten haben diese projizierten Räume dann Schnitt null. Also

$$B_z\cap B_w\subset E_0,\qquad \dim(B_z\cap B_w)\le b-p=b-2.\tag{INT2}$$

**hergeleitet.** Sei zuerst $l=12$ ($g=6$). Falls $b=3$, ist $G_z=S\otimes B_z$ und derselbe Schnittbeweis wie bei $q=5,b=3$ erzwingt Konstanz von $B_z$, da $\dim G^c=5$. Falls $b=4$, muss $p=2$ gelten, und (INT2) liefert $\dim G^c\le2(b-2)=4<5$. Beide Möglichkeiten unmöglich. **Das Zielprofil $(7,12,17,0,3)$ ist jetzt vollständig ausgeschlossen.**

**hergeleitet.** Sei $l=11$ ($g=5$, $h=16$). Wegen $p>0$ gilt nach (K-B) $16\ge12+1+b$, also $b=3$ (sowie $\delta_v=1$ für generisches $v$). Wäre $p=2$, ergäbe (INT2) $\dim G^c\le2(b-2)=2<4$. Somit bleibt nur $p=1$. Die projizierte Gerade $\bar B_z$ ist nicht konstant, also haben ihre unabhängigen Schnitte Schnitt null; wegen $b-p=2$ ist $E_0\subset B_z$ und $B_z\cap B_w=E_0$. Da $\dim G^c=4$, folgt zwingend

$$\boxed{G^c=S\otimes E_0,\qquad G_z=S\otimes E_0+F(a_*(z)\otimes b_*(z)),\qquad \bar B_z=F\beta(z),}\tag{LAST}
$$

wobei $\beta(z)=b_*(z)|_{Y_0}$ ein nichtnull linear-polynomialer rechter Pencil mit nichtkonstanter projektiver Richtung ist. Der Erzeuger $a_*(z)\otimes b_*(z)$ ist die **ursprüngliche** Produktzeile aus (C1). Insbesondere liegt $a_*(z)$ in $S$ und $\beta(z)$ ist vom Grad höchstens eins in einer konstanten Basis von $Y_0^*$. Es wird hier keine Linearität eines frei gewählten rationalen Erzeugers behauptet.

### 3.4 Die konstante Quotientenrückkehr wird auf der ganzen Scheibe erzwungen

**hergeleitet.** Arbeite nun ausschließlich in (LAST). Für generische konstante $v\in Z$ ist $\beta(z)|_{N_v}$ nichtnull, weil die $N_v$ den Raum $Y_0$ aufspannen. Nach (DC) und (LAST) gilt

$$D(v)=D^c(v)\cap\ker(\beta(z)|_{N_v}),\qquad D^c(v)\subset N_v,\quad \dim N_v=4.$$

Da $\dim D(v)\ge3$, hat $D(v)$ genau Dimension drei. Wäre $\dim D^c(v)=3$, wäre $D(v)=D^c(v)$ konstant, im Widerspruch zu (FR-proj). Somit $D^c(v)=N_v$. Außerdem muss für diese generischen $v$ die Richtung der Form $\beta(z)|_{N_v}$ nichtkonstant sein, da ihr Kern sonst ein konstantes $D(v)$ ergäbe.

**hergeleitet.** Die Gleichheit $D^c(v)=N_v$ gilt sogar für jeden Nichtnull-$v\in Z_F$. Beweis: Benutze die konstante Identifikation (SLICE), hier $Y_0=Z\otimes D_4$, $\dim D_4=4$. Für konstante Basiselemente $x$ von $X$ und $d$ von $D_4$ gilt für generisches konstantes $v$

$$M^c(x\otimes(v\otimes d))\in M^c(v\otimes Y).$$

Die Matrix mit den zehn Spalten $M^c(v\otimes y_j)$ zu einer konstanten Basis $y_j$ von $Y$ und der zusätzlichen Spalte $M^c(x\otimes(v\otimes d))$ hat daher Rang höchstens zehn. Ihre 11er-Minoren sind Polynome in den beiden Koordinaten von $v$, und sie verschwinden auf einer dichten Menge konstanter $v$. Sie sind identisch null. Da die ersten zehn Spalten für jeden Nichtnull-$v\in Z_F$ unabhängig sind (Konstanz der Scheibe und SN), gilt die Inklusion für alle solchen $v$. Durch Linearität in $x,d$ folgt $N_v\subset D^c(v)$, also Gleichheit. Insbesondere besteht die konstante Quotientenrückkehr für die ganze Scheibe, auch für spezielle und über $F$ definierte Richtungen.

### 3.5 Fall Rang eins des letzten rechten Pencils

**hergeleitet.** Betrachte $\beta(z)$ als lineare Abbildung $Z\to D_4^*$ bzw. Tensor in $Z^*\otimes D_4^*$. Ist ihr Rang über $F$ eins, so haben auch die beiden konstanten Koeffizienten Rang höchstens eins (konstante und führende Koeffizienten der 2er-Minoren). Beide sind nichtnull und unabhängig, weil die projektive Richtung von $\beta$ nicht konstant ist. Schreibe sie als reine Tensoren. Wären sowohl die beiden linken als auch die beiden rechten Faktoren unabhängig, hätte der Pencil über $F$ Rang zwei (in passenden Basen ein nichtnull 2er-Minor mit Faktor $z$). Also hat $\beta(z)$ entweder einen festen rechten oder einen festen linken Faktor. Dieses Rang-eins-Pencil-Lemma gilt in jeder Charakteristik.

**hergeleitet.** Bei festem rechten Faktor gilt $\beta(z)=\ell(z)\otimes\gamma$ mit konstantem $\gamma\ne0$. Für generische konstante $v\in Z$ ist $\ell(z)(v)\ne0$, und wegen §3.4 ist $D(v)=v\otimes\ker\gamma$ konstant, Widerspruch zu (FR-proj). Bei festem linken Faktor gilt $\beta(z)=\ell\otimes\gamma(z)$ mit konstantem $\ell\ne0$. Wähle einen konstanten Nichtnullvektor $v$ in $\ker\ell\subset Z$. Dann annulliert $\beta(z)$ ganz $N_v=v\otimes D_4$, und nach §3.4 und (DC) gilt $D(v)=D^c(v)=N_v$, konstant von Dimension vier. Wieder Widerspruch zu (FR-proj). **Rang eins fällt.**

### 3.6 Fall Rang zwei: der sechsdimensionale Relationsraum kann nicht ausgegeben werden

**hergeleitet.** Es bleibt Rang zwei von $\beta(z):Z\to D_4^*$. Für jede originale Produktzeile $r_t(z)=a_t(z)\otimes b_t(z)$ mit $a_t|_Z\ne0$ gilt dann tatsächlich

$$r_t(z)\in R^c.\tag{OUT}$$

Beweis: Schreibe nach (C1) $r_t(z)=r_t^c+\lambda_t(z)(a_*(z)\otimes b_*(z))$ mit $r_t^c\in R^c$. Angenommen $\lambda_t\ne0$. Wähle über $F$ einen Nichtnullvektor $w\in Z$ mit $a_t(z)(w)=0$. Für jedes $y=w\otimes d\in N_w$ und jedes $x$ existiert nach §3.4 ein $y_x'\in Y$ mit $x\otimes y-w\otimes y_x'\in (R^c)^\perp$. Auswertung der letzten Produktzeilenidentität auf diesem Tensor ergibt

$$a_t(z)(x)b_t(z)(w\otimes d)=\lambda_t(z)a_*(z)(x)\beta(z)(w\otimes d),$$

weil $a_t(w)=a_*(w)=0$. Die Formen $a_t(z)$ und $a_*(z)$ sind unabhängig: die erste ist nichtnull auf $Z$, die zweite annulliert $Z$. Damit muss $\beta(z)(w\otimes d)=0$ für alle $d$ gelten. Rang zwei der Abbildung $Z\to D_4^*$ bedeutet Injektivität, also $w=0$, Widerspruch. Das beweist (OUT). Die Wahl $w\in Z_F$ darf vom Schnittparameter abhängen; genau dafür wurde die Ausdehnung auf alle Richtungen in §3.4 gezeigt. Hier werden keine Ableitungen von $w$ vorgenommen.

**hergeleitet.** Für die übrigen Zeilen, d.h. $a_t|_Z=0$ identisch, gilt $a_t(z),\dot a_t\in S$ und $r_t(z)\in G_z$. Aus (LAST) folgt für jede solche Zeile

$$b_t(z)|_{Y_0}\in F\beta(z),\tag{IN}$$

weil $a_t(z)\ne0$, und der gesamte projizierte rechte Träger nur die Gerade $F\beta(z)$ ist. (IN) ist eine Aussage über den Wert im generischen Schnitt; man braucht die Proportionalitätsfaktoren nicht abzuleiten und nicht als konstant anzunehmen.

**hergeleitet.** Wähle nun eine feste generische **konstante** Nichtnullrichtung $v\in Z$, so dass $a_t(v)$ nicht das Nullpolynom ist für alle Zeilen mit $a_t|_Z\ne0$. Eine solche Richtung existiert durch Vermeiden endlich vieler echter linearer Unterräume. Wegen §3.4 gilt $D^c(v)=N_v$, Dimension vier, und die Quotientenrückkehr ist eine konstante lineare Abbildung

$$T_v:X\otimes N_v\to Y,\qquad T_v(x\otimes y)=E_y^c(x).$$

Ihr Kern $K_v$ ist konstant, und

$$\dim K_v\ge4\cdot4-10=6.\tag{K6}$$

Dieser Kern ist ein Relationsraum der **konstanten Quotientenrückkehr**, nicht notwendig eine Syzygie von $M_z$ auf allen Koordinaten. Für die folgenden Rechnungen wird er nicht fälschlich als Teilraum von $\mathcal L_z$ angenommen.

**hergeleitet.** Auf jeder Zeile mit $a_t|_Z\ne0$ gilt nach (OUT) für alle $x\in X$, $y\in N_v$ die Identität

$$a_t(z)(x)b_t(z)(y)=a_t(z)(v)b_t(z)(T_v(x\otimes y)).\tag{Rcv}$$

Betrachte einen konstanten Tensor $\zeta=\sum_i x_i\otimes y_i\in K_v$. Auf einer statischen linken Zeile verschwindet die gemischte Auswertung auf $\zeta$, denn die Produktauswertung ist nach (Rcv) gleich $a_t(v)b_t(T_v\zeta)=0$ und $\dot a_t$ ist proportional zu $a_t$. Auf einer bewegten linken Zeile definiere für konstantes $y\in N_v$

$$\gamma_t(y)=\frac{b_t(z)(y)}{a_t(z)(v)}.$$

Nach (Rcv) ist $\gamma_t(y)a_t(z)(x)=b_t(z)(T_v(x\otimes y))$ linear-polynomial in $z$ für jedes konstante $x$, weil $T_v$ konstant ist. Unabhängigkeit der beiden linken Koeffizienten erlaubt die Auswertungen $1,z$, also ist $\gamma_t(y)$ konstant. Nach Summation von (Rcv) und Kürzen von $a_t(v)\ne0$ gilt

$$a_t(z)\Big(\sum_i\gamma_t(y_i)x_i\Big)=b_t(z)(T_v\zeta)=0.$$

Das Argument ist konstant; daher annulliert es auch $\dot a_t$. Folglich $\sum_i\dot a_t(x_i)b_t(y_i)=a_t(v)\dot a_t(\sum_i\gamma_t(y_i)x_i)=0$. Dies zeigt, dass $(\dot a b)(\zeta)$ auf allen Zeilen mit $a_t|_Z\ne0$ verschwindet. Es genügt, die Rechnung für konstante $\zeta$ auszuführen, weil diese den konstanten Raum $K_v$ aufspannen und die gemischte Auswertung $F$-linear ist.

**hergeleitet.** Auf den verbleibenden Zeilen mit $a_t|_Z=0$ gilt (IN). Schreibe $b_t(z)|_{Y_0}=\lambda'_t(z)\beta(z)$; da $y_i\in N_v\subset Y_0$ und $\dot a_t\in S=Z^\perp$, hängt ihre gemischte Auswertung

$$\sum_i\dot a_t(x_i)b_t(y_i)=\lambda'_t(z)\dot a_t\Big(\sum_i\beta(z)(y_i)x_i\Big)$$

nur von der Klasse $\sum_i\beta(z)(y_i)x_i\pmod Z$ ab. Somit faktorisiert die **gesamte** gemischte Auswertung auf $K_v$ über die lineare Abbildung

$$K_v\longrightarrow X/Z,\qquad \sum_i x_i\otimes y_i\longmapsto\Big[\sum_i\beta(z)(y_i)x_i\Big].\tag{FACT2}$$

Der Zielraum hat Dimension zwei. Nach der zweiten Brent-Gleichung gilt aber $W(\dot a b)(\zeta)=\zeta$ für jedes $\zeta\in X\otimes Y$, insbesondere für $K_v$. Die auf $K_v$ eingeschränkte gemischte Auswertung ist folglich injektiv. Aus (FACT2) ergibt sich $\dim K_v\le2$, im Widerspruch zu (K6). **Rang zwei fällt.**

**hergeleitet — ENDE DES AUSSCHLUSSES.** Die beiden Ränge eins und zwei sind erschöpfend, da $\beta(z)\ne0$ und $\dim Z=2$. Damit ist (LAST) unmöglich. Folglich fallen auch $(q,l)=(6,11)$ und das letzte Zielprofil $(7,11,16,0,3)$. Zusammen mit Ansatz 1 sind beide Dualfälle und alle vier verlangten Paare geschlossen. □

## 4. Reichweite, Abbruch und Prüfpflicht

**hergeleitet.** Übersicht der Fallentscheidung:

| Dualfall | q=5, l=11 | q=5, l=12 | q=6, l=11 | q=6, l=12 |
|---|---|---|---|---|
| Beide nicht stabil, konstante Ausnahmeebene | RP / FR-proj | RP / FR-proj | RP / FR-proj | RP / FR-proj |
| D^vee stabil | EXT / Schnitt | EXT / Schnitt | K-B, LAST, Rang 1/2 | Schnitt / FR-proj |

**übernommen (Quelle: Schlupf eins §§2–3).** Die Fälle $\eta_1=1$ und $\eta_2=1$ sowie die echt bewegte Ausnahmeebene, die 73 anderen Fünftupel mit $\upsilon=1$ und $q=7$ bei den zwei Zielprofilen sind Gegenstand der Vorarbeit. Die vorliegende Runde benutzt deren Ausschlüsse, statt sie erneut vollständig zu beweisen. Beide Gegenlesungen am Lesestand betreffen nur die vorherigen Schritte (DS/SB, ZS im stabilen Fall und die gesättigte Gruppe). Der Schlupf-eins-Bericht einschließlich seiner Dualklassifikation und (FR-V) bleibt eine Prüfpflicht.

**hergeleitet.** Die vierte Brent-Gleichung ist in (B4) enthalten, wird hier aber nicht isoliert als neues Axiom für den letzten Widerspruch benötigt. Der entscheidende Hebel ist die zweite gemischte Gleichung auf dem konstanten Raum $K_v$ sowie die dritte gemischte Gleichung im Ausnahmefall. Für echte lineare Pencils mit konstantem $W$ folgt die vierte ohnehin aus dem linearen Koeffizienten von $W(\dot a b)=I$. Der Ausschluss betrifft daher das gesamte echte Brent-System, nicht nur einen statischen Sternrangfilter. Alle Grad-, Pol-, Tensor- und Rangargumente bleiben bei Charakteristik 2 gültig; insbesondere ist keine Division durch 2 oder Ableitung als Test für Konstanz einer rationalen Funktion verwendet worden.

**offen. Prüfpflicht für eine unabhängige Gegenlesung.** Zuerst §2.1 prüfen: (RP), insbesondere der konstante Teil vor Quotientierung, die Unabhängigkeit an allen endlichen Stellen und die Korrektur durch $T$ auf der rechten Seite. Danach §2.2–2.3: Gültigkeit von (DC), der Sonderfall $a_t(v)=0$, und die Gleichheit des rechten Trägers mit der konstanten Summe in Fall 2b. In Ansatz 2 sind (EVAL) und (K-B) einschließlich des Rangvergleichs $\operatorname{rk}H_v\le h$ an einer speziellen Normierungsrichtung zu kontrollieren. Danach die Dimensionsschnitte bei unabhängigen Parametern in §§3.2–3.3, insbesondere die Gleichheit $G^c=S\otimes E_0$ in (LAST). Schließlich §3.4 (Ausdehnung von $D^c(v)=N_v$ mittels Minoren auf alle Richtungen über $F$), (OUT) mit dem variablen $w$, und §3.6: Konstanz des Kerns $K_v$, Unterschied zwischen einer Relation modulo $R^c$ und einer echten Produktsyzygie, und die genaue Faktorisierung (FACT2). Die Übernahme der Ausschlussfälle aus der letzten Schlupf-eins-Runde ist gesondert gegenzulesen. Keine neue numerische Kontrolle, kein Lean-Build.

**hergeleitet. Abbruch.** Zwei Ansätze: (1) rechter Pencil-Korrektur im vollständig nichtstabilen Fall, (2) Trägerbilanz und letzter Pencil im stabilen $D^\vee$-Fall. Beide schließen in der angegebenen Reichweite; kein dritter Ansatz. Keine Arbeit an den 24 Profilen mit Schlupf zwei, keine Rechnersuche nach Verfahren. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.

**offen.** Außerhalb der Stufen bleibt das Ergebnis ungeprüft. Der exakte Tensorrang ist nicht bestimmt; die 24 Profile des alten Filters mit $\upsilon=2$ sind hier unverändert offen.
