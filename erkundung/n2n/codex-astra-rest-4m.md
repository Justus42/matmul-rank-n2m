Außerhalb der Stufen, ungeprüft, kein Status.

# Astra Rest 4m – Rückkehr und Wurzelzeilen

- **Hergeleitet, relativ zu den unten genannten Eingängen.** Für alle sieben Profile des Auftrags ergibt sich ein Widerspruch. Das sind Prosaargumente ohne unabhängige Gegenlesung.
- **Hergeleitet (§2).** Bei bewegtem zweidimensionalem Rückkehrkern in einem konstanten Dreiraum beschränkt B4 den Kern der konstanten Rückkehrabbildung auf höchstens zwei Dimensionen. Das trifft die drei stabilen Profile mit $m=8,s=2$ und einen Zweig bei $m=9$.
- **Hergeleitet (§3).** Bei $m=9$ begrenzen die Produktblöcke schon den Zielraum einer konstanten Rückkehr.
- **Hergeleitet (§4).** Hat die Auswertung der Wurzelprodukte an einer zweiten Richtung höchstens eine Kerndimension, so tragen die gemischten Klassen höchstens das Doppelte des rechten Wurzelrangs bei. Dies trifft beide Profile mit $\delta=1$.
- **Hergeleitet (§5).** Im konstanten Profil liefert die generische Faser einen linearen Faktor oder eine feste rechte Gerade. In beiden Fällen greift die Wurzelzählung nach Entfernen eines Teilraums.

## 1. Lesestand und Eingänge

