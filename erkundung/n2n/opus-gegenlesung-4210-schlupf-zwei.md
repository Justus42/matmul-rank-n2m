Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „4210, Länge 62: Schlupf zwei — zehn Profile fallen durch die konstante Scheibenhülle“

## 0. Urteil

**Urteil: trägt.** In `erkundung/n2n/chatgpt-4210-schlupf-zwei.md` habe ich an keinem der sechs Prüfpunkte aus §5 des Berichts eine Lücke gefunden, die einen Schluss kippt. Ich habe keine Reparatur gebraucht. Relativ zu den Eingängen in §8 unten gilt: Jede Zerlegung von $\langle4,2,10\rangle$ der Länge 62 mit $\upsilon=2$, deren Fünftupel im alten 238er-Filter liegt, hat $\Delta=2$, $\eta_1=\eta_2=0$ und eines der 14 Fünftupel aus §0 des Berichts, mit den dort angegebenen Werten von $\gamma$. Das gilt über jedem Körper. Es folgen acht Präzisierungen (§9).

**hergeleitet (Hinweis zur Reichweite, keine Lücke).** Anders als bei Schlupf null und Schlupf eins hängt die Restliste hier vom 238er-Filter aus Moonshot §5 ab. Ohne diesen Filter lassen die neuen Bedingungen 42 Fünftupel übrig statt 14 (§7.2). Die zehn ausgeschlossenen Fünftupel fallen auch ohne Filter. Der Bericht sagt selbst, dass er den Filter nicht neu beweist. Gegengelesen ist er bisher nicht (DS-Gegenlesung §0, Gegenlesung gesättigt §7, Gegenlesung rho7 §8). Vor einem Statuswechsel für „14 Restprofile“ müsste deshalb auch der Filter gelesen werden, insbesondere die Bedingungen $k\ge5$, $h\le\min(3k,4k-10)$ und $2(l-\rho)\le3t+k-p$.

**hergeleitet (Zusatzfrage zu Prüfpunkt 4).** Die Quelle habe ich abgerufen: arXiv:1501.06419v2, Fassung vom 20. August 2015, 18 Seiten. Theorem 3.3 gilt in der benutzten Form, für Unterräume von $K^n$ mit komponentenweisem Produkt über einem beliebigen Körper $K$, auch einem unendlichen, mit $\operatorname{St}(ST)=\{x\in K^n:xST\subseteq ST\}$. Einzelheiten stehen in §4.1.

