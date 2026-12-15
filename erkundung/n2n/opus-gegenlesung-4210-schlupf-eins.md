Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „4210, Länge 62: Schlupf eins — Ausschluss bis auf zwei Profile“

## 0. Urteil

**Urteil: trägt.** In `erkundung/n2n/chatgpt-4210-schlupf-eins.md` habe ich an keiner der fünf Stellen aus §6 des Berichts eine Lücke gefunden, die einen Schluss kippt. Dasselbe gilt für die beiden vollständigen Ausschlüsse $\eta_1=1$ und $\eta_2=1$ (§2.2) und für den Ausschluss der echt bewegten Ausnahmegerade (§3.3). Relativ zu den Eingängen in §8 unten gilt also: Jede Zerlegung von $\langle4,2,10\rangle$ der Länge 62 mit $\upsilon=1$ hat $\Delta=1$, $\eta_1=\eta_2=0$ und eines der beiden Profile $(7,11,16,0,3)$ oder $(7,12,17,0,3)$. Das gilt über jedem Körper. Ich habe keine Reparatur gebraucht. Es folgen sieben Präzisierungen (§9). Eine davon stärkt die Aussage: Der Ausschluss hängt nicht vom ganzzahligen 238er-Filter ab (§7.2).

**übernommen (Quelle: Git).** Lesestand ist `ac41ae749dc3e04b21cd8742f779bd5673b48c51` („Ablage Schlupf eins, kleinste Dimension drei, Uebergabe fuer Fensterwechsel“). Das ist der erste Commit auf `main`, der `erkundung/n2n/auftrag-opus-gegenlesung-4210-schlupf-eins.md` enthält. Die gelesenen Dateien sind dort und an der Spitze `6119200` (Merge #1236) zeichengleich. Gelesen habe ich:
- `CLAUDE.md`;
- `erkundung/n2n/chatgpt-4210-schlupf-eins.md` vollständig;
- als Eingänge `erkundung/n2n/opus-gegenlesung-ds.md` und `erkundung/n2n/opus-gegenlesung-4210-gesaettigt.md`, beide vollständig;
- `erkundung/n2n/chatgpt-moonshot-4210.md` §§2–5 und `erkundung/n2n/chatgpt-4210-gesaettigt.md` §§0–2.4.

Für die Kontrollrechnung kam `verfahren/4x2x4-r26-s001.json` dazu. Ins Projektgedächtnis eingeblendete Prüfurteile habe ich nicht gesehen.

**offen.** Diese Lesung ist keine Prüfung im Sinne von Abschnitt 5 des Protokolls und keine Lean-Formalisierung. Sie setzt keinen Status. Die Eingänge in §8 habe ich nicht erneut bewiesen. Die offenen Profile in §3.6 des Berichts waren nicht Gegenstand des Auftrags.

**Notation.** Wie im Bericht: $a_t(z)=A_t+zC_t$, $b_t(z)=B_t+zJ_t$, $M_z(x\otimes y)=(a_t(x)b_t(y))_t$, $\mathcal L_z=\ker M_z$ und $R_z=\mathcal L_z^\perp=\operatorname{span}_F\{a_t(z)\otimes b_t(z)\}$. Es gelten $\dim R_z=10+l$ und $\dim\mathcal L_z=30-l$. Für einen Unterraum $V\subseteq X$ ist $R_V=R_z|_{V\otimes Y}$. Sein Annulator in $V\otimes Y$ ist genau $\mathcal L_z\cap(V\otimes Y)$. Deshalb ist „$R_V$ konstant“ gleichwertig mit „$\mathcal L_V$ konstant“, wie im Bericht behauptet.

## 1. Stelle (i): (ROOT-V)/(FR-V) auf einer konstanten linken Scheibe

**Erste Lücke: keine.**

**hergeleitet (Zeilen mit $a_t|_V\equiv0$).** Ist $a_t|_V=0$ als Pencil, dann gilt $A_t|_V=C_t|_V=0$. Die Zeile ist in $R_V$ also null. Auch $g_t=C_t|_V\otimes B_t$ ist null. In der gemischten Identität $W(CB)=I$, eingeschränkt auf $V\otimes Y$, ist ihr Beitrag $(C_t\otimes B_t)(\zeta)=0$. Das „Weglassen“ ändert daher nichts. Solche Zeilen sind automatisch inaktiv, und der Beweis braucht keine Sonderbehandlung (Präzisierung 1).

**hergeleitet (gemischte Ausgabe).** $W(CB)=I$ folgt aus der zweiten und der vierten Gleichung von (B4). Für $\zeta\in\mathcal L_V$ gilt $\zeta=\sum_tg_t(\zeta)O_t$, mit $O_t=W(e_t)\in X\otimes Y$. Die $O_t$ liegen im Allgemeinen nicht in $V\otimes Y$. Gebraucht wird aber nur, dass aus $g_t(\zeta)=0$ für alle $t$ folgt $\zeta=0$. Das gilt, und $g_t(\zeta)$ ist auf $\mathcal L_V$ wohldefiniert. Also spannen die $g_t$ den Raum $\mathcal L_V^*=(V\otimes Y)^*/R_V$ auf.

**hergeleitet (Pencil-Koeffizienten, Aktivität).** $R_V$ ist konstant, und $a_t|_V\otimes b_t\in R_V$ ist ein Polynom vom Grad zwei in $z$ mit konstanten Koeffizienten. Projiziert man auf $(V\otimes Y)^*_k/R_V^k$, sieht man, dass jeder Koeffizient einzeln in $R_V$ liegt. Ist die Zeile links statisch, also $a_t|_V=\lambda p$, dann folgen $p\otimes B_t\in R_V$ und $p\otimes J_t\in R_V$, also $g_t=0$. Ist sie rechts statisch, also $b_t=\mu w$, dann folgen $A_t|_V\otimes w\in R_V$ und $C_t|_V\otimes w\in R_V$, also ebenfalls $g_t=0$.

**hergeleitet (Wurzelauswertung).** Für aktives $t$ ist $C_t|_V\ne0$. Die Spezialisierung bei $z_t=-A_t(v)/C_t(v)\in k$ geschieht in einem Polynom mit Koeffizienten in $R_V^k$ und ist deshalb zulässig. Es gilt $p_t\ne0$, weil $A_t|_V$ und $C_t|_V$ unabhängig sind, und $d_t\ne0$, weil $B_t$ und $J_t$ unabhängig sind. Weiter ist $R_{V,0}\cong(M_z(V\otimes Y)/M_z(v\otimes Y))^*$. Für jedes $x\in V$ folgt $\{r(x,-):r\in R_{V,0}\}=\operatorname{im}(F^v_x)^*=(\ker F^v_x)^\perp$. Damit ist $B_*\subseteq D_V(v)^\perp$. Weil die $g_t$ ganz $\mathcal L_V^*$ aufspannen und $g_t\in V^*\otimes B_*$ modulo $R_V$ liegt, gilt $(V\otimes Y)^*=R_V+V^*\otimes B_*$. Das gibt $\mathcal L_V\cap(V\otimes D_V(v))=0$.

Für die Rückkehr gilt $x\otimes y-v\otimes E^V_yx\in\mathcal L_V$. Sie ist eindeutig, weil $M_z(v,\cdot)$ nach (SN) injektiv ist. Konstant ist sie, weil $\mathcal L_V$ konstant ist. Ein Element des Kerns von $x\otimes y\mapsto E^V_yx$ liegt also in $\mathcal L_V\cap(V\otimes D_V(v))=0$. Das ist (FR-V).

**hergeleitet ((SV) auf der Scheibe).** Der Rang der Sterne $F^v_x$ ist für alle $x$ höchstens $\rho_V$. Grund: Alle $(\rho_V+1)$-Minoren verschwinden auf $V$ identisch, und dasselbe gilt dann über $F(T)$. Der Nullblock und die Graphdarstellung des Kerns folgen wie in der gesättigten Gegenlesung §2. Aus $p_t(x_1)\ne0$ folgt $p_t(x_1+Tx_i)\ne0$ als Polynom in $T$. Das gibt $d_V\le k_V-j_V-\delta_V=\rho_V-\delta_V$.

**hergeleitet ((ROOT-V) und Striktheit).** Es gilt $\dim\mathcal L_V=10n'-(10+l_V)$. Der Raum $\operatorname{span}\{p_t\otimes d_t\}$ liegt in $R_V\cap(V^*\otimes B_*)$. Die Kontraktion mit einem generischen $x\in V$ bildet ihn auf ganz $B_*$ ab. Also gilt $\dim\mathcal L_V\le n'd_V-d_V$.

Zur Striktheit bei $n'\ge3$: Zwei verschiedene Pencilebenen in $V^*$ schneiden sich höchstens in einer Geraden $L_{12}$. Ihre Schnitte mit $v^\perp$ sind Geraden, denn $C_t(v)\ne0$. Diese Geraden stimmen nur überein, wenn $v\in L_{12}^\perp$. Das sind endlich viele Hyperebenen, die man vermeidet. Der Koeffizientenvergleich und die Gruppensumme $\dim\mathcal L_V\le d_V$ sind wortgleich zu (STR) und stimmen.

**hergeleitet (Generizität von $v$).** $v\in V$ muss gleichzeitig vier Bedingungen erfüllen:
- $C_t(v)\ne0$ für alle aktiven $t$;
- $a_t(v)\ne0$ für alle Zeilen mit $a_t|_V\not\equiv0$;
- die Hyperebenen aus der Striktheit vermeiden;
- generische Werte von $s_V$ und $\rho_V$ haben.

Über unendlichem $k$ ist das möglich. Bei mehreren gleichzeitig gewählten Richtungen (§3.2, §3.3) gilt dasselbe für endlich viele Bedingungen.

**hergeleitet (Maximalrang für spezielle Richtungen, §1 des Berichts).** Es gilt $\operatorname{rk}F^v_x=\dim(M_z(v,Y)+M_z(x,Y))-10$. Das ist der Rang einer $62\times20$-Matrix, die polynomial in $(v,x)$ ist. Ihr Maximum ist der generische Wert $10+\rho$. Folglich gilt $\operatorname{rk}F^v_x\le\rho$ für alle $v,x$ über $F$ und über $F(T)$.

Für $\dim D(v)\ge s$ gilt: $D(v)$ ist die Projektion des Kerns des Systems $x_i\otimes y-v\otimes y_i'\in\mathcal L_z$ ($i=1,2,3$), mit einer Basis $v,x_1,x_2,x_3$. Nach (SN) ist diese Projektion injektiv. Die Kerndimension ist generisch minimal. Also gilt $\dim D(v)\ge s$ für jedes $v$. Wegen $D(v)\subseteq D_V(v)$ für $v\in V$ folgt $s_V\ge s$.

## 2. Stelle (ii): (CS) bei nichtstabilen Dualräumen

**Erste Lücke: keine.**

**hergeleitet ($R^c$).** Annulliert $r\in R^c$ alle Koeffizientenvektoren einer polynomialen Basis von $\mathcal L_z$, dann gilt $r\in R_z$. Annulliert umgekehrt $\phi_w\in R_w\otimes k(z,w)$ den Raum $\mathcal L_z$, dann verschwindet $\phi_w(\zeta_z)$ als Polynom in $z$ über $k(w)$. Daraus folgt $\phi_w\in R^c\otimes k(w)$. Die Umbenennung $w\to z$ gibt die Aussage über $k(z)$. Das ist der Satz „Koeffizientenvergleich in $w$“ des Berichts.

**hergeleitet (statische Summanden in $R^c$).** Die Eigenschaft „statisch“ einer Punktklasse ($a_t=u_tp_C$ mit konstantem $p_C$) hängt nicht vom Schnitt ab. Die Rechnung $\phi_w(\zeta_z)=\langle h_w,\operatorname{diag}(u(z)/u(w))C_z\zeta_z\rangle=0$ aus der DS-Gegenlesung §3.2 gilt für jeden statisch getragenen Summanden. Sie braucht keine Stabilität des ganzen Raums und keine Übereinstimmung der Fasern bei $z$ und $w$.

**hergeleitet (Fall 2a).** $D^\vee$ ist $A$-stabil. Seine Klassensummanden liegen in $D^\vee\subseteq H^\vee$ und sind daher statisch. Folglich gilt $\dim_kR^c\ge\dim D^\vee=9+l$. Gleichheit folgt, weil sonst $R_z=R^c\otimes F$ konstant wäre. Dann gilt (CS) mit $S=\operatorname{span}_k\{A_t,C_t\}$ für eine Zeile außerhalb $R^c\otimes F$. Dabei ist $1\le\dim S\le2$.

**hergeleitet (Fall 2b, Struktur).**
- Die Rechnung $\ell_b(d)[ae]=\ell_a(d)[be]$ modulo $H^\vee$ stimmt. Sie benutzt nur $bd'\in AD^\vee=H^\vee$ für $d'\in D^\vee$.
- Gäbe es kein $a$ mit $[ae]\ne0$, wäre $H^\vee$ stabil. Wäre $\ell_a=0$, wären alle $\ell_b=0$, und $D^\vee$ wäre stabil. Daraus folgen $\ell_b=c_b\ell_a$, $B=\ker(b\mapsto c_b)$, $\dim B=3$ und $1\in B$.
- $B$ erhält $D^\vee$ und $AD^\vee$. Die Faserprojektoren sind Interpolationspolynome in einem generischen Element von $B$.
- Auf einer Faser $I\ne I_*$ gilt $AD_I^\vee\subseteq H^\vee\cap F^I=H_I^\vee=D_I^\vee$, weil $A$ diagonal ist. Diese Fasern zerfallen also nach statischen Klassen.
- Auf $I_*$ gilt $H_I^\vee=(AD^\vee)_I=AD_I^\vee$. Deshalb ist $D_I^\vee\ne0$ und $\dim H_I^\vee\ge2$. Bei nur einer Punktklasse in $I_*$ wirkte $A$ dort skalar, und es gäbe kein Wachstum. Also ist $\dim V_z=2$.

**hergeleitet (Polargument bei $S=0$).** Angenommen $S=0$. Wären die führenden Koeffizienten $f_1,g_1$ abhängig, also $\alpha f_1+\beta g_1=0$ mit $(\alpha,\beta)\in k^2\setminus0$, dann wäre $\alpha f+\beta g$ ein konstanter Nichtnullvektor in $V_z$. Ebenso folgt die Unabhängigkeit von $f(z_0),g(z_0)$ für jedes $z_0\in\bar k$: Andernfalls wäre $\alpha f+\beta g=(z-z_0)(\alpha f_1+\beta g_1)$. Nach der Cramerschen Regel mit einem $2\times2$-Minor, der bei $z_0$ nicht verschwindet, sind $\alpha(z),\beta(z)$ dort regulär, also polynomial. Der Gradvergleich mit unabhängigen $f_1,g_1$ zwingt $\alpha,\beta\in k$. Dann gilt $\dot a_t=a_t\circ T$ auf $I_*$, also $c_x=q_{Tx}$ auf $I_*$. Mit (F) und $h^\vee\perp P$ folgt $H_I^\vee=0$, ein Widerspruch. Hier wird $k=\bar k$ gebraucht. Der Bericht hat die Konstanten ausdrücklich so erweitert.

**hergeleitet (Ausnahmeformel bei $\dim S=1$).** Wäre $\bar f=f\bmod ke_0$ projektiv statisch, dann wäre $V_z=\langle e_0,w\rangle$ konstant, im Widerspruch zu $\dim S=1$. Für $t\in I_*$ ist $a_t=\alpha(z)e_0+\gamma(z)f$. Modulo $e_0$ gilt $\bar a_t=\gamma\bar f$ mit bewegtem $\bar f$. Wähle konstante $x,x'\in e_0^\perp$ mit $\bar f(x)=1$ und $\bar f(x')=z$. Dann sind $\gamma$ und $z\gamma$ linear, also $\gamma\in k$. Damit ist $\alpha e_0=a_t-\gamma f$ vom Grad höchstens eins. Mit $e_0T=0$ und $fT=\dot f$ gilt auf $I_*$
$$c_x=q_{Tx}+e_0(x)\,\dot p/u,$$
also $\phi(x,y)=e_0(x)\langle h^\vee,(\dot p/u)b(y)\rangle$, das heißt $\phi\in Fe_0\otimes Y^*$. Der Fall $\gamma_t=0$ ist eingeschlossen.

