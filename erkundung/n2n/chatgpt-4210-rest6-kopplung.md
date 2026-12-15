Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨4,2,10⟩ bei Länge 62: Ausschluss der sechs Restprofile durch gekoppelte Konduktoren

## 0. Ergebnis zuerst

**hergeleitet.** Alle sechs im Auftrag genannten Restprofile $(\rho,l,h,\delta,s)$ sind über jedem Körper ausgeschlossen, sofern die angegebenen Profilwerte und die Sättigung $\Delta=2$, $\eta_1=\eta_2=0$ gelten. Der Beweis benötigt weder die Komplementarität der Pencilebenen noch die Kreuzkernschranke (KT) noch eine Annahme über $\gamma$.

| Profil | Ergebnis | Ausschluss |
|---|---|---|
| (4,6,10,1,4) | ausgeschlossen | Konduktorkette bis $E_4$, Kneser |
| (4,7,11,1,4) | ausgeschlossen | erster Rückkehrschritt |
| (5,9,13,1,3) | ausgeschlossen | Konduktorkette bis $E_3$, Koordinatenargument |
| (5,10,14,1,3) | ausgeschlossen | erster Rückkehrschritt |
| (5,10,14,1,4) | ausgeschlossen | Klassifikation der Kernlinien, dann Rückkehr bzw. Eigenvektor |
| (6,12,16,1,2) | ausgeschlossen | Konduktorkette bis $E_3$, Kneser; für beide $\gamma$ |

**hergeleitet. Verbleibende Profile aus der Auftragsliste: keine.** Die entscheidende neue Brücke ist die exakte Berechnung des ersten Konduktors auf einer Dreiebene unter Ausnutzung der beiden Sättigungen. Der zweite Konduktor wird dadurch auf einer um eine Dimension erweiterten Eingabeseite festgelegt. Kommutativität koppelt danach die Rückkehrabbildungen einer ganzen Konduktorkette. Diese Rechnung endet in tatsächlichen Widersprüchen zu (SN), nicht nur in einer zusätzlichen numerischen Schranke.

**offen.** Dies ist noch kein unabhängig geprüfter Beweis von $R_K(\langle4,2,10\rangle)\ge63$. Der globale Schluss benötigt die Vollständigkeit des ursprünglichen 238er-Profilfilters und sämtliche vorangegangenen Ausschlüsse. Insbesondere sind die in der Antigravity-Gegenlesung zum Profilfilter offen gebliebenen Bedingungen 1 und 3 (Mehrkernschranke) und der vorausgehende Rest14-Bericht gesondert zu prüfen. Der vorliegende Beweis verwendet diese Bedingungen nicht zum Ausschluss der sechs konkreten Profile. Er beweist aber nicht, dass außerhalb der Auftragsliste keine weiteren Profile möglich sind. Unter den bisherigen Reduktionen wären 238 von 238 Profilen erledigt; ohne deren Absicherung ist das nur eine bedingte Bilanz. Kein Statuswechsel, kein Lean-Nachweis.

## 1. Lesestand, Quellen und Normalform

