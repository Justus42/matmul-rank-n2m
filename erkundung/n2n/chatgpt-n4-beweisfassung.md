Außerhalb der Stufen, ungeprüft, kein Status.

# Eine Untergrenze für den Tensorrang von ⟨4,2,m⟩ bei m = 6, 7, 8, 9

## 1. Aussage und Eingänge

**[hergeleitet] Satz.** Für jeden Körper $K$ und jedes $m\in\{6,7,8,9\}$ gilt für den gewöhnlichen bilinearen Tensorrang

$$R_K(\langle4,2,m\rangle)\ge 6m+2.$$

**[übernommen (Quelle: Yang, arXiv:2609.14393v3, Satz 2 und Gleichung (1))]** Als externe Beweiseingänge verwenden wir Yangs Satz 2, $R_K(\langle n,2,m\rangle)\ge(n+2)m+n-3$ für $m\ge n\ge4$ über beliebigen Körpern, und sein Rangbudget (1), in der unten präzisierten Normalform. Satz 2 reduziert unser Ziel auf den Ausschluss einer Zerlegung der Länge $r=6m+1$. Eine solche Zerlegung enthält keinen Nullterm, da dessen Entfernung Satz 2 widerspräche. Die Normalisierung wird unten aus der Zerlegungsidentität nachvollzogen; insbesondere brauchen wir keine Annahme, dass $K$ unendlich oder perfekt ist.

**[übernommen (Quelle: Lesenotiz Literaturwache, Tabelle der Glieder)]** Diese Fassung vereinigt die in §9 belegten, einzeln gegengelesenen Glieder. Sie benutzt keine Ranguntergrenze aus der früheren Untersuchung von ⟨4,2,5⟩; aus jener Fassung werden nur §§2–4 verwendet. Alle nachfolgenden Ausschlüsse sind auf die vier im Satz genannten Werte von $m$ beschränkt. Der Status dieser Zusammenschau ist ungeprüft; die Gegenlesungen der Glieder stammen sämtlich von Neon, nicht von mehreren unabhängigen Fremdmodellen.

## 2. Normalform und Rangbudget

### 2.1 Die generische Scheibe

**[übernommen (Quelle: Gesamtfassung §§2–4, Abstieg §1, Gegenlesung Zweikern §1)]** Angenommen, über $K$ existiert eine Zerlegung

$$AB=\sum_{j=1}^r\alpha_j(A)\beta_j(B)O_j,$$

mit linearen Formen $\alpha_j$ auf $K^{4\times2}$, $\beta_j$ auf $K^{2\times m}$ und $O_j\in K^{4\times m}$. Alle Faktoren sind nichtnull. Arbeite über $F=K(z)$ mit $z$ transzendent. Setze $X=F^4$, $Y=F^m$, $p=(1,z)$, $v=(-z,1)^T$. Definiere die linearen Abbildungen

$$a(x)_j=\alpha_j(xp),\qquad b(y)_j=\beta_j(vy^T),\qquad W(c)=\sum_j c_j O_j.$$

Die Koordinatenformen von $a,b$ heißen $a_j,b_j$; sie sind wegen Transzendenz und Nulltermfreiheit nichtnull. $\odot$ bezeichnet koordinatenweises Multiplizieren, bei Unterräumen den linearen Spann solcher Produkte; $\oslash$ bezeichnet Division durch eine koordinatenweise Einheit. Schreibe $\Psi(x,y)=a(x)\odot b(y)$. Für jede innere Zeile $p'$ und Spalte $v'$ gilt die Brent-Identität

$$W((\alpha_j(xp')\beta_j(v'y^T))_j)=(p'v')xy^T.\tag{Br}$$

**[hergeleitet]** Wegen $pv=0$ liegt der Spann aller $\Psi(x,y)$ in $\ker W$. Wegen (Br) mit $p'v'=1$ liegen alle Matrixeinheiten im Bild von $W$. Also ist $W$ surjektiv und $\dim\ker W=r-4m=2m+1$.