**hergeleitet ($\dim S=2$).** Für konstantes $x\in S^\perp$ ist $a_t(x)\equiv0$ auf $I_*$. Daraus folgt $A_t(x)=C_t(x)=0$, also $c_x=0$ auf $I_*$. Das gilt $F$-linear auf ganz $S^\perp\otimes F$.

**hergeleitet ((CS) im Fall 2b).** Der Raum $H^\vee$ ist die Summe aus $H_{I_*}^\vee$ und den statischen Klassensummanden der übrigen Fasern. Die zugehörigen Funktionale spannen $R_z$ auf. Daraus folgt (CS) mit $\dim(R_z\cap(S\otimes Y^*))\ge\dim H_I^\vee\ge2$.

## 3. Stelle (iii): (VAR), Maximalrang, die zwei Rückkehrbilder in (PZ)

**Erste Lücke: keine.**

**hergeleitet ((VAR)).** Über $F(t)$ ist $I+tA'$ invertierbar, und der Rang von $T_0+tT_1$ ist $q$ plus der Rang des Schur-Komplements $tD'-t^2C'(I+tA')^{-1}B'$. Nach Division durch $t$ liegen die Einträge im lokalen Ring $F[t]_{(t)}$. Die $(\rho-q+1)$-Minoren verschwinden in $F(t)$, also auch nach Auswertung bei $t=0$. Damit gilt $\operatorname{rk}D'\le\rho-q$. Es wird nirgends durch 2 geteilt.

