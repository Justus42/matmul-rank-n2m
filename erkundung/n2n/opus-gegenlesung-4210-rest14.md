Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „4210, Länge 62: Von 14 auf sechs Restprofile — gekreuzte Scheiben und der Gleichheitsfall“

## 0. Urteil

**Urteil: trägt.** In `erkundung/n2n/chatgpt-4210-rest14.md` habe ich an keinem der sechs Prüfpunkte aus dem Auftrag eine Lücke gefunden, die einen Schluss kippt. Eine Reparatur war nicht nötig. Relativ zu den Eingängen in §8 unten gilt: Von den 14 Restfünftupeln der Schlupf-zwei-Runde fallen die acht in §0 des Berichts genannten vollständig, und bei $(5,9,13,1,3)$ fällt der Zweig $\gamma=1$. Es bleiben sechs Fünftupel und sieben Paare aus Fünftupel und $\gamma$, wie in der Tabelle von §4 des Berichts. Das gilt über jedem Körper. Dazu kommen neun Präzisierungen (§9).

**hergeleitet (Reichweite, keine Lücke).** Wie die Liste der 14 hängt auch die Liste der sechs am alten 238er-Filter aus Moonshot §5. Die neuen Ausschlussgründe hängen aber nur von $(\rho,l,\gamma)$ ab und nicht vom Filter. Ich habe sie als Zusatz auf die 42 Fünftupel angewandt, die nach der Schlupf-zwei-Gegenlesung §7.2 ohne Filter übrig bleiben (§7.2 unten). Danach blieben 21 statt 42. Das ist ein Hinweis außerhalb des Auftrags, unter einer dort genannten Annahme. Es ist keine Gegenlesung des Filters.