**[übernommen (Quelle: Gesamtfassung §2, Gegenlesung Zweikern §1)] Starke Normalisierung (SN).** Für jede Körpererweiterung $k/F$ und jede nichtnull Matrix $B\in k^{2\times m}$ sei $S_B$ der Träger von $(\beta_j(B))_j$. Eine innere Zeile $p'$ mit $p'B\ne0$ existiert. Verschwänden sämtliche $\alpha_j(xp')$ für $j\in S_B$, ergäbe die Zerlegung $x(p'B)=0$, mithin $x=0$. Daher besitzt die Matrix der Formen $\alpha_j(\cdot\,p')$, $j\in S_B$, einen nichtverschwindenden maximalen Minor. Vor der Auswertung bei $p'$ ist dieser Minor ein homogenes Polynom in zwei Zeilenkoordinaten über $K$. Er ist nicht identisch null; durch Dehomogenisierung und Transzendenz bleibt er bei $p=(1,z)$ nichtnull. Dies gilt für jeden realisierten Träger. Also ist $x\mapsto(\alpha_j(xp)\beta_j(B))_j$ injektiv. Für $B=vy^T$ folgt

$$\Psi(x,y)=0\quad\Longrightarrow\quad x=0\ \text{oder}\ y=0.\tag{SN}$$

Insbesondere sind $a,b$ injektiv; (SN) bleibt nach Skalarerweiterung gültig.

**[übernommen (Quelle: Gesamtfassung §2, Abstieg §1)]** Wähle $x_0\in X$ generisch mit koordinatenweise invertierbarem $u=a(x_0)$; dies ist über dem unendlichen $F$ möglich, weil alle $a_j$ nichtnull sind. Setze

$$\mathcal A=a(X)\oslash u,\qquad \mathcal B=b(Y),\qquad J=u\odot\mathcal B,\qquad Q=\ker W/J.$$

Damit $1\in\mathcal A$, $\dim\mathcal B=\dim J=m$, $\dim Q=m+1$. Eckige Klammern bezeichnen Klassen in $Q$. Definiere

$$F_x:Y\to Q,\qquad F_x(y)=[\Psi(x,y)].$$

Es gilt $F_{x_0}=0$. Ergänze $x_0$ zu einer Basis $(x_0,x_1,x_2,x_3)$, wobei $x_1$ generisch maximalrangig gewählt wird. Für $i=1,2,3$ setze $F_i=F_{x_i}$ und

$$\rho=\operatorname{rk}F_1=\max_{x\in X}\operatorname{rk}F_x,\quad I=\operatorname{im}F_1,\quad N=\ker F_1,\quad D=\bigcap_{i=1}^3\ker F_i,\quad s=\dim D,$$
$$\delta=\dim(F_2(N)+F_3(N)).$$

Hier wird $\delta$ in $Q$, nicht modulo $I$, gemessen. Die Wahl eines generischen maximalrangigen $x_1$ ist zulässig: Maximalrang ist offen, und auf diesem offenen Bereich bilden die Kerne ein Vektorbündel; der Rang der darauf eingeschränkten gemeinsamen Bildabbildung ist generisch konstant. Es wird keine Konstanz von $\delta$ für alle maximalrangigen Richtungen benötigt.

### 2.2 Yangs Gleichung und Sternabschätzung

**[übernommen (Quelle: Gesamtfassung §3, Yang Gleichung (1))]** Definiere $L:Y^3\to Q$ und $H:Y^3\to Q^3$ durch

$$L(v_1,v_2,v_3)=F_1v_1+F_2v_2+F_3v_3,$$
$$H(v_1,v_2,v_3)=(F_2v_1+F_3v_2,-F_1v_1+F_3v_3,-F_1v_2-F_2v_3).$$

Ihre Ränge heißen $l,h$. Die Abbildung $H$ ist die alternierende Augmentation: Die drei freien Einträge sind $c_{12}=v_1,c_{13}=v_2,c_{23}=v_3$, mit $c_{ji}=-c_{ij}$ und $c_{ii}=0$ auch in Charakteristik 2. Zur Identifikation mit Yang wähle die Basiswechselmatrizen $S_X=(x_0,x_1,x_2,x_3)$ und $S_2=\begin{pmatrix}1&-z\\0&1\end{pmatrix}$. Dann gelten $e_1^TS_2^{-1}=p$, $S_2e_2=v$ und die neuen Faktoren lauten $\alpha_j(S_X A S_2^{-1})$, $\beta_j(S_2 B)$, $S_X^{-1}O_j$. Die erste linke Spalte bzw. zweite rechte Zeile liefern genau unsere Auswertungen; der Ausgabekern bleibt erhalten und der erste linke Matrixeinheitenfaktor ist $u_j\ne0$. Die starke Normalisierung ist durch (SN) bzw. dessen Beweis für beliebige $B$ gesichert.

**[übernommen (Quelle: Yang, Gleichung (1), und Gegenlesung Gleichheitsfamilie §1)]** In dieser Normalform besagt Yangs Gleichung (1) für $n=4$:

$$3m+h\le l+3\dim Q,\qquad\boxed{h\le l+3.}\tag{1}$$

Die Gegenlesung #1171 hat diese Ungleichung auch direkt aus (Br) charakteristikfrei hergeleitet. Sie wird hier als bereits belegter Eingang übernommen, nicht aus Yangs Satz 2 zurückgeschlossen. Weiter gilt $\rho\le l\le m+1$. Für die Untergrenze $\rho\ge3$ (Yangs Lemma 14) wähle drei Koordinaten, auf welche $J$ surjektiv projiziert. Es existiert $0\ne x\in X$, dessen $a(x)$ auf diesen drei Koordinaten verschwindet. Nach (SN) hat $\Psi(x,Y)$ Dimension $m$ und projiziert dort auf null, während $J$ surjektiv projiziert. Somit hat $J+\Psi(x,Y)$ Dimension mindestens $m+3$, also $\operatorname{rk}F_x\ge3$. Insgesamt

$$3\le\rho\le l\le m+1.$$

**[hergeleitet (Quelle: Gleichheitsfall-delta §3.1, kleine Kerne §2.2)]** Sei $U=Y/D$, $\pi:Y\to U$ die Quotientenabbildung, $N_U=N/D$. Die $F_i$ faktorisieren eindeutig als $F_i=f_i\pi$, wobei $\bigcap_i\ker f_i=0$, $N_U=\ker f_1$. Einzel- und Kombinationsränge bleiben erhalten. Die auf $U^3$ induzierte Abbildung $\widetilde H$ nach derselben Formel wie $H$ mit $f_i$ statt $F_i$ hat Rang $h$. Schreibe $\bar f_i$ für $f_i$ modulo $I$ und setze

$$q=l-\rho=\dim(\operatorname{im}\bar f_2+\operatorname{im}\bar f_3),\quad M=\ker\bar f_2\cap\ker\bar f_3,\quad t=\operatorname{rk}(\bar f_3,-\bar f_2)=\dim U-\dim M.$$

**[hergeleitet]** Das Sternbild $S_H=\widetilde H(U,U,0)$ hat Dimension $2\rho+\delta$: Seine Projektion auf die letzten beiden Komponenten hat Bild $I^2$ und der Projektionskern im Sternbild ist $(f_2(N_U)+f_3(N_U),0,0)$. Sei $\Pi:Q^3\to(Q/I)^2$ die Projektion auf die letzten beiden Komponenten modulo $I$. Sie vernichtet den Stern; auf dem ganzen Bild von $\widetilde H$ hat sie exakt Rang $t$. Also

$$h\ge2\rho+\delta+t.\tag{S_t}$$

Da $q\le\operatorname{rk}\bar f_2+\operatorname{rk}\bar f_3\le2t$, folgt

$$2h\ge3\rho+l+2\delta.\tag{S}$$

**[hergeleitet]** Aus (1), (S) und der Dimensionsformel für $N$ erhalten wir die Zählfakten

$$3\rho+2\delta\le l+6\le m+7,\qquad m-\rho-2\delta\le s\le m-\rho.\tag{Zahl}$$

Denn $D$ ist der Kern von $n\mapsto(F_2n,F_3n)$ auf $N$, dessen Bild im Quadrat des $\delta$-dimensionalen Raums $F_2(N)+F_3(N)$ liegt. Bei $\delta=0$ ist $D=N$, also $s=m-\rho$. Gleichwertig gilt $\dim N_U=\dim U-\rho\le2\delta$.

## 3. Rückkehr, Quadriken und Kernbarrieren

### 3.1 Rückkehr und polare Identität

**[übernommen (Quelle: Gesamtfassung §4, Abstieg §1, Gegenlesung Zweikern §1)]** Für $y\in D$ ist $E_y:X\to Y$ durch $\Psi(x_0,E_yx)=\Psi(x,y)$ eindeutig bestimmt, da $\Psi(X,y)\subseteq J$ und $\Psi(x_0,\cdot)$ ein Isomorphismus auf $J$ ist. Mit $\mu_y=b(y)\oslash u$ gilt

$$b(E_yx)=\mu_y\odot a(x),\qquad E_yx_0=y.\tag{S_y}$$

Wegen (SN) ist $E_y$ für $y\ne0$ injektiv. Die Familie hängt linear von $y$ ab, einschließlich $E_0=0$. Insbesondere gilt $\mathcal A\odot b(D)\subseteq\mathcal B$.

**[hergeleitet]** Fixiere $0\ne y\in D$, schreibe für diese Rechnung $E=E_y$, $\mu=\mu_y$ und $\partial=d/dz$. Sei $\dot a$ bzw. $\dot b$ die Ableitung der jeweiligen Abbildungsmatrix, nicht der übergebenen Argumente. Weil die ursprünglichen Zerlegungsfaktoren über $K$ konstant sind, gelten $\dot a(x)_j=\alpha_j(x\partial p)$ und $\dot b(y')_j=\beta_j((\partial v)(y')^T)$. Aus (Br), $(\partial p)v=1$ und $p(\partial v)=-1$ folgt