**übernommen (Quelle: Repo).** Lesestand: [`9933ab9c6e3185c20d0c4bf95b4490e94facb4a9`](https://github.com/Justus42/matmul-rank-n2m/commit/9933ab9c6e3185c20d0c4bf95b4490e94facb4a9), Merge von PR #1258 auf `main`, mit Aufnahme der Auftragsdatei. Beim ersten Abruf war der PR noch offen; nach dem Merge wurden Auftragsdatei, Rest14-Bericht und Moonshot-Datei am genannten Main-Commit verifiziert. Nur lesender Zugriff.

**übernommen (Quelle: Repo am Lesestand).** Gelesene Eingänge: [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/9933ab9c6e3185c20d0c4bf95b4490e94facb4a9/erkundung/n2n/auftrag-chatgpt-4210-rest6-kopplung.md), [Rest14](https://github.com/Justus42/matmul-rank-n2m/blob/9933ab9c6e3185c20d0c4bf95b4490e94facb4a9/erkundung/n2n/chatgpt-4210-rest14.md), insbesondere §§0, 2.6, 4; [Moonshot 4210](https://github.com/Justus42/matmul-rank-n2m/blob/9933ab9c6e3185c20d0c4bf95b4490e94facb4a9/erkundung/n2n/chatgpt-moonshot-4210.md), §§2–4 (Normalform, DS/SB, Multiplikationsbudgets); außerdem die einschlägigen Stellen von `chatgpt-4210-schlupf-zwei.md`, `opus-gegenlesung-4210-schlupf-zwei.md` und `antigravity-gegenlesung-profilfilter.md` zur Reichweite der bisherigen Reduktionen und zum linearen Kneser-Satz.

**übernommen (Quelle: Peng–Wu, CC BY 4.0).** [All-field matmul lower bounds, TeX-Quelle](https://github.com/zxcipo753/all-field-matmul-lower-bounds/blob/46e9f514059d7604095c854c0616513a5dc93d13/all-field-matmul-lower-bounds.tex), Lesestand `46e9f514059d7604095c854c0616513a5dc93d13`, insbesondere „Normalized algorithms and the two conductors“ sowie die Viererargumentation und die nachfolgenden Beispiele. Die im Auftrag genannte §7-Nummer ließ sich am abgerufenen Stand nicht als eigene Abschnittsüberschrift identifizieren; die einschlägigen Konduktor-, Vierer- und Rangargumente wurden nach den Überschriften herangezogen. Übernommen wird das Prinzip der paarweise orthogonalen Konduktorabbildungen und des Festhaltens der beim Übergang von drei auf vier Richtungen verlorenen Information. Die nachstehende Erweiterung des Eingabekodes und die Iteration sind die eigene Herleitung dieses Berichts. Die alternativ angebotene Methode über exakte kleine Tensorränge wird nicht benötigt.

**übernommen (Quelle: Moonshot 4210 §§2–4, SN/B4).** Sei eine hypothetische echte Zerlegung der Länge 62 gegeben. Wir arbeiten nach der üblichen generischen Normalisierung über einem unendlichen Erweiterungskörper $F$; falls nötig erweitern wir weiter bis zum algebraischen Abschluss. Existenz der Zerlegung, generische Ränge und die hier verwendeten Dimensionsgleichheiten bleiben bei Körpererweiterung erhalten. Alle Räume sind $F$-linear. Wir verwenden $X=F^4$, $Y=F^{10}$, $u=a(x_0)$ mit generischem Anker $x_0\in X$, wobei alle Koordinaten von $u$ ungleich null sind. Schreibe

$$q_x=a(x)/u,\qquad A=q_X\subset F^{62},\qquad q_{x_0}=1,$$
$$B=b(Y),\quad P=AB,\quad \widehat W=W\operatorname{diag}(u),\quad \mathcal K=\ker\widehat W,\quad \mathcal N=\mathcal K^\perp.$$

**übernommen (Quelle: dieselbe Normalform).** Produkte von Räumen bezeichnen den linearen Spann der komponentenweisen Produkte. Für einen Raum $J$ und einen Multiplikatorraum $M$ bezeichne $(J:M)=\{t:Mt\subseteq J\}$. Es gilt

$$\dim A=4,\quad \dim B=10,\quad \dim P=10+l,\quad P\subseteq\mathcal K,\quad \dim\mathcal K=22,\quad \dim\mathcal N=40.$$

**übernommen (Quelle: SN/B4 in den Vorarbeiten).** Die gemischten Brent-Identitäten ergeben insbesondere $P\subseteq\ker\widehat W$ und die Surjektivität von $\widehat W$ auf $X\otimes Y$. Der starke Normalisierungssatz (SN), der für die echte Zerlegung nach generischer Wahl der mittleren Richtung gilt, besagt hier:

$$a\in A\setminus\{0\},\ b\in B\setminus\{0\}\quad\Longrightarrow\quad ab\ne0.\tag{SN}$$

**hergeleitet.** Zur Reichweite von (SN): Der generische Schnitt kann für alle endlich vielen Teilmengen der Produktindizes gleichzeitig gewählt werden. Für jede Teilmenge, deren physische zweite Koeffizienten nicht den gesamten zweiten Eingaberaum aufspannen, wähle eine nichtnull zweite Eingabematrix, die von diesen Koeffizienten annulliert wird. Die mittlere Richtung wird so gewählt, dass ihre Kontraktion mit jeder dieser Matrizen nichtnull ist. Dann muss für jedes nichtnull $x$ der Träger des ersten normierten Schnittvektors die gesamte zweite Eingabe aufspannen: Andernfalls würde das Produkt der zu $x$ gehörigen Rang-eins-Eingabe mit der ausgewählten zweiten Matrix trotz nichtnull physischem Ergebnis von sämtlichen 62 Termen annulliert. Insbesondere kann ein nichtnull zweiter Schnittvektor nicht auf diesem Träger verschwinden. Dies erklärt, warum (SN) auch nach Körpererweiterung benutzt werden darf. Es wird später ausdrücklich **nicht** für die erweiterten Konduktoren anstelle von $B$ vorausgesetzt.

**übernommen (Quelle: Sternnormalform, Moonshot §§2–3).** Setze

$$D=\{y\in Y:A b(y)\subseteq B\},\quad s=\dim D,\quad U=Y/D,\quad k_U=10-s,$$
$$V=X/Fx_0,\quad L=P/B,\quad f_x:U\longrightarrow L,\quad f_x([y])=[q_x b(y)].$$

**hergeleitet.** Hier und im Folgenden kann $x\in V$ durch einen linearen Schnitt nach $X$ gehoben werden. Die Sternabbildungen hängen von dieser Hebung nicht ab. Sie besitzen gemeinsamen Kern null, ihre Bilder spannen $L$, und $\dim V=3$. Für generisches $x\in V$ gilt $\operatorname{rk} f_x=\rho$, $\dim N_x=j=k_U-\rho$ für $N_x=\ker f_x$. Die Profilzahl $\delta=1$ bedeutet $\dim f(V,N_x)=1$ für generisches $x$. Für eine Basis $x_1,x_2,x_3$ von $V$ schreiben wir $q_i=q_{x_i}$, $f_i=f_{x_i}$, $I_i=f_i(U)$.

**übernommen (Quelle: Moonshot §3).** Der Rang $h$ ist der Rang von

$$\mathcal H:U^3\to L^3,\quad (v_1,v_2,v_3)\mapsto(f_2v_1+f_3v_2,-f_1v_1+f_3v_3,-f_1v_2-f_2v_3).$$

**hergeleitet.** Dieser Rang ist basisunabhängig: Die Abbildung ist die Darstellung von $U\otimes\bigwedge^2 V\to L\otimes V$, $v\otimes(x\wedge w)\mapsto f_w(v)\otimes x-f_x(v)\otimes w$. Ebenso sind die unten verwendeten Kopplungsidentitäten basisunabhängig. Vorzeichen werden auch in Charakteristik zwei beibehalten; dort fallen Minus und Plus zusammen.

**übernommen (Quelle: Moonshot §3, DS/SB).** Der erste Konduktor und die Quotientendimension sind

$$D^\vee=(A\mathcal K)^\perp=(\mathcal N:A),\quad \dim D^\vee=10+l-\Delta=8+l,\quad \lambda=\dim(\mathcal K/P)=12-l.$$

**übernommen (Quelle: Moonshot §3, Sättigung der beiden Budgets).** Die Multiplikation liefert die surjektiven Abbildungen

$$\Theta:L^3\to AP/P,\qquad (v_i)_i\mapsto\sum_i q_i\widetilde v_i\pmod P,$$
$$A\otimes(\mathcal K/P)\to A\mathcal K/AP.$$

**hergeleitet.** Die erste ist wohldefiniert, weil $q_i B\subseteq P$; die zweite, weil $AP$ die Produkte mit $P$ enthält. Kommutativität gibt $\operatorname{im}\mathcal H\subseteq\ker\Theta$. Die beiden angenommenen Gleichheiten $\eta_1=\eta_2=0$ besagen exakt

$$\ker\Theta=\operatorname{im}\mathcal H,\qquad A\otimes(\mathcal K/P)\simeq A\mathcal K/AP.\tag{SAT}$$

**hergeleitet.** Für die erste Gleichheit vergleiche $\dim\ker\Theta=3l-\dim(AP/P)=h$; für die zweite ist die Dimension der Quelle $4\lambda=\dim(A\mathcal K/AP)$. Hier wird erstmals die volle Stärke beider Sättigungen zugleich verwendet. Die Nullfälle $\lambda=0$ und $\eta_i=0$ verlangen keine Division durch diese Zahlen.

## 2. Ansatz I: gemeinsamer Bildkern bei $j=2$

### 2.1 Die Kernbilder bilden eine feste Gerade

**hergeleitet (Lemma KL).** Angenommen $\delta=1$ und $j=2$. Dann gibt es eine feste Gerade $C\subset L$ und einen dreidimensionalen Unterraum $U_C\subset U$, auf dem der Sternraum genau $V^*\otimes C$ ist. Für generisches $x$ gilt $N_x\subset U_C$ und $f_x(U_C)=C$.

**hergeleitet (Beweis).** Identifiziere $U$ über die injektive Abbildung $v\mapsto(x\mapsto f_x(v))$ mit einem Unterraum $S\subset V^*\otimes L$. Für jedes generische $x$ definiere die Gerade $C_x=f(V,N_x)$. Die beiden Dimensionen $\dim N_x=2$ und $\dim x^\perp=2$ ergeben

$$N_x=x^\perp\otimes C_x\subset S.$$

**hergeleitet.** Sei $C'$ der Spann aller generischen $C_x$, $c=\dim C'$, und $S'=S\cap(V^*\otimes C')$. Wähle $c$ generische Richtungen $x_i$, deren Geraden $C_{x_i}$ linear unabhängig sind. Auswertung an einem generischen $w$, der zu keinem $x_i$ proportional ist, bildet die enthaltenen Räume $x_i^\perp\otimes C_{x_i}$ auf $C_{x_i}$ ab. Somit ist die Auswertung $S'\to C'$ surjektiv. Ihr Kern ist genau $N_w$, da $C_w\subset C'$. Folglich $\dim S'=c+2$. Andererseits enthält $S'$ die direkte Summe der $c$ Räume $x_i^\perp\otimes C_{x_i}$, also $2c\le c+2$ und $c\le2$.

**hergeleitet.** Wäre $c=2$, wäre $S'$ genau die direkte Summe der beiden genannten Räume. Für generisches $x$ verschieden von beiden projektiven Richtungen $x_i$ projiziert $x^\perp\otimes C_x$ auf mindestens einen nichtnull Summanden. Die Projektion müsste $x^\perp\subseteq x_i^\perp$ erfüllen, also $x$ proportional zu $x_i$ machen. Widerspruch. Daher $c=1$, $S'=V^*\otimes C'$; setze $C=C'$, $U_C=S'$. Damit ist KL bewiesen.

### 2.2 Quotient und Rang der gekoppelten Sterne

**hergeleitet.** Wir führen die folgende Rechnung etwas allgemeiner durch, damit sie auch im Sonderfall $j=1$ wiederverwendbar ist. Vorausgesetzt sei eine Gerade $C\subset L$ mit $U_C=S\cap(V^*\otimes C)$, $\dim U_C=j+1\ge2$, $N_x\subset U_C$ und $f_x(U_C)=C$ für generisches $x$. Bei $j=2$ liefert KL all dies. Bei $j=1$ wird der Anwendungsfall unten gesondert bewiesen.

**hergeleitet.** Der Quotient $U'=U/U_C$, $L'=L/C$ trägt die Sterne $f'_x$ mit generisch injektiver Auswertung: Falls $f_x(v)\in C$, subtrahiere ein Element von $U_C$ mit demselben Bild; der Rest liegt in $N_x\subset U_C$. Es gilt $\dim U'=\rho-1=:p$, $\dim L'=l-1$, und die Bilder der drei Quotientensterne spannen $L'$.

**hergeleitet.** Die Einschränkung von $\mathcal H$ auf $U_C^3$ hat Bild $C^3$. Denn die auf $U_C$ induzierten linearen Funktionale spannen einen mindestens zweidimensionalen Raum. Wähle $x_1,x_2$ so, dass $f_1,f_2$ dort unabhängig sind. Mit $v_1\in U_C$ kann man die ersten beiden Komponenten beliebig vorgeben (und die dritte ist null). Ferner kann man $x_3$ so wählen, dass $f_3$ entweder null oder von $f_1$ unabhängig ist; es gibt dann $v_2\in\ker(f_3|_{U_C})$ mit $f_1(v_2)\ne0$. Die dritte Komponente wird dadurch zusätzlich erzeugt. Die Aussage $C^3\subset\operatorname{im}\mathcal H$ ist invariant unter Basiswechsel. Insbesondere gilt für die induzierte Abbildung $\mathcal H'$:

$$\operatorname{rk}\mathcal H'=h-3.\tag{H'}$$

**hergeleitet.** Wähle nun eine generische Basis des dreidimensionalen Richtungsraums. Setze $I'_i=f'_i(U')$ und $q=l-\rho=\dim(L'/I'_1)$. Sei $d_0$ der generische Rang von $f'_2$ modulo $I'_1$ (für $f'_3$ derselbe), und $\tau$ der Rang der gestapelten Abbildung $(f'_2\bmod I'_1,f'_3\bmod I'_1)$ auf $U'$. Da alle Bilder $L'$ spannen, $q\le2d_0$; außerdem $d_0\le\tau$. Ein Tupel im Kern von $\mathcal H'$ wird durch seine dritte Komponente eindeutig bestimmt: Aus der zweiten und dritten Gleichung folgen die erste und zweite Komponente wegen der Injektivität von $f'_1$. Die dritte muss im Kern der gestapelten Abbildung liegen. Damit $\operatorname{rk}\mathcal H'\ge2p+\tau$. Zusammen:

$$\left\lceil\frac{l-\rho}{2}\right\rceil\le d_0\le\tau\le h-3-2(\rho-1)=l-2\rho+3,\tag{R3}$$

**hergeleitet.** wobei die letzte Gleichheit $h=l+4$ benutzt. Für alle sechs numerischen Profile stimmen die äußersten Grenzen in (R3) überein. Daher ist $d_0$ exakt bestimmt, und wegen $C\subseteq I_1,I_2$ gilt

$$\dim(I_1+I_2)=\rho+d_0.$$

### 2.3 Der Dreiebenen-Konduktor behält die vierte Richtung exakt

**hergeleitet.** Setze $M=\langle1,q_1,q_2\rangle\subset A$. Die erste Konduktordimension auf dieser Ebene ist $d_M=\dim(\mathcal N:M)=62-\dim(M\mathcal K)$. Aus der zweiten Sättigung in (SAT) folgt

$$M\mathcal K\cap AP=MP,\qquad \dim((M\mathcal K+AP)/AP)=3\lambda.$$

**hergeleitet.** Für die erste Gleichheit: Ein Element des Schnitts hat eine Darstellung als Bild eines Tensors in $M\otimes\mathcal K$; im Quotienten $A\otimes(\mathcal K/P)$ muss dieser Tensor null werden, da die Multiplikationsabbildung injektiv ist. Also lag er in $M\otimes P$, und das Element liegt in $MP$. Die zweite Gleichheit folgt aus derselben Injektivität. Aus der ersten Sättigung in (SAT) folgt außerdem

$$AP/MP\simeq L/(I_1+I_2).$$

**hergeleitet.** Denn in der Präsentation $AP/P=L^3/\operatorname{im}\mathcal H$ tötet die weitere Quotientierung nach $MP/P$ gerade die ersten beiden Summanden von $L^3$. In der dritten Komponente projiziert $\operatorname{im}\mathcal H$ auf $I_1+I_2$. Dies bewahrt genau die Information der vierten Richtung $q_3$; es ist keine bloße Abschätzung nach Einschränkung auf eine Dreiebene.

**hergeleitet.** Addiere beide Verluste gegenüber $A\mathcal K$. Es ergibt sich

$$\begin{aligned}
 d_M&=\dim D^\vee+\lambda+\dim(AP/MP)\\
 &=8+l+(12-l)+l-\rho-d_0\\
 &=20+l-\rho-d_0=17+\rho.\tag{DM}
\end{aligned}$$

**hergeleitet.** Die letzte Gleichheit ist der numerische Spezialfall der sechs Profile ($l-2\rho+3=d_0$). Die Rechnung (DM) benutzt beide Sättigungen und wird im $j=1$-Fall nur nach Herstellung des gemeinsamen Bildkerns verwendet.

### 2.4 Die zweite Konduktorseite ist zwingend um genau eine Dimension erweitert

**hergeleitet.** Die Gleichheit $C^3\subseteq\operatorname{im}\mathcal H=\ker\Theta$ impliziert für einen Lift $g\in P$ eines Erzeugers von $C$:

$$Ag\subseteq P.$$

**hergeleitet.** Somit enthält der erweiterte zweite Eingabekode $B_*=(P:A)$ den Raum $B+Fg$. Wegen $1\in A$ liegt $B_*$ in $P$. Setze $c_*=\dim B_*-10\ge1$. Für die Dreiebene $M$ ist $MB_*\subseteq P\subseteq\mathcal N^\perp$. Genau hier lässt sich die zweite Konduktorabbildung aus Peng–Wu auf den **erweiterten** Kode anwenden, ohne irgendeine Injektivitätsbehauptung für Produkte auf $B_*$ vorauszusetzen.

**hergeleitet (Zwei-Konduktor-Ungleichung).** Schreibe $Z_M=(B_*:M)$ und $z_M=\dim Z_M$. Dann

$$d_M+z_M\ge3(40+\dim B_*)-2\cdot62=26+3c_*.\tag{PW*}$$

**hergeleitet (Beweis).** Die Quotienten $J=\mathcal N^\perp/B_*$ und $J^\vee=B_*^\perp/\mathcal N$ sind über das gewöhnliche Koordinatenskalarprodukt perfekt gepaart, beide der Dimension $62-40-\dim B_*$. Die beiden gestapelten Abbildungen

$$B_*\to J^2,\quad t\mapsto(q_1t,q_2t)\bmod B_*,$$
$$\mathcal N\to(J^\vee)^2,\quad n\mapsto(q_1n,q_2n)\bmod\mathcal N$$

**hergeleitet.** sind wohldefiniert, weil $MB_*\perp\mathcal N$. Ihre Kerne sind $Z_M$ bzw. $(\mathcal N:M)$. Ihre Bilder sind bezüglich der perfekten Kreuzpaarung $(u_1,u_2),(v_1,v_2)\mapsto\langle u_1,v_2\rangle-\langle u_2,v_1\rangle$ orthogonal: der Wert ist $\langle q_1t,q_2n\rangle-\langle q_2t,q_1n\rangle=0$ durch Kommutativität. Also ist die Summe der beiden Ränge höchstens $2\dim J$. Einsetzen ergibt (PW*), auch in Charakteristik zwei. Dies ist die algebraische Konduktor-Dimensionssumme von Peng–Wu, angewandt auf den neuen Kode $B_*$.

**hergeleitet.** Für generisches $x$ setze $Z_x=\{t\in B_*:q_xt\in B_*\}$. Die Dimension von $Z_x\cap B$ ist höchstens $10-\rho+c_*$: sie ist die Dimension des Urbilds von $B_*/B\subseteq L$ unter dem Stern auf $B$, dessen Rang $\rho$ ist. Da $B$ Kodimension $c_*$ in $B_*$ besitzt, folgt für generische $M$:

$$z_M\le\dim Z_x\le10-\rho+2c_*.$$

**hergeleitet.** Zusammen mit (DM) und (PW*) folgt $26+3c_*\le27+2c_*$, also $c_*\le1$. Damit herrscht Gleichheit in allen diesen Schritten. Insbesondere

$$E_0:=B_*=B+Fg,\qquad \dim E_0=11,\qquad z_M=12-\rho=:n.\tag{E0}$$

**hergeleitet.** Hieraus folgt mehr als eine Dimensionsschranke: Für ein generisches Paar $x,w$ ist $Z_{\langle1,q_x,q_w\rangle}=Z_x\cap Z_w$ von Dimension $n$, und beide einzelnen Räume haben Dimension höchstens $n$. Sie sind deshalb gleich. Wähle ein generisches $x$ mit dichter offener Menge zulässiger $w$ (dies folgt aus der Offenheit der verwendeten Rangbedingungen, alternativ rechne über unabhängigen generischen Variablen). Für jedes $t\in Z_x$ gilt $q_wt\in E_0$ auf dieser dichten Menge und durch Linearität in $w$ für alle $w$. Somit

$$E_1:=(E_0:A)=Z_x,\qquad \dim E_1=n=12-\rho.\tag{E1}$$

**hergeleitet.** Weil $E_0/B=C$ und $C\subseteq I_x$, hat $E_1\cap B=Z_x\cap B$ Dimension genau $11-\rho=n-1$. Also ist $E_1$ nicht in $B$ enthalten, $E_0=B+E_1$, und $E_0/E_1$ ist kanonisch der Quotient von $B$ nach dem Urbild von $U_C$ in $B$. Das ist $U'$ (mittels $b$). Die Abbildungen von $E_0/E_1$ nach $P/E_0=L'$ durch Multiplikation mit $q_i$ sind unter diesen Identifikationen exakt $f'_i$.

### 2.5 Die gekoppelten Rückkehrabbildungen der ganzen Konduktorkette

**hergeleitet.** Setze $E_{-1}=P$ und iteriere $E_{i+1}=(E_i:A)$ für $i\ge0$. Dabei ist bereits $E_0=(P:A)$. Wegen $1\in A$ gilt $E_{i+1}\subseteq E_i$, und $AE_{i+1}\subseteq E_i$. Insbesondere liegen alle $E_i$ für $i\ge0$ im Raum $E_0$, in dem $B$ Kodimension eins hat. Außerdem $AE_0=P$, weil $B\subseteq E_0$ und $AB=P$.

**hergeleitet.** Definiere $V_i=E_{i-1}/E_i$ für $i\ge0$. Für $i\ge1$ gibt es Multiplikationsabbildungen

$$g_{j,i}:V_i\longrightarrow V_{i-1},\qquad [t]\longmapsto[q_jt],\quad j=1,2,3.$$

**hergeleitet.** Die Wohldefiniertheit folgt aus $AE_i\subseteq E_{i-1}$. Die drei Abbildungen besitzen gemeinsamen Kern null: Wer von allen $q_j$ in $E_{i-1}$ geschickt wird und bereits in $E_{i-1}$ liegt, gehört zu $E_i$. Die Summe ihrer Bilder ist $(AE_{i-1})/E_{i-1}$ als Unterraum von $V_{i-1}$, wobei die Multiplikation mit $1$ im Quotienten ohnehin null ist. Für $t\in E_i$ definiere Rückkehrabbildungen $G_j(t)=q_jt\bmod E_i\in V_i$. Die Kommutativität der Multiplikation ergibt exakt

$$g_{j,i}G_k(t)=g_{k,i}G_j(t)\qquad(1\le j,k\le3).\tag{KR}$$

**hergeleitet.** Der gemeinsame Kern der $G_j$ ist $E_{i+1}$. Bezeichne den Raum der Lösungstupel $(G_1,G_2,G_3)\in V_i^3$ von (KR) mit $\mathcal S_i$. Dann gilt

$$\dim E_i-\dim E_{i+1}\le\dim\mathcal S_i.\tag{KQ}$$

**hergeleitet.** Der Lösungsraum $\mathcal S_i$ ist isomorph zum Kern der schiefsymmetrischen Abbildung $\mathcal H(g_{1,i},g_{2,i},g_{3,i})$ mittels $(G_1,G_2,G_3)\mapsto(G_3,-G_2,G_1)$. Ist $g_{1,i}$ injektiv, so bestimmt $G_1$ das ganze Lösungstupel. Dann $\dim\mathcal S_i\le\dim V_i$. Falls zudem eines der Bilder $\operatorname{im}g_{j,i}$ nicht in $\operatorname{im}g_{1,i}$ enthalten ist, muss $G_1$ in dem echten Unterraum $g_{j,i}^{-1}(\operatorname{im}g_{1,i})$ liegen; folglich $\dim\mathcal S_i\le\dim V_i-1$.

**hergeleitet (Wachstumslemma W).** Für jeden nichtnull Unterraum $B'\subseteq B$ gilt aufgrund (SN)

$$\dim AB'\ge\dim A+\dim B'-1=3+\dim B'.$$

**hergeleitet (Beweis des allgemeinen no-zero-pair-Wachstums).** Für zwei nichtnull Räume mit der Eigenschaft, dass jedes Produkt zweier nichtnull Elemente nichtnull ist, wähle eine Koordinate, an der ein Produkt nichtnull ist. Die dort verschwindenden Elemente des ersten Raums bilden eine Hyperebene; der Spann ihrer Produkte mit dem zweiten Raum liegt im Kern der Koordinatenauswertung auf dem vollen Produktraum. Induktion über die erste Raumdimension und der mindestens eindimensionale zusätzliche Auswertungsrang geben die Behauptung. Bei erster Raumdimension eins ist Multiplikation mit einem Erzeuger injektiv. Dies ist das elementare Wachstumsargument bei Peng–Wu, hier ausschließlich für Unterräume der echten Eingabeseite $B$ eingesetzt.

**hergeleitet.** Ist $d=\dim E_{i+1}\ge2$ (für $i\ge0$), so gilt $\dim(E_{i+1}\cap B)\ge d-1\ge1$. Da $A(E_{i+1}\cap B)\subseteq E_i$, ergibt W

$$\dim E_i\ge d+2,\quad\text{also}\quad\dim E_{i+1}\le\dim E_i-2.\tag{W2}$$

**hergeleitet.** Bei Gleichheit in (W2) ist $\dim(E_{i+1}\cap B)=d-1$ und $A(E_{i+1}\cap B)=E_i$, insbesondere $AE_{i+1}=E_i$. Wichtig: (SN) wurde nicht auf $E_{i+1}$ außerhalb von $B$ übertragen.

### 2.6 Der erste Rückkehrschritt erledigt die Fast-Gleichheitsfälle

**hergeleitet.** Für $i=1$ sind die Abbildungen $g_{j,1}$ gemäß §2.4 genau die Quotientensterne $f'_j$. Aus (H') und (KQ) folgt

