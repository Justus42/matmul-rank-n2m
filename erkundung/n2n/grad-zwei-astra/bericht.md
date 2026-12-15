Außerhalb der Stufen, ungeprüft, kein Status.

# Das Polynommodell bei Grad zwei und der duale Produktraum

**hergeleitet.** Für echte lineare Pencils mit Fables generischer Auswertungsstruktur bei Grad zwei erhalte ich einen Ausschluss in beiden Formaten. Im Test (Exact) gilt über jedem Körper

$$
\operatorname{rk}[N\mid G]-\operatorname{rk}N
\le \begin{cases}17 &(n,m,r)=(3,6,30),\\
39 &(n,m,r)=(4,10,62).
\end{cases}
$$

**hergeleitet.** Der entscheidende Schritt ist die Inklusion $A(A\mathcal K)^\perp\subseteq\operatorname{row}(M\mathcal W)$. Rechts steht höchstens eine Dimension mehr als in $(A\mathcal K)^\perp$. Daraus folgt eine Einschränkung auf eine projektive Gerade und schließlich auf den Wechsel des rechten Rahmens. Der Schluss gilt für das Modell aus §3.6 bei generischem $z$. Er gibt keine Rangschranke für Verfahren außerhalb des Modells.

**übernommen (Quelle: GitHub).** Lesestand von `main` war [c294ac58480b57bded08d663b6f4b9cbb174fa16](https://github.com/Justus42/matmul-rank-n2m/commit/c294ac58480b57bded08d663b6f4b9cbb174fa16). Die Modellfrage steht in [Fable §§3.6–3.7](../../fable-grundfragen.md). Für (V) verwende ich die [Gegenlesung §§1–2](../antigravity-gegenlesung-grad-zwei.md), für (Exact) und die Syzygien [Grad zwei §§3 und 5](../chatgpt-grad-zwei.md), für die konstante Basis und den zweiten generischen Schnitt [Vierte Gleichung §§1 und 5](../chatgpt-grad-zwei-vierte-gleichung.md).

## 1. Annahme eines vollen Rangzuwachses

**übernommen (Quelle: Grad zwei §5).** Schreibe $a=a^{(0)}+za^{(1)}$, $b=b^{(0)}+zb^{(1)}$ und $B_{ij}(x\otimes y)=a^{(i)}(x)b^{(j)}(y)$ mit komponentenweiser Multiplikation. Setze $N=[B_{00}\mid B_{01}+B_{10}\mid B_{11}]$, $G=B_{10}$. Bei Zuwachs $nm$ gibt es ein konstantes $W$ mit $WN=0$, $WG=I$ durch lineare Fortsetzung von den unabhängigen Spalten modulo $\operatorname{im}N$.

**hergeleitet.** Nehme diesen Zuwachs an. Erweitere nötigenfalls den Konstantenkörper $k$ rein transzendent zu einem unendlichen Körper und rechne über $F=k(z)$. Setze $S_j=\operatorname{Sym}^j X$ für den homogenen Polynomraum in $n$ Basisvariablen. Nach (V) gibt es $J_z:S_2\to Y$ invertierbar mit
$b_t(J_z(xx'))=\mu_t a_t(x)a_t(x')$, alle $\mu_t\ne0$. Wähle $x_0$ konstant mit $u=a(x_0)$ überall ungleich null, möglich durch Vermeiden endlich vieler echter Unterräume. Setze
$$
q_x=a(x)/u,\quad v=b(J_z x_0^2),\quad b_f=b(J_z f)/v,\quad
c_x=a^{(1)}(x)/u,\quad d_f=b^{(1)}(J_z f)/v .
$$
Damit ist $q_{x_0}=1$, und $b_f$ wertet $f$ an den normierten Punkten $p_t:x\mapsto q_x(t)$ aus. Schreibe $A=q_X$, $P=A^3$ und $D_z=\operatorname{diag}(uv)$. Produkte von Räumen bezeichnen lineare Spannen.

**hergeleitet.** Für $\mathcal W=(1\otimes J_z^{-1})WD_z$ und $\mathcal K=\ker\mathcal W$ geben die Koeffizientengleichungen
$$
\mathcal W(q_x b_f)=0,\qquad
\mathcal W(c_x b_f)=x\otimes f,\qquad
\mathcal W(q_x d_f)=-x\otimes f .
$$
Seien $M:X\otimes S_2\to S_3$ die Multiplikation, $L=\ker M$, $p=\dim S_3$. Die kubische Injektivität gibt $\dim P=p$. Hier sind die benötigten Dimensionen.

| $n$ | $p$ | $\dim L$ | $\dim\mathcal K=r-nm$ | $\dim S_4$ | $\dim A\mathcal K$ höchstens |
|---|---|---|---|---|---|
| 3 | 10 | 8 | 12 | 15 | 21 |
| 4 | 20 | 20 | 22 | 35 | 43 |

**hergeleitet.** Tatsächlich ist $P\subset\mathcal K$ von Kodimension zwei. Neben $AP$ tragen die zwei Zusatzvektoren jeweils höchstens $n$ Dimensionen bei.

## 2. Dualisieren für alle Nenner

**hergeleitet.** Setze $D=(A\mathcal K)^\perp$ für die gewöhnliche Koordinatenpaarung und $H=\operatorname{row}(M\mathcal W)$. Dann
$$
\dim D\ge p-1,\qquad \dim H=p,\qquad AD\subseteq H. \tag{1}
$$
Für die Inklusion wähle $s\in X$ mit $q_s$ überall invertierbar. Für $\sum_i x_i\otimes f_i\in L$ gilt
$$
\sum_i(q_{x_i}/q_s)(c_s b_{f_i}+q_s d_{f_i})=\sum_i q_{x_i}d_{f_i}.
$$
Die Klammern liegen in $\mathcal K$, die Ausgabe rechts ist das Negative der Syzygie. Also enthält $(A\mathcal K)/q_s$ sowohl $\mathcal K$ als auch Urbilder von ganz $L$, somit $\ker(M\mathcal W)$. Orthogonale geben $q_sD\subseteq H$. Solche $s$ spannen $X$, womit (1) folgt. Insbesondere $D\subseteq H$.

**hergeleitet.** Wir identifizieren $H$ mit $S_3^*$ über $h=\phi M\mathcal W$. Dann
$$
\phi(xf)=\langle h,c_x b_f\rangle,\qquad h\perp\mathcal K. \tag{2}
$$
Eine Punktklasse fasst alle identischen $p_t$ über $F$ zusammen. Ist $h\ne0$ auf eine einzige Klasse mit Punkt $a_*$ beschränkt, so ist $\phi$ ein Vielfaches der kubischen Auswertung dort und der Punkt ist statisch, also über $k$ definiert. In der Tat ist $\sum_t h_t=0$. Für konstantes $x$ gilt $c_x=q'_x+c_{x_0}q_x$, wobei $q'_x$ auf der Klasse konstant ist. Daher liefert (2) den Faktor $\sum_t h_t c_{x_0}(t)$ mal $a_*(x)f(a_*)$. Bei projektiv bewegter linearer Zeile sind ihre beiden Koeffizienten unabhängig. Jede proportionale lineare Zeile ist dann ein konstantes Vielfaches davon (in geeigneten Koordinaten stehen $1,z$). Also wäre auch $c_{x_0}$ klassenkonstant und der Faktor null.

## 3. Höchstens eine Ausnahmegerade

**hergeleitet.** Ein unter Multiplikation mit einem Unterraum $B\subseteq A$ stabiler Raum zerfällt nach den Fasern gleicher $B$-Werte. Ein generisches Element von $B$ trennt die endlich vielen verschiedenen Wertevektoren, und Interpolation in diesem Diagonaloperator liefert die Faserprojektionen. Ist $D$ oder $H$ unter $A$ stabil, so spannen nach (2) statische kubische Auswertungen mindestens $p-1$ Dimensionen. Diesen Fall behandeln wir direkt in §4.

**hergeleitet.** Sonst ist $H=D\oplus Fe=AD$. Schreibe $ad\bmod D=\ell_a(d)e\bmod D$ für $a\in A,d\in D$. Kommutativität gibt
$$
\ell_b(d)[ae]=\ell_a(d)[be]\quad\text{in }F^r/H.
$$
Da $H$ nicht stabil ist, gibt es $a$ mit $[ae]\ne0$. Also sind alle $\ell_b$ proportional zu $\ell_a$, und $B=\{b:\ell_b=0\}$ ist eine Hyperebene von $A$ mit $1\in B$. Zerlege $D$ nach ihren Fasern. Auf jeder Faser ist $H$ der entsprechende Summand von $D$ multipliziert mit $A$ und aufgespannt. Nur eine Faser kann wachsen, da die Gesamtdifferenz eins ist. Alle übrigen Summanden sind $A$-stabil und zerfallen nach Punktklassen.

**hergeleitet.** Die Ausnahmefaser $I$ liegt auf einer projektiven Geraden $\mathbb P(U)$ mit $U\subset X^*$ zweidimensional. Denn die festen Werte auf $B$ ergeben nach Abzug der Werte mal $x_0$ genau $n-2$ unabhängige lineare Nullbedingungen. Außerhalb von $I$ bleibt jede Einschränkung eines $h\in H$ auf eine Punktklasse in $H$. Auch die Einschränkung auf $I$ liegt in $H$.

**hergeleitet.** Die statischen Punkte außerhalb von $I$, die solche Einzelsummanden tragen, spannen mit ihren quadratischen Auswertungen ganz $S_2^*$. Wähle dazu $0\ne l\in U^\perp\subset X$. Auf $I$ ist $c_l$ die Einschränkung einer linearen Form in den Punkten. Denn aus $a_t(l)=0$ folgt durch Ableiten $c_l(t)=-q_{l'}(t)$, wobei nur die Koeffizienten von $l$ in $l'$ eingehen. Für auf $I$ getragenes $h$ folgt $\phi(lf)=0$ aus (2) und $h\perp P$. Verschwindet $f$ an allen genannten statischen Punkten, so verschwindet daher jede $\phi$ auf $lf$. Das erzwingt $lf=0$ und $f=0$.

## 4. Der Rahmenwechsel hat kleinen Rang auf den Syzygien

**hergeleitet.** Adjungiere ein unabhängiges $w$ und setze $T=J_w^{-1}J_z$ auf $S_2$. Für jeden statischen Punkt $a_*$ mit einem auf seiner Klasse getragenen $h\ne0$ aus §2 ist die quadratische Auswertung $\epsilon_{a_*}$ ein linker Eigenvektor von $T$. Es gilt $\langle h,q_x d_f\rangle=-\phi(xf)$, also kann die normierte rechte Ableitungszeile $d$ nicht auf der Klasse konstant sein. Alle ursprünglichen rechten Zeilen der Klasse sind projektiv gleich nach (V). Wären sie projektiv bewegt, wären sie konstante Vielfache voneinander und $d$ wäre klassenkonstant. Somit ist ihre projektive Richtung konstant. Aus $b_t(z)J_z\sim\epsilon_{a_*}\sim b_t(w)J_w$ folgt die Eigenvektoraussage für diese Punkte.

**hergeleitet.** Betrachte
$$
R_T=M(1\otimes T)|_L .
$$
Im stabilen Fall aus §3 verschwindet sein Bild an den dort gewonnenen statischen Punkten, denn $M$ verschwindet auf $L$ und die quadratischen Auswertungen sind Eigenvektoren. Folglich ist $\operatorname{rk}R_T\le1$. Auch in diesem Fall spannen die zugehörigen quadratischen Auswertungen ganz $S_2^*$, da sonst alle $n$ unabhängigen Produkte einer verschwindenden Nichtnullquadrik mit den Variablen dort verschwänden.

**hergeleitet.** Im Ausnahmefall gilt $\operatorname{rk}R_T\le2$. Dazu setze $Z=M(1\otimes T)\mathcal W=M(1\otimes J_w^{-1})WD_z$. Seine Zeilen entstehen aus denen des Raumes $H(w)$ durch Multiplikation mit $D_w^{-1}D_z$. Außerhalb $I$ ist die Einschränkung jeder Zeile von $H(w)$ auf jede einzelne Punktklasse wieder in $H(w)$, da die Zerlegung aus §3 durch die Körperumbenennung $z\mapsto w$ mit denselben Indexmengen gilt. Jede solche Einschränkung annulliert $D_w^{-1}\ker W$ und damit $D_w^{-1}D_z P$. Also annulliert $Z$ jeden auf eine solche Klasse eingeschränkten Vektor aus $P$. Wegen $ZP=0$ gilt dies auch für die Einschränkung auf ganz $I$. Hier ist wesentlich, dass $W$ konstant bleibt.

**hergeleitet.** Für $\zeta=\sum_i x_i\otimes f_i\in L$ gilt $R_T\zeta=Z\sum_i c_{x_i} b_{f_i}$. Außerhalb $I$ verschwindet der Beitrag jeder Klasse. In der Tat fällt der Anteil $c_{x_0}\sum_i q_{x_i} b_{f_i}$ weg und der Rest ist klassenkonstant, wie man in einer konstanten Basis mit den $f_i$ als Koeffizienten sieht. Auf $I$ können wir aus $x\mapsto c_x|_I$ eine in den Punkten lineare Auswertung abziehen, die auf $U^\perp$ mit dieser Abbildung übereinstimmt. Dazu erweitern wir die in §3 auf einer Basis von $U^\perp$ gefundenen linearen Formen linear auf eine Basis von $X$. Die abgezogenen Produkte sind eingeschränkte Kubiken und verschwinden unter $Z$. Der Rest faktorisiert somit über die Einschränkung von $\zeta$ nach
$$
\ker\big(U^*\otimes\operatorname{Sym}^2 U^*\longrightarrow
\operatorname{Sym}^3 U^*\big).
$$
Dieser Raum hat Dimension $2\cdot3-4=2$. Das ergibt die behauptete Schranke.

## 5. Ein Lemma zur Polynommultiplikation

**hergeleitet.** Für $n\ge3$ und $\operatorname{rk}R_T\le2$ gilt $T=s\,\mathrm{id}+Q\otimes\lambda$ mit $Q\in S_2$, $\lambda\in S_2^*$. Bei Rang höchstens eins ist $T$ skalar.

**hergeleitet.** Für Basisvariablen $x_i$ und $y\in X$ liegen
$$
D_{ij}(y)=x_i T(x_j y)-x_j T(x_i y)
$$
im Bild von $R_T$. Sie spannen es, denn innerhalb jedes kubischen Monoms erzeugen Differenzen seiner Faktorisierungen den Kern der Multiplikation. Es gilt $x_iD_{jk}-x_jD_{ik}+x_kD_{ij}=0$. Bei einem Nichtnullwert wähle einen dritten Index. Die Relation ist eine nichttriviale lineare Syzygie zwischen höchstens zwei Basiskubiken des Bildes, da die drei Variablen unabhängig sind. Eine einzige Kubik ist unmöglich. Zwei unabhängige Kubiken mit einer solchen Relation sind $Q l_1,Q l_2$ für eine gemeinsame Quadrik $Q$ und unabhängige Linearformen. Denn die beiden linearen Koeffizienten der Relation sind teilerfremd und teilen jeweils die andere Kubik.

**hergeleitet.** Also gilt $x_i T(x_j y)=x_j T(x_i y)$ modulo $Q$ in jeder Basis. Wähle $x_0$ ohne gemeinsamen Faktor mit $Q$ und $x_1$ modulo $x_0$ teilerfremd zu $Q\bmod x_0$. Dies geht über dem unendlichen Körper durch Vermeiden der endlich vielen linearen Faktoren. Reduktion der Gleichung für $0,1$ modulo $x_0$ zeigt $T(x_0y)=x_0 L_y\bmod Q$ mit eindeutiger Linearform $L_y$. Kürzen von $x_0$ modulo $Q$ gibt $T(x_i y)=x_i L_y\bmod Q$. Die Zuordnung $y\mapsto L_y$ ist linear. Durch Symmetrie sind $x_i L_{x_j}-x_j L_{x_i}$ skalare Vielfache von $Q$. Die gleiche Dreierrelation wie oben erzwingt, dass alle diese Skalare null sind. Somit $L_{x_i}=s x_i$ mit gemeinsamem $s$. Im Fall $R_T=0$ geht die Rechnung direkt mit Gleichheiten im Polynomring durch Teilbarkeit von $T(x_0y)$ durch $x_0$. Damit folgt das Lemma.

## 6. Projektion der bewegten Zeilen

**hergeleitet.** Die statischen Eigenvektoren aus §4 enthalten eine Basis von $S_2^*$ über dem Konstantenkörper. In dieser Basis ist $T^*$ diagonal. Nach §5 weicht höchstens ein Diagonaleintrag von $s$ ab. Ist $T$ nicht skalar, so ist daher das Bild von $T^*-s\,\mathrm{id}$ die Gerade eines festen Basisvektors $\epsilon_b$ mit konstantem Punkt $b$. Bei skalarem $T$ wähle irgendeinen dieser Basisvektoren. Es gilt $s\ne0$ wegen der Invertierbarkeit.

**hergeleitet.** Projiziere $S_2^*$ modulo $\langle\epsilon_b\rangle$ mit Projektion $\pi$. Aus (V) folgt für jede Zeile
$$
\pi\big(b_t(z) J_z\big)=s\,\pi\big(b_t(z) J_w\big).
$$
Links steht bis auf einen nichtverschwindenden rationalen Faktor die projizierte quadratische Auswertung von $a_t(z)$. Rechts steht bis auf den gemeinsamen Faktor $s$ eine in $z$ lineare Zeile über $k(w)$. Bewegt sich $a_t(z)$ auf einer projektiven Geraden, die $b$ nicht enthält, so bleiben ihre drei quadratischen Koeffizienten nach Projektion unabhängig. In einer Basis mit den beiden Zeilenkoeffizienten und $b$ als ersten drei dualen Basisvektoren sieht man die Koordinaten $1,z,z^2$ und projiziert nur die zum Punkt $b$ gehörige reine Quadratkoordinate weg. Drei unabhängige Funktionen über $k(w)$ können auch nach gemeinsamer rationaler Skalierung nicht in $\langle1,z\rangle$ liegen. Also geht jede bewegte Gerade durch $b$.

**hergeleitet.** Folglich ist in jeder Koordinate $c_x(t)=\alpha_t q_x(t)+\beta_t b(x)$ für geeignete Skalare, auch bei statischer Zeile mit $\beta_t=0$. Für $\zeta=\sum_i x_i\otimes f_i\in L$ gilt damit
$$
\zeta=\mathcal W\left(\sum_i c_{x_i} b_{f_i}\right)
=\mathcal W\left(\beta\, b_{\sum_i b(x_i)f_i}\right).
$$
Die Identität auf $L$ faktorisiert über $S_2$. Das verlangt $8\le6$ bzw. $20\le10$. Dieser Widerspruch schließt den angenommenen Rangzuwachs aus.

## 7. Reichweite und Abbruch

**hergeleitet.** Bereits der Aufwärmfall trifft dieselbe Hürde wie das Hauptformat. Der Test (Exact) wurde allgemein über den Rangzuwachs behandelt. Gemäß Abbruchregel gab es keinen numerischen Rechenblock, keine Kandidatensuche und keine Faktoren. Eine Zerlegung wird nicht beansprucht.

**offen.** Eine unabhängige Gegenlesung steht aus. Besonders zu prüfen sind die Klassenrestriktion beim Wechsel von $D_z$ zu $D_w$ in §4 und das Kürzen modulo einer eventuell reduziblen Quadrik in §5. Für einen isolierten Schnitt ohne generische Identität (V) liefert §4 keinen solchen Schluss.
