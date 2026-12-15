Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „4210, Länge 62: Ausschluss der beiden letzten Profile mit Schlupf eins“

## 0. Urteil

**Urteil: trägt.** In `erkundung/n2n/chatgpt-4210-rho7.md` habe ich an keiner der fünf Stellen aus §4 des Berichts eine Lücke gefunden, die einen Schluss kippt. Ich habe keine Reparatur gebraucht. Relativ zu den Eingängen in §7 unten gilt: Keine Zerlegung von $\langle4,2,10\rangle$ der Länge 62 mit $\Delta=1$ hat das Profil $(7,11,16,0,3)$ oder $(7,12,17,0,3)$. Das gilt über jedem Körper, auch in Charakteristik 2 und 3. Zusammen mit den Eingängen sind damit alle Zerlegungen der Länge 62 mit $\upsilon\le1$ ausgeschlossen. Die 24 Profile mit $\upsilon=2$ bleiben offen. In §8 stehen sechs Präzisierungen, die keine Aussage ändern.

**übernommen (Quelle: Git).** Lesestand ist `36fcb2431508f0ffc2a7025a163b0b7755a2c599` („Ablage letzte Profile Schlupf eins, drei Auftraege“). Das ist der erste Commit auf `main`, der `erkundung/n2n/auftrag-opus-gegenlesung-4210-rho7.md` enthält. Gelesen habe ich:
- `CLAUDE.md`;
- `erkundung/n2n/chatgpt-4210-rho7.md`, vollständig;
- als Eingänge `erkundung/n2n/opus-gegenlesung-ds.md` (§§0–2), `erkundung/n2n/opus-gegenlesung-4210-schlupf-eins.md` (vollständig), `erkundung/n2n/chatgpt-4210-schlupf-eins.md` (vollständig) und `erkundung/n2n/chatgpt-4210-gesaettigt.md` (§§0–2.2).