**hergeleitet ((Z2) und $q$).** Der Kern der Restriktion $R_z\to(Z\otimes Y)^*$ ist $R_z\cap(Z^\perp\otimes Y^*)=G_z$. Daraus folgt $\dim G_z=(10+l)-(10+q)=l-q$. Wegen $S\subseteq Z^\perp=S_Z$ gibt (CS) $R_z=R^c+G_z$. Für jede Basis $v,v'$ von $Z$ ist $F^v_{v'}$ surjektiv auf $M_z(Z\otimes Y)/M_z(v,Y)$, hat also Rang $q$. Daraus folgt $D_Z(v)=\ker F^v_{v'}$ mit Dimension $10-q$. (FR-V) gibt $q\ge5$, Stelle (i) gibt $q\le\rho$.

**hergeleitet ((VZ)).** $T_x$ auf $R_{z,0}$ ist dual zu $F^v_x$. Es gilt $T_{v'}+tT_x=T_{v'+tx}$, und dessen Rang ist nach Stelle (i) über $F(t)$ höchstens $\rho$. Weiter ist $\operatorname{im}T_{v'}=D_Z(v)^\perp$, und $G_z\subseteq\ker T_{v'}$ gilt, weil $G_z$ auf $Z\otimes Y$ verschwindet. (VAR) gibt dann (VZ) für jedes $x\in X$. Für jede andere generische Normierungsrichtung $w\in Z$ gilt (VZ) ebenso, mit $D_Z(w)$.

**hergeleitet (kommutative Rückkehr, Transport).** Koordinatenweise gilt $a(v)\,b(E_yx)=a(x)\,b(y)$ für $x\in Z$ und $y\in D_Z(v)$. Daraus folgt
$$a(v)\cdot M(x,E_yw)=a(x)a(w)b(y)=a(v)\cdot M(w,E_yx).$$
Kürzen darf man nur an Koordinaten mit $a_t(v)\ne0$. Für generisches $v\in Z$ ist $a_t(v)=0$ genau dann, wenn $a_t|_Z\equiv0$. Dort sind beide Seiten null, denn $M(x,\cdot)_t=a_t(x)b_t(\cdot)$ und $M(w,\cdot)_t$ verschwinden für $x,w\in Z$. Also gilt $M(x,E_yw)=M(w,E_yx)$ für alle $x\in Z$ (Präzisierung 2).

Damit liegt $E^Z_w(D_Z(v))$ in $D_Z(w)$. Nach (FR-V) ist $E^Z_w$ injektiv, und beide Räume haben Dimension $10-q$, also sind sie gleich. Für zwei unabhängige Richtungen $w_1,w_2$ ist die Summe direkt (FR-V), und es gilt $Y_0=D_Z(w_1)\oplus D_Z(w_2)$ mit Dimension $2(10-q)$. $Y_0$ ist konstant und enthält $D_Z(v)$, weil $E_yv=y$.

**hergeleitet ((PZ)).** Für jedes $x$ bettet sich $B_x|_{Y_0}$ in $B_x|_{D_Z(w_1)}\oplus B_x|_{D_Z(w_2)}$ ein. Das gibt
$$\dim B_x\le(10-\dim Y_0)+2(\rho-q)=2\rho-10.$$
$r\in G_z$ verschwindet auf $Z$, ist also durch $r(x_3,-)$ und $r(x_4,-)$ bestimmt. Daraus folgt $l-q\le4\rho-20$. $G_z\ne0$ gilt, weil sonst $R_z=R^c\otimes F$ konstant wäre. Folgerungen: $\rho\ge6$ und $l\le5\rho-20$. Die Schranke für $B_x$ gilt für jedes $x$, nicht nur generisch. Das braucht die Einbettung.

## 4. Stelle (iv): (FR-lokal)

**Erste Lücke: keine.**

**hergeleitet (Konstanz).** Sei $y\in B^\perp$ und $v\in Z$. Für $s\otimes\beta\in S_Z\otimes B$ gilt $(s\otimes\beta)(x\otimes y)=s(x)\beta(y)=0$ und $(s\otimes\beta)(v\otimes y')=s(v)\beta(y')=0$. Die Bedingung $x\otimes y-v\otimes y'\in\mathcal L_z$, also $\perp R^c+G_z$, ist daher gleichwertig mit $\perp R^c$. Das ist ein lineares System über $k$. Deshalb ist $D'$ die Projektion eines über $k$ definierten Lösungsraums. Die Rückkehr ist nach (SN) eindeutig, also konstant. Ebenso gilt $\mathcal L_z\cap(X\otimes D')=(R^c)^\perp\cap(X\otimes D')$, weil $G_z$ auf $X\otimes D'$ verschwindet. Injektivität der vollen Rückkehr ist gleichwertig mit $\mathcal L_z\cap(X\otimes D')=0$. Konstante $\zeta$ auszuschließen genügt also.