**Übernommen.** Erster Commit auf der ersten Elternlinie von `main` mit dem Auftrag ist `7ac94b2e5a56425d9a1751351bff6e59bc76fbbf` (Merge #1331, Anlage im Seitenzweig `6c6fe3ca0bd55cce8bc3e3e2a071a38c85cda0e7`). Profilumfang und Restlagen aus `auftrag-codex-astra-rest-4m.md`. Regeln aus `CLAUDE.md`, insbesondere 3, 5–7, 9, 11 und 15, sowie die fünf Einträge `versuche/V-R4M*`. Die Markierung eines Absatzes gilt auch für seine Formeln und Unterpunkte.

**Übernommen** aus `chatgpt-4m-paket-a8-2.md` und `chatgpt-4m-paket-a9-2.md`, jeweils §§1, 3 (A8-2 und A9-2). Über dem algebraisch abgeschlossenen Konstantenkörper $k$ und $F=k(z)$ seien $X,Y$ von Dimension $4,m$. Wir identifizieren konstante Räume mit ihrer Skalarerweiterung. Die Originalzeilen sind $a_t=A_t+zC_t$, $b_t=B_t+zJ_t$, $M_t=a_t\otimes b_t$. Für die konstante Ausgabe $W$ gelten insbesondere $WM=0$, $W(CB)=I$ mit Zeilen $C_t\otimes B_t$. Der Zeilenraum $R_z$ hat Dimension $m+l$, sein größter konstanter Teil heißt $R^c$, seine kleinste konstante Hülle $R^+$, deren Zuwachs $e$. SN gibt Injektivität von $M(v,-)$ für jedes $v\ne0$. Der volle Rückkehrkern $D(v)$ besteht aus den $y$ mit
$$
M(x,y)=M(v,E_x y)\quad(x\in X).
$$
Er hat auch an speziellen Ankern mindestens die generische Dimension $s$.

**Übernommen (CS, DC, FR aus denselben Abschnitten und `chatgpt-4210-schlupf-eins.md` §§2–3).** Bei $\Delta=1$ gilt $R_z=R^c+(R_z\cap(S\otimes Y^*))$. Für die konstante Zweierscheibe $Z\subset S^\perp$ gilt mit $G_z=R_z\cap(Z^\perp\otimes Y^*)$ auch $R_z=R^c+G_z$, $\dim G_z=l-q$. Für $0\ne v\in Z$ ist der Rückkehrkern innerhalb von $Z$ konstant von Dimension $m-q$, sein Name ist $N_v$. Der volle Kern $T=D^c(v)$ bezüglich $R^c$ ist konstant, liegt in $N_v$ und hat eine eindeutige konstante Rückkehr $E:X\otimes T\to Y$, da die Kontraktion an $v$ schon auf $R^c$ ganz $Y^*$ trifft. Auf $D(v)\subset T$ ist dies die echte Rückkehr. Bei $\gamma=0$ ergänzt eine Originalzeile $a\otimes b$ den Raum $R^c$ um eine Dimension, $S$ ist der Spann ihrer linken Koeffizienten und $D(v)=T\cap\ker b$.

**Hergeleitet (Erinnerung an FR).** Ist die Rückkehr auf einem konstanten Teilkern konstant, ist sie dort injektiv als Tensorabbildung. Dasselbe gilt innerhalb einer konstanten Scheibe mit konstanter Rückkehr. Für eine konstante Kernrelation $\xi=\sum x_i\otimes y_i$ ist $M\xi=0$. Verschwindet $a_t(v)$ identisch, verschwindet $b_t(y_i)$ für alle $i$ oder die linke Zeile auf der Scheibe. Bei projektiv statischer linker Zeile ist $C_t$ dort proportional zu $a_t$. Sonst ist $b_t(y_i)/a_t(v)$ konstant, denn multipliziert mit den beiden linken Auswertungen $1,z$ gibt es lineare Polynome $b_t(E_x y_i)$. Nach Kürzen von $a_t(v)$ in der Relation und Koeffizientenvergleich folgt auch hier $(C_t\otimes b_t)\xi=0$. Bei $z=0$ liefert B4 also $\xi=0$. Konstante Relationen genügen wegen Konstanz der Abbildung.

## 2. Die bewegte Zusatzzeile

### 2.1 Lemma

**Hergeleitet.** Im stabilen Fall von §1 gelte $\dim S=2$, $\dim T=3$ und $\beta=b|_T=B+zJ$ mit unabhängigen $B,J$. Angenommen, für generisches $x$ ist der Paarrang von $v,x$ gleich $m-s$ mit $s=2$ (Paarrang bedeutet $\dim(M(v,Y)+M(x,Y))-m$). Dann
$$
\dim\ker(E:X\otimes T\to Y)\le 2.
$$

**Hergeleitet, Symmetrie.** Für generisches $x$ ist der Kern von $y'\mapsto M(v,y')\bmod M(x,Y)$ genau $D(x)$ durch Inklusion und Dimension. Für $y\in D(v)$ gehört $E_xy$ dazu. Die Rückkehr an $x$ von $E_xy$ in Richtung $w$ ist $E_wy$ – auf den Zeilen mit $a_t(v)\ne0$ folgt das durch Einsetzen von $b_t(E_xy)=a_t(x)b_t(y)/a_t(v)$ und Kürzen von $a_t(x)$, und diese rechten Zeilen trennen $Y$ nach SN. Somit gilt auf **allen** Zeilen
$$
M(w,E_xy)=M(x,E_wy).
$$
Dies setzt sich linear auf alle $x$ fort. Für jedes konstante $r\in R^c$ ist daher $r(w,E_xy)-r(x,E_wy)$ für konstante $w,x$ eine konstante Form auf $T$, die auf $\ker\beta$ verschwindet. Sie ist null, da $F\beta$ keine nichttriviale konstante Form enthält. Also ist $r(w,E_xy)$ für ganz $T$ symmetrisch in $w,x$. Dies ist der Transport aus `antigravity-rest-4m-m8.md` Lemma 2(a), hier vor dem Übergang zu konstanten Vektoren angewendet.

**Hergeleitet, Koeffizienten.** Setze $a=A+zC$. Auf $X\otimes T$ werte eine Form $r$ durch
$$
r(x,y)-r(v,E_xy)
$$
aus. Dies tötet $R^c$ und gibt für die Zusatzzeile $a\otimes\beta$. Dessen drei Koeffizienten sind unabhängig, weil beide Faktoren je zwei unabhängige Koeffizienten haben. Somit sind die drei Koeffizienten der Zusatzzeile modulo $R^c$ unabhängig. Jede Originalzeile ist modulo $R^c$ ein **konstantes** Vielfaches $\lambda_t$ der Zusatzzeile, denn die drei Koordinaten sind $\lambda_t(1,z,z^2)$ und alle polynomial vom Grad höchstens zwei. Aus $WM=0$ folgt $W\lambda=0$ durch Projektion der Eingangsformen modulo $R^c$.

