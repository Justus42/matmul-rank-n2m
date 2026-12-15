Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨4,2,14⟩ bei Länge 86: Ausschluss der letzten zwei Profile

## 0. Ergebnis

**hergeleitet — beide Profile ausgeschlossen, relativ zu den bezeichneten Beweiseingängen.** Über jedem Körper gilt

$$\boxed{R_K(\langle4,2,14\rangle)\ge87.}$$

| Profil $(\rho,l,h,\delta,s)$ | Schlupf $\upsilon$ | notwendiger Zustand $(\Delta,\gamma,\epsilon)$ für die nach Lemma 2 ausgewählte Scheibe | Ausschluss |
|---|---:|---|---|
| $(7,15,19,1,5)$ | 2 | $(2,0,2)$ | erweiterter Konduktor, erzwungene Kette der Dimensionen $15,9,7,5,3$; Kneser und Koordinatenargument |
| $(9,16,22,0,5)$ | 0 | $(0,0,0)$ | Konstanz des Produktdualraums, freie Rückkehr: $20\le14$ |

**hergeleitet.** Der Schlupf-2-Fall benötigt keine neue Profilzählung und keine gekreuzten Scheiben. Die Rechnung aus Rest6-Kopplung lässt sich auf $m=14$ übertragen, sofern man die allgemeine Dreiebenenbilanz und die zusätzliche Iteration ausdrücklich ausführt. Der entscheidende Unterschied ist der Startwert $n=9$ statt $n\in\{6,7,8\}$. Die Kette erreicht trotzdem einen siebendimensionalen Zielraum für die Quadriken zweier unabhängiger physischer Eingabevektoren. Der alte K7-Schluss schließt genau das aus.

**offen (Prüfpflicht).** Der neue Transfer ist nicht unabhängig gegengelesen oder Lean-geprüft. Insbesondere wird die vollständige Restliste aus der Familiengegenlesung und dem HK-Filter als Eingang übernommen, nicht nochmals unabhängig erzeugt. Unter diesen Eingängen und der bereits vorhandenen Familie ab $m=15$ wäre die Schwelle für Yang + 2 nun $m=14$. Keine Aussage über die verbleibenden Werte $m=11,12,13$ und kein Statuswechsel.

## 1. Lesestand, Eingänge und gemeinsame Notation

