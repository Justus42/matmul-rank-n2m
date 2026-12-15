Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „4210, Länge 62: Ausschluss der gesättigten Profile“

## 0. Urteil

**Urteil: trägt.** Ich habe in `erkundung/n2n/chatgpt-4210-gesaettigt.md` keinen Fehler gefunden, der den Ausschluss kippt. Der Bericht schließt über jedem Körper jede Zerlegung von $\langle4,2,10\rangle$ der Länge 62 mit $\upsilon=6+l-h=0$ aus, relativ zu den Eingängen, die er benennt (§6 unten). Alle fünf Stellen aus §4 des Berichts habe ich Schritt für Schritt nachgerechnet: (KON), (SV)/(STR), (Q20), §3.2 mit $a\in\{0,1\}$ sowie die beiden Koszul-Schlüsse mit (PL). Die Abbruchregel kam nicht zur Anwendung. Es folgen sieben Präzisierungen (§7). Keine davon ändert eine Aussage, keine ist eine Reparatur.

**hergeleitet.** Der Schluss in §2.4 des Berichts ist eine direkte Rechnung. Er braucht nur $l\le12$, $h=l+6$, $3\rho+2\delta\le l+12$, $j\le2\delta$ sowie (FR) und (STR). Den ganzzahligen Filter der Vorarbeit mit seinen 139 Profilen braucht er nicht. Der Ausschluss gilt also für jede Zerlegung mit $\upsilon=0$, nicht nur für die gezählten Fünftupel.