**Hergeleitet, Zeilenform.** Schreibe $\beta_t=b_t|_T$, $u=a_t(v)=u_0+zu_1$, $\lambda=\lambda_t$. Es gilt als Form auf $X\otimes T$
$$
a_t\otimes\beta_t-u\,b_t E=\lambda a\otimes\beta. \tag{1}
$$
Bei $\lambda=0$ verschwindet $C_t\otimes B_t$ auf $N=\ker E$ nach genau der zeilenweisen Rechnung von FR in §1. Bei $\lambda\ne0,u=0$ folgt $a_t=c a$, $\beta_t=(\lambda/c)\beta$ für $c\in k^\times$ durch Proportionalität und Unabhängigkeit der Koeffizienten von $a$. Dann ist $C_t\otimes B_t$ auf $X\otimes T$ gleich $\lambda C\otimes B$.

**Hergeleitet.** Für $\lambda\ne0,u\ne0$ homogenisiere (1) auf Grad zwei und setze die projektive Nullstelle von $u$ ein. Da $a,\beta$ dort beide nichtnull sind, gibt es $c\in k^\times$ und konstante Formen $Q_t,d_t$ mit
$$a_t=c a+u Q_t,\qquad \beta_t=(\lambda/c)\beta+u d_t,\qquad
 b_t E=a_t\otimes d_t+(\lambda/c)Q_t\otimes\beta. \tag{2}$$
Die letzte Gleichung folgt durch Kürzen in (1). Entscheidend ist, dass alle diese $Q_t$ **gleich** sind. Denn $a_t\otimes b_t-\lambda a\otimes b$ gehört zu $R^c_F$. Antisymmetrisieren nach Einsetzen von $E$ in den rechten Faktor gibt nach (2) und der Symmetrie
$$
a\wedge(b E)=(a\wedge Q_t)\otimes\beta,
$$
wobei links für jedes $y$ die Form $x\mapsto b(E_xy)$ verwendet wird. Also ist $Q_t-Q_{t'}$ proportional zu $a$ über $F$ und als konstante Form null. Nenne die gemeinsame Form $Q$ (bei leerer Indexmenge null).

**Hergeleitet, B4.** Auf $N$ verschwindet der lineare Koeffizient $C_t\otimes d_t+(\lambda/c)Q\otimes J$ von $b_t E$. Ausmultiplizieren ergibt dort
$$C_t\otimes B_t-\lambda C\otimes B
=(\lambda/c) Q\otimes(u_1 B-u_0 J). \tag{3}$$
Die beiden anderen Zeilentypen geben links null. Nach Anwendung von $W$ verschwindet der gemeinsame Term wegen $W\lambda=0$. Die Inklusion von $N$ in $X\otimes Y$ faktorisiert also über die beiden Auswertungen $Q\otimes B,Q\otimes J$. Das gibt die Behauptung, auch in Charakteristik zwei.

### 2.2 Anwendung auf $m=8,s=2$

**Übernommen** aus `antigravity-rest-4m-m8.md` §4, gemeinsame Vorbemerkung und Nr. 5–7, mit der Auswahl aus `opus-rest-4m-runde2.md` §5 und `antigravity-rest-4m-m8-rho6.md` §§3.1–3.3. Für $(6,l,l+5,0,2)$ mit $(l,q)=(8,5),(9,4),(9,5),(10,5)$ verbleibt $\gamma=0$, $\dim S=2$. Für generisches $v\in Z$ ist der maximale Paarrang sechs und $D(v)$ bewegt bei $\dim D^c(v)=3$. Hier wird insbesondere die dortige Reduktion der konstanten Teilkerne übernommen, einschließlich Q-Komm-2 bei $l=10$. Für $q=4$ ist $D^c(v)$ ein echter Teilraum von $N_v$.

**Hergeleitet.** Bewegung des Kerns von $\beta$ erzwingt unabhängige Koeffizienten. §2.1 gibt $12-8\le\dim\ker E\le2$, ein Widerspruch in allen vier Fällen.

## 3. Anwendung auf $m=9$, $(7,11,16,0,2)$

**Übernommen** aus `opus-rest-4m-runde3.md` §3 und §7, aufbauend auf `opus-rest-4m-runde2.md` §4. Bei $q=6$ gibt es (a) $\dim S=1$, $X^*\otimes J_0\subset R^+$ mit $\dim J_0=3$, oder (b) $X^*\otimes K\subset R^c$ mit $\dim K=2$. In (b) ist bei $\gamma=1,\dim S=2$ der rechte Träger von $G_z$ konstant (RP, A9-2 §4.2, auch `opus-rest-4m-m9.md` §5.5). Von dort wird kein Ausschluss über KZ zusätzlich benötigt.

**Hergeleitet.** In beiden Fällen schreibe $J'$ für den genannten rechten Block, $H=(J')^\perp$, also $\dim H=6$ oder $7$. Jede konstante Rückkehrrelation $x\otimes y-v\otimes E_xy$ im Kern von $M$ wird auch von $R^+$ annulliert, da ihr Annulator konstant ist. Für $x,v$ unabhängig liefert der Block $y,E_xy\in H$, mit $E_v y=y$ also für die ganze Rückkehr. Dies gilt ebenso innerhalb einer Scheibe. Ein konstanter voller Zweikern an $v\in Z$ ist unmöglich, weil seine Rückkehr nach DC konstant und nach FR injektiv wäre, also $8\le\dim H$.