Diese Dateien sind am Lesestand und an der Spitze `fe87577` (Merge #1241) zeichengleich. Eine Ausnahme gibt es: `opus-gegenlesung-4210-schlupf-eins.md` liegt am Lesestand noch nicht vor. Sie kam mit `c511149` (Merge #1238) dazu. Ich habe sie an der Spitze `fe87577` gelesen. `opus-gegenlesung-4210-gesaettigt.md` habe ich nicht selbst gelesen. Ihr Urteil kenne ich nur aus den Zitaten in den beiden anderen Gegenlesungen. Ins Projektgedächtnis eingeblendete Prüfurteile habe ich nicht gesehen.

**offen.** Diese Lesung ist keine Prüfung im Sinne von Abschnitt 5 des Protokolls und keine Lean-Formalisierung. Sie setzt keinen Status. Die Eingänge in §7 habe ich nicht erneut hergeleitet.

**Notation.** Wie im Bericht: $X=F^4$, $Y=F^{10}$, $F=k(z)$ mit $k=\bar k$. Weiter $a_t(z)=A_t+zC_t$, $b_t(z)=B_t+zJ_t$, $M_z(x\otimes y)=(a_t(x)b_t(y))_t$, $\mathcal L_z=\ker M_z$ und $R_z=\mathcal L_z^\perp$ mit $\dim R_z=10+l$. $R^c$ ist der konstante Anteil, $S=Z^\perp$, $G_z=R_z\cap(S\otimes Y^*)$ und $g=l-q$. Weiter $B_z=\{r(x,-):r\in G_z,x\in X\}$, $b=\dim B_z$, $\bar B_z=B_z|_{Y_0}$, $p=\dim\bar B_z$ und $E_0=Y_0^\perp$. „Konstant“ heißt: über $k$ definiert.

## 1. Stelle 1: Lemma (RP)

**Erste Lücke: keine.**

**hergeleitet (konstanter Teil vor der Quotientierung).** $J_c$ ist der $F$-Spann von $J_z\cap V_k^*$. Also gilt $J_c\subseteq J_z$ und $J_c\cap V_k^*=J_z\cap V_k^*$. Weil $J_c$ über $k$ definiert ist, ist der Kern der Projektion $\pi:V_F^*\to(V_k^*/(J_c\cap V_k^*))_F$ genau $J_c$. Angenommen, ein $w\in J_z$ hat ein konstantes Bild $\pi(w)=\bar c\ne0$. Wähle $\tilde c\in V_k^*$ mit $\pi(\tilde c)=\bar c$. Dann gilt $w-\tilde c\in\ker\pi=J_c\subseteq J_z$, also $\tilde c\in J_z\cap V_k^*\subseteq\ker\pi$. Das widerspricht $\bar c\ne0$. Der Schluss des Berichts stimmt also. Die Reihenfolge „erst konstanten Teil abziehen, dann quotientieren“ ist dafür wesentlich, und der Bericht hält sie ein.

**hergeleitet (führende Koeffizienten und endliche Stellen).** Die $f_i=\pi(p_{t_i})$ bilden eine $F$-Basis von $\pi(J_z)$. Gilt $\sum c_if_i^{(1)}=0$ mit $c\in k^d\setminus0$, dann ist $\sum c_if_i$ konstant. Wegen der $F$-Unabhängigkeit ist es nicht null. Das widerspricht dem vorigen Absatz. Gilt $\sum c_if_i(z_0)=0$ für ein $z_0\in k$, dann ist $\sum c_if_i=(z-z_0)\sum c_if_i^{(1)}$. Der zweite Faktor ist ein nichtnull konstanter Vektor in $\pi(J_z)$, wieder ein Widerspruch. Beides stimmt.

**hergeleitet (Pol- und Gradschluss).** Sei $f=\sum\alpha_if_i$ mit $\alpha_i\in F$. Angenommen, ein $\alpha_i$ hat bei $z_0$ einen Pol, und $m\ge1$ ist die höchste Polordnung. Multipliziert man mit $(z-z_0)^m$ und wertet bei $z_0$ aus, erhält man links null und rechts $\sum c_if_i(z_0)$. Dabei sind die $c_i\in k$ die Laurent-Leitkoeffizienten, nicht alle null. Das widerspricht der Unabhängigkeit bei $z_0$. Hier wird $k=\bar k$ gebraucht: Erst dann liegen alle Pole eines Elements von $k(z)$ in $k$ (Präzisierung 1). Also sind die $\alpha_i$ Polynome. Sei $D=\max\deg\alpha_i\ge1$. Der $z^{D+1}$-Koeffizient von $\sum\alpha_if_i$ ist $\sum c_if_i^{(1)}$, summiert über die Indizes mit Grad $D$. Er ist nicht null, aber $\deg f\le1$. Also gilt $\alpha_i\in k$.

**hergeleitet (Korrektur durch $T$).** Die Hebungen $\tilde f_i=p_{t_i}$ und eine konstante Basis $c_j$ von $J_c$ sind über $F$ unabhängig: Man wendet $\pi$ an, dann folgt der Rest. Ein $T$ mit $\tilde f_i\circ T=\dot{\tilde f}_i$ und $c_j\circ T=0$ existiert, weil $T^*$ auf einer Basisergänzung frei wählbar ist. Damit verschwindet $J_c\circ T$. Für eine beliebige Zeile gilt $\pi(p_t)=\sum\alpha_if_i$ mit $\alpha_i\in k$. Also ist $p_t-\sum\alpha_i\tilde f_i=e_0+ze_1$ mit $e_0,e_1\in J_c\cap V_k^*$. Es folgt

$$\dot p_t-p_t\circ T=\sum\alpha_i(\dot{\tilde f}_i-\tilde f_i\circ T)+e_1-(e_0+ze_1)\circ T=e_1\in J_c.$$

Das ist (RP), sogar mit konstantem Rest. Der Fall $d=0$ ist eingeschlossen. Die Ableitung ist nur der $z$-Koeffizient. Es wird nirgends dividiert, außer durch Elemente von $F$. Das Lemma gilt daher in jeder Charakteristik.

## 2. Stelle 2: (DC), Sonderfall $a_t(v)=0$, (FR-proj) und rechter Träger im Fall 2b

**Erste Lücke: keine.**

**hergeleitet ((ANN) und (SLICE)).** Für $y\in D(v)$ und $r\in G_z\subseteq R_z$ gilt $r(x,y)=r(v,E_yx)=0$, weil $r(v,-)=0$ für $v\in Z$. Das gilt für jedes $v\in Z_F\setminus0$. Für (SLICE): Für jede Basis $v,v'$ von $Z$ ist $F^v_{v'}$ surjektiv auf $M_z(Z\otimes Y)/M_z(v,Y)$. Dieser Raum hat Dimension $(10+q)-10$, also gilt $\dim N_v=10-q$ für alle $v\in Z_F\setminus0$. Die kommutative Rückkehr kürzt durch $a(v_0)$. Das ist nur an Koordinaten mit $a_t(v_0)\ne0$ erlaubt. An den übrigen gilt für generisches konstantes $v_0$ schon $a_t|_Z\equiv0$, und beide Seiten verschwinden (vgl. Präzisierung 2 der Schlupf-eins-Gegenlesung). Damit gilt $E^Z_v(D_q)\subseteq N_v$, und Gleichheit folgt aus (FR-V) und dem Dimensionsvergleich.

**hergeleitet ((DC)).** $M^c(v,-)$ ist für jedes $v\in Z_F\setminus0$ injektiv. Aus $M^c(v\otimes y)=0$ folgt nämlich, dass $R^c$ auf $v\otimes y\in Z\otimes Y$ verschwindet, also auch $R_z|_{Z\otimes Y}=R^c|_{Z\otimes Y}$. Dann ist $M_z(v\otimes y)=0$, und (SN) gibt $y=0$. Derselbe Schluss gibt $D^c(v)\subseteq N_v$. Zu (DC):
- „$\supseteq$“: Sei $y\in D^c(v)\cap B_z^\perp$ und $\zeta=x\otimes y-v\otimes E^c_yx$. Dann gilt $\zeta\perp R^c$ nach Definition. Für $r\in G_z$ gilt $r(\zeta)=r(x,y)-r(v,E^c_yx)=0-0$. Wegen $R_z=R^c+G_z$ aus (Z2) folgt $\zeta\in\mathcal L_z$.
- „$\subseteq$“: Aus $\mathcal L_z\subseteq(R^c)^\perp$, der Eindeutigkeit der Rückkehr und (ANN).