$$\dim E_2\ge n-\bigl(3(\rho-1)-(h-3)\bigr)=n-\kappa,\qquad\kappa:=3\rho-h.\tag{R2}$$

**hergeleitet.** Die maßgeblichen Werte stehen in der folgenden Tabelle. Die Zeile mit $j=1$ gilt vorerst nur für den gemeinsamen Geradenfall, der in Ansatz II nachgereicht wird.

| $(\rho,l,h,\delta,s)$ | $j$ | $l-\rho$ | $d_0$ | $d_M$ | $n$ | $\kappa$ |
|---|---:|---:|---:|---:|---:|---:|
| (4,6,10,1,4) | 2 | 2 | 1 | 21 | 8 | 2 |
| (4,7,11,1,4) | 2 | 3 | 2 | 21 | 8 | 1 |
| (5,9,13,1,3) | 2 | 4 | 2 | 22 | 7 | 2 |
| (5,10,14,1,3) | 2 | 5 | 3 | 22 | 7 | 1 |
| (5,10,14,1,4) | 1 | 5 | 3 | 22 | 7 | 1 |
| (6,12,16,1,2) | 2 | 6 | 3 | 23 | 6 | 2 |

**hergeleitet.** Bei $\kappa=1$ ist $\dim E_2\ge n-1\ge2$, im Widerspruch zu (W2) für $i=1$, wonach $\dim E_2\le n-2$. Damit fallen $(4,7,11,1,4)$ und $(5,10,14,1,3)$ bereits vollständig. Für $(5,10,14,1,4)$ wird in §3 derselbe Schluss im gemeinsamen Geradenfall gelten. Die Argumentation benötigt nicht die Klassifikation aus (KT) und auch keine Annahme über $\gamma$.