**Hergeleitet, $\dim S=1$.** Auf $V=S^\perp$ ist die Restriktion von $R_z$ nach CS konstant. Damit sind Kern und Rückkehr innerhalb von $V$ am konstanten $v\in Z\setminus0$ konstant (lineare Gleichungen mit eindeutigen Rückkehrwerten). Für die Kerndimension $d$ gilt $2\le d$ wegen $D(v)$ und $3d\le\dim H$ nach FR auf $V$. Also $d=2$ und $D(v)$ ist dieser konstante Zweikern. Damit entfallen (a) und dieser Teil von (b).

**Hergeleitet, $\dim S=2$.** In (b) ist $D(v)$ bewegt, da er sonst einen konstanten Zweikern enthält. Für $\gamma=1$ widerspricht das DC mit konstantem rechtem Träger ($D(v)$ ist der Schnitt von $T$ mit dessen Annulator). Für $\gamma=0$ folgt aus $D(v)=T\cap\ker b$ und $\dim N_v=3$ notwendig $T=N_v$ und Rang zwei der Koeffizienten von $b|_T$.

**Hergeleitet.** Der Paarrang steigt von sechs an $w\in Z$ unabhängig von $v$ auf mindestens sieben bei generischem $x$. Tatsächlich kontrahiere $\{r\in R_z:r(v,-)=0\}$ an $w$. Das Bild ist $N_v^\perp$, der Kern $G_z$. Die Kontraktion der Zusatzzeile an $x$ ist modulo diesem Bild nichtnull. Bei $w+\tau x$ hat daher ein Siebenerminor nichtverschwindenden linearen Term (sechs unabhängige Bildvektoren und diese Kernzeile). Der Rang ist höchstens $9-2=7$. §2.1 liefert nun $12-9\le2$, Widerspruch.

## 4. Wurzelprodukte mit kleinem Auswertungskern

### 4.1 Zähllemma

**Hergeleitet.** Sei $P\subset X^*\otimes H^*$ konstant, $v,x$ generisch konstant. Schreibe $P_v$ für den Kern der Auswertung an $v$, $P_{v,x}$ für den gemeinsamen Kern. Gegeben seien endlich viele feste Ebenen $L_i\subset X^*$ (Wiederholungen erlaubt), $0\ne p_i\in L_i\cap v^\perp$ und $d_i\in H^*$ mit $p_i\otimes d_i\in P$. Für beliebige $c_i\in L_i$ sei $g$ der Rang der $c_i\otimes d_i$ modulo $P$, $d=\dim\langle d_i\rangle$. Dann
$$
\dim P_{v,x}=0\ \Longrightarrow\ g\le d,\qquad
\dim P_{v,x}\le1\ \Longrightarrow\ g\le2d.
$$
Auch die entsprechende Schranke für den Auswertungskern auf dem Spann der Produkte genügt.

**Hergeleitet, Geometrie.** Verschiedene Ebenen liefern verschiedene projektive Schnittpunkte, da $v^\perp$ die endlich vielen festen Schnittgeraden vermeidet. Liegen mindestens drei verschiedene Schnittpunkte auf einer projektiven Geraden, so liegen die zugehörigen Ebenen in einem gemeinsamen dreidimensionalen Vektorraum. Zum Beleg für ein Tripel mit zwei sich schneidenden Ebenen ist deren Summe ein Dreiraum. Eine dritte Ebene außerhalb hätte generisch ihren Schnittpunkt außerhalb. Sind zwei Ebenen $U,V$ komplementär, so können die Punkte $u,w$ auf ihren projektiven Geraden unabhängig generisch gewählt werden. Unter den Hyperebenen durch $\langle u,w\rangle$ schneidet eine generische die dritte Ebene außerhalb von $\langle u,w\rangle$, sofern dieser Zweiraum die dritte Ebene trivial trifft. Das tut er generisch – modulo der dritten Ebene lassen sich aus $U,V$ unabhängige Bilder wählen, da beide Bilder nichtnull sind und zusammen den Quotienten spannen. Das schließt diesen Fall aus. Für weitere Punkte verwende dasselbe erste Paar. Alle Bedingungen betreffen nur endlich viele feste Tripel.