**übernommen (Quelle: Git).** Lesestand ist `9ccd5f4079e183194f657067e9b42602bf57b55d` („Begleitchat Ablage 4x2x10 gesättigte Profile, zwei Aufträge“). Das ist der erste Commit auf `main`, der `erkundung/n2n/auftrag-opus-gegenlesung-4210-gesaettigt.md` enthält. Die gelesenen Dateien sind dort und an der Spitze `75bf47206177714cc9728cca8dff2a743538d7bd` (Merge #1228) zeichengleich. Gelesen habe ich `CLAUDE.md` und `erkundung/n2n/chatgpt-4210-gesaettigt.md` vollständig. Als Eingänge habe ich `erkundung/n2n/chatgpt-moonshot-4210.md` (§§2–5), `erkundung/n2n/opus-gegenlesung-ds.md` (vollständig), `erkundung/n2n/chatgpt-laenge-6m2-m10.md` (§§0–3.2) und `erkundung/n2n/chatgpt-n4-beweisfassung.md` (§§2–3) gelesen. Für die Kontrollrechnung kam `verfahren/4x2x4-r26-s001.json` dazu. Ins Projektgedächtnis eingeblendete Prüfurteile habe ich nicht gesehen.

**offen.** Diese Lesung ist keine Prüfung im Sinne von Abschnitt 5 des Protokolls, keine Lean-Formalisierung und setzt keinen Status. Die Eingänge in §6 habe ich nicht erneut bewiesen.

## 1. Stelle (i): Konstanz der Syzygie (KON) und Träger in Punktklassen

**hergeleitet (Sättigung).** Bei $m=10$, $r=62$ gilt $\dim\mathcal K=22$, $\dim P=10+l$, $\lambda=12-l$. Daraus folgt $\dim A\mathcal K\le(10+l)+(3l-h)+4\lambda=58-h=52-l$. Mit $D^\vee\subseteq H^\vee$ und $\dim D^\vee=62-\dim A\mathcal K\ge10+l=\dim H^\vee$ folgt $D^\vee=H^\vee$. Wegen $AD^\vee\subseteq H^\vee$ ist $H^\vee$ dann unter $A$ stabil. Die Bausteine (KW), (AK) und (N) sind in der DS-Gegenlesung nachgerechnet. Der Bericht wiederholt sie hier richtig.

**hergeleitet (Träger).** Der stabile Raum $H^\vee$ zerfällt in die direkte Summe seiner Durchschnitte mit $F^C$ über die Punktklassen $C$. Die Klassenprojektoren sind nämlich Interpolationspolynome in einem $q_x$, das die endlich vielen Punkte trennt. Sie liegen damit in der von $A$ erzeugten Algebra. Auf einer bewegten Klasse $C$ sind zwei Zeilen konstante Vielfache voneinander ($f$ und $zf$ beide linear, also $f\in k^\times$). Daher sind $q_x$ und $c_x=\dot a(x)/u$ auf $C$ klassenkonstant. Für $h^\vee=\phi\widehat W$ mit Träger in $C$ folgt $\phi(x\otimes y)=\langle h^\vee,c_xb(y)\rangle=c_x(C)\langle h^\vee,b(y)\rangle=0$, wegen $h^\vee\perp\mathcal K\supseteq\mathcal B$. Also ist $h^\vee=0$. Jede Zeile von $H^\vee$ verschwindet folglich auf allen bewegten Koordinaten.

**hergeleitet (KON).** Es gilt $(M\widehat W)e_t=u_tM(O_t)$. Verschwinden alle Zeilen auf $e_t$, dann ist $O_t\in\mathcal L$. Für $\zeta\in\mathcal L$ gilt $\widehat WC_z\zeta=\zeta$ nach der zweiten Brent-Gleichung. Auf einer statischen Koordinate ist $a_t=u_tp_t$ mit konstantem $p_t$, $p_t(x_0)=1$. Dort gilt $c_x(t)=(\dot u_t/u_t)q_x(t)$ für alle $x$, denn die Identität ist $F$-linear in $x$. Daher $(C_z\zeta)_t=(\dot u_t/u_t)(M\zeta)_t=0$. Also ist $\zeta=\sum_{t\text{ bewegt}}(C_z\zeta)_tu_tO_t$. Das beweist $\mathcal L=\operatorname{span}_F\{O_t:t\text{ bewegt}\}$. Die $O_t$ sind konstant, also ist $\mathcal L=\mathcal L_k\otimes_kF$ und ebenso $R=\mathcal L^\perp$. Für konstantes $x_0$ sind $D$ und $E_y$ Lösungen eines linearen Systems über $k$ und eindeutig, weil $b$ injektiv ist. Dieser Weg ist kürzer als (ZS) aus dem Moonshot und braucht keinen zweiten Schnitt. Er stimmt.

## 2. Stelle (ii): Wurzelauswertung, (SV) und (STR)

**hergeleitet (PEN, ROOT).** Das Funktional $a_t(z)\otimes b_t(z)$ ist $x\otimes y\mapsto u_t(M(x\otimes y))_t$ und verschwindet auf $\mathcal L$. Weil $R=R_k\otimes F$ gilt, liegen die drei Koeffizienten in $z$ einzeln in $R_k$. Die Spezialisierung bei $z_t=-A_t(x_0)/C_t(x_0)\in k$ geschieht in diesem Polynom mit Koeffizienten in $R_k$. Sie ist deshalb zulässig und gibt $v_t\otimes d_t\in R_0$. Aus der zweiten und der vierten Brent-Gleichung folgt $W(C(x)B(y))=x\otimes y$ für alle $x,y$. Deshalb ist $\zeta=\sum_t(C_t\otimes B_t)(\zeta)O_t$, und die $g_t$ spannen $\mathcal L^*$. Bei statischer linker oder statischer rechter Zeile ist $g_t=0$. Das zeigt man durch Kürzen der Einheit $u_t$ bzw. $w_t$ in $R_F$ und anschließenden Koeffizientenvergleich. An einem aktiven Index sind daher $v_t\ne0$ und $d_t\ne0$.

**hergeleitet (generische Wahl von $x_0$).** Die Pencilebenen $\ell_t=\langle A_t,C_t\rangle$ hängen nicht von $x_0$ ab, und es sind endlich viele. Zwei verschiedene Ebenen schneiden sich höchstens in einer Geraden $\langle v\rangle$. Ihre Schnittgeraden mit $x_0^\perp$ stimmen nur dann überein, wenn $v(x_0)=0$. Man vermeidet also endlich viele Hyperebenen, dazu $C_t(x_0)=0$ und die Nichteinheiten von $u$. Über dem unendlichen $k$ ist das gleichzeitig möglich. Danach ist $v_t$ die Schnittgerade $\ell_t\cap x_0^\perp$, und gleiche Wurzelgeraden bedeuten gleiche Ebenen.

**hergeleitet ($B_*\subseteq D^\perp$, FR).** Man identifiziert $R\cong P^*$ und $R_0\cong(P/\mathcal B)^*=L^*$. Dann gilt $\{r(x,\cdot):r\in R_0\}=\operatorname{im}F_x^*=(\ker F_x)^\perp\subseteq D^\perp$. Das ist reine lineare Algebra und gilt auch über $F(T)$. Aus $(X\otimes Y)^*=R+X^*\otimes B_*$ folgt, dass $R$ surjektiv auf $(X\otimes D)^*$ abbildet. Also ist $\mathcal L\cap(X\otimes D)=0$, und $\mu_D$ ist injektiv, weil $M|_{X\otimes D}=b\circ\mu_D$.

**hergeleitet (SV).** Das Blockargument stimmt. Der untere rechte Block ist null, weil $\rho$ der maximale Rang über alle $x$ ist. Über $F(T)$ ist der Kern von $f_1+Tf_i$ der Graph $n\mapsto(-(I+TA_i')^{-1}TB_i'n,n)$: Die erste Blockzeile hat Rang $\rho$, der Gesamtrang ist $\rho$, und beide Kerne haben Dimension $j$. Die Bedingung $v_t(x_1+Tx_i)\ne0$ gilt als Polynom in $T$, weil sie bei $T=0$ gilt. Der Koeffizient von $T^0$ gibt $B_*\perp N$, der von $T^1$ gibt $B_*\perp B_i'(N)$. Beide Räume liegen in komplementären Summanden von $U$. Die annullierte Dimension ist daher $j+\delta$, und es folgt $d\le\rho-\delta$. $B_*$ ist über $k$ definiert, das ändert die Dimension über $F$ nicht.

**hergeleitet (DIM, STR).** Das Bild von $X^*\otimes B_*$ modulo $R$ ist ganz $\mathcal L^*$. Der Kern ist $R_*$ mit $\dim R_*\ge d$, denn die Kontraktion mit einem generischen $x$ bildet $\operatorname{span}\{v_t\otimes d_t\}$ auf ganz $B_*$ ab. Bei Gleichheit $\dim\mathcal L=3d$ ist $\{v_i\otimes d_i\}$ eine Basis von $R_*$. Der Koeffizientenvergleich in einer rechten Basis zeigt dann $v_t\parallel v_i$ für jedes $\alpha_i\ne0$. Das ergibt die Gruppierung $B_*=\bigoplus_\ell B_\ell$ mit $d_t\in B_{\ell(t)}$ und $v_\ell\otimes B_\ell\subseteq R$. Damit hat $\ell\otimes B_\ell$ modulo $R$ höchstens die Dimension $\dim B_\ell$. Es folgt $\dim\mathcal L\le d$, also $d=0$, im Widerspruch zu $\dim\mathcal L=30-l\ge18$. Die Arithmetik in §2.4 rechnet nach: $18+5\delta<2l\le24$ gibt $\delta\le1$. $\delta=1$ führt zu $\rho\ge8$ und $\rho\le7$. Bei $\delta=0$ ist $j=0$, und es bleibt $(\rho,l,h,\delta,s)=(8,12,18,0,2)$.

## 3. Stelle (iii): (Q20), Konstanz der Relationen, Charakteristik 2

**hergeleitet (Konstanz).** Es gilt $Q_D(xx'\otimes y)=a(x)\,b(E_yx')$, eine unnormierte Produktauswertung. Sie faktorisiert über die konstante Abbildung $xx'\otimes y\mapsto[x\otimes E_yx']\in\bar P$. Diese ist auf $\operatorname{Sym}^2$ wohldefiniert, weil $a(x)b(E_yx')=\mu_ya(x)a(x')$ symmetrisch ist. Danach folgt die injektive Abbildung $\bar P\to F^{62}$. Der Kern ist daher über $k$ definiert und enthält einen konstanten Vektor, wenn er nicht null ist.

**hergeleitet (Ableitung).** An einer bewegten Zeile ist $\mu_{y,t}$ für konstantes $y$ konstant. Grund: $b_t(E_yx)=\mu_{y,t}a_t(x)$ ist linear in $z$, und man wählt konstante $x,x'$ mit $a_t(x)=1$, $a_t(x')=z$. Das ergibt (GAM). An einer statischen Zeile differenziert man nach Division durch $u_t^2$. Damit gilt $\sum\dot\mu_{y_{ij}}a(e_i)a(e_j)=0$ auf allen Koordinaten. Die polare Identität (R) aus der n4-Beweisfassung §3.1 habe ich nachgerechnet. Der Term mit $\partial E$ entfällt, weil $E_y$ konstant ist. Das Zurückziehen über das injektive $\mathrm{id}_X\otimes\mu_D$ gibt $y_{ij}=0$ für $i<j$ und $2y_{ii}=0$.