**hergeleitet ((FR-proj), Sonderfall $a_t(v)=0$).** Ist $D(v)$ für ein konstantes $v$ konstant, dann ist $E=E^c|_{D(v)}$ konstant, und $\ker E$ wird von konstanten $\zeta$ aufgespannt. Für sie gilt $\zeta=\zeta-v\otimes E\zeta\in\mathcal L_z$. Ich gehe die Zeilen einzeln durch:
- **$a_t(v)\equiv0$:** Es gilt $a_t(x)b_t(y)=0$ für alle $x$. Wegen $a_t\ne0$ folgt $b_t|_{D(v)}=0$. Die Koordinate $t$ von $(\dot ab)(\zeta)$ verschwindet, ohne dass durch $a_t(v)$ geteilt wird.
- **Statisch, also $A_t,C_t$ abhängig:** $\dot a_t$ ist ein $F$-Vielfaches von $a_t$, und $M_z\zeta=0$. Das schließt die Grenzfälle $C_t=0$ und $A_t=0$ ein.
- **Bewegt mit $a_t(v)\not\equiv0$:** Wähle konstante $x,x'$ mit $a_t(x)=1$ und $a_t(x')=z$. Dann sind $\gamma_t$ und $z\gamma_t$ linear, also ist $\gamma_t\in k$. Aus $(M_z\zeta)_t=a_t(v)\,a_t(x^*)=0$ mit konstantem $x^*$ folgt $A_t(x^*)=C_t(x^*)=0$, also $(\dot ab)(\zeta)_t=0$.

Die drei Fälle sind erschöpfend. (B4) gibt $\zeta=0$. Damit ist $E$ injektiv, also $4\dim D(v)\le10$. Andererseits gilt $\dim D(v)\ge s=3$ für jedes $v\ne0$ (Schlupf eins §1, gegengelesen). Das ist ein Widerspruch. Der Zusatz über $\bar B_z$ stimmt: Wegen $D^c(v)\subseteq N_v\subseteq Y_0$ ist $D^c(v)\cap B_z^\perp=D^c(v)\cap\bar B_z^\perp$ innerhalb von $Y_0$.

**hergeleitet (Fall 2b, rechter Träger).** Für $t\in I_*$ liegt die Zeile $a_t\otimes b_t$ in $G_z$, weil $a_t(z)\in S$. Wegen $a_t\ne0$ folgt $b_t(z)\in B_z$. Für $\phi\in R_I$ ist $h^\vee=\phi\widehat W$ auf $I_*$ getragen. Die Formel $\phi(x\otimes y)=-\langle h^\vee,q_x\dot b(y)\rangle$ und $h^\vee\perp P$ folgen direkt aus der ersten und dritten Brent-Gleichung, für jedes Funktional $\phi$. Mit (RP) für $V=Y$ und die Zeilen $b_t$, $t\in I_*$, gilt

$$\phi(x\otimes y)=-\sum_{t\in I_*}h^\vee_tq_x(t)\,(\dot b_t-b_t\circ T)(y)-\langle h^\vee,q_xb(Ty)\rangle .$$

Der letzte Term ist null, weil $q_xb(Ty)\in P$ und $Ty\in Y_F$. Also liegt $\phi(x,-)$ in $C_*$. Zusammen mit $\phi\in S\otimes Y^*$ folgt $\phi\in(X^*\otimes C_*)\cap(S\otimes Y^*)=S\otimes C_*$. Das Modulargesetz gibt $G_z=(R^c+R_I)\cap(S\otimes Y^*)=G^c+R_I$, weil $R_I\subseteq S\otimes Y^*$. Der rechte Träger einer Summe ist die Summe der rechten Träger. Also gilt $B_z\subseteq B(G^c)+C_*$. Die Umkehrung gilt wegen $G^c\subseteq G_z$ und $C_*\subseteq\operatorname{span}_F\{b_t:t\in I_*\}\subseteq B_z$. Damit ist $B_z$ konstant, und (FR-proj) schließt den Fall. Weder $q$ noch $l$ gehen ein, nur $s=3$. Beide Profile fallen also im Fall 2b.

## 3. Stelle 3: (EVAL), (B4dim), (EXT), (K-B) und $\operatorname{rk}H_v\le h$

**Erste Lücke: keine.**