**Hergeleitet, lineare Rechnung.** Entferne Nullvektoren und wähle $d_1,\ldots,d_d$ als Basis aus der Liste. Wähle $x$ nach $v$ generisch, sodass kein $p_i(x)$ verschwindet. Normiere $p_i(x)=1$. Die Basisprodukte sind unabhängig und ihre Auswertungen spannen das Auswertungsbild. Bei Kern null hat jedes weitere Produkt in seiner Basisentwicklung nur Indizes mit gleichem $p_i$, durch Vergleich der $d_i$-Koordinaten. Pro Punkt mit rechter Dimension $b$ tragen die Klassen höchstens $b$ bei, denn die Ebene ist dieselbe und eine ihrer Richtungen verschwindet modulo $P$. Das gibt $g\le d$.

**Hergeleitet.** Bei eindimensionalem Kern schreibe seinen Erzeuger als $\sum_{j=1}^d q_j\otimes d_j$ mit $q_j(x)=0$. Für jeden weiteren Vektor $d_i=\sum_j h_j d_j$ gilt
$$
h_j(p_i-p_j)=\lambda_i q_j\quad(1\le j\le d).
$$
Fixiere $j_0$ mit $q_{j_0}\ne0$. Alle Punkte mit $\lambda_i\ne0$ liegen auf der projektiven Geraden durch $p_{j_0},q_{j_0}$, ebenso alle Basispunkte mit $q_j\ne0$ (mindestens ein $\lambda_i$ ist nichtnull). Für $q_j=0$ ist $h_j\ne0$ nur bei $p_i=p_j$ möglich. Somit nutzen Punkte auf der Geraden nur die $b$ Basisvektoren dort, Punkte außerhalb nur ihre jeweils eigenen, zusammen höchstens $d-b$ Beiträge. Auf der Geraden geben höchstens zwei verschiedene Punkte höchstens $2b$ Beiträge. Bei mehr Punkten liegen alle Ebenen dort im selben Dreiraum, also gibt es höchstens $3b-b$ Beiträge nach Abzug der $b$ unabhängigen Basisprodukte. Damit $g\le2d$.

### 4.2 Beide Profile $(6,10,15,1,s)$

**Übernommen** aus `opus-rest-4m-runde2.md` §5.3 und `antigravity-rest-4m-m8-rho6.md` §§3.4–3.5. Es gilt $X^*\otimes J_0\subset R^c$, $\dim J_0=2$, $q=5$. Die Wurzelwahl folgt ROOT/HROOT aus A8-2 §5.1 und `opus-rest-4m-runde3.md` §2.1.

**Hergeleitet.** Weil $\dim G_z=5$ und $Z^\perp\otimes J_0\subset G_z$ schon vier konstante Dimensionen liefert, hat $R^c$ nach CS Kodimension höchstens eins in $R_z$. Also $e\le2$ auch bei $\gamma=1$, da gegebenenfalls eine einzige Originalzeile vom Grad höchstens zwei ergänzt. Setze $H=J_0^\perp$ und $P=R^+|_{X\otimes H}$ von Dimension $10+e$. Nach SN gilt $\dim P_v=4+e\le6$.

**Hergeleitet.** Die Klassen $C_i\otimes B_i|_H$ spannen modulo $P$ nach B4, also $g=14-e\ge12$. Für jede nichtverschwindende Klasse sind beide eingeschränkten Pencils projektiv bewegt (sonst skalaren Faktor kürzen und Koeffizienten vergleichen). Mit $L_i=\langle A_i,C_i\rangle$, $z_i=-A_i(v)/C_i(v)$, $p_i=a_i(z_i)$ und $d_i=b_i(z_i)|_H$ gilt $p_i\otimes d_i\in P$ und die Klasse ist $C_i\otimes d_i$ modulo $P$, weil $C_i\otimes J_i|_H\in P$. Das gleiche Verfahren gilt in §5.