**hergeleitet (Charakteristik 2).** Die Abbildung $\Lambda^2X\otimes D\to\mathcal L$ ist injektiv und landet in $\mathcal L$, weil $q_xq_{x'}b(y)$ symmetrisch ist. Ihre Einschränkung von $g_t$ ist $\gamma_t(y)(C_t\wedge A_t)(x,x')$, nach (GAM). Das ist (WEDGE). Für die reine Quadratrelation gilt an einer bewegten Zeile $\gamma^{(1)}_tP_1^2+\gamma^{(2)}_tP_2^2=0$ mit $P_i=a_t(z)(v_i)$, durch Frobenius-Additivität über $\bar k$. Sind beide $\gamma$ nicht null, folgt $(P_1+\sqrt cP_2)^2=0$, also Proportionalität. Ist eines null, verschwindet das andere $P_i$. In jedem Fall gilt $w_t(v_1,v_2)=0$. Der abhängige Fall mit $y=c_1^2y^{(1)}+c_2^2y^{(2)}\ne0$ stimmt ebenfalls. Skalarerweiterung erhält den Spann in (WEDGE). (Q20) gilt in jeder Charakteristik.

## 4. Stelle (iv): Normierungswechsel in §3.2 und der Fall a = 1

**hergeleitet (Invarianz von $h$, §1 des Berichts).** Der Raum $C\subseteq X\otimes\bar P$ der Kommutationsrelationen hängt nur von $\mathcal L$ ab, und $\mathcal L$ ist unabhängig von $u$. Die Paare $(x_0,x_i)$ spannen $3m$ Dimensionen, mit Komponente $-b(y)$ an Stelle $i$. Die Projektion modulo $C_0$ auf $L^3$ hat auf $C/C_0$ das Bild $\operatorname{im}H$. Der Kern ist null, weil die Multiplikation $X\otimes P\to AP$ den Raum $C$ annulliert und $x_0\otimes p\mapsto p$ gilt. Also ist $\dim C=3m+h$. Numerisch bestätigt (§5).