$$W(a(x)\odot b(y'))=0,\quad W(\dot a(x)\odot b(y'))=x(y')^T,\quad W(a(x)\odot\dot b(y'))=-x(y')^T.\tag{8}$$

Differenziere $(S_y)$ zunächst für konstante Standardbasisvektoren $x$:

$$\dot b(Ex)+b((\partial E)x)=(\partial\mu)\odot a(x)+\mu\odot\dot a(x).$$

Multiplikation mit $a(x')$ und Anwendung von $W$ mittels (8) und $(S_y)$ ergeben

$$W((\partial\mu)\odot a(x)\odot a(x'))=-x'(Ex)^T-x(Ex')^T.\tag{R}$$

Die Gleichung ist $F$-bilinear in $x,x'$ und gilt deshalb für alle Argumente. Es werden ausschließlich die ursprünglichen Faktoren und die über $F$ definierten Größen differenziert, nicht die durch spätere Basiswechsel normalisierten Faktoren.

### 3.2 Quadrikenschluss

**[hergeleitet (Quelle: Gesamtfassung §4.3, Gegenlesung Zweikern §1)]** Für $0\ne y\in D$ ist die lineare Abbildung

$$\operatorname{Sym}^2 X\to F^r,\qquad xx'\longmapsto\mu_y\odot a(x)\odot a(x')\tag{QS}$$

injektiv. Zum Beweis sei $q_0$ eine homogene Quadrik mit $\mu_j q_0(a_j)=0$ für alle $j$. Dann gilt auch $(\partial\mu_j)q_0(a_j)=0$: Entweder $q_0(a_j)=0$ oder $\mu_j$ ist das Nullelement von $F$ und hat Ableitung null. Dies ist keine Differentiation der Quadrik. Schreibe $q_0=\sum_{i\le j}q_{ij}e_ie_j$ in einer Basis von $X$, und sei $Q_0$ die obere Dreiecksmatrix dieser Koeffizienten. Anwendung von $W$ und (R) liefert $(Q_0+Q_0^T)E^T=0$. Weil $E$ injektiv ist, besitzt $E^T$ eine Rechtsinverse. Somit $Q_0+Q_0^T=0$.

**[hergeleitet]** Bei Charakteristik ungleich 2 ist $q_0=0$. Bei Charakteristik 2 bleibt $q_0=\sum_i q_{ii}e_i^2$; diese Quadrik auf $X^*$ ist additiv und erfüllt $q_0(\lambda A)=\lambda^2 q_0(A)$. Die aktiven Formen $a_j$ mit $\mu_j\ne0$ spannen $X^*$, da $bE=\operatorname{diag}(\mu)a$ injektiv ist. Auf ihnen verschwindet $q_0$, also auf ganz $X^*$. Auswertung an den dualen Basisvektoren gibt $q_{ii}=0$. Damit gilt (QS) in jeder Charakteristik; es wird weder eine Quadratwurzel noch die Surjektivität von $E$ benötigt. Das Bild hat Dimension $\dim\operatorname{Sym}^2 X=10$.

### 3.3 Kopplung und Rückkehrspann

**[hergeleitet (Quelle: Gleichheitsfamilie §2, Fastgleichheit §2)]** Definiere $G_i:D\to U$ durch $G_i(y)=\pi(E_y x_i)$ und $U_*=\sum_i G_i(D)$. Aus $(S_y)$ und Kommutativität folgt

$$f_iG_j(y)=[\mu_y\odot a(x_i)\odot a(x_j)]=f_jG_i(y).\tag{C}$$

Weiter gilt $b(\sum_{y\in D}E_y(X))=\mathcal A\odot b(D)$. Die Summe enthält $D$, da $E_yx_0=y$, und ihr Bild in $U$ ist $U_*$. Deshalb

$$\dim U_*=\dim(\mathcal A\odot b(D))-s.\tag{Gdim}$$

Aus (C) modulo $I$ folgt stets $G_1(D)\subseteq M$. Sind zusätzlich die Bilder der beiden $\bar f_i$, $i=2,3$, disjunkt und ihre Kerne identisch, dann folgt aus $\bar f_2G_3=\bar f_3G_2$ auch $G_2(D),G_3(D)\subseteq M$.

### 3.4 Zweikernbarriere und Mehrkernschranke

**[hergeleitet (Quelle: Abstieg §3.1–3.2)]** Sind $y',y''\in D$ unabhängig, gilt

$$\dim(E_{y'}(X)\cap E_{y''}(X))\le1.\tag{I1}$$

Andernfalls existieren unabhängige Urbilder $a_1',a_2'\in X$ bzw. $a_1'',a_2''\in X$ zweier unabhängiger Schnittvektoren. Aus $(S_y)$ ergibt sich $\mu_{y'}\odot a(a_i')=\mu_{y''}\odot a(a_i'')$ für $i=1,2$. Multipliziere die erste Gleichung mit $a(a_2'')$, die zweite mit $a(a_1'')$ und subtrahiere. Nach (QS) gilt in der symmetrischen Algebra $\operatorname{Sym}X$ die formale Identität $a_1'a_2''-a_2'a_1''=0$. Da die unabhängigen linearen Polynome $a_1',a_2'$ teilerfremd sind, ergibt sich $a_i''=\lambda a_i'$ mit demselben $\lambda\ne0$ für beide Indizes. Damit $(\mu_{y'}-\lambda\mu_{y''})\odot a(a_1')=0$. Multiplikation mit $u$ und (SN) liefern $y'=\lambda y''$, Widerspruch.

**[hergeleitet]** Für einen zweidimensionalen Teilraum $D'\subseteq D$ mit Basis $y',y''$ gilt wegen $(S_y)$ und (I1)

$$\dim(\mathcal A\odot b(D'))=\dim(E_{y'}(X)+E_{y''}(X))\ge7.\tag{P7}$$

**[hergeleitet (Quelle: Mehrkern §2, Abstieg §3.3)]** Sei $s\ge2$. Wähle $s-2$ unabhängige Koordinatenzeilen einer Basismatrix von $b(D)$. Die zugehörige Projektion $\operatorname{pr}$ ist auf $b(D)$ surjektiv in $F^{s-2}$. Ihr Kern auf $D$ (über $b$) ist ein zweidimensionaler Teilraum $D'$. Da $1\in\mathcal A$, ist $\operatorname{pr}$ auch auf $V_D:=\mathcal A\odot b(D)$ surjektiv. Die Produkte $\mathcal A\odot b(D')$ verschwinden auf den gewählten Koordinaten, liegen also im Kern der Projektion auf $V_D$. Somit $7\le\dim V_D-(s-2)$ nach (P7), d.h.

$$\boxed{\dim(\mathcal A\odot b(D))\ge s+5.}\tag{P_s}$$

Da $V_D\subseteq\mathcal B$, folgt

$$s\ge2\ \Longrightarrow\ s\le m-5.\tag{K5}$$

Bei $s=m-5\ge2$ folgt aus (Gdim) $U_*=U$, $\dim U=5$ (Gspan). Bei $s=m-6\ge2$ folgt $\dim U=6$, $\dim U_*\ge5$ (G6). Die Verkürzung mit leerer Koordinatenmenge bei $s=2$ ist eingeschlossen.

### 3.5 H-Kern und quadratische Verkürzung

**[hergeleitet (Quelle: Gleichheitsfamilie §3; Fastgleichheit §2)]** Definiere $D_0=\bigcap_i\ker G_i=\{y\in D:E_y(X)\subseteq D\}$, $d=\dim D_0$. Für jedes $y\in D$ liegt nach (C)

$$\Gamma(y)=(G_3(y),-G_2(y),G_1(y))\in\ker\widetilde H.$$

Denn die Komponenten von $\widetilde H\Gamma$ sind $f_2G_3-f_3G_2$, $-f_1G_3+f_3G_1$, $f_1G_2-f_2G_1$. Die Abbildung $\Gamma$ hat Kern $D_0$. Folglich

$$s-d\le3\dim U-h.\tag{HK}$$

**[hergeleitet]** Falls $d>0$, setze $V_0=\mathcal A^2\odot b(D_0)$, wobei $\mathcal A^2=\mathcal A\odot\mathcal A$. Verkürze $b(D_0)$ auf $d-1$ unabhängig gewählten Koordinaten. Die Projektion auf $V_0$ ist wegen $b(D_0)\subseteq V_0$ surjektiv. Wähle $0\ne y\in D_0$, dessen $b(y)$ auf diesen Koordinaten verschwindet. Dann liegt $\mathcal A^2\odot b(y)$ im Projektionskern und hat nach (QS) Dimension zehn: Multiplikation mit der Einheit $u$ bildet diesen Raum auf den gewichteten Quadrikenraum ab. Folglich

$$\dim V_0\ge d-1+10=d+9.\tag{Qshort}$$

Wegen der Definition von $D_0$ gilt $\mathcal A\odot b(D_0)\subseteq b(D)$, also $V_0\subseteq\mathcal A\odot b(D)\subseteq\mathcal B$. Insbesondere $d>0\Rightarrow d+9\le m$. Wichtig: (Qshort) wird nur nach gesichertem $d>0$ verwendet.

### 3.6 Quadratischer Mindestbildrang bei s = 1

**[hergeleitet (Quelle: Kleine Kerne §2.1)]** Sei $s=1$, $0\ne y\in D$. Dann ist $D=F E_yx_0\subset E_y(X)$ und $U_*=\pi(E_y(X))$ hat Dimension drei. Der gewichtete Quadrikenraum $\mathfrak Q_y=\langle\mu_y\odot a(x)\odot a(x'):x,x'\in X\rangle$ hat nach (QS) Dimension zehn und liegt in $\ker W$ nach $(S_y)$. Die vier Basisprodukte mit Faktor $a(x_0)$ liegen in $J$; die sechs übrigen erzeugen nach (C) genau $\sum_{i=1}^3f_i(U_*)$ im Quotienten $Q$. Deshalb

$$\boxed{\dim\sum_i f_i(U_*)=10-\dim(\mathfrak Q_y\cap J)\ge10-m.}\tag{Qmin}$$

Es wird keine Gleichheit $\mathfrak Q_y+J=\ker W$ vorausgesetzt.

## 4. Matrixbüschel, Defekte und Stern-Invarianz

### 4.1 Blockform und gemischter Koeffizient

**[hergeleitet (Quelle: Gleichheitsfall-delta §3.2, Delta-zwei §§1–3)]** Wähle feste Komplemente $U=P\oplus N_U$, $Q=I\oplus Q'$. Identifiziere $I$ mittels $f_1|_P$ mit $P$, $\dim P=\rho$. Für $i=2,3$ gilt

$$f_1=\begin{pmatrix}1_P&0\\0&0\end{pmatrix},\qquad f_i=\begin{pmatrix}A_i&B_i\\ C_i&Z_i\end{pmatrix},$$

wobei $A_i:P\to P$, $B_i:N_U\to P$, $C_i:P\to Q'$, $Z_i:N_U\to Q'$. Für jede Linearkombination $g$ von $f_2,f_3$ (Blöcke entsprechend linear kombiniert) hat $f_1+\lambda g$ Rang höchstens $\rho$ für alle $\lambda\in F$. Da $F$ unendlich ist, verschwinden alle $(\rho+1)$-Minoren identisch. Der Block $1_P+\lambda A_g$ ist über $F(\lambda)$ invertierbar. Der Schurkomplementblock

$$\lambda Z_g-\lambda^2 C_g(1_P+\lambda A_g)^{-1}B_g$$

muss wegen der Rangschranke null sein. Formale Entwicklung bei null liefert

$$Z_g=0,\qquad C_g B_g=0,\qquad C_g A_g B_g=0.\tag{MP}$$

Für $g=f_2+f_3$ und mit den Einzelgleichungen ergibt sich

$$C_2B_3+C_3B_2=0.\tag{MPmix}$$

**[hergeleitet]** Bezeichne $T_i=\operatorname{im}B_i$, $R_i=\operatorname{im}C_i$, $b_i^{\rm rk}=\dim T_i$, $c_i^{\rm rk}=\dim R_i$, $T=T_2+T_3$, $K_C=\ker C_2\cap\ker C_3$. Aus $Z_i=0$ folgt, unter der Identifikation $I\simeq P$,

$$\delta=\dim T,\quad q=\dim(R_2+R_3),\quad M=N_U\oplus K_C,\quad t=\rho-\dim K_C\le\rho.$$

Aus $C_iB_i=0$ folgt $T_i\subseteq\ker C_i$. Die exakte Defektbilanz lautet

$$2\rho-\delta-q=\epsilon_2+\epsilon_3+e_T+e_R,\tag{Def}$$

mit $\epsilon_i=\rho-b_i^{\rm rk}-c_i^{\rm rk}\ge0$, $e_T=\dim(T_2\cap T_3)$, $e_R=\dim(R_2\cap R_3)$. Sie folgt aus den Dimensionsformeln für $T$ und $R_2+R_3$. Insbesondere

$$q\le2\rho-\delta,\qquad l\le3\rho-\delta.\tag{BS}$$

Zusammen mit (Zahl) ergibt sich $3\rho+2\delta-6\le l\le3\rho-\delta$, also $\delta\le2$.

### 4.2 Kopplungsabschätzung für Gleichheit und Fast-Gleichheit

**[hergeleitet (Quelle: Gleichheitsfall-delta §3.1; Fastgleichheit §3)]** In den beiden Fällen $s=m-5\ge2$ und $s=m-6\ge2$ setze $e=0$ bzw. $e=1$. Dann hat $U_*$ in $U$ Kodimension höchstens $e$. Setze $V=U/M$ (Dimension $t$). Die $\bar f_i$ für $i=2,3$ induzieren Abbildungen $c_i:V\to Q/I$; $g_i$ sei $G_i$ gefolgt von der Quotientenabbildung nach $V$. Aus (C) folgt $g_1=0$ und $c_3g_2=c_2g_3$. Das Bild von $U_*$ in $V$ hat Kodimension höchstens $e$, also $\dim(g_2(D)+g_3(D))\ge t-e$. Der Relationenraum

$$\mathcal R=\{(v_2,v_3)\in V^2:c_3v_2=c_2v_3\}$$

hat Dimension $2t-q$, denn die definierende Abbildung hat Bildspann der Dimension $q$. Die Paare $(g_2(y),g_3(y))$ liegen in $\mathcal R$. Die Summe der beiden Koordinatenprojektionen von $\mathcal R$ hat Dimension höchstens $2(2t-q)$. Damit $t-e\le2(2t-q)$, also $2q\le3t+e$. Wegen (1) und $(S_t)$ gilt $q\ge\rho+\delta+t-3$. Zusammen

$$2q\le3t+e,\qquad 2(\rho+\delta-3)-e\le t\le\rho.\tag{SS/SS6}$$

### 4.3 Gemeinsame Bildgerade und zulässiger Basiswechsel

**[hergeleitet (Quelle: Gleichheitsfall-delta §5, Fastgleichheit §6, Kleine Kerne §2.2–3.2)]** Wenn $\delta=1$ und $\dim N_U=2$, hat $T$ Dimension eins. Die Abbildung $(B_2,B_3):N_U\to T^2$ ist injektiv, da andernfalls ein gemeinsamer Kernvektor aller $f_i$ existierte, und ist folglich bijektiv. Damit

$$T_2=T_3=T,\qquad T\subseteq K_C,\qquad \operatorname{rk}C_i\le t\le\rho-1.\tag{Tline}$$

**[hergeleitet]** Haben beide $C_i$ Rang $\rho-1$, dann sind ihre Kerne gleich $T$ und (MP) liefert $A_i(T)\subseteq T$. Damit $M=N_U\oplus T$, $f_i(M)\subseteq f_1(T)$ für alle $i$ und $f_1^{-1}(f_1(T))=M$. Aus $G_1(D)\subseteq M$ und $f_1G_i=f_iG_1$ folgt $U_*\subseteq M$. In dieser Situation gilt also zugleich

$$\dim U_*\le3,\qquad \dim\sum_i f_i(U_*)\le1.\tag{Inv}$$

**[hergeleitet]** Wenn nur einer der beiden $C_i$ Rang $\rho-1$ hat, darf man zunächst die Indizes 2 und 3 vertauschen und dann $x_3$ durch $x_2+\lambda x_3$ für geeignetes $\lambda\ne0$ ersetzen. Ein bei $\lambda=0$ nichtverschwindender $(\rho-1)$-Minor von $C_2+\lambda C_3$ bleibt außerhalb endlich vieler Werte nichtnull. Da $T$ weiterhin im Kern liegt, haben danach beide Blöcke Rang $\rho-1$. Der Basiswechsel erhält $x_0,x_1,D,N_U,T,K_C,M,U_*$ und den Bildspann $\sum_i f_i(U_*)$; er transformiert $(B_2,B_3)$ durch einen Isomorphismus von $T^2$. (MP) und (C) gelten weiter, da sie für alle Linearkombinationen bzw. Basisrichtungen gelten. Bei Anwendung dieses Basiswechsels werden keine ursprünglichen Faktoren differenziert.

### 4.4 Stern-Invarianz

**[hergeleitet (Quelle: Kleine Kerne §4.2)] Lemma (SI).** Gelten $\ker C_2=\ker C_3=K_C$, $R_2\cap R_3=0$ und $h=2\rho+\delta+t$, so gilt $A_2(K_C),A_3(K_C)\subseteq K_C$.

**[hergeleitet] Beweis.** Die Gleichheit in $(S_t)$ erzwingt $S_H=\operatorname{im}\widetilde H\cap\ker\Pi$, denn beide Räume haben dann Dimension $2\rho+\delta$ und der erste liegt im zweiten. Für $p_0\in K_C\subseteq P$ liegt $\widetilde H(0,0,p_0)=(0,f_3p_0,-f_2p_0)$ darin. Also gibt es $v_1,v_2\in U$ mit

$$(f_2v_1+f_3v_2,-f_1v_1,-f_1v_2)=(0,f_3p_0,-f_2p_0).$$

Die letzten beiden Gleichungen bestimmen die $P$-Komponenten von $v_1,v_2$ als $-A_3p_0$ und $A_2p_0$. Die erste Gleichung modulo $I$ liefert, wegen $Z_i=0$,

$$-C_2A_3p_0+C_3A_2p_0=0.$$

Die Summanden liegen in den disjunkten Räumen $R_2,R_3$ und verschwinden einzeln. Damit liegen $A_2p_0$ und $A_3p_0$ in $K_C$. Dies beweist (SI). $\square$

## 5. Fallbaum: Ausschluss der großen Kerne und von δ = 2

### 5.1 Gleichheit s = m − 5, δ = 0

**[hergeleitet (Quelle: Gleichheitsfamilie §§2–4)]** Für $m=7,8,9$ und $s=m-5$ ist bei $\delta=0$ notwendig $\rho=5$. Bei $m=7$ widerspricht dies (Zahl). Für $m=8,9$ gilt $U_*=U$, $\dim U=5$. Aus (1),(S) folgt $15+l\le2h\le2l+6$, also $l\ge9$, $h\ge12$. (HK) gibt $d\ge s-3$.

**[hergeleitet]** Bei $m=9$ ist $s=4$, also $d\ge1$. (Qshort) erzwingt $m\ge d+9\ge s+6=m+1$, Widerspruch.

**[hergeleitet]** Bei $m=8$ ist $l=9$, $h=12$, da $l\le9$. Aus $(S_t)$ folgt $t\le2$, aus $q=l-\rho=4\le2t$ folgt $t=2$. Beide $\bar f_i$ ($i=2,3$) haben Rang zwei und disjunkte Bilder. Da der gestapelte Rang ebenfalls zwei ist, haben sie denselben Kern $M$ der Dimension $5-2=3$. Nach §3.3 liegen sämtliche $G_i(D)$ in $M$. Das widerspricht $U=U_*$, $\dim U=5>3$. Damit ist der Zweig ausgeschlossen.

### 5.2 Gleichheit s = m − 5, δ ≥ 1

**[hergeleitet (Quelle: Gleichheitsfall-delta §§3–5)]** Hier sei $m=7,8,9$. Wegen $\dim U=5$ und $N_U\ne0$ gilt $3\le\rho\le4$. (SS/SS6) mit $e=0$ lässt nur $(\rho,\delta)=(3,1)$ oder $(4,1)$: $2(\rho+\delta-3)\le\rho$ und $\delta\ge1$.

**[hergeleitet]** Bei $(4,1)$ folgt $t=4$ und dann $q=6$ aus $q\ge\rho+\delta+t-3$ und $2q\le3t$. Also $l=10$, $h=13$ aus $(S_t)$ und (1). Für $m=7,8$ widerspricht $l=10$ bereits $l\le m+1$. Für $m=9$ ist $s=4$, und (HK) gibt $d\ge s+13-15=s-2>0$. (Qshort) liefert $m\ge d+9\ge s+7=m+2$, Widerspruch.

**[hergeleitet]** Bei $(3,1)$ hat $N_U$ Dimension zwei. Nach (Tline) ist $t\le2$ und nach (SS/SS6) $t\ge2$. Daher $t=2$, $q=3$, $l=6$, $h=9$. Beide Quotientenabbildungen $c_i:V=U/M\to Q/I$ haben Rang zwei: Wäre eine vom Rang höchstens eins, müssten die Einzelränge eins und zwei sein und die Bilder disjunkt, da $q=3$. Die Kopplung $c_3g_2=c_2g_3$ würde dann eines der $g_i$ zum Nulloperator und das andere zu einer Abbildung in einen eindimensionalen Kern machen; dies widerspricht $V=g_2(D)+g_3(D)$ (Gspan). Somit haben beide $C_i$ Rang zwei, also $\rho-1$. (Inv) gibt $\dim U_*=\dim U=5\le3$, Widerspruch.

**[hergeleitet]** Zusammen mit §5.1 gilt für $m=7,8,9$: $s\ne m-5$.

### 5.3 Fast-Gleichheit s = m − 6

**[hergeleitet (Quelle: Fastgleichheit §§4–7)]** Hier ist $m=8$ oder $9$, $\dim U=6$, $\dim U_*\ge5$. Mit $e=1$ liefert (SS/SS6) $\rho+2\delta\le7$. Wegen $3\le\rho\le6$ und $6-\rho\le2\delta$ bleiben genau die Paare $(3,2),(4,1),(5,1),(6,0)$.

**[hergeleitet]** Für $(3,2)$ folgt $t=3$ und $q=5$ aus (SS/SS6) und $q\ge\rho+\delta+t-3$. Der Raum $N_U$ hat Dimension drei und $(B_2,B_3):N_U\to T^2$ ist injektiv, wobei $\dim T=2$. Daher sind beide $B_i$ nichtnull (sonst müsste der andere auf einem dreidimensionalen Raum injektiv mit Bild in $T$ sein). (MP) erzwingt $\operatorname{rk}C_i\le2$. Dann $q\le4<5$, Widerspruch.

**[hergeleitet]** Für $(4,1)$ hat $N_U$ Dimension zwei. (Tline) und (SS/SS6) ergeben $t=3$; die Schranken für $q$ erzwingen $q=5$. Mindestens ein $C_i$ muss Rang drei haben, da sonst $q\le4$. Der Basiswechsel aus §4.3 bringt beide auf Rang drei. (Inv) gibt $5\le\dim U_*\le3$, Widerspruch.

**[hergeleitet]** Für $(5,1)$ gilt $t\ge5$, also $h\ge16$ nach $(S_t)$. Für $(6,0)$ gilt ebenfalls $t\ge5$, also $h\ge17$. In beiden Fällen folgt $l\ge h-3\ge13$. Das widerspricht $l\le m+1$ für die beiden hier betrachteten Werte von $m$. Die in der Vorarbeit folgende Anwendung von (HK) und (Qshort) auf größere $m$ ist für den vorliegenden Satz nicht erforderlich und wird nicht verwendet.

**[hergeleitet]** Also gilt für $m=8,9$: $s\ne m-6$. Zusammen mit (K5) und §5.2 verbleibt nur $s\le1$ oder $2\le s\le m-7$.

### 5.4 Ausschluss von δ = 2

**[hergeleitet (Quelle: Delta-zwei §3)]** Nach (BS) ist $\delta\le2$. Angenommen $\delta=2$. Die beiden Schranken für $l$ in §4.1 fallen zusammen: $l=3\rho-2$, $q=2\rho-2$, $h=3\rho+1$ nach (1),(S). Die Defektbilanz (Def) hat linke Seite null, also verschwinden alle vier nichtnegativen Summanden. Insbesondere

$$\ker C_i=T_i,\quad T_2\cap T_3=0,\quad R_2\cap R_3=0.$$

(MPmix) ergibt $C_2B_3=-C_3B_2$. Beide Seiten liegen in disjunkten Zielräumen und verschwinden einzeln. Somit $T_3\subseteq\ker C_2=T_2$ und $T_2\subseteq\ker C_3=T_3$. Weil $T_2\cap T_3=0$, sind beide null. Dies widerspricht $\dim(T_2+T_3)=2$. Also

$$\boxed{\delta\le1.}\tag{D1}$$

Dieser Schritt verlangt keine positive Kerndimension.

## 6. Fallbilanz für m = 6, 7, 8, 9

**[hergeleitet (Quelle: Lesenotiz Delta-zwei, Kettenschluss 8/9; Lesenotiz Kleine Kerne, Kettenschluss 6/7)]** Nach (D1) genügen die Zweige $\delta=0,1$. Die vollständige notwendige Zahlenbilanz verwendet (Zahl), (K5), §§5.1–5.3 und

$$3\rho+2\delta-6\le l\le\min(3\rho-\delta,m+1),\qquad
\left\lceil(3\rho+l+2\delta)/2\right\rceil\le h\le l+3.$$

**[hergeleitet]** Für $m=6$ schließt (K5) alle $s\ge2$ aus. Bei $\delta=0$ ist $\rho\le4$ und $s=6-\rho\ge2$, unmöglich. Bei $\delta=1$ folgt $\rho\le3$; wegen $\rho\ge3$ gilt $\rho=3$. Dann $1\le s\le3$, also $s=1$. Die Rangintervalle geben $5\le l\le7$ und $\lceil(11+l)/2\rceil\le h\le l+3$. Dies lässt genau vier Profile $(\rho,l,h,\delta)$ zu: $(3,5,8,1)$, $(3,6,9,1)$, $(3,7,9,1)$ und $(3,7,10,1)$.

**[hergeleitet]** Für $m=7$ ist nach (K5) und §5.2 $s\ge2$ unmöglich. Bei $\delta=0$ ergibt $3\rho\le14$ die Schranke $\rho\le4$, also $s\ge3$, unmöglich. Bei $\delta=1$ ergibt $3\rho+2\le14$ die Schranke $\rho\le4$. Für $\rho=3$ wäre $s\ge2$; somit $\rho=4$, $1\le s\le3$, also $s=1$. Die Rangintervalle ergeben $l=8$, $h=11$. Es bleibt genau $(4,8,11,1)$.

**[hergeleitet]** Für $m=8$ gilt nach §5.3 $s\le1$. Bei $\delta=0$ folgt aus $3\rho\le15$ die Schranke $\rho\le5$ und damit $s\ge3$. Bei $\delta=1$ folgt $\rho\le4$ und $s\ge8-4-2=2$. Beide widersprechen $s\le1$.

**[hergeleitet]** Für $m=9$ gilt nach §5.3 $s\le2$. Bei $\delta=0$ folgt aus $3\rho\le16$ die Schranke $\rho\le5$ und $s\ge4$. Bei $\delta=1$ folgt $\rho\le4$ und $s\ge9-4-2=3$. Beide widersprechen $s\le2$.

**[hergeleitet]** Die Fallbilanz (vor dem letzten Ausschluss) ist damit:

| $m$ | $\delta=0$ | $\delta=1$ | Rest |
|---:|---|---|---|
| 6 | $s\ge2$ unmöglich | $\rho=3,s=1$ | vier Profile |
| 7 | $s\ge3$ unmöglich | $\rho=4,s=1$ | ein Profil |
| 8 | $s\ge3$ unmöglich | $s\ge2$ unmöglich | keiner |
| 9 | $s\ge4$ unmöglich | $s\ge3$ unmöglich | keiner |

Die Zweige $\delta\ge2$ sind bereits ausgeschlossen. Die Tabelle beansprucht keine Realisierbarkeit eines der fünf verbliebenen Zahlenprofile.

### 6.1 Vier kleine-Kern-Profile bei m = 6

**[hergeleitet (Quelle: Kleine Kerne §§2–3)]** Für alle fünf Restprofile bei $m=6,7$ gilt $s=1$, $\delta=1$, $\dim N_U=m-1-\rho=2$. Somit gilt (Tline) und (Qmin); letztere verlangt für $m=6$ mindestens vier, für $m=7$ mindestens drei Bilddimensionen.

**[hergeleitet]** Profil $(3,5,8,1)$: $q=2$, $2\le2t$ und $h=8\ge7+t$, also $t=1$. Beide $C_i$ haben Rang eins, disjunkte Bilder und denselben Kern $K_C$ der Dimension zwei. Folglich liegen nach §3.3 sämtliche $G_i(D)$ in $M$. Auf $M$ landen alle $f_i$ in $I$ (untere Blöcke null). Daher $\dim\sum_i f_i(U_*)\le\rho=3<4$, Widerspruch zu (Qmin).

**[hergeleitet]** Profile $(3,6,9,1)$, $(3,7,9,1)$, $(3,7,10,1)$: $q\in\{3,4\}$. Wegen (Tline) haben beide $C_i$ Rang höchstens zwei und mindestens eines Rang zwei. Der Basiswechsel aus §4.3 bringt beide auf Rang zwei, also $\rho-1$. (Inv) liefert $\dim\sum_i f_i(U_*)\le1<4$, Widerspruch zu (Qmin). Damit bleiben bei $m=6$ keine Profile.

### 6.2 Das kleine-Kern-Profil bei m = 7

**[hergeleitet (Quelle: Kleine Kerne §4)]** Profil $(4,8,11,1)$: $q=4$, aus $q\le2t$ und $(S_t)$ folgt $t=2$. Beide $C_i$ haben Rang zwei, disjunkte Bilder und identische Kerne $K_C$ der Dimension zwei. Nach §3.3 gilt $U_*\subseteq M$. Da $h=11=2\rho+\delta+t$, gilt (SI), also $A_i(K_C)\subseteq K_C$. Wegen (Tline) gilt zudem $B_i(N_U)=T\subseteq K_C$. Aus der Blockform folgt $f_i(M)\subseteq f_1(K_C)$ für alle $i$. Damit $\dim\sum_i f_i(U_*)\le2<3$, Widerspruch zu (Qmin). Auch bei $m=7$ verbleibt kein Profil.

**[hergeleitet]** Damit ist die hypothetische Länge $6m+1$ für alle vier Werte von $m$ ausgeschlossen. Yangs Satz 2 und die Ganzzahligkeit des Tensorrangs liefern die behauptete Untergrenze. Konkret:

$$R_K(\langle4,2,6\rangle)\ge38,\quad R_K(\langle4,2,7\rangle)\ge44,$$
$$R_K(\langle4,2,8\rangle)\ge50,\quad R_K(\langle4,2,9\rangle)\ge56.\qquad\square$$

## 7. Charakteristik 2 und endliche Körper

**[hergeleitet (Quelle: Gegenlesungen Zweikern, Gleichheitsfamilie, Gleichheitsfall-delta, Fastgleichheit, Delta-zwei, Kleine Kerne)]** Die ursprüngliche Zerlegung wird nur zur Herleitung eines Widerspruchs nach $F=K(z)$ erweitert; es wird keine Rückübertragung eines Verfahrens von $F$ nach $K$ benötigt. Die generischen Wahlen und die polynomialen Büschelargumente sind dadurch auch über endlichen Grundkörpern zulässig. Die Derivation $d/dz$ existiert in jeder Charakteristik. Der Beweis von (QS) behandelt die Diagonalkoeffizienten in Charakteristik 2 ausdrücklich über die aktiven Linearformen, nicht durch Division durch 2. Die Augmentation ist alternierend mit Nulldiagonale. Alle Vorzeichenidentitäten in (C), (HK), (MPmix) und (SI) bleiben in Charakteristik 2 gültig; insbesondere erzwingt Disjunktheit zweier Bildräume das separate Verschwinden auch dort. In der Faktorisierung von (I1) wird nur die faktoriellen Integrität des Polynomrings verwendet. Sämtliche Halbierungen und Abrundungen in (S) und der Fallbilanz sind Ungleichungen über ganzzahligen Dimensionen, keine Operationen im Körper $K$.

## 8. Befunde beim Zusammenfügen

**[hergeleitet]** Es wurde keine nicht schließbare mathematische Lücke in der für $m=6,7,8,9$ benötigten Kette gefunden. Insbesondere werden die Bedingungen für die Anwendung von (Qshort) ($d>0$), (Qmin) ($s=1$), der Bildgeraden-Isomorphie ($\dim N_U=2,\delta=1$) und (SI) (Gleichheit in $(S_t)$, nicht bloß (S)) jeweils vor deren Verwendung nachgewiesen. Die Fallbilanz behandelt auch den möglichen Nullkern; er entfällt dort aufgrund der unteren Schranke für $s$, nicht durch unbedingte Anwendung von (K5).

**[hergeleitet]** Die scheinbare Abweichung zwischen dem ersten Gegenlesungsbericht #1167 (Rangbudget (1),(S) noch nicht geprüft) und späteren Berichten ist keine mathematische Lücke: #1171 prüft die Normalisierung, $\dim Q=m+1$ und das Rangbudget für allgemeine rechte Dimension und leitet (1) zusätzlich aus (Br) her. Das Fundament (QS) wird in #1167 unabhängig von $m$ geprüft. #1177 prüft (P_s) und den Kettenschluss für 8/9; #1179 prüft (Qmin), (SI) und den Kettenschluss für 6/7. Die früher in den Lesenotizen als ungeprüft markierten Rechnungen bleiben nicht als ungeprüfte Eingänge stehen, sondern werden durch diese späteren Gegenlesungen belegt.

**[hergeleitet]** Notationsbereinigung: Der Buchstabe $U$ bezeichnet durchgehend $Y/D$, nicht $b(D)$ wie im Mehrkernbericht. Der Buchstabe $P$ bezeichnet ausschließlich das Komplement zu $N_U$, nicht den gesamten Produktspann aus der alten Gesamtfassung. Die Ausgabematrizen heißen $O_j$, um sie von den Büschelblöcken $C_i$ zu unterscheiden. Die Ränge der $B_i,C_i$ heißen $b_i^{\rm rk},c_i^{\rm rk}$, um sie nicht mit Koordinatenformen oder Quotientenabbildungen zu verwechseln. Diese Änderungen sind rein notational.

**[offen]** Die Gegenlesung der kleinen Kerne ist unter dem fixierten Commit `d81a553602e79e337d34a9f20d846c3851f364ce` nicht abrufbar (404); sie wurde entsprechend der Aufgabenstellung als vollständiger Dateipatch aus PR #1179 gelesen. Dessen Bericht nennt als eigenen Lesestand `812e67dc8389bf00db2baaf5bc69b83a1ddfa413`. Alle fünf anderen Gegenlesungsdateien sind am fixierten Commit vorhanden. Eine zweite, von Neon unabhängige Gesamtgegenlesung dieser Fassung fehlt; keine Formalisierung und keine Statusänderung.

## 9. Quellen und Abweichungsliste

**[übernommen (Quelle: Repo, fixierter Lesestand)]** Alle nachstehend genannten Repo-Dateien wurden am 14.12.2026 unter `d81a553602e79e337d34a9f20d846c3851f364ce` lesend abgerufen, sofern nicht ausdrücklich PR #1179 angegeben. Basislink für die relativen Pfade: https://github.com/Justus42/matmul-rank-n2m/blob/d81a553602e79e337d34a9f20d846c3851f364ce/

**[übernommen (Quelle: Jason Yang)]** *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, arXiv:2609.14393v3 vom 12.10.2026, https://arxiv.org/html/2609.14393v3, Abruf 14.12.2026. Satz 2, starke Normalisierung (§3, Lemma 6), Gleichung (1), Lemma 14. Verwendet werden als externe Beweiseingänge Satz 2 und Gleichung (1); die starke Normalisierung und $\rho\ge3$ werden in §2 in der schon gegengelesenen Fassung nachvollzogen. Die Originalarbeit wird nicht als Quelle der neuen Ausschlüsse ausgegeben.

**[übernommen (Quelle: Tabelle der Glieder und Einzelberichte)]** Quellzuordnung (Dateipfade relativ zum fixierten Commit):

| Beweisschritt | Einzelbericht und Abschnitt | Gegenlesung |
|---|---|---|
| §2–3.2: Normalform, SN, R, QS, Yang-Budget | `erkundung/chatgpt-425-geschlossene-beweisfassung.md` §§2–4; `erkundung/n2n/chatgpt-n4-abstieg.md` §1 | #1167, #1171 |
| §3.4: I1, P7, K5 | `erkundung/n2n/chatgpt-n4-abstieg.md` §3 | #1167 |
| §3.4: Mehrkernschranke | `erkundung/n2n/chatgpt-n4-mehrkern.md` §§1–2 | #1177 |
| §3.3, §3.5, §5.1: Kopplung, HK, Qshort, Gleichheit bei δ=0 | `erkundung/n2n/chatgpt-n4-gleichheitsfamilie.md` §§1–4 | #1171 |
| §2.2, §4.1–4.3, §5.2 | `erkundung/n2n/chatgpt-n4-gleichheitsfall-delta.md` §§2–5 | #1173 |
| §4.2–4.3, §5.3: Fast-Gleichheit | `erkundung/n2n/chatgpt-n4-fastgleichheit.md` §§2–7 | #1175 |
| §4.1, §5.4: BS, Defektbilanz, MPmix und δ=2 | `erkundung/n2n/begleitchat-lesenotiz-n4-fastgleichheit.md`, „Büschelschranke für δ“; `erkundung/n2n/chatgpt-n4-delta-zwei.md` §§1–3 | #1175, #1177 |
| §6: Bilanz 8/9 | `erkundung/n2n/begleitchat-lesenotiz-n4-delta-zwei.md`, „Kettenschluss für m = 8 und m = 9“ | #1177 |
| §3.6, §4.4, §§6.1–6.2: Qmin, SI, fünf Restprofile | `erkundung/n2n/chatgpt-n4-kleine-kerne.md` §§1–4 | #1179 |
| §6: Bilanz 6/7 | `erkundung/n2n/begleitchat-lesenotiz-n4-kleine-kerne.md`, „Kettenschluss für m = 6 und m = 7“ | #1179 |

**[übernommen (Quelle: Gegenlesungsdateien)]** Die folgenden Gegenlesungen wurden im Wortlaut herangezogen. Alle Urteile lauten „trägt“ relativ zu den jeweils ausdrücklich genannten Eingängen.

| PR | Datei unter `erkundung/n2n/` | Blob am fixierten Commit bzw. abweichender Zugriff |
|---|---|---|
| #1167 | `antigravity-gegenlesung-zweikern.md` | `642048a0b91bd1f9445e6949ca6311f51790af06` |
| #1171 | `antigravity-gegenlesung-gleichheitsfamilie.md` | `d86d842f1661dafbcc24885a14cefe9b821933a9` |
| #1173 | `antigravity-gegenlesung-gleichheitsfall-delta.md` | `23324efcde82223b8862f19411c7cf7a2de4f9c4` |
| #1175 | `antigravity-gegenlesung-fastgleichheit.md` | `d432086c118954545b123437465090b67272f1dd` |
| #1177 | `antigravity-gegenlesung-delta-zwei.md` | `14c5bfcc5f3a49e86f09f6d45f7abbda83236b90` |
| #1179 | `antigravity-gegenlesung-kleine-kerne.md` | [PR #1179, Files changed](https://github.com/Justus42/matmul-rank-n2m/pull/1179/files), vollständiger Patch (+77 Zeilen), nicht am fixierten Commit vorhanden |

**[übernommen (Quelle: Begleitchat)]** `erkundung/n2n/begleitchat-lesenotiz-n4-literaturwache.md`, Tabelle der Glieder, Blob `4c6fe8c2fd70561270be6f978812e0e1dccb14c8`: Arbeitsauftrag, Zuordnung der Berichte und Gegenlesungen. Die dortigen Literaturintervalle und Obergrenzen sind für den Beweis nicht nötig.

### Liste der inhaltlichen Abweichungen von den Einzelberichten

**[hergeleitet]** Keine neue mathematische Ausschlussmethode, keine unmarkierte Reparatur. Folgende redaktionellen Entscheidungen ändern die Darstellung oder beschränken den Umfang, nicht die verwendeten Beweisschritte:

1. Die Normalform aus der Gesamtfassung wird wie in Abstieg §1 und #1167/#1171 auf die rechte Dimension $m$ geschrieben; die spezielle Länge 31, die alte Profilzählung und sämtliche alten Ausschlüsse werden nicht übernommen. Die exakten Eingänge aus Yang sind in §1–2 benannt.
2. Die in den Vorarbeiten getrennten Fassungen des H-Kern-Lemmas werden als $s-d\le3\dim U-h$ geschrieben und nur mit $\dim U=5,6$ verwendet. Ebenso wird die bereits in Fastgleichheit §2 benutzte Inklusion $\mathcal A^2\odot b(D_0)\subseteq\mathcal B$ ohne Gleichheitsvoraussetzung formuliert. Keine zusätzliche Anwendung auf andere Kerngrößen.
3. Die beiden schon bewiesenen Quotientenkopplungen $2q\le3t$ und $2q\le3t+1$ werden gemeinsam für $e\in\{0,1\}$ bewiesen. Die gemeinsamen Bildgeraden-, Basiswechsel- und Invarianzargumente der drei Berichte werden einmal in §4.3 dargestellt und dann mit ihren jeweiligen Voraussetzungen aufgerufen. Bei der Gleichheitsfamilie $(3,1)$ bleibt die ursprüngliche Herleitung beider Einzelränge erhalten.
4. (K5) wird über (P_s) abgeleitet, statt dieselbe Koordinatenverkürzung noch einmal im Oberraum $\mathcal B$ zu wiederholen. Die Zweikernbarriere selbst wird vollständig bewiesen.
5. Die in Fastgleichheit §7 und Gleichheitsfall-delta §4 enthaltenen Argumente für größere $m$ werden nicht ausgeführt. Innerhalb des verlangten Wertebereichs sind die betreffenden Profile entweder schon durch $l\le m+1$ ausgeschlossen oder (bei $m=9$ in §5.2) durch die bereits belegte innere-Kern-Abschätzung.
6. Die Aussage (Qmin) wird wie im Bericht Kleine Kerne und seiner Gegenlesung nur bei $s=1$ benutzt. (SI) wird mit allen ursprünglichen Hypothesen formuliert. Es wird kein stärkerer allgemeiner Satz beansprucht.
7. Der Fallbaum wird vor der finalen Zahlenbilanz angeordnet; die beiden gegengelesenen Kettenschlüsse werden darin vereinigt. Die ursprünglich gesondert behandelten $\delta=2$-Fälle der Fast-Gleichheit bleiben im Text erhalten, obwohl der folgende allgemeine Ausschluss sie ebenfalls erledigt.

**[offen]** Eine neue Gegenlesung dieser Zusammenschau als Ganzes bleibt erforderlich. Keine Kontaktaufnahme, keine Einreichung, kein Lean, keine Arbeit an anderen Formaten und keine Repo-Änderung.