### 2.7 Der zweite Rückkehrschritt erzwingt wiederum Gleichheit

**hergeleitet.** In den drei verbleibenden Fällen mit $\kappa=2$ ergibt (R2) zusammen mit (W2):

$$\dim E_2=n-2\ge4,\qquad\dim(E_2\cap B)=n-3,\qquad AE_2=E_1.\tag{E2}$$

**hergeleitet (Rang-eins-Beobachtung).** Ein linearer Raum von Abbildungen, deren Rang höchstens eins ist, hat entweder eine gemeinsame Bildgerade oder einen gemeinsamen Kern von Kodimension höchstens eins. Für den Nullraum gilt dies trivial. Andernfalls schreibe eine nichtnull Abbildung als $v\otimes\phi$. Jede weitere nichtnull Abbildung muss mit dieser einen Faktor proportional teilen, denn bei Unabhängigkeit beider Faktoren hätte die Summe Rang zwei. Gäbe es sowohl eine Abbildung, die nur den Bildfaktor teilt, als auch eine, die nur den Funktionalfaktor teilt, hätte deren Summe Rang zwei. Also gilt die behauptete gemeinsame Faktorbedingung. Dies benötigt keine Charakteristikannahme.

**hergeleitet.** Bei $i=2$ hat $V_2=E_1/E_2$ Dimension zwei. Die Abbildungen $g_{j,2}$ besitzen gemeinsamen Kern null. Ihre Bilder spannen $AE_1/E_1$, einen Raum von Dimension mindestens zwei: Aus $\dim(E_1\cap B)=n-1$ und W folgt $\dim AE_1\ge n+2$. Somit kann nach der Rang-eins-Beobachtung der gesamte lineare Sternraum auf $V_2$ nicht aus Abbildungen vom Rang höchstens eins bestehen. Eine generische Richtungsabbildung ist injektiv. Wegen der Basisunabhängigkeit von (KR) dürfen wir diese als $g_{1,2}$ wählen.