**hergeleitet (Wechsel).** Für ein weiteres generisches konstantes $x_0'$ gilt $E_y(x_0')\in D(x_0')$, wegen $[x\otimes E_yx_0']=[x_0'\otimes E_yx]$. Die Abbildung ist injektiv nach (FR). Es gilt stets $\dim D(x_0')\ge2$, und generisch gilt Gleichheit, also ist die Abbildung bijektiv. Die neue Rückkehr ist $x\mapsto E_y(x)$, also bleiben $Y_*$ und $\bar P_D$ gleich. Alle benötigten Generizitätsbedingungen an $x_0'$ sind nichtleer und offen. Dazu gehören die aus Ansatz 1 und die Bedingung, dass $y\mapsto[x_0'\otimes y]\bmod\bar P_D$ nicht null ist. Die letzte ist eine lineare Bedingung an $x_0'$. Sie ist echt, weil sonst $\bar P=\bar P_D$ wäre, im Widerspruch zu $22>20$. Die Abbildung annulliert $Y_*$ und hat Rang 1 oder 2. Daraus folgt $a\in\{0,1\}$.

**hergeleitet (a = 1, §3.5).** Die Projektion von $\operatorname{im}H$ auf $(L/L_0)^3$ annulliert $\bar H_0$, denn $\dim\bar H_0=16$, weil $H_0\cap T^3=0$. Ihr Rang ist also höchstens 2. Er ist nicht null, weil $L=\sum_i\operatorname{im}f_i$ und $L\ne L_0$. Für $\ell_u\ne0$ ist er genau 2 (alternierende $3\times3$-Matrix). Zwei unabhängige $\ell_u$ ergäben Rang 3. Deshalb hat $u\mapsto\ell_u$ den Rang 1 und auf $U/U_*$ einen nichtnull Kern. Der Kern der Projektion auf $\operatorname{im}H$ hat Dimension 16 und enthält $\bar H_0$, ist also gleich $\bar H_0$. Die Spalten zu $u$ liegen in $L_0^3\cap\operatorname{im}H=\bar H_0$. Anwenden von $\theta$ auf Hebungen gibt $x_iQ_j-x_jQ_i\in\theta(T^3)=VG$. Mit (PL) folgt $u-L_1\in\bigcap\ker f_i$, ein Widerspruch.

## 5. Stelle (v): (PL) und die beiden Koszul-Schlüsse

**hergeleitet (Koszul).** Es gilt $\theta\circ H=0$ auf $S_1^3$, nach Kommutativität. $\theta$ ist surjektiv, also ist $\dim\ker\theta=36-20=16$. Der Kern von $H$ auf $S_1^3$ ist $\{(x_3c,-x_2c,x_1c):c\in D\}$. Daraus folgt $\operatorname{rk}H|_{S_1^3}=16$ und $H_0=\ker\theta$. Aus $\theta(c_1G,c_2G,c_3G)=(\sum c_ix_i)G$ folgt $H_0\cap T^3=0$.

**hergeleitet (PL).** Der Beweis stimmt. Er stützt sich auf eine skalare Komponente $G^{(1)}\ne0$. Nach einem Basiswechsel teilt $x_1$ die Komponente $G^{(1)}$ nicht, und $\bar x_2$ teilt $G^{(1)}\bmod x_1$ nicht. Man vermeidet so höchstens zwei lineare Faktoren auf jeder Stufe. Voraussetzung und Schluss sind unter $GL(V)$ invariant. Alle Kürzungen sind Kürzungen durch Primelemente $x_1$ bzw. $\bar x_2$ in Polynomringen, komponentenweise. Ist $G$ reduzibel oder ein Quadrat, ändert das nichts.

**hergeleitet (a = 0, §3.4).** $\theta(\operatorname{im}H)$ hat Dimension $18-16=2$. Für $u\in U_e$ gilt $\theta(H(\cdot))=K_{12}+K_{13}+K_{23}$, daher $Z=\operatorname{span}\{K_{ij}(u)\}$. Für jedes $u$ mit nichtnull $K$ ist die Syzygie $\ell_1F_1+\ell_2F_2=0$ nichttrivial. Beide $\ell_i$ sind nicht null und nicht proportional. Sonst wäre $F_1$ oder $F_1+cF_2$ null, denn der Polynomring ist komponentenweise nullteilerfrei. So erhält man $Z=V_2G$. Weiter gilt $\ker\lambda_u=V_2$ für $\lambda_u\ne0$. Daraus folgt $\lambda_u\in V_2^\perp$, und $u\mapsto\lambda_u$ hat auf dem zweidimensionalen $U_e$ einen Kern. Das führt auf den ausgeschlossenen Fall $K\equiv0$.

