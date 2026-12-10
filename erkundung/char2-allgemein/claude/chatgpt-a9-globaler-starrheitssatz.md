Außerhalb der Stufen, ungeprüft, kein Status.

# A₉ in Charakteristik 2: globaler Starrheitssatz über die Singularität von T

**hergeleitet (Prosa)** — Im bisherigen A₉-Frobeniusrahmen mit u_Ω=7 und D=Fk führt eine globale Rangrechnung zu einem singulären Block von T. Ein singulärer Block muss auf mindestens zwei nichtdefekten Ausnahmegeraden liegen. Da höchstens zwei solche Geraden möglich sind, ist der singuläre Block eindeutig ihr Schnittpunkt. Eine zweite globale Rangrechnung erzwingt ρ=3. Der verbliebene Doppel-Ausnahme-Fall schließt mit einer verkürzten Fassung von DA1–DA6: Der neue singuläre Block ersetzt insbesondere den bisherigen gemeinsamen Spektralwertschritt DA3. Damit erhalte ich einen **konditionalen Gesamtausschluss des u_Ω=7-Rahmens**, ohne die bisherigen ρ≤2-Mischrelationsketten oder die Falltabellen für e=0,1. Die Herleitung benötigt unabhängige Gegenlesung; kein Statuswechsel, kein Lean-Nachweis.

## 0. Lesestand, Rahmen und Reichweite