**übernommen (Quelle: Git).** Lesestand ist `6a87ae7e08e044e14803f6b300ac4916ef251414` („Ablage Schlupf zwei, Buendelsatz, Auftrag Gegenlesung“). Das ist der erste Commit auf `main`, der `erkundung/n2n/auftrag-opus-gegenlesung-4210-schlupf-zwei.md` enthält. Er kam mit dem Merge `57f7b45` (#1247) auf `main`. Alle gelesenen Dateien sind dort und an `57f7b45` zeichengleich. Gelesen habe ich:
- `CLAUDE.md`;
- `erkundung/n2n/chatgpt-4210-schlupf-zwei.md`, vollständig;
- `erkundung/n2n/auftrag-chatgpt-4210-schlupf-zwei.md`;
- als Eingänge `erkundung/n2n/opus-gegenlesung-ds.md`, `erkundung/n2n/opus-gegenlesung-4210-schlupf-eins.md`, `erkundung/n2n/opus-gegenlesung-4210-rho7.md` §§0–2 und 7–8 sowie `erkundung/n2n/opus-gegenlesung-4210-gesaettigt.md`, Letztere nur auf die Stellen zum Filter durchsucht;
- `erkundung/n2n/chatgpt-4210-schlupf-eins.md`, vollständig, und `erkundung/n2n/chatgpt-4210-rho7.md` §§0–3.6.

Für die Kontrollrechnung kam `verfahren/4x2x4-r26-s001.json` dazu. Ins Projektgedächtnis eingeblendete Prüfurteile habe ich nicht gesehen.

**offen.** Diese Lesung ist keine Prüfung im Sinne von Abschnitt 5 des Protokolls und keine Lean-Formalisierung. Sie setzt keinen Status. Die Eingänge in §8 habe ich nicht erneut hergeleitet. Die 14 Restprofile waren nicht Gegenstand des Auftrags.

**Notation.** Wie im Bericht: $F=k(z)$ mit $k=\bar k$, $X=F^4$, $Y=F^{10}$, $a_t(z)=A_t+zC_t$, $b_t(z)=B_t+zJ_t$, $M_z(x\otimes y)=(a_t(x)b_t(y))_t$, $\mathcal L_z=\ker M_z$, $R_z=\mathcal L_z^\perp$ mit $\dim R_z=10+l$. Für einen konstanten Raum $V\subseteq X$ ist $R_V(z)=R_z|_{V\otimes Y}$ und $R_V^+$ der von allen Koeffizienten der eingeschränkten Zeilen aufgespannte konstante Raum. Weiter $\mathcal L_V^+=(R_V^+)^\perp\subseteq V\otimes Y$, $T=AD^\vee$, $\gamma=\dim T-\dim D^\vee$ und $d=\Delta-\gamma$. „Konstant“ heißt: über $k$ definiert.

## 1. Prüfpunkt 1: §2, (FR-V)/(STR), Dualklassifikation bei Δ = 1, (PZ) bei G_z = 0

**Erste Lücke: keine.**

**hergeleitet (konstantes $R_z$).** (FR-V), (ROOT-V), (SV) und (STR) mit $V=X$ brauchen die Konstanz von $R_z$, die linearen Pencils, (SN) und $W(CB)=I$. Den Schlupf brauchen sie nicht. So steht es in der Schlupf-eins-Gegenlesung §§1 und 6, und ich habe es an Schlupf eins §2.1 nachgelesen. Für die 24 Fünftupel gilt $30-l\ge18>15\ge3(\rho-\delta)$. Der Schluss gilt sogar ohne Filter: Aus $3\rho+2\delta\le l+8$ folgt $3(\rho-\delta)\le l+8-5\delta$. Mit $30-l<3(\rho-\delta)$ erzwingt das $2l>22+5\delta$, also $l=12$ und $\delta=0$, und dann $\rho\ge7$. Das widerspricht $3\rho\le20$. Ein konstantes $R_z$ ist also bei $\upsilon=2$ immer ausgeschlossen (Präzisierung 7).

**hergeleitet ($\Delta=0$).** Dann gilt $D^\vee=H^\vee$ und, wegen $AD^\vee\subseteq H^\vee$, auch $AH^\vee=H^\vee$. Der (KON)-Beweis braucht nur die Stabilität von $H^\vee$ (Schlupf-eins-Gegenlesung §6). Also ist $R_z$ konstant. Alle drei Aufteilungen mit $\Delta=0$ fallen.

**hergeleitet ($\Delta=1$, Dualklassifikation).** Ich bin Schlupf eins §3.1 Schritt für Schritt durchgegangen.
- Fall 2a ($D^\vee$ stabil) benutzt nur $\dim D^\vee=\dim H^\vee-1=9+l$.
- Fall 2b benutzt nur Kodimension eins: $AD^\vee=H^\vee=D^\vee\oplus Fe$, die Proportionalität der $\ell_b$, die eine wachsende Faser, die Ausnahmeebene $V_z$, das Polargument für $S\ne0$ und die Trägerformel bei $\dim S\in\{1,2\}$.

Keiner dieser Schritte geht über $\eta_1$, $\eta_2$ oder $\upsilon$. (CS) gilt also bei $(\Delta,\eta_1,\eta_2)\in\{(1,1,0),(1,0,1)\}$ wortgleich. Die konstante Scheibe $Z\subseteq S^\perp$ hat dann ein konstantes $R_Z=R^c|_{Z\otimes Y}$. Den Ausschluss der echt bewegten Ausnahmegerade (Schlupf eins §3.3) braucht §2 des Berichts tatsächlich nicht. Dieser Ausschluss benutzte $\rho\le7$ und $s=3$ bei $\rho=7$.

**hergeleitet ((PZ) bei $G_z=0$).** In Schlupf eins §3.2 stammt die Bedingung $0<\dim G_z$ allein aus $R_z=R^c+G_z$ und der Nichtkonstanz. (VAR), (VZ), der Transport und $Y_0$ benutzen $G_z\ne0$ nicht. Die rechte Seite ist
$$4\rho-20=2\bigl[(2q-10)+2(\rho-q)\bigr],$$
also eine Summe nichtnegativer Terme. Bei $G_z=0$ sagt (PZ) daher genau $5\le q=l\le\rho$. Die Folgerungen in §2 stimmen:
- $\rho\le4$ ist unmöglich;
- bei $\rho=5$ folgt $l\le5$, aber die $\rho=5$-Profile haben $l\ge9$;
- bei $\rho=6$ folgt $l\le10$, aber das Profil hat $l=12$.

Für $(1,1,0)$ und $(1,0,1)$ genügt sogar irgendeine konstante Zweierscheibe mit konstanter Restriktion.

## 2. Prüfpunkt 2: §3.1, Wurzelargument auf dem Hüllenquotienten (RH), Striktheit

**Erste Lücke: keine.**

**hergeleitet (woher (SN) und $W(CB)=I$ kommen).** $W(CB)=I$ ist der konstante Koeffizient von $W(\dot ab)=I$, also eine Identität der echten Zerlegung. Für jedes $\zeta\in V\otimes Y$ über $F$ gilt $\zeta=\sum_t(C_t\otimes B_t)(\zeta)\,O_t$. Wegen $\mathcal L_V^+\subseteq\mathcal L_V(z)$ und $R_V^+\perp\mathcal L_V^+$ ist $g_t=C_t|_V\otimes B_t\bmod R_V^+$ auf $\mathcal L_V^+$ wohldefiniert. Die $g_t$ spannen $(\mathcal L_V^+)^*$. Auch die Injektivität von $M_V^+(v,-)$ kommt aus der echten Zerlegung: Aus $v\otimes y\in\mathcal L_V^+\subseteq\ker M_z$ folgt nach (SN) $y=0$. Eine fiktive neue Zerlegung wird nirgends vorausgesetzt.

**hergeleitet (Aktivität).** Sei $a_t|_V=(\alpha+z\beta)p$ statisch. Die drei Koeffizienten der Zeile, nämlich $\alpha\,p\otimes B$, $\beta\,p\otimes B+\alpha\,p\otimes J$ und $\beta\,p\otimes J$, liegen in $R_V^+$. Daraus folgt $p\otimes B,\ p\otimes J\in R_V^+$, also $g_t=\beta\,p\otimes B\equiv0$. Rechts statisch geht es symmetrisch, und $a_t|_V\equiv0$ ist trivial inaktiv. An aktiven Indizes sind also $A_t|_V,C_t|_V$ unabhängig und ebenso $B_t,J_t$.

**hergeleitet (Wurzel und Rückkehr).** Die Zeile ist ein Polynom in $z$ mit Koeffizienten in $R_{V,k}^+$. Auswertung bei $z_t\in k$ gibt $p_t\otimes d_t\in R_V^+$ mit $p_t(v)=0$, $p_t\ne0$ und $d_t\ne0$. $C_t|_V\otimes J_t$ ist der $z^2$-Koeffizient, also gilt $g_t\equiv C_t|_V\otimes d_t$. Für $y\in D_V^+(v)$ und $r\in R_{V,0}^+$ gilt $r(x,y)=r(v,y')=0$. Daraus folgt $B_*\subseteq D_V^+(v)^\perp$, und $b_*$ ist höchstens der Rang des Hüllensterns an $(v,x)$, also $b_*\le\rho_V^+$. Aus $(V\otimes Y)^*=R_V^++V^*\otimes B_*$ folgen $\mathcal L_V^+\cap(V\otimes D_V^+(v))=0$ und die Injektivität der konstanten Rückkehr. Die Zählung $\dim\mathcal L_V^+=n'b_*-\dim(R_V^+\cap V^*\otimes B_*)\le(n'-1)b_*$ stimmt.

**hergeleitet (Striktheit).** Der Gleichheitsfall ist wortgleich zu (STR) in Schlupf eins §2.1. Dort gegengelesen ist er in der Schlupf-eins-Gegenlesung §1. Er benutzt nur, dass $R_V^+$ konstant ist und alle eingeschränkten Zeilen enthält. Genau das liefert die Hülle per Definition. Ist $b_*=0$, dann ist kein Index aktiv und $\mathcal L_V^+=0$. Bei $\dim\mathcal L_V^+>0$ und $n'\ge3$ gilt also $\dim\mathcal L_V^+\le b_*<(n'-1)b_*$ oder $\dim\mathcal L_V^+<(n'-1)b_*$. Die Generizitätsbedingungen an $v$ sind endlich viele Zariski-offene Bedingungen: $C_t(v)\ne0$ für aktive $t$, und die endlich vielen Hyperebenen $L_{12}^\perp$ werden vermieden.

## 3. Prüfpunkt 3: §3.2, Transport der Hüllenkerne, (VAR), 2(10 − q − ε) und 4ε

**Erste Lücke: keine.**

**hergeleitet (Kerndimensionen).** Für jedes $w\in Z_F\setminus0$ und eine Ergänzung $w'$ ist der Hüllenstern $F^{+,w}_{w'}$ surjektiv auf $M_Z^+(Z\otimes Y)/M_Z^+(w,Y)$. Dieser Raum hat Dimension $q+\epsilon$. Also gilt $\dim N_w^+=10-q-\epsilon$ für jedes $w\ne0$, nicht nur generisch. $N_w^+\subseteq N_w$ folgt aus $\mathcal L_Z^+\subseteq\mathcal L_Z(z)$.

**hergeleitet (Transport).** Für konstante $x,v,y$ ist $E_y^+x$ konstant, weil $\mathcal L_Z^+$ konstant ist. Koordinatenweise gilt $a_t(x)b_t(y)=a_t(v)b_t(E_y^+x)$. Gekürzt wird nur an Zeilen mit $a_t(v)\not\equiv0$. Bei generischem $v$ sind das genau die Zeilen mit $a_t|_Z\not\equiv0$, und an den übrigen verschwinden beide Seiten. Der Bericht sagt, die vertauschte Identität gelte „auch im Hüllenquotienten“. Das stimmt aus folgendem Grund: Der Vektor $\zeta=x\otimes E_y^+w-w\otimes E_y^+x$ ist konstant und liegt in $\mathcal L_Z(z)$. Jede Zeile $r_t(z)$ verschwindet auf ihm also als Polynom in $z$. Damit verschwinden alle Koeffizienten, und $\zeta\in\mathcal L_Z^+$ (Präzisierung 1). Es folgt $E^+_{\cdot}(w)\colon N_v^+\to N_w^+$. Diese Abbildung ist nach (RH) injektiv, und die Dimensionen sind gleich. Für zwei unabhängige konstante $w_1,w_2$ ist $N_{w_1}^+\oplus N_{w_2}^+=E^+(Z\otimes N_v^+)$, mit Dimension $2(10-q-\epsilon)$.

**hergeleitet (Reihenfolge bei (VAR)).** $T_w$ auf $R^v_{z,0}$ ist dual zum echten Stern $F^v_w$. Sein Bild ist $N_v^\perp$ mit dem **tatsächlichen** Scheibenkern $N_v$, nicht mit $N_v^+$. (VAR) gibt deshalb zuerst $\dim B_x|_{N_v}\le\rho-q$. Erst die Einschränkung auf $N_v^+\subseteq N_v$ gibt die Schranke auf dem Hüllenkern. Die Reihenfolge im Bericht ist richtig. Beide Normierungsrichtungen $w_1,w_2$ dürfen beliebige unabhängige Richtungen in $Z$ sein.

**hergeleitet (Budget).**
$$\dim B_x\le\bigl(10-2(10-q-\epsilon)\bigr)+2(\rho-q)=2\rho-10+2\epsilon.$$
$G_z$ verschwindet auf $Z$ und bettet sich deshalb in $B_{x_3}\oplus B_{x_4}$ ein. Das gibt $l-q\le4\rho-20+4\epsilon$. Der Zuwachs gegenüber (PZ) ist genau $2\epsilon$ je Ergänzungsrichtung, zusammen $4\epsilon$. Die rechte Seite ist wieder eine Summe nichtnegativer Terme, nämlich $2[(2(q+\epsilon)-10)+2(\rho-q)]$. Der Fall $G_z=0$ ist also eingeschlossen.

## 4. Prüfpunkt 4: §§3.3–3.4, (BLOCK), (RP links), statische Restriktion

**Erste Lücke: keine.**

### 4.1 Die Quelle

**hergeleitet (Quelle gelesen).** Abgerufen habe ich `https://arxiv.org/pdf/1501.06419v2`, „arXiv:1501.06419v2 [cs.IT] 20 Aug 2015“, 18 Seiten, SHA-256 `217fc7cb…d437566`.
- §2 (S. 3) sagt: „We shall need, in a couple of occasions, to deal with fields that may be infinite in which case we will use the notation $K$.“
- §2.3 (S. 5) definiert $\operatorname{St}(V):=\{x\in K^n:xV\subseteq V\}$.
- Theorem 3.3 (S. 7) lautet wörtlich: „Let $S,T\subseteq K^n$ be non-zero $K$-vector spaces. Then $\dim ST\ge\dim S+\dim T-\dim\operatorname{St}(ST)$.“ Remark 3.4 sagt, dass $ST$ hier das komponentenweise Produkt ist. Das ist anders als bei Theorem 3.2 (Hou–Leung–Xiang), das eine separable Körpererweiterung verlangt.

**hergeleitet (Beweis nachgelesen).** Remark 3.5 (S. 8) führt den Satz auf volle Träger zurück. Dabei ist $\operatorname{St}$ in ganz $K^n$ genommen, Koordinaten außerhalb des Trägers eingeschlossen. Der Beweis (S. 8–9) behandelt zuerst unendliches $K$. Er benutzt Lemma 3.6, dort mit Beweis, und Remark 2.8: Es gibt nur endlich viele Teilalgebren. Das folgt aus Lemma 2.7, dort mit Beweis. Endliches $K$ wird danach über $K(t)$ und Lemma 2.9 erledigt. Dieser Teil zitiert [15] und wird für $F=k(z)$ nicht gebraucht. Charakteristik und Separabilität kommen im Fall unendlicher Körper nicht vor. Eine stillschweigende Stelle: In Lemma 3.6 wird die Induktionsannahme auf $T(e)\supseteq T$ angewandt. Dafür braucht $T(e)$ eine Basis invertierbarer Elemente. Über unendlichem $K$ gilt das, weil $T(e)$ vollen Träger hat (Präzisierung 5). Die Form im Bericht, über beliebigem und auch unendlichem Körper und mit dem Stabilisator von $UV$, stimmt also mit der Quelle überein.

### 4.2 (BLOCK)

**hergeleitet.**
- Wegen $1\in A$ gilt $\operatorname{supp}T=\operatorname{supp}D^\vee$.
- $\operatorname{St}(T)$ ist auf dem Träger eine unitale Teilalgebra, mit einer Basis disjunkter Projektoren $\pi_I$ (Lemma 2.7 der Quelle, oder der Interpolationsbeweis im Bericht).
- Wegen $\pi_I\in\operatorname{St}(T)$ gilt $T_I=\pi_IT\subseteq T\subseteq H^\vee$.
- Die Projektion ist multiplikativ, also $T_I=A_ID_I$ mit $D_I=\pi_ID^\vee\ne0$ und $1_I\in A_I$.

Zu $\dim\operatorname{St}(T_I)=1$ in $F^I$: Ist $xT_I\subseteq T_I$ und $x'=x\oplus0$, dann gilt $x'T=xT_I\subseteq T_I\subseteq T$, also $x'\in\operatorname{St}(T)=\operatorname{span}\{\pi_J\}$. Weil $x'$ auf $I$ getragen ist, folgt $x'\in F\pi_I$ (Präzisierung 2). Kneser gibt dann $\dim T_I\ge\dim A_I+\dim D_I-1$. Mit $D^\vee\subseteq\bigoplus_ID_I$ folgt (BLOCK). Die Zerlegung von $D^\vee$ selbst wird nicht gebraucht, wie der Bericht sagt. $\dim A_I=\operatorname{rk}(x\mapsto(a_t(x)/u_t)_{t\in I})=\dim V_{I,z}$ stimmt.

**hergeleitet (Invarianz der Blöcke).** Die Umbenennung $\sigma:k(z)\to k(w)$ ist ein Körperisomorphismus über $k$. Er bildet $W$, die Pencils und $x_0$ auf sich ab, also $T(z)$ auf $T(w)$ und $\operatorname{St}(T(z))$ auf $\operatorname{St}(T(w))$. Die Projektoren haben Einträge 0 und 1 und bleiben fest. Die Blockpartition ist also an beiden Schnitten dieselbe.

### 4.3 (RP links) und die statische Restriktion

**hergeleitet ((RP links)).** Das Lemma ist (RP) aus rho7 §2.1, angewandt auf $p_t=a_t$, $t\in I$, in $X^*$. Gegengelesen ist es in der rho7-Gegenlesung §1, einschließlich $k=\bar k$ für den Polschluss und konstantem Rest. Die Anwendung: Für $h^\vee\in T_I$ gilt $c_x(t)=q_{Lx}(t)+s_t(x)/u_t$ auf $I$ mit $s_t\in S_I$. Weil $L$ $F$-linear ist, liegt $Lx$ in $X$ und $q_{Lx}b(y)$ in $P$. Aus $h^\vee\perp P$ folgt $\phi(x,y)=\sum_{t\in I}h^\vee_ts_t(x)b_t(y)/u_t$, also $\phi\in S_I\otimes Y^*$. Gebraucht werden nur der Träger in $I$ und $h^\vee\in H^\vee$, kein stabiler rechter Rahmen.

**hergeleitet (statische Restriktion).** Sei $a_t|_Z=(\alpha+z\beta)p$ an $t\in I$. Dann ist $\dot a_t|_Z=\beta p$ proportional zu $a_t|_Z$. Für $\zeta\in\mathcal L_z\cap(Z\otimes Y)$ verschwindet $(\dot ab)(\zeta)_t$ also wegen $(M_z\zeta)_t=0$. (B4) gilt für jedes $\zeta$ über $F$ und gibt $\zeta=W((\dot ab)(\zeta))$. Die Zeile $\phi_wW=h^\vee_w\operatorname{diag}(u(w))^{-1}$ ist auf $I$ getragen, weil $W$ konstant ist und die Blöcke bei $w$ dieselben sind (§4.2). Also gilt $\phi_w(\zeta)=0$. Der Konstanztest aus §1 des Berichts ist korrekt: Der Annulator aller Koeffizientenvektoren einer polynomialen Basis von $\mathcal L_Z(z)$ ist genau der konstante Anteil $C_Z$ von $R_Z(z)$. Damit gilt $\phi_w|_{Z\otimes Y}\in C_Z\otimes k(w)$, und die Umbenennung gibt die Aussage bei $z$. Zentral ist $R_T|_{Z\otimes Y}\subseteq C_Z$. Dass die Originalzeilen eines Blocks in $R_T$ liegen, wird nicht gebraucht. Der Bericht sagt das auch nicht.

## 5. Prüfpunkt 5: §3.4, (ENV) und Vollständigkeit des Scheibenbaus

**Erste Lücke: keine.**

**hergeleitet (Bedingungen je Block).**
- Ein Block mit $\dim A_I=1$ liegt in einer Punktklasse: $a_t=u_t\ell$ auf $I$. Nach (RP links) und $T_I\ne0$ gilt $S_I\ne0$. Also ist $\ell$ konstant, und die Zeilen sind statisch.
- Ein Block mit konstanter Ebene $V_I$: Die Koeffizienten $A_t,C_t$ liegen in $V_I$, weil $a_t$ ein Polynom in einem konstanten Raum ist. Aus $\dim(Z\cap V_I^\perp)\ge1$ folgt $\dim V_I|_Z\le1$, und alle Restriktionen sind statisch oder null.
- Ein Block mit nichtkonstanter Ebene: Hier ist $S_I\ne0$ (wie oben), also $\dim S_I=1$, und die Bedingung $Z\subseteq S_I^\perp$ ist eine Hyperebenenbedingung. Der im Bericht erwähnte Fall $S_I=0$ kommt nicht vor (Präzisierung 3).
- Der Fall $\dim A_I=3$ tritt nur bei $\gamma=\Delta=2$ und $d=0$ auf. Er ist richtig behandelt: Bei konstantem Dreiraum muss $Z$ die Annulatorgerade enthalten. Sonst gilt $\dim S_I\le2$ und $Z\subseteq S_I^\perp$.

**hergeleitet (Ergänzungszeilen und Budget).** Die $d$ Ergänzungszeilen sind echte Originalzeilen, gewählt als Basis modulo $R_T(z)$. Das geht, weil die Originalzeilen $R_z$ aufspannen. Hat eine solche Zeile eine zweidimensionale Koeffizientenebene $P$, dann macht $\dim(Z\cap P^\perp)\ge1$ ihre Restriktion statisch oder null. Nach (BLOCK) ist die Zahl der Bedingungen höchstens $\sum_I(\dim A_I-1)+d\le\gamma+d=\Delta=2$. Alle Kombinationen in $k^4$ sind erfüllbar:
- zwei Hyperebenen: $Z$ im mindestens zweidimensionalen Schnitt;
- eine Hyperebene $H$ und ein Treffraum $Q$: eine Gerade in $Q\cap H\ne0$, ergänzt in $H$;
- zwei Treffräume $Q_1,Q_2$: je eine Gerade, unabhängig gewählt, oder $Z=Q_1$ bei $Q_1=Q_2$;
- der Dreiraumfall allein.

Die Fallunterscheidung im Bericht ist vollständig.

**hergeleitet ((ENV)).** $R_z=R_T(z)+\operatorname{span}_F\{r_{t_j}\}$. Einschränkung auf $Z\otimes Y$ und $R_T|_Z\subseteq C_Z\subseteq R_Z(z)$ geben $R_Z(z)=C_Z+\operatorname{span}_F\{p_j\otimes b_{t_j}(z)\}$. Der Raum $C_Z+\operatorname{span}_k\{p_j\otimes B_{t_j},p_j\otimes J_{t_j}\}$ der gewählten $d_Z$ Zeilen ist konstant und enthält $R_Z(z)$. Also gilt $\dim R_Z^+\le\dim C_Z+2d_Z$, und daraus folgt $\epsilon\le d_Z\le d$. Das Kürzen des linearen Skalars ändert nur den Erzeuger einer Linie. Eine Ableitung wird nur als $z$-Koeffizient benutzt. Die Statik folgt aus dem Rang der konstanten Koeffizienten, nicht aus einem Ableitungskriterium für Konstanz. In Charakteristik zwei ändert sich nichts.

## 6. Prüfpunkt 6: §§3.5–3.7, E ≤ 4, ρ_X⁺ ≤ ρ + E, (RH-X), die zehn Profile, (C2), (SAT4)

**Erste Lücke: keine.**

**hergeleitet ($\gamma=2$).** Es gilt $d=0$, also $\epsilon=0$. Die Scheibe ist konstant, und Ansatz 1 (§2 des Berichts) schließt alle 24 Fünftupel aus.

**hergeleitet ($\gamma=1$).** Es gilt $\epsilon\le1$, und $\epsilon=0$ ist ausgeschlossen. Mit $\epsilon=1$ folgen $q\ge4$ und $l\le q+4\rho-16\le5\rho-16$.
- $\rho=3$: $q\ge4>\rho$, unmöglich.
- $\rho=4$: $l\le4$, unmöglich.
- $\rho=5$: $l\le9$. Es bleibt nur $(5,9,13,1,3)$, und dann sind $q=5$ und $q^+=6$ erzwungen, also $\dim Y_0^+=8$, $\dim G_z=4$ und $\dim B_x\le2$. Wegen $\rho=q$ annulliert jedes $B_x$ den Raum $N_{w_1}^+\oplus N_{w_2}^+=Y_0^+$. $G_z$ verschwindet auf $Z$, also gilt $G_z\subseteq Z^\perp\otimes(Y_0^+)^\perp$. Dieser Raum hat Dimension $2\cdot2=4$. Das ist (SAT4).
- $\rho=6$, $l=12$: $q\in\{4,5,6\}$.

**hergeleitet ($\gamma=0$, (C2)).** $D^\vee$ ist stabil. Seine Klassensummanden sind statisch und liegen nach dem Zweitschnittschluss in $R^c$. Das ist der stabile Teil von (ZS) und gegengelesen. Also gilt $\dim R^c\ge8+l$. Kodimension null widerspricht Ansatz 1 (§2 des Berichts). Kodimension eins führt wie in Fall 2a zu einer Scheibe mit $\epsilon=0$, ebenfalls ein Widerspruch. Also gilt (C2) mit zwei Originalzeilen.

**hergeleitet ($E\le4$, $\rho_X^+\le\rho+E$).** $R^c+\operatorname{span}_k\{\text{Koeffizienten von }r_1,r_2\}$ ist konstant und enthält $R_z$. Daraus folgt $\dim R_X^+\le\dim R^c+6=\dim R_z+4$. Die Abbildung $(X\otimes Y)/\mathcal L_X^+\to(X\otimes Y)/\mathcal L_z$ hat einen Kern der Dimension $E$. Also wächst das Bild von $\langle v,x\rangle\otimes Y$ um höchstens $E$, und das für alle Paare. $M_X^+(v,-)$ ist injektiv. Daraus folgt $\rho_X^+\le\rho+E$.

**hergeleitet ((RH-X)).** Es gilt $\dim\mathcal L_X^+=30-l-E\ge14>0$, und (RH) ist mit $n'=4$ strikt. Also $30-l-E<3(\rho+E)$.
- Bei $\rho=3$ ist der ungünstigste Fall $E=4$. Dann muss $l\ge6$ sein. Die Scheibe gibt bei $\rho=3$ nur $q=3$, $\epsilon=2$ und $l=3$. Zusammen fallen alle sieben $\rho=3$-Profile.
- Bei $\rho=4$ gibt (PZ+) $l\le q+4\le8$.

Die Rechnung $(q,\epsilon)=(4,2)$ bei $\rho=4,l=8$ stimmt, ebenso $(3,2),(4,2)$ bei $l\in\{6,7\}$. Die Konstanz von $G_z$ in den Gleichheitsfällen stimmt auch. Der Bericht liest sie zu Recht nicht als Konstanz von $R_z$.

**hergeleitet (komplementäre Ebenen, §3.7).**
- Teilen $S_1,S_2$ eine Gerade, dann gibt $Z=S_1^\perp$ eine Nullrestriktion von $r_1$ und eine statische von $r_2$.
- Ist eine Ebene eindimensional, annulliert man die andere bzw. die Summe.
- In beiden Fällen gilt $\epsilon\le1$ und damit $l\le5\rho-16$. Das widerspricht $\rho=4$ und $\rho=5,l\ge10$.

Also gilt $S_1\oplus S_2=X^*$, und zwar für jede Wahl der Ergänzungszeilen.

**hergeleitet (Zählung).** Der Rechenblock in §4 des Berichts gibt bei mir wortgleich dieselbe Ausgabe (§7.1). Die Existenzquantifizierung über $q,\epsilon,E$ ist nur ein notwendiger Filter, wie im Bericht gesagt.

## 7. Kontrollrechnung

Ein Rechenblock, Python 3, Laufzeit unter fünf Minuten.

### 7.1 Zahlenfilter des Berichts

**hergeleitet.** Das Skript aus §4 des Berichts habe ich unverändert ausgeführt. Die Ausgabe ist wortgleich:

```text
all 238 slack [(0, 139), (1, 75), (2, 24)]
gamma 0 remain 14 [(4, 6, 10, 1, 4), (4, 7, 11, 1, 4), (4, 8, 12, 1, 4), (4, 8, 12, 2, 2), (4, 8, 12, 2, 3), (5, 9, 13, 1, 3), (5, 10, 14, 1, 3), (5, 10, 14, 1, 4), (5, 11, 15, 1, 3), (5, 11, 15, 2, 1), (5, 11, 15, 2, 2), (5, 12, 16, 2, 2), (5, 12, 16, 2, 3), (6, 12, 16, 1, 2)]
gamma 1 remain 2 [(5, 9, 13, 1, 3), (6, 12, 16, 1, 2)]
gamma 2 remain 0 []
excluded 10 [(3, 3, 7, 1, 5), (3, 4, 8, 1, 5), (3, 5, 9, 1, 5), (3, 5, 9, 2, 3), (3, 5, 9, 2, 4), (3, 6, 10, 2, 4), (3, 6, 10, 2, 5), (4, 9, 13, 2, 3), (4, 9, 13, 2, 4), (4, 10, 14, 2, 4)]
remaining 14
```

### 7.2 Ohne den 238er-Filter

**hergeleitet.** `frei2.py` zählt alle ganzzahligen $(\rho,l,h,\delta,s)$ mit $h=l+4$, $\rho\le l\le12$, $3\rho+2\delta\le l+8$, $j=10-s-\rho\ge0$, $j\le2\delta$ und $\delta\le2j$, wie in der Schlupf-eins-Gegenlesung §7.2. Danach wendet es dieselben Tests wie der Bericht an: (PZ+) mit $\epsilon\le2-\gamma$, für $\gamma=0$ zusätzlich (RH-X). `grund.py` nennt für jedes zusätzliche Fünftupel die erste Filterbedingung aus Moonshot §5, an der es scheitert. Ausgabe, gekürzt um die Einzelliste:

```text
star bound only 1303
remaining without filter 42
Counter({'IN FILTER': 14, 'h<=min(3k,4k-10)': 14, 't: 2(l-rho)<=3t+k-p': 6, 'k=10-s outside 5..10': 5, 'delta=1,s>=2: l-rho<=2rho-4': 2, 'l<=3rho-max(delta,j)': 1})
```

**hergeleitet.** Folgerungen:
- Kein Fünftupel mit $\rho\le3$ und keines mit $\rho=4,l\ge9$ übersteht die neuen Tests. Die zehn ausgeschlossenen Fünftupel des Berichts fallen also unabhängig vom Filter.
- Die Aussage „genau 14 bleiben“ hängt dagegen vom Filter ab. 28 weitere Fünftupel bestehen die neuen Tests und scheitern erst an Bedingungen aus Moonshot §5.
- Bei $(6,10,14,0,4)$ besteht sogar der Zweig $\gamma=2$ den Zahlentest ($q=6$, $\epsilon=0$, $l-q=4$). Die Aussage „$\gamma=2$ fällt für jedes der 24“ ist richtig, gilt aber nur für die 24. Diesen Fall dürfte man ähnlich wie Schlupf eins §3.5 bei $l=10$ angreifen können. Das habe ich nicht ausgeführt, denn es liegt außerhalb des Auftrags.

Die Ergebniszeile des Berichts sollte die Abhängigkeit vom Filter nennen (Präzisierung 6).

### 7.3 Strukturtests an echten Zerlegungen

**hergeleitet.** `huelle.py` rechnet über $\mathbb F_p$, $p=2^{31}-1$, an zufälligen Schnitten. Es prüft:
- die Stabilisatorpartition von $T=AD^\vee$, (BLOCK) und die Gleichheit der Blöcke an einem zweiten Schnitt;
- (RP links) für alle Funktionale aus $T$;
- den Scheibenbau aus §3.4 samt $R_T|_Z\subseteq C_Z$ und $\epsilon\le d$;
- für die gebaute und drei zufällige Scheiben: $\dim N_v^+=\dim N_w^+=m-q-\epsilon$, $\dim Y_0^+=2(m-q-\epsilon)$, $N_v^+\subseteq N_v$, (RH) mit $n'=2$, $\dim G_z=l-q$, (VAR) und $\dim B_x\le2\rho-m+2\epsilon$;
- auf $X$: $E$, $\rho_X^+\le\rho+E$ und die strikte Fassung von (RH).

Alle Formeln sind für allgemeines $m$ geschrieben, also mit $m$ statt 10. Gerechnet habe ich an drei Zerlegungen:
- (a) `verfahren/4x2x4-r26-s001.json`, $m=4$, Länge 26;
- (b) die direkte Summe von (a) mit einer Kopie, die links mit einem zufälligen Element von $GL_4$ und in der Mitte mit einem zufälligen Element von $GL_2$ verdreht ist, $m=8$, Länge 52;
- (c) eine selbst gebaute Zerlegung von $\langle4,2,2\rangle$ der Länge 14, aus zwei Strassen-Blöcken mit je eigener mittlerer Verdrehung (`bau422.py`).

Ausgaben (a) und (b), Samen 1, gekürzt um die Blockliste und die Zeilen der einzelnen Scheiben. Die Samen 2 und 3 geben bei (a) wortgleich dieselbe Ausgabe:

```text
m 4 r 26 l 6 rho 4 dimHv 10 dimDv 9 Delta 1 gamma 1 d 0
dim St(T) on support 9  blocks 9  support 20
sum(dim A_I -1) 1 <= gamma 1 : True
left dims of blocks [1, 1, 1, 1, 1, 1, 1, 1, 2]  dim V_Iz == dim A_I: True
blocks equal at independent section: True
functionals of T in R_z: True   RP-left (phi in S_I (x) Y*): True
constructed slice: q 4  eps 0  eps<=d: True   R_T|Z in constant part C_Z: True  dim C_Z 8
full hull: E 0  rho+ 4  rho+<=rho+E: True   dim L+ 6  (n-1)m-l-E= 6  strict RH-X  dimL+ < 3 rho+ : True

m 8 r 52 l 12 rho 8 dimHv 20 dimDv 18 Delta 2 gamma 2 d 0
dim St(T) on support 18  blocks 18  support 40
sum(dim A_I -1) 2 <= gamma 2 : True
left dims of blocks [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2]  dim V_Iz == dim A_I: True
blocks equal at independent section: True
functionals of T in R_z: True   RP-left (phi in S_I (x) Y*): True
conditions: inK 0  meet 2
constructed slice: q 8  eps 0  eps<=d: True   R_T|Z in constant part C_Z: True  dim C_Z 16
full hull: E 0  rho+ 8  rho+<=rho+E: True   dim L+ 12  (n-1)m-l-E= 12  strict RH-X  dimL+ < 3 rho+ : True
```

**hergeleitet.** Alle Scheibenzeilen melden „all checks: True“. Bei der unverdrehten Summe (Modus `sum`) hat die gebaute Scheibe $q=6<m$, $\dim N_v=\dim N_v^+=2$ und $\dim Y_0^+=4$. Der Transport ist dort also nicht leer. Beispiel (b) hat $\Delta=\gamma=2$ und zwei Blöcke der linken Dimension zwei mit konstanter Ebene. Der Scheibenbau braucht dort zwei Treffbedingungen, genau den Fall, den Prüfpunkt 5 hervorhebt. Er gelingt, und $R_T|_Z$ liegt im konstanten Anteil. Beispiel (c) hat $\Delta=0$, und alle Tests gelten.

**offen.** In allen drei Beispielen ist $R_z$ konstant ($E=0$, und jede Scheibe hat $\epsilon=0$). Die Hüllenaussagen bei $\epsilon>0$ testet die Rechnung daher nicht. Ein Beispiel mit nichtkonstantem $R_z$ hatte ich nicht zur Hand. Diese Teile stützen sich allein auf §§2–3 oben. Ränge an Zufallsstellen über $\mathbb F_p$ sind untere Schranken der generischen Ränge. Die Rechnung ersetzt keinen Beweis.

## 8. Übernommene Eingänge, nicht erneut geprüft

**übernommen (Quellen wie im Bericht).**
- Die Normalform mit (B4) und (SN), der Ausschluss von Nulltermen relativ zur unteren Schranke 62.
- (KW), (DS), (SB) und der stabile Teil von (ZS), gelesen in der DS-Gegenlesung.
- (KON), (FR-V), (ROOT-V), (SV), (STR), (VAR), (PZ) und die Dualklassifikation bei $\Delta=1$, gelesen in der Schlupf-eins-Gegenlesung.
- (RP), gelesen in der rho7-Gegenlesung.
- Der lineare Kneser-Satz, Mirandola–Zémor Theorem 3.3. Die Aussage habe ich an der Quelle nachgelesen (§4.1). Den Beweis habe ich gelesen, aber nicht formal nachgeprüft.
- Der 238er-Filter aus Moonshot §5 einschließlich $D_0=0$. Er ist nicht gegengelesen, und die Restliste hängt von ihm ab (§7.2).

## 9. Präzisierungen (keine Reparatur nötig)

**hergeleitet.**
1. §3.2: Der Satz „Für konstante Argumente ist diese Identität polynomial, daher gilt sie auch im Hüllenquotienten“ sollte ausgeschrieben werden. Der Vektor $x\otimes E_y^+w-w\otimes E_y^+x$ ist konstant und liegt in $\mathcal L_Z(z)$. Jede Zeile verschwindet auf ihm also identisch in $z$, und er liegt in $\mathcal L_Z^+$.
2. §3.3: Zu $\dim\operatorname{St}(T_I)=1$ gehört der Einzeiler $x'T=xT_I\subseteq T_I\subseteq T$, also $x'\in\operatorname{St}(T)$ und $x'\in F\pi_I$. Dabei wird $T_I\subseteq T$ aus $\pi_I\in\operatorname{St}(T)$ benutzt.
3. §3.4: Für jeden Block gilt $S_I\ne0$, nach (RP links) und $T_I\ne0$. Im nichtkonstanten Zweierfall ist also $\dim S_I=1$, und der Satz „Auch wenn $S_I=0$ ist …“ beschreibt einen leeren Fall.
4. §3.1: Die Generizitätsbedingungen an $v$ sollten aufgezählt werden: $C_t(v)\ne0$ für aktive $t$, das Vermeiden der Hyperebenen $L_{12}^\perp$, und in §3.2 zusätzlich $a_t(v)\ne0$ für alle Zeilen mit $a_t|_Z\not\equiv0$.
5. §3.3, Quelle: Für $F=k(z)$ genügt der Teil des Beweises für unendliche Körper. Er ist im Paper selbst enthalten (Lemma 2.7, Remark 2.8, Remark 3.5, Lemma 3.6). In Lemma 3.6 braucht der Induktionsschritt, dass $T(e)$ eine Basis invertierbarer Elemente hat. Das sagt das Paper nicht ausdrücklich, es gilt aber über unendlichem Körper wegen des vollen Trägers.
6. §0 und §4: Die Restliste von 14 Fünftupeln und die Aussage „$\gamma=2$ fällt für jedes der 24“ gelten relativ zum 238er-Filter. Ohne Filter bleiben 42 Fünftupel (§7.2). Das sollte in der Ergebniszeile stehen, zusammen mit dem Hinweis, dass der Filter noch nicht gegengelesen ist. Die zehn ausgeschlossenen Fünftupel fallen auch ohne Filter.
7. §2: Ein konstantes $R_z$ ist bei $\upsilon=2$ allein aus $3\rho+2\delta\le l+8$ und $l\le12$ ausgeschlossen, unabhängig vom Filter (§1 oben).
8. §3.6: Die Rechnung im Bericht ist mit $E=4$ als ungünstigstem Fall richtig. Der Satz „für dieses Profil genügte sogar die nichtstrikte Wurzelschranke“ stimmt für $l=3$: Dort gilt $27-E\ge3(3+E)$ für jedes $E\le4$.

**offen.** Nicht Gegenstand dieser Lesung waren:
- die 14 Restprofile und die strukturellen Hinweise für sie in §3.7, außer den hergeleiteten Gleichheitsfällen;
- die Vollständigkeit des 238er-Filters;
- die Eingänge in §8.

Eine Aussage über $R_K(\langle4,2,10\rangle)\ge63$ folgt aus dieser Lesung nicht.

## Anhang: Skripte

Aufrufe:
- `python3 frei2.py` und `python3 grund.py`, beide im selben Verzeichnis;
- `python3 bau422.py 5 s422.json`;
- `python3 huelle.py <json> <Samen> <single|sum|sum-twist>`.

`frei2.py`:

```python
# Slack-two tuples from the star bound only (no 238-filter), then the new conditions
P=[]
for rho in range(0,11):
 for s in range(0,11):
  j=10-s-rho
  if j<0: continue
  for delta in range(0,2*j+1):
   if j>2*delta: continue
   for l in range(rho,13):
    if 3*rho+2*delta<=l+8: P.append((rho,l,l+4,delta,s))
print('star bound only',len(P))
def ok(p,g):
  rho,l,h,delta,s=p
  if not any(q+e>=5 and 0<=l-q<=4*rho-20+4*e for e in range(3-g) for q in range(rho+1)): return False
  if g==0 and not any(30-l-E<3*(rho+E) for E in range(5)): return False
  return True
R=sorted({p for p in P for g in range(3) if ok(p,g)})
print('remaining without filter',len(R))
for p in R: print(p,[g for g in range(3) if ok(p,g)])
```

`grund.py`:

```python
# For the slack-two tuples that pass the new conditions without the 238-filter but are not in the filter:
# which filter condition (Moonshot 4210 section 5) removes them?
exec(open('frei2.py').read().split("print('star bound only'")[0])
def ok(p,g):
  rho,l,h,delta,s=p
  if not any(q+e>=5 and 0<=l-q<=4*rho-20+4*e for e in range(3-g) for q in range(rho+1)): return False
  if g==0 and not any(30-l-E<3*(rho+E) for E in range(5)): return False
  return True
R=sorted({p for p in P for g in range(3) if ok(p,g)})
def why(p):
  rho,l,h,delta,s=p; k=10-s; j=k-rho; pp=5 if s>=2 else 3 if s==1 else 0
  if not(5<=k<=10): return 'k=10-s outside 5..10'
  if not (delta<=2*j and j<=2*delta): return 'delta/j'
  if l>min(12,3*rho-max(delta,j)): return 'l<=3rho-max(delta,j)'
  q0=l-rho
  if delta==1 and s>=2 and q0>2*rho-4: return 'delta=1,s>=2: l-rho<=2rho-4'
  if not (2*rho+delta<=h<=min(l+6,3*k,4*k-10)): return 'h<=min(3k,4k-10)'
  ts=[t for t in range(rho-max(0,j-delta)+1) if q0<=2*t and h>=2*rho+delta+t]
  if not ts: return 't: l-rho<=2t, h>=2rho+delta+t'
  ts2=[t for t in ts if 2*q0<=3*t+k-pp]
  if not ts2: return 't: 2(l-rho)<=3t+k-p'
  ts3=[t for t in ts2 if pp<=3*(k-t) and (delta!=1 or t<=rho-1)]
  if not ts3: return 't: p<=3(k-t) / delta=1:t<=rho-1'
  return 'IN FILTER'
from collections import Counter
W=[(p,why(p)) for p in R]
print(Counter(w for _,w in W))
for p,w in W:
  if w!='IN FILTER': print(p,w)
```

`bau422.py`:

```python
# <4,2,2> of length 14 = 6*2+2 from two Strassen blocks (rows 0,1 and rows 2,3),
# each with its own random middle GL2 twist; then a random GL4 on X. Output: json, entries mod p as strings.
import json, random, sys
p=2**31-1; random.seed(int(sys.argv[1])); rnd=lambda: random.randrange(1,p); inv=lambda a: pow(a,p-2,p)
# Strassen: (u 2x2 over A_ik, v 2x2 over B_kj, w 2x2 over C_ij)
def M(d): 
    m=[[0,0],[0,0]]
    for (i,j),c in d.items(): m[i][j]=c
    return m
S=[ (M({(0,0):1,(1,1):1}), M({(0,0):1,(1,1):1}), M({(0,0):1,(1,1):1})),
    (M({(1,0):1,(1,1):1}), M({(0,0):1}),          M({(1,0):1,(1,1):-1})),
    (M({(0,0):1}),          M({(0,1):1,(1,1):-1}), M({(0,1):1,(1,1):1})),
    (M({(1,1):1}),          M({(1,0):1,(0,0):-1}), M({(0,0):1,(1,0):1})),
    (M({(0,0):1,(0,1):1}), M({(1,1):1}),          M({(0,0):-1,(0,1):1})),
    (M({(1,0):1,(0,0):-1}), M({(0,0):1,(0,1):1}), M({(1,1):1})),
    (M({(0,1):1,(1,1):-1}), M({(1,0):1,(1,1):1}), M({(0,0):1})) ]
def det2(h): return (h[0][0]*h[1][1]-h[0][1]*h[1][0])%p
def inv2(h):
    d=inv(det2(h)); return [[h[1][1]*d%p,(-h[0][1])*d%p],[(-h[1][0])*d%p,h[0][0]*d%p]]
prods=[]
for blk in (0,1):
    h=[[rnd(),rnd()],[rnd(),rnd()]]; hi=inv2(h)
    for u,v,w in S:
        U=[[0,0] for _ in range(4)]; W=[[0,0] for _ in range(4)]
        for i in range(2):
            for c in range(2): U[2*blk+i][c]=sum(u[i][a]*h[a][c] for a in range(2))%p
            for j in range(2): W[2*blk+i][j]=w[i][j]%p
        V=[[sum(hi[c][a]*v[a][j] for a in range(2))%p for j in range(2)] for c in range(2)]
        prods.append((U,V,W))
# GL4 on X
while True:
    g=[[rnd() for _ in range(4)] for _ in range(4)]
    aug=[g[i]+[1 if k==i else 0 for k in range(4)] for i in range(4)]
    # invert mod p
    ok=True
    for c in range(4):
        pr=next((i for i in range(c,4) if aug[i][c]),None)
        if pr is None: ok=False; break
        aug[c],aug[pr]=aug[pr],aug[c]; iv=inv(aug[c][c]); aug[c]=[x*iv%p for x in aug[c]]
        for i in range(4):
            if i!=c and aug[i][c]:
                f=aug[i][c]; aug[i]=[(x-f*y)%p for x,y in zip(aug[i],aug[c])]
    if ok: gi=[row[4:] for row in aug]; break
out=[]
for U,V,W in prods:
    U2=[[sum(g[i][k]*U[i][c] for i in range(4))%p for c in range(2)] for k in range(4)]
    W2=[[sum(gi[i][ii]*W[ii][j] for ii in range(4))%p for j in range(2)] for i in range(4)]
    out.append(dict(u=[[str(x) for x in r] for r in U2],v=[[str(x) for x in r] for r in V],w=[[str(x) for x in r] for r in W2]))
json.dump(dict(n=4,k=2,m=2,rank=14,products=out),open(sys.argv[2],'w'))
```

`huelle.py`:

```python
# Control computation for the slack-two report (4210): BLOCK, RP-left, static restriction,
# slice construction (ENV), hull root bound (RH), (PZ+-a), (RH-X) ingredients,
# on decompositions of <4,2,m> built from verfahren/4x2x4-r26-s001.json.
# Generic slices z mod p; ranks at random points are lower bounds of generic ranks.
import json, sys, random
p=2**31-1
seed=int(sys.argv[2]) if len(sys.argv)>2 else 1
mode=sys.argv[3] if len(sys.argv)>3 else 'single'
random.seed(seed)
rnd=lambda: random.randrange(1,p)
inv=lambda a: pow(a,p-2,p)
def fr(s):
    s=str(s)
    if s.lstrip("-").isdigit(): return int(s)%p
    if '/' in s: a,b=s.split('/'); return int(a)*inv(int(b))%p
    return int(s)%p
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
    if not vecs: return []
    return rref(vecs,len(vecs[0]))[0]
def nullspace(Mrows,ncol):
    if not Mrows: return [[1 if k==i else 0 for k in range(ncol)] for i in range(ncol)]
    rows,piv=rref(Mrows,ncol); free=[c for c in range(ncol) if c not in piv]; ker=[]
    for fc in free:
        v=[0]*ncol; v[fc]=1
        for i,pc in enumerate(piv): v[pc]=(-rows[i][fc])%p
        ker.append(v)
    return ker
def inside(vs,S): return rank(S+vs)==rank(S) if vs else True
def intersect(S1,S2,N):
    if not S1 or not S2: return []
    rel=nullspace([[S1[i][k] for i in range(len(S1))]+[S2[i][k] for i in range(len(S2))] for k in range(N)],len(S1)+len(S2))
    return basis([[sum(v[i]*S1[i][k] for i in range(len(S1)))%p for k in range(N)] for v in rel])
mul=lambda x,y:[a*b%p for a,b in zip(x,y)]
E=lambda N,i:[1 if k==i else 0 for k in range(N)]
# ---------- load and build ----------
d=json.load(open(sys.argv[1])); n,m0,r0=d['n'],d['m'],d['rank']
U0=[[[fr(c) for c in row] for row in P['u']] for P in d['products']]
V0=[[[fr(c) for c in row] for row in P['v']] for P in d['products']]
W0=[[[fr(c) for c in row] for row in P['w']] for P in d['products']]
def brent_ok(U,V,W,m,r):
    # W[t] is n x m (output x_i (x) y_j); check (B4) at a random z
    z=rnd()
    for i in range(n):
        for j in range(m):
            out=[[0]*m for _ in range(n)]; out2=[[0]*m for _ in range(n)]
            for t in range(r):
                ad=U[t][i][1]; a=(U[t][i][0]+z*U[t][i][1])%p
                b=(-z*V[t][0][j]+V[t][1][j])%p
                c1=ad*b%p; c0=a*b%p
                if c1 or c0:
                    for ii in range(n):
                        for jj in range(m):
                            out[ii][jj]=(out[ii][jj]+c1*W[t][ii][jj])%p
                            out2[ii][jj]=(out2[ii][jj]+c0*W[t][ii][jj])%p
            if any(out[ii][jj]!=(1 if (ii,jj)==(i,j) else 0) for ii in range(n) for jj in range(m)): return False
            if any(out2[ii][jj] for ii in range(n) for jj in range(m)): return False
    return True
Wn=W0
if not brent_ok(U0,V0,Wn,m0,r0):
    Wn=[[[W0[t][j][i] for j in range(m0)] for i in range(n)] for t in range(r0)]
    assert brent_ok(U0,V0,Wn,m0,r0)
def matinv(g):
    N=len(g); aug=[list(g[i])+E(N,i) for i in range(N)]; rows,piv=rref(aug,2*N); assert piv==list(range(N))
    return [row[N:] for row in rows]
def twist(U,V,W,r,m):
    # left GL4 twist g and middle GL2 twist h; output compensated
    g=[[rnd() for _ in range(n)] for _ in range(n)]; gi=matinv(g)
    h=[[rnd() for _ in range(2)] for _ in range(2)]; hi=matinv(h)
    U2=[[[sum(g[i][k]*sum(U[t][i][a]*h[a][c] for a in range(2)) for i in range(n))%p for c in range(2)] for k in range(n)] for t in range(r)]
    V2=[[[sum(hi[c][a]*V[t][a][j] for a in range(2))%p for j in range(m)] for c in range(2)] for t in range(r)]
    W2=[[[sum(gi[i][ii]*W[t][ii][j] for ii in range(n))%p for j in range(m)] for i in range(n)] for t in range(r)]
    return U2,V2,W2
if mode=='single':
    U,V,W,m,r=U0,V0,Wn,m0,r0
else:
    U1,V1,W1=U0,V0,Wn
    U2,V2,W2=twist(U0,V0,Wn,r0,m0) if mode=='sum-twist' else (U0,V0,Wn)
    m=2*m0; r=2*r0
    U=U1+U2
    V=[[row+[0]*m0 for row in V1[t]] for t in range(r0)]+[[[0]*m0+row for row in V2[t]] for t in range(r0)]
    W=[[row+[0]*m0 for row in W1[t]] for t in range(r0)]+[[[0]*m0+row for row in W2[t]] for t in range(r0)]
assert brent_ok(U,V,W,m,r)
N=n*m
A_=[[U[t][i][0] for i in range(n)] for t in range(r)]; C_=[[U[t][i][1] for i in range(n)] for t in range(r)]
B_=[[V[t][1][j] for j in range(m)] for t in range(r)]; J_=[[(-V[t][0][j])%p for j in range(m)] for t in range(r)]
def a_of(z,x): return [sum(x[i]*(A_[t][i]+z*C_[t][i]) for i in range(n))%p for t in range(r)]
def adot(x): return [sum(x[i]*C_[t][i] for i in range(n))%p for t in range(r)]
def b_of(z,y): return [sum(y[j]*(B_[t][j]+z*J_[t][j]) for j in range(m))%p for t in range(r)]
def row(z,t,Zb=None):
    a=[(A_[t][i]+z*C_[t][i])%p for i in range(n)]; b=[(B_[t][j]+z*J_[t][j])%p for j in range(m)]
    if Zb is not None: a=[sum(a[i]*zz[i] for i in range(n))%p for zz in Zb]
    return [ai*bj%p for ai in a for bj in b]
def coeffrows(t,Zb=None):
    A=A_[t]; C=C_[t]
    if Zb is not None: A=[sum(A[i]*zz[i] for i in range(n))%p for zz in Zb]; C=[sum(C[i]*zz[i] for i in range(n))%p for zz in Zb]
    B=B_[t]; J=J_[t]
    t0=[x*y%p for x in A for y in B]; t2=[x*y%p for x in C for y in J]
    t1=[(x*y+u*w)%p for x,y,u,w in zip([x for x in A for _ in B],[y for _ in A for y in J],[x for x in C for _ in B],[y for _ in C for y in B])]
    return [t0,t1,t2]
def Wvec(c):  # W applied to coordinate vector c in F^r -> vector in X(x)Y
    out=[0]*N
    for t in range(r):
        if c[t]:
            for i in range(n):
                for j in range(m): out[i*m+j]=(out[i*m+j]+c[t]*W[t][i][j])%p
    return out
z0=rnd()
x0=[rnd() for _ in range(n)]; xs=[x0]+[[rnd() for _ in range(n)] for _ in range(n-1)]
u=a_of(z0,x0); assert all(u); ui=[inv(v) for v in u]
q=lambda x: mul(a_of(z0,x),ui); c=lambda x: mul(adot(x),ui)
Rz=basis([row(z0,t) for t in range(r)]); l=len(Rz)-m
def Mcols(z,x): return [[a_of(z,x)[t]*b_of(z,E(m,j))[t]%p for t in range(r)] for j in range(m)]
rho=max(rank(Mcols(z0,[rnd() for _ in range(n)])+Mcols(z0,[rnd() for _ in range(n)]))-m for _ in range(3))
Whrows=[[Wvec(mul(E(r,t),u))[k] for t in range(r)] for k in range(N)]
K=nullspace(Whrows,r)
qs=[q(x) for x in xs]
AK=basis([mul(a,v) for a in qs for v in K]); Dv=nullspace(AK,r)
# H^vee = { phi W-hat : phi in R_z }
def hv_of(phi): return [sum(phi[k]*Whrows[k][t] for k in range(N))%p for t in range(r)]
Hv=basis([hv_of(rw) for rw in Rz])
T=basis([mul(a,v) for a in qs for v in Dv])
Delta=len(Hv)-len(Dv); gamma=len(T)-len(Dv); dd=Delta-gamma
print('m',m,'r',r,'l',l,'rho',rho,'dimHv',len(Hv),'dimDv',len(Dv),'Delta',Delta,'gamma',gamma,'d',dd)
assert inside(T,Hv)
# ---------- stabilizer partition of T ----------
supp=[t for t in range(r) if any(v[t] for v in T)]
# x with x*T_i in T for all basis T_i: linear in x; use complement of T
Tperp=nullspace(T,r)  # functionals annihilating T
eqs=[[ (f[t]*Ti[t])%p for t in range(r)] for Ti in T for f in Tperp]
St=nullspace(eqs,r) if eqs else [E(r,t) for t in range(r)]
St=[[v[t] if t in supp else 0 for t in range(r)] for v in St]; St=basis([v for v in St if any(v)])
cls={}
for t in supp: cls.setdefault(tuple(v[t] for v in St),[]).append(t)
blocks=list(cls.values())
print('dim St(T) on support',len(St),' blocks',len(blocks),' support',len(supp))
def Vz(z,I): return basis([[ (A_[t][i]+z*C_[t][i])%p for i in range(n)] for t in I])
def constpart(I):
    S=Vz(rnd(),I)
    for _ in range(6): S=intersect(S,Vz(rnd(),I),n)
    return S
cost=0; binfo=[]
for I in blocks:
    AI=rank([[a[t] for t in I] for a in qs]); cost+=AI-1
    TI=basis([[v[t] if t in I else 0 for t in range(r)] for v in T])
    SI=constpart(I)
    binfo.append((I,AI,TI,SI))
print('sum(dim A_I -1)',cost,'<= gamma',gamma,':',cost<=gamma)
print('left dims of blocks',sorted(b[1] for b in binfo),' dim V_Iz == dim A_I:',all(len(Vz(z0,b[0]))==b[1] for b in binfo))
# block invariance: recompute partition at another section
def partition_at(z):
    u2=a_of(z,x0); ui2=[inv(v) for v in u2]; q2=lambda x: mul(a_of(z,x),ui2)
    Wh2=[[Wvec(mul(E(r,t),u2))[k] for t in range(r)] for k in range(N)]
    K2=nullspace(Wh2,r); qs2=[q2(x) for x in xs]
    D2=nullspace(basis([mul(a,v) for a in qs2 for v in K2]),r); T2=basis([mul(a,v) for a in qs2 for v in D2])
    s2=[t for t in range(r) if any(v[t] for v in T2)]
    Tp2=nullspace(T2,r); St2=nullspace([[ (f[t]*Ti[t])%p for t in range(r)] for Ti in T2 for f in Tp2],r)
    St2=basis([v for v in [[v[t] if t in s2 else 0 for t in range(r)] for v in St2] if any(v)])
    c2={}
    for t in s2: c2.setdefault(tuple(v[t] for v in St2),[]).append(t)
    return sorted(sorted(I) for I in c2.values())
print('blocks equal at independent section:',partition_at(rnd())==sorted(sorted(I) for I in blocks))
# ---------- functionals of T_I and RP-left ----------
def phi_of(h,z=z0,uu=None):
    # phi(x (x) y) = <h, c_x b(y)>, c_x = adot(x)/u
    uu=uu or u
    return [sum(h[t]*adot(E(n,i))[t]*inv(uu[t])%p*b_of(z,E(m,j))[t] for t in range(r))%p for i in range(n) for j in range(m)]
ok_in_R=True; ok_RP=True
for I,AI,TI,SI in binfo:
    Sperp=nullspace(SI,n) if SI else [E(n,i) for i in range(n)]
    for h in TI:
        ph=phi_of(h)
        if not inside([ph],Rz): ok_in_R=False
        for x in Sperp:
            if any(sum(x[i]*ph[i*m+j] for i in range(n))%p for j in range(m)): ok_RP=False
print('functionals of T in R_z:',ok_in_R,'  RP-left (phi in S_I (x) Y*):',ok_RP)
print('blocks (dimA_I, dim S_I, dim T_I):',sorted((b[1],len(b[3]),len(b[2])) for b in binfo))
# ---------- slice construction (section 3.4) ----------
RT=[phi_of(h) for h in T]
# complementary original rows
gens=[]; cur=basis(RT)
for t in range(r):
    if len(gens)==dd: break
    rw=row(z0,t)
    if rank(cur+[rw])>len(cur): gens.append(t); cur=basis(cur+[rw])
assert len(gens)==dd and len(cur)==len(Rz)
inK=[]; meet=[]   # inK: forms (Z must lie in their kernel); meet: subspaces Q of X (Z must meet Q)
for I,AI,TI,SI in binfo:
    VI=Vz(z0,I); const=(len(SI)==AI)
    if AI==1: continue
    if AI==2:
        if const: meet.append(nullspace(SI,n))
        else: inK+=SI
    if AI==3:
        if const: meet.append(nullspace(SI,n))   # a line: Z must contain it
        else: inK+=SI
for t in gens:
    P=basis([A_[t],C_[t]])
    if len(P)==2: meet.append(nullspace(P,n))
Kspace=nullspace(inK,n) if inK else [E(n,i) for i in range(n)]
Zb=[]
for Q in meet:
    cand=intersect(Q,Kspace,n); assert cand
    v=[sum(rnd()*w[k] for w in cand)%p for k in range(n)] if len(cand)>1 else cand[0]
    if rank(Zb+[v])>len(Zb): Zb.append(v)
while len(Zb)<2:
    v=[sum(rnd()*w[k] for w in Kspace)%p for k in range(n)]
    if rank(Zb+[v])>len(Zb): Zb.append(v)
assert len(Zb)==2
print('conditions: inK',len(inK),' meet',len(meet))
def slice_data(Zb,label):
    RZ=basis([row(z0,t,Zb) for t in range(r)]); qq=len(RZ)-m
    RZp=basis([cr for t in range(r) for cr in coeffrows(t,Zb)]); eps=len(RZp)-len(RZ)
    LZ=[nullspace(basis([row(zz,t,Zb) for t in range(r)]),2*m) for zz in [rnd() for _ in range(6)]]
    CZ=nullspace([v for L in LZ for v in L],2*m)
    return RZ,qq,RZp,eps,CZ
RZ,qq,RZp,eps,CZ=slice_data(Zb,'constructed')
RTZ=[[sum(zz[i]*ph[i*m+j] for i in range(n))%p for zz in Zb for j in range(m)] for ph in RT]
print('constructed slice: q',qq,' eps',eps,' eps<=d:',eps<=dd,'  R_T|Z in constant part C_Z:',inside([v for v in RTZ if any(v)],CZ), ' dim C_Z',len(CZ))
# ---------- hull lemmas on slices ----------
def hull_checks(Zb,label):
    RZ,qq,RZp,eps,CZ=slice_data(Zb,label)
    Lp=nullspace(RZp,2*m)  # hull syzygy in Z(x)Y, index a*m+j
    def Nplus(v,w,Lsp):
        # {y : exists y': w(x)y - v(x)y' in Lsp}; v,w coordinates in basis of Z (2-vectors)
        # unknowns (y,y') in F^{2m}; tensor w(x)y - v(x)y' has entry (a,j) = w_a y_j - v_a y'_j
        Rsp=nullspace(Lsp,2*m) # forms annihilating Lsp
        eqs=[[sum(f[a*m+j]*w[a] for a in range(2))%p for j in range(m)]+[(-sum(f[a*m+j]*v[a] for a in range(2)))%p for j in range(m)] for f in Rsp]
        sol=nullspace(eqs,2*m)
        return basis([s[:m] for s in sol if any(s[:m])])
    L_true=nullspace(RZ,2*m)
    v=[1,rnd()]; w=[rnd(),1]
    Npv=Nplus(v,w,Lp); Npw=Nplus(w,v,Lp); Nv=Nplus(v,w,L_true)
    Y0=basis(Npv+Npw)
    # rho on X; G_z = R_z cap (Z^perp (x) Y*); B_x for random x; VAR check
    Zperp=nullspace(Zb,n)
    # G_z: elements of R_z vanishing on Z(x)Y
    resZ=[[sum(zz[i]*v_[i*m+j] for i in range(n))%p for zz in Zb for j in range(m)] for v_ in Rz]
    rel=nullspace([[resZ[k][s] for k in range(len(Rz))] for s in range(2*m)],len(Rz))
    G=basis([[sum(cf[k]*Rz[k][s] for k in range(len(Rz)))%p for s in range(N)] for cf in rel])
    x=[rnd() for _ in range(n)]
    Bx=basis([[sum(x[i]*gv[i*m+j] for i in range(n))%p for j in range(m)] for gv in G]) if G else []
    vX=[sum(v[a]*Zb[a][i] for a in range(2))%p for i in range(n)]
    BxNv=rank([[sum(b[j]*y[j] for j in range(m))%p for y in Nv] for b in Bx]) if Bx and Nv else 0
    res=dict(q=qq,eps=eps,dimNv=len(Nv),dimNvplus=len(Npv),dimNwplus=len(Npw),dimY0plus=len(Y0),g=len(G),dimBx=len(Bx),BxNv=BxNv)
    chk=dict(Nplus=(len(Npv)==m-qq-eps==len(Npw)), Y0=(len(Y0)==2*(m-qq-eps)), Nplus_in_Nv=inside(Npv,Nv) if Npv else True,
             RH=(2*(m-qq-eps)<=m), g_eq=(len(G)==l-qq), VAR=(BxNv<=rho-qq), Bx=(len(Bx)<=2*rho-m+2*eps),
             PZplus=(l-qq<=4*rho-2*m+4*eps), qle=(qq<=rho))
    print(label,res,'all checks:',all(chk.values()), '' if all(chk.values()) else chk)
hull_checks(Zb,'constructed')
for k in range(3): hull_checks([[rnd() for _ in range(n)] for _ in range(2)],'random%d'%k)
# ---------- full hull on X: E, rho^+, strict root bound ----------
RXp=basis([cr for t in range(r) for cr in coeffrows(t)]); Ehull=len(RXp)-len(Rz)
def rk_on(Rsp,vecsX):
    # rank of restriction of Rsp to span(vecsX) (x) Y
    res=[[sum(xx[i]*f[i*m+j] for i in range(n))%p for xx in vecsX for j in range(m)] for f in Rsp]
    return rank(res)
rhop=max(rk_on(RXp,[[rnd() for _ in range(n)],[rnd() for _ in range(n)]])-m for _ in range(3))
Lplus=N-len(RXp)
print('full hull: E',Ehull,' rho+',rhop,' rho+<=rho+E:',rhop<=rho+Ehull,'  dim L+',Lplus,' (n-1)m-l-E=',3*m-l-Ehull,
      ' strict RH-X  dimL+ < 3 rho+ :',(Lplus<3*rhop) if Lplus>0 else 'L+=0')
```