**hergeleitet ((EVAL), (B4dim)).** $B_z|_{N_v}$ annulliert $D(v)$ mit $\dim D(v)\ge3$, und es gilt $\dim N_v=10-q$. Daraus folgt (EVAL) für jedes $v\in Z_F\setminus0$. Weil $Y_0=N_{v_1}\oplus N_{v_2}$, bettet sich $\bar B_z$ in $B_z|_{N_{v_1}}\oplus B_z|_{N_{v_2}}$ ein. Das gibt $p\le2(7-q)$. Der Kern von $B_z\to\bar B_z$ ist $B_z\cap E_0$, also $b\le p+2q-10\le4$. Aus $G_z\subseteq S\otimes B_z$ folgt $g\le2b$. Ist $p=0$, dann ist $\bar B_z=0$ konstant, und (FR-proj) schließt den Fall.

**hergeleitet ((EXT)).** Die Auswertung an $v_1,v_2$ identifiziert $Z^*\otimes D_q^*$ mit $D_q^*\oplus D_q^*$. $C$ bettet sich in $T_1\oplus T_2$ ein, und aus $\dim C=2d\ge\dim T_1+\dim T_2$ folgt $C=T_1\oplus T_2$. Also ist $c\mapsto c(v_1)+c(v_2)$ surjektiv auf $T_1+T_2$, und die Schranke $d$ bei $v_1+v_2$ erzwingt $T_1=T_2$. Gebraucht wird die Schranke nur an drei konstanten Richtungen.