**Hergeleitet.** Der Produktspann hat Dimension mindestens $d$ und liegt in $P\cap(X^*\otimes\langle d_i\rangle)$, daher $12\le g\le3d$. Falls $d=4$, ist der Produktspann genau vierdimensional, mit injektiver Auswertung an $x$, also $g\le4$ nach §4.1. Sonst $5\le d\le6$, da die Auswertung an $x$ Rang $d$ auf dem Produktspann hat. Bei $d=5$ bleibt höchstens eine Kerndimension und $g\le10$, bei $d=6$ keine und $g\le6$. Jeder Fall widerspricht $g\ge12$.

## 5. Konstantes Profil $(7,10,16,0,1)$

**Übernommen** aus `chatgpt-4m-paket-a8-1.md` §§3–4, `antigravity-rest-4m-m8.md` Lemma 1 und §2 Nr. 2 sowie `antigravity-rest-4m-m8-konstant.md` §1. Es gilt $\dim R=18$, $\dim R_v=10$, $\dim R_{v,x}=3$. Auf $Y_*\cong X$ hat $R$ als Bild alle symmetrischen Bilinearformen (Q10), also hat $R_0=R\cap(X^*\otimes Y_*^\perp)$ Dimension acht. Für generisches $U=\langle v,x\rangle^\perp$ liegt $G=R_{v,x}$ in $U\otimes K_U$ mit $\dim K_U=2$. In der Tat liefert SPEC-t $3\le2t$ und $14+t\le16$, und der rechte Träger der Formen in $G$ annulliert den dortigen gemeinsamen Teilkern. Das Modell aus §3.1 des konstanten Restberichts wird nicht als Zerlegung vorausgesetzt.

**Hergeleitet, generische Faser.** Für jedes $0\ne p\in U$ enthält $G$ ein nichttriviales $p\otimes b$, da $G$ eine Hyperebene in $U\otimes K_U$ ist. Für generisches $p\in X^*$ ist die rechte Faser in $R$ genau eindimensional – bei mindestens zwei Dimensionen gäben zwei generische Punkte in generischem $U$ schon vier Dimensionen in $G$. Die eindeutige projektive Faser definiert also eine rationale Abbildung $\mathbb P(X^*)\dashrightarrow\mathbb P(Y^*)$ durch Lösen linearer Gleichungen.

**Hergeleitet.** Auf einer generischen projektiven Geraden $\mathbb P(U)$ ist die Abbildung durch den Kern einer einzelnen Gleichung auf $K_U$ gegeben, deren zwei Koeffizienten linear in $p$ sind. Ihr Grad ist folglich höchstens eins. Das gilt global – schreibe die Koordinaten als homogene Polynome gleichen Grades ohne gemeinsamen Faktor. Ihre gemeinsame Nullmenge hat Kodimension mindestens zwei und wird von einer generischen Geraden in $\mathbb P^3$ vermieden. Somit gibt es bei Einschränkung keinen Gradverlust. Es bleibt entweder eine feste Gerade $k\beta$ mit $X^*\otimes\beta\subset R$ oder eine lineare Abbildung $T:X^*\to Y^*$ vom Rang $r\ge2$ mit
$$
P_T=\langle p\otimes Tp:p\in X^*\rangle\subset R.
$$
Die Inklusion folgt durch Abgeschlossenheit. Mit einer an $\ker T$ angepassten Basis hat $P_T$ Dimension $4r-\binom r2$ – die Produkte der Kernbasis mit dem Bild sowie die Diagonal- und symmetrischen Kreuzterme auf einem Komplement. Die Kreuzterme erhält man durch Einsetzen von Summen auch in Charakteristik zwei.

**Hergeleitet, feste Gerade.** Auf $H=\ker\beta$ hat $P=R|_{X\otimes H}$ Dimension 14, $\dim P_v=7$ und $\dim P_{v,x}=1$. Denn jede auf $\langle v,x\rangle\otimes H$ verschwindende Form kann durch Abzug aus $X^*\otimes\beta$ auf ganz $\langle v,x\rangle\otimes Y$ zum Verschwinden gebracht werden, und $G$ verliert zwei Dimensionen. Die Wurzelrechnung aus §4.2 gibt $g=28-14=14$, aber $d\le6$ durch Auswertung von $P_v$ an $x$, also $g\le12$.