**hergeleitet (Zeilen mit $a_t(v)\equiv0$).** Die unnormierte Rückkehrgleichung lautet $a_t(x)b_t(y)=a_t(v)b_t(E_yx)=0$ für alle $x$. Wegen $a_t\ne0$ (kein Nullterm) gibt es ein $x$ mit $a_t(x)\ne0$. Daraus folgt $b_t(y)=0$ für alle $y\in D'$. Die Koordinate $t$ von $(\dot ab)(\zeta)$ ist $\sum_i\dot a_t(x_i)b_t(y_i)=0$. Es wird nirgends durch $a_t(v)$ geteilt.

**hergeleitet (statische und bewegte Zeilen).** An einer statischen Zeile ist $\dot a_t=(\dot\lambda/\lambda)a_t$, also $(\dot ab)(\zeta)_t=(\dot\lambda/\lambda)(M\zeta)_t=0$. An einer bewegten Zeile mit $u_t\ne0$ gilt $b_t(E_yx)=\gamma_t(y)a_t(x)$, wobei $E_yx$ für konstante $x,y$ konstant ist. Wähle $x,x'$ mit $(A_t(x),C_t(x))=(1,0)$ und $(A_t(x'),C_t(x'))=(0,1)$. Dann sind $\gamma_t(y)$ und $z\gamma_t(y)$ linear, also $\gamma_t(y)\in k$. Aus $(M\zeta)_t=u_t\,a_t(x^*)=0$ mit konstantem $x^*=\sum_i\gamma_t(y_i)x_i$ folgen $A_t(x^*)=C_t(x^*)=0$ und $(\dot ab)(\zeta)_t=u_t\dot a_t(x^*)=0$. Mit $W(\dot ab)=I$ folgt $\zeta=0$, also $4\dim D'\le10$. Weder die Konstanz des ganzen $R_z$ noch eine Generizität von $v$ über $v\in Z$ hinaus wird gebraucht. $\dim D(v)\ge s$ geht nur in die Anwendungen ein (Stelle (i)).

## 5. Stelle (v): Auswertungslemma und (BG) bei $q=5$, $\rho=6$, rechte Ableitung

**Erste Lücke: keine.**

**hergeleitet ($l=10$ und $q=6$).** Bei $l=10$ gibt (PZ) $q=6$. Nullschlupf in (VZ) gibt $G_z\subseteq S_Z\otimes Y_0^\perp$, ein Raum der Dimension $2\cdot2=4=\dim G_z$. Also ist $G_z$ konstant, und damit auch $R_z$. Das schließt Ansatz 1 aus, und zwar für jedes $s$ und $\delta$. Bei $l\in\{8,9\}$ und $q=6$ gilt $D(v)\subseteq D_Z(v)\subseteq Y_0=B_0^\perp$. Daraus folgt $\dim(D(v)\cap B_0^\perp)\ge s=4>2$.

**hergeleitet ($q=5$, Identifikation).** Es gilt $\dim Y_0=10$. Die Abbildung $Z\otimes D_5\to Y$, $x\otimes y\mapsto E^Z_yx$, ist ein konstanter Isomorphismus, und $D_Z(w)=E^Z_w(D_5)$. Für jedes $x$ gilt $\dim B_x\le2$. Für generische konstante $w$ gilt $\operatorname{rk}(B_x\to D_5^*,\ \beta\mapsto\beta(E_\cdot w))\le1$. Diese Abbildung ist linear in $w$. Ihre $2\times2$-Minoren verschwinden auf einer dichten Menge, also identisch. Die Aussage gilt damit für alle $w\in Z$ über $F$.

**hergeleitet (Hilfslemma).** Hat $\beta_1$ Rang zwei, dann gelten $\beta_2(e_i)=c_i\beta_1(e_i)$, weil die Auswertung bei $e_i$ Rang höchstens eins hat. Die Auswertung bei $e_1+e_2$ erzwingt $c_1=c_2$, also wäre $\beta_2\parallel\beta_1$. Also haben beide Rang eins. Verschiedene Bildgeraden ergäben bei $w$ mit $\lambda_1(w)\lambda_2(w)\ne0$ Rang zwei. Das ist charakteristikfrei.

**hergeleitet ((BG)).** Wäre $\dim B_x\le1$ generisch, dann könnte $G_z\hookrightarrow B_x\oplus B_{x'}$ mit $g\ge3$ nicht gelten. Sind $\gamma_x$ und $\gamma_{x'}$ unabhängig, dann gilt $B_x\cap B_{x'}=0$. Die Abbildung $r\mapsto r(x+x',-)$ wäre dann auf $G_z$ injektiv, mit Bild in $B_{x+x'}$ der Dimension höchstens zwei, im Widerspruch zu $g\ge3$. Also gibt es eine gemeinsame Gerade. Durch Linearität in $x$ modulo $Z$ gilt dann (BG).

**hergeleitet (Fall 2a).** $C:=R^c\cap(S_Z\otimes Y^*)=G_z\cap(R^c\otimes F)$ ist konstant und hat Dimension mindestens $g-1\ge2$. Das Argument des Berichts mit zwei Schnitten stimmt. Kürzer geht es so: Ein konstantes $0\ne c\in C$ liegt in $(S_Z\otimes Z^*)\otimes F\gamma_z$. Sein rechtes Bild ist eine konstante Gerade, und die ist $F\gamma_z$ (Präzisierung 3).

**hergeleitet (Fall 2b, rechte Ableitung).**
- Nach §3.3 gilt $S=V_z$, und $\dim S=2$ erzwingt $Z=S^\perp$ und $S_Z=S$.
- Für $t\in I_*$ gilt $a_t\otimes b_t\in G_z$. Mit $a_t\ne0$ folgt $b_t\in Z^*\otimes F\gamma_z$.
- Die $2\times2$-Minoren von $B_t+zJ_t$ verschwinden identisch, also auch ihr konstanter Koeffizient und ihr $z^2$-Koeffizient. Damit haben $B_t$ und $J_t$ Rang höchstens eins.
- Ist $F\gamma_z$ bewegt, dann sind $B_t\ne0$ und $J_t\ne0$ (sonst wäre die rechte Richtung konstant), und ihre rechten Faktoren sind unabhängig. Generischer Rang eins erzwingt dann proportionale linke Faktoren, also $b_t=\ell_t\otimes g_t(z)$.
- Alle $g_t$ liegen in derselben bewegten Geraden und sind daher konstante Vielfache eines festen $g$.
- Mit $T=I_Z\otimes T_D$ und $g\circ T_D=\dot g$ gilt $\dot b_t=b_t\circ T$ auf $I_*$. Die zweite Paarung von (F) lautet $\phi(x,y)=-\langle h^\vee,q_x\dot b(y)\rangle$. Mit $h^\vee\perp P$ wird sie null, also $H_I^\vee=0$, ein Widerspruch.

Ich habe die Gleichheit der beiden Paarungen in (F) auch numerisch bestätigt (§7.3).

**hergeleitet (Schluss).** Es gilt $B^\perp=Z\otimes\ker\gamma$ und $D_Z(v)\cap B^\perp=E_v(\ker\gamma)$ mit Dimension vier. Der Kern $D(v)$ liegt in $D_Z(v)$, hat Dimension mindestens vier und liegt in einem fünfdimensionalen Raum. Daraus folgt $\dim(D(v)\cap B^\perp)\ge3>2$.

## 6. Die drei Ausschlüsse

**hergeleitet ($\eta_1=1$ und $\eta_2=1$).** In beiden Fällen ist $\Delta=0$, also $D^\vee=H^\vee$. Wegen $AD^\vee\subseteq H^\vee$ ist $H^\vee$ stabil. Der (KON)-Beweis der gesättigten Gegenlesung §1 benutzt nur die Stabilität von $H^\vee$, nicht $\eta_1=\eta_2=0$. Also ist $\mathcal L_z$ konstant. Das Lemma aus §2.1 mit $V=X$ und generischem $v$ gibt $s\le2$ und $30-l<3(\rho-\delta)$. Dabei gilt $s_V=s$, $\rho_V=\rho$ und $\delta_V=\delta$. Mit (ST) folgt $20+5\delta<2l\le24$, also $\delta=0$, $j=0$ und $\rho\ge8$. Aber $3\rho\le22$. Das ist ein Widerspruch. Der Schluss ist eine direkte Rechnung und gilt für jede Zerlegung mit $\upsilon=1$ und konstantem $R_z$, unabhängig vom Zahlenfilter. Das gilt auch für $\Delta=1$ mit stabilem $H^\vee$.

**hergeleitet (echt bewegte Ausnahmegerade, §3.3).**
- $V=S^\perp$ hat Dimension 3. Der Kern der Restriktion $R_z\to(V\otimes Y)^*$ ist $R_z\cap(S\otimes Y^*)$ und hat Dimension mindestens zwei. Daraus folgt $l_V\le l-2\le10$. $R_V=R^c|_{V\otimes Y}$ ist konstant.
- (FR-V) gibt $s_V\le3$. Mit zwei Sternen und gemeinsamem Kern null gilt $f_2(N)=B_2'(N)$, also $\delta_V=j_V$.
- (Z3) mit Striktheit für $n'=3$ und $\dim\mathcal L_V=20-l_V\ge10>0$ gibt $\rho_V\ge7$. Andererseits gilt $\rho_V\le\rho\le7$, weil $3\rho\le22$ nach (ST). Also ist $\rho=7$.
- Nach (ST) gilt dann $l\ge11+2\delta$, also $\delta=0$, $j=0$ und $s=3$. Daraus folgen $s_V=3$, $k_V=7$, und $D_V(v)$ ist der Kern des Sterns.
- (VAR) mit Nullschlupf gibt: $r(x,-)$ annulliert $D_V(w_i)$ für drei generische $w_i$. Der Transport geht mit derselben Kürzungsbemerkung wie in §3 oben. Die Summe ist direkt (FR-V) und hat Dimension 9.
- Also gilt $R_z\cap(S\otimes Y^*)\subseteq e_0\otimes(\text{Gerade})$ und hat Dimension höchstens eins. Das widerspricht der unteren Schranke zwei.

Der Schluss stimmt. Die Abhängigkeit vom Filter (s = 3 bei ρ = 7) lässt sich durch (ST) ersetzen.

## 7. Kontrollrechnung

Ein Rechenblock, Python 3, Laufzeit unter einer Minute.

### 7.1 Profilskript des Berichts

**hergeleitet.** Das Skript aus §5 des Berichts habe ich unverändert ausgeführt. Die Ausgabe ist wortgleich:

```text
slack [(0, 139), (1, 75), (2, 24)]
slack 1 by rho [(3, 16), (4, 22), (5, 24), (6, 11), (7, 2)]
rho >= 6 13
pair bound 6 [(6, 8, 13, 0, 4), (6, 9, 14, 0, 4), (6, 10, 15, 1, 3), (6, 10, 15, 1, 2), (7, 11, 16, 0, 3), (7, 12, 17, 0, 3)]
remaining after rho=6 exclusion 2 [(7, 11, 16, 0, 3), (7, 12, 17, 0, 3)]
```

### 7.2 Ohne den 238er-Filter

**hergeleitet.** `frei.py` zählt alle ganzzahligen $(\rho,l,h,\delta,s)$ mit $h=l+5$, $\rho\le l\le12$, $3\rho+2\delta\le l+10$, $j=10-s-\rho\ge0$, $j\le2\delta$ und $\delta\le2j$. Die letzte Bedingung ist trivial, weil $\dim(f_2(N)+f_3(N))\le2j$. Danach wendet es $\rho\ge6$ und $l\le5\rho-20$ an. Ausgabe:

```text
ST only 1651
rho>=6 and l<=5rho-20 [(6, 10, 15, 1, 2), (6, 10, 15, 1, 3), (6, 8, 13, 0, 4), (6, 9, 14, 0, 4), (6, 10, 15, 0, 4), (7, 11, 16, 0, 3), (7, 12, 17, 0, 3)]
```

Gegenüber dem Filter kommt nur $(6,10,15,0,4)$ hinzu. Der $l=10$-Schluss in §3.5 des Berichts benutzt weder $s$ noch $\delta$ und schließt es mit aus. Für $l\in\{8,9\}$ erzwingt (ST) bei $\rho=6$ schon $\delta=0$, $j=0$ und $s=4$. Damit gilt das Ergebnis für jede Zerlegung mit $\upsilon=1$, nicht nur für die 75 gezählten Fünftupel.

### 7.3 Ausnahmefaser an einer echten Zerlegung

**hergeleitet.** `ausnahme.py` rechnet an `verfahren/4x2x4-r26-s001.json`, also an $\langle4,2,4\rangle$, Länge 26. Die DS-Gegenlesung §4 hat gezeigt: Dort gilt $\Delta=1$, und beide Dualräume sind nicht stabil. Das ist der Fall 2b, allerdings bei $m=4$. Das Skript bestimmt $\ell_a$, die Hyperebene $B$, die Fasern und die wachsende Faser $I_*$. Den konstanten Teil $S$ der Ausnahmeebene berechnet es als Schnitt von $V_z$ an sechs Zufallsstellen. Dann prüft es zwei Dinge: ob $\phi(x,-)=0$ für $x\in S^\perp$ und alle Funktionale von $H_I^\vee$ gilt, und ob die beiden Paarungen in (F) übereinstimmen. Die Samen 1, 2 und 3 liefern dieselbe Ausgabe:

```text
dim Dv 9 dim Hv 10
rank of (ell_a) over a in A basis: 1  ell_1 = 0: True
dim B = 3
fibres 14  growing fibres 1
I_* = [1, 6, 8, 17, 19, 22]  dim H_I 3  dim D_I 2
dim V_z at z0: 2
dim S (constant part): 2
dim H_I 3
phi(x,-)=0 for x in S^perp, all phi of H_I: True
pairings (F) agree: True
```

**hergeleitet.** Die Struktur aus §3.1 des Berichts tritt genau so auf: Rang eins der $\ell_a$, $\dim B=3$, genau eine wachsende Faser, $\dim V_z=2$ und $\dim H_I^\vee=\dim D_I^\vee+1\ge2$. Die Ausnahmeebene ist dort konstant ($\dim S=2$), und die Funktionale haben linken Träger $S$, wie das Lemma sagt.

**offen.** Das Beispiel hat $m=4$, nicht $m=10$. Es testet die $m$-unabhängigen Teile von Stelle (ii), nicht (PZ), (FR-lokal) oder §3.3–3.5. Ränge an Zufallsstellen über $\mathbb F_p$ sind untere Schranken der generischen Ränge. Die Rechnung ersetzt den Beweis nicht.

## 8. Übernommene Eingänge, nicht erneut geprüft

**übernommen (Quellen wie im Bericht).**
- Die Normalform mit (B4) und (SN) aus der n4-Beweisfassung §2.
- Der Ausschluss von Nulltermen relativ zur unteren Schranke 62.
- Aus der Länge-62-Vorarbeit: $l\le12$, die Sternschranke $2h\ge3\rho+l+2\delta$ und $j\le2\delta$.
- (KW), (DS), (SB) und der stabile Teil von (ZS), gelesen in der DS-Gegenlesung.
- (KON), (ROOT), (FR), (SV) und (STR), gelesen in der gesättigten Gegenlesung.

Den nichtstabilen Teil der Dualklassifikation (Fall 2b) habe ich in §2 oben selbst nachgerechnet. Den inneren Rückkehrkern $D_0=0$ benutzt der eigentliche Ausschluss nicht.

## 9. Präzisierungen (keine Reparatur nötig)

**hergeleitet.**
1. §2.1: Zeilen mit $a_t|_V\equiv0$ muss man nicht weglassen. Sie sind automatisch inaktiv und tragen weder zu $R_V$ noch zu $W(CB)|_{V\otimes Y}$ bei. Die Generizitätsbedingungen an $v$ sollten aufgezählt werden: $C_t(v)\ne0$ für aktive $t$, $a_t(v)\ne0$ für $a_t|_V\not\equiv0$, die Hyperebenen der Striktheit und generische Werte von $s_V$ und $\rho_V$.
2. §3.2 und §3.3: Die „kommutative Rückkehr“ $M(x,E_yw)=M(w,E_yx)$ kürzt durch $a(v)$. Das ist nur an Koordinaten mit $a_t(v)\ne0$ zulässig. An den übrigen ist $a_t|_Z\equiv0$ (bzw. $a_t|_V\equiv0$), und beide Seiten verschwinden. Das sollte im Text stehen.
3. §3.5, Fall 2a: Die Konstanz von $F\gamma_z$ folgt direkt. Ein konstantes Nichtnull-Element von $R^c\cap(S_Z\otimes Y^*)\subseteq(S_Z\otimes Z^*)\otimes F\gamma_z$ hat eine konstante rechte Bildgerade, und die ist $F\gamma_z$.
4. §3.5: Die Ausdehnung der Rangschranke $\le1$ von generischen konstanten $w$ auf alle $w\in Z$ über $F$ geht über die $2\times2$-Minoren einer in $w$ linearen Abbildung $B_x\to D_5^*$. Das steht im Bericht nur als Halbsatz.
5. §3.3: Die Bedingungen $\rho\le7$ und $s=3$ bei $\rho=7$ folgen direkt aus (ST): $3\rho\le22$, und bei $\rho=7$ gilt $l\ge11+2\delta$, also $\delta=j=0$. Der Verweis auf die Profilliste ist entbehrlich.
6. §0 und §5: Das Ergebnis hängt nicht vom 238er-Filter ab (§7.2). Man kann es so formulieren: Jede Zerlegung der Länge 62 mit $\upsilon=1$ hat $\Delta=1$ und $(\rho,l,h,\delta,s)\in\{(7,11,16,0,3),(7,12,17,0,3)\}$. „73 der 75“ ist die Zählung im alten Filter.
7. §3.1: Für das Polargument bei $S=0$ wird $k=\bar k$ gebraucht. Sonst müsste man für die Cramer-Regel die Stellen über $\bar k$ auswerten. Der Bericht erweitert die Konstanten in §1. Ein Verweis an dieser Stelle wäre gut.

**offen.** Nicht Gegenstand dieser Lesung waren:
- die beiden Restprofile mit $\rho=7$ (§3.6 des Berichts). Den hergeleiteten Teil dort ($q\ne7$) habe ich gelesen, er folgt wie §3.5 aus Nullschlupf und (FR-lokal);
- die Übersicht in §4 des Berichts zu (Q20) und (PL);
- die 24 Profile mit $\upsilon=2$;
- die Eingänge in §8.

Eine Aussage über $R_K(\langle4,2,10\rangle)\ge63$ folgt aus dieser Lesung nicht.

## Anhang: Skripte

Aufrufe: `python3 frei.py` und `python3 ausnahme.py verfahren/4x2x4-r26-s001.json <Samen>`.

`frei.py`:

```python
# Slack-one profiles from (ST), j<=2*delta and delta<=2*j only (no 238-filter)
P=[]
for rho in range(0,11):
 for s in range(0,11):
  j=10-s-rho
  if j<0: continue
  for delta in range(0,2*j+1):
   if j>2*delta: continue
   for l in range(rho,13):
    h=l+5
    if 3*rho+2*delta<=l+10: P.append((rho,l,h,delta,s))
print('ST only',len(P))
P2=[p for p in P if p[0]>=6 and p[1]<=5*p[0]-20]
print('rho>=6 and l<=5rho-20',P2)
```

`ausnahme.py`:

```python
# Check of the lemma "constant part of the exceptional plane" (report 4210 slack one, sec. 3.1)
# on a decomposition of <4,2,m> with Delta=1 and both dual spaces non-stable.
# Generic slice z mod p; ranks at random points are lower bounds of the generic ranks.
import json, sys, random
p=2**31-1
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
d=json.load(open(sys.argv[1])); n,m,r=d['n'],d['m'],d['rank']
def fr(s):
    s=str(s)
    if '/' in s: a,b=s.split('/'); return int(a)*pow(int(b),p-2,p)%p
    return int(s)%p
U=[[[fr(c) for c in row] for row in P['u']] for P in d['products']]
V=[[[fr(c) for c in row] for row in P['v']] for P in d['products']]
Wt=[[[fr(c) for c in row] for row in P['w']] for P in d['products']]
inv=lambda a: pow(a,p-2,p)
def rref(vecs,ncol):
    rows=[list(v) for v in vecs]; piv=[]; rk=0
    for c in range(ncol):
        pr=next((i for i in range(rk,len(rows)) if rows[i][c]%p),None)
        if pr is None: continue
        rows[rk],rows[pr]=rows[pr],rows[rk]; iv=inv(rows[rk][c]); rows[rk]=[x*iv%p for x in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]:
                f=rows[i][c]; rows[i]=[(x-f*y)%p for x,y in zip(rows[i],rows[rk])]
        piv.append(c); rk+=1
    return rows[:rk],piv
def rank(vecs): return len(rref(vecs,len(vecs[0]))[0]) if vecs else 0
def basis(vecs):
    out=[]
    for v in vecs:
        if rank(out+[v])>len(out): out.append(v)
    return out
def nullspace(Mrows,ncol):
    rows,piv=rref(Mrows,ncol); free=[c for c in range(ncol) if c not in piv]; ker=[]
    for fc in free:
        v=[0]*ncol; v[fc]=1
        for i,pc in enumerate(piv): v[pc]=(-rows[i][fc])%p
        ker.append(v)
    return ker
def solve(basisvecs,target):
    # coefficients c with sum c_i basis_i = target (assumes solvable)
    k=len(basisvecs); N=len(target)
    aug=[[basisvecs[i][s] for i in range(k)]+[target[s]] for s in range(N)]
    rows,piv=rref(aug,k+1); assert k not in piv
    c=[0]*k
    for i,pc in enumerate(piv): c[pc]=rows[i][k]
    return c
mul=lambda x,y:[a*b%p for a,b in zip(x,y)]
def a_of(z,x): return [sum(x[i]*(U[t][i][0]+z*U[t][i][1]) for i in range(n))%p for t in range(r)]
def adot(x): return [sum(x[i]*U[t][i][1] for i in range(n))%p for t in range(r)]
def b_of(z,y): return [sum(y[j]*(-z*V[t][0][j]+V[t][1][j]) for j in range(m))%p for t in range(r)]
E=lambda N,i:[1 if k==i else 0 for k in range(N)]
def Wapply(c,tr):
    out=[0]*(n*m)
    for t in range(r):
        if c[t]:
            for i in range(n):
                for j in range(m):
                    out[i*m+j]=(out[i*m+j]+c[t]*(Wt[t][j][i] if tr else Wt[t][i][j]))%p
    return out
rnd=lambda: random.randrange(1,p)
z0=rnd()
tr=next(tr for tr in (False,True) if all(Wapply(mul(adot(E(n,i)),b_of(z0,E(m,j))),tr)==E(n*m,i*m+j) for i in range(n) for j in range(m)))
x0=[rnd() for _ in range(n)]; xs=[x0]+[[rnd() for _ in range(n)] for _ in range(n-1)]
u=a_of(z0,x0); assert all(u); ui=[inv(v) for v in u]
q=lambda x: mul(a_of(z0,x),ui); c=lambda x: mul(adot(x),ui)
Wh=lambda v: Wapply(mul(v,u),tr)
Whrows=[[Wh(E(r,t))[k] for t in range(r)] for k in range(n*m)]
K=nullspace(Whrows,r)
qs=[q(x) for x in xs]
AK=basis([mul(a,v) for a in qs for v in K]); Dv=nullspace(AK,r)
Mcols=[mul(q(E(n,i)),b_of(z0,E(m,j))) for i in range(n) for j in range(m)]
MWh=[[sum(Mcols[ij][s]*Whrows[ij][t] for ij in range(n*m))%p for t in range(r)] for s in range(r)]
Hv=basis(MWh)
print('dim Dv',len(Dv),'dim Hv',len(Hv))
e=next(h for h in Hv if rank(Dv+[h])>len(Dv)); Hb=Dv+[e]
ell=[[solve(Hb,mul(a,dd))[-1] for dd in Dv] for a in qs]
print('rank of (ell_a) over a in A basis:',rank(ell),' ell_1 = 0:',not any(ell[0]))
Bc=nullspace([[ell[i][k] for i in range(n)] for k in range(len(Dv))],n)  # coefficient vectors c with sum c_i ell_i = 0
print('dim B =',len(Bc))
Bel=[[sum(cc[i]*qs[i][t] for i in range(n))%p for t in range(r)] for cc in Bc]
fib={}
for t in range(r): fib.setdefault(tuple(b[t] for b in Bel),[]).append(t)
def inter_dim(S,I):
    ext=[E(r,t) for t in I]; return len(S)+len(I)-rank(S+ext)
Istar=[I for I in fib.values() if inter_dim(Hv,I)!=inter_dim(Dv,I)]
print('fibres',len(fib),' growing fibres',len(Istar))
I=Istar[0]; print('I_* =',I,' dim H_I',inter_dim(Hv,I),' dim D_I',inter_dim(Dv,I))
# exceptional plane V_z = span{a_t(z): t in I_*}, its constant part S = intersection over several random z
def Vz(z): return basis([[ (U[t][i][0]+z*U[t][i][1])%p for i in range(n)] for t in I])
print('dim V_z at z0:',len(Vz(z0)))
S=Vz(rnd())
for _ in range(5):
    T=Vz(rnd())
    # intersection of span S and span T
    if not S: break
    rel=nullspace([[S[i][k] for i in range(len(S))]+[T[i][k] for i in range(len(T))] for k in range(n)],len(S)+len(T))
    S=basis([[sum(v[i]*S[i][k] for i in range(len(S)))%p for k in range(n)] for v in rel])
print('dim S (constant part):',len(S))
Sperp=nullspace(S,n) if S else [E(n,i) for i in range(n)]
# functionals of H_I: h in Hv supported on I; phi(x(x)y)=<h, c_x b(y)>
ext=[E(r,t) for t in I]
# H_I = Hv cap F^I: solve sum a_i Hv_i = sum b_t e_t
rel=nullspace([[Hv[i][s] for i in range(len(Hv))]+[(-ext[k][s])%p for k in range(len(I))] for s in range(r)],len(Hv)+len(I))
HI=basis([[sum(v[i]*Hv[i][s] for i in range(len(Hv)))%p for s in range(r)] for v in rel])
print('dim H_I',len(HI))
ok=True
for h in HI:
    for x in Sperp:
        vals=[sum(h[t]*c(x)[t]*b_of(z0,E(m,j))[t] for t in range(r))%p for j in range(m)]
        if any(vals): ok=False
print('phi(x,-)=0 for x in S^perp, all phi of H_I:',ok)
# second pairing check: phi(x,y) = -<h, q_x bdot(y)>
bdot=lambda y:[sum(-y[j]*V[t][0][j] for j in range(m))%p for t in range(r)]
h=HI[0]; x=[rnd() for _ in range(n)]
print('pairings (F) agree:',all((sum(h[t]*c(x)[t]*b_of(z0,E(m,j))[t] for t in range(r))+sum(h[t]*q(x)[t]*bdot(E(m,j))[t] for t in range(r)))%p==0 for j in range(m)))
```