**hergeleitet ((K-B), Rangfiltrierung).** Sei $f_i=F^v_{x_i}:Y\to L_v=P_z/M_z(v,Y)$ und
$$H_v(v_1,v_2,v_3)=(f_2v_1+f_3v_2,\,-f_1v_1+f_3v_3,\,-f_1v_2-f_2v_3).$$
- **Sternteil:** Die Projektion auf die letzten zwei Komponenten hat Bild $I^2$. Ihr Kern im Bild des Sternteils ist $\{(f_2n_1+f_3n_2,0,0):n_i\in N_v\}$. Also hat der Sternteil Rang $2q+\delta_v$.
- **Projektion $\pi$** auf die letzten zwei Komponenten modulo $I$: Sie vernichtet den Sternteil und bildet $v_3$ auf $(\bar f_3v_3,-\bar f_2v_3)$ ab. Wegen $M_z(v,Y)+M_z(x_1,Y)=M_z(Z\otimes Y)$ ist $(L_v/I)^*$ der Raum der Funktionale auf $P_z\cong(X\otimes Y)/\mathcal L_z$, die $M_z(Z\otimes Y)$ annullieren. Das ist $R_z\cap(Z\otimes Y)^\perp=G_z$. Die duale Abbildung ist $(r,r')\mapsto r(x_3,-)-r'(x_2,-)$. Ihr Bild ist der Spann der Kontraktionen mit $x_2,x_3$. Weil $G_z$ auf $Z\otimes Y$ verschwindet, ist das ganz $B_z$. Also hat $\pi\circ H_v$ Rang $b$.

Es folgt $\operatorname{rk}H_v\ge(2q+\delta_v)+b$.

**hergeleitet ($\operatorname{rk}H_v\le h$ an spezieller Richtung).** In $C\subseteq X\otimes P_z$ bilde ich die Relation des Paares $(x_i,x_j)$ mit $1\le i<j\le3$ ab. Ihr Bild unter „$x_1,x_2,x_3$-Komponenten modulo $M_z(v,Y)$“ ist:
- $(f_2y,-f_1y,0)$ für das Paar $(x_1,x_2)$;
- $(f_3y,0,-f_1y)$ für $(x_1,x_3)$;
- $(0,f_3y,-f_2y)$ für $(x_2,x_3)$.

Das sind genau die drei Spalten von $H_v$. Die Relationen der Paare $(v,x_i)$ gehen auf null. Sie spannen $C_0$ der Dimension 30 auf, weil $M_z(v,-)$ nach (SN) injektiv ist. Also gilt $\operatorname{rk}H_v\le\dim C-30$. Nach Gesättigt §1 ist $\dim C=30+h$. Dieser Beweis benutzt keine Sättigung, nur eine generische Einheitsrichtung und die Injektivität von $b$. Weil $C$ intrinsisch ist, gilt die Schranke für jedes $v\ne0$, auch wenn Koordinaten von $a(v)$ identisch verschwinden. Das bestätigt §3.1 des Berichts.

**hergeleitet ($\delta_v\ge1$).** Aus $\delta_v=0$ folgt, dass alle $F^v_x$ den Raum $N_v$ annullieren. Dann ist $N_v\subseteq D(v)$, und (ANN) gibt $B_z|_{N_v}=0$. Die Menge der $v\in Z_F$ mit $\bar B_z|_{N_v}=0$ ist ein $F$-Unterraum, weil $\beta(E^Z_dv)$ in $v$ linear ist. Wegen $p>0$ und $Y_0=N_{v_1}+N_{v_2}$ ist dieser Unterraum echt. Seine konstanten Punkte liegen also in höchstens einer Geraden. Generische konstante $v$ vermeiden sie.

## 4. Stelle 4: Dimensionsschnitte, insbesondere $G^c=S\otimes E_0$ in (LAST)

**Erste Lücke: keine.**

**hergeleitet (Schnitte bei unabhängigen Parametern).** $B_z$ ist rational in $z$ definiert, und $B_w$ entsteht durch Einsetzen. Aus $B_z=B_w$ über $k(z,w)$ folgt, dass die reduzierte Zeilenstufenform Einträge in $k(z)\cap k(w)=k$ hat. Umgekehrt gilt $B_z\ne B_w$, wenn $B_z$ nicht konstant ist. Dasselbe gilt für $T_z$, $F\gamma_z$ und $\bar B_z$. Außerdem gilt $G^c\subseteq G_z\cap G_w$, und $(S\otimes B_z)\cap(S\otimes B_w)=S\otimes(B_z\cap B_w)$.

**hergeleitet ($q=5$).** Es gilt $g\in\{6,7\}$ und $b\in\{3,4\}$.
- **$b=3$:** Dann ist $g=6=\dim(S\otimes B_z)$, also $G_z=S\otimes B_z$. Aus $5=\dim G^c\le2\dim(B_z\cap B_w)$ folgt $B_z=B_w$.
- **$b=4$:** (EXT) mit $d=2$ gibt $B_z=Z^*\otimes T_z$. Ist $T_z$ bewegt, folgt $\dim G^c\le2\cdot2\cdot1=4<g-1$.

Beide Fälle stimmen.

**hergeleitet ($q=6$).** Es gilt $p\le2$, $g\in\{5,6\}$ und $b\in\{3,4\}$. Bei $p=2$ gibt (EXT) mit $d=1$ die Form $\bar B_z=Z^*\otimes F\gamma_z$. Ist $\gamma_z$ bewegt, folgt $\bar B_z\cap\bar B_w=0$. Ein Element von $B_z\cap B_w$ hat dann auf $Y_0$ die Restriktion null, liegt also in $E_0$. Damit gilt $\dim(B_z\cap B_w)\le\dim(B_z\cap E_0)=b-2$. Das ist (INT2).
- **$l=12$:** Bei $b=3$ greift derselbe Schnitt wie bei $q=5$. Bei $b=4$ gilt $p\ge b-2=2$, und (INT2) gibt $\dim G^c\le4<5$.
- **$l=11$:** (K-B) mit $h=16$ und $\delta_v\ge1$ gibt $b\le3$, also $b=3$. Bei $p=2$ widerspricht (INT2), weil $2<4$. Also ist $p=1$. Dann gilt $\dim(B_z\cap E_0)=2=\dim E_0$, also $E_0\subseteq B_z$. Der bewegte Strahl $\bar B_z$ gibt $B_z\cap B_w\subseteq E_0$, zusammen also $B_z\cap B_w=E_0$. Es folgt $G^c\subseteq S\otimes E_0$, und beide Seiten haben Dimension 4. **$G^c=S\otimes E_0$ stimmt.**

Weiter gilt $B_z=E_0+Fb_*(z)$, weil $a_*\ne0$. Also ist $\bar B_z=F\beta$ mit $\beta=b_*|_{Y_0}$. Wegen $p=1$ ist $\beta\ne0$, und $\beta$ ist nicht projektiv konstant. In einer konstanten Basis von $Y_0^*$ ist $\beta$ linear in $z$, weil $Y_0$ konstant ist.

## 5. Stelle 5: §§3.4–3.6

**Erste Lücke: keine.**

**hergeleitet (§3.4, $D^c(v)=N_v$).** Für konstantes $v$ mit $\beta|_{N_v}\ne0$ ist $D(v)=D^c(v)\cap\ker\beta|_{N_v}$ in einem dreidimensionalen Raum enthalten. Wegen $\dim D(v)\ge3$ gilt dort Gleichheit. Wäre $\dim D^c(v)=3$, dann wäre $D(v)=D^c(v)$ konstant, und (FR-proj) schließt das aus. Also gilt $D^c(v)=N_v$.

**hergeleitet (Ausdehnung auf alle Richtungen).** $E^Z$ ist konstant. Deshalb hängen die Spalten $M^c(v\otimes y_j)$ und $M^c(x\otimes E^Z_dv)$ linear von den Koordinaten von $v$ ab, mit konstanten Koeffizienten. Die 11er-Minoren sind also Polynome in $v$. Sie verschwinden auf einer Zariski-dichten Menge von $k^2$, also identisch und damit auch für $v\in Z_F$. Die ersten zehn Spalten sind für jedes $v\in Z_F\setminus0$ unabhängig (Stelle 2). Daraus folgt $N_v\subseteq D^c(v)$. Die Umkehrung $D^c(v)\subseteq N_v$ gilt nach Stelle 2 für jedes solche $v$, nicht nur für konstante.

**hergeleitet ((OUT) mit variablem $w$).** Sei $w\in Z_F\setminus0$ mit $a_t(z)(w)=0$. Für $y=E^Z_dw\in N_w=D^c(w)$ und jedes $x$ liegt $x\otimes y-w\otimes y'_x$ in $(R^c)^\perp$. Darauf verschwindet $r^c_t$, und $r_t=a_t\otimes b_t$ ergibt $a_t(x)b_t(y)$, weil $a_t(w)=0$. Der Erzeuger ergibt $a_*(x)b_*(y)$, weil $a_*(w)=0$, und es gilt $b_*(y)=\beta(y)$, weil $y\in Y_0$. Also erhält man die Formgleichung $b_t(y)\,a_t=\lambda_t\beta(y)\,a_*$ in $X^*$. $a_t$ und $a_*$ sind unabhängig: $a_*\ne0$ verschwindet auf $Z$, $a_t$ nicht. Also gilt $\lambda_t\beta(E^Z_dw)=0$ für alle $d$. Rang zwei heißt Injektivität von $Z\to D_4^*$. Daraus folgt $\lambda_t=0$. Abgeleitet wird nichts, $w$ darf also von $z$ abhängen. (OUT) stimmt.

**hergeleitet ((IN)).** Aus $a_t|_Z\equiv0$ folgen $A_t,C_t\in S$ und $r_t\in G_z$, also $b_t\in B_z$ und $b_t|_{Y_0}\in F\beta$.

**hergeleitet (Konstanz von $K_v$, Relation modulo $R^c$).** $v$ ist konstant, $D^c(v)=N_v$ ist konstant, und $E^c$ ist eindeutig, weil $M^c(v,-)$ injektiv ist. Außerdem ist $E^c$ durch konstante Gleichungen bestimmt. Damit sind $T_v$ und $K_v=\ker T_v$ konstant, und $\dim K_v\ge16-10=6$. Der Bericht verwendet $K_v$ korrekt nur als Relationsraum modulo $R^c$: Er benutzt nur (Rcv). (Rcv) gilt, weil die Zeile nach (OUT) in $R^c$ liegt und $x\otimes y-v\otimes T_v(x\otimes y)\in(R^c)^\perp$. Für die Zeilen mit $a_t|_Z\equiv0$, also die Zeilen, die nicht in $R^c$ liegen müssen, wird (Rcv) nicht benutzt. Dort geht nur (IN) ein. Eine echte Produktsyzygie $K_v\subseteq\mathcal L_z$ wird nirgends unterstellt.

**hergeleitet (Zeilen mit $a_t|_Z\ne0$).** Für konstantes $\zeta\in K_v$ gilt:
- **statisch:** $(M_z\zeta)_t=a_t(v)b_t(T_v\zeta)=0$, und $\dot a_t\parallel a_t$.
- **bewegt:** $a_t(v)\ne0$ nach Wahl von $v$. Die Auswertungen $1,z$ geben $\gamma_t\in k$. Summiert gibt (Rcv) $a_t(v)\,a_t(x^*)=a_t(v)\,b_t(T_v\zeta)=0$ mit konstantem $x^*=\sum_i\gamma_t(y_i)x_i$. Daraus folgen $A_t(x^*)=C_t(x^*)=0$, also $(\dot ab)(\zeta)_t=a_t(v)\dot a_t(x^*)=0$.

Durch $F$-Linearität gilt das auf ganz $K_v$.

**hergeleitet ((FACT2)).** Für $a_t|_Z\equiv0$ und $\zeta\in X\otimes Y_0$ gilt $(\dot ab)(\zeta)_t=\lambda'_t\,\dot a_t(\sum\beta(y_i)x_i)$ mit $\dot a_t=C_t\in S=Z^\perp$. Also ist $(\dot ab)|_{K_v}=\Psi\circ\varphi$ mit
- $\varphi:K_v\to(X/Z)_F$, $\zeta\mapsto[(\mathrm{id}\otimes\beta)\zeta]$, $F$-linear;
- $\Psi(\bar x)_t=\lambda'_t\dot a_t(x)$ auf diesen Zeilen und null sonst.

$W(\dot ab)=I$ macht $(\dot ab)|_{K_v}$ injektiv. Daraus folgt $6\le\dim K_v\le2$, ein Widerspruch. (FACT2) stimmt. Der Schluss braucht Rang zwei nur in (OUT).

**hergeleitet (§3.5, Rang eins).** $\beta=\beta_0+z\beta_1$ hat in einer konstanten Basis identisch verschwindende 2er-Minoren. Ihr $z^0$- und ihr $z^2$-Koeffizient geben $\operatorname{rk}\beta_0\le1$ und $\operatorname{rk}\beta_1\le1$. Wäre $\beta_0=0$, $\beta_1=0$ oder $\beta_0\parallel\beta_1$, dann wäre $F\beta$ konstant. Bei unabhängigen linken und unabhängigen rechten Faktoren gäbe es einen Minor $\pm z\ne0$. Es bleiben zwei Fälle:
- **Fester rechter Faktor:** $D(v)=v\otimes\ker\gamma$ ist konstant, sobald $\ell(z)(v)\ne0$. Für $\ell(z)(v)=0$ wäre $D(v)=N_v$, ebenfalls konstant.
- **Fester linker Faktor:** Für konstantes $v\in\ker\ell$ ist $D(v)=D^c(v)=N_v$ konstant.

(FR-proj) schließt beide Fälle. Die Fallunterscheidung Rang eins/zwei ist erschöpfend, weil $\beta\ne0$ und $\dim Z=2$.

## 6. Kontrollrechnung

Ein Rechenblock, Python 3, Laufzeit unter einer Minute. Das Skript `kb.py` (Anhang) prüft die reine lineare Algebra hinter (K-B) an einer speziellen Richtung. Dazu nimmt es zufällige Bilinearformen $M(x\otimes y)=(a_t(x)b_t(y))_t$ über $\mathbb F_{10007}$ mit $n=4$, $m=10$. Bei $v=e_0$ verschwinden einige $a_t(v)$, und $Z=\langle e_0,e_1\rangle$. Für den zweiten Lauf (`kb2.py`) sind $r=24$ Zeilen gesetzt. Acht davon verschwinden auf $Z$, zwei weitere an $v$. Das gibt $q=6$. Das Skript vergleicht $\operatorname{rk}H_v$ mit $\dim C-30$ und mit $2q+\delta_v+b$. Ausgabe für Samen 1–4 (zweiter Lauf):

```text
l 14 dimC 60 h=dimC-30 30 rk H_v 30 q 6 delta_v 8 b 8
rk H_v <= dimC-30: True   2q+delta+b <= rk H_v: True
```

Der erste Lauf mit $r=21$ gibt $q=10$, $\delta_v=0$, $b=2$, $\operatorname{rk}H_v=29\le30$, und beide Ungleichungen gelten.

**offen.** Die Beispiele erfüllen die Brent-Gleichungen nicht. Sie testen nur die Rangfiltrierung und die Schranke über den Kommutationsraum, nicht den Ausschluss. Ränge an Zufallsstellen über $\mathbb F_p$ sind untere Schranken der generischen Ränge. Die Rechnung ersetzt die Herleitung nicht.

## 7. Übernommene Eingänge, nicht erneut hergeleitet

**übernommen.**
- (KW), (DS), (SB) und der stabile Teil von (ZS) nach `opus-gegenlesung-ds.md`.
- Der gesättigte Fall nach `opus-gegenlesung-4210-gesaettigt.md`, darunter $\dim C=30+h$ aus Gesättigt §1. Dessen Beweis habe ich in Stelle 3 nachvollzogen.
- Nach `opus-gegenlesung-4210-schlupf-eins.md`: die Dualklassifikation mit Fall 2a/2b, (CS), (Z2), (FR-V), (SLICE)-Transport, $\dim D(v)\ge s$ und $\operatorname{rk}F^v_x\le\rho$ für alle $v$, der Ausschluss der echt bewegten Ausnahmegerade (also $\dim S=2$ im Fall 2b), $q\in\{5,6\}$ (Schlupf eins §3.6, Teil $q\ne7$) sowie die Normalform mit (B4) und (SN).

Die Fallteilung ist erschöpfend. Ist $H^\vee$ stabil, dann ist $R_z$ konstant, und Schlupf eins §2.2 schließt den Fall aus. Sonst liegt Fall 2a oder Fall 2b vor. Der Bericht behandelt beide.

## 8. Präzisierungen (keine Reparatur nötig)

**hergeleitet.**
1. **§2.1:** Der Polschluss braucht $k=\bar k$, damit alle Pole eines Elements von $k(z)$ in $k$ liegen. Der Bericht hat die Konstanten in §1 erweitert. Ein Verweis an der Stelle wäre gut. Außerdem ist der Rest in (RP) sogar konstant: $\dot p_t-p_t\circ T=e_1\in J_c\cap V_k^*$.
2. **§2.3:** Die Paarungsformel $\phi(x\otimes y)=-\langle h^\vee,q_x\dot b(y)\rangle$ und $h^\vee\perp P$ gelten für jedes Funktional $\phi$ mit $h^\vee=\phi\widehat W$. Der Inhalt liegt allein im Träger $I_*$. Das Modulargesetz für $G_z=G^c+R_I$ sollte genannt werden.
3. **§2.2 (SLICE):** Die kommutative Rückkehr kürzt durch $a(v_0)$. Das sollte wie in der Schlupf-eins-Gegenlesung begründet werden: An Koordinaten mit $a_t(v_0)=0$ gilt für generisches $v_0$ schon $a_t|_Z\equiv0$.
4. **§3.1:** Die Generizität für $\delta_v\ge1$ lässt sich präzisieren. $\{v\in Z_F:\bar B_z|_{N_v}=0\}$ ist ein echter $F$-Unterraum, weil der Ausdruck linear in $v$ ist. Seine konstanten Punkte liegen also in höchstens einer Geraden.
5. **§3.4:** Die Voraussetzung „$\beta|_{N_v}\ne0$ für generisches $v$“ ist sogar für jedes konstante $v$ erfüllt. Andernfalls wäre $D(v)=D^c(v)$ konstant, und (FR-proj) schließt das aus. Für die Ausdehnung genügt ohnehin eine Zariski-dichte Menge.
6. **§3.5:** Im Fall „fester rechter Faktor“ braucht man $\ell(z)(v)\ne0$ nicht. Bei $\ell(z)(v)=0$ wäre $D(v)=N_v$ konstant, was ebenfalls widerspricht.

**offen.** Nicht Gegenstand dieser Lesung waren:
- die 24 Profile mit $\upsilon=2$;
- die Eingänge in §7;
- die Zählung im 238er-Filter.

Eine Aussage $R(\langle4,2,10\rangle)\ge63$ folgt aus dieser Lesung nicht.

## Anhang: Skript

Aufruf: `python3 -I kb.py <Samen>`. `kb2.py` entsteht aus `kb.py`, wenn man `r=21` durch `r=24` ersetzt und die Zeile `for t in range(4): A[t][0]=0` durch die beiden Zeilen `for t in range(8): A[t][0]=0; A[t][1]=0` und `for t in range(8,10): A[t][0]=0` ersetzt.

```python
# Random check of the linear algebra behind (K-B) at a special direction v
# (some coordinates of a(v) vanish identically).
import random, sys
p=10007
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
R=lambda: random.randrange(p)
def rref(rows,ncol):
    rows=[list(r) for r in rows]; piv=[]; rk=0
    for c in range(ncol):
        pr=next((i for i in range(rk,len(rows)) if rows[i][c]%p),None)
        if pr is None: continue
        rows[rk],rows[pr]=rows[pr],rows[rk]; iv=pow(rows[rk][c],p-2,p)
        rows[rk]=[x*iv%p for x in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]%p:
                f=rows[i][c]; rows[i]=[(x-f*y)%p for x,y in zip(rows[i],rows[rk])]
        piv.append(c); rk+=1
    return rows[:rk],piv
def rank(rows,ncol): return len(rref(rows,ncol)[0]) if rows else 0
def null(rows,ncol):
    rr,piv=rref(rows,ncol); ker=[]
    for fc in [c for c in range(ncol) if c not in piv]:
        v=[0]*ncol; v[fc]=1
        for i,pc in enumerate(piv): v[pc]=(-rr[i][fc])%p
        ker.append(v)
    return ker
n,m,r=4,10,21
A=[[R() for _ in range(n)] for _ in range(r)]
for t in range(4): A[t][0]=0
B=[[R() for _ in range(m)] for _ in range(r)]
def M(x,y): return [sum(A[t][i]*x[i] for i in range(n))*sum(B[t][j]*y[j] for j in range(m))%p for t in range(r)]
E=lambda N,i:[1 if k==i else 0 for k in range(N)]
X=[E(n,i) for i in range(n)]; Y=[E(m,j) for j in range(m)]
Pcols=[M(X[i],Y[j]) for i in range(n) for j in range(m)]
dimP=rank(Pcols,r); l=dimP-10
def vec(i,w):
    out=[0]*(n*r); out[i*r:(i+1)*r]=w; return out
C=[]
for i in range(n):
    for i2 in range(i+1,n):
        for j in range(m):
            a=vec(i,M(X[i2],Y[j])); b=vec(i2,M(X[i],Y[j]))
            C.append([(x-y)%p for x,y in zip(a,b)])
dimC=rank(C,n*r)
MvY=[M(X[0],y) for y in Y]
assert rank(MvY,r)==10
def red(w):
    w=list(w)
    rows,piv=rref(MvY,r)
    for row,pc in zip(rows,piv):
        if w[pc]%p: f=w[pc]; w=[(x-f*y)%p for x,y in zip(w,row)]
    return w
f=[None]+[[red(M(X[i],y)) for y in Y] for i in (1,2,3)]
Hcols=[]
for comp in range(3):
    for j in range(m):
        if comp==0: c=(f[2][j],[(-x)%p for x in f[1][j]],[0]*r)
        if comp==1: c=(f[3][j],[0]*r,[(-x)%p for x in f[1][j]])
        if comp==2: c=([0]*r,f[3][j],[(-x)%p for x in f[2][j]])
        Hcols.append(c[0]+c[1]+c[2])
rkH=rank(Hcols,3*r)
q=rank(f[1],r)
N=null([[f[1][j][k] for j in range(m)] for k in range(r)],m)
img=lambda fi,y:[sum(y[j]*fi[j][k] for j in range(m))%p for k in range(r)]
delta=rank([img(f[2],y) for y in N]+[img(f[3],y) for y in N],r)
ZY=[M(X[i],y) for i in (0,1) for y in Y]
G=null([list(w) for w in ZY],r)
contr=[[sum(ph[k]*M(X[i],y)[k] for k in range(r))%p for y in Y] for ph in G for i in (2,3)]
b=rank(contr,m)
print('l',l,'dimC',dimC,'h=dimC-30',dimC-30,'rk H_v',rkH,'q',q,'delta_v',delta,'b',b)
print('rk H_v <= dimC-30:',rkH<=dimC-30,'  2q+delta+b <= rk H_v:',2*q+delta+b<=rkH)
```