**übernommen (Quelle: Git).** Die Auftragsdatei liegt beim Lesen **nicht** auf `main`. `main` stand auf `e80e5b752bdacc45d4f3a47c108114c5ee46c29e` (Merge #1256), und dort fehlen sowohl `erkundung/n2n/auftrag-opus-gegenlesung-4210-rest14.md` als auch `erkundung/n2n/chatgpt-4210-rest14.md`. Beide Dateien liegen im offenen Pull Request #1258, Zweig `begleitchat-ablage-rest6-char2-bruecke`, Commit `9341a1c54e868242899327ab1f3fbd806f67839c` („Ablage sechs Restprofile, fuenf Auftraege“) auf der Basis `451fc47`. Diesen Commit nenne ich als Lesestand. Ein „erster Commit auf `main` mit dieser Datei“ existierte beim Lesen noch nicht. Die Eingänge `chatgpt-4210-schlupf-zwei.md`, `opus-gegenlesung-4210-schlupf-zwei.md`, `chatgpt-4210-rho7.md`, `chatgpt-moonshot-4210.md` und `auftrag-chatgpt-4210-rest14.md` sind an `e80e5b7`, an `9341a1c` und am Lesestand des Berichts `ebc281e` zeichengleich (Blob-Vergleich). Gelesen habe ich:
- `CLAUDE.md`;
- `erkundung/n2n/auftrag-opus-gegenlesung-4210-rest14.md`;
- `erkundung/n2n/chatgpt-4210-rest14.md`, vollständig;
- als Eingänge `erkundung/n2n/chatgpt-4210-schlupf-zwei.md` und `erkundung/n2n/opus-gegenlesung-4210-schlupf-zwei.md`, beide vollständig.

`chatgpt-4210-rho7.md` und `chatgpt-moonshot-4210.md` habe ich nicht erneut gelesen. Der Bericht braucht aus ihnen nur Werkzeuge, die schon in der Schlupf-zwei-Gegenlesung nachgelesen sind ((RP), Punktklassenlemma, (SB), Filter). Ins Projektgedächtnis eingeblendete Prüfurteile habe ich nicht gesehen.

**offen.** Diese Lesung ist keine Prüfung im Sinne von Abschnitt 5 des Protokolls und keine Lean-Formalisierung. Sie setzt keinen Status. Die Eingänge in §8 habe ich nicht erneut hergeleitet. Die sechs Restprofile und die Vollständigkeit des 238er-Filters waren nicht Gegenstand des Auftrags.

**Notation.** Wie im Bericht: $F=k(z)$ mit $k=\bar k$, $X=F^4$, $Y=F^{10}$, $a_t=A_t+zC_t$, $b_t=B_t+zJ_t$, $R_z=\operatorname{span}_F\{a_t\otimes b_t\}$ mit $\dim R_z=10+l$, $R^c$ der konstante Anteil. Für einen linken Raum $Z$ ist $R_Z=R_z|_{Z\otimes Y}$, $C_Z$ ihr konstanter Anteil, $G_Z=R_z\cap(Z^\perp\otimes Y^*)$. Für $r\in X^*\otimes Y^*$ ist $r(v,-)\in Y^*$ die Kontraktion. „Konstant“ heißt: über $k$ definiert. (SN) benutze ich in der Form des Berichts §1: Für jedes $v\ne0$ ist $R_z(v,-)=Y^*$, für jedes $y\ne0$ ist $R_z(-,y)=X^*$, auch über Erweiterungen von $F$.

## 1. Prüfpunkt 1: §2.1, (PURE) und der Rechtsquotiententest

**Erste Lücke: keine.**

**hergeleitet ((PURE)).** Bei $\gamma=0$ ist $D^\vee$ unter $A$ stabil. Die von $A$ erzeugte Algebra enthält durch Interpolation die Indikatoren der Punktklassen, also ist $D^\vee=\bigoplus_I\pi_ID^\vee$ mit $\pi_ID^\vee\subseteq D^\vee$. Auf einer Klasse $I$ gilt $a_t=u_t\ell_I$. Nach (RP links) und $\pi_ID^\vee\ne0$ ist $S_I\ne0$, also ist $\ell_I$ projektiv konstant (Schlupf-zwei-Gegenlesung §5, erster Spiegelpunkt). Die zugehörigen Funktionale liegen in $p_I\otimes Y^*$ mit konstantem $p_I$. Sie liegen in $R^c$: Das ist das statische Restriktionslemma aus Schlupf zwei §3.4 mit $Z=X$, denn alle Pencils der Klasse sind auf ganz $X$ statisch. Die Identifikation $R_z\to H^\vee$ ist injektiv, und die Summe der Klassensummanden ist direkt. Also haben ihre Funktionale zusammen die Dimension $\dim D^\vee=8+l=\dim R^c$ und spannen $R^c$ auf.

Der Schnitt $R^c\cap(p_I\otimes Y^*)$ ist ein Schnitt zweier konstanter Räume, also konstant, also von der Form $p_I\otimes E_I$ mit konstantem $E_I$. Er wird daher von reinen Tensoren mit beiden Faktoren über $k$ erzeugt. Die Summe dieser Schnitte enthält alle Klassensummanden und liegt in $R^c$, ist also gleich $R^c$. Dass ein einzelner Klassensummand konstant ist, wird nicht gebraucht, wie der Bericht sagt.

**hergeleitet (Rechtsquotiententest).** Sei $Y'\subseteq Y$ konstant und nichtnull. Der rechte Träger von $R'=R^c|_{X\otimes Y'}$ ist konstant. Wäre er echt kleiner als $Y'^*$, gäbe es ein konstantes $y\ne0$ in $Y'$ mit $R^c(-,y)=0$. Nach (C2) wäre dann $R_z(-,y)=\operatorname{span}\{b_1(y)a_1,\,b_2(y)a_2\}$ höchstens zweidimensional. (SN) verlangt aber $X^*$, also vier Dimensionen. Die Restriktion eines konstanten reinen Tensors ist wieder konstant und rein, oder null. Also ist auch $R'$ von konstanten reinen Tensoren erzeugt.

## 2. Prüfpunkt 2: §2.2, (CROSS), Quotientenisomorphismus, Minorenschluss

**Erste Lücke: keine.**

**hergeleitet (Geometrie der gekreuzten Scheiben).** Aus $S_1\oplus S_2=X^*$ folgen $X_1\cap X_2=0$ und $X_1+X_2=X$ für $X_1=S_2^\perp$, $X_2=S_1^\perp$. Die Abbildung $S_1\to X_1^*$ ist ein Isomorphismus, weil ihr Kern $S_1\cap X_1^\perp=S_1\cap S_2=0$ ist. Für $v\in X_1$, $w\in X_2$ und $f=f_1+f_2$ mit $f_i\in S_i$ gelten $f(v)=f_1(v)$ und $f(w)=f_2(w)$. Also ist $Z^\perp=(S_1\cap v^\perp)\oplus(S_2\cap w^\perp)=L_1\oplus L_2$ mit je einer Geraden $L_i$. Umgekehrt gehört zu jeder solchen Paarung genau eine gekreuzte Scheibe.

**hergeleitet ((ENV) und $\epsilon=2$).** $a_1$ hat Koeffizienten in $S_1$ und verschwindet auf $w$. Also ist $a_1|_Z=a_1(v)\cdot v^*$, und das ist statisch. Für $a_2$ gilt dasselbe. $R^c|_{Z\otimes Y}$ ist konstant und liegt in $R_Z$, also in $C_Z$. Damit ist $R_Z=C_Z+Fr_1|_Z+Fr_2|_Z$, und (ENV) gibt $\epsilon\le d_Z\le2$. Bei $\epsilon\le1$ liefert (PZ+), also $q+\epsilon\ge5$ und $l-q\le4\rho-20+4\epsilon$, die Schranke $l\le5\rho-16$, das heißt $l\le4$ bei $\rho=4$ und $l\le9$ bei $\rho=5$. Das widerspricht den betroffenen Profilen. Also gilt $\epsilon=d_Z=2$. Das ist Teil (PZ+) der Eingänge; Teil (B) wird hier nicht gebraucht (Präzisierung 1).

**hergeleitet (Quotient).** $R_z/R^c\to R_Z/C_Z$ ist wohldefiniert, weil $R^c|_Z\subseteq C_Z$ gilt. Die Abbildung ist surjektiv, und beide Seiten sind zweidimensional. Also ist sie ein Isomorphismus. Aus der Injektivität folgen $G_Z\subseteq R^c$ und $C_Z=R^c|_{Z\otimes Y}$. Weiter ist $\dim R^c|_{Z\otimes Y}=10+q-2\le10+\rho-2$ mit $q\le\rho$ nach (S2). Der Schluss benutzt keine Generizität von $v,w$, gilt also für jede konstante gekreuzte Scheibe.

**hergeleitet (Minor).** Über $F$ ist $a_1|_{X_1}\ne0$, weil $a_1$ eine nichtnulle Form in $S_1\otimes F$ ist und $S_1\cong X_1^*$. Ihr Kern in $X_1$ ist eine $F$-Gerade $Fv_*$. Dort verschwinden $r_1$ und $r_2$, denn $a_2$ annulliert $X_1$. Nach (SN) ist $R^c(v_*,-)=R_z(v_*,-)=Y^*$. Die Auswertungsmatrix einer $k$-Basis von $R^c$ an $v=s e_1+te_2$ ist linear in $(s,t)$ mit Koeffizienten in $k$. Ein $10\times10$-Minor, der bei $v_*$ nicht verschwindet, ist ein nichtnulles Polynom. Er verschwindet also nicht auf einer nichtleeren Zariski-offenen Menge von $k^2$. Daraus folgt, dass jedes $X_i$ eine konstante Basis aus Richtungen mit $R^c(v,-)=Y^*$ hat. An $v_*$ wird keine Hüllenschranke benutzt.

## 3. Prüfpunkt 3: §2.3, (KT), Verlust höchstens d je Schritt

**Erste Lücke: keine.**

**hergeleitet.** Für die vier gewählten Richtungen gilt $\dim U_u=\dim R^c-10=b$, und zwar genau, wegen der vollen Auswertung. (EDGE) folgt aus (CROSS): $\dim(U_{v_i}\cap U_{w_j})\ge(10+b)-(10+d)$. Der Schritt im Schnittverfahren ist das folgende elementare Lemma: Ist $K\subseteq U_a$ und hat $U_a\cap U_b$ in $U_a$ Kodimension höchstens $d$, dann gilt
$$\dim(K\cap U_b)=\dim\bigl(K\cap(U_a\cap U_b)\bigr)\ge\dim K-d.$$
Die Reihenfolge $v_1,w_1,v_2,w_2$ hat in jedem Schritt eine gekreuzte Kante zu einem schon benutzten Kern: $w_1$–$v_1$, $v_2$–$w_1$, $w_2$–$v_1$. Der Gesamtschnitt ist null, weil die vier Richtungen eine Basis bilden. Also gilt $0\ge b-3d$. Bei $\rho=5$ folgt $l\le11$. $(5,12,16,2,2)$ und $(5,12,16,2,3)$ haben nach Schlupf zwei nur $\gamma=0$ und erfüllen $\rho=5$, $l\ge10$, also gilt dort die Komplementarität. Beide fallen.

## 4. Prüfpunkt 4: §2.4, (EQ-KT), (RECT), (E-BUD), (ESS), Ausschluss bei ρ = 4, l = 8

**Erste Lücke: keine.**

**hergeleitet (Dreierschnitte).** Sei $b=3d$. Für $T_{w_2}$ nimm die Reihenfolge $v_1,w_1,v_2,w_2$, für $T_{v_2}$ die Reihenfolge $w_1,v_1,w_2,v_2$, für die anderen beiden symmetrisch. In jeder dieser Folgen bilden die ersten drei Kerne einen Weg im Graphen $K_{2,2}$, und der vierte hängt an einem von ihnen. Es gilt $D_1=3d$, $D_4=0$ und $D_{k+1}\ge D_k-d$. Das erzwingt in jedem Schritt Gleichheit, also $\dim T_i=D_3=d$. Der Wortlaut des Berichts („jede gekreuzte Kante … als Anfang“) meint genau das (Präzisierung 2).

**hergeleitet (direkte Summe).** In $\sum_it_i=0$ liegen für festes $i$ alle $t_j$ mit $j\ne i$ in $U_i$. Also gilt $t_i\in U_i\cap T_i=0$. Aus $\dim U_i=3d$ folgt $U_i=\bigoplus_{j\ne i}T_j$, und der Schnitt zweier Kerne derselben Achse ist die Summe der beiden gemeinsamen $T_j$, mit Dimension $2d$.

**hergeleitet ((RECT)).** $T_{v_1}$ besteht aus den Formen in $R^c$, die auf $v_2,w_1,w_2$ verschwinden. Das ist $R^c\cap(L\otimes Y^*)$ mit $L=\{v_2,w_1,w_2\}^\perp\subseteq X_2^\perp=S_1$, und umgekehrt. Geraden in $S_1$ und Richtungen in $X_1$ entsprechen einander über $L=S_1\cap v^\perp$. Eine generische Gerade gehört also zu einer Richtung mit voller Auswertung, die sich zu einer vollen Basis ergänzen lässt. Ihre Faser hat Dimension $d$ und ist von der Form $L\otimes E_L$ mit konstantem $E_L$. Weiter gilt $R^c\cap(S_1\otimes Y^*)=U_{w_1}\cap U_{w_2}$, mit Dimension $2d$. Für drei verschiedene generische Geraden $\ell,\ell',\ell''=\alpha\ell+\beta\ell'$ mit $\alpha\beta\ne0$ ist die Faser von $\ell''$ in $\ell\otimes E\oplus\ell'\otimes E'$ genau $\ell''\otimes(E\cap E')$. Aus $\dim(E\cap E')=d$ folgt $E=E'$. Also ist $R^c\cap(S_i\otimes Y^*)=S_i\otimes E_i$. $\mathcal U$ ist direkt, weil $S_1\cap S_2=0$, und es gilt $\dim(R^c/\mathcal U)=10+3d-4d=10-d$.

**hergeleitet ((E-BUD)).** Für eine gekreuzte Scheibe mit $Z^\perp=L_1\oplus L_2$ liegt $L_i\otimes E_i\subseteq S_i\otimes E_i\subseteq R^c\subseteq R_z$ in $Z^\perp\otimes Y^*$, also in $G_Z$. Für $x$ mit $\ell_1(x)\ell_2(x)\ne0$ gilt deshalb $E_1+E_2\subseteq B_x$. Die Schranke $\dim B_x\le2\rho-10+2\epsilon$ aus Schlupf zwei §3.2 gilt für **jedes** $x\in X$: (VAR) stützt sich auf die Rangschranke $\rho$ für den Stern an $w+tx$, und die gilt für alle $x$. Mit $\epsilon=2$ aus §2 oben folgt $\dim(E_1+E_2)\le2\rho-6=2d-2$. Die untere Schranke $d$ ist $\dim E_1$.

**hergeleitet ((ESS)).** Ist $\beta_j$ nicht im Spann der übrigen, dann gibt es $y\in Y'$ mit $\beta_i(y)=0$ für $i\ne j$ und $\beta_j(y)\ne0$. Die drei Hyperebenen $a_1^\perp,a_2^\perp,p_j^\perp$ in $F^4$ haben einen nichtnullen Schnitt. Für $v$ darin und jedes $r\in R^c$ gilt $r(v,y)=\sum_ic_ip_i(v)\beta_i(y)=c_jp_j(v)\beta_j(y)=0$, weil $r|_{X\otimes Y'}$ eine Kombination der $p_i\otimes\beta_i$ ist. Die beiden Ergänzungszeilen verschwinden an $v$. Also gilt $M_z(v\otimes y)=0$, im Widerspruch zu (SN). Das gilt für jeden konstanten Teilraum $Y'$ und für jede erzeugende Familie reiner Tensoren. Folgerung: Eine reine Basis von $R'$ hat als rechte Faktoren ein Erzeugendensystem von $Y'^*$ (voller Träger). Bei $\dim R'=\dim Y'$ wäre es eine Basis, und jeder Faktor wäre unentbehrlich. Also gilt $\dim R'\ge\dim Y'+1$.

**hergeleitet (Ausschluss $\rho=4,l=8$).** Es gilt $d=2$, also nach (E-BUD) $E_1=E_2=E$ mit $\dim E=2$. $\mathcal U$ verschwindet auf $X\otimes E^\perp$, also gilt $\dim R'\le10-d=8=\dim Y'$. Das widerspricht $\dim R'\ge9$. Alle drei Fünftupel mit $(\rho,l)=(4,8)$ haben nur $\gamma=0$ und die Komplementarität, sie fallen also.

**hergeleitet (die „alternative“ Begründung mit (SAT4)).** Sie stimmt, braucht aber einen ausgeschriebenen Schritt (Präzisierung 3). Auf jeder gekreuzten Scheibe erzwingen $\epsilon=2$ und $l=8$, dass $q=4=\rho$ gilt. Dann ist $G_Z=Z^\perp\otimes(Y_0^+)^\perp$ vierdimensional und enthält $L_1\otimes E\oplus L_2\otimes E$, also $G_Z=(L_1\oplus L_2)\otimes E$. Jeder konstante reine Tensor $p\otimes\beta\in R^c$ mit $p=s_1+s_2$, $s_i\in S_i$, liegt in $G_Z$ für $L_i\ni s_i$. Daraus folgt $\beta\in E$. Nach (PURE) wäre dann $R^c\subseteq X^*\otimes E$ und $\dim R^c\le8<16$. Für den Ausschluss wird diese Begründung nicht gebraucht.

## 5. Prüfpunkt 5: §2.5, die drei Profile mit l = 11

**Erste Lücke: keine.**

**hergeleitet ((7/6)).** Es gilt $d=3$, $\dim R^c=19$, $\dim\mathcal U=12$, also $\dim R'\le7$. Bei $e_E=3$ ist $\dim Y'=7$, und (ESS) verlangt $\dim R'\ge8$. Bei $e_E=4$ ist $\dim Y'=6$, also $\dim R'=7$.

**hergeleitet (Relation, $c_j\ne0$).** Sieben Vektoren erzeugen den Sechsraum, also ist der Relationenraum eine Gerade $k\,c$. $\beta_j$ liegt genau dann im Spann der übrigen, wenn eine Relation mit nichtnullem $j$-Koeffizienten existiert, also genau dann, wenn $c_j\ne0$. (ESS) erzwingt daher $c_j\ne0$ für alle $j$. Paarweise Nichtproportionalität der $p_j$ und $b_i|_{Y'}\ne0$: Die gewählten $v$ erfüllen drei lineare Bedingungen über $F$. An ihnen trägt $R_z(v,-)|_{Y'}$ höchstens fünf Formen bei. (SN) verlangt $Y'^*$, also sechs. Beides stimmt.

**hergeleitet (Unabhängigkeit nach Restriktion, (GEN-OUT)).** Der Schluss im Bericht gilt für **jede** Zweierscheibe $V$, über welcher Erweiterung von $F$ auch immer, mit den offenen Bedingungen
$$\text{(O)}\quad V\cap X_1=V\cap X_2=0,\qquad p_j|_V\ne0\ (1\le j\le7),\qquad p_1|_V,\ p_2|_V\ \text{unabhängig}.$$
„Generisch“ wird nur in diesem Sinn gebraucht (Präzisierung 4). Bei $\psi\ne0$ in $\lambda_jp_j|_V=c_j\psi$ wären alle $p_j|_V$ proportional zu $\psi$, auch $p_1|_V$ und $p_2|_V$. Bei $\psi=0$ folgt $\lambda_j=0$ aus $p_j|_V\ne0$. Der Kern der Restriktion $(V\otimes Y)^*\to(V\otimes Y')^*$ ist $V^*\otimes E$. Er liegt ganz in $R^c|_{V\otimes Y}$, nämlich als $\mathcal U|_V$ wegen $S_i|_V=V^*$. Das Bild ist $\operatorname{span}\{p_j|_V\otimes\beta_j\}$ mit Dimension sieben. Also gilt $\dim R^c|_{V\otimes Y}=15\ge\dim R_z|_{V\otimes Y}$ nach (S2). Hier ist $q\le\rho$ auch über Erweiterungen richtig, weil der generische Maximalrang eines Matrixbüschels unter Körpererweiterung nicht wächst. Daraus folgt (GEN-OUT) für jede Ergänzungszeile.

**hergeleitet (Lemma (RATIO)).** Der Bericht begründet die Wahl $V=\langle w,v\rangle$ über Dominanz. Es geht auch direkter. Jede Zweierscheibe trifft die Hyperebene $\ker a$. Wähle $w\in\ker a$ mit $p_j(w)\ne0$ für alle $j$ (möglich, weil kein $p_j$ zu $a$ proportional ist), $w\notin X_1\cup X_2$ und $w\notin p_1^\perp\cap p_2^\perp$. Für dieses feste $w$ ist die Menge der $v$ mit $a(v)\ne0$ und $\langle w,v\rangle$ in (O) nichtleer und Zariski-offen in $X$: Man muss nur $v$ außerhalb der Dreiräume $Fw+X_i$ und $Fw+(p_1^\perp\cap p_2^\perp)$ und außerhalb von $\ker a$ wählen. Die übrigen Rechnungen stimmen:
- Die beiden Auswertungen ergeben die angegebenen Gleichungen mit $\mu,\nu$.
- $\mu\ne0$ folgt aus $a(v)b_*\ne0$.
- Die Nenner $p_j(w)$, $c_j$ und $\mu$ sind nicht null.
- Das Ergebnis ist $p_j(v)/p_j(w)=(a(v)/\mu)(t_j/c_j)+\nu/\mu$.

$W=\operatorname{span}\{\mathbf 1,(t_j/c_j)\}$ hängt nicht von $v$ ab, denn $t$ ist durch $b_*$ bis auf Vielfache von $c$ festgelegt. Die Menge der $v$, deren Bild unter der linearen Abbildung $v\mapsto(p_j(v)/p_j(w))_j$ in $W$ liegt, ist ein Untervektorraum. Er enthält eine nichtleere offene Menge, also ganz $X$. Der Rang dieser Abbildung ist $\dim\langle p_j\rangle$, weil die Zeilen nur mit nichtnullen Skalaren multipliziert sind. Also gilt $\dim\langle p_j\rangle\le\dim W\le2$.

**hergeleitet (Ausschluss).** $a_1=A_1+zC_1$ mit unabhängigen $A_1,C_1$ ist zu keiner konstanten Form proportional. $b_1|_{Y'}\ne0$ ist oben gezeigt, und (GEN-OUT) gilt für $a_1\otimes b_1|_{Y'}$. Daraus folgt $\dim\langle p_j\rangle\le2$. Für ein konstantes $v_0\ne0$ im Annulator verschwindet $R^c(v_0,-)|_{Y'}$, und $R_z(v_0,-)|_{Y'}$ hat Dimension höchstens zwei statt sechs. Das widerspricht (SN). Es wird weder differenziert noch durch 2 geteilt. Die drei Fünftupel $(5,11,15,\ast)$ haben nur $\gamma=0$ und die Komplementarität ($\rho=5$, $l\ge10$), sie fallen also.

## 6. Prüfpunkt 6: §2.6 und §3, der Fall (5,9,13,1,3)

**Erste Lücke: keine.**

**hergeleitet (§2.6, Komplementarität bei $\gamma=0$).** Die Fallunterscheidung ist vollständig:
- Zwei Ebenen mit Schnitt $\ne0$ (Gleichheit eingeschlossen): $Z=S_1^\perp$ annulliert $r_1$, und $S_2|_Z$ hat Rang höchstens eins.
- Eine Gerade $S_1$ und eine Ebene $S_2$: $Z=S_2^\perp$ annulliert $r_2$, und $r_1$ ist statisch oder null.
- Zwei Geraden: Eine Zweierscheibe in $(S_1+S_2)^\perp$ annulliert beide. Dann ist $d_Z=0$, also $\epsilon=0$, und das ist sofort ein Widerspruch (Präzisierung 5).

Mit $\epsilon=1$ folgen aus $q\ge4$ und $9-q\le4$ die Werte $q=5=\rho$. Dann gelten $\dim G_Z=4$, $\dim Y_0^+=8$ und $\dim B_x\le2$, und $B_x$ annulliert $Y_0^+$. Also ist $G_Z=Z^\perp\otimes(Y_0^+)^\perp$ konstant und liegt in $R^c$. Die annullierte Originalzeile liegt in $G_Z$ und damit in $R^c$. Das widerspricht ihrer Unabhängigkeit modulo $R^c$.

**hergeleitet ((CROSS) bei $(5,9)$).** Bei $\epsilon=1$ ist $G_Z$ konstant, also gilt $G_Z\subseteq R^c$. Die Restriktionen von $R_z$ und von $R^c$ auf $Z\otimes Y$ haben denselben Kern $G_Z$, also unterscheiden sich ihre Bilder um $\dim R_z-\dim R^c=2$. Bei $\epsilon=2$ geht es wie in §2. (EDGE) gilt damit, (KT) gibt hier aber nichts Neues. Mehr sagt der Bericht dort auch nicht.

**hergeleitet (§3.1, (BLOCK) bei $\gamma=1$).** Aus $\sum_I(\dim A_I-1)\le1$ folgt: höchstens ein Block mit linker Dimension zwei und keiner mit drei. $R_{\rm st}\subseteq R^c$ folgt aus dem statischen Restriktionslemma mit $Z=X$ (Präzisierung 6). Ohne Zweierblock wäre $R_T\subseteq R^c$, also die Kodimension höchstens eins, und die ist ausgeschlossen. Fälle:
- Nichtkonstante Ebene ($\dim S=1$): Wähle $Z\subseteq S^\perp$ mit $Z\cap P_*^\perp\ne0$. Das geht, denn $S^\perp\cap P_*^\perp$ hat mindestens Dimension eins. Dann verschwindet $R_I$ auf $Z$, und $r_*$ ist statisch oder null. Also gilt $\epsilon\le1$, und nach (SAT4) ist $R_I\subseteq G_Z\subseteq R^c$.
- Konstante Ebene $S$ mit $\dim P_*=1$ oder $P_*\cap S\ne0$: Bei $Z=S^\perp$ verschwinden alle Pencils des Blocks auf $Z$, und $P_*|_Z$ hat Rang höchstens eins. Weiter wie im vorigen Fall.

Übrig bleibt $S\oplus P_*=X^*$.

**hergeleitet (§3.2, (ALL-SAT), (FIB), Rang eins).** Für $Z=(L_1\oplus L_2)^\perp$ gilt $S|_Z\cong S/L_1$, also eindimensional. Die Pencils des Zweierblocks sind auf $Z$ statisch, und das statische Restriktionslemma gibt $R_I|_Z\subseteq C_Z$. $r_*$ ist statisch, also gilt $\epsilon\le1$, und (SAT4) gilt für jedes Geradenpaar. Zu (FIB): „$\supseteq$“ gilt, weil $L_i\otimes E_{L_1,L_2}$ konstant ist und in $R_z$ liegt. „$\subseteq$“ folgt aus $\bigl((L_1\oplus L_2)\otimes E\bigr)\cap(L_i\otimes Y^*)=L_i\otimes E$. Aus der Unabhängigkeit der linken Seite von der jeweils anderen Geraden folgt $E_{L_1,L_2}=E_{L_1,L_2'}=E_{L_1',L_2'}$. Jeder Summand von $R_{\rm st}$ besteht aus reinen Tensoren $p_J\otimes\xi$ mit konstantem $p_J\ne0$. Ein reiner Tensor mit $p\ne0$ in $(L_1\oplus L_2)\otimes E_*$ hat $\xi\in E_*$. Für $v\in S^\perp\setminus0$ ist $R_z(v,-)|_{E_*^\perp}$ deshalb höchstens eindimensional, aber (SN) verlangt acht Dimensionen. Der Zweig $\gamma=1$ von $(5,9,13,1,3)$ fällt.

## 7. Kontrollrechnung

Ein Rechenblock, Python 3, Laufzeit unter einer Sekunde. Skript im Anhang.

### 7.1 Buchführung 14 → 6

**hergeleitet.** `rest14.py` erzeugt den 238er-Filter und die Schlupf-zwei-Tests (Bericht Schlupf zwei §4) wortgleich neu. Dann wendet es die neuen Bedingungen an, und zwar nur als Funktion von $(\rho,l,\gamma)$:
- $\gamma=0$, $\rho\in\{4,5\}$, $l\ge6$ und $l>5\rho-16$ verlangen $l\le3\rho-5$, nach (KT) und dem Gleichheitsausschluss;
- $\gamma=1$ mit $(\rho,l)=(5,9)$ fällt.

Die Bedingung $l\ge6$ sichert bei $\rho=5$ den Ausschluss von $\epsilon=0$ und damit (C2). Ausgabe:

```text
filter 238 slack2 24 old rest 14 pairs 16
new rest 6 pairs 7
  (4, 6, 10, 1, 4) [0]
  (4, 7, 11, 1, 4) [0]
  (5, 9, 13, 1, 3) [0]
  (5, 10, 14, 1, 3) [0]
  (5, 10, 14, 1, 4) [0]
  (6, 12, 16, 1, 2) [0, 1]
excluded now [(4, 8, 12, 1, 4), (4, 8, 12, 2, 2), (4, 8, 12, 2, 3), (5, 11, 15, 1, 3), (5, 11, 15, 2, 1), (5, 11, 15, 2, 2), (5, 12, 16, 2, 2), (5, 12, 16, 2, 3)]
total falling in 238-filter 232
```

Das stimmt mit §0 und §4 des Berichts überein: acht Fünftupel fallen, sechs bleiben, sieben Paare, 232 von 238.

### 7.2 Zusatz ohne den 238er-Filter (außerhalb des Auftrags)

**hergeleitet, unter einer Annahme.** Dieselben Regeln auf die 42 Fünftupel aus der Schlupf-zwei-Gegenlesung §7.2:

```text
no filter: old 42 new 21
no filter, outside 238-filter, still open 15
Counter({(4, 6, (0,)): 2, (4, 7, (0,)): 2, (5, 9, (0,)): 2, (6, 12, (0, 1)): 2, (4, 4, (0, 1)): 1, (4, 5, (0,)): 1, (5, 7, (0, 1)): 1, (5, 8, (0, 1)): 1, (5, 10, (0,)): 1, (6, 10, (0, 1, 2)): 1, (6, 11, (0, 1)): 1})
no filter, outside 238-filter, newly excluded [(4, 8, 12, 0, 6), (4, 8, 12, 1, 5), (4, 8, 12, 2, 4), (4, 8, 12, 2, 5), (5, 11, 15, 0, 5), (5, 11, 15, 1, 4), (5, 11, 15, 2, 3), (5, 11, 15, 2, 4), (5, 12, 16, 0, 5), (5, 12, 16, 1, 3), (5, 12, 16, 1, 4), (5, 12, 16, 2, 1), (5, 12, 16, 2, 4)]
```

**offen.** Die Annahme: Für diese Fünftupel tragen die Vorstufen genauso wie für die 24, also $\Delta=2$, (C2) und die Komplementarität aus Schlupf zwei §§2, 3.6–3.7. Für $\rho\in\{4,5\}$, $l\ge6$ hängen diese Schlüsse nach meiner Lesung nur von $(\rho,l)$ ab, und die Schlupf-zwei-Gegenlesung (Präzisierung 7) zeigt den Ausschluss eines konstanten $R_z$ ohne Filter. Einige der 28 haben aber $\delta=0$, und ob ein Eingang $\delta\ge1$ benutzt, habe ich nicht nachgesehen. Die Zahl 21 ist deshalb nur ein Hinweis für die getrennte Filterlesung. Sie ist keine Restliste.

## 8. Übernommene Eingänge, nicht erneut hergeleitet

**übernommen (Quellen wie im Bericht und in der Schlupf-zwei-Gegenlesung §8).**
- Normalform, (B4), (SN), (S2), (SB), (KW), (DS), der stabile Teil von (ZS), das Punktklassenlemma und das Zweitschnittargument.
- (RP links), (BLOCK) mit Mirandola–Zémor Theorem 3.3, das statische Restriktionslemma, (ENV), (PZ+) einschließlich der Einzelschranke für $B_x$, (C2), die Komplementarität aus Schlupf zwei §3.7 und (SAT4). Diese Teile sind in der Schlupf-zwei-Gegenlesung nachgelesen. Ich habe sie nur so weit nachvollzogen, wie es für ihre Anwendung hier nötig war, insbesondere die Gültigkeit der $B_x$-Schranke für jedes $x$.
- Der 238er-Filter aus Moonshot §5. Er ist nicht gegengelesen, und die Liste der sechs hängt von ihm ab.

## 9. Präzisierungen (keine Reparatur nötig)

**hergeleitet.**
1. §2.2: „(PZ/B) ergäbe $l\le5\rho-16$“: Gebraucht wird nur der Teil (PZ+), also $q+\epsilon\ge5$ und $l-q\le4\rho-20+4\epsilon$, nicht die Einzelschranke für $B_x$.
2. §§2.3–2.4: Den Schritt „Verlust höchstens $d$“ als Lemma ausschreiben, wie in §3 oben. Für $\dim T_i=d$ die konkreten Reihenfolgen nennen: drei Kerne entlang eines Weges in $K_{2,2}$, dann der vierte. Der Satz über „jede gekreuzte Kante … als Anfang“ ist ungenau, denn der Anfang eines Verfahrens ist ein einzelner Kern der Dimension $3d$.
3. §2.4, „Alternativ …“: Die Begründung trägt erst mit dem Schritt aus §4 oben ($q=4$ erzwungen, $G_Z=(L_1\oplus L_2)\otimes E$, Zerlegung $p=s_1+s_2$, also $R^c\subseteq X^*\otimes E$). Diesen Schritt ausschreiben oder den Satz streichen, denn für den Ausschluss wird er nicht gebraucht.
4. §2.5: „Generische Zweierscheibe“ durch die offenen Bedingungen (O) aus §5 oben ersetzen. (GEN-OUT) gilt dann für jedes $V$ in (O), über jeder Erweiterung. Im Beweis von (RATIO) genügt es, dass jede Zweierscheibe $\ker a$ trifft und dass für festes, passend gewähltes $w$ die zulässigen $v$ eine nichtleere offene Menge bilden. Der Dominanzschluss und die „unabhängigen Transzendenten“ sind dann überflüssig.
5. §2.6: Im Fall zweier Geraden werden beide Zeilen annulliert. Dann ist $\epsilon=0$, und das ist sofort ein Widerspruch. Der Satz „Die annullierte originale Ergänzungszeile liegt in $G_Z$“ betrifft nur die beiden anderen Fälle.
6. §§2.1, 3.1: „Zweitschnittargument“ und „Zweitschnittschluss aus §3.4 der Vorarbeit“ meinen das statische Restriktionslemma aus Schlupf zwei §3.4 mit $Z=X$. Das sollte so dastehen.
7. §2.5: In (RATIO) ist $\dim W=2$, weil $(t_j/c_j)$ wegen $b_*\ne0$ nicht konstant ist. Für die Schranke genügt aber $\dim W\le2$.
8. §§2.2, 2.6: Für (EDGE) genügt $\dim R^c|_{Z\otimes Y}=\dim R_Z-2$. Diese Gleichung gilt bei $(5,9)$ in beiden Fällen $\epsilon\in\{1,2\}$. Die stärkere Aussage $C_Z=R^c|_{Z\otimes Y}$ ist nur bei $\epsilon=2$ hergeleitet; so sagt es der Bericht in §2.6 selbst. Ein Satz dazu in §2.3 würde klarstellen, dass (KT) nur die Dimensionsgleichung braucht.
9. §1 und §0: Lesestand. Der Bericht nennt `ebc281e`. Die tragenden Eingänge sind dort und an `e80e5b7` zeichengleich. Die Auftragsdatei dieser Gegenlesung liegt beim Lesen nur im offenen Pull Request #1258 (§0 oben).

**offen.** Nicht Gegenstand dieser Lesung waren:
- die sechs Restprofile und der „nächste gezielte Angriff“ in §4 des Berichts;
- die Vollständigkeit des 238er-Filters (Schlupf-zwei-Gegenlesung §7.2) und die Annahme in §7.2 oben;
- die Eingänge in §8.

Eine Aussage über $R_K(\langle4,2,10\rangle)\ge63$ folgt aus dieser Lesung nicht.

## Anhang: Skript

Aufruf: `python3 -I rest14.py`.

```python
# Bookkeeping check for chatgpt-4210-rest14.md: 14 -> 6 rest profiles, 16 -> 7 profile-gamma pairs.
# Part 1 reproduces the 238-filter and the slack-two tests (script of Schlupf zwei, section 4).
# Part 2 applies the new conditions of the rest14 report, stated in (rho, l, gamma) only:
#   gamma=0, rho in {4,5}, l>=6, l>5rho-16  ->  (KT) l<=3rho-4, equality l=3rho-4 excluded (EQ-KT/ESS/RATIO)
#   gamma=1, (rho,l)=(5,9)                   ->  excluded (section 3)
# Part 3 (outside the assignment) applies the same rules to the 42 tuples without the filter (Opus 7.2).
from collections import Counter
P=[]
for rho in range(3,9):
 for delta in range(4):
  for k in range(5,11):
   s=10-k;j=k-rho;p=5 if s>=2 else 3 if s==1 else 0
   if not (delta<=2*j and j<=2*delta):continue
   for l in range(rho,min(12,3*rho-max(delta,j))+1):
    q0=l-rho
    if delta==1 and s>=2 and q0>2*rho-4:continue
    for h in range(2*rho+delta,min(l+6,3*k,4*k-10)+1):
     ts=[t for t in range(rho-max(0,j-delta)+1)
         if q0<=2*t and h>=2*rho+delta+t
         and 2*q0<=3*t+k-p and p<=3*(k-t)
         and (delta!=1 or t<=rho-1)]
     if ts:P.append((rho,l,h,delta,s))
P2=sorted(p for p in P if p[1]+6-p[2]==2)
def old_ok(p,g):
  rho,l,h,delta,s=p
  if not any(q+e>=5 and 0<=l-q<=4*rho-20+4*e for e in range(3-g) for q in range(rho+1)): return False
  if g==0 and not any(30-l-E<3*(rho+E) for E in range(5)): return False
  return True
def new_ok(p,g):
  rho,l=p[0],p[1]
  if not old_ok(p,g): return False
  if g==0 and rho in (4,5) and l>=6 and l>5*rho-16 and l>=3*rho-4: return False
  if g==1 and (rho,l)==(5,9): return False
  return True
old={p:[g for g in range(3) if old_ok(p,g)] for p in P2}; old={p:g for p,g in old.items() if g}
new={p:[g for g in range(3) if new_ok(p,g)] for p in P2}; new={p:g for p,g in new.items() if g}
print('filter',len(P),'slack2',len(P2),'old rest',len(old),'pairs',sum(map(len,old.values())))
print('new rest',len(new),'pairs',sum(map(len,new.values())))
for p in sorted(new): print(' ',p,new[p])
print('excluded now',sorted(set(old)-set(new)))
print('total falling in 238-filter',len(P)-len(new))
# Part 3: without the 238-filter
F=[]
for rho in range(0,11):
 for s in range(0,11):
  j=10-s-rho
  if j<0: continue
  for delta in range(0,2*j+1):
   if j>2*delta: continue
   for l in range(rho,13):
    if 3*rho+2*delta<=l+8: F.append((rho,l,l+4,delta,s))
o3={p:[g for g in range(3) if old_ok(p,g)] for p in F}; o3={p:g for p,g in o3.items() if g}
n3={p:[g for g in range(3) if new_ok(p,g)] for p in F}; n3={p:g for p,g in n3.items() if g}
print('no filter: old',len(o3),'new',len(n3))
extra=sorted(set(n3)-set(P2))
print('no filter, outside 238-filter, still open',len(extra))
print(Counter((p[0],p[1],tuple(n3[p])) for p in extra))
print('no filter, outside 238-filter, newly excluded',sorted(set(o3)-set(n3)-set(P2)))
```