**hergeleitet (Kontrollrechnung).** Ein Rechenblock, Laufzeit etwa 5 s, Python 3, exakte Arithmetik über $\mathbb F_p$. (a) `pl_koszul.py` prüft zwei Dinge. Erstens die Dimension des Lösungsraums $\{Q:V\to S_2:\ x_iQ_j-x_jQ_i\in VG\}$, die nach (PL) gleich $\dim S_1+\dim V^*=9$ sein muss, und die Nullversion mit Dimension 6. Zweitens $\operatorname{rk}H|_{S_1^3}=16$, $\dim\ker\theta=16$ und $H_0\cap T^3=0$. Geprüft für $p=2,3,5,2^{31}-1$, je acht Sonderfälle von $G$ und 200 Zufallsfälle. Dazu kam eine erschöpfende Prüfung über $\mathbb F_2$: alle 4032 $G$ mit erster Komponente ungleich null; die übrigen entstehen durch Vertauschen der Basis von $D$. Lösungsraumdimensionen ändern sich bei Körpererweiterung nicht. Das Ergebnis über $\mathbb F_2$ gilt daher auch über $\bar{\mathbb F}_2$ und testet Charakteristik 2 echt. (b) `inv_check.py` prüft an der Zerlegung `verfahren/4x2x4-r26-s001.json` mit $m=4$ drei Aussagen: $W(a^{(1)}(x)b^{(0)}(y))=x\otimes y$ an allen Basispaaren, $\dim C=3m+h$ bei $h$ gleich für drei Zufallsrichtungen $x_0$, und dass die Einschränkungen der $g_t$ ganz $\mathcal L^*$ aufspannen. Diese drei Aussagen gelten ohne Sättigung. (c) Das Profilskript aus §5 des Berichts habe ich unverändert ausgeführt. Es liefert dieselbe Ausgabe 139/3/1.

```text
(a) für jedes p in (2, 3, 5, 2^31-1):
    zero version dim: 6
    special ... PL dim 9 koszul (16, 16, 3)        [alle acht Sonderfälle]
    random G: 200 deviations: 0
    GF(2) exhaustive (first component nonzero): 4032 deviations: 0
(b) Samen 1 und 2, gleiche Ausgabe:
    W(a1(x) b0(y)) = x(x)y on all basis pairs: True (orientation tr=False)
    dim Pbar = 10  (l,h) for three random x_0: [(6, 11), (6, 11), (6, 11)]  dim C = 23  3m+h = [23, 23, 23]
    dim L = 6  rank of {g_t|L} = 6
(c) saturated 139 / after FR and DIM 3 / after STR 1 [(8, 12, 18, 0, 2, [2])]
```

**offen.** Ränge an Zufallsstellen sind nur untere Schranken der generischen Ränge. Ein Beispiel mit $\upsilon=0$ gibt es nicht. (KON), (FR), (STR) und (Q20) konnten daher nicht an einer echten gesättigten Zerlegung getestet werden. Das wäre auch nicht zu erwarten, wenn der Bericht stimmt. Die Rechnung ersetzt den Beweis nicht.

## 6. Übernommene Eingänge, nicht erneut geprüft

**übernommen (Quellen wie im Bericht).** Die Normalform mit (B4) und (SN) aus der n4-Beweisfassung §2. Das Weglassen von Nulltermen relativ zur bekannten Untergrenze 62 aus `N4Large.lean`. Das Yang-Budget $h\le l+6$ und die Sternschranke $2h\ge3\rho+l+2\delta$ mit $j\le2\delta$ aus der Länge-62-Vorarbeit §§1–2 und der Beweisfassung §2.2. Das Nennerargument (N) und die Bilanz (SB), die die DS-Gegenlesung mit dem Urteil „trägt“ gelesen hat. Das Punktklassen-Lemma aus Moonshot §4.1, ebenda gelesen. Die polare Identität (R) habe ich selbst nachgerechnet (§3).

## 7. Präzisierungen (keine Reparatur nötig)