**Hergeleitet, linearer Fall.** Unter $Y_*\cong X$ ist $(Tp)|_{Y_*}$ proportional zu $p$ wegen Symmetrie. Die induzierte lineare Abbildung ist skalar (Basisvektoren und ihre Summen). Bei Skalar null liegt $P_T\subset R_0$, also $r=2$, da schon Rang drei neun Dimensionen gäbe. Setze $H=(\operatorname{im}T)^\perp$. Auf generischem $U$ ist $T$ injektiv, also spannen die $p\otimes Tp$ für $p\in U$ drei Dimensionen und damit ganz $G$. Die Restriktion von $P_T$ auf $\langle v,x\rangle\otimes Y$ hat somit Dimension $7-3=4$ und schöpft dort alle Formen mit rechtem Faktor in $\operatorname{im}T$ aus. Daher ist für $P=R|_{X\otimes H}$ der Kern $P_{v,x}$ null – nach Abzug einer passenden Form aus $P_T$ liegt jeder Lift in $G\subset P_T$. Somit $g\le d\le6$, während B4 $g=24-\dim P\ge24-(18-7)=13$ verlangt.

**Hergeleitet, Skalar ungleich null.** Normiere ihn auf eins. Dann $Y^*=\operatorname{im}T\oplus Y_*^\perp$ und $R=P_T\oplus R_0$, da $P_T$ die zehn symmetrischen Dimensionen liefert. Wieder ist $G\subset P_T$, also $(R_0)_{v,x}=0$. Zerlege jeden rechten Wurzelvektor als $d_i=\alpha_i Tp_i+d_i'$ mit $d_i'\in Y_*^\perp$, möglich wegen Symmetrie von $p_i\otimes d_i$ auf $Y_*$. Dann $p_i\otimes d_i'\in R_0$. Die ersten Anteile der gemischten Klassen tragen höchstens $16-10=6$ Dimensionen bei. Die zweiten tragen nach §4.1 höchstens $\dim Y_*^\perp=4$ bei. Das widerspricht $g=32-18=14$.

## 6. Rechentests und Prüfbedarf

**Hergeleitet (Rechnung).** Im Ordner `codex-astra-rest-4m/` mit Python ab 3.10 ohne Zusatzpakete ausführen, Assertions eingeschaltet lassen.

```sh
python3 rows.py
python3 sections.py
```

**Hergeleitet.** Ausgabe in `ausgabe.txt`. `rows.py` setzt $\lambda=1$, $a=x_1+zx_2$, $\beta=(1,z)$ und zählt auf drei linken und zwei rechten Koordinaten die bewegten Zeilen mit $u\ne0$, welche die Nullstellenbedingung aus (1) erfüllen. Es prüft die Zerlegung und (3) vor Reduktion auf $N$ durch Mitführen des verschwindenden Terms $u_0(C_t\otimes d_t+c^{-1}Q_t\otimes J)$. Es ergeben sich 48 bzw. 1296 Zeilen über GF(2) bzw. GF(3). `sections.py` vergleicht für alle 6545 Tripel verschiedener Zweiräume in GF(2)⁴ das identische Verschwinden der kubischen Minoren der generischen Schnittvektoren mit der Existenz eines gemeinsamen Dreiraums. Beides trifft auf dieselben 525 Tripel zu. Die Variablen bleiben formal. Kein Test erzeugt eine vollständige Brent-Zerlegung.

**Offen.** Unabhängige Prüfung der Eingänge und der neuen Schlüsse, besonders des Transports bei $a_t(v)=0$, der gemeinsamen Form $Q$, der generischen Schnittbedingung bei abhängigen Produkten und des Gradarguments in §5. Die gescheiterte direkte Zählung ohne Symmetrie steht in `versuche/V-R4M-astra-rueckkehr.md`. Keine Statusänderung und keine Lean-Formalisierung.

## 7. Danach offene Zustände

**Hergeleitet, relativ zu den übernommenen Restlagen.**

| $m$ | Noch offene Zustände aus dem Auftrag | Abhängigkeit |
|---|---|---|
| 9 | keine | §3 und §2.1 für den stabilen Zweig mit zweidimensionalem $S$ |
| 8 | keine | §2.2 für $s=2$, §4.2 für $\delta=1$, §5 für konstantes $R$ |