**hergeleitet.** Wäre $\dim(AE_1/E_1)>2$, läge eines der Bilder nicht in $\operatorname{im}g_{1,2}$. Die Zusatzfeststellung in §2.5 ergäbe $\dim\mathcal S_2\le1$, also $\dim E_3\ge\dim E_2-1\ge3$, im Widerspruch zu (W2). Es gilt folglich $\dim(AE_1/E_1)=2$. Jedenfalls ist $\dim\mathcal S_2\le2$, so dass $\dim E_3\ge n-4\ge2$. Wieder ergibt (W2) Gleichheit:

$$\dim E_3=n-4,\qquad\dim(E_3\cap B)=n-5,\qquad AE_3=E_2.\tag{E3}$$

### 2.8 Ein lokaler Kneser-Ausschluss in Kodimension eins

**übernommen (Quelle: Mirandola–Zémor, Theorem 3.3, wie in `chatgpt-4210-schlupf-zwei.md` und der Opus-Gegenlesung verwendet).** Der lineare Kneser-Satz für den koordinatenweisen Produktraum $UV$ über einem Körper besagt

$$\dim(UV)\ge\dim U+\dim V-\dim\operatorname{St}(UV),$$

**übernommen (Quelle: dieselbe).** wobei $\operatorname{St}(T)=\{a:aT\subseteq T\}$ der multiplikative Stabilisator in der Koordinatenalgebra ist. Vgl. [Mirandola–Zémor, arXiv:1501.06419v2](https://arxiv.org/abs/1501.06419v2). Der Satz ist hier ein bereits eingeführter externer Beweiseingang, kein neu beanspruchtes Resultat. Er wird nicht für Produkte in einem Quotientenring ohne Nachweis der Hypothesen eingesetzt, sondern nur in endlichen direkten Produkten des Körpers $F$.

**hergeleitet (Lemma K7).** Sei $E_0$ ein Raum mit $B\subseteq E_0$, $\dim E_0/B=1$ und (SN) für $A\times B$, $1\in A$, $\dim A=4$. Für jedes $b\in B\setminus\{0\}$ mit $A^2b\subseteq E_0$ gilt

$$\dim A^2b\ge7.\tag{K7}$$

**hergeleitet (Beweis).** Beschränke die Koordinatenalgebra auf den Träger $S=\operatorname{supp}b$. Sei $A_S$ die Restriktion von $A$ auf diese Koordinaten. Wegen (SN) ist die Restriktion injektiv, also $\dim A_S=4$. Setze $T=A_S^2$; Multiplikation mit $b$ und Nullfortsetzung außerhalb von $S$ identifiziert $T$ mit $A^2b\subseteq E_0$. Insbesondere $1_S\in T$. Angenommen, $\dim T\le6$. Der lineare Kneser-Satz erzwingt $\dim\operatorname{St}(T)\ge8-\dim T\ge2$.

**hergeleitet.** Der Stabilisator ist eine unitale Unteralgebra von $F^S$. Jede solche Unteralgebra ist ein Produkt von Skalarkörpern auf einer Partition von $S$: Zwei Koordinaten sind äquivalent, wenn ihre Auswertung auf der Unteralgebra übereinstimmt; über dem unendlichen Körper trennt eine generische Linearkombination die verschiedenen Äquivalenzklassen. Polynominterpolation in diesem Element erzeugt sämtliche Klassenindikatoren. Umgekehrt sind die Elemente per Definition auf jeder Klasse konstant. Damit hat die Stabilisatorpartition hier mindestens zwei Blöcke.

**hergeleitet.** Für jeden Block $I$ ist seine Indikatorfunktion im Stabilisator, daher zerfällt $T$ als direkte Summe der blockgestützten Räume $T_I=A_I^2$ (hier $A_I=A|_I$; Nullfortsetzung bei Einbettung in $F^S$). Jeder $T_I$ besitzt nur den skalaren Stabilisator innerhalb $F^I$, weil ein weiterer Stabilisator, durch null fortgesetzt, $T$ stabilisieren und die Definition der Partition verletzen würde. Der lineare Kneser-Satz auf dem Block ergibt $\dim T_I\ge2\dim A_I-1$. Insbesondere muss $\dim A_I\le3$ gelten, denn $\dim T_I\le6$.

**hergeleitet.** Der Raum $bT_I$ ist als blockgestützter Teilraum in $A^2b\subseteq E_0$ enthalten. Falls $\dim T_I\ge2$, enthält $bT_I$ wegen $\dim E_0/B=1$ ein nichtnull Element $b'\in B$ mit Träger in $I$. Weil $\dim A_I<4$, gibt es ein nichtnull $a\in A$ mit $a|_I=0$. Das ergibt $ab'=0$, Widerspruch zu (SN). Jeder $T_I$ muss somit eindimensional sein; er ist nichtnull wegen $1_I\in T_I$. Auch $\dim A_I=1$.

**hergeleitet.** Wähle nun zwei verschiedene Blöcke $I,J$. Der zweidimensionale Raum $bT_I\oplus bT_J\subseteq E_0$ trifft wieder $B$ nichttrivial. Die Restriktion von $A$ auf $I\cup J$ hat Rang höchstens $\dim A_I+\dim A_J=2<4$. Wieder existiert ein nichtnull $a\in A$, das jedes auf diesen beiden Blöcken gestützte Element annulliert. Erneuter Widerspruch zu (SN). Damit ist $\dim T\ge7$ und K7 bewiesen. Man beachte, dass an keiner Stelle die Produkte innerhalb von $A_S\times A_S$ als nullteilerfrei vorausgesetzt wurden.

### 2.9 Die drei verbleibenden Zweikernprofile fallen

**hergeleitet. Fall $(6,12,16,1,2)$.** Hier $n=6$ und $\dim E_3=2$, $\dim(E_3\cap B)=1$. Wähle $b\ne0$ in diesem Schnitt. Aus den Konduktorinklusionen folgt $A^2b\subseteq E_1\subseteq E_0$. Aber $\dim E_1=6$, im Widerspruch zu (K7). Damit ist das Profil ausgeschlossen, auch für $\gamma=1$, denn der Beweis benutzte nur die beiden Sättigungen und $\Delta=2$.

**hergeleitet. Fall $(5,9,13,1,3)$.** Hier $n=7$, $\dim E_3=3$ und $\dim(E_3\cap B)=2$. Für jedes nichtnull $b\in E_3\cap B$ gilt $A^2b\subseteq E_1$ mit $\dim E_1=7$. Also ist $A^2b=E_1$ nach (K7). Wähle eine Koordinate, an der $E_1$ nicht vollständig verschwindet. Im zweidimensionalen Raum $E_3\cap B$ existiert ein nichtnull $b$ mit verschwindender Auswertung an dieser Koordinate. Dann verschwindet der gesamte Raum $A^2b$ an dieser Koordinate, im Widerspruch zu $A^2b=E_1$. Das Profil fällt.

**hergeleitet. Fall $(4,6,10,1,4)$.** Hier $n=8$, $\dim E_2=6$, $\dim E_3=4$. Führe die Rückkehrrechnung einmal weiter. Bei $i=3$ ist $V_3=E_2/E_3$ zweidimensional; die Bilder der drei Abbildungen spannen $AE_2/E_2=E_1/E_2$, ebenfalls zweidimensional. Der gemeinsame Kern ist null. Die Rang-eins-Beobachtung in §2.7 liefert wieder eine injektive generische Richtungsabbildung; damit $\dim\mathcal S_3\le2$ und $\dim E_4\ge2$. (W2) erzwingt $\dim E_4=2$ und $\dim(E_4\cap B)=1$. Wähle $b\ne0$ im Schnitt. Dann $A^2b\subseteq E_2$ mit $\dim E_2=6$, im Widerspruch zu (K7). Die erzwungene Konduktorkette hat hier die Dimensionen $11,8,6,4,2$. Das Profil fällt.

**hergeleitet.** Ansatz I erledigt damit alle fünf Profile mit $j=2$. Die drei tieferen Widersprüche beruhen nicht auf einer erneuten Profilfilterung, sondern auf der Struktur der tatsächlichen Koordinatenmultiplikation und dem Rückkehrzwang. Der ursprüngliche zweite Konduktor $D$ bleibt dabei vorhanden; die zusätzliche Dimension von $E_0$ darf nicht als Teil der physischen Eingabe behandelt werden.

## 3. Ansatz II: das einzige Einkernprofil $(5,10,14,1,4)$

**hergeleitet.** Hier sind $\rho=5$, $l=10$, $h=14$, $s=4$, $k_U=6$, $j=1$ und $\delta=1$. Die Klassifikation aus §2.1 ist bei $j=1$ nicht unmittelbar anwendbar, weil der generische Kern nur eine Gerade und nicht die ganze Hyperebene im Richtungsdual ist. Wir bestimmen stattdessen ihren Spann.

### 3.1 Die Familie der generischen Kernlinien hat nur zwei Möglichkeiten

**hergeleitet.** Verwende wieder $S\subseteq V^*\otimes L$ als injektive Darstellung von $U$. Für generisches $x\in V$ ist die Kernlinie von einem reinen Tensor $\phi_x\otimes c_x$ erzeugt, wobei $\phi_x(x)=0$ und $c_x\ne0$ die Bildgerade von $f(V,N_x)$ erzeugt. Setze $C'=\langle c_x:x\text{ generisch}\rangle$, $c=\dim C'$, und $S_0=\langle N_x:x\text{ generisch}\rangle$. Dann

$$S_0=S\cap(V^*\otimes C'),\qquad\dim S_0=c+1.\tag{SL}$$

**hergeleitet (Beweis).** Wähle endlich viele Kernlinien, deren zweite Faktoren $C'$ aufspannen. Auswertung an einem generischen $w$, für den die zugehörigen ersten Faktoren nicht verschwinden, ist auf $S_0$ surjektiv nach $C'$. Ihr Kern ist genau $N_w$, weil $S_0\subseteq S$ und $N_w\subseteq S_0$. Folglich $\dim S_0=c+1$. Dieselbe Rechnung gilt für $S\cap(V^*\otimes C')$, das $S_0$ enthält. Damit (SL).

**hergeleitet.** Die Projektivfamilie der generischen Kernlinien ist irreduzibel im Sinne ihres Zariski-Abschlusses: Auf einer nichtleeren offenen Menge des irreduziblen Richtungsraums wird der eindimensionale Kern durch die Minoren einer Matrix rational beschrieben. Wähle eine Basis von $S_0$ aus $c+1$ solchen reinen Kerntensoren $p_i\otimes d_i$. Weil die Familie $S_0$ aufspannt und ihr Abschluss irreduzibel ist, gibt es einen Kerntensor der Familie, dessen Koordinaten in dieser Basis sämtlich nichtnull sind. Andernfalls wäre die Familie in der Vereinigung der endlich vielen Koordinatenhyperebenen enthalten, also in einer einzelnen Hyperebene, im Widerspruch zum Spann.

**hergeleitet.** Dieser Kerntensor hat Rang eins und ist von der Form $\sum_{i=1}^{c+1}\alpha_i p_i\otimes d_i$, $\alpha_i\ne0$ für alle $i$. Schreibe ihn als Matrixprodukt der Matrix mit Spalten $p_i$ und der Matrix mit Zeilen $\alpha_i d_i$. Die Sylvester-Rangungleichung ergibt

$$1\ge\dim\langle p_i\rangle+\dim\langle d_i\rangle-(c+1).$$

**hergeleitet.** Die zweiten Basisfaktoren spannen $C'$: Jeder reine Tensor in $S_0$ liegt im Tensorprodukt der beiden Faktorspanne der Basis, und bei einem nichtnull reinen Tensor liegen seine Faktoren in den entsprechenden Spannen. Also $\dim\langle d_i\rangle=c$, und der Spann der ersten Faktoren aller generischen Kernlinien hat Dimension höchstens zwei. Er kann nicht eindimensional sein, denn dann würde ein festes nichtnull Funktional an jeder generischen Richtung $x$ verschwinden. Er hat daher Dimension genau zwei; bezeichne ihn mit $V_0^*\subset V^*$. Insbesondere existiert ein $w_0\in V\setminus\{0\}$, der $V_0^*$ annulliert.

**hergeleitet.** Der Raum $S_0$ entspricht einem Unterraum $U_C$ von $U$ mit $\dim U_C=c+1$, und $f_{w_0}(U_C)=0$. Für generisches $x$ gilt $f_x(U_C)=C'$, $N_x\subset U_C$. Der Quotient $U'=U/U_C$ trägt daher injektive generische Sterne nach $L'=L/C'$, aus demselben Urbildargument wie in §2.2. Die Dimensionen sind $\dim U'=5-c$, $\dim L'=10-c$. Modulo dem Bild des ersten Sterns bleiben genau fünf Dimensionen, die von den Bildern der beiden anderen Sterne erzeugt werden. Daher $5\le2(5-c)$ und somit $1\le c\le2$.

### 3.2 Fall $c=2$: der echte zweite Konduktor hat eine verbotene Invarianz

**hergeleitet.** In diesem Fall haben $U'$ und $L'$ Dimensionen drei bzw. acht. Für eine generische Basis der Richtungen ist $f'_1$ injektiv, und modulo $I'_1$ spannen die beiden weiteren Bilder einen fünfdimensionalen Quotienten. Die gestapelte Abbildung $(f'_2\bmod I'_1,f'_3\bmod I'_1)$ hat also Rang mindestens $\lceil5/2\rceil=3$, somit Rang drei. Das Kernargument aus §2.2 zeigt $\ker\mathcal H'=0$ (hier unabhängig von der Rangformel (H'), die nur für eine Bildgerade bewiesen wurde).

**hergeleitet.** Nun benutzen wir den echten zweiten Konduktor $D$ aus der Sternnormalform. Für $y\in D$ ist $q_i b(y)\in B$. Definiere

$$G_i(y)=\bigl[b^{-1}(q_i b(y))\bigr]\in U=Y/D.$$

**hergeleitet.** Die Notation $b^{-1}$ meint die inverse lineare Identifikation $B\to Y$, nicht komponentenweise Inversion. Kommutativität gibt $f_iG_k=f_kG_i$, denn beide Seiten werden durch $q_iq_kb(y)$ modulo $B$ dargestellt. Modulo $U_C$ und $C'$ bilden die drei $G_i(y)$ somit ein Lösungstupel im Kern der Quotienten-Koszulabbildung (mit der in §2.5 angegebenen Umordnung). Weil dieser Kern null ist, liegen alle $G_i(y)$ in $U_C$. Für jede Richtung $x\in V$ folgt $f_{w_0}G_x(y)=0$, und deshalb $f_xG_{w_0}(y)=0$ durch Kommutativität. Der gemeinsame Kern der Sterne ist null, also $G_{w_0}=0$.

**hergeleitet.** Das bedeutet $q_{w_0}b(D)\subseteq b(D)$. Der Raum $b(D)$ ist nichtnull (Dimension vier). Nach Körpererweiterung zum algebraischen Abschluss besitzt der Endomorphismus durch Multiplikation mit $q_{w_0}$ einen nichtnull Eigenvektor $b_0\in b(D)$ mit Eigenwert $\mu$. Da $w_0\ne0$ in $X/Fx_0$, ist $q_{w_0}-\mu1\ne0$ in $A$. Nun

$$(q_{w_0}-\mu1)b_0=0,$$

**hergeleitet.** im Widerspruch zu (SN). Der Fall $c=2$ ist ausgeschlossen.

### 3.3 Fall $c=1$: Rückführung auf Ansatz I

**hergeleitet.** Hier ist $C'$ eine Gerade $C$. Aus (SL) und der Bestimmung des ersten Faktorspanns folgt $S_0=V_0^*\otimes C$ von Dimension zwei. Damit ist genau die in §2.2 verlangte Situation erfüllt: $U_C$ hat Dimension $j+1=2$, enthält die generischen Kerne, und $f_x(U_C)=C$ für generisches $x$. Die Funktionale der Sterne auf $U_C$ spannen einen zweidimensionalen Raum, weshalb die Rechnung $C^3\subseteq\operatorname{im}\mathcal H$ in §2.2 unverändert gilt. Es wird nicht angenommen, dass $V_0^*=V^*$.

**hergeleitet.** Alle nachfolgenden Rechnungen der §§2.2–2.6 gelten jetzt auch für dieses Profil. Konkret $p=4$, $\operatorname{rk}\mathcal H'=11$, $l-\rho=5$, $d_0=3$, $d_M=22$ und $n=7$. Aus $\kappa=3\rho-h=1$ folgt $\dim E_2\ge6$, während (W2) $\dim E_2\le5$ verlangt. Widerspruch. Somit fällt auch der Fall $c=1$, und das sechste Profil ist ausgeschlossen.

## 4. Ergebnisbilanz und Reichweite

**hergeleitet.** Ansatz I schließt sämtliche fünf Zweikernprofile aus. Ansatz II schließt das einzige Einkernprofil aus. Verbleibende Auftragsprofile: keine. Die neue Rechnung ist invariant gegenüber der noch offenen $\gamma$-Verzweigung, insbesondere für $(6,12,16,1,2)$. Sie setzt ausschließlich die angegebene Normalform einer echten Zerlegung, (SN), die Profilwerte und die beiden Sättigungen voraus; der externe lineare Kneser-Satz wird für die drei tieferen Konduktorwidersprüche verwendet. Einzelnachweise über exakte kleine Ränge sind hier nicht nötig.

**hergeleitet.** Die beiden wesentlichsten neuen Werkzeuge sind (DM), die exakte Dreiebenendimension durch gemeinsame Ausnutzung der zwei Sättigungen, und (E0)/(E1), die daraus erzwungene eindimensionale Kodeerweiterung samt festem nächsten Konduktor. Sie greifen in die eigentliche Koordinatenalgebra zurück und nicht nur in den numerischen Sternfilter. Die Kette (KR)–(W2) macht anschließend eine Gleichheit des Wachstumsbudgets entweder sofort unmöglich oder erzwingt schließlich (K7). Ob diese Werkzeuge in anderen Formaten oder für größere Schlupfwerte tragen, ist hier nicht untersucht.

**offen.** Eine eigenständige Prüfung der Vollständigkeit des bisherigen Profilfilters ist weiterhin erforderlich. Insbesondere erledigt dieser Bericht nicht die zusätzlich möglichen Fünftupel, die in der Opus-Gegenlesung zu Schlupf zwei ohne Anwendung der noch zu prüfenden Filterbedingungen erwähnt werden. Die globale Untergrenze $63$ wäre bei gültiger Gesamtkette die Folgerung, ist aber in diesem Bericht nicht als unbedingter neuer Satz zu verbuchen. Die frühere Rest14-Reduktion wird nicht neu bewiesen. Kein Test oder Suchlauf nach Zerlegungen, keine formale Verifikation, keine Repo-Änderung, keine Kontaktaufnahme oder Einreichung.

## 5. Prüfstellen für die Gegenlesung

**offen.** Empfohlene unabhängige Gegenlesung in der folgenden Reihenfolge. Die mit Nummern bezeichneten Punkte sind gezielte mathematische Prüfaufträge, keine weiteren Annahmen.

1. **(SN), Normalform und Sättigung (§1).** Stimmen die Konduktoridentifikation, $P\subseteq\mathcal K$ und die beiden exakten Gleichheiten (SAT) mit Moonshot §3 überein? Insbesondere muss $\eta_1=0$ wirklich die ganze Gleichheit $\ker\Theta=\operatorname{im}\mathcal H$ liefern und $\eta_2=0$ die volle Injektivität von $A\otimes(\mathcal K/P)$.
2. **(KL), (H'), (R3) (§§2.1–2.2).** Prüfung des direkten Summenarguments für die Familie der Kernbilder; der Erhalt der Injektivität im Quotienten; die Rangrechnung $h-3$ und das Kernargument mit dem gestapelten Stern. Sind sämtliche generischen Wahlen gleichzeitig zulässig?
3. **(DM) (§2.3).** Zentraler Schritt: Prüfung der exakten Schnittgleichheit $M\mathcal K\cap AP=MP$ und des Quotienten $AP/MP\simeq L/(I_1+I_2)$. Ist der Übergang vom vollständigen vierdimensionalen Raum auf $M$ in beiden Budgets exakt? Insbesondere auch bei $\lambda=0$.
4. **(PW*), (E0), (E1) (§2.4).** Prüfung der perfekten Kreuzpaarung auf den Quotienten und des Übergangs von den generischen Zweierpaaren zum festen Konduktor $(E_0:A)$. Es darf keine SN-Aussage für Elemente außerhalb von $B$ hineingelesen werden. Prüfung der Identifikation $E_0/E_1\simeq U'$ und der dort induzierten Sterne.
5. **(KR), (KQ), (W2) und Iteration (§§2.5–2.7, 2.9).** Sind die Indizes der Quotienten $V_i$ und die Kerne der Rückkehr korrekt? Prüfung der Rang-eins-Beobachtung bei zweidimensionalem Definitionsraum und des Gleichheitsfalls in (W2). Die Mindestdimension zwei bei jedem verwendeten Wachstumsschritt muss eingehalten sein.
6. **(K7) (§2.8).** Besonders kritisch: Kneser auf der Trägeralgebra, die Stabilisatorblöcke und die Nullfortsetzung eines blockweisen Stabilisators. Genügt die Kodimension eins wirklich für beide Schnitte mit $B$? Prüfung, ob eine Körper- oder Charakteristikausnahme existiert. Kein Einsatz von Kneser in einer nichtreduzierten Algebra beabsichtigt.
7. **Einkernprofil (§3).** Prüfung der Irreduzibilität des generischen Kernlinienbildes, der Sylvester-Rangungleichung mit allen Koeffizienten ungleich null, des Schlusses $c\le2$ und der Invarianz von $b(D)$ bei $c=2$. Die Quotientenformel (H') wird dort nicht ungeprüft verwendet. Prüfung der Eigenvektorerweiterung und von (SN) nach dieser Erweiterung.
8. **Gesamtkette getrennt prüfen.** Falls der vorliegende lokale Ausschluss trägt, weiterhin die Mehrkernschranken des 238er-Filters und die Rest14-Reduktion unabhängig prüfen. Erst dann darf die globale Folgerung aus der Leere der Restliste gezogen werden.

**offen.** Abbruchregel eingehalten: zwei Ansätze, davon der zweite nur für das Sonderprofil. Keine weitere Untersuchung nach dem Widerspruch für alle sechs Auftragsprofile.