**hergeleitet.**
1. §2.2 des Berichts: Die Generizität von $x_0$ für verschiedene Pencilebenen muss vor der Definition von $z_t,v_t,d_t$ feststehen. Das geht, weil die Ebenen $\ell_t$ nicht von $x_0$ abhängen. Ausschreiben wäre gut.
2. §3.2: Es sollte ausdrücklich dastehen, dass $x_0'$ gleichzeitig alle Generizitätsbedingungen von Ansatz 1 erfüllen muss, dazu $s(x_0')=2$ und die Nichtnull-Bedingung. Der Bericht sagt das nur mit „bei generischer Wahl“. Es ist richtig, weil $\bar P_D$ nicht von der generischen Wahl abhängt.
3. §3.3/§3.5: Der Buchstabe $F$ in $T=FG$ ist der Grundkörper $k(z)$, nicht eine Sternabbildung $F_x$.
4. §3.4: Der Schluss „die Formen in Klammern liegen in $V_2$“ kürzt stillschweigend durch $G\ne0$, nach $\ell G\in V_2G\Rightarrow\ell\in V_2$. Das ist zulässig, weil $S_\bullet$ ein freier Modul über einem Integritätsring ist.
5. §3.5: Für den Rang 2 der Projektion wird benutzt, dass ihr Kern auf $\operatorname{im}H$ genau $\bar H_0$ ist. Das folgt aus $\dim=18-2=16=\dim\bar H_0$ und braucht $H_0\cap T^3=0$ aus §3.3. Dieser Querverweis fehlt im Text.
6. §1: Für die Invarianz von $h$ genügen eine Einheit $u$ und eine Basis $x_0,\dots,x_3$. Weitere Generizität ist nicht nötig.
7. §0 des Berichts: Die Aussage gilt für jede Zerlegung mit $\upsilon=0$ und hängt nicht von der Vollständigkeit des Zahlenfilters ab (siehe §0 oben). Es wäre gut, das in der Ergebniszeile so zu sagen.

**offen.** Nicht Gegenstand dieser Lesung: die 75 Profile mit $\upsilon=1$, die 24 mit $\upsilon=2$, die Korrektheit des alten ganzzahligen Filters und die Eingänge in §6. Daraus folgt keine Aussage über $R_K(\langle4,2,10\rangle)\ge63$.

## Anhang: Skripte

Aufruf: `python3 pl_koszul.py 1` und `python3 inv_check.py verfahren/4x2x4-r26-s001.json <Samen>`.

`pl_koszul.py`:

```python
# Control computation for (PL) and the Koszul ranks of section 3.3-3.5
# (report erkundung/n2n/chatgpt-4210-gesaettigt.md). Linear algebra over GF(p).
# Polynomials in x1,x2,x3 with coefficients in D = GF(p)^2 (vector valued).
import itertools, random, sys

def monos(d):
    return [e for e in itertools.product(range(d+1), repeat=3) if sum(e) == d]
M1, M2, M3 = monos(1), monos(2), monos(3)
I2 = {e: i for i, e in enumerate(M2)}
I3 = {e: i for i, e in enumerate(M3)}
X = [(1,0,0), (0,1,0), (0,0,1)]
add = lambda a, b: tuple(i+j for i, j in zip(a, b))

def rank(rows, p):
    rows = [r[:] for r in rows if any(x % p for x in r)]
    rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        iv = pow(rows[rk][c], p-2, p) if p > 2 else 1
        rows[rk] = [x*iv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(x - f*y) % p for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk

# vector index helpers: S_k element = list of length 2*len(Mk), component (dcomp, mono)
def idx2(dc, e): return dc*len(M2) + I2[e]
def idx3(dc, e): return dc*len(M3) + I3[e]

def mul_lin_S2(lin, G, p):
    """lin: exponent of variable (one of X), G: S_2 vector -> S_3 vector"""
    out = [0]*(2*len(M3))
    for dc in range(2):
        for e in M2:
            c = G[idx2(dc, e)]
            if c:
                out[idx3(dc, add(lin, e))] = (out[idx3(dc, add(lin, e))] + c) % p
    return out

def pl_solution_dim(G, p, with_G=True):
    """dimension of {Q: V->S_2 : x_iQ_j - x_jQ_i in V*G (or =0)} ; unknowns Q_1..Q_3 (36), l_ij (9)"""
    nQ = 3*2*len(M2)            # 36
    nl = 9 if with_G else 0
    ncol = nQ + nl
    pairs = [(0,1), (0,2), (1,2)]
    # equations: for each pair, S_3 vector (20 coords) of x_i Q_j - x_j Q_i - l_ij G
    eqs = []
    for pi_, (i, j) in enumerate(pairs):
        block = [[0]*ncol for _ in range(2*len(M3))]
        for dc in range(2):
            for e in M2:
                # coefficient of Q_j at (dc,e): contributes x_i * mono
                r = idx3(dc, add(X[i], e))
                block[r][j*2*len(M2) + idx2(dc, e)] += 1
                r = idx3(dc, add(X[j], e))
                block[r][i*2*len(M2) + idx2(dc, e)] -= 1
        if with_G:
            for v in range(3):
                xg = mul_lin_S2(X[v], G, p)
                for r in range(len(xg)):
                    block[r][nQ + 3*pi_ + v] -= xg[r]
        eqs += [[x % p for x in row] for row in block]
    return ncol - rank(eqs, p)

def koszul_checks(G, p):
    # H on S_1^3 -> S_2^3, theta: S_2^3 -> S_3 ; check rank H = 16, dim ker theta = 16,
    # H_0 cap T^3 = 0 for T = F*G
    n1, n2 = 2*len(M1), 2*len(M2)
    I1 = {e: i for i, e in enumerate(M1)}
    def x_times_S1(var, dc, e):
        v = [0]*n2; v[dc*len(M2) + I2[add(X[var], e)]] = 1; return v
    cols = []
    for comp in range(3):          # v_comp
        for dc in range(2):
            for e in M1:
                out = [0]*(3*n2)
                # H(v1,v2,v3) = (x2 v1 + x3 v2, -x1 v1 + x3 v3, -x1 v2 - x2 v3)
                terms = {0: [(0, 1, 1), (1, 0, -1)],      # v1: +x2 in slot0, -x1 in slot1
                         1: [(0, 2, 1), (2, 0, -1)],      # v2: +x3 in slot0, -x1 in slot2
                         2: [(1, 2, 1), (2, 1, -1)]}[comp] # v3: +x3 in slot1, -x2 in slot2
                for slot, var, sg in terms:
                    w = x_times_S1(var, dc, e)
                    for k in range(n2):
                        out[slot*n2 + k] = (out[slot*n2 + k] + sg*w[k]) % p
                cols.append(out)
    rH = rank(cols, p)
    # theta rank
    th = []
    for slot in range(3):
        for dc in range(2):
            for e in M2:
                v = [0]*(2*len(M3)); v[idx3(dc, add(X[slot], e))] = 1; th.append(v)
    rth = rank(th, p)
    TG = []
    for slot in range(3):
        v = [0]*(3*n2); v[slot*n2:(slot+1)*n2] = G[:]; TG.append(v)
    rsum = rank(cols + TG, p)
    return rH, 36 - rth, rsum - rH  # expect 16, 16, 3 (=> H0 cap T^3 = 0)

def special_Gs(p):
    def G_from(c1, c2):
        v = [0]*(2*len(M2))
        for e, c in c1.items(): v[idx2(0, e)] = c % p
        for e, c in c2.items(): v[idx2(1, e)] = c % p
        return v
    e11, e22, e33 = (2,0,0), (0,2,0), (0,0,2)
    e12, e13, e23 = (1,1,0), (1,0,1), (0,1,1)
    return {
        'x1^2 (0)': G_from({e11: 1}, {}),
        'x1^2, x1^2': G_from({e11: 1}, {e11: 1}),
        'x1x2 (0)': G_from({e12: 1}, {}),
        'x1x2, x1x3': G_from({e12: 1}, {e13: 1}),
        'x1^2, x2^2': G_from({e11: 1}, {e22: 1}),
        'x1^2+x2^2, 0': G_from({e11: 1, e22: 1}, {}),
        'x1^2+x2^2+x3^2, x1x2': G_from({e11: 1, e22: 1, e33: 1}, {e12: 1}),
        'x1x2+x3^2, 0': G_from({e12: 1, e33: 1}, {}),
    }

if __name__ == '__main__':
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    for p in (2, 3, 5, 2**31-1):
        print('p =', p, ' zero version dim:', pl_solution_dim([0]*12, p, with_G=False))
        for name, G in special_Gs(p).items():
            print('  special', name, 'PL dim', pl_solution_dim(G, p), 'koszul', koszul_checks(G, p))
        bad = 0; n = 0
        for _ in range(200):
            G = [random.randrange(p) for _ in range(12)]
            if not any(G): continue
            n += 1
            d = pl_solution_dim(G, p); k = koszul_checks(G, p)
            if d != 9 or k != (16, 16, 3): bad += 1; print('  DEVIATION', G, d, k)
        print('  random G:', n, 'deviations:', bad)
    # exhaustive over GF(2): all G = (G1, G2) in S_2 with G1 != 0 (4032 cases); the cases
    # G1 = 0, G2 != 0 arise from these by swapping the basis of D
    p = 2; bad = 0; n = 0
    for c1 in range(1, 64):
        for c2 in range(64):
            G = [(c1 >> i) & 1 for i in range(6)] + [(c2 >> i) & 1 for i in range(6)]
            n += 1
            d = pl_solution_dim(G, p); k = koszul_checks(G, p)
            if d != 9 or k != (16, 16, 3): bad += 1; print('  DEVIATION GF(2)', G, d, k)
    print('GF(2) exhaustive (first component nonzero):', n, 'deviations:', bad)
```

`inv_check.py`:

