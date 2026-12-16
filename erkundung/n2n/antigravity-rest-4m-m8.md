Außerhalb der Stufen, ungeprüft, kein Status.

# Restangriff ⟨4,2,8⟩, Länge 50 (Antigravity)

## 0. Ergebnisübersicht und Lesestand

**übernommen (GitHub / Repo).** Auftrag: `erkundung/n2n/auftrag-antigravity-rest-4m-m8.md` auf Zweig `main`. Lesestand ist Commit `e192ac0b35e46ba40f0c1bec4d1156c2e60d06d9` (Merge pull request #1320, „Auftraege Restangriffe 4m fuer m = 8 und m = 9“; die Auftragsdatei wurde in `782bc8d` angelegt). Das ist der erste Commit auf `main` (erste Elternlinie), der die Auftragsdatei enthält.

**übernommen (Eingänge).** Gelesen wurden `CLAUDE.md`, `versuche/` (u. a. `README.md`, `V-C4-a9-koeffizientenspann.md`, `V-R9-relativer-rangverlust.md`), die Gegenlesung `erkundung/n2n/opus-gegenlesung-4m-m8.md` sowie die Berichte `chatgpt-4m-paket-a8-1.md`, `chatgpt-4m-paket-a8-2.md`, `chatgpt-4m-paket-a9-1.md` und `chatgpt-4m-paket-a9-2.md`. Die dort übernommenen bzw. in `opus-gegenlesung-4m-m8.md` nachgerechneten Werkzeuge (Normalform über $F = k(z)$ mit $k = \bar k$, B4, SN, SB, CS, PZ8, DC, FR8, VAR, VZ, TR8, EXT, RP, HH, QZ, Q10, WEDGE, CDIM, Teilkernfilter) werden als Eingang übernommen. Alle neu verwendeten Hilfssätze (Spezialisierungslemma `SPEC-t`, Transportlemma für $m=8$ samt `Q20-hull`, quadratischer Kommutationsschluss `Q-Komm-2`) werden unten vollständig und charakteristikfrei (einschließlich Charakteristik 2) hergeleitet.

**hergeleitet (Hauptergebnis, relativ zu den genannten Eingängen).** Von den neun offenen Zuständen bei $\langle 4,2,8\rangle$, Länge 50, werden **zwei vollständig ausgeschlossen** (Nr. 3 und Nr. 4) und **sechs weitere substanziell eingeschränkt** (insbesondere fällt in Nr. 5, 6 und 7 der gesamte nichtstabile Zweig $\gamma = 1$, in Nr. 5, 6, 7, 8 und 9 fällt jeweils der komplette Zweig $q = 6$, und in Nr. 7 fällt auch $q = 4$):

- **Nr. 3** $(5,7,12,1,1)$, $\Delta = 1$: **ausgeschlossen** über jedem Körper (über `SPEC-t` für $t = 1$).
- **Nr. 4** $(5,5,10,0,3)$, $\Delta = 1$: **ausgeschlossen** über jedem Körper (über Ankertransport $v \to x_0$ und `Q20-hull`, $20 > 15$).
- **Nr. 1** $(7,9,15,0,1)$, $\Delta = 0$: **offen, stark eingeschränkt** ($X^* \otimes \beta_0 \subseteq R_0$ erzwungen, kommutierende Sterne $[A_2, A_3] = 0$ auf $H_0/D$, scharfe 12-dimensionale Quadrikausfüllung auf $Z_w \otimes H_0$).
- **Nr. 2** $(7,10,16,0,1)$, $\Delta = 0$: **offen** (unverändert; $t = 2$, $H_Z^\perp$ annulliert $E(Z \otimes D)$).
- **Nr. 5** $(6,8,13,0,2)$, $\Delta = 1$: **offen, stark eingeschränkt** ($q = 6$ und gesamter Zweig $\gamma = 1$ ausgeschlossen; nur $\gamma = 0$, $q \in \{4,5\}$ mit bewegtem $D(v)$ und $\dim D^c(v) = 3$).
- **Nr. 6** $(6,9,14,0,2)$, $\Delta = 1$: **offen, stark eingeschränkt** ($q = 6$ und gesamter Zweig $\gamma = 1$ ausgeschlossen; nur $\gamma = 0$, $q \in \{4,5\}$ mit bewegtem $D(v)$ und $\dim D^c(v) = 3$).
- **Nr. 7** $(6,10,15,0,2)$, $\Delta = 1$: **offen, stark eingeschränkt** ($q = 4$, $q = 6$ und gesamter Zweig $\gamma = 1$ ausgeschlossen; nur der Splitter $\gamma = 0$, $q = 5$, $G^c = S \otimes J_0$, $b_* = 3$, $e = 2$ mit bewegtem $D(v)$).
- **Nr. 8** $(6,10,15,1,0)$, $\Delta = 1$: **offen, eingeschränkt** ($q = 6$ in allen $\gamma$- und $\dim S$-Zweigen ausgeschlossen; nur $q \in \{4,5\}$).
- **Nr. 9** $(6,10,15,1,1)$, $\Delta = 1$: **offen, eingeschränkt** ($q = 6$ in allen $\gamma$- und $\dim S$-Zweigen ausgeschlossen; nur $q \in \{4,5\}$).

**offen.** Es bleiben **sieben Zustände offen** (Nr. 1, 2, 5, 6, 7, 8, 9). Daraus folgt noch nicht $R_K(\langle 4,2,8\rangle) \ge 51$. Alle neuen Herleitungen dieses Berichts sind Prosa ohne unabhängige Gegenlesung und ohne Lean-Formalisierung.

---

## 1. Gemeinsame neue Hilfslemmata (vollständig, auch für Charakteristik 2)

**übernommen (Grunddaten).** Wir arbeiten nach Erweiterung des Grundkörpers zum algebraischen Abschluss $k$ über $F = k(z)$ mit $X = F^4$, $Y = F^8$, nulltermfreien Originalpencils $a_t(z) = A_t + z C_t$, $b_t(z) = B_t + z J_t$ ($t = 1,\dots,50$) und konstanter Ausgabe $W : F^{50} \to X \otimes Y$, welche die vier Brent-Identitäten
$$W(ab)=0,\qquad W(\dot a b)=I,\qquad W(a\dot b)=-I,\qquad W(\dot a\dot b)=0\tag{B4}$$
erfüllen. Es gelten $M_z(x\otimes y) = a(x)b(y)$, $\mathcal L_z = \ker M_z$, $R_z = \mathcal L_z^\perp \subseteq X^* \otimes Y^*$, $\bar P = (X\otimes Y)/\mathcal L_z$, $p_z : X\otimes Y \to \bar P$ mit SN ($p_z(x,y) \ne 0$ für $x,y \ne 0$, auch nach Körpererweiterung). $\dim R_z = 8 + l$. Mit $R^+$ bezeichnen wir den kleinsten konstanten (über $k$ definierten) Unterraum von $X^* \otimes Y^*$, der $R_z$ enthält, und $e = \dim R^+ - \dim R_z$.

### Lemma 1 (`SPEC-t`): Spezialisierung des generischen Teilkern-Trägers

**hergeleitet.** Sei $(\rho, l, h, \delta, s)$ das Profil einer Zerlegung mit Produktdualraum $R_z$ ($\dim R_z = 8 + l$). Für eine generische Basis $x_0, x_1, x_2, x_3$ von $X$ sei $L = \bar P / p_z(x_0, Y)$ ($\dim L = l$), $U = Y / D(x_0)$, $f_i : U \to L$ die induzierten Sterne, $I = \operatorname{im} f_1$ ($\dim I = \rho$), $\bar f_2, \bar f_3 : U \to L/I$ die Projektionen modulo $I$, $M_* = \ker \bar f_2 \cap \ker \bar f_3$ und $t = \operatorname{codim}_U M_*$. Dann gilt:
1. $l - \rho \le 2t$ und $h \ge 2\rho + \delta + t$.
2. Über dem algebraischen Abschluss $\overline F$ existiert zu **jeder** zweidimensionalen Ebene $W \in \operatorname{Gr}(2, X_{\overline F}^*)$ ein $t$-dimensionaler Unterraum $K \in \operatorname{Gr}(t, Y_{\overline F}^*)$ mit
   $$\dim_{\overline F}\Big(R_{z,\overline F} \cap (W \otimes K)\Big) \ge l - \rho.\tag{SPEC-t}$$
3. Gilt speziell $l - \rho = 2t$, so folgt $W \otimes K \subseteq R_{z,\overline F}$. Ist zudem für eine konstante Zweierscheibe $Z = W^\perp$ die Dimension $g = \dim(R_z \cap (W \otimes Y^*))$ gleich $2t$, so gilt $G_z = W \otimes B_z$ mit $b_* = \dim_F B_z = t$ bereits über $F$.

**Beweis (hergeleitet, charakteristikfrei).**
*Zu (1):* Da $f_1(U) + f_2(U) + f_3(U) = L$, gilt $\bar f_2(U) + \bar f_3(U) = L/I$ (Dimension $l - \rho$). Beide Abbildungen faktorisieren über $U / M_*$ (Dimension $t$), also $l - \rho \le 2t$. Für die Koszul-Abbildung $\operatorname{Kos} : U^3 \to L^3$, $(u_1,u_2,u_3) \mapsto (f_2(u_3)-f_3(u_2),\, f_3(u_1)-f_1(u_3),\, f_1(u_2)-f_2(u_1))$, betrachten wir zuerst den Unterraum $(0, U, U)$: Projektion auf die zweite und dritte Komponente gibt $(-f_1(u_3), f_1(u_2))$ mit Bild $I \oplus I$ (Dimension $2\rho$) und Kern $(0, \ker f_1, \ker f_1)$. Auf diesem Kern ist die erste Komponente $f_2(\ker f_1) + f_3(\ker f_1)$ von Dimension $\delta$. Also hat $\operatorname{Kos}(0, U, U)$ Dimension $2\rho + \delta$. Modulo $L \oplus I \oplus I$ verschwindet $\operatorname{Kos}(0, U, U)$, während $\operatorname{Kos}(u_1, 0, 0)$ auf $(0, \bar f_3(u_1), -\bar f_2(u_1))$ abgebildet wird. Der Kern dieser Abbildung ist $\ker \bar f_2 \cap \ker \bar f_3 = M_*$, das Bild hat also Dimension $\dim(U/M_*) = t$. Folglich $h = \operatorname{rk}(\operatorname{Kos}) \ge 2\rho + \delta + t$. In Charakteristik 2 ändert das Vorzeichen nichts.

*Zu (2):* Für ein generisches Basistupel $(x_0, x_1, x_2, x_3)$ setze $Z_1 = \operatorname{span}\{x_0, x_1\}$, $W = Z_1^\perp \in \operatorname{Gr}(2, X^*)$ und $H_1 = \pi^{-1}(M_*) \subseteq Y$ ($\pi : Y \to U$). Dann hat $H_1$ Kodimension $t$ in $Y$, also $K := H_1^\perp \in \operatorname{Gr}(t, Y^*)$. Für alle $y \in H_1$ gilt $\bar f_2(\pi(y)) = \bar f_3(\pi(y)) = 0$, also $p_z(x_2, y), p_z(x_3, y) \in p_z(x_0, Y) + p_z(x_1, Y) = p_z(Z_1, Y)$, somit $p_z(X, H_1) \subseteq p_z(Z_1, Y)$. Jedes $\phi \in G_{Z_1} := R_z \cap (W \otimes Y^*)$ annulliert daher $X \otimes H_1$, liegt also in $W \otimes K$. Da $\dim p_z(Z_1, Y) = 8 + \rho$, hat $G_{Z_1}$ Dimension $(8+l) - (8+\rho) = l - \rho$, mithin $\dim(R_z \cap (W \otimes K)) \ge l - \rho$.

Betrachte nun über $\overline F$ die Inzidenzmenge
$$\mathcal I_{z,t} = \Big\{(W, K) \in \operatorname{Gr}(2, X_{\overline F}^*) \times \operatorname{Gr}(t, Y_{\overline F}^*) : \dim_{\overline F}\big(R_{z,\overline F} \cap (W \otimes K)\big) \ge l - \rho\Big\}.$$
Die Bedingung $\dim(R_{z,\overline F} \cap (W \otimes K)) \ge l - \rho$ ist äquivalent dazu, dass die Einschränkung der Quotientenabbildung $(X\otimes Y)^*_{\overline F} \to \mathcal L_{z,\overline F}^*$ auf $W \otimes K$ Rang höchstens $2t - (l - \rho)$ hat. In Standardkarten der Grassmann-Mannigfaltigkeiten ist das Verschwinden aller Minoren der Ordnung $2t - (l - \rho) + 1$ eine polynomiale Bedingung; $\mathcal I_{z,t}$ ist also Zariski-abgeschlossen. Da $\operatorname{Gr}(t, Y_{\overline F}^*)$ projektiv (vollständig) ist, ist die erste Projektion $\pi_1 : \mathcal I_{z,t} \to \operatorname{Gr}(2, X_{\overline F}^*)$ abgeschlossen. Die generischen Basen $(x_0, x_1, x_2, x_3)$ bilden eine nichtleere Zariski-offene Teilmenge von $X_{\overline F}^4$, deren Bild unter $(x_0, x_1, x_2, x_3) \mapsto \{x_0, x_1\}^\perp$ eine nichtleere offene Teilmenge der irreduziblen Varietät $\operatorname{Gr}(2, X_{\overline F}^*)$ ist und nach obiger Rechnung in $\pi_1(\mathcal I_{z,t})$ liegt. Also ist $\pi_1(\mathcal I_{z,t}) = \operatorname{Gr}(2, X_{\overline F}^*)$. Dies gilt über jedem algebraisch abgeschlossenen Körper $\overline F$, insbesondere auch in Charakteristik 2.

*Zu (3):* Bei $l - \rho = 2t = \dim(W \otimes K)$ folgt sofort $W \otimes K \subseteq R_{z,\overline F}$. Ist $g = 2t$, folgt aus Dimensionsgleichheit $G_{z,\overline F} = W \otimes K$, also $b_* = \dim_F B_z = \dim_{\overline F} B_{z,\overline F} = \dim_{\overline F} K = t$ und $G_z = W \otimes B_z$ über $F$ (da $B_z = \operatorname{span}\{r(x,-) : r \in G_z, x \in X\}$ bereits über $F$ definiert ist). $\square$

---

### Lemma 2 (`TR8` + `Q20-hull`): Ankertransport bei $j = 0$ und Hüllenschranke für $m = 8$

**hergeleitet (Transfer von A9-2 §§5.2–5.3 auf $m = 8$, vollständig ausgeschrieben).**
*(a) Ankertransport (`TR8`).* Es gelte $m = 8$ und $j = 8 - s - \rho = 0$, also $s = 8 - \rho$. Sei $v \in X_k \setminus \{0\}$ eine (möglicherweise spezielle) konstante Richtung und $D' \subseteq D(v)$ ein zweidimensionaler konstanter Teilraum des vollen Rückkehrkerns mit konstanter voller Rückkehr $E^v : X \otimes D' \to Y$. Existiert ein $x \in X$ mit Paarsternrang $\operatorname{rk}(F_x^v) = \rho$, so existiert eine konstante Richtung $x_0 \in X_k$ mit $a_t(z)(x_0) \ne 0$ für alle $t = 1,\dots,50$ und ein zweidimensionaler konstanter Teilraum $C \subseteq D(x_0)$ mit konstanter voller Rückkehr $E^{x_0} : X \otimes C \to Y$.

*(b) Konstanter quadratischer Spann (`Q20-hull`).* Existiert eine konstante Richtung $x_0 \in X_k$ mit $a_t(z)(x_0) \ne 0$ für alle $t$ sowie ein zweidimensionaler konstanter Teilraum $C \subseteq D(x_0)$ mit konstanter voller Rückkehr $E = E^{x_0} : X \otimes C \to Y$, so ist $E$ ein Isomorphismus $X \otimes C \xrightarrow{\sim} Y$ und es gilt über jedem Körper (auch in Charakteristik 2):
$$\dim R^+ \ge 20.\tag{Q20-hull}$$

**Beweis (hergeleitet, charakteristikfrei).**
*Zu (a):* Da alle $a_t(z)$ nichtnull sind (Nulltermfreiheit), ist $\{x \in k^4 : a_t(z)(x) \ne 0\ \forall t\}$ eine nichtleere Zariski-offene Teilmenge von $k^4$. Die Bedingung $\operatorname{rk}(F_x^v) \ge \rho$ ist durch das Nichtverschwinden mindestens eines $\rho \times \rho$-Minors (Polynom in $x$ über $F = k(z)$) gegeben; da $k$ algebraisch abgeschlossen, also unendlich ist, und nach Voraussetzung ein solches $x \in F^4$ existiert, ist auch $\{x \in k^4 : \operatorname{rk}(F_x^v) = \rho\}$ nichtleer und Zariski-offen in $k^4$. Wähle $x_0 \in k^4$ im Schnitt. Wegen SN haben $p_z(x_0, Y)$ und $p_z(v, Y)$ beide Dimension 8, daher $\operatorname{rk}(F_v^{x_0}) = \dim(p_z(v,Y)+p_z(x_0,Y)) - 8 = \operatorname{rk}(F_{x_0}^v) = \rho$. Folglich hat $\ker F_v^{x_0}$ Dimension $8 - \rho = s$. Da $D(x_0) \subseteq \ker F_v^{x_0}$ Dimension $\ge s$ hat, gilt $\ker F_v^{x_0} = D(x_0)$. Für jedes $y \in D'$ gilt $p_z(v, E^v_{x_0}(y)) = p_z(x_0, y) \in p_z(x_0, Y)$, also $E^v_{x_0}(y) \in D(x_0)$. Nach SN ist $E^v_{x_0}$ auf $D'$ injektiv, also hat $C := E^v_{x_0}(D') \subseteq D(x_0)$ Dimension 2 und ist konstant. Für jedes $y \in D'$, $u \in X$ und jede Zeile $t$ mit $a_t(v) \ne 0$ gilt
$$b_t\big(E^{x_0}_{E^v_{x_0}(y)}(u)\big) = \frac{a_t(u)}{a_t(x_0)} b_t\big(E^v_{x_0}(y)\big) = \frac{a_t(u)}{a_t(x_0)}\cdot\frac{a_t(x_0)}{a_t(v)} b_t(y) = \frac{a_t(u)}{a_t(v)} b_t(y) = b_t(E^v_y(u)).$$
Die Zeilen $b_t$ mit $a_t(v) \ne 0$ sind gemeinsam injektiv auf $Y$ (sonst gäbe es $y \ne 0$ mit $M_z(v, y) = 0$, gegen SN). Also gilt $E^{x_0}_{E^v_{x_0}(y)}(u) = E^v_y(u)$ in $Y$, und $E^{x_0}|_C$ ist konstant.

*Zu (b):* Nach `FR8` (A8-2 §3.1) ist $E : X \otimes C \to Y$ injektiv, bei $\dim(X\otimes C) = 8 = \dim Y$ also ein Isomorphismus. Wähle konstante Basen $e_1,\dots,e_4$ von $X_k$ und $c_1, c_2$ von $C_k$, und lifte $\operatorname{Sym}^2 X_k \otimes C_k \to X_k \otimes Y_k$ konstant durch $e_i e_j \otimes c \mapsto e_i \otimes E_c e_j$ ($i \le j$). Wegen $b_t(E_y x) = \mu_{y,t} a_t(x)$ mit $\mu_{y,t} = b_t(y)/a_t(x_0)$ ist die Auswertung $Q_D(xx' \otimes y) = M_z(x, E_y x')$ symmetrisch. Wird der Lift einer konstanten Relation $\sum_{i\le j} e_i e_j \otimes y_{ij}$ von $R^+$ annulliert, so auch von $R_z$ für alle $z$, liegt also in $\ker Q_D$. Auf links bewegten Zeilen $t$ ist $\mu_{y,t} \in k$ für konstantes $y \in C_k$ (da $a_t(x)$ auf geeigneten konstanten $x$ die Werte $1$ und $z$ annimmt, sodass $\mu_{y,t}$ und $z\mu_{y,t}$ beide lineare Polynome sind). Auf links statischen Zeilen $t$ gilt $a_t(z) = u_t(z) p_t$ ($p_t \in X_k^*$); Division der Relation durch $u_t(z)^2$ und Ableitung nach $z$ liefert dieselbe Nullrelation mit $\dot\mu_y$ statt $\mu_y$ (auf bewegten Zeilen trivial wegen $\dot\mu_{y,t} = 0$). Aus (B4) folgt $W(\dot\mu_y a(x) a(x')) = -x\otimes E_y x' - x'\otimes E_y x$ (da $E$ konstant ist). Anwendung von $W$ und Zurückziehen über $\operatorname{id}_X \otimes E$ liefert $y_{ij} = 0$ für $i < j$ und $2 y_{ii} = 0$. In Charakteristik $\ne 2$ ist die Relation null.

*Charakteristik 2:* Es bleibt eine reine Quadratrelation $w_1^2 \otimes c_1 + w_2^2 \otimes c_2$ mit $w_1, w_2 \in X_k$ (über dem algebraisch abgeschlossenen $k$). Die Abbildung $\Lambda^2 X \otimes C \to \mathcal L_z$, $(x\wedge x')\otimes y \mapsto x\otimes E_y x' - x'\otimes E_y x$, ist wegen der Injektivität von $E$ injektiv (auch in Charakteristik 2). Nach $W(CB) = I$ spannen die Einschränkungen der gemischten Formen $C_t \otimes B_t$ den gesamten Dualraum $(\Lambda^2 X \otimes C)^*$. Auf links statischen Zeilen gilt $a_t = u_t p_t$, $C_t = \dot u_t p_t$, und aus $b_t(E_y x) = \mu_{y,t} u_t p_t(x)$ folgt $B_t(E_y x) = \beta_t(y) p_t(x)$; somit $(C_t\otimes B_t)(x\otimes E_y x' + x'\otimes E_y x) = \dot u_t \beta_t(y)(p_t(x)p_t(x') + p_t(x')p_t(x)) = 0$. Auf links bewegten Zeilen gilt $b_t(E_y x) = \gamma_t(y)(A_t(x) + z C_t(x))$ mit $\gamma_t(y) = \mu_{y,t} \in k$, also $B_t(E_y x) = \gamma_t(y) A_t(x)$, sodass $C_t \otimes B_t$ sich zu $(C_t \wedge A_t) \otimes \gamma_t$ einschränkt. Diese bewegten Funktionale spannen also $(\Lambda^2 X \otimes C)^*$ (WEDGE). Die Quadratrelation besagt auf jeder bewegten Zeile $\gamma_t(c_1) a_t(w_1)^2 + \gamma_t(c_2) a_t(w_2)^2 = 0$, also $(\sqrt{\gamma_t(c_1)} a_t(w_1) + \sqrt{\gamma_t(c_2)} a_t(w_2))^2 = 0$. Sind $w_1, w_2$ unabhängig, sind bei $\gamma_t \ne 0$ die Linearformen $a_t(w_1), a_t(w_2)$ proportional (oder eine null), sodass $(C_t\wedge A_t)(w_1, w_2) = 0$ für alle bewegten Zeilen mit $\gamma_t \ne 0$; dies annulliert $(w_1\wedge w_2)\otimes c_1$, gegen WEDGE. Sind $w_i = \alpha_i w$ abhängig und nicht beide null, so ist $d = \alpha_1^2 c_1 + \alpha_2^2 c_2 \ne 0$, und für alle bewegten Zeilen mit $\gamma_t(d) \ne 0$ gilt $a_t(w) = 0$, also $(C_t\wedge A_t)(w, x) = 0$ für jedes $x$ unabhängig von $w$; dies annulliert $(w\wedge x)\otimes d$, gegen WEDGE. Damit ist auch in Charakteristik 2 jede konstante Relation null, also $\dim R^+ \ge \dim(\operatorname{Sym}^2 X_k \otimes C_k) = 20$. $\square$

---

### Lemma 3 (`Q-Komm-2`): Ausschluss bei vollem quadratischen Bild mit Kerndimension 2

**hergeleitet (Transfer von A9-2 §7.2 auf $m = 8$, $l = 10$, $h = 15$, ohne Schranke an $e$).** Sei $m = 8$, $l = 10$, $h = 15$. Existiert eine konstante Richtung $x_0 \in X_k$ mit $a_t(z)(x_0) \ne 0$ für alle $t$ sowie ein zweidimensionaler konstanter Teilraum $C \subseteq D(x_0)$ mit konstanter voller Rückkehr $E : X \otimes C \to Y$, so ergibt sich ein Widerspruch (über jedem Körper, auch in Charakteristik 2).

**Beweis (hergeleitet, charakteristikfrei).** Nach `FR8` ist $E : X \otimes C \xrightarrow{\sim} Y$ ein Isomorphismus ($4 \cdot 2 = 8$). Daher ist die symmetrische Produktauswertung
$$Q_D : V_2 := \operatorname{Sym}^2 X \otimes C \longrightarrow \bar P,\qquad xx'\otimes c \longmapsto p_z(x, E_c x')$$
surjektiv auf $\bar P$ (Dimension $8 + l = 18$). Ihr Kern $K_Q = \ker Q_D$ hat Dimension $20 - 18 = 2$. Betrachte die symmetrische Multiplikation $\Theta : X \otimes V_2 \to V_3 := \operatorname{Sym}^3 X \otimes C$. Sie ist surjektiv ($\dim(X\otimes V_2) = 80$, $\dim V_3 = 40$), also $\dim \ker \Theta = 40$. In jeder Charakteristik (auch Charakteristik 2) wird $\ker \Theta$ von den Tauschrelationen $x\otimes(x'w\otimes c) - x'\otimes(xw\otimes c)$ erzeugt (monomweise Differenzen verschiedener Zerlegungen desselben kubischen Monoms). Da $E$ ein Isomorphismus ist, gilt für den intrinsischen Kommutationsraum $\mathscr C = \operatorname{span}\{x\otimes p_z(x',y) - x'\otimes p_z(x,y)\} \subseteq X\otimes \bar P$ exakt $\mathscr C = (\operatorname{id}_X \otimes Q_D)(\ker \Theta)$. Andererseits gilt nach CDIM (unabhängig von Konstanz von $R_z$, vgl. A9-2 §7.2) $\dim \mathscr C = 3m + h = 24 + 15 = 39$. Folglich
$$\dim\big(\ker \Theta \cap (X \otimes K_Q)\big) = \dim \ker \Theta - \dim \mathscr C = 40 - 39 = 1.$$
Sei $q_1, q_2$ eine Basis von $K_Q$. Ein Nichtnullelement in $\ker \Theta \cap (X \otimes K_Q)$ liefert eine Relation $L_1 q_1 + L_2 q_2 = 0$ in $\operatorname{Sym}^3 X \otimes C$ mit $(L_1, L_2) \in X^2 \setminus \{(0,0)\}$. Da $\operatorname{Sym}^\bullet X \otimes C$ ein freier Modul über dem faktoriellen Polynomring $\operatorname{Sym}^\bullet X \cong F[T_1,T_2,T_3,T_4]$ ist und $q_1, q_2$ linear unabhängig sind, müssen $L_1, L_2 \in X$ linear unabhängig, also teilerfremde lineare Polynome sein. Komponentenweise Teilbarkeit ergibt $q_1 = L_2 M$ für ein $M \in (X \otimes C) \setminus \{0\}$. Setze $y_M = E(M) \in Y \setminus \{0\}$ (da $E$ Isomorphismus). Dann $p_z(L_2, y_M) = Q_D(L_2 M) = Q_D(q_1) = 0$ mit $L_2 \ne 0$, $y_M \ne 0$, im Widerspruch zu SN. $\square$

---

## 2. Teil 1: Zustände Nr. 1 und 2 (konstantes $R$, $\Delta = 0$)

### Nr. 1: $(\rho, l, h, \delta, s) = (7, 9, 15, 0, 1)$, $\Delta = 0$

**übernommen (A8-1 §§5–6).** $R$ ist konstant von Dimension 17, $D = k d_0$, $Y_* = E(X\otimes D)$ hat Dimension 4, $P_* = p(X\otimes Y_*) \cong \operatorname{Sym}^2 X \otimes D$ hat Dimension 10 (Q10), $R_0 := R \cap (X^* \otimes Y_*^\perp)$ hat Dimension $17 - 10 = 7$.

**hergeleitet (Ansatz 1: $t = 1$ erzwingt vollen linken Faserträger $X^* \otimes \beta_0 \subseteq R_0$ und kommutierende Sterne auf $H_0/D$).**
1. *Geometrie des $t = 1$-Trägers.* Nach Lemma 1(1) gelten $l - \rho = 2 \le 2t$ und $h = 15 \ge 14 + t$, also $t = 1$. Für jede generische Zweierscheibe $Z \subset X$ liefert der Beweis von Lemma 1(2) eine nichtnull Linearform $\beta(Z) \in Y^*$ mit $Z^\perp \otimes \beta(Z) \subseteq R$. Wähle zwei unabhängige $\alpha_1, \alpha_2 \in Z^\perp$. Die Einschränkungen von $\alpha_i \otimes \beta(Z)$ auf $X \otimes Y_* \cong X \otimes X$ sind symmetrische Bilinearformen der Gestalt $\alpha_i \otimes L$ mit $L(x) = \beta(Z)(E_{d_0} x)$ (unabhängig von $i$). Eine Bilinearform $\alpha_i \otimes L$ ist genau dann symmetrisch, wenn $L \in k \alpha_i$ (auch in Charakteristik 2: setze ein $x$ mit $\alpha_i(x) = 1$ ein). Da $\alpha_1, \alpha_2$ unabhängig sind, folgt $L = 0$, also $\beta(Z) \in Y_*^\perp$. Somit liegt $Z^\perp \otimes \beta(Z)$ in $R_0 \subseteq X^* \otimes Y_*^\perp$ ($\dim Y_*^\perp = 4$, $\dim R_0 = 7$).
2. *Konstanz von $\beta(Z)$.* Betrachte über $k$ die abgeschlossene projektive Inzidenzvarietät
   $$\mathcal I_0 = \big\{(W, [\beta]) \in \operatorname{Gr}(2, X_k^*) \times \mathbb P(Y_*^\perp) : W \otimes \beta \subseteq R_0\big\}.$$
   Die erste Projektion $\pi_1 : \mathcal I_0 \to \operatorname{Gr}(2, X_k^*)$ ist dominant, also surjektiv. Wähle eine irreduzible Komponente $\mathcal I_0' \subseteq \mathcal I_0$, die $\operatorname{Gr}(2, X_k^*)$ dominiert ($\dim \mathcal I_0' \ge 4$), und sei $S_0 = \overline{\pi_2(\mathcal I_0')} \subseteq \mathbb P(Y_*^\perp)$ ($d_0' := \dim S_0 \le 3$). Für $\beta \in Y_*^\perp \setminus \{0\}$ setze $L(\beta) = \{\alpha \in X_k^* : \alpha \otimes \beta \in R_0\}$. Nach dem Faserdimensionssatz gilt für generisches $[\beta] \in S_0$:
   $$4 \le \dim \mathcal I_0' \le d_0' + \dim \operatorname{Gr}(2, L(\beta)).$$
   - Wäre $\dim L(\beta) = 2$, so $\dim \operatorname{Gr}(2, L(\beta)) = 0$, also $4 \le d_0' \le 3$, Widerspruch.
   - Wäre $\dim L(\beta) = 3$, so $\dim \operatorname{Gr}(2, L(\beta)) = 2$, also $d_0' \ge 2$. Dann ist $S_0 \subseteq \mathbb P^3$ in keiner Geraden enthalten und enthält drei linear unabhängige Vektoren $\beta_1, \beta_2, \beta_3 \in Y_*^\perp$. Die direkte Summe $\bigoplus_{i=1}^3 (L(\beta_i) \otimes \beta_i) \subseteq R_0$ hätte Dimension $3 + 3 + 3 = 9 > 7 = \dim R_0$, Widerspruch.
   - Folglich existiert $\beta_0 \in Y_*^\perp \setminus \{0\}$ mit $\dim L(\beta_0) = 4$, d. h.
     $$X^* \otimes \beta_0 \subseteq R_0 \subseteq R.$$
3. *Reduktion auf $H_0 = \ker \beta_0$ und Kommutativität $[A_2, A_3] = 0$.* Setze $H_0 = \ker \beta_0 \subset Y$ ($\dim H_0 = 7$, $Y_* \subset H_0$) und $P_0 = p(X\otimes H_0) \subset \bar P$. Da $\ker(R \to (X\otimes H_0)^*) = R \cap (X^* \otimes k\beta_0) = X^* \otimes \beta_0$ Dimension 4 hat, gilt $\dim P_0 = 17 - 4 = 13$. Für generisches $v \in X_k$ gilt $p(v, Y) \cap P_0 = p(v, H_0)$ (Dimension 7); in $L = \bar P / p(v, Y)$ (Dimension 9) hat $L_0 = P_0 / p(v, H_0)$ Dimension 6. Für $y_0 \in Y \setminus H_0$ sind $F_1(y_0), F_2(y_0), F_3(y_0)$ linear unabhängig modulo $L_0$ (denn $p(X, y_0)$ spannt $\bar P / P_0 \cong X$ von Dimension 4). Da $\operatorname{rk} F_i = 7$, sind $F_1, F_2, F_3 : H_0/D \to L_0$ Isomorphismen (Dimension $6 \to 6$). In der Koszul-Abbildung $\operatorname{Kos} : U^3 \to L^3$ erzwingt die Unabhängigkeit von $F_1(y_0), F_2(y_0), F_3(y_0)$ modulo $L_0$, dass $\ker(\operatorname{Kos}) \subseteq (H_0/D)^3$ und $\operatorname{rk}(\operatorname{Kos}|_{(H_0/D)^3}) = h - 3 = 12$. Setze $A_2 = F_1^{-1} F_2$ und $A_3 = F_1^{-1} F_3$ auf $H_0/D$. Dann besteht $\ker(\operatorname{Kos}|_{(H_0/D)^3})$ aus allen $(h_1, A_2 h_1, A_3 h_1)$ mit $A_2 A_3 h_1 = A_3 A_2 h_1$, hat also Dimension $\dim \ker([A_2, A_3])$. Andererseits ist diese Dimension $18 - 12 = 6 = \dim(H_0/D)$, also $[A_2, A_3] = 0$.

**hergeleitet (Ansatz 2: 3-Scheiben-Quadriken auf gemeinsamen Eigenräumen von $(A_2, A_3)$).** Da $A_2, A_3$ auf dem sechsdimensionalen $k$-Raum $H_0/D$ kommutieren und $k$ algebraisch abgeschlossen ist, lassen sie sich simultan auf obere Dreiecksform bringen. Wähle einen gemeinsamen Eigenwert $(\lambda_2, \lambda_3) \in k^2$, sodass ein gemeinsamer Eigenvektor $w \in \ker(A_2 - \lambda_2 I) \cap \ker(A_3 - \lambda_3 I)$ existiert und zugleich $\operatorname{im}(A_2 - \lambda_2 I) + \operatorname{im}(A_3 - \lambda_3 I)$ in einer Hyperebene von $H_0/D$ liegt (Dimension $\le 5$; man ordne den verallgemeinerten Eigenraum zu $(\lambda_2, \lambda_3)$ als letzten Block an). Setze $Z_w = \operatorname{span}\{v, x_2 - \lambda_2 x_1, x_3 - \lambda_3 x_1\} \subset X$ (Dimension 3) und lifte $w$ zu $y_w \in H_0 \setminus D$. Dann liegt $D' = D \oplus k y_w$ im 3-Scheiben-Rückkehrkern $D(Z_w) = \{y \in H_0 : p(Z_w, y) \subseteq p(v, H_0)\}$, und es gilt $\dim p(Z_w \otimes H_0) = 7 + \dim(\operatorname{im}(A_2 - \lambda_2 I) + \operatorname{im}(A_3 - \lambda_3 I)) \le 12$. Andererseits ist $v$ generisch mit $a_t(v) \ne 0$ für alle $t$; es gibt auf $Z_w$ keine annullierten Originalzeilen, sodass die 3-Scheiben-Quadrikabbildung $Q : \operatorname{Sym}^2 Z_w \otimes D' \to p(Z_w \otimes H_0)$ nach demselben Beweis wie Lemma 2(b) (mit $Z_w$ statt $X$, inklusive WEDGE auf $\Lambda^2 Z_w \otimes D'$ in Charakteristik 2) injektiv ist. Dies erzwingt $\dim p(Z_w \otimes H_0) \ge 6 \cdot 2 = 12$, also Gleichheit: $p(Z_w \otimes H_0) = Q(\operatorname{Sym}^2 Z_w \otimes D')$ (Dimension 12) und $\dim D(Z_w) = 2$ (bei $\dim D(Z_w) \ge 3$ gäbe RH auf $Z_w$ bereits $9 \le 8$).

**offen (Abbruch Nr. 1).** Die 3-Scheiben-Kommutation auf dem einzigen äußeren Vektor in $H_0 \setminus E(Z_w \otimes D')$ hat vollen Rang $19 - 16 = 3 = \dim \Lambda^2 Z_w$, liefert also noch keinen Widerspruch. Nr. 1 bleibt mit dieser scharfen Zusatzstruktur offen.

---

### Nr. 2: $(\rho, l, h, \delta, s) = (7, 10, 16, 0, 1)$, $\Delta = 0$

**hergeleitet (Ansatz 1: Teilkernanalyse $t = 2$ und Q10).** Nach Lemma 1(1) ist $t = 2$ erzwungen ($3 \le 2t$, $16 \ge 14 + t$). Für jede generische Zweierscheibe $Z \subset X$ hat $G_Z = R \cap (Z^\perp \otimes Y^*)$ Dimension 3 und liegt in $Z^\perp \otimes H_Z^\perp$ (Dimension 4). Einschränkung von $G_Z$ auf $X \otimes Y_* \cong X \otimes X$ (symmetrische Bilinearformen) zeigt durch Elimination jeweils einer Basisform von $Z^\perp$, dass beide Basisformen von $H_Z^\perp$ auf $E(Z \otimes D)$ verschwinden; anders als bei Nr. 1 ist jedoch $\operatorname{Sym}^2(Z^\perp)$ dreidimensional und mit $H_Z^\perp \not\subseteq Y_*^\perp$ verträglich.

**hergeleitet (Ansatz 2: Prüfung der scharfen Zeilengleichungen aus A8-1 §6.4).** Aus $n_S = 36$, $n_M = n_{\rm aktiv} = 14$ folgt, dass $W_M : F^{14} \to \mathcal L$ ein Isomorphismus ist. Die vier Brent-Gleichungen zerfallen auf jeder scharfen statischen Klasse $\alpha$ in $\sum w_t \lambda_t B_t = 0$, $\sum w_t \mu_t B_t = \pi_\alpha$, $\sum w_t \lambda_t J_t = -\pi_\alpha$, $\sum w_t \mu_t J_t = 0$; diese sind bereits für $d_\alpha = 1, n_\alpha = 2$ lokal lösbar (z. B. $u_1 = 1, b_1 = z\beta$ und $u_2 = z, b_2 = \beta$). Die Bedingung $M_M(z) = -W_M^{-1} W_I M_I(z)$ aus $W(ab) = 0$ ist äquivalent zu $a_t(z)\otimes b_t(z) \in R$ für bewegte Zeilen und liefert ebenfalls keinen Widerspruch.

**offen (Abbruch Nr. 2).** Nr. 2 bleibt offen.

---

## 3. Teil 2: Zustände Nr. 3 und 4 ($\Delta = 1$, $\rho = 5$)

### Nr. 3: $(\rho, l, h, \delta, s) = (5, 7, 12, 1, 1)$, $\Delta = 1$ — **ausgeschlossen**

**übernommen (A8-2 §6.2).** Die einzige verbleibende Restlage hat $q = 5$, $g = l - q = 2$, $e = 2$, $\dim S = 2$, $Z = S^\perp$, $B_z = J_0$, $\gamma \in \{0, 1\}$. Zudem wurde dort gezeigt, dass $b_* = 1$ in beiden $\gamma$-Zweigen unmöglich ist.

**hergeleitet (Ansatz 1: `SPEC-t` für $t = 1$ erzwingt $b_* = 1$, Widerspruch).**
1. Nach Lemma 1(1) gelten $l - \rho = 7 - 5 = 2 \le 2t$ und $h = 12 \ge 2\cdot 5 + 1 + t = 11 + t$, also ist $t = 1$ erzwungen.
2. Hier gilt $l - \rho = 2 = 2t$ und $g = 2 = 2t$. Anwendung von Lemma 1(3) auf $W = S = Z^\perp$ ergibt unmittelbar $G_z = S \otimes B_z$ mit $b_* = \dim_F B_z = 1$.
3. *Ausschluss von $b_* = 1$ (nachvollzogen):*
   - Bei $\gamma = 0$: $G^c = R^c \cap G_z$ hat Dimension $g - 1 = 1$. Wähle $0 \ne \phi \in G^c \subseteq S \otimes B_z$ und ein konstantes $x \in X_k$ mit $\phi(x, -) \ne 0$; dann ist $\phi(x, -)$ ein nichtnull konstanter Erzeuger von $B_z$.
   - Bei $\gamma = 1$: Da $\dim S = 2$, macht RP (4211 §4.2) den rechten Träger $B_z$ konstant.
   In beiden Fällen ist $B_z$ konstant, also $G_z = S \otimes B_z$ konstant, also $R_z = R^c + G_z$ konstant. Dies widerspricht SV ($24 - 7 = 17 \not\le 3(5-1) = 12$) und HH.

Damit ist **Nr. 3 vollständig über jedem Körper (einschließlich Charakteristik 2) ausgeschlossen**. Kein zweiter Ansatz nötig.

---

### Nr. 4: $(\rho, l, h, \delta, s) = (5, 5, 10, 0, 3)$, $\Delta = 1$ — **ausgeschlossen**

**übernommen (A8-2 §6.3).** Die einzige verbleibende Restlage ist $q = 4$, $\gamma = 0$, $g = 1$, $e = 2$, $\dim S = 2$, $Z = S^\perp$, $R_z = R^c + F(a_*(z)\otimes b_*(z))$ mit beidseitig bewegter Ergänzungszeile $b_*(z) = B_* + z J_*$, wobei für jede konstante Richtung $v \in Z \setminus \{0\}$ gilt: $D^c(v) = N_v$ (Dimension 4), $B_*|_{N_v}$ und $J_*|_{N_v}$ haben Rang 2, und $D(v) = N_v \cap \ker b_*(z)$ (Dimension 3) enthält den zweidimensionalen konstanten Teilraum $D' := N_v \cap \ker B_* \cap \ker J_*$ mit konstanter voller Rückkehr $E^v|_{D'} = E^c|_{D'}$.

**hergeleitet (Ansatz 1: Ankertransport `TR8` und `Q20-hull`).**
1. Es gilt $j = 8 - s - \rho = 8 - 3 - 5 = 0$.
2. Fixiere eine konstante Richtung $v \in Z \setminus \{0\}$. Wir prüfen die Rangvoraussetzung von Lemma 2(a): Wäre $\operatorname{rk}(F_x^v) \le 4 = q$ für alle $x \in X$, so ergäbe das lokale VAR-Argument am Rang-$q$-Stern $(v, w)$ (mit $w \in Z$ unabhängig von $v$, vgl. A9-2 §3.2), dass der untere rechte Schur-Block verschwindet, also $B_z|_{N_v} = 0$, d. h. $b_*(z)|_{N_v} = 0$, im Widerspruch dazu, dass $B_*|_{N_v}, J_*|_{N_v}$ Rang 2 haben (bzw. es wäre $D(v) = N_v$ konstant von Dimension 4, gegen FR8: $16 \le 8$). Also existiert ein $x \in X$ mit $\operatorname{rk}(F_x^v) = 5 = \rho$.
3. Lemma 2(a) (`TR8`) liefert eine konstante Richtung $x_0 \in X_k$ mit $a_t(z)(x_0) \ne 0$ für alle $t$ sowie einen zweidimensionalen konstanten Teilraum $C \subseteq D(x_0)$ mit konstanter voller Rückkehr $E^{x_0}|_C$.
4. Lemma 2(b) (`Q20-hull`) erzwingt $\dim R^+ \ge 20$.
5. Andererseits ist im stabilen Zweig $\gamma = 0$ stets $e \le 2$, hier also $\dim R^+ = 8 + l + e = 8 + 5 + 2 = 15 < 20$. Widerspruch.

Damit ist **Nr. 4 vollständig über jedem Körper (einschließlich Charakteristik 2) ausgeschlossen**. Kein zweiter Ansatz nötig.

---

## 4. Teil 3: Zustände Nr. 5 bis 9 ($\Delta = 1$, $\rho = 6$)

### Gemeinsame Vorbemerkung für Nr. 5, 6 und 7 ($s = 2$, $j = 0$, $\dim S = 2$)

**übernommen (A8-2 §7.1).** In Nr. 5, 6 und 7 gelten $\rho = 6$, $\delta = 0$, $s = 2$, $j = 8 - 2 - 6 = 0$, $q \in \{4, 5, 6\}$ und $\dim S = 2$ (über QZ auf einer Dreierscheibe), also $Z = S^\perp$ und $S_Z = S$. Bei konstantem $B_z$ ist $D(v) = D^c(v) \cap B_z^\perp$ nach DC konstant von Dimension 2 mit konstanter voller Rückkehr $E^v|_{D(v)}$; dasselbe gilt bei $q = 6$ nach VZ auch ohne Konstanz von $B_z$. Ferner wurden in A8-2 §7.1 bereits ausgeschlossen: bei $q = 4$ mit konstantem $B_z$ der Fall $b_* = 4$ (EXT + QZ: $12 \ge 14$), bei $q = 5$ mit konstantem $B_z$ die Fälle $p_* = 2$ (also $b_* = 4$, EXT + QZ: $13 \ge 14$) sowie $p_* = 0$ (QZ: $13 \ge 14$).

**hergeleitet (Paarsternrang 6 für Lemma 2(a) bei $q \in \{4, 5, 6\}$).** Wir prüfen, wann ein konstantes $v \in Z \setminus \{0\}$ mit generischem Paarsternrang $\operatorname{rk}(F_x^v) = 6 = \rho$ existiert:
- *Bei $q = 6$:* Für jedes $v \in Z \setminus \{0\}$ und unabhängiges $w \in Z$ gilt bereits $\operatorname{rk}(F_w^v) = q = 6$.
- *Bei $q = 5$:* Hätte jedes $v \in Z \setminus \{0\}$ für alle $x \in X$ nur Paarsternrang $\le 5 = q$, so gäbe lokales VAR $B_z|_{N_v} = 0$ für alle $v \in Z \setminus \{0\}$, also $B_z \subseteq J_0$, d. h. $p_* = 0$ (und $D(v) = D^c(v)$ konstant), was QZ ($13 \ge 14$) widerspricht. Es existiert also stets ein konstantes $v \in Z \setminus \{0\}$ mit generischem Paarsternrang 6.
- *Bei $q = 4$:* Hätte jedes $v \in Z \setminus \{0\}$ für alle $x \in X$ nur Paarsternrang $\le 5$, so gäbe lokales VAR $\dim\{r(x,-)|_{N_v} : r \in G_z\} \le 5 - 4 = 1$ für alle $v \in Z \setminus \{0\}$ und $x \in X$. Für $g \ge 3$ erzwingt das Rang-eins-VAR-Lemma aus A8-2 §6.1 dann $b_* = 2$. In Nr. 5, 6, 7 ist $g \in \{4, 5, 6\}$; bei $b_* = 2$ wäre $g = 4$ (also nur Nr. 5), $G_z = S \otimes B_z$, und sowohl bei $\gamma = 1$ (RP) als auch bei $\gamma = 0$ ($\dim G^c = 3 > 2$, also $B_z$ konstant via Schnitt über zwei Transzendente) wäre $R_z$ konstant, Widerspruch zu HH. Somit existiert auch bei $q = 4$ in allen drei Profilen Nr. 5, 6, 7 stets ein konstantes $v \in Z \setminus \{0\}$ mit generischem Paarsternrang 6 (sogar generisch in $Z$).

---

### Nr. 5: $(\rho, l, h, \delta, s) = (6, 8, 13, 0, 2)$, $\Delta = 1$

**hergeleitet (Ansatz 1: `SPEC-t` für $t = 1$).** Hier ist $l - \rho = 2$, $t = 1$ (übernommen aus A8-2 §7.2).
- *$q = 6$ ($g = 2$):* Lemma 1(3) gibt $G_z = S \otimes B_z$ mit $b_* = 1$. Wie bei Nr. 3 folgt in beiden $\gamma$-Zweigen ($\gamma = 0$ über $\dim G^c = 1$; $\gamma = 1$ über RP) die Konstanz von $B_z$ und damit von $R_z$, im Widerspruch zu HH. **$q = 6$ fällt vollständig.**

**hergeleitet (Ansatz 2: `TR8` + `Q20-hull` schließt ganz $\gamma = 1$ aus und schränkt $\gamma = 0$ ein).**
- *Zweig $\gamma = 1$, $q = 5$ ($g = 3$):* RP macht $B_z$ konstant, $b_* \in \{2, 3, 4\}$. $b_* = 4$ ist bereits ausgeschlossen ($p_* = 2$, EXT + QZ). Für $b_* \in \{2, 3\}$ liegt $G_z$ im konstanten Raum $S \otimes B_z$ der Dimension $2 b_* \le 6$, also $e \le 6 - 3 = 3$ und $\dim R^+ \le 16 + 3 = 19 < 20$. Andererseits liefern obige Rangprüfung, Lemma 2(a) (`TR8`) und Lemma 2(b) (`Q20-hull`) $\dim R^+ \ge 20$, Widerspruch.
- *Zweig $\gamma = 1$, $q = 4$ ($g = 4$):* RP macht $B_z$ konstant, $b_* \in \{2, 3, 4\}$. $b_* = 2$ gibt $G_z = S \otimes B_z$ konstant (HH-Widerspruch); $b_* = 4$ ist ausgeschlossen (EXT + QZ); für $b_* = 3$ gilt $e \le 6 - 4 = 2$, also $\dim R^+ \le 16 + 2 = 18 < 20$, im Widerspruch zu `TR8` + `Q20-hull` ($\dim R^+ \ge 20$).
- *Zweig $\gamma = 0$, $q \in \{4, 5\}$:* Hier ist stets $\dim R^+ \le 16 + 2 = 18 < 20$. `TR8` + `Q20-hull` schließt daher jede Lage aus, in der für ein konstantes $v \in Z \setminus \{0\}$ mit generischem Paarsternrang 6 der konstante Anteil $D'(v) = D^c(v) \cap \ker B_* \cap \ker J_*$ Dimension $\ge 2$ hat. Da $\dim D(v) = 2$ und $D(v) = D^c(v) \cap \ker b_*(z)$, erzwingt dies $\dim D^c(v) = 3$ (bei $\dim D^c(v) = 2$ wäre $D'(v) = D^c(v)$, bei $\dim D^c(v) = 4$ wäre $\dim D'(v) \ge 4 - 2 = 2$) sowie Rang 2 von $(B_*, J_*)$ auf $D^c(v)$. Bei $q = 5$ folgt daraus $D^c(v) = N_v$ für generisches $v \in Z$, also $B^c \subseteq J_0$, und Lemma 1(3) ($S_{\overline F}\otimes \beta_S \subseteq G_{z,\overline F}$) erzwingt nach Projektion modulo $S \otimes J_0$ sogar $\beta_S \in J_0$ und $G^c = S \otimes \beta_S$.

**offen (Abbruch Nr. 5).** Es bleibt nur $\gamma = 0$, $q \in \{4, 5\}$ mit bewegtem $D(v)$ ($\dim D^c(v) = 3$, bei $q = 5$ mit $G^c = S \otimes \beta_S \subset S \otimes J_0$).

---

### Nr. 6: $(\rho, l, h, \delta, s) = (6, 9, 14, 0, 2)$, $\Delta = 1$

**hergeleitet (Ansatz 1: `SPEC-t` für $t = 2$ + `TR8`/`Q20-hull` für $q = 6$).** Hier ist $l - \rho = 3$, $t = 2$ (A8-2 §7.2).
- *$q = 6$, $\gamma = 0$ ($g = 3$):* Nach VZ ist $D(v) = D^c(v)$ konstant von Dimension 2, und $\operatorname{rk}(F_w^v) = 6$. Lemma 2 (`TR8` + `Q20-hull`) gibt $\dim R^+ \ge 20$. Im stabilen Zweig gilt aber $\dim R^+ \le 8 + 9 + 2 = 19 < 20$. Widerspruch.
- *$q = 6$, $\gamma = 1$ ($g = 3$):* Lemma 1(2) liefert einen zweidimensionalen Raum $K \subset Y_{\overline F}^*$ mit $\dim(G_{z,\overline F} \cap (S_{\overline F}\otimes K)) \ge 3 = g$, also $G_{z,\overline F} \subseteq S_{\overline F} \otimes K$, mithin $b_* \le 2$. Da $\gamma = 1$ und $\dim S = 2$, ist $B_z$ nach RP konstant. Also liegt $G_z$ im konstanten Raum $S \otimes B_z$ (Dimension $\le 4$), sodass $e \le 4 - 3 = 1$ und $\dim R^+ \le 17 + 1 = 18 < 20$, im Widerspruch zu `TR8` + `Q20-hull` ($\dim R^+ \ge 20$).
**$q = 6$ fällt vollständig.**

**hergeleitet (Ansatz 2: `TR8` + `Q20-hull` schließt ganz $\gamma = 1$ aus und schränkt $\gamma = 0$ ein).**
- *Zweig $\gamma = 1$, $q = 5$ ($g = 4$):* RP macht $B_z$ konstant, $b_* \in \{2, 3, 4\}$. $b_* = 2$ gibt $G_z = S \otimes B_z$ konstant (HH-Widerspruch); $b_* = 4$ ist ausgeschlossen (EXT + QZ); für $b_* = 3$ gilt $e \le 6 - 4 = 2$, also $\dim R^+ \le 17 + 2 = 19 < 20$, gegen `TR8` + `Q20-hull`.
- *Zweig $\gamma = 1$, $q = 4$ ($g = 5$):* RP macht $B_z$ konstant, $b_* \in \{3, 4\}$. $b_* = 4$ ist ausgeschlossen (EXT + QZ); für $b_* = 3$ gilt $e \le 6 - 5 = 1$, also $\dim R^+ \le 17 + 1 = 18 < 20$, gegen `TR8` + `Q20-hull`.
- *Zweig $\gamma = 0$, $q \in \{4, 5\}$:* Da $\dim R^+ \le 17 + 2 = 19 < 20$, erzwingt `TR8` + `Q20-hull` wie bei Nr. 5 für jedes generische konstante $v \in Z$ die Dimension $\dim D^c(v) = 3$ mit Rang 2 von $(B_*, J_*)$ auf $D^c(v)$. Bei $q = 5$ folgt $B^c \subseteq J_0$ ($\dim G^c = 3$ in $S\otimes J_0$). Bei $q = 4$ folgt $\dim(B^c|_{N_v}) = 1$ für generisches $v \in Z$, also $\dim B^c \le 2$; wegen $\dim G^c = 4$ ist $\dim B^c = 2$, $G^c = S \otimes B^c$, und Auswertung an $v, w, v+w$ erzwingt die Produktform $B^c = Z^* \otimes T^c$ ($\dim T^c = 1$).

**offen (Abbruch Nr. 6).** Es bleibt nur $\gamma = 0$, $q \in \{4, 5\}$ mit bewegtem $D(v)$ ($\dim D^c(v) = 3$).

---

### Nr. 7: $(\rho, l, h, \delta, s) = (6, 10, 15, 0, 2)$, $\Delta = 1$

**hergeleitet (Ansatz 1: direkter Konstanz-Ausschluss für $q = 4$ und `TR8` + `Q-Komm-2` für $q = 6$).**
- *$q = 4$ ($g = 6$):* In A8-2 §7.1 wurde bereits gezeigt, dass bei $q = 4$ nur $b_* = 3$ mit konstantem $B_z$ übrig bleibt. Da $\dim S = 2$, hat der konstante Raum $S \otimes B_z$ Dimension $2 \cdot 3 = 6 = g = \dim G_z$. Aus $G_z \subseteq S \otimes B_z$ folgt daher $G_z = S \otimes B_z$ konstant, also $R_z = R^c + G_z$ konstant, im Widerspruch zu HH. **$q = 4$ fällt vollständig.**
- *$q = 6$ ($g = 4$, beide $\gamma$):* Nach VZ ist $D(v) = D^c(v)$ konstant von Dimension 2, und $\operatorname{rk}(F_w^v) = 6$. Lemma 2(a) (`TR8`) liefert eine konstante Richtung $x_0$ mit $a_t(z)(x_0) \ne 0$ für alle $t$ und ein zweidimensionales konstantes $C \subseteq D(x_0)$ mit konstanter voller Rückkehr $E$. Lemma 3 (`Q-Komm-2`, gültig ohne Schranke an $e$!) liefert unmittelbar einen Widerspruch zu SN. **$q = 6$ fällt vollständig.**

**hergeleitet (Ansatz 2: `TR8` + `Q-Komm-2` für $q = 5$ schließt $\gamma = 1$ aus und verengt $\gamma = 0$ auf einen einzigen Splitter).**
- *Zweig $\gamma = 1$, $q = 5$ ($g = 5$):* RP macht $B_z$ konstant, also ist $D(v)$ konstant von Dimension 2. Nach obiger Rangprüfung liefert `TR8` den zweidimensionalen konstanten Kern $C \subseteq D(x_0)$ mit konstanter Rückkehr $E$, und Lemma 3 (`Q-Komm-2`) schließt den gesamten Zweig $\gamma = 1$ (für alle $b_*$) unmittelbar aus.
- *Zweig $\gamma = 0$, $q = 5$ ($g = 5$):* Lemma 3 (`Q-Komm-2`) schließt jedes $v \in Z \setminus \{0\}$ mit $\dim D'(v) = 2$ und generischem Paarsternrang 6 aus. Daher muss für generisches $v \in Z$ gelten $\dim D^c(v) = 3 = \dim N_v$, also $B^c \subseteq J_0$ ($\dim J_0 = 2$). Wegen $\dim G^c = g - 1 = 4 = \dim(S \otimes J_0)$ folgt $B^c = J_0$ und $G^c = S \otimes J_0$. Somit $G_z = (S \otimes J_0) + F(a_*(z)\otimes b_*(z))$ mit $b_* = 3$, $e = 2$ (bei $e = 1$ wäre $\dim R^+ = 19$ und $b_*(z)$ statisch modulo $J_0$, also $D(v)$ konstant) und Rang 2 von $(B_*, J_*)$ auf jedem $N_v$.

**offen (Abbruch Nr. 7).** Es bleibt nur ein einziger Splitter: $\gamma = 0$, $q = 5$, $G^c = S \otimes J_0$, $b_* = 3$, $e = 2$, $t = 3$, mit bewegtem $D(v)$.

---

### Nr. 8 und Nr. 9: $(6, 10, 15, 1, 0)$ und $(6, 10, 15, 1, 1)$, $\Delta = 1$

**hergeleitet (Ansatz 1: `SPEC-t` für $t = 2$ schließt $q = 6$ vollständig aus).** In beiden Profilen gilt $l - \rho = 10 - 6 = 4$ und $t = 2$ (A8-2 §7.2: $4 \le 2t$, $15 \ge 12 + 1 + t \implies t = 2$). Damit gilt $l - \rho = 4 = 2t$.
- *$q = 6$ ($g = 10 - 6 = 4 = 2t$):* Lemma 1(3) angewandt auf $W = S_Z = Z^\perp$ liefert $G_z = S_Z \otimes B_z$ mit $b_* = \dim_F B_z = 2$. Wir zeigen, dass $B_z$ in allen drei möglichen Unterfällen konstant ist (wie in A9-2 §6.2):
  1. *$\gamma = 0$:* $\dim G^c = g - 1 = 3$. Wäre $B_z$ nicht konstant, so hätten $B_z$ und $B_w$ für zwei unabhängige Transzendente $z, w$ (nach Skalarerweiterung auf $k(z, w)$) einen Schnitt der Dimension höchstens 1, also $\dim(S_Z \otimes (B_z \cap B_w)) \le 2$, im Widerspruch zu $G^c \subseteq S_Z \otimes (B_z \cap B_w)$ ($\dim G^c = 3$).
  2. *$\gamma = 1$, $\dim S = 2$:* RP (4211 §4.2) macht $B_z$ konstant.
  3. *$\gamma = 1$, $\dim S = 1$:* Es gilt $G_z = G^c + R_I$ mit $R_I \subseteq S \otimes Y^*$. Da $Z \subset S^\perp$ ($\dim Z = 2 < 3 = \dim S^\perp$), wähle ein konstantes $x \in S^\perp \setminus Z$. Kontraktion an $x$ annulliert $R_I$, also gilt $\{r(x,-) : r \in G_z\} = \{r(x,-) : r \in G^c\}$, was konstant ist. Wegen $G_z = S_Z \otimes B_z$ und $x \notin Z = S_Z^\perp$ ist die linke Seite gleich ganz $B_z$. Also ist $B_z$ konstant.
  In allen drei Fällen ist $G_z = S_Z \otimes B_z$ konstant, also $R_z = R^c + G_z$ konstant, im Widerspruch zu HH (und A8-1). **$q = 6$ fällt in Nr. 8 und Nr. 9 vollständig.**

**hergeleitet (Ansatz 2: Prüfung von $q = 5$ mit `SPEC-t` und Rang-eins-VAR).** Bei $q = 5$ ($g = 5$, $\dim J_0 = 2$) liefert Lemma 1(3) einen zweidimensionalen Raum $K \subset Y_{\overline F}^*$ mit $S_{Z,\overline F} \otimes K \subseteq G_{z,\overline F}$.
- Ist $K = J_0$, so gilt $G_z = (S_Z \otimes J_0) \oplus F r_0$, was mit $b_* = 3$ und $\dim C_0 = 1$ verträglich ist (bei $l = 10, \rho = 6$ schließt HH weder $e = 1$ noch $e = 2$ aus).
- Ist $K \ne J_0$, so erzwingt Rang-eins-VAR ($\rho - q = 1$) auf $G_v \supseteq S_Z \otimes (K|_{N_v})$ zwar $G_v = S_Z \otimes T$ mit eindimensionalem $T \subset D_q^*$, also $G_z \subseteq S_Z \otimes J(T)$, doch hat $J(T)$ hier Dimension $\dim J_0 + 2 = 4$ (also $\dim(S_Z \otimes J(T)) = 8 > 5 = g$), was keine Konstanz erzwingt.

**offen (Abbruch Nr. 8 und 9).** In beiden Profilen bleiben $q \in \{4, 5\}$ offen.

---

## 5. Prüfpflichten

**offen (zu prüfen bei einer Gegenlesung).**
1. **Lemma 1 (`SPEC-t`):** Abgeschlossenheit von $\mathcal I_{z,t}$ über den Rangminoren von $W \otimes K \to \mathcal L_{z,\overline F}^*$, Dominanz der generischen Basen auf $\operatorname{Gr}(2, X_{\overline F}^*)$ und Abstieg von $G_{z,\overline F} = W \otimes K$ zu $G_z = W \otimes B_z$ über $F$ im Gleichheitsfall $g = 2t$.
2. **Lemma 2 (`TR8` + `Q20-hull`):** Rangvoraussetzung $\operatorname{rk}(F_x^v) = \rho$ in Nr. 4 sowie in Nr. 5, 6, 7 (insbesondere der Ausschluss von Paarsternrang $\le 5$ bei $q = 4$ über Rang-eins-VAR), und Charakteristik-2-Fassung von WEDGE auf statischen Zeilen.
3. **Lemma 3 (`Q-Komm-2`):** Surjektivität von $Q_D$ wegen $4 \cdot 2 = 8 = m$, Anwendbarkeit von CDIM ($\dim \mathscr C = 24 + h$) ohne Konstanz von $R_z$, und Teilerfremdheitsschluss in $\operatorname{Sym}^\bullet X \otimes C$ auch in Charakteristik 2.
4. **Nr. 1:** Inzidenzschluss für $X^* \otimes \beta_0 \subseteq R_0$ (Dimension $3+3+3 = 9 > 7$), Kommutativität $[A_2, A_3] = 0$ auf $H_0/D$ und 3-Scheiben-Quadriken auf $Z_w$.

---

## 6. Tabelle der Zustände, die danach noch offen sind

Von den neun Ausgangszuständen sind **zwei ausgeschlossen** (Nr. 3 und Nr. 4); **sieben Zustände bleiben offen** (alle mit reduzierter Restlage außer Nr. 2):

| Nr. | Profil $(\rho,l,h,\delta,s)$ | Zustand | Verbleibende Restlage nach diesem Bericht |
|---:|---|---|---|
| 1 | $(7,9,15,0,1)$ | $\Delta = 0$ | $R$ konstant, $d \in \{6,7\}$, Zeilen 34/16 oder 35/15; neu: $t=1$, $X^*\otimes \beta_0 \subseteq R_0$, auf $H_0 = \ker \beta_0$ kommutieren $A_2, A_3$, und für jeden gemeinsamen Eigenwert gilt $p(Z_w \otimes H_0) = Q(\operatorname{Sym}^2 Z_w \otimes D')$ (Dim. 12) |
| 2 | $(7,10,16,0,1)$ | $\Delta = 0$ | $R$ konstant, $d \in \{5,6,7\}$; $n_S = 36$, $n_M = n_{\rm aktiv} = 14$, alle statischen Klassen scharf, $\operatorname{im} M_z = \ker W$, $t = 2$ |
| 5 | $(6,8,13,0,2)$ | $\Delta = 1$ | nur $\gamma = 0$, $q \in \{4, 5\}$ ($q = 6$ und ganz $\gamma = 1$ ausgeschlossen); $\dim S = 2$, $t = 1$, $\dim Ab(D) = 7$, bewegtes $D(v)$ mit $\dim D^c(v) = 3$ (bei $q=5$: $G^c = S \otimes \beta_S \subset S \otimes J_0$) |
| 6 | $(6,9,14,0,2)$ | $\Delta = 1$ | nur $\gamma = 0$, $q \in \{4, 5\}$ ($q = 6$ und ganz $\gamma = 1$ ausgeschlossen); $\dim S = 2$, $t = 2$, Teilkern 1-dim, bewegtes $D(v)$ mit $\dim D^c(v) = 3$ (bei $q=4$: $B^c = Z^*\otimes T^c$; bei $q=5$: $B^c \subseteq J_0$) |
| 7 | $(6,10,15,0,2)$ | $\Delta = 1$ | nur $\gamma = 0$, $q = 5$ ($q = 4$, $q = 6$ und ganz $\gamma = 1$ ausgeschlossen); $\dim S = 2$, $t = 3$, $G^c = S \otimes J_0$, $b_* = 3$, $e = 2$, bewegtes $D(v)$ |
| 8 | $(6,10,15,1,0)$ | $\Delta = 1$ | nur $q \in \{4, 5\}$ ($q = 6$ ausgeschlossen); $t = 2$, $s = 0$, $S_{Z,\overline F}\otimes K \subseteq G_{z,\overline F}$ ($\dim K = 2$) |
| 9 | $(6,10,15,1,1)$ | $\Delta = 1$ | nur $q \in \{4, 5\}$ ($q = 6$ ausgeschlossen); $t = 2$, $s = 1$, $S_{Z,\overline F}\otimes K \subseteq G_{z,\overline F}$ ($\dim K = 2$) |

Keine weiteren Dateien geändert. Keine Mails, keine Posts, keine Einreichung.