Repo `Justus42/matmul-rank-n2m`, `main`, Commit [`3488bd5157dfa960d5947bb27e662f573c1dccce`](https://github.com/Justus42/matmul-rank-n2m/commit/3488bd5157dfa960d5947bb27e662f573c1dccce). Gezielte Lesebasis (relativ zu `erkundung/char2-allgemein/`): `chatgpt-a-familie-9-11.md` §§1.3, 2–3; `chatgpt-a9-uomega7-defektgerade.md` §§2–4 und (C21); `claude/chatgpt-a9-lean-bruecke.md`, `claude/chatgpt-a9-uomega-budget.md`, `claude/chatgpt-a9-wegdatei-rho3-v2.md`, `claude/chatgpt-a9-restliste-kern.md`, `claude/chatgpt-a9-zwei-ausnahmen.md`, ergänzend `claude/chatgpt-a9-mischrelation.md`, `claude/chatgpt-gegenlesung-fable-a9.md`, `claude/chatgpt-a9-f12-pol.md`, `claude/chatgpt-a9-korang-drei.md`, `claude/chatgpt-a9-korang-vier.md`, `claude/chatgpt-a9-schlupftraeger.md`. Keine neue numerische Suche, keine Lean-Ausführung, keine Repo-Änderung. Im Unterschied zu den früheren eng begrenzten Aufträgen ist dies ein selbst gewählter globaler Forschungsangriff. Frühere Gesprächsinformationen waren eingeblendet. Kein Anspruch auf Priorität gegenüber sämtlichen übrigen Repo-Dateien.

**übernommen (Quelle)** — Sei F ein Körper der Charakteristik 2, A=F³ der Punktraum und B₀=F³ der letzte Faktor (die Paarung der Koordinaten von B₀ mit den Frobeniusquadraten von A ist fest gewählt). Sei W=A⊗B₀, E=A⊗A⊗B₀, Γ²A der in den ersten beiden Faktoren symmetrische Tensorraum, und

$$V=\ker(\mathrm{tr}:\Gamma^2 A\otimes B_0\to F),\qquad \mathrm{tr}(u)=\sum_i u_{ii,i},\qquad \dim V=17.$$

Es gelten:

- Direkte Zerlegung $V=\bigoplus_P X_P$, $X_P=P^2\otimes G_P$, $P^2=P\otimes P$, $P_0=1$, $0<\dim G_P\le2$, $G_P\subseteq(P^{[2]})^\perp$. Die Y-Zeilen liegen in diesen Blöcken und spannen V.
- $T,N$ erhalten jeden Block. Die Begleitmatrix $\left(\begin{smallmatrix}0&I\\N_P&T_P\end{smallmatrix}\right)$ auf $X_P^2$ besitzt eine Eigenbasis.
- Zehn Ω-Rahmen $(a_L,b_L)$ mit unabhängigen Vektoren, Normalen $n_L=a_L\times b_L$ und $\nu_L=n_L^{[2]}$; die zehn Normalen sind kubisch unisolvent, $\lambda_L\ne0$. Skalare und Vektoren:

$$q_L=\lambda_L a_L\otimes\nu_L,\quad p_L=\lambda_L b_L\otimes\nu_L,\quad z_L=a_L\otimes q_L,$$
$$l_L=Tz_L=b_L\otimes q_L+a_L\otimes p_L,\qquad Nz_L=b_L\otimes p_L.$$

Damit $h_L(x)=M(x)z_L=\lambda_L(xa_L+b_L)^2\otimes\nu_L$, $M(x)=x^2 I+xT+N$.
- $U'=\langle(q_L,p_L)\rangle$ hat Dimension 7. $\pi_f$ ist die Kontraktion des ersten Faktors mit f, insbesondere $\pi_0$ mit dem 0-ten Koordinatenfunktional. $A_f$ multipliziert den P-Block mit f(P), daher $\pi_f=\pi_0 A_f$. $V_\infty=\ker\pi_0$ hat Dimension 8 und $D=\ker(\pi_0,\pi_0T,\pi_0N)=Fk$, $k\ne0$. $K=\operatorname{supp}k$.
- Auf allen 44 Stellen: $z_s=a_s^2\otimes h_s$, in der gewählten H-Basis. Der Raum S=HP₂ hat Dimension 17, HP₃ hat Dimension 27; die reine Vektorquadrik $R_0(X)=(X_0^2,X_1^2,X_2^2)$ ist eine Auswertungsrelation. Die Y-a-Punkte sind die tatsächlichen P. Auf Ω sind $a_L$ die Leitpunkte der Rahmen.

Die angegebenen Eingänge stammen aus der Brücke, AF und UB. Insbesondere wird nicht vorausgesetzt, dass die gesamte Prosakette schon in Lean formuliert ist. Die letzte Auswertungsbedingung ist UB §1.1 bzw. AF (6) im reinen Frobeniusfall.

**hergeleitet (Prosa)** — Für jede Ω-Gerade gilt $A_{n_L}z_L=s_Lk$: Die Kontraktionen von $z_L,Tz_L,Nz_L$ mit $n_L$ im ersten Faktor sind null, weil die ersten beiden Faktoren in $\ker n_L$ liegen; $A_{n_L}$ kommutiert mit T,N. Also $A_{n_L}z_L\in D$. Ist $s_L\ne0$, heißt L defekt (H); dann meidet L jeden Punkt aus K. Ferner $A_{n_L}h_L(x)=s_L M(x)k$. An jedem Block außerhalb L gilt

$$ (z_L)_P=\frac{s_L}{n_L(P)}k_P,\qquad (Nz_L)_P=\frac{s_L}{n_L(P)}N_Pk_P.\tag{G0}$$

Für $s_L=0$ heißt L nichtdefekt. DQ (C8)–(C10) liefern die regulär/außergewöhnlich-Dichotomie: $U_L=\Gamma^2(\ker n_L)\otimes F\nu_L$ hat Dimension 3 und liegt in $X_L=\bigoplus_{P\in L}X_P$. Eine Markierung ist ein P mit $P^2\otimes\nu_L\in X_P$. Ist $m_L$ deren Zahl und $j_L$ die Zahl der P auf L mit nichtverschwindendem Bild modulo $F\nu_L$ im letzten Faktor, so gilt $\dim X_L=m_L+j_L$ und $\dim(U_L\cap X_L)=\dim X_L-\min(5,j_L)$. Zur Erklärung: Auf L in binären Koordinaten (r,s) ist die letzte Quotientenrichtung proportional zu $(s^2,r^2)$, die symmetrischen Quadrate haben Koordinaten $(r^2,rs,s^2)$. Ihre Produkte ergeben die fünf binären Quartikmonome, mit einem festen doppelten Eintrag. Der Auswertungsrang an j verschiedenen Punkten ist $\min(5,j)$. Also entweder $j_L\le5$ und $m_L=3$ (nichtdefekt regulär, Λ), oder $j_L>5$ und $\dim X_L=8$ (nichtdefekte Ausnahme E). Im Folgenden zählt e **nur nichtdefekte** Ausnahmegeraden, auch bevor ρ bestimmt ist. Defekte Geraden beliebiger Untertypen werden gemeinsam behandelt.

## 1. Globale Rangrechnung: T muss singulär sein

**hergeleitet (Prosa)** — Setze $\mathcal A\subset V$ als den Raum symmetrischer Tensoren ohne diagonale Einträge in den ersten beiden Faktoren. Er hat Dimension 9 und ist koordinateninvariant (die gemischten Tensoren $a\otimes b+b\otimes a$ haben in Char 2 auch nach Basiswechsel keine Diagonale). Die neun Koordinaten von $l_L$ in $\mathcal A$ sind bis auf eine feste Reihenfolge $\lambda_L n_{L,i}n_{L,j}^2$. Diese neun Monome sind verschieden und Teil der zehn ternären Kubikmonome. Kubische Unisolvenz ergibt

$$\operatorname{span}_{L\in\Omega}l_L=\mathcal A.\tag{G1}$$

Im Quotienten $E/V$ (Dimension 10) können als Koordinaten die neun antisymmetrischen Differenzen in den ersten beiden Faktoren und die eine Diagonalkontraktion benutzt werden. Für $b_L\otimes q_L$ sind die neun ersten Koordinaten wiederum $\lambda_L n_{L,i}n_{L,j}^2$; die zehnte ist $\lambda_L\sum_i a_{L,i}b_{L,i}n_{L,i}^2=\lambda_L n_{L,0}n_{L,1}n_{L,2}$ (Expansion von $a_L\times b_L$ in Char 2). Daher bilden die zehn $[b_L\otimes q_L]$ eine Basis von $E/V$. Dasselbe gilt für $[a_L\otimes p_L]$, da ihre Summe $l_L$ in V liegt.

Schreibe $Q=\operatorname{span}\{q_L\}\subset W$. Wegen $\dim U'=7$ ist $\dim Q\le7$. Der Raum $A\otimes Q$ bildet surjektiv auf $E/V$ ab, da er alle $b_L\otimes q_L$ enthält. Also

$$\dim((A\otimes Q)\cap V)=3\dim Q-10.$$

Er enthält alle $z_L$, deren Spann wegen (G1) und $Tz_L=l_L$ Dimension mindestens 9 hat. Folglich $3\dim Q-10\ge9$, also $\dim Q=7$. Die Projektion $U'\to Q$ ist ein Isomorphismus, und $U'$ ist der Graph einer linearen Abbildung $J:Q\to W$ mit $Jq_L=p_L$.

Jede Relation $\sum_L c_Lz_L=0$ würde nach Anwendung von $I_A\otimes J$ auch $\sum_L c_L a_L\otimes p_L=0$ liefern, was wegen der Quotientenbasis alle $c_L=0$ erzwingt. Somit

$$\boxed{\dim Q=7,\qquad Z:=\langle z_L\rangle\ \text{hat Dimension }10,\qquad T Z=\mathcal A,\ \dim\mathcal A=9.}\tag{G2}$$

Insbesondere hat T einen nichtnulligen Kern. Der Kern des Abbildes $c\mapsto\sum c_L l_L$ ist eindimensional; für einen nichtnulligen Koeffizientenvektor daraus gilt $z(c):=\sum c_Lz_L\ne0$ und $Tz(c)=0$.

## 2. Die singulären Blöcke liegen auf mindestens zwei nichtdefekten Ausnahmegeraden

### G3 — Lokale Singularität und Markierungen

**hergeleitet (Prosa)** — Auf jedem Block der Dimension 1 ist $T_P\ne0$: Andernfalls hat die skalare Begleitmatrix über dem algebraischen Abschluss nur einen doppelten Eigenwert und ist wegen des Offdiagonaleintrags 1 nicht skalar, also nicht diagonalisierbar. Ein singulärer Block muss daher Dimension 2 haben. Hätten $T_P,N_P$ eine gemeinsame invariante Gerade (auch nach Körpererweiterung), so wären die Einschränkung der Begleitmatrix auf deren direkte Doppelsumme und der entsprechende Quotient diagonalisierbar. Die jeweiligen skalaren T-Koeffizienten sind deshalb nichtnullig; damit wäre $T_P$ invertierbar. Also besitzt ein singulärer Zweierblock keine gemeinsame invariante Gerade von $T_P,N_P$. Insbesondere ist $\operatorname{rk}T_P=1$ (bei $T_P=0$ hätte $N_P$ über dem algebraischen Abschluss eine invariante Gerade).

An einer nichtdefekten regulären Geraden Λ bilden die drei markierten Quadrate mit der festen letzten Richtung $\nu_L$ eine Basis von $U_L$. Für jede Markierung liegt die Projektion des gesamten Pfades $h_L(x)$ in der zugehörigen eindimensionalen Richtung. Diese Richtung wird im Pfad nicht identisch null: Die drei Pfadkoeffizienten spannen $U_L$. Damit ist auch die projizierte Leitstelle $z_{L,P}\ne0$, denn T,N sind blocktreu. Also erhalten $T_P,N_P$ die markierte Linie. Ein Zweierblock auf Λ trägt automatisch die Richtung $\nu_L$ und wäre markiert. Folglich **liegt ein singulärer Block auf keiner nichtdefekten regulären Geraden**.

### G4 — Jeder singuläre Block liegt in K

**hergeleitet (Prosa)** — Sei P singulär. Wähle $d\in X_P^*$ nichtnullig mit $dT_P=0$ und setze es auf allen anderen Blöcken null fort. Dann $dT=0$, und nach (G1) annihiliert d den ganzen Raum $\mathcal A$. Daher hängt d nur von den diagonalen Tensorkomponenten ab. Es gibt eine Matrix $(c_{ij})$ mit $d(u)=\sum_{i,j}c_{ij}u_{ii,j}$ für $u\in V$. Über dem algebraischen Abschluss sei C die Matrix der koordinatenweisen Quadratwurzeln von $(c_{ij})$. Für alle Ω gilt

$$d(z_L)=\lambda_L(a_L^{\top}C n_L)^2,\qquad d(Nz_L)=\lambda_L(b_L^{\top}C n_L)^2.$$

Angenommen $P\notin K$. Jede L, die P nicht enthält, hat nach (G0) $z_{L,P}=(Nz_L)_P=0$. Dann annihiliert $C n_L$ beide unabhängigen Rahmenvektoren, also $C n_L\in F n_L$ über dem Erweiterungskörper. Höchstens vier Ω-Geraden gehen durch P (sonst fünf kollineare duale Normalen, deren Kubikauswertungen abhängig wären). Mindestens sechs verschiedene Normalen sind daher Eigenrichtungen von C. Eine nichtskalare 3×3-Matrix hat höchstens drei eindimensionale Eigenräume oder höchstens einen zweidimensionalen und einen eindimensionalen Eigenraum; auch im nichtdiagonalisierbaren Fall sind die Eigenräume linear und ihre direkte Summe hat Dimension höchstens drei. In einem zweidimensionalen Eigenraum können höchstens vier unserer Normalen liegen. Also könnte eine nichtskalare C höchstens fünf dieser Eigenrichtungen tragen. Folglich ist C skalar. Dann ist d ein Vielfaches der Diagonalkontraktion, mithin auf V null, Widerspruch. Somit

$$\boxed{T_P\text{ singulär}\ \Longrightarrow\ P\in K.}\tag{G4}$$

Insbesondere meidet jede defekte Gerade jeden singulären Block. Dieser Schritt benutzt keine Voraussetzung über ρ und gilt auch für defekte Ausnahmegeraden.

### G5 — Verstärktes Faserverbot: kein Geradenträger

**hergeleitet (Prosa)** — Der formale Raum der dreikomponentigen Kubiken hat Dimension 30. Seine Auswertung HP₃ hat Dimension 27. Die drei unabhängigen Vielfachen $X_iR_0$ der reinen Diagonalrelation liegen im Kern, also ist der Kern genau $\{gR_0:g\text{ homogen linear}\}$.

Sei f eine Auswertung aus S=HP₂ mit einem formalen Vertreter $F_2$ (dreikomponentige homogene Quadrik). Angenommen, alle Stellen, an denen f nichtnullig ist, haben ihren a-Punkt auf einer einzigen projektiven Geraden mit Gleichung $\ell=0$. Dann ist $\ell(a_s) f_s=0$ auf **allen** 44 Stellen. Also gilt die formale Identität $\ell F_2=gR_0$ für eine Linearform g. Da die drei Koordinatenquadrate von $R_0$ keinen gemeinsamen nichtkonstanten Faktor haben, teilt die irreduzible Linearform $\ell$ die Form g (mindestens eine Komponente von $R_0$ ist nicht durch $\ell$ teilbar). Somit $g=c\ell$ und $F_2=cR_0$, dessen Auswertung null ist. Wir erhalten

$$\boxed{S\cap F^{\{s:a_s\in L\}}=0\quad\text{für jede projektive Gerade }L.}\tag{G5}$$

Dies ist im reinen A₉-Frobeniusfall stärker als AF (9) (Verbot eines einzelnen Faserträgers). Es betrifft alle Stellen, nicht nur Y, und benötigt weder Eigenwertklassen noch eine generische Lage der a-Punkte.

### G6 — Zwang zu genau zwei nichtdefekten Ausnahmen

**hergeleitet (Prosa)** — Sei P singulär. Nach G3/G4 ist P ein Zweierblock in K, auf keiner defekten und keiner nichtdefekten regulären Geraden. Nur nichtdefekte Ausnahmen können P enthalten. Wähle $f_P\in X_P^*$ nichtnullig mit $f_P(k_P)=0$ und setze f auf allen anderen Blöcken null fort. Die Auswertung $f(z_s)$ gehört zu S=HP₂; sie ist auf Y nur an P getragen. Auf Ω kann sie nach (G0) nur bei nichtdefekten Ausnahmen, die P enthalten, nichtnullig sein. Läge P auf höchstens einer solchen Ausnahme E, so wäre ihr gesamter a-Träger in der Vereinigung von {P} und höchstens {$[a_E]$} enthalten. Diese Punkte liegen auf einer Geraden. G5 erzwingt die Nullauswertung, und da die Y-z ganz V aufspannen, f=0. Widerspruch.

Also liegt jeder singuläre Block auf mindestens zwei nichtdefekten Ausnahmegeraden. Drei solche Geraden sind wegen ihrer Kosten 8 und paarweisen Schnittblockdimensionen höchstens 2 unmöglich: Die Dimension der Vereinigung beträgt mindestens $3\cdot8-3\cdot2=18>17$. Zusammen mit G2 folgt

$$\boxed{e=2;\quad \text{der einzige singuläre Block ist der tatsächliche Zweierblock }X_P\text{ bei }P=E_1\cap E_2.}\tag{G6}$$

Alle anderen lokalen T sind invertierbar, $\dim\ker T=1$ und $\ker T\subset X_P$. Insbesondere fallen sämtliche e=0- und e=1-Zweige, unabhängig vom Spektralprofil, von ρ und vom Typ der defekten Geraden. Die Hauptwirkung entsteht ohne FP9, MR, F12, VQ2/3, VN, MH und FR.

## 3. Globaler Schluss: der verbleibende Doppel-Ausnahme-Zweig hat ρ=3

**hergeleitet (Prosa)** — Für jede der zwei Ausnahmen E_i mit Normale n_i gilt

$$X_{E_i}=V_{E_i}:=V\cap(\Gamma^2(\ker n_i)\otimes B_0),\qquad \dim X_{E_i}=8.$$

Denn die rechte Seite hat Dimension 8 (symmetrischer binärer Quadratraum mal B₀, minus die eine nichttriviale Spur), und enthält die linke Seite gleicher Dimension. Der Schnitt $\mathcal A\cap X_{E_i}$ hat Dimension 3: der gemischte symmetrische Tensorraum in einer zweidimensionalen Ebene hat Dimension eins, mal B₀. Sei

$$C_i=\{c\in F^{10}:\textstyle\sum_L c_L l_L\in X_{E_i}\}.$$

Wegen (G1) hat $C_i$ Dimension 4. Es enthält den Koordinatenvektor $e_{E_i}$. Für $c\in C_i$ gilt $z(c)\in X_{E_i}$: $Tz(c)$ liegt darin und alle Blöcke außerhalb E_i haben invertierbares T.

Nun benutze eine einzige formale gemeinsame Rahmenkombination mit Parameter t über F(t):

$$a'_L=a_L+t b_L,\quad q'_L=q_L+t p_L,\quad z'_L=a'_L\otimes q'_L=(I+tT+t^2N)z_L.$$

Der letzte Operator ist über F(t) invertierbar (Determinante bei t=0 gleich 1) und blocktreu. Also sind die zehn $z'_L$ unabhängig und $z'(c)\in X_{E_i}$ für $c\in C_i$. Die Paarrangrelationen $R=\ker(c\mapsto\sum c_L(q_L,p_L))$ bleiben unter $(q,p)\mapsto(q+t p,p)$ unverändert. Die Klassen $[b_L\otimes q'_L]$ sind dieselbe Quotientenbasis wie zuvor, da $b_L\otimes p_L=Nz_L\in V$. Wie in G2 folgt $\dim\operatorname{span}q'_L=7$: Der Spann der $z'_L$ hat Dimension 10 und liegt im Schnitt mit V, dessen Dimension $3\dim\operatorname{span}q'_L-10$ ist. Damit ist der Kern der q'-Matrix genau R, Dimension 3. Es wird keine neue normalisierte oder bewegte Algorithmusdarstellung behauptet; nur diese formalen Linearkombinationen werden benutzt.

Für c∈C_i kontrahiere $z'(c)$ mit $n_i$ im ersten Faktor. Dies ergibt

$$\sum_L c_L n_i(a'_L)q'_L=0,\quad\text{also}\quad D_i C_i\subseteq R,\qquad D_i=\operatorname{diag}_L(n_i(a'_L)).$$

Der einzige Null-Diagonaleintrag von D_i ist E_i: Für L≠E_i kann $n_i$ nicht zugleich beide Rahmenvektoren annihilieren. Weil $e_{E_i}\in C_i$, hat $D_i C_i$ Dimension 3 und ist genau R. Folglich hat jede Paarrelation die E_i-Koordinate null, für i=1,2. Sei nun c ein nichtnulliger Vektor des eindimensionalen Kerns $\sum c_Ll_L=0$. Dann $c\in C_1\cap C_2$. Aus $D_1c\in R$ und der Nullheit aller E_2-Koordinaten von R folgt $c_{E_2}=0$, weil $D_1(E_2)\ne0$. Symmetrisch $c_{E_1}=0$. Diese Nullheiten gelten bereits im Grundkörper, da die Kerne unter Erweiterung unverändert bleiben.

Der Vektor $z(c)\ne0$ liegt in $\ker T\subset X_P$. Seine Koeffizienten auf E₁,E₂ sind null. Alle anderen Ω-Geraden meiden den singulären P nach G3/G4. Nach (G0) ist daher $z(c)$ ein Vielfaches von $k_P$. Es folgt $T_Pk_P=0$. Da T_P,N_P keine gemeinsame invariante Gerade besitzen, sind $k_P,N_Pk_P$ unabhängig. Andererseits $Tk\ne0$: Sonst läge k in $\ker T\subset X_P$, aber k ist nichtnullig in $\ker\pi_0$, und $\pi_0$ ist auf $X_P$ injektiv wegen $P_0=1$. Jede Relation zwischen k,Tk,Nk hat nach Projektion auf P daher Koeffizienten null bei k,Nk; dann auch bei Tk. Somit

$$\boxed{\rho=\dim\langle k,Tk,Nk\rangle=3.}\tag{G7}$$

Dieser Schluss ersetzt die bisherige separate Ausschrift der ρ≤2-Mischrelationskette im u_Ω=7-Zweig. Er benötigt keine Behauptung über gemeinsame Defektwurzeln. Zusätzlich folgen $R\subseteq F^{\Omega\setminus\{E_1,E_2\}}$, $\operatorname{rk}T=16$, $T_Pk_P=0$.

## 4. Doppel-Ausnahme-Schluss, verkürzt aus DA1–DA6

**hergeleitet (Prosa), aufbauend auf Quelle DA** — Der vorhandene Bericht `claude/chatgpt-a9-zwei-ausnahmen.md` schließt e=2 bei ρ=3 bereits konditional. Hier schreibe ich die verwendbare Fassung so aus, dass keine frühere RE/KK/ZA-Kette nötig ist. Die neue G6-Sperre am Schnittpunkt ersetzt den gemeinsamen Spektralwertschritt DA3.

### 4.1 Geometrie der drei äußeren Dimensionen

Die beiden gesättigten Räume X_{E_i}=V_{E_i} schneiden sich genau in $X_P=P^2\otimes(P^{[2]})^\perp$ (P ist schon der tatsächliche singuläre Zweierblock). Ihre Summe hat Dimension 14; außerhalb der Vereinigung liegen genau drei Blockdimensionen.

Für jedes E_i gilt: $\ker(\pi_{n_i}|_V)=X_{E_i}$, da Symmetrie beide ersten Faktoren in $\ker n_i$ zwingt. Weil $A_{n_i}$ auf den außerhalb E_i liegenden Blöcken invertierbar ist und $\pi_{n_i}=\pi_0A_{n_i}$, ist $\pi_0$ auf der außerhalb E_i liegenden Summe injektiv. Daher ist die Blockprojektion $V_\infty\to X_{E_i}$ injektiv und wegen beidseitiger Dimension 8 bijektiv.

Jede nichtdefekte reguläre Gerade Λ markiert auf beiden E_i: Ihr Fernvektor $w_L=\delta_L^2\otimes\nu_L$ ($\delta_L$ ist die Fernrichtung in $\ker n_L\cap\{X_0=0\}$) ist nichtnullig in $V_\infty$ und im Spann ihrer drei markierten Quadrate. Die Projektion auf X_{E_i} ist also nichtnullig und erfordert eine dortige Markierung. G3 verbietet Λ durch P. Damit liegen ihre zwei E-Markierungen an verschiedenen Punkten, und die dritte Markierung liegt außerhalb der Vereinigung. Insbesondere [a_L] liegt auf keinem E_i: Andernfalls wäre [a_L] ein tatsächlicher markierter Punkt, also $z_L\in X_{[a_L]}$, und wegen Blocktreue läge ganz $U_L=\langle z_L,Tz_L,Nz_L\rangle$ im höchstens zweidimensionalen Block — unmöglich. Für eine defekte H liegt [a_H] ebenfalls auf keinem E_i: Sonst wäre $z_H\in X_{E_i}$, damit über $A_{n_H}z_H=s_H k$ auch $k\in X_{E_i}$. Blocktreue gäbe $D^+=\langle k,Tk,Nk\rangle\subseteq X_{E_i}\cap V_\infty$, doch dieser Schnitt hat Dimension 2. Letzteres folgt aus Kontraktion mit $X_0$ im binären Quadratraum von E_i: beide ersten Faktoren liegen im eindimensionalen Fernraum, und die Spur gibt eine Bedingung im letzten Faktor. Das widerspricht G7.

Wähle eine Basis (P,U₁,U₂) des Punktraums mit E₁=span(P,U₁), E₂=span(P,U₂). Sei $C_\times:V\to B_0$ der Koeffizient des gemischten symmetrischen Tensors $U_1\otimes U_2+U_2\otimes U_1$ in den ersten Faktoren. Auf $Q^2\otimes g$ wirkt er als $q_1q_2g$ (q_i hier Basis-Koordinaten des Punktes Q, keine Paarzeilen). Er ist surjektiv, weil der gemischte Tensor mal jedes g in V liegt, und sein Kern ist genau $X_{E_1}+X_{E_2}$ der Dimension 14. Auf der äußeren Blocksumme ist $C_\times$ ein Isomorphismus; die äußeren $G_Q$ bilden also eine direkte Summe von B₀.

Angenommen, auf einem äußeren Block Q spannt $k_Q$ nicht den gesamten Block auf. Wähle eine Linearform $\ell\ne0$ auf B₀, welche alle anderen äußeren $G_{Q'}$ und $C_\times(k_Q)$ annihiliert, aber auf $G_Q$ nichtnullig ist (direkte Summe). Für jede nicht-E-Gerade L, die Q meidet, gilt nach (G0) $\ell(C_\times z_L)=0$. Weil [a_L] beide E_i meidet, ist $C_\times z_L$ ein nichtnulliges Vielfaches von $\nu_L$. Somit gilt auf allen acht Nicht-E-Normalen entweder $n_L(Q)=0$ oder $\ell(n_L^{[2]})=0$. Wähle über dem algebraischen Abschluss eine Linearform $\ell_0$ mit $\ell(n^{[2]})=\ell_0(n)^2$. Dann verschwindet die nichtnullige Kubik $n(P)n(Q)\ell_0(n)$ auf allen zehn Normalen, denn beide E_i gehen durch P. Widerspruch zur Unisolvenz. Also sind die äußeren Blöcke genau drei Einerblöcke $P_1,P_2,P_3$, sämtlich in K. Jede Λ hat ihre eine äußere Markierung, und an jedem äußeren Einerblock markiert wegen der verschiedenen Frobeniusnormalen höchstens eine Λ. Somit r≤3 und t=8−r≥5.

### 4.2 Gemeinsame Kubiken

Setze $g_i=C_\times(k_{P_i})$, eine Basis von B₀. Wähle koordinatenweise Quadratwurzeln $m_i^{[2]}=g_i$ über dem algebraischen Abschluss; die m_i sind wieder eine Basis. Schreibe $n=\sum_i x_i m_i$, $\nu=\sum_i x_i^2 g_i$, und $L_i(x)=n(P_i)$. Weil $g_i\perp P_i^{[2]}$, enthält $L_i$ keinen x_i-Term. Die L_i sind nichtnullig und paarweise nichtproportional. Für H sind alle $n_H(P_i)\ne0$ und [a_H] liegt außerhalb beider E. Vergleiche $C_\times z_H=\lambda_H a_{H,1}a_{H,2}\nu_H$ mit der Summe der drei äußeren Blockkomponenten aus (G0). In der Basis g_i ergibt sich

$$f_1(x)=f_2(x)=f_3(x)\ne0,\qquad f_i(x)=x_i^2 L_i(x).\tag{G8}$$

Insbesondere $x_1x_2x_3\ne0$ für jede H. Eine Λ-Normale liegt auf einer der drei Koordinatenachsen, weil ihre äußere markierte Richtung gleich der eines $G_{P_i}$ ist. Auf den drei Achsen verschwinden alle f_i (L_i enthält keinen x_i-Term).

**Fall 1: L_i linear abhängig.** Es gibt eine Relation $\sum_i d_i L_i=0$ mit allen d_i nichtnullig (paarweise nichtproportional). Auf H gilt nach (G8) $L_i=c/x_i^2$ mit $c\ne0$. Also $\sum_i d_i/x_i^2=0$. Nach Kürzen und Quadratwurzelnahme verschwindet die nichtnullige Quadrik $\sqrt{d_1}x_2x_3+\sqrt{d_2}x_1x_3+\sqrt{d_3}x_1x_2$ auf allen H und auch auf allen Achsen, also auf den acht Nicht-E-Normalen. Die drei unabhängigen linearen Vielfachen dieser Quadrik könnten an den übrigen zwei Normalen nicht injektiv ausgewertet werden. Das widerspricht kubischer Unisolvenz.

**Fall 2: L_i linear unabhängig.** Die beiden Kubiken $f_1+f_2$ und $f_1+f_3$ sind nichtnullig und teilerfremd. Begründung: In der offenen Menge $x_1x_2x_3\ne0$ sind ihre Gradienten $x_1^2\nabla L_1+x_2^2\nabla L_2$ und $x_1^2\nabla L_1+x_3^2\nabla L_3$ unabhängig, da Ableitung der Quadrate in Char 2 null ist und die drei L_i unabhängig sind. Eine gemeinsame Kurvenkomponente hätte dort abhängige Gradienten. Eine gemeinsame Komponente außerhalb dieser offenen Menge wäre eine Koordinatengerade $x_i=0$; darauf müssten die beiden anderen f_j,f_k identisch null sein, also L_j,L_k Vielfache von x_i, unmöglich. Bézout liefert insgesamt neun Schnittmultiplikitäten. Die drei Koordinatenachsenpunkte sind jeweils Schnittpunkte mit Multiplizität mindestens 2, denn an jedem hat der Jacobi-Rang höchstens eins; lokale Länge eins würde zwei unabhängige Linearanteile verlangen. Somit bleiben höchstens drei verschiedene Schnittpunkte mit $x_1x_2x_3\ne0$. Die mindestens fünf verschiedenen H-Normalen aus (G8) sind unmöglich.

**hergeleitet (Prosa)** — Damit entsteht ein Widerspruch auch im durch G6/G7 erzwungenen Doppel-Ausnahme-Zweig. Die letzten Schritte sind der DA-Kubik-/Bézoutschluss, aber ohne DA3, ohne die alte gemeinsame Markierungsparameterkette und ohne Paarlift-RE1.

## 5. Bilanz und Auftrag zur unabhängigen Gegenlesung

| Eingang / Schritt | Ergebnis | Herkunft |
|---|---|---|
| SC/FE, Frobeniusrahmen, kubische Unisolvenz, direkte Blöcke, Eigenbasis | konditionale Eingänge | AF, Brücke |
| u_Ω=7, D=Fk | konditionale Eingänge | UB (9A), (13A), (14A), DQ §2 |
| G2 | q-Rang 7, Ω-z-Rang 10, T singulär | neu hergeleitet |
| G3/G4/G5/G6 | singulär nur in K und auf zwei nichtdefekten Ausnahmen, e=2 | neu hergeleitet; reguläre Markierungen aus DQ |
| G7 | ρ=3, genau ein singulärer Block, rang T=16 | neu hergeleitet |
| §4 | e=2 ebenfalls ausgeschlossen | DA1–DA6 verkürzt neu ausgeschrieben; insbesondere DA3 entbehrlich |

**offen** — Unabhängig gegenzulesen: (i) Quotientenbasis und q-/z-Ränge in G2; (ii) lokale Begleitmatrixargumente und Frobenius-Eigenrichtungsargument G4; (iii) G5 mit genau dem *gesamten* kubischen Auswertungskern, nicht einem bloßen Y-Kern; (iv) G7, insbesondere formale Rahmenkombination ohne Annahme eines neuen zulässigen bewegten Rahmens; (v) die neue Umgehung von DA3 in §4 und Bézout über dem algebraischen Abschluss. Keiner dieser Schritte wird als unabhängig geprüft ausgegeben.

**offen** — A₉ insgesamt: Der hier formulierte konditionale Ausschluss trifft den gesamten u_Ω=7-Rahmen, nicht bloß 13 offene Tripel. Aus UB §2 folgt unter den Brückeneingängen u_Ω≥7; DQ §2 schließt D=0 aus, und UB (9A) erzwingt dann u_Ω=7 und dim D=1. Diese vorgelagerte Kette, einschließlich Profil, Fehlerfreiheit, Kubikunisolvenz und vollständiger Begleiteigenbasis, muss für einen Endsatz eigens abgesichert werden. Die isolierte Restlisten-Zeile „reduzible Kubik“ wurde nicht rückwärts bis zu ihrer ursprünglichen Aufgabenstellung verfolgt. Falls sie ein Problem *innerhalb* dieses Rahmens bezeichnet, wird hier keine Irreduzibilität einer solchen Kubik vorausgesetzt. Falls sie außerhalb der Eingänge liegt, bleibt sie separat zu klären. Keine Statusvergabe, kein Lean-Endsatz, keine erneute formale Prüfung der vorgelagerten Lean-Aussagen.

**hergeleitet (Prosa)** — Empfehlung für den nächsten Durchgang: zwei unabhängige Gegenlesungen der Abschnitte 1–3 mit Schwerpunkt G2/G5/G7, danach eine unabhängige Prüfung von §4 und ein vollständiger Anschluss an die Brücke/UB/DQ. Keine weitere kleinteilige Bearbeitung der 13 Tripel, sofern die neue Kette trägt. Der mathematische Kern ist der eine Rangverlust der gemischten symmetrischen Koeffizienten in Charakteristik 2 und die reine Frobeniusrelation im kubischen Auswertungskern.
