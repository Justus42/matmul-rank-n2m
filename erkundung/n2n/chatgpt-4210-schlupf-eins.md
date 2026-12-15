Außerhalb der Stufen, ungeprüft, kein Status.

# 4210, Länge 62: Schlupf eins — Ausschluss bis auf zwei Profile

## 0. Ergebnis zuerst

**hergeleitet — TEILAUSSCHLUSS (relativ zu den benannten Beweiseingängen).** Von den 75 Fünftupeln mit Yang-Schlupf $\upsilon=1$ fallen 73. Beide Defektfälle $\eta_1=1$ und $\eta_2=1$ sind vollständig ausgeschlossen, über jedem Körper. Im Fall $\Delta=1$ bleibt nach den folgenden Argumenten nur

$$\boxed{(\rho,l,h,\delta,s)=(7,11,16,0,3)\quad\text{oder}\quad(7,12,17,0,3).}$$

Diese beiden Profile sind **offen**, nicht als realisierbar nachgewiesen. Für beide muss die Produktsyzygie nichtkonstant sein. Wenn weder $D^\vee$ noch $H^\vee$ stabil ist, muss außerdem die Ausnahmegerade über dem Konstantenkörper definiert sein; eine echt bewegte Ausnahmegerade wird ausgeschlossen.

**hergeleitet.** Der neue Hebel ist eine konstante linke Scheibe $Z$ von Dimension zwei im Fall $\Delta=1$. Sei $q$ der Sternrang innerhalb dieser Scheibe, $G_z$ der Kern der Restriktion des Produktdualraums auf $Z\otimes Y$. Dann gilt

$$\boxed{5\le q\le\rho,\qquad 0<\dim G_z=l-q\le4\rho-20.}\tag{PZ}$$

Die rechte Seite verbindet freie Rückkehr auf der Scheibe mit Variation des vollen Sterns. Sie erzwingt $\rho\ge6$ und für $\rho=6$ die Schranke $l\le10$. Anschließend werden alle vier noch numerisch möglichen $\rho=6$-Profile durch eine Lokalisierung des freien Rückkehrschlusses ausgeschlossen. Dazu genügt Konstanz auf einem geeigneten festen rechten Teilraum, nicht Konstanz der gesamten Produktsyzygie.

**offen.** Kein vollständiger Ausschluss von $\upsilon=1$, kein Ausschluss der Länge 62 insgesamt und keine neue Zerlegung. Unter der zusätzlichen Voraussetzung, dass der vorangehende Ausschluss der 139 gesättigten Profile trägt, verbleiben im alten 238er-Filter jetzt 26 Fünftupel: diese zwei mit Schlupf eins und die 24 mit Schlupf zwei. Die neuen Schlüsse sind nicht unabhängig gegengelesen oder Lean-geprüft. Zwei Ansätze, danach Abbruch. Keine Arbeit an anderen Formaten und keine Rechnersuche nach Verfahren.

## 1. Lesestand und Eingänge