**übernommen (Quelle: GitHub, main).** Fixierter Lesestand [`fd41949fc6487404c5564b9aac3fbd6d3ffb2025`](https://github.com/Justus42/matmul-rank-n2m/commit/fd41949fc6487404c5564b9aac3fbd6d3ffb2025), Merge #1302 vom 15.12.2026, 19:46:38 UTC. Auftrag: [auftrag-chatgpt-4214-rest.md](https://github.com/Justus42/matmul-rank-n2m/blob/fd41949fc6487404c5564b9aac3fbd6d3ffb2025/erkundung/n2n/auftrag-chatgpt-4214-rest.md), Blob `f190f4cd48aed0a119a8fa52ff43da729d918104`. Nur lesender Zugriff.

**übernommen (Quellen am Lesestand, Pfade relativ zu `erkundung/n2n/`).** Tragende Eingänge:

- [Familie einheitlich](https://github.com/Justus42/matmul-rank-n2m/blob/fd41949fc6487404c5564b9aac3fbd6d3ffb2025/erkundung/n2n/chatgpt-familie-4m-einheitlich.md), §§1–3, insbesondere ZB, SB, RH, PZ+ und Lemma 2;
- [Opus-Gegenlesung Familie](https://github.com/Justus42/matmul-rank-n2m/blob/fd41949fc6487404c5564b9aac3fbd6d3ffb2025/erkundung/n2n/opus-gegenlesung-familie-4m.md), §9, Restliste für $m=14$;
- [4215 letztes Profil](https://github.com/Justus42/matmul-rank-n2m/blob/fd41949fc6487404c5564b9aac3fbd6d3ffb2025/erkundung/n2n/chatgpt-4215-letztes-profil.md), §3, und [Opus-Gegenlesung 4215](https://github.com/Justus42/matmul-rank-n2m/blob/fd41949fc6487404c5564b9aac3fbd6d3ffb2025/erkundung/n2n/opus-gegenlesung-4215.md), Prüfpunkt 1–4;
- [HK-Teilliste](https://github.com/Justus42/matmul-rank-n2m/blob/fd41949fc6487404c5564b9aac3fbd6d3ffb2025/erkundung/n2n/begleitchat-hk-teilraum/ausgabe.txt), $m=14$: vier auf zwei Profile;
- [4210 gesättigt](https://github.com/Justus42/matmul-rank-n2m/blob/fd41949fc6487404c5564b9aac3fbd6d3ffb2025/erkundung/n2n/chatgpt-4210-gesaettigt.md), §2.1–2.3;
- [4210 Rest6-Kopplung](https://github.com/Justus42/matmul-rank-n2m/blob/fd41949fc6487404c5564b9aac3fbd6d3ffb2025/erkundung/n2n/chatgpt-4210-rest6-kopplung.md), §§1–2.9: KL, H', DM, PW*, E0/E1, KR/KQ, W2, K7.

**übernommen (weitere konsultierte Vorarbeiten).** `chatgpt-4210-schlupf-eins.md`, `chatgpt-4210-rho7.md`, `chatgpt-4210-schlupf-zwei.md`, `chatgpt-4210-rest14.md`: die Ergebnisübersichten und Werkzeuggliederung wurden abgeglichen; für PZ+ wird die allgemeine, bereits gegengelesene Familienfassung verwendet. Nicht alle Beweise dieser vier Dateien wurden erneut im Detail geprüft; sie sind keine zusätzlichen tragenden Eingänge dieses Berichts. Insbesondere wird weder der alte 238er-Filter noch die Vollständigkeit des alten Rest14-Filters vorausgesetzt.

**übernommen (Familie §1, G1).** Die Untergrenze $6m+2$ für $m\ge10$ über jedem Körper wird als Eingang verwendet. Es genügt, eine minimale, nulltermfreie Zerlegung der Länge $r=86$ auszuschließen. Nach Erweiterung des Konstantenkörpers zum algebraischen Abschluss und dem generischen Schnitt arbeiten wir über $F=k(z)$; $X=F^4,Y=F^{14}$. Der feste Ausgabekanal $W$ und die ursprünglichen linearen Pencils erfüllen die vier Brent-Gleichungen (B4) und (SN).

**übernommen (Familie §§1, 3.1; Rest6 §1).** Mit generischem Anker $x_0$, $u=a(x_0)$ koordinatenweise invertierbar, setze

$$q_x=a(x)/u,\quad A=q_X,\quad B=b(Y),\quad P=AB,$$
$$\widehat W=W\operatorname{diag}(u),\quad \mathcal K=\ker\widehat W,\quad \mathcal N=\mathcal K^\perp.$$

Es gelten $1\in A$, $\dim A=4$, $\dim B=m=14$, $\dim P=m+l$, $P\subseteq\mathcal K$, $\dim\mathcal K=2m+2=30$, $\dim\mathcal N=4m=56$. Produkte bezeichnen den Spann der Hadamard-Produkte, $(J:M)=\{t:Mt\subseteq J\}$. (SN) besagt $ab\ne0$ für $0\ne a\in A,0\ne b\in B$. Wir benutzen SN **ausschließlich auf der physischen Eingabeseite $B$**, niemals pauschal auf einem erweiterten Kode.

**übernommen (dieselben Quellen).** $D=\{y:Ab(y)\subseteq B\}$, $s=\dim D$, $U=Y/D$, $k_U=m-s$, $V=X/Fx_0$, $L=P/B$. Für $x\in V$ ist $f_x:U\to L$ der Stern $[y]\mapsto[q_xb(y)]$. Die Sterne haben gemeinsamen Kern null; ihre Bilder spannen $L$. Für generische $x$ ist $\operatorname{rk}f_x=\rho$, $\dim\ker f_x=j=k_U-\rho$, $\dim f(V,\ker f_x)=\delta$. Für eine Basis $x_1,x_2,x_3$ von $V$ schreiben wir $q_i,f_i,I_i=\operatorname{im}f_i$. Die Stern-Koszul-Abbildung ist

$$H(v_1,v_2,v_3)=(f_2v_1+f_3v_2,-f_1v_1+f_3v_3,-f_1v_2-f_2v_3).$$

Ihr Rang $h$ ist basisunabhängig (alternierende Abbildung auf $U\otimes\bigwedge^2V$). Der Dualkonduktor ist $D^\vee=(A\mathcal K)^\perp=(\mathcal N:A)$ und $H^\vee=\operatorname{row}(M\widehat W)$, wobei $M(x\otimes y)=q_x b(y)$. Es gelten $D^\vee\subseteq AD^\vee\subseteq H^\vee$, $\dim H^\vee=m+l$, $\Delta=\dim H^\vee-\dim D^\vee$, $\gamma=\dim AD^\vee-\dim D^\vee$ und

$$\Delta+\eta_1+\eta_2=\upsilon=l+6-h,\quad \lambda=\dim(\mathcal K/P)=m+2-l.\tag{SB}$$

Alle Defekte sind nichtnegative ganze Zahlen. $\eta_1,\eta_2$ sind die Defekte der Multiplikationsbudgets $3l-h$ und $4\lambda$.

**übernommen (Familie Lemma 2, PZ+_m).** Für $\Delta\le2$ existiert eine konstante Zweierscheibe $Z\subset X$ mit Sternrang $q=\dim R_Z(z)-m$ und Hüllenzuwachs $\epsilon=\dim R_Z^+-\dim R_Z(z)$, so dass

$$q+\epsilon\ge\lceil m/2\rceil,\quad 0\le l-q\le4\rho-2m+4\epsilon,\quad q\le\rho,\quad 0\le\epsilon\le\Delta-\gamma\le\upsilon.$$

Bei $\Delta=0$ ist der volle Produktdualraum $R_z=(\ker M)^\perp$ konstant. (Die Hülle und ihre Dimensionen beziehen sich auf die ursprünglichen polynomialen Zeilen.)

## 2. Profil $(7,15,19,1,5)$: Ansatz 1, Zustandsbestimmung und Konduktorkette

### 2.1 Zustände, HK und Sättigungen

**hergeleitet.** $k_U=9$, $j=2$, $q_0=l-\rho=8$, $\upsilon=2$, $\lambda=1$. ZB liefert $8\le2t$ und $19\ge14+1+t$, also $t=4$. PZ+ liefert

$$15-q\le4\cdot7-2\cdot14+4\epsilon=4\epsilon\le8,\qquad q\le7.$$

Daher gilt zwingend $q=7$, $\epsilon=2$, $\Delta=2$, $\gamma=0$, $\eta_1=\eta_2=0$. Dies ist der einzige Zustand für eine nach Lemma 2 ausgewählte Scheibe, nicht eine Behauptung über jede beliebige Scheibe. Der Hüllensternrang beträgt 9.

**hergeleitet (Einordnung, kein gesonderter Ausschlussversuch).** HK liefert $5-d_0\le27-19=8$, also keine positive Untergrenze für $d_0=\dim D_0$. Die Mehrkernschranke $d_0\ge2\Rightarrow d_0+5\le s=5$ lässt nur $d_0\in\{0,1\}$ zu. Wir setzen keinen der beiden Werte fest. Das folgende Argument benutzt D0 überhaupt nicht.

**hergeleitet (SAT aus SB).** Aus $\eta_1=\eta_2=0$ folgt exakt

$$\ker\Theta=\operatorname{im}H,\quad \Theta:L^3\twoheadrightarrow AP/P,$$
$$A\otimes(\mathcal K/P)\overset\sim\longrightarrow A\mathcal K/AP.\tag{SAT}$$

Dabei ist $\Theta(v)=\sum_i q_i\widetilde v_i\bmod P$; wegen $AB=P$ wohldefiniert. Die Kommutationsrelationen $\operatorname{im}H$ liegen im Kern. Die Nullheit der beiden Defekte macht diese Inklusion bzw. die zweite Surjektion zur Gleichheit bzw. Isomorphie. Insbesondere $\dim D^\vee=m+l-2=27$, $\dim A\mathcal K=59$ und $\dim AP/P=3l-h=26$. Die Kontrolle $\dim P+26+4\lambda=29+26+4=59$ stimmt.

### 2.2 Gemeinsame Bildgerade und Quotientensterne

**übernommen (Rest6 §2.1, KL, nachfolgend in m-freier Form nachvollzogen).** Für $\delta=1,j=2$ gibt es eine feste Gerade $C\subset L$ und $U_C\subset U$ der Dimension 3, so dass die Einschränkung des Sternraums auf $U_C$ genau $V^*\otimes C$ darstellt und die generischen Kerne dort liegen.

**hergeleitet (Reichweite von KL).** Betrachte $U$ als Teilraum $S\subset V^*\otimes L$ mittels $v\mapsto(x\mapsto f_x(v))$. Der generische Kern $N_x$ ist $x^\perp\otimes C_x$ mit einer Bildgeraden $C_x$, denn beide Räume haben Dimension 2. Sei $C'$ der Spann aller generischen $C_x$, $c=\dim C'$. Auswertung an generischem $w$ auf $S'=S\cap(V^*\otimes C')$ ist surjektiv nach $C'$ (wähle endlich viele unabhängige Bildgeraden und $w$ nicht proportional zu ihren Richtungen). Der Kern ist $N_w$, also $\dim S'=c+2$. Die unabhängigen Geraden liefern zugleich $2c\le c+2$. Für $c=2$ müsste $S'$ die direkte Summe $x_1^\perp\otimes C_{x_1}\oplus x_2^\perp\otimes C_{x_2}$ sein. Ein weiterer generischer Kern projiziert nichtnull auf wenigstens einen Summanden und erzwingt $x^\perp\subseteq x_i^\perp$, unmöglich. Daher $c=1$ und die behauptete Struktur. Keine Dimension von $Y$ und keine D0-Annahme kommen hier vor.

**hergeleitet (Rest6 §2.2, H').** Auf $U'=U/U_C$ und $L'=L/C$ sind die generischen Quotientensterne $f'_i$ injektiv: Ein Urbild von $C$ kann um einen Vektor aus $U_C$ mit gleichem Bild korrigiert werden, und der Rest liegt im generischen Kern. Somit $\dim U'=6$, $\dim L'=14$. Auf $U_C^3$ erzeugt $H$ ganz $C^3$ (die drei Richtungsfunktionale sind eine Basis von $U_C^*$; wähle die Komponenten des Eingabetupels entsprechend). Folglich hat die induzierte Koszul-Abbildung $H'$ Rang $h-3=16$.

**hergeleitet.** Schreibe $I'_i=\operatorname{im}f'_i$ und sei $d_{\rm pair}$ der generische Rang von $f'_2$ modulo $I'_1$; $f'_3$ hat für eine generische Basis denselben Rang. Bezeichne den Rang der gestapelten beiden Abbildungen mit $\tau$. Weil die Bilder $L'$ aufspannen, $8=14-6\le2d_{\rm pair}$. Andererseits bestimmt die dritte Komponente eines Tupels in $\ker H'$ die beiden übrigen (wegen der Injektivität von $f'_1$); sie liegt im Kern der gestapelten Abbildung. Also

$$4\le d_{\rm pair}\le\tau\le h-3-2\dim U'=16-12=4.$$

Es gilt $d_{\rm pair}=\tau=4$ und $\dim\ker H'=18-16=2$. Insbesondere $\dim(I_1+I_2)=\rho+d_{\rm pair}=11$ für generische Paare; $C$ liegt in beiden Bildern. Der Index $d_{\rm pair}$ ist nicht $\dim D_0$.

### 2.3 Exakte Dreiebenenbilanz (DM) in m-Form

**hergeleitet (Transfer von Rest6 §2.3).** Setze $M_3=\langle1,q_1,q_2\rangle\subset A$. Aus der zweiten SAT-Isomorphie folgt $M_3\mathcal K\cap AP=M_3P$ und $\dim(M_3\mathcal K+AP)/AP=3\lambda$: Ein Tensor in $M_3\otimes\mathcal K$ mit Produkt in $AP$ hat verschwindende Klasse in $A\otimes(\mathcal K/P)$ und liegt deshalb in $M_3\otimes P$. Aus der ersten SAT-Gleichheit folgt

$$AP/M_3P\simeq L/(I_1+I_2),$$

weil in der Präsentation $L^3/\operatorname{im}H$ die zusätzliche Quotientierung die ersten zwei Komponenten tötet und die dritte Projektion von $\operatorname{im}H$ gleich $I_1+I_2$ ist. Damit ist der Verlust gegenüber $A\mathcal K$ genau $\lambda+l-\rho-d_{\rm pair}$. Dualisieren ergibt

$$\begin{aligned}
 d_M&:=\dim(\mathcal N:M_3)\\
 &=\dim D^\vee+\lambda+l-\rho-d_{\rm pair}\\
 &=(m+l-2)+(m+2-l)+l-\rho-d_{\rm pair}\\
 &=2m+l-\rho-d_{\rm pair}=28+15-7-4=32.
\end{aligned}\tag{DM14}$$

Der alte Ausdruck $17+\rho$ war die Spezialrechnung bei $m=10$. Hier ist der entsprechende Ausdruck $2m-3+\rho=32$, nicht $24$. Die vierte Richtung und beide Sättigungen sind vollständig berücksichtigt.

### 2.4 Der erweiterte zweite Konduktor hat genau eine zusätzliche Dimension

**hergeleitet (Transfer von Rest6 §2.4).** Da $C^3\subset\operatorname{im}H=\ker\Theta$, gilt für jeden Lift $g\in P$ eines Erzeugers von $C$ die Inklusion $Ag\subset P$. Setze $E_0=(P:A)$. Wegen $1\in A$ liegt $E_0\subset P$; es enthält $B+Fg$. Setze $c_*:=\dim E_0-m\ge1$. Für generisches $M_3$ schreibe $Z_M=(E_0:M_3)$, $z_M=\dim Z_M$.

**hergeleitet (PW* in m-Form).** Die Räume $J=\mathcal N^\perp/E_0$ und $J^\vee=E_0^\perp/\mathcal N$ sind perfekt gepaart, beide der Dimension $r-4m-\dim E_0$. Weil $M_3 E_0\subset P\subset\mathcal N^\perp$, sind die Abbildungen

$$E_0\to J^2,\quad t\mapsto(q_1t,q_2t)\bmod E_0,$$
$$\mathcal N\to(J^\vee)^2,\quad n\mapsto(q_1n,q_2n)\bmod\mathcal N$$

wohldefiniert. Ihre Kerne sind $Z_M$ und $(\mathcal N:M_3)$. Ihre Bilder sind für die perfekte Kreuzpaarung orthogonal, da $\langle q_1t,q_2n\rangle-\langle q_2t,q_1n\rangle=0$. Die Summe der Ränge ist höchstens $2\dim J$. Daraus folgt

$$d_M+z_M\ge3(4m+\dim E_0)-2r=3m-4+3c_*=38+3c_* .\tag{PW14}$$

Hier wird kein Nullteilerfreiheitssatz für $E_0$ benutzt. Auch in Charakteristik 2 ist die Kreuzpaarung perfekt.

**hergeleitet.** Für eine generische Richtung $x$ setze $Z_x=\{t\in E_0:q_xt\in E_0\}$. Auf $B$ ist die Bedingung das Urbild von $E_0/B\subseteq L$ unter einem Stern vom Rang $\rho$. Daher

$$\dim(Z_x\cap B)\le m-\rho+c_*,\qquad z_M\le\dim Z_x\le m-\rho+2c_*=7+2c_*.$$

Mit $d_M=32$ erzwingt PW14 $38+3c_*\le39+2c_*$, also $c_*=1$. Alle Ungleichungen sind Gleichheiten; insbesondere

$$E_0=B+Fg,\quad\dim E_0=15,\quad z_M=9.$$

**hergeleitet.** Für ein generisches Paar $x,w$ ist $Z_M=Z_x\cap Z_w$ neundimensional, während beide einzelnen Räume höchstens Dimension 9 haben. Also sind sie gleich. Fixiere ein generisches $x$ mit einer dichten offenen Menge zulässiger $w$; dann erfüllt jeder $t\in Z_x$ die Bedingung $q_wt\in E_0$ für alle $w$ durch Linearität. Somit

$$E_1:=(E_0:A)=Z_x,\quad\dim E_1=9,\quad\dim(E_1\cap B)=8.$$

Die letzte Gleichheit folgt auch aus $E_0/B=C\subseteq I_x$. Damit $E_0=B+E_1$, und $E_0/E_1$ identifiziert sich mit $U'=U/U_C$ (denn $E_1\cap B$ ist das Urbild von $U_C$ in $B$). Die Multiplikationen mit $q_i$ von $E_0/E_1$ nach $P/E_0$ sind genau die Quotientensterne $f'_i$.

### 2.5 Iteration: Dimensionen 9, 7, 5, 3

**hergeleitet (Rest6 §2.5, KR/KQ, m-frei).** Setze $E_{-1}=P$ und $E_{i+1}=(E_i:A)$ für $i\ge0$. Es gilt $E_{i+1}\subseteq E_i$, $AE_{i+1}\subseteq E_i$, $AE_0=P$. Alle $E_i$ für $i\ge0$ liegen in $E_0$, wo $B$ Kodimension eins hat. Mit $V_i=E_{i-1}/E_i$ definiere für $i\ge1$

$$g_{j,i}:V_i\longrightarrow V_{i-1},\quad [t]\mapsto[q_jt].$$

Sie haben gemeinsamen Kern null, und die Summe ihrer Bilder ist $AE_{i-1}/E_{i-1}$. Die Quotientenrückkehr von $E_i$ nach $V_i^3$ sendet $t$ auf $(q_jt\bmod E_i)_j$. Ihr Kern ist $E_{i+1}$, und ihr Bild erfüllt $g_{j,i}G_k=g_{k,i}G_j$ durch Kommutativität. Schreiben wir $\mathcal S_i$ für den Lösungsraum dieser Gleichungen, folgt

$$\dim E_i-\dim E_{i+1}\le\dim\mathcal S_i.\tag{KQ}$$

Ist eine Richtungsabbildung injektiv, so bestimmt die entsprechende Komponente eines Lösungstupels die übrigen, also $\dim\mathcal S_i\le\dim V_i$. Für $i=1$ sind die Abbildungen die Sterne $f'_j$, und $\dim\mathcal S_1=\dim\ker H'=2$ (Umordnung $(G_3,-G_2,G_1)$).

**hergeleitet (W2, Rest6 §2.5).** Für jeden nichtnullen Raum $B'\subset B$ gilt $\dim AB'\ge\dim B'+3$ nach SN: Induktion über die Dimension des ersten Raums, indem an einer Koordinate mit nichtverschwindendem Produkt eine Hyperebene abgeschnitten und anschließend eine zusätzliche Auswertungsdimension gezählt wird; im eindimensionalen Ausgangsfall ist Multiplikation injektiv. Ist $d=\dim E_{i+1}\ge2$, so ist $\dim(E_{i+1}\cap B)\ge d-1\ge1$. Damit

$$\dim E_i\ge\dim A(E_{i+1}\cap B)\ge d+2.\tag{W2}$$

Bei Gleichheit gilt $\dim(E_{i+1}\cap B)=d-1$ und $A(E_{i+1}\cap B)=E_i$, insbesondere $AE_{i+1}=E_i$. Die stärkere P-sub-Schranke wird hier **nicht** auf $E_{i+1}\cap B$ übertragen: dieser Raum ist nicht nachweislich in $b(D)$. W2 genügt.

**hergeleitet (erster Schritt).** KQ gibt $\dim E_2\ge9-2=7$. W2 ergibt die Gegenrichtung. Also

$$\dim E_2=7,\quad \dim(E_2\cap B)=6,\quad AE_2=E_1.$$

**hergeleitet (Hilfslemma für die weiteren Schritte, wie Rest6 §2.7).** Ein linearer Raum von Abbildungen eines zweidimensionalen Raums mit ausschließlich Rang höchstens eins besitzt entweder eine gemeinsame Bildgerade oder einen gemeinsamen nichtnullen Kernvektor: Zwei Rang-eins-Tensoren mit beiden Faktoren unabhängig hätten eine Summe vom Rang zwei. Fixiert man einen Rang-eins-Tensor, müssen alle anderen mindestens einen Faktor teilen; das Vorhandensein beider verschiedener Teilungstypen würde erneut eine Summe vom Rang zwei erzeugen. Falls also der gemeinsame Kern null und der Spann der Bilder mindestens zweidimensional ist, ist eine generische Richtungsabbildung injektiv. Keine Charakteristikausnahme.

**hergeleitet (zweiter Schritt).** $V_2=E_1/E_2$ ist zweidimensional. Die Bilder der $g_{j,2}$ spannen $AE_1/E_1$. Dieser hat Dimension mindestens 2, weil $A(E_1\cap B)$ nach W Dimension mindestens $8+3=11$ besitzt, während $\dim E_1=9$. Nach dem Hilfslemma ist eine generische Richtung injektiv. KQ und W2 geben

$$\dim E_3\ge7-2=5,\qquad\dim E_3\le7-2=5.$$

Folglich $\dim E_3=5$, $\dim(E_3\cap B)=4$, $AE_3=E_2$.

**hergeleitet (dritter Schritt).** $V_3=E_2/E_3$ ist wieder zweidimensional. Der Spann der Bilder der $g_{j,3}$ ist jetzt exakt $AE_2/E_2=E_1/E_2$, Dimension 2. Gemeinsamer Kern null; wieder ist eine generische Richtungsabbildung injektiv. Daher

$$\dim E_4\ge5-2=3,\qquad\dim E_4\le5-2=3.$$

Also $\dim E_4=3$, $\dim(E_4\cap B)=2$, $AE_4=E_3$. Alle generischen Richtungswahlen dürfen innerhalb desselben dreidimensionalen $V$ geändert werden: Konduktoren hängen von $A$ ab, die Kopplungsgleichungen sind basisunabhängig. An keinem Schritt wird ein neuer physischer Eingabekode postuliert.

### 2.6 Der Endwiderspruch: K7 und eine Koordinate

**übernommen (Rest6 §2.8, K7; externer Eingang: Mirandola–Zémor, [arXiv:1501.06419v2](https://arxiv.org/abs/1501.06419v2), Thm. 3.3).** Der lineare Kneser-Satz für den komponentenweisen Produktraum in einer gespaltenen Koordinatenalgebra lautet $\dim UV\ge\dim U+\dim V-\dim\operatorname{Stab}(UV)$. Die Form wird aus den Vorarbeiten übernommen, nicht extern neu bewiesen. K7 lautet: Wenn $B\subseteq E_0$, $\dim E_0/B=1$ und $b\in B\setminus\{0\}$ mit $A^2b\subset E_0$, so gilt $\dim A^2b\ge7$.

**hergeleitet (Nachvollzug von K7, m-frei).** Beschränke auf den Träger $S$ von $b$. Wegen SN hat $A_S$ Dimension 4; $T=A_S^2$ identifiziert sich durch Multiplikation mit $b$ und Nullfortsetzung mit $A^2b$. Angenommen $\dim T\le6$. Kneser ergibt $\dim\operatorname{Stab}(T)\ge8-\dim T\ge2$. Der unitale Stabilisator in $F^S$ entspricht einer Partition in mindestens zwei Blöcke: generische Trennung der Koordinaten-Auswertungsklassen und Interpolation geben die Blockindikatoren. Auf jedem Block $I$ zerfällt $T$ in $T_I=A_I^2$, dessen blockinterner Stabilisator eindimensional ist (sonst würde Nullfortsetzung die Stabilisatorpartition verfeinern). Kneser auf diesem Block liefert $\dim T_I\ge2\dim A_I-1$, also $\dim A_I\le3$, denn $\dim T_I\le6$. Wenn $\dim T_I\ge2$, trifft $bT_I\subseteq E_0$ den Raum $B$ nichttrivial, da $B$ Kodimension eins hat. Ein nichtnulles $a\in A$ verschwindet auf $I$, weil $\dim A_I<4$, und annulliert den gefundenen nichtnullen Vektor aus $B$, im Widerspruch zu SN. Also hat jeder Block $\dim T_I=\dim A_I=1$ (nichtnull, da $1\in A$). Zwei verschiedene Blöcke zusammen liefern einen zweidimensionalen Raum $bT_I\oplus bT_J$ in $E_0$, der $B$ erneut nichttrivial trifft. Auf deren Vereinigung hat $A$ Restriktionsrang höchstens 2; wieder gibt es einen nichtnullen Annullator in $A$, Widerspruch. Das beweist K7 ohne D0-Annahme. Insbesondere wird Kneser nicht auf eine möglicherweise nichtreduzierte Quotientenalgebra angewandt.

**hergeleitet (Ausschluss).** Setze $B_4=E_4\cap B$, $\dim B_4=2$. Für jedes $b\in B_4\setminus\{0\}$ gilt nach der Konduktoriteration

$$A^2b\subseteq AE_3\subseteq E_2\subseteq E_0.$$

K7 liefert $\dim A^2b\ge7$. Weil $\dim E_2=7$, folgt $A^2b=E_2$ für **jedes** solche $b$. Wähle eine Koordinate, an der $E_2$ nicht identisch verschwindet. Im zweidimensionalen Raum $B_4$ gibt es ein nichtnulles $b$, das an dieser Koordinate verschwindet. Dann verschwindet aber auch ganz $A^2b$ dort, ein Widerspruch zu $A^2b=E_2$. □

**hergeleitet.** Profil $(7,15,19,1,5)$ vollständig ausgeschlossen. Der letzte Schritt ist der Koordinatenwiderspruch aus Rest6 §2.9 für dessen $n=7$-Fall, jetzt zwei Konduktorstufen tiefer als der Startwert 9 (Zielraum $E_2$ statt $E_1$; Eingaberaum $E_4\cap B$ statt $E_3\cap B$). Keine zusätzliche Annahme über $\gamma$ war im Konduktorteil nötig; $\gamma=0$ wurde nur für die Zustandsbilanz festgestellt. Kein zweiter Ansatz erforderlich.

## 3. Profil $(9,16,22,0,5)$: Ansatz 1, freie Rückkehr

**hergeleitet.** $k_U=9$, $j=0$, $\upsilon=16+6-22=0$, $\lambda=0$. SB zwingt $\Delta=\eta_1=\eta_2=0$, somit $\gamma=0$. Lemma 2 liefert die konstante Scheibe ($\epsilon=0$) und sogar die Konstanz des gesamten $R_z$. Einziger Zustand $(0,0,0)$. PZ+ allein ist nicht widersprüchlich; es erlaubt hier $q\in\{8,9\}$, denn $16-q\le36-28=8$. HK allein liefert $5-d_0\le27-22=5$, ebenso kein Ausschluss.

**übernommen (Familie §3.2, RH; 4210 gesättigt §§2.1–2.3, FR).** Für einen konstanten vollen Produktdualraum gilt die freie Rückkehr, d.h. die Abbildung $\mu_D:X\otimes D\to Y$, $x\otimes y\mapsto E_yx$, ist injektiv. Hierbei ist $b(E_yx)=q_xb(y)$. Die Familie formuliert das als $n'\dim D_V^+\le m$ bei konstanten Hüllen; für $V=X$, $n'=4$ und $R_X^+=R_z$ ist der Hüllenkern der ursprüngliche $D$. Das Werkzeug hängt weder von $m=10$ noch von $D_0=0$ ab; letzteres folgt vielmehr aus der freien Rückkehr.

**hergeleitet (kurzer Nachvollzug der Reichweite).** Weil $R_z$ konstant ist, liegen alle Koeffizienten der ursprünglichen Produktzeilen $(A_i+zC_i)\otimes(B_i+zJ_i)$ einzeln in $R_z$. Die Klassen $C_i\otimes B_i\bmod R_z$ erzeugen den gesamten Quotienten $(X\otimes Y)^*/R_z$ durch die Brent-Gleichung $W(CB)=I$. Bei einem Index mit nichtnuller Klasse sind beide Pencils projektiv bewegt. Für generisches konstantes $x_0$ kann man bei jedem solchen Index die linke Nullstelle $z_i=-A_i(x_0)/C_i(x_0)$ bilden. Dann ist $p_i=a_i(z_i)\ne0$ mit $p_i(x_0)=0$ und $d_i=b_i(z_i)\ne0$, und $p_i\otimes d_i\in R_z$. Die Klasse $C_i\otimes B_i$ ist gleich $C_i\otimes d_i$ modulo $R_z$, weil $C_i\otimes J_i\in R_z$.

**hergeleitet.** Die $d_i$ annullieren $D$: Für $y\in D$ und jedes $x$ liegt $x\otimes y-x_0\otimes E_yx$ im Syzygienraum, somit $p_i(x)d_i(y)=0$ für alle $x$. Setze $B_{\rm root}=\operatorname{span}\{d_i\}$. Da $(X\otimes Y)^*=R_z+X^*\otimes B_{\rm root}$ und $B_{\rm root}\subset D^\perp$, ist die Restriktion $R_z\to(X\otimes D)^*$ surjektiv. Also $\ker M\cap(X\otimes D)=0$. Weil auf $X\otimes D$ die Produktauswertung gleich $b\circ\mu_D$ ist, folgt die Injektivität. Die Wurzelauswertung geschieht ausschließlich an den ursprünglichen polynomialen Pencils, nicht an den rational normalisierten Zeilen an einem Pol. Alle Schritte gelten auch in Charakteristik 2.

**hergeleitet (Ausschluss).** $4s\le m$ ist notwendig, hier aber $4\cdot5=20>14$. Widerspruch. □ Kein zweiter Ansatz erforderlich.

## 4. Werkzeugbilanz, Prüfpflicht und Abbruch

**hergeleitet (Reichweitenbilanz).**

| Werkzeug | Reichweite hier |
|---|---|
| SB, ENV, PZ+_m | m-allgemein bei $\dim X=4$, $e=2$, ohne D0-Annahme; Zustände vollständig festgelegt |
| KON/FR bzw. RH aus gesättigt und Familie | m-allgemein, D0=0 ist Konsequenz, nicht Voraussetzung; schließt das gesättigte Profil direkt aus |
| Schlupf eins / rho7 | nicht eingesetzt, weil kein Profil Schlupf eins besitzt; keine Übertragung der speziellen $m=10$-Restrechnungen |
| Rest14, KT | nicht benötigt; insbesondere keine Gleichheits- oder Komplementaritätsannahme an Pencilebenen |
| Rest6, KL/H'/R3 | m-unabhängig bei $\delta=1,j=2$; explizite Rangrechnung $d_{\rm pair}=4$ |
| Rest6, DM/PW* | allgemeine Dimensionsbilanz neu eingesetzt, Konstanten $32$ bzw. $38+3c_*$ statt der alten m=10-Zahlen |
| Rest6, KR/KQ/W2/K7 | dimensionsfrei unter der nachgewiesenen Kodimension eins; SN nur auf B; zusätzliche Iteration bis $E_4$ |
| HK/P-sub | als Eingang zur Restliste und als Zustandskontrolle; nicht auf erweiterte Konduktoren übertragen |

**offen (konkrete Gegenlesepunkte).**

1. Die generischen Wahlen in KL und der paarweisen Rangrechnung bei $j=2$, insbesondere $\dim\ker H'=2$. Die Argumente sind m-frei und explizit nachgerechnet.
2. DM14 und PW14 gemeinsam: Es ist wesentlich, dass beide SAT-Gleichheiten vorliegen, dass $\lambda=1$ korrekt mitgezählt wird und dass $E_0=(P:A)$ nur als algebraischer Konduktor verwendet wird.
3. Die Identifikation $E_0/E_1\cong U/U_C$ und der dritte Iterationsschritt. Prüfe, dass $AE_2=E_1$ aus der Gleichheit in W2 folgt und der gemeinsame Kern der neuen Quotientensterne null ist. Dies sind die Voraussetzungen für die erzwungene Dimension 3 von $E_4$.
4. K7 und seine Anwendung auf **alle** nichtnullen Vektoren aus $E_4\cap B$; die Kodimension eins in $E_0$ ist unverändert. Kein SN für $E_i\setminus B$. Der lineare Kneser-Satz ist der einzige hier ausdrücklich verwendete zusätzliche externe Satz, aus dem Repo übernommen.
5. Gesättigter Fall: Konstanz des gesamten Produktdualraums bei $\Delta=0$ und Anwendung von RH auf $V=X$, nicht bloß auf eine Zweierscheibe.
6. Zusammensetzung mit der vollständigen Restliste und der bekannten Untergrenze 86. Beide Eingänge werden übernommen; die Vollständigkeit der Liste wurde nicht unabhängig programmiert und die Lean-Sätze nicht neu gebaut. Die ausführliche Herleitung von Rest6 wird als Vorarbeit verwendet, nicht als bereits unabhängig geprüfter Satz ausgegeben; die für m=14 benötigten Schritte stehen deshalb oben erneut vollständig.

**hergeleitet (Schluss relativ zu den Eingängen).** Beide Auftragsprofile fallen. Die gegengelesene Familienrestliste bei $m=14$ enthält vier Profile, der gegengelesene HK-Teilraumfilter lässt davon exakt die beiden behandelten übrig. Damit gibt es keine Zerlegung der Länge 86. Mit der übernommenen Untergrenze 86 folgt die behauptete Untergrenze 87 über jedem Körper. Zusammen mit 4215 und der Familie ab 16 folgt Yang + 2 ab $m=14$, vorbehaltlich der Prüfung dieses Berichts.

**hergeleitet (Abbruch und Offenlegung).** Je Profil ein Ausschlussansatz; kein weiterer Ansatz nach dem Widerspruch. Keine Suche nach Verfahren, keine neue Profilenumeration, kein Lean-Lauf, keine Kontaktaufnahme, keine Einreichung und keine Repo-Änderung. Die numerische Buchführung ist vollständig im Text ausgeschrieben. Der neue Beweis ist Prosa, außerhalb der Stufen und ungeprüft.