```python
# Control computation for report section 1 (dim C = 3m + h, independent of x_0) and for the
# two ingredients of (FR): W(a^(1)(x) b^(0)(y)) = x (x) y, and {C_t (x) B_t} span L^* (L = ker M).
# Generic slice z mod p; ranks at random points are lower bounds of the generic ranks.
import json, sys, random
p = 2**31 - 1
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
d = json.load(open(sys.argv[1])); n, m, r = d['n'], d['m'], d['rank']
def fr(s):
    s = str(s)
    if '/' in s:
        a, b = s.split('/'); return int(a)*pow(int(b), p-2, p) % p
    return int(s) % p
U = [[[fr(c) for c in row] for row in P['u']] for P in d['products']]
V = [[[fr(c) for c in row] for row in P['v']] for P in d['products']]
Wt = [[[fr(c) for c in row] for row in P['w']] for P in d['products']]
def rank(vecs):
    rows = [list(v) for v in vecs if any(v)]; rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]; iv = pow(rows[rk][c], p-2, p)
        rows[rk] = [x*iv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]; rows[i] = [(x - f*y) % p for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk
def nullspace(rows_, ncol):
    rows = [list(v) for v in rows_]; piv = []; rk = 0
    for c in range(ncol):
        pr = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if pr is None: continue
        rows[rk], rows[pr] = rows[pr], rows[rk]; iv = pow(rows[rk][c], p-2, p)
        rows[rk] = [x*iv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]; rows[i] = [(x - f*y) % p for x, y in zip(rows[i], rows[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(ncol) if c not in piv]; ker = []
    for fc in free:
        v = [0]*ncol; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = (-rows[i][fc]) % p
        ker.append(v)
    return ker
mul = lambda x, y: [a*b % p for a, b in zip(x, y)]
E = lambda N, i: [1 if k == i else 0 for k in range(N)]
A_ = lambda x: [sum(x[i]*U[t][i][0] for i in range(n)) % p for t in range(r)]
C_ = lambda x: [sum(x[i]*U[t][i][1] for i in range(n)) % p for t in range(r)]
B_ = lambda y: [sum(y[j]*V[t][1][j] for j in range(m)) % p for t in range(r)]
J_ = lambda y: [sum(-y[j]*V[t][0][j] for j in range(m)) % p for t in range(r)]
a_of = lambda z, x: [(a + z*c) % p for a, c in zip(A_(x), C_(x))]
b_of = lambda z, y: [(b + z*j) % p for b, j in zip(B_(y), J_(y))]
def Wapply(c, tr):
    out = [0]*(n*m)
    for t in range(r):
        if c[t]:
            for i in range(n):
                for j in range(m):
                    out[i*m+j] = (out[i*m+j] + c[t]*(Wt[t][j][i] if tr else Wt[t][i][j])) % p
    return out
tr = next(tr for tr in (False, True)
          if all(Wapply(mul(C_(E(n, i)), B_(E(m, j))), tr) == E(n*m, i*m+j) for i in range(n) for j in range(m)))
print('W(a1(x) b0(y)) = x(x)y on all basis pairs: True (orientation tr=%s)' % tr)
rnd = lambda: random.randrange(1, p)
z = rnd()
# unnormalised product evaluation N(x(x)y) = a(x) b(y): kernel is L, independent of x_0
cols = [mul(a_of(z, E(n, i)), b_of(z, E(m, j))) for i in range(n) for j in range(m)]
Lz = nullspace([[cols[ij][s] for ij in range(n*m)] for s in range(r)], n*m)
dimPbar = n*m - len(Lz)
# C in X (x) F^r : x_a (x) N(x_b (x) y) - x_b (x) N(x_a (x) y), standard basis of X
def kron(i, v):
    out = [0]*(n*r); out[i*r:(i+1)*r] = v; return out
Crel = []
for a_ in range(n):
    for b_ in range(a_+1, n):
        for j in range(m):
            va = cols[a_*m + j]; vb = cols[b_*m + j]
            Crel.append([(x - y) % p for x, y in zip(kron(a_, vb), kron(b_, va))])
dimC = rank(Crel)
def h_for(x0):
    u = a_of(z, x0); assert all(u); ui = [pow(v, p-2, p) for v in u]
    xs = [[rnd() for _ in range(n)] for _ in range(n-1)]
    qs = [mul(a_of(z, x), ui) for x in xs]
    B = [b_of(z, E(m, j)) for j in range(m)]
    P = [mul(q, bb) for q in [[1]*r] + qs for bb in B]; l = rank(P) - m
    def blk(v, i): out = [0]*(3*r); out[i*r:(i+1)*r] = v; return out
    add = lambda x, y: [(a+b) % p for a, b in zip(x, y)]; neg = lambda x: [(-a) % p for a in x]
    Hc = []
    for bj in B:
        Hc.append(add(blk(mul(qs[1], bj), 0), neg(blk(mul(qs[0], bj), 1))))
        Hc.append(add(blk(mul(qs[2], bj), 0), neg(blk(mul(qs[0], bj), 2))))
        Hc.append(add(blk(mul(qs[2], bj), 1), neg(blk(mul(qs[1], bj), 2))))
    h = rank(Hc + [blk(v, i) for i in range(3) for v in B]) - 3*m
    return l, h
res = [h_for([rnd() for _ in range(n)]) for _ in range(3)]
print('dim Pbar =', dimPbar, ' (l,h) for three random x_0:', res, ' dim C =', dimC,
      ' 3m+h =', [3*m + h for l, h in res])
# g_t = C_t (x) B_t restricted to L: span L^* ?
g = [[sum(U[t][i][1]*V[t][1][j]*zeta[i*m+j] for i in range(n) for j in range(m)) % p for zeta in Lz] for t in range(r)]
print('dim L =', len(Lz), ' rank of {g_t|L} =', rank(g))
```