**übernommen (Quelle: GitHub, main).** Fixierter Lesestand [`75bf47206177714cc9728cca8dff2a743538d7bd`](https://github.com/Justus42/matmul-rank-n2m/commit/75bf47206177714cc9728cca8dff2a743538d7bd), Merge #1228. Gelesen: [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/75bf47206177714cc9728cca8dff2a743538d7bd/erkundung/n2n/auftrag-chatgpt-4210-schlupf-eins.md), [Gesättigte Profile](https://github.com/Justus42/matmul-rank-n2m/blob/75bf47206177714cc9728cca8dff2a743538d7bd/erkundung/n2n/chatgpt-4210-gesaettigt.md) §§1–4 und Profilfilter, [Moonshot 4210](https://github.com/Justus42/matmul-rank-n2m/blob/75bf47206177714cc9728cca8dff2a743538d7bd/erkundung/n2n/chatgpt-moonshot-4210.md) §§3–5, [Opus-Gegenlesung DS](https://github.com/Justus42/matmul-rank-n2m/blob/75bf47206177714cc9728cca8dff2a743538d7bd/erkundung/n2n/opus-gegenlesung-ds.md), insbesondere §§0–3 und 5. Die optionale Datei `erkundung/n2n/opus-gegenlesung-4210-gesaettigt.md` war an diesem Commit nicht abrufbar (404). Opus bestätigt DS/SB und den stabilen Zweitschnittschluss, hat aber ausdrücklich den nichtstabilen Teil der Dualklassifikation nicht gegengelesen; dieser wird hier nochmals begründet. Nur lesender Zugriff.

**übernommen (Quelle: Gesättigte Profile §1, Moonshot §§2–3).** Angenommen, eine echte Zerlegung der Länge 62 mit $\upsilon=1$ existiert. Arbeite über $F=k(z)$, nach Erweiterung der Konstanten $k$ nötigenfalls zum algebraischen Abschluss. Die originalen Faktoren und der Ausgabekanal sind konstant über $k$; alle Rangrechnungen sind bei dieser Skalarerweiterung unverändert. Kein Nullterm, denn er könnte entfernt werden und Länge 61 widerspräche der bekannten Untergrenze. Schreibe $X=F^4,Y=F^{10}$, $a_t(z)=A_t+z C_t\in X^*$, $b_t(z)=B_t+z J_t\in Y^*$ und $W:F^{62}\to X\otimes Y$ konstant. Es gelten

$$W(ab)=0,\quad W(\dot a b)=I,\quad W(a\dot b)=-I,\quad W(\dot a\dot b)=0.\tag{B4}$$

Hier z.B. $\dot a b$ die Abbildung $x\otimes y\mapsto\dot a(x)\odot b(y)$; $I$ ist die Identität auf $X\otimes Y$. Insbesondere $W(C B)=I$ aus dem konstanten Koeffizienten von $W(\dot a b)=I$. Die starke Normalisierung (SN) aus der n4-Beweisfassung garantiert $a(x)\odot b(y)\ne0$ für $x,y\ne0$, auch nach Skalarerweiterung. Produkte von Koordinatenvektoren sind Hadamard-Produkte, Produkte von Räumen ihre linearen Spannen.

**übernommen (Quelle: Gesättigte Profile §§1–2).** Bezeichne mit $M_z$ die unnormierte Produktauswertung $x\otimes y\mapsto a(x)b(y)$, $\mathcal L_z=\ker M_z$, $R_z=\mathcal L_z^\perp\subset X^*\otimes Y^*$. Der Kern und Dualraum ändern sich nicht durch Normierung mit einem koordinatenweise invertierbaren $u=a(x_0)$. Bei einer generischen konstanten Normierungsrichtung $x_0$ gelten die alten Bezeichnungen $A=q_X$ mit $q_x=a(x)/u$, $\mathcal B=b(Y)$, $P=A\mathcal B$, $\widehat W=W\operatorname{diag}(u)$, $\mathcal K=\ker\widehat W$. Der Stern $F_x(y)=[q_x b(y)]$ nimmt Werte in $L=P/\mathcal B$. Die alten Profilzahlen sind $(\rho,l,h,\delta,s)$, $s=\dim D$, $D=\bigcap_x\ker F_x$, $l=\dim L$. Bei Schlupf eins gilt

$$h=l+5,\qquad l\le12,\qquad 3\rho+2\delta\le l+10,\qquad j=10-s-\rho\le2\delta.\tag{ST}$$

Die dritte Ungleichung folgt aus $2h\ge3\rho+l+2\delta$. $\dim R_z=10+l$, $\dim\mathcal L_z=30-l$. Der innere Rückkehrkern $D_0=0$ wird aus der Vorarbeit übernommen, wie im Filter der letzten Runde. Für den eigentlichen algebraischen Ausschluss unten wird der Filter nur zur endlichen Restklassifikation benutzt.

**hergeleitet (intrinsische Sternnotation für spezielle Richtungen).** Für jede Nichtnullrichtung $v$ darf man auch ohne Einheitsnenner den Stern durch

$$F_x^{v}:y\longmapsto M_z(x\otimes y)\bmod M_z(v\otimes Y)$$

definieren. (SN) gibt $\dim M_z(v\otimes Y)=10$. Für eine spezielle Richtung $v$ ist der Rang des Sterns für jedes $x$ höchstens der generische volle Rang $\rho$: Er ist $\dim(M_z(v,Y)+M_z(x,Y))-10$, und der Rang der zusammengefügten Matrizen erreicht sein Maximum auf einem nichtleeren offenen Bereich der Paare $(v,x)$. Analog ist $\dim D(v)\ge s$, wobei $D(v)=\{y:M_z(X,y)\subset M_z(v,Y)\}$; der Kern einer Matrix hat generisch minimale Dimension. Diese Aussage über $D(v)$ kann man auf den offenen Koordinatencharts des Bildraums $M_z(v,Y)$ mit invertierbarem 10er-Minor unmittelbar durch Rangminoren sehen. $l$ und $h$ sind unabhängig von der Normierungsrichtung (Gesättigte Profile §1). Wir wählen das ursprüngliche Profil generisch; die spätere Wahl einer speziellen Richtung in einer festen Scheibe ändert nicht die oberen Rang- bzw. unteren Kernschranken des ursprünglichen Profils.

## 2. Ansatz 1 — Defekt im Multiplikationsbudget: vollständiger Ausschluss

**übernommen (Quelle: Moonshot §3, Opus-Gegenlesung §§2–3).** Mit $D^\vee=(A\mathcal K)^\perp$, $H^\vee=\operatorname{row}(M_z\widehat W)$ (gleich dem Dualraum bei normiertem $M_z$), $\lambda=12-l$ gelten

$$D^\vee\subset AD^\vee\subset H^\vee,\quad \Delta=\dim H^\vee-\dim D^\vee,\quad \Delta+\eta_1+\eta_2=\upsilon=1.\tag{SB}$$

Dabei $\eta_1=3l-h-\dim(AP/P)$, $\eta_2=4\lambda-\dim(A\mathcal K/AP)$, alle Defekte nichtnegative ganze Zahlen. Genau einer ist 1.

### 2.1 Konstanter Dualraum genügt — nicht volle Sättigung

**hergeleitet.** Die Schritte (ROOT), (FR), (SV), (STR) der gesättigten Vorarbeit benutzen nach (KON) nicht mehr $\eta_1=\eta_2=0$, sondern die Konstanz von $R_z$, die echten linearen Pencils und (B4). Für die spätere Anwendung auf linke Scheiben formuliere ich sie hier in einer dimensionsvariablen Fassung innerhalb des gegebenen Formats.

**hergeleitet. Lemma (konstante linke Scheibe).** Sei $V\subset X$ ein über $k$ definierter Raum der Dimension $n'\ge2$. Sei der Produktsyzygienraum $\mathcal L_V=\mathcal L_z\cap(V\otimes Y)$ konstant, äquivalent der eingeschränkte Produktdualraum $R_V=R_z|_{V\otimes Y}$. Setze $l_V=\dim R_V-10$. Wähle $v\in V$ generisch konstant als Normierungsrichtung, $D_V(v)=\{y:M_z(V,y)\subset M_z(v,Y)\}$. Die Rückkehr $E_y^V:V\to Y$ erfüllt $M_z(x,y)=M_z(v,E_y^V x)$. Sei $\rho_V$ der generische Sternrang innerhalb $V$, $s_V=\dim D_V(v)$, $k_V=10-s_V$, $j_V=k_V-\rho_V$. Definiere $\delta_V$ wie zuvor als Dimension der Summe der Bilder des Kerns des ersten Sterns unter den restlichen $n'-2$ Sternen, nach Quotientierung nach $D_V(v)$. Dann gilt

$$V\otimes D_V(v)\longrightarrow Y,\quad x\otimes y\longmapsto E_y^V x\quad\text{injektiv},\tag{FR-V}$$

$$\dim\mathcal L_V=10(n'-1)-l_V\le(n'-1)d_V,\qquad d_V\le\rho_V-\delta_V,\tag{ROOT-V}$$

wobei $d_V$ die unten definierte Dimension des Wurzelspanes ist. Für $n'\ge3$ und $\dim\mathcal L_V>0$ ist die erste Ungleichung strikt.

**hergeleitet. Beweis.** Alle intrinsischen Gleichungen der Rückkehr sind konstant, also sind $D_V(v)$ und $E^V$ über $k$ definiert. Zeilen mit identisch verschwindender Restriktion $a_t|_V$ tragen nichts zur eingeschränkten gemischten Brent-Identität bei; sie können in diesem Argument weggelassen werden. Die übrigen $a_t(v)$ sind bei generischer Wahl von $v$ Einheiten in $F$. Aus Konstanz von $R_V$ folgt, dass die drei Koeffizientenformen von $(A_t+z C_t)|_V\otimes(B_t+z J_t)$ einzeln in $R_V$ liegen. Setze $g_t=C_t|_V\otimes B_t\pmod {R_V}$. Die $g_t$ spannen $\mathcal L_V^*$, denn nach $W(C B)=I$ muss ein Tensor aus $\mathcal L_V$, den alle $g_t$ annullieren, null sein (Ausgabe weiterhin im ursprünglichen $X\otimes Y$). Aktiv heiße $g_t\ne0$. Dann ist $a_t|_V$ projektiv bewegt; bei einer statischen Zeile liegen nach Kürzen des gemeinsamen linearen Skalars beide rechten Koeffizienten mit derselben linken Richtung in $R_V$, also $g_t=0$. Ebenso ist $b_t$ an einem aktiven Index projektiv bewegt.

**hergeleitet.** Wähle $v$ so, dass $C_t(v)\ne0$ für aktive $t$. An $z_t=-A_t(v)/C_t(v)$ setze $p_t=a_t(z_t)|_V$, $d_t=b_t(z_t)$. Es gilt $p_t\ne0$, $p_t(v)=0$ und $p_t\otimes d_t\in R_{V,0}:=R_V\cap\{r:r(v,-)=0\}$. Außerdem $g_t=C_t|_V\otimes d_t\pmod{R_V}$, weil $C_t|_V\otimes J_t\in R_V$. $d_t\ne0$ folgt auch aus Aktivität. Dies ist (ROOT) auf der Scheibe, eine Spezialisierung polynomialer Koeffizienten in einem konstanten Raum, nicht die Spezialisierung eines Nenners am Pol.

**hergeleitet.** Setze $B_*=\operatorname{span}\{d_t:t\text{ aktiv}\}$, $d_V=\dim B_*$. Für generische $x\in V$ gilt $B_*\subset\{r(x,-):r\in R_{V,0}\}=\operatorname{im}(F_x^v)^*$. Insbesondere $B_*\subset D_V(v)^\perp$. Weil die $g_t$ die ganze Syzygieduale spannen, ist $(V\otimes Y)^*=R_V+V^*\otimes B_*$. Einschränkung auf $V\otimes D_V(v)$ ergibt Surjektivität von $R_V$ auf dessen Dualraum. Somit $\mathcal L_V\cap(V\otimes D_V(v))=0$, was wegen der Rückkehridentität genau (FR-V) ist.

**hergeleitet.** In der üblichen Blockform der Sterne auf $Y/D_V(v)$ ist $f_1=\operatorname{diag}(I_{\rho_V},0)$, $f_i=\left(\begin{smallmatrix}A_i'&B_i'\\C_i'&0\end{smallmatrix}\right)$. Der Nullblock folgt aus Maximalrang. Für den generischen Stern $f_1+T f_i$ ist der Kern der Graph $n\mapsto(-(I+T A_i')^{-1}T B_i'n,n)$ auf $N=\ker f_1$. Jede Form aus $B_*$ annulliert den Graphen, denn die aktiven Wurzelformen bleiben bei der formalen Richtungsvariation nichtnull. Der konstante und lineare Koeffizient bei $T=0$ zeigen: $B_*$ annulliert sowohl $N$ als auch die Summe der $B_i'(N)$ in der ersten Eingabekomponente. Letztere hat Dimension $\delta_V$. Also $d_V\le k_V-j_V-\delta_V=\rho_V-\delta_V$. Das ist (SV).

**hergeleitet.** Der Schnitt $R_V\cap(V^*\otimes B_*)$ hat Dimension mindestens $d_V$, weil die $p_t\otimes d_t$ unter generischer Kontraktion den ganzen $B_*$ erzeugen. Das ergibt $\dim\mathcal L_V\le n'd_V-d_V$. Für Striktheit bei $n'\ge3$ verfeinere die Wahl von $v$: Verschiedene zweidimensionale Pencilebenen $\langle A_t|_V,C_t|_V\rangle$ haben verschiedene Schnittgeraden mit $v^\perp$ (eine gemeinsame Schnittgerade könnte nur eine der endlich vielen festen gemeinsamen Geraden sein, die $v$ dann annullieren müsste). Bei Gleichheit wäre der Schnitt $R_V\cap(V^*\otimes B_*)$ von Dimension $d_V$, mit Basis $p_i\otimes d_i$ für eine Auswahl der $d_i$ als Basis von $B_*$. Koeffizientenvergleich für jedes $p_t\otimes d_t$ zerlegt $B_*$ in die direkte Summe der Gruppen mit gleicher Wurzelgerade, also gleicher Pencilebene. Innerhalb einer Gruppe mit rechtem Raum $B_\ell$ liegen alle $g_t$ im Bild der zweidimensionalen Pencilebene mal $B_\ell$ modulo $R_V$, das wegen $p_\ell\otimes B_\ell\subset R_V$ Dimension höchstens $\dim B_\ell$ hat. Summiert: $\dim\mathcal L_V\le d_V$, im Widerspruch zu $(n'-1)d_V>d_V$ bei $d_V>0$. Das beweist die behauptete Striktheit. Für $n'=2$ wird keine Striktheit benutzt. □

### 2.2 Beide Multiplikationsdefektfälle

**hergeleitet. Fall $\eta_1=1$.** Dann $\Delta=\eta_2=0$. Aus (SB) folgt $D^\vee=H^\vee=AH^\vee$. Der stabile Raum $H^\vee$ zerfällt durch Diagonalinterpolation in die Punktklassen; nichtnull Summanden tragen nur statische linke Klassen (Moonshot §4.1, Opus §3.1). Für jeden bewegten linken Index gilt daher $O_t=W(e_t)\in\mathcal L_z$. Umgekehrt wird $\mathcal L_z$ von solchen Ausgabefaktoren aufgespannt: für $\zeta\in\mathcal L_z$ ist $\zeta=W(\dot a b)(\zeta)$ und auf statischen Koordinaten verschwindet $\dot a b(\zeta)$, weil $\dot a_t$ proportional zu $a_t$ ist. Damit gilt (KON), $\mathcal L_z$ ist konstant. Das Lemma mit $V=X$ liefert $s\le2$ und $30-l<3(\rho-\delta)$. Zusammen mit (ST):

$$30-l<3\rho-3\delta\le l+10-5\delta,$$

also $20+5\delta<2l\le24$, somit $\delta=0$. Dann $j=0$, $\rho=10-s\ge8$, aber $3\rho\le l+10\le22$. Widerspruch. **Der gesamte Fall $\eta_1=1$ ist ausgeschlossen.**

**hergeleitet. Fall $\eta_2=1$.** Dann $\Delta=\eta_1=0$. Genau derselbe (KON)-Beweis und die identischen (FR)/(SV)/(STR)-Schranken gelten. Der Verlust in $A\otimes(\mathcal K/P)\to A\mathcal K/AP$ beeinflusst keinen dieser Schritte. Derselbe Widerspruch. **Der gesamte Fall $\eta_2=1$ ist ausgeschlossen.**

**hergeleitet.** Die Rechnung zeigt allgemeiner für Schlupf eins: Sobald $R_z$ konstant ist, ist das Profil unmöglich, unabhängig davon, welcher Defekt gleich eins ist. Insbesondere wäre auch der Fall $\Delta=1$ mit stabilem $H^\vee$ ausgeschlossen. (Q20) und (PL) sind hier nicht nötig, weil schon die verschärfte Sternbilanz widersprüchlich ist.

## 3. Ansatz 2 — Dualdefekt eins: konstante linke Scheiben

### 3.1 Konstanter Anteil und kleiner linker Träger der Variation

**hergeleitet.** Nehme nun $\Delta=1$, $\eta_1=\eta_2=0$ an. $R_z$ muss nach §2 nichtkonstant sein und $H^\vee$ kann nicht stabil sein. Sei $R^c\subset X_k^*\otimes Y_k^*$ der konstante gemeinsame Anteil aller $R_z$. Präzise: Wähle eine rationale Basis von $\mathcal L_z$, multipliziere jeden Basisvektor mit einem gemeinsamen Nenner seiner Einträge und spanne über $k$ alle Koeffizientenvektoren dieser Polynome auf. $R^c$ ist deren Annulator. Daher $R^c\otimes F\subset R_z$; wenn $\phi_z\in R_z$ außerdem in $R_w$ für ein unabhängiges Transzendentes $w$ liegt, gehört $\phi_z$ zu $R^c\otimes F$ (Koeffizientenvergleich in $w$). Im Folgenden werden konstante Räume mit ihrer Skalarerweiterung identifiziert.

**hergeleitet.** Für ein $h^\vee=\phi\widehat W\in H^\vee$ gilt

$$\phi(x\otimes y)=\langle h^\vee,c_x b(y)\rangle=-\langle h^\vee,q_x\dot b(y)\rangle,\qquad h^\vee\perp P,\tag{F}$$

mit $c_x=\dot a(x)/u$. Ein auf einer einzelnen linken Punktklasse getragener nichtnull Summand ist statisch: auf einer bewegten Klasse sind die proportionalen linearen Zeilen konstante Vielfache (in geeigneten Koordinaten müssten $f(z)$ und $zf(z)$ linear sein); dann ist $c_x$ klassenkonstant und die erste Paarung wegen $h^\vee\perp\mathcal B$ null. Für ein auf einer statischen Klasse getragenes $\phi_w\widehat W_w$ gilt außerdem $\phi_w(\zeta_z)=0$ für jedes $\zeta_z\in\mathcal L_z$, denn $\zeta_z=\widehat W_z C_z\zeta_z$ mit $C_z(x\otimes y)=c_x(z)b_z(y)$, und $C_z\zeta_z$ verschwindet auf dieser Klasse. Beim Wechsel $w\to z$ ändert $\widehat W_w=W\operatorname{diag}(u(w))$ nur den Diagonalfaktor, nicht den Träger. Somit sind die zu solchen statischen Summanden gehörigen Funktionale in $R^c$.

**hergeleitet. Fall 2a: $D^\vee$ stabil, $H^\vee$ nicht stabil.** $D^\vee$ zerfällt in statisch getragene Punktklassensummanden (Interpolation in einem generischen Diagonaloperator). Folglich $\dim R^c\ge\dim D^\vee=10+l-1$. Wegen der Nichtkonstanz ist Gleichheit erzwungen. Wähle eine ursprüngliche Zeile $a_t(z)\otimes b_t(z)$ außerhalb $R^c$; die Zeilen spannen $R_z$. Setze $S=\operatorname{span}_k\{A_t,C_t\}\subset X^*$, $1\le\dim S\le2$. Dann

$$R_z=R^c+F(a_t(z)\otimes b_t(z))=R^c+\bigl(R_z\cap(S\otimes Y^*)\bigr).\tag{CS}$$

Hier und nachfolgend ist $S$ konstant. Das ist kein voller (KON)-Schluss, sondern eine Konstanz modulo einem kleinen linken Träger.

**hergeleitet. Fall 2b: beide Dualräume nicht stabil.** Aus $D^\vee\subset AD^\vee\subset H^\vee$, Kodimension eins, folgt $AD^\vee=H^\vee=D^\vee\oplus Fe$. Schreibe für $a\in A,d\in D^\vee$ die Gleichung $ad\equiv\ell_a(d)e\bmod D^\vee$. Kommutativität gibt $\ell_b(d)[ae]=\ell_a(d)[be]$ modulo $H^\vee$. Nichtstabilität von $H^\vee$ bedeutet, dass es ein $a$ mit $[ae]\ne0$ gibt (sonst wäre auch $AH^\vee\subset H^\vee$); damit sind alle $\ell_b$ proportional zu der nichtnull Form $\ell_a$. Die Annullierungshyperebene $B\subset A$, $\dim B=3$, $1\in B$, erhält $D^\vee$ und auch $H^\vee=AD^\vee$. Beide zerfallen daher durch Diagonalinterpolation nach den Fasern gleicher $B$-Werte. Genau eine Faser $I_*$ wächst um eine Dimension; alle anderen sind $A$-stabil und zerfallen nach statischen Punktklassen. Die normierten linken Punkte in $I_*$ liegen in einer projektiven Geraden, weil die Werte auf $B$ zwei unabhängige lineare Nullbedingungen neben der Normierung liefern. Sie spannen eine Ebene $V_z\subset X^*$ von Dimension genau zwei (bei nur einer Punktklasse wäre kein Wachstum möglich). Die Ausnahmeanteile $H_I^\vee,D_I^\vee$ haben $H_I^\vee=A D_I^\vee$, $\dim H_I^\vee=\dim D_I^\vee+1\ge2$. Der Beweis reproduziert den nichtstabilen Teil der Vorarbeit, der nicht Gegenstand der DS-Gegenlesung war.

**hergeleitet. Lemma (konstanter Teil der Ausnahmeebene).** Sei $S=V_z\cap X_k^*$ der konstante Teil von $V_z$ (als $k$-Raum). Dann $1\le\dim S\le2$, und jeder $\phi$ mit $\phi\widehat W\in H_I^\vee$ gehört zu $S\otimes Y^*$.

**hergeleitet. Beweis.** Die Ebene $V_z$ wird von zwei unabhängigen ursprünglichen linken Pencils auf $I_*$ aufgespannt. Wäre $S=0$, wähle solche Pencils $f(z),g(z)$. Ihre führenden Koeffizienten sind unabhängig, weil andernfalls eine konstante Linearkombination die linearen Terme aufhöbe und einen nichtnull konstanten Vektor in $V_z$ lieferte. Ebenso sind sie an jeder endlichen Stelle $z_0\in k$ unabhängig: andernfalls wäre eine nichtnull konstante Kombination durch $z-z_0$ teilbar und der Quotient ein nichtnull konstanter Vektor in $V_z$. Jeder weitere lineare Pencil $a_t(z)=\alpha(z) f(z)+\beta(z)g(z)$ in $V_z$ hat daher polynomiale Koeffizienten $\alpha,\beta$: ein Pol an einer endlichen Stelle widerspräche dort der Unabhängigkeit von $f,g$. Der algebraisch abgeschlossene Konstantenkörper genügt für diese Polbetrachtung. Unabhängigkeit der führenden Koeffizienten erzwingt wegen $\deg a_t\le1$ sogar $\alpha,\beta\in k$. Wähle über $F$ einen Endomorphismus $T$ von $X$ mit $fT=\dot f$, $gT=\dot g$ (möglich wegen Unabhängigkeit). Dann $\dot a_t=a_t T$ für alle $t\in I_*$. (F) ergäbe für jedes auf $I_*$ getragene $h^\vee$ die Nullform $\phi(x,y)=\langle h^\vee,q_{Tx}b(y)\rangle=0$. Widerspruch zu $H_I^\vee\ne0$.

**hergeleitet.** Ist $\dim S=1$, sei $e_0$ ein konstanter Erzeuger und $f(z)$ ein ursprünglicher linearer Pencil in $V_z$ außerhalb $Fe_0$. Die Projektion von $f(z)$ modulo $ke_0$ ist projektiv bewegt; sonst wäre die ganze Ebene konstant. Jede andere linear-polynomiale Zeile auf $I_*$ hat folglich die Gestalt $a_t(z)=p_t(z)e_0+\gamma_t f(z)$ mit $p_t$ vom Grad höchstens eins, $\gamma_t\in k$: modulo $e_0$ ist der proportionale Faktor konstant nach dem Lemma über bewegte lineare Zeilen. Wähle $T$ mit $e_0T=0$, $fT=\dot f$. Dann $\dot a_t-a_tT=\dot p_t e_0$. In (F) verschwindet der Anteil $q_{Tx}b(y)$, also $\phi\in Fe_0\otimes Y^*$. Ist $\dim S=2$, ist die Ebene konstant und für $x\in S^\perp$ verschwinden auf $I_*$ sowohl $a_t(x)$ als auch $\dot a_t(x)$ (zunächst bei konstantem $x$). Also $\phi\in S\otimes Y^*$. □

**hergeleitet.** Die Funktionale aller Nichtausnahmesummanden sind statisch getragen und daher in $R^c$ nach dem Zweitschnittargument oben. Die Ausnahmefunktionale haben linken Träger $S$ nach dem Lemma. Weil alle diese Funktionale $R_z$ aufspannen, gilt auch hier (CS), jetzt mit $\dim(R_z\cap(S\otimes Y^*))\ge\dim H_I^\vee\ge2$. Wichtig: Im echt bewegten Fall wird nur der **konstante Teil** der Ebene als linker Träger der Funktionale beansprucht, nicht der Träger aller ursprünglichen Zeilen.

### 3.2 Eine feste zweidimensionale Scheibe und der Rangverlust in der Sternvariation

**hergeleitet.** Wähle in beiden Fällen eine konstante Ebene $Z\subset S^\perp$ der Dimension zwei (möglich wegen $\dim S\le2$). Schreibe $S_Z=Z^\perp\subset X^*$, $G_z=R_z\cap(S_Z\otimes Y^*)$. Aus (CS) folgt

$$R_z=R^c+G_z,\qquad R_Z:=R_z|_{Z\otimes Y}=R^c|_{Z\otimes Y}\quad\text{konstant}.\tag{Z2}$$

Setze $q=\dim R_Z-10$ (Sternrang auf $Z$ für jedes unabhängige Richtungsduo). Dann $\dim G_z=l-q>0$, weil sonst $R_z=R^c$ konstant wäre. Nach (FR-V) mit $V=Z$ gilt $2(10-q)\le10$, also $5\le q\le\rho$.

**hergeleitet. Lemma (Variation mit Schlupf).** Für lineare Abbildungen $T_0,T_1:E\to E'$ mit $\operatorname{rk}T_0=q$ und $\operatorname{rk}(T_0+tT_1)\le\rho$ über $F(t)$ gilt

$$\operatorname{rk}\bigl(\ker T_0\xrightarrow{T_1}E'/\operatorname{im}T_0\bigr)\le\rho-q.\tag{VAR}$$

Beweis: In der Blockbasis $T_0=\operatorname{diag}(I_q,0)$ schreibe $T_1=\left(\begin{smallmatrix}A'&B'\\C'&D'\end{smallmatrix}\right)$. Der Schur-Komplementblock von $T_0+tT_1$ ist $tD'-t^2C'(I+tA')^{-1}B'$. Sein Rang ist höchstens $\rho-q$. Nach Division durch $t$ und Auswertung bei null (alle Nenner invertierbar dort) folgt dieselbe Rangschranke für $D'$, genau die Abbildung im Lemma. Das gilt auch in Charakteristik zwei. □

**hergeleitet.** Für generisches konstantes $v\in Z$ und ein unabhängiges $v'\in Z$ setze $R_{z,0}=\{r\in R_z:r(v,-)=0\}$. Auf diesem Raum seien $T_x(r)=r(x,-)$. Dies ist der Dualstern, Rang höchstens $\rho$ für alle $x$, wie in §1. $T_{v'}$ hat Rang $q$ und Bild $D_Z(v)^\perp$; $G_z\subset\ker T_{v'}$. Für jedes $x\in X$ liefert (VAR)

$$\dim\{r(x,-)|_{D_Z(v)}:r\in G_z\}\le\rho-q.\tag{VZ}$$

Die Rückkehr auf $Z$ ist frei und konstant. Für eine andere generische konstante Richtung $w\in Z$ gilt $D_Z(w)=E^Z_w(D_Z(v))$: Die kommutative Rückkehr ergibt $M_z(x,E_y^Z w)=M_z(w,E_y^Z x)$ für alle $x\in Z$, und beide Kerne haben Dimension $10-q$; die Injektion folgt aus (FR-V). Zwei unabhängige solche Richtungen liefern deshalb disjunkte Kerne, deren Summe $Y_0=E^Z(Z\otimes D_Z(v))$ Dimension $2(10-q)$ hat. $Y_0$ ist konstant.

**hergeleitet.** Für $x\in X$ setze $B_x=\{r(x,-):r\in G_z\}\subset Y^*$. Aus (VZ) für zwei unabhängige generische Richtungen in $Z$ folgt $\dim B_x|_{Y_0}\le2(\rho-q)$, also

$$\dim B_x\le (10-2(10-q))+2(\rho-q)=2\rho-10.$$

Evaluation auf zwei Ergänzungsrichtungen von $Z$ bettet $G_z$ in die direkte Summe ihrer $B_x$ ein, weil $G_z$ auf $Z$ verschwindet. Somit

$$\boxed{0<l-q=\dim G_z\le4\rho-20.}$$

Das ist (PZ). Es erzwingt $\rho\ge6$, und $l\le q+4\rho-20\le5\rho-20$. Anders als der alte volle (FR)-Schluss kostet diese Fassung zwei linke Dimensionen, gewinnt aber aus der Variation eine Schranke für den gesamten Ausnahmeträger.

**hergeleitet.** Der alte ganzzahlige Filter (Anhang) lässt jetzt nur die folgenden sechs Fünftupel übrig:

| $\rho$ | $l$ | $h$ | $\delta$ | $s$ |
|---:|---:|---:|---:|---:|
|6|8|13|0|4|
|6|9|14|0|4|
|6|10|15|1|3|
|6|10|15|1|2|
|7|11|16|0|3|
|7|12|17|0|3|

Bis hier ist der Ausschluss von 69 der 75 Profile hergeleitet. Die Zählung verwendet keine Suche nach realisierbaren Büscheln oder Verfahren.

### 3.3 Ausschluss einer echt bewegten Ausnahmegerade (Fall 2b mit $\dim S=1$)

**hergeleitet.** In diesem Unterfall wählen wir zusätzlich die dreidimensionale konstante Scheibe $V=S^\perp$ (nicht zu verwechseln mit der ursprünglichen bewegten Ebene $V_z$ der Zeilen). Ihre eingeschränkte Syzygie ist nach (CS) konstant. Sei $l_V=\dim R_V-10$. Da $\dim R_z\cap(S\otimes Y^*)\ge2$, gilt $l_V\le l-2\le10$. Nach (FR-V) $s_V\le3$, also $k_V\ge7$. Da es hier genau zwei Sterne auf $Y/D_V$ gibt und ihr gemeinsamer Kern null ist, ist $\delta_V=j_V=k_V-\rho_V$: der zweite Stern ist auf dem Kern des ersten injektiv. Aus (ROOT-V) mit Striktheit folgt

$$20-l_V<2d_V\le2(\rho_V-\delta_V)=2(2\rho_V-k_V).\tag{Z3}$$

Falls $\rho_V\le6$, wäre die rechte Seite höchstens 10, die linke aber mindestens 10. Widerspruch.

**hergeleitet.** Somit wäre $\rho_V=\rho=7$, da nach §3.2 nur $\rho=6,7$ übrig sind. Die beiden $\rho=7$-Profile haben $s=3$. Für generische $v\in V$ gilt $s_V\ge s$ (der volle Kern $D(v)$ hat mindestens die generische Dimension $s$ und liegt in $D_V(v)$). Zusammen mit freier Rückkehr folgt $s_V=3$. Für generisches $v'\in V$ hat der Stern zu $v$ Rang 7, sein Kern ist daher gerade $D_V(v)$. Wende (VAR) mit Nullschlupf auf den Kern $R_z\cap(S\otimes Y^*)$ an: Für jede Form $r$ dieses Kerns und jedes $x$ annulliert $r(x,-)$ den Raum $D_V(v)$. Drei unabhängige generische Richtungen $v$ in $V$ liefern durch die freie Rückkehr drei disjunkte Bilder von Dimension drei (der Transportbeweis aus §3.2 funktioniert identisch), deren direkte Summe Dimension neun hat. Also liegen alle rechten Auswertungen in einem eindimensionalen Annulator. Weil $S$ eindimensional ist, ist $\dim R_z\cap(S\otimes Y^*)\le1$, im Widerspruch zur unteren Schranke zwei aus §3.1. **Der Unterfall einer echt bewegten Ausnahmegerade ist vollständig ausgeschlossen.** Im nichtstabilen Fall 2b bleibt nur $\dim S=2$, d.h. $S=V_z$ konstant; insbesondere liegen dann alle ursprünglichen linken Zeilen auf $I_*$ in $S$.

### 3.4 Lokalisierter freier Rückkehrschluss

**hergeleitet. Lemma (FR-lokal).** Unter (Z2) gelte zusätzlich $G_z\subset S_Z\otimes B$ für einen konstanten Teilraum $B\subset Y^*$. Wähle $v\in Z$ generisch konstant und setze $D'=D(v)\cap B^\perp$ mit dem **vollen** Kern $D(v)$, nicht nur $D_Z(v)$. Dann sind $D'$ und seine volle Rückkehr $E_y:X\to Y$ konstant; die volle Rückkehr $X\otimes D'\to Y$ ist injektiv. Insbesondere

$$\boxed{\dim(D(v)\cap B^\perp)\le2.}\tag{FR-lokal}$$

**hergeleitet. Beweis.** Für $y\in B^\perp$ liegen alle Bedingungen $x\otimes y-v\otimes E_y x\in\mathcal L_z$ schon im Annulator von $G_z$, da $G_z$ rechts $B^\perp$ und links $Z$ annulliert. Somit reduzieren sie sich auf die konstanten Gleichungen zu $R^c$. Die Eindeutigkeit der Rückkehr folgt aus (SN) für $v\ne0$. Dies beweist Konstanz von $D'$ und $E$. Ebenso ist $\mathcal L_z\cap(X\otimes D')$ konstant, weil $G_z$ auf diesem Tensorraum verschwindet.

**hergeleitet.** Es genügt, einen konstanten Tensor $\zeta=\sum_i x_i\otimes y_i$ aus diesem Schnitt auszuschließen, $y_i\in D'$ konstant. Schreibe $u_t=a_t(v)$. Ist $u_t=0$ als Polynom, folgt aus der unnormierten Rückkehrgleichung $a_t(x)b_t(y)=u_t b_t(E_yx)$ für alle $x$, dass $b_t(y)=0$ für jedes $y\in D'$ (ursprüngliches $a_t\ne0$). Die gemischte Auswertung auf $\zeta$ verschwindet dort. Ist die linke Zeile statisch, gilt dies ebenfalls, weil $\dot a_t$ ein rationales Vielfaches von $a_t$ ist und $M_z\zeta=0$.

**hergeleitet.** An jeder übrigen (bewegten) Zeile mit $u_t\ne0$ hat $\gamma_t(y)=b_t(y)/u_t$ konstante Werte für konstantes $y\in D'$; denn $b_t(E_yx)=\gamma_t(y)a_t(x)$ ist linear-polynomial in $z$ bei konstanten $x,E_yx$, und die unabhängigen Koeffizienten der linken Zeile erlauben Auswertungen $1,z$, sodass $\gamma_t(y)$ und $z\gamma_t(y)$ beide linear sind. Die Gleichung $M_z\zeta=0$ ergibt nach Kürzen von $u_t$ die Polynomidentität $a_t(z)(\sum_i\gamma_t(y_i)x_i)=0$. Ihr Argument ist konstant, daher verschwindet auch die Ableitung $\dot a_t$ darauf. Insgesamt verschwindet $(\dot a b)(\zeta)$ an allen Koordinaten. Nach (B4) ist $\zeta=0$. Dies beweist die Injektivität der vollen Rückkehr auf $X\otimes D'$ und die Dimensionsschranke $4\dim D'\le10$. □

**hergeleitet.** Dieses Lemma ist wichtig, weil die Normierungsrichtung $v\in Z$ durchaus einige originale Zeilen identisch annullieren kann. Eine unzulässige Division durch diese Koordinaten wird ausdrücklich vermieden. Es benutzt weder die Konstanz des gesamten $R_z$ noch die Veronese-Annahme, sondern nur konstante Rückkehr auf dem lokalisierten Teil und die echten linearen Pencils.

### 3.5 Fall $\rho=6$: die vier restlichen Profile fallen

**hergeleitet.** Nach (PZ) ist $l\le10$ und $5\le q\le6$. Zunächst $l=10$: dann $10-q\le4$ erzwingt $q=6$. (VZ) hat Nullschlupf, also annulliert jedes $r\in G_z$ rechts den festen Raum $Y_0=E^Z(Z\otimes D_Z(v))$ der Dimension acht. Setze $B_0=Y_0^\perp$, Dimension zwei. Somit $G_z\subset S_Z\otimes B_0$, dessen Dimension vier ist. Wegen $\dim G_z=10-6=4$ gilt Gleichheit. $G_z$ ist konstant, folglich auch $R_z=R^c+G_z$. Dies widerspricht Ansatz 1. Beide Profile mit $l=10$ sind ausgeschlossen.

**hergeleitet.** Es bleiben $l=8,9$, jeweils $s=4,\delta=0$. Ist $q=6$, folgt wiederum $G_z\subset S_Z\otimes B_0$ mit $Y_0$ der Dimension acht. Da $D(v)\subset D_Z(v)\subset Y_0$, gilt $\dim(D(v)\cap B_0^\perp)\ge s=4$. (FR-lokal) gibt höchstens zwei. Widerspruch.

**hergeleitet.** Restfall $q=5$: Die Rückkehr auf $Z$ identifiziert konstant

$$Y=Z\otimes D_5,\qquad \dim D_5=5,\qquad D_Z(w)=w\otimes D_5$$

für generische Richtungen $w\in Z$. Hier und im Folgenden bezeichnet die letzte Gleichung den identifizierten Teilraum; $D_5=D_Z(v)$ in einem festen generischen Ausgangsrahmen. Die Identifikation ist ein Isomorphismus, denn die freie Rückkehr hat Dimension $2\cdot5=10$. Nun $g:=\dim G_z=l-5\in\{3,4\}$, und (VZ) hat Schlupf eins. Für jedes $x\in X$ ist $B_x\subset Z^*\otimes D_5^*$ von Dimension höchstens zwei; für jede generische Richtung $w\in Z$ gilt $\dim B_x|_{w\otimes D_5}\le1$. Das gilt durch Rangminoren auch für alle Richtungen über $F$.

**hergeleitet. Hilfslemma (zweidimensionaler Auswertungsraum).** Ist $B_x$ zweidimensional und hat seine Auswertung an jeder Richtung in $Z$ Rang höchstens eins, dann $B_x=Z^*\otimes F\gamma_x$ für ein Nichtnull-$\gamma_x\in D_5^*$. Beweis: Betrachte zwei unabhängige Elemente als Abbildungen $Z\to D_5^*$. Hätte eines Rang zwei, wären seine Werte an einer Basis unabhängig. Die Werte der zweiten Abbildung müssten jeweils Vielfache derselben Werte sein; Auswertung an der Summe der Basisvektoren erzwingt denselben Faktor, Widerspruch zur Unabhängigkeit. Beide haben daher Rang eins. Verschiedene Bildgeraden würden bei generischer Auswertung Rang zwei erzeugen; also ist die Bildgerade gemeinsam, und die zweidimensionale Spanne ist der ganze Raum der Abbildungen in diese Gerade. □

**hergeleitet.** Weil $g\ge3$, hat $B_x$ für generisches $x\bmod Z$ Rang zwei: andernfalls hätten die Auswertungen an zwei Ergänzungsrichtungen zusammen Rang höchstens zwei, könnten also $G_z$ nicht injektiv erfassen. Wähle zwei generische unabhängige Ergänzungsrichtungen $x,x'$. Falls die zugehörigen $\gamma_x,\gamma_{x'}$ verschiedene Geraden aufspannten, wären $B_x\cap B_{x'}=0$; dann wäre die Auswertung $r\mapsto r(x+x',-)$ auf $G_z$ injektiv (beide Summanden müssten einzeln verschwinden), also von Rang mindestens drei, unmöglich. Somit gibt es eine gemeinsame Gerade $F\gamma_z$; auch für jede andere Richtung liegt die Auswertung in $Z^*\otimes F\gamma_z$ durch Linearkombination der beiden Ergänzungsrichtungen. Also

$$G_z\subset S_Z\otimes B_z,\qquad B_z=Z^*\otimes F\gamma_z.\tag{BG}$$

**hergeleitet.** Jetzt muss $F\gamma_z$ konstant sein. Dafür unterscheiden sich die beiden Dualfälle.

**hergeleitet. Fall 2a ($D^\vee$ stabil).** $R^c$ hat Kodimension eins in $R_z$, also $G_z\cap R^c$ Dimension mindestens $g-1\ge2$. Dieser Schnitt ist ein konstanter Raum, denn er ist genau $R^c\cap(S_Z\otimes Y^*)$. Wären die Geraden $F\gamma_z$ und $F\gamma_w$ an unabhängigen Schnitten verschieden, wäre der Schnitt der beiden rechten Räume $B_z,B_w$ null, also auch der Schnitt der in (BG) angegebenen Trägerräume. Dies widerspricht dem nichtnull konstanten Teilraum. Somit ist die Gerade konstant (wieder durch Gleichheit an unabhängigen Schnitten, bzw. eindeutige Zeilenstufenform).

**hergeleitet. Fall 2b (beide nicht stabil).** Nach §3.3 ist die Ausnahmeebene $S=V_z$ konstant von Dimension zwei, also $S_Z=S$. Für jedes $t\in I_*$ gehört $a_t(z)\otimes b_t(z)$ zu $G_z$, weil es als Zeile zu $R_z$ gehört und links in $S$ liegt. Da $a_t(z)\ne0$, folgt aus (BG) $b_t(z)\in Z^*\otimes F\gamma_z$. Wäre die gemeinsame Gerade $F\gamma_z$ projektiv bewegt, müsste jede dieser linear-polynomialen rechten Zeilen die Gestalt

$$b_t(z)=\ell_t\otimes g_t(z),\quad \ell_t\in Z_k^*\setminus\{0\},$$

haben, mit einem linear-polynomialen, projektiv bewegten $g_t(z)\in D_5^*$, das dieselbe projektive Richtung $F\gamma_z$ hat. Begründung: In der konstanten Tensoridentifikation $Y^*=Z^*\otimes D_5^*$ hat ein linearer Pencil aus Rang-eins-Matrizen an beiden Koeffizienten Rang höchstens eins (die konstanten und führenden 2er-Minorenkoeffizienten verschwinden). Ist die rechte Richtung bewegt, sind beide Koeffizienten nichtnull und ihre rechten Faktoren unabhängig. Dann müssen die linken Faktoren proportional sein, sonst hätte der Pencil generisch Rang zwei. Damit ist der linke Faktor konstant. Alle $g_t(z)$ sind konstante Vielfache eines festen bewegten linearen Pencils $g(z)$, nach dem Proportionalitätslemma für lineare Zeilen. Absorbiert man die Konstanten in $\ell_t$, gilt $b_t(z)=\ell_t\otimes g(z)$ für ganz $I_*$. Wähle über $F$ eine Abbildung $T_D:D_5\to D_5$ mit $gT_D=\dot g$ und setze $T=I_Z\otimes T_D$ auf $Y$. Dann $\dot b_t=b_t\circ T$ auf allen Ausnahmeindizes. Die **zweite** Paarung in (F) liefert für jeden auf $I_*$ getragenen $h^\vee$ die Nullform $\phi(x,y)=-\langle h^\vee,q_x b(Ty)\rangle=0$ wegen $h^\vee\perp P$. Das widerspricht $H_I^\vee\ne0$. Also ist auch hier die Gerade konstant. Diese Stelle benutzt ausdrücklich die rechte Ableitungsfamilie; eine bloße Dimensionstabelle der Sternabbildungen genügt nicht.

**hergeleitet.** Mit konstantem $\gamma$ ist in (BG) der Raum $B=Z^*\otimes k\gamma$ konstant. In der Identifikation $Y=Z\otimes D_5$ hat $D_Z(v)\cap B^\perp=v\otimes\ker\gamma$ Dimension vier. Der volle Kern $D(v)\subset D_Z(v)$ hat mindestens Dimension $s=4$. Somit hat $D(v)\cap B^\perp$ mindestens Dimension $4+4-5=3$. (FR-lokal) liefert höchstens zwei. Widerspruch. Damit fallen die letzten beiden Profile mit $\rho=6$ auch bei $q=5$.

**hergeleitet — ENDE DES TEILAUSSCHLUSSES.** Sämtliche vier nach (PZ) verbleibenden $\rho=6$-Fünftupel sind ausgeschlossen. Dies schließt insgesamt 73 der 75 Schlupf-eins-Fünftupel aus, in allen drei Defektfällen bzw. im letzten Fall mit der angegebenen Restliste. Alle Schritte sind charakteristikfrei, insbesondere das Hilfslemma über Rang-eins-Pencils, die Rangvariation und die lokalisierte Rückkehr. Es wurde nirgends durch 2 geteilt.

### 3.6 Rest bei $\rho=7$ und genauer Abbruchpunkt

**hergeleitet.** Für beide verbliebenen Profile gilt $s=3,\delta=0$, $l=11$ oder 12. Auch hier muss für die konstante zweidimensionale Scheibe $q\in\{5,6\}$ gelten: Wäre $q=7=\rho$, so hätte (VZ) Nullschlupf, also $G_z\subset S_Z\otimes Y_0^\perp$ für den konstanten Rückkehrraum $Y_0$ von Dimension $2(10-7)=6$. Der volle Kern $D(v)$ liegt in $D_Z(v)\subset Y_0$ und hat mindestens Dimension drei; (FR-lokal) widerspricht dem.

**offen.** Für $q=6$ beträgt der Variationsverlust $\rho-q=1$, und $Y_0$ hat Dimension acht. Die Schranke $\dim B_x|_{D_Z(v)}\le1$ lässt neben dem festen Annulator $Y_0^\perp$ zusätzliche rechte Formen zu. Selbst wenn man eine gemeinsame konstante Gerade für den verbleibenden rechten Anteil erzwingt, ergäbe das zunächst nur einen Schnitt des vollen Kerns mit einem konstanten Annulator von Dimension mindestens zwei, nicht drei. Für $q=5$ beträgt der Variationsverlust zwei; das Rang-eins-Auswertungslemma aus §3.5 ist dann nicht anwendbar. Die Bedingungen $g=l-q$ sind bei $(q,l)=(5,11),(5,12),(6,11),(6,12)$ mit (PZ) vereinbar. Es fehlt ein Ausschluss dieser nichtkonstanten Träger bzw. ein stärkerer lokalisierter Rückkehrschluss. Kein Gegenbeispiel zur vollständigen Brent-Struktur konstruiert. Die zwei Fünftupel sind keine Modelle und kein Nachweis der Verträglichkeit.

**offen.** Damit ist die Abbruchregel erreicht. Ansatz 1 hat die beiden Multiplikationsdefekte vollständig erledigt. Ansatz 2 hat die Dualdefektklasse bis auf zwei Profile reduziert. Keine dritte Methode und keine Rechnung nach Zerlegungen.

## 4. Was von (KON), (ROOT), (FR), (SV), (STR), (Q20), (PL) trägt

**hergeleitet.** Übersicht, jeweils relativ zu den angegebenen Voraussetzungen:

| Schritt | $\eta_1=1$ oder $\eta_2=1$ | $\Delta=1$ |
|---|---|---|
| (KON) | unverändert, weil $H^\vee$ stabil | bei stabilem $H^\vee$ unverändert; sonst nur (CS)/(Z2) bewiesen |
| (ROOT) | unverändert | exakt auf konstanter linker Scheibe; global nicht aus einem nichtkonstanten $R_z$ ableitbar |
| (FR) | unverändert, $s\le2$ | (FR-V), und volle Injektion auf dem lokalisierten Kern in (FR-lokal) |
| (SV) | unverändert | unverändert auf konstanter Scheibe; für den vollen Stern stattdessen (VAR)/(VZ) mit Rangverlust $\rho-q$ |
| (STR) | unverändert | auf konstanter Scheibe der Dimension mindestens drei strikt; für Dimension zwei nur nichtstrikte Schranke nötig und bewiesen |
| (Q20) | die Voraussetzungen der früheren Herleitung würden bei $s=2$ weiter tragen, aber der Widerspruch tritt früher ein | kein allgemeiner Transfer: die Konstanz der quadratischen Relationsräume der vollen Rückkehr fehlt |
| (PL) | rein polynomiales Lemma bleibt gültig, nicht nötig | als Polynomlemma unverändert; die vorausgesetzte volle Identifikation eines 20-dimensionalen Quadrikenraums und das zugehörige kleine Koszul-Budget sind im Restfall nicht erzwungen |

**hergeleitet.** Insbesondere darf man (Q20) nicht allein deshalb um eine Dimension schwächen, weil der Dualspalt eins ist. Der alte Beweis setzt eine konstante Relation in $\operatorname{Sym}^2 X\otimes D$ und konstante volle Rückkehr voraus, um den bewegten Anteil beim Ableiten zu kontrollieren; in Charakteristik zwei setzt er zusätzlich die volle Spannung der alternierenden Funktionale auf zwei freien Kernvektoren voraus. Diese Eingänge sind in den beiden Restprofilen nicht etabliert. (PL) allein ersetzt sie nicht. Der neue Beweis umgeht beide Schritte für die ausgeschlossenen Profile.

## 5. Exakter Abgleich des alten Profilfilters

**übernommen (Quelle: Moonshot 4210 §5).** Der nachstehende Filter ist der dortige (mit $D_0=0$) und wird nur als Liste notwendiger Bedingungen benutzt. Die zusätzlichen Tests in den letzten Zeilen stammen aus §3.2 und §3.5 dieses Berichts. Keine numerische Suche nach Verfahren. Python 3, Ganzzahlarithmetik, ohne Zufall.

```python
from collections import Counter
P=[]
for rho in range(3,9):
 for delta in range(4):
  for k in range(5,11):
   s=10-k;j=k-rho;p=5 if s>=2 else 3 if s==1 else 0
   if not (delta<=2*j and j<=2*delta):continue
   for l in range(rho,min(12,3*rho-max(delta,j))+1):
    q=l-rho
    if delta==1 and s>=2 and q>2*rho-4:continue
    for h in range(2*rho+delta,min(l+6,3*k,4*k-10)+1):
     ts=[t for t in range(rho-max(0,j-delta)+1)
         if q<=2*t and h>=2*rho+delta+t
         and 2*q<=3*t+k-p and p<=3*(k-t)
         and (delta!=1 or t<=rho-1)]
     if ts:P.append((rho,l,h,delta,s))
print('slack',sorted(Counter(l+6-h for r,l,h,d,s in P).items()))
P1=[p for p in P if p[1]+5==p[2]]
print('slack 1 by rho', sorted(Counter(p[0] for p in P1).items()))
P2=[p for p in P1 if p[0]>=6]
print('rho >= 6',len(P2))
P3=[p for p in P2 if p[1]<=5*p[0]-20]
print('pair bound',len(P3),P3)
P4=[p for p in P3 if p[0]!=6]
print('remaining after rho=6 exclusion',len(P4),P4)
```

**hergeleitet.** Unveränderte Rohausgabe:

```text
slack [(0, 139), (1, 75), (2, 24)]
slack 1 by rho [(3, 16), (4, 22), (5, 24), (6, 11), (7, 2)]
rho >= 6 13
pair bound 6 [(6, 8, 13, 0, 4), (6, 9, 14, 0, 4), (6, 10, 15, 1, 3), (6, 10, 15, 1, 2), (7, 11, 16, 0, 3), (7, 12, 17, 0, 3)]
remaining after rho=6 exclusion 2 [(7, 11, 16, 0, 3), (7, 12, 17, 0, 3)]
```

**hergeleitet.** Die 75 Profile werden im letzten Defektfall erst auf 13 ($\rho\ge6$), dann sechs ($l\le5\rho-20$), schließlich zwei reduziert. Beide anderen Defektfälle haben unabhängig von der Profilzählung einen vollständigen algebraischen Ausschluss. Der Rest sind Fünftupel, nicht gewichtete Fälle oder realisierte Büschel.

## 6. Prüfpflicht und Status

**offen.** Für die Gegenlesung besonders wichtig: (i) (ROOT-V)/(FR-V) bei der Einschränkung auf eine spezielle linke Scheibe, insbesondere das Weglassen identisch verschwindender linker Zeilen und die unveränderte gemischte Ausgabe; (ii) Konstanz des linken Trägers (CS) bei beiden nichtstabilen Dualräumen, das Polargument bei $S=0$ und die Ausnahmeformel bei $\dim S=1$; (iii) Rangvariation (VAR), die generische Maximalrangschranke für spezielle Normierungsrichtungen und die beiden direkten Rückkehrbilder in (PZ); (iv) (FR-lokal), insbesondere die ursprünglichen Zeilen mit $a_t(v)=0$ und die Konstanz von $D'$, $E$ und des eingeschränkten Syzygienraums; (v) das Auswertungslemma und (BG) bei $q=5,\rho=6$, samt rechter Ableitung auf der Ausnahmefaser. Diese Punkte sind nicht unabhängig gegengelesen. Die Gegenlesung des gesättigten Berichts lag am Lesestand nicht vor, DS/SB und der stabile ZS-Schluss dagegen schon. Die älteren Profilfilter und die untere Schranke 62 werden aus den Repo-Eingängen übernommen; kein eigener Lean-Build und keine neue formale Prüfung. Keine Behauptung, alle Profile mit $\upsilon\le1$ seien ausgeschlossen. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.
