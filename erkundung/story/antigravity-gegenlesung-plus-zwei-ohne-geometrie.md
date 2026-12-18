Außerhalb der Stufen, ungeprüft, kein Status.

| Punkt | Urteil | Begründung in einem Satz |
|---|---|---|
| 1. `(Q1)`, `(Q2)`, Hadamard-Schritt und Zusammensetzung (`Q §1`) | **trägt** | Beide linearen Schnitte folgen ohne algebraischen Abschluss aus S1 `(5)` und `(SN)`, der Hadamard-Schritt liefert über zwei gewählte Vektoren und $s-1$ Projektionskoordinaten elementar $\dim(q_N\odot B)\ge am+h_N-1$, und die zweigeteilte Blockauswahl reproduziert exakt $\min\{a(d-\Delta),\,d-\Delta+(a-1)j\}$. |
| 2. `(T)`: Blockträger, voll getragener Vektor und $k_\nu\ge 1$ (`A §2`) | **trägt** | Über dem unendlichen Funktionenkörper $F$ vermeidet ein Vektor $v\in D^\vee$ endlich viele echte Koordinatenhyperebenen auf $I_\nu\subseteq\operatorname{supp}(D^\vee)$ und liefert $d_\nu\le j_\nu$; für jeden aktiven Block erzwingt $R_\nu\ne 0$ einen nichttrivialen rechten Träger $k_\nu\ge 1$, woraus bei $u=0$ direkt $a\psi\le j$, $(a-1)\psi\le\Delta\le\sigma$ und $\sigma\ge 1$ folgen. |
| 3. `(C)` und $\Delta\le\sigma\le d-1$ in allen Formaten (`A §2`) | **trägt** | Sternbudget, S1 `(4)` und `(CH)` (gültig für $m\ge d+1>d$) liefern `(C)` mit strikt positivem $u$-Koeffizienten und $H(q)-q/a\ge 0$, und der Gleichheitsfall $\sigma=d$ erzwingt $u=\delta=0$, also $k=d$ bei $s=am-d\ge 5$, im Widerspruch zu S1 `(10)`. |
| 4. Alle Fälle $b'\ge d$ vor `(R)` sowie Restfälle in `A §§3–4` | **trägt** | Sämtliche Anwendungen von `(R)` in `A §3` ($a\ge 3$; $a=2, w\le 1$; $a=2, w\ge 2$), `A §4.1` ($u=0$) und `A §4.2` ($u=0$) sichern ausdrücklich $b'\ge d$, während `A §4.2` bei $u\in\{1,2\}$ unmittelbar `(RI)` mit dem Minimumterm $\min(3,b')$ verwendet. |
| 5. Einzelkanal bei $\langle 4,3,4\rangle$, $m=4$ (`A §4.2`, $u=3$) | **trägt** | Bei $m=4$ erzwingen $l\le 7$ und gerades $q$ sofort $q=0$, $\dim P^i=7$ und $s^i=1$, sodass für $0\ne\eta\in D^i\subseteq D_R$ wegen $\mu_\eta Q(A)=u\odot(B_\eta Q(q_X))$ und der charakteristikfreien Quadrikeninjektivität aus S1 §5.1 die Inklusion $\mathcal A^2 B_\eta\subseteq P^i$ auf $10\le 7$ führt. |
| 6. Versteckte Aufrufe von `(DG)`, `(G+)` oder S1 `(7)` | **trägt** | Weder in `Q §1` noch in `A §§2–5` oder ihren transitiven Eingängen (relativ zu B-044 statt der Prosa S1 §§6, 7.2) verbleibt ein direkter oder mittelbarer Aufruf von `(DG)`, `(G+)` oder S1 `(7)`. |

# Gegenlesung „plus zwei ohne Geometrie“ (Leser 2: Antigravity)

Auftrag: `erkundung/story/auftrag-gegenlesung-plus-zwei-ohne-geometrie.md`, Abschnitt „Leser 2“.
Lesestand: Kopf von `main` beim Start bei Commit `a2b915a0fc0371264d5f24557494258e4bef41a7` (`a2b915a`).

**Gegenstand der Prüfung:**
- **Q:** `erkundung/story/chatgpt-plus-zwei-quotient.md`, §1.
- **A:** `erkundung/story/chatgpt-dg-aufrufe.md`, §§2–5.

**Gelesene Dateien (Positivliste aus dem Auftrag):** `CLAUDE.md`, der Auftrag, **Q**, **A**, sowie zur Kontrolle der Eingänge und Definitionen: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (S1), `erkundung/format-npm/antigravity-stapleton-potential.md` (§2.1), `erkundung/format-npm/opus-ch-luecken.md` (§§1–4), `erkundung/format-npm/fable-delta-positiv.md` (§§1–2, 7), `erkundung/format-npm/fable-critical-pairs.md` (§§1–5), `erkundung/format-npm/chatgpt-rt-verschaerfung-l5-l6.md`, `erkundung/format-npm/antigravity-gegenlesung-buendel-1218.md` (Punkt 1) und `erkundung/story/opus-gesamtdarstellung-plus-zwei.md`. Die Antwort von Leser 1 wurde **nicht** gelesen. Alle Urteile gelten relativ zu den im Auftrag als gegeben gesetzten Eingängen (B-044, S1 `(SN)`, `(1)`–`(5)`, `(9)`, `(10)`, `(CH)`/`(CH*)`/`(KZ)`, `(BLOCK)`, `(RT)`/`(RI)`). Ein Projektstatus wird nicht vergeben.

---

## Punkt 1: `(Q1)`, `(Q2)`, Hadamard-Schritt und Zusammensetzung (`Q §1`)

**Urteil: trägt.**

### 1.1 Voraussetzungen und Blockverschwindung
Aus der S1-Normalform gilt $\operatorname{rk} M = \dim P = am + l$, $R^{\oplus a} \subseteq \operatorname{row} M$ nach S1 `(5)` mit Kodimension $(am + l) - aj = l - aw = B_*$, sowie `(SN)`: $q_x B_\eta \ne 0$ für $x \ne 0, \eta \ne 0$ (da $u = A_{x_0}$ koordinatenweise nichtnull ist). Aus `(BLOCK)` zerfällt $G = \mathcal A D^\vee = \bigoplus_\nu G_\nu$ über disjunkte Blöcke $I_\nu$ mit $d_\nu = \dim \mathcal A|_{I_\nu} \ge 1$, $j_\nu = \dim R_\nu = \dim G_\nu \ge 1$, $\sum_\nu j_\nu = j$ und $\sum_\nu (d_\nu - 1) \le \Delta$. Für $N_\nu = \ker(x \mapsto q_x|_{I_\nu}) \subseteq X$ gilt $\operatorname{codim}_X(N_\nu) = d_\nu$, und aus der Brent-Identität $\widehat W(q_x D_y) = x \otimes y$ verschwindet jede Form aus $R_\nu = (\widehat W^*)^{-1}(G_\nu)$ auf $N_\nu \otimes Y$.

### 1.2 Linearer Schnitt `(Q1)`
Sei $\mathcal C$ eine Blockauswahl mit $C = \sum_{\nu \in \mathcal C} d_\nu \le d$ und $S = \sum_{\nu \in \mathcal C} j_\nu > w$.
- Wegen $\dim X = n = d + 1$ gilt $\dim \bigcap_{\nu \in \mathcal C} N_\nu \ge (d + 1) - C \ge 1$; es gibt also einen Nichtnullvektor $x \in \bigcap_{\nu \in \mathcal C} N_\nu$ über $F$ (ohne Körpererweiterung).
- Die lineare Kontraktionsabbildung $R \to Y^*$, $\phi \mapsto \phi(x, \cdot)$, annulliert den $S$-dimensionalen Teilraum $\bigoplus_{\nu \in \mathcal C} R_\nu$, hat also Bilddimension höchstens $j - S$. Der gemeinsame Kern $Y_x \subseteq Y$ hat daher $\dim Y_x \ge m - (j - S) = S - w \ge 1$.
- Auf $V_0 := Fx \otimes Y_x^a \subseteq X \otimes U$ verschwindet jede Form aus $R^{\oplus a}$. Weil $R^{\oplus a} \subseteq \operatorname{row} M$ Kodimension $B_*$ hat, gilt $\operatorname{rk}(M|_{V_0}) \le B_*$.
- Andererseits ist $\eta \mapsto M(x \otimes \eta) = q_x B_\eta$ nach `(SN)` injektiv, also $\operatorname{rk}(M|_{V_0}) = \dim(Y_x^a) = a \dim Y_x \ge a(S - w)$.
- Zusammen ergibt das $B_* \ge a(S - w)$, und mit $B_* = l - aw$ äquivalent $l \ge aS$.

### 1.3 Hadamard-Schritt und `(Q2)`
- **Hadamard-Untergrenze:** Seien $V_1, V_2 \subseteq F^r$ Unterräume der Dimensionen $s, t \ge 1$ mit $v_1 \odot v_2 \ne 0$ für alle $v_1 \in V_1 \setminus \{0\}$, $v_2 \in V_2 \setminus \{0\}$. Ohne Beschränkung der Allgemeinheit sei $s \le t$ (sonst vertausche $V_1, V_2$). Wähle ein festes $v_1 \in V_1 \setminus \{0\}$. Wegen der Nichtnull-Eigenschaft ist $v_2 \mapsto v_1 \odot v_2$ injektiv, also $\dim(v_1 \odot V_2) = t$. Da $s - 1 < s \le t$, existieren $s - 1$ Koordinaten $J \subseteq \{1, \dots, r\}$, auf die $v_1 \odot V_2$ surjektiv projiziert. Wegen $|J| = s - 1 < \dim V_1$ gibt es $v_1' \in V_1 \setminus \{0\}$ mit $v_1'|_J = 0$. Dann hat auch $v_1' \odot V_2$ Dimension $t$ und liegt in $\ker \operatorname{pr}_J$. Daher liegt $(v_1 \odot V_2) \cap (v_1' \odot V_2)$ in $\ker(\operatorname{pr}_J|_{v_1 \odot V_2})$, dessen Dimension genau $t - (s - 1)$ ist. Folglich:
  $$\dim(V_1 \odot V_2) \ge \dim(v_1 \odot V_2 + v_1' \odot V_2) \ge t + t - \big(t - (s - 1)\big) = s + t - 1.$$
  Der Beweis funktioniert über jedem Körper (auch bei $s = 1$, wo $J = \emptyset$ ist, und über endlichen Körpern ohne Erweiterung).
- **Anwendung auf `(Q2)`:** Gilt $C = \sum_\nu d_\nu \le d$ über **alle** Blöcke, hat $N = \bigcap_\nu N_\nu$ Dimension $h_N \ge d + 1 - C \ge 1$. Auf dem festen Raum $N \otimes U$ verschwindet ganz $R^{\oplus a}$, sodass $\operatorname{rk}(M|_{N \otimes U}) \le B_*$. Das Bild von $M|_{N \otimes U}$ ist $q_N \odot B$. Implizit (unmittelbar aus `(SN)` wegen $B \ne 0$) ist $x \mapsto q_x$ auf $N$ injektiv, also $\dim q_N = h_N \ge 1$; ferner ist $\dim B = am \ge 1$, und `(SN)` sichert die Nichtnull-Eigenschaft für $q_N$ und $B$. Der Hadamard-Schritt liefert
  $$B_* \ge \dim(q_N \odot B) \ge am + h_N - 1 \ge am + d - C,$$
  und mit $B_* = am + l - aj$ äquivalent $l \ge aj + d - C$.

### 1.4 Fallunterscheidung in der Zusammensetzung
Voraussetzungen: $j > 0$, $0 \le \Delta \le d - 1$, $w < d - \Delta$. Wegen $j > 0$ gibt es mindestens einen Block ($M := \#\{\nu\} \ge 1$).
- **Fall 1 ($\sum_{\nu=1}^M d_\nu = C \le d$):** Es gilt $C = M + \sum_{\nu=1}^M (d_\nu - 1) \le M + \Delta \le j + \Delta$ (da jedes $j_\nu \ge 1$). `(Q2)` liefert $l \ge aj + d - (j + \Delta) = d - \Delta + (a - 1)j$.
- **Fall 2 ($\sum_{\nu=1}^M d_\nu > d$):** Ordne die Blöcke nach wachsenden $d_\nu$ und wähle das längste Anfangsstück der Länge $t$ mit $\sum_{i=1}^t d_i \le d$. Da die Gesamtsumme $> d$ ist, existiert der Block $t + 1$, und es gilt
  $$d + 1 \le \sum_{i=1}^{t+1} d_i = (t + 1) + \sum_{i=1}^{t+1} (d_i - 1) \le t + 1 + \Delta \implies t \ge d - \Delta.$$
  Wegen $\Delta \le d - 1$ folgt damit zugleich $t \ge 1$ (das Anfangsstück ist automatisch nichtleer). Wegen $j_i \ge 1$ ist $S = \sum_{i=1}^t j_i \ge t \ge d - \Delta > w$. `(Q1)` liefert $l \ge aS \ge a(d - \Delta)$.
- Beide Fälle zusammen ergeben exakt $l \ge \min\{a(d - \Delta),\, d - \Delta + (a - 1)j\}$. Monotonie in $\Delta$ erlaubt unverändert die Ersetzung von $\Delta$ durch jede obere Schranke $\sigma_w \ge \Delta$ mit $\sigma_w \le d - 1$ und $w < d - \sigma_w$.

---

## Punkt 2: `(T)` — Blockträger, voll getragener Vektor und $k_\nu \ge 1$ (`A §2`)

**Urteil: trägt.**

### 2.1 Verstärktes `(RT)` in allgemeiner Fassung
Sei $I \subseteq \{1, \dots, r\}$ (etwa eine Vereinigung von Blöcken) mit linker Auswertungsdimension $c = \dim(\mathcal A|_I) \le d$, und sei $r_I = \operatorname{rk}\operatorname{pr}_I B$. Setze $t = \min(d - c,\, am - r_I) \ge 0$. Da die Koordinatenfunktionale $B^*$ aufspannen ($\dim B = am$), gibt es $t$ Koordinaten außerhalb von $I$, deren Einschränkungen auf $B$ modulo den Funktionalen aus $I$ unabhängig sind. Für die erweiterte Menge $I'$ gilt $\operatorname{rk}\operatorname{pr}_{I'} B = r_I + t = \min(am,\, r_I + d - c)$ und $\dim(\mathcal A|_{I'}) \le c + t \le d < n = \dim X$. Es existiert also $x \in X \setminus \{0\}$ mit $q_x|_{I'} = 0$. Fables `(RT)` (Schritt 1 auf $I'$) liefert $\rho \ge \operatorname{rk} F_x \ge \operatorname{rk}\operatorname{pr}_{I'} B = \min(am,\, r_I + d - c)$. Ist $am > \rho$, kann das Minimum nicht $am$ sein, also $r_I \le (\rho - d) + c = u + c$. Schritt 2 von `(RT)` (gültig für jede Teilmenge $I$) gibt $a\,k(I) \le r_I \le u + c$.

Für einen einzelnen Block $I_\nu$ bei $u = 0$ ($\rho = d$) ist sowohl $am \ge 2(d + 1) > d = \rho$ als auch (nach Punkt 3) $d_\nu \le d$ erfüllt; es folgt $a k_\nu \le d_\nu$.

### 2.2 Existenz des voll getragenen Vektors und $d_\nu \le j_\nu$
In `(BLOCK)` zerlegen die Blöcke $I_\nu$ die Trägermenge $S = \operatorname{supp}(G) = \operatorname{supp}(D^\vee)$ (Gleichheit wegen $1 \in \mathcal A$, also $D^\vee \subseteq \mathcal A D^\vee = G$). Für jede Koordinate $t \in I_\nu \subseteq \operatorname{supp}(D^\vee)$ ist $H_t := \{v \in D^\vee : v_t = 0\}$ daher eine **echte** Hyperebene in $D^\vee$. Weil $F = K(z_1, \dots, z_a)$ mit $a \ge 2$ ein unendlicher Körper ist (unabhängig davon, ob $K$ endlich ist), ist $D^\vee$ nicht die endliche Vereinigung $\bigcup_{t \in I_\nu} H_t$. Es existiert also ein Vektor $v \in D^\vee$ mit $v_t \ne 0$ für alle $t \in I_\nu$.

Für jedes $x \in X$ liegt $q_x v$ in $\mathcal A D^\vee = G$. Anwendung des Stabilisatorprojektors $1_{I_\nu} \in \operatorname{Stab}(G)$ schickt $q_x v$ nach $G_\nu = 1_{I_\nu} G$; auf $I_\nu$ entsteht $(q_x|_{I_\nu}) \odot (v|_{I_\nu})$. Da $v|_{I_\nu}$ keine Nullkoordinate hat, ist diese Multiplikation injektiv, also $j_\nu = \dim G_\nu \ge \dim(\mathcal A|_{I_\nu}) = d_\nu$. *(Bemerkung: $j_\nu \ge d_\nu$ folgt alternativ auch direkt aus Mirandola–Zémor Satz 3.3 in `(BLOCK)`, $\dim G_\nu \ge d_\nu + \dim D_\nu - 1 \ge d_\nu$. Die Argumentation in `A §2` kommt für $d_\nu \le j_\nu$ sogar ohne Satz 3.3 aus.)*

### 2.3 Übergang von Blockträgern zu `(T)` und „jeder aktive Block hat $k_\nu \ge 1$“
- **Trägerbedingungen über $K$:** Weil $I_\nu \subseteq \{1, \dots, r\}$ eine feste endliche Indexmenge ist und die Diagonalmatrix $\operatorname{diag}(u)$ in $\widehat W^* = \operatorname{diag}(u) W_0^*$ invertierbar ist ($u_t \in F^\times$ für alle $t$), gilt für $\phi \in (X_F \otimes Y_F)^*$:
  $$\widehat W^* \phi \in F^{I_\nu} \iff \phi(O_t) = 0 \ \forall t \notin I_\nu \iff \phi \in H_0(I_\nu) \otimes_K F.$$
  Folglich liegt $R_\nu = (\widehat W^*)^{-1}(G_\nu)$ in $H_0(I_\nu) \otimes_K F$, und sein rechter Träger $\Psi_\nu \subseteq Y_F^*$ liegt in $U_\nu^* \otimes_K F$ (wo $U_\nu^* \subseteq Y_K^*$ der rechte Träger von $H_0(I_\nu)$ der Dimension $k_\nu = k(I_\nu)$ ist).
- **$k_\nu \ge 1$ für jeden aktiven Block:** Jeder Block $I_\nu$ der Partition von $S = \operatorname{supp}(G)$ hat $G_\nu = 1_{I_\nu} G \ne 0$, also wegen Injektivität von $\widehat W^*$ auch $R_\nu \ne 0$. Eine Nichtnull-Bilinearform $\phi \in R_\nu \subseteq (X_F \otimes Y_F)^*$ besitzt ein Paar $(x, y) \in X_F \times Y_F$ mit $\phi(x \otimes y) \ne 0$, also eine nichttriviale Kontraktion $\phi(x, \cdot) \in \Psi_\nu$. Somit $\dim_F \Psi_\nu \ge 1$, und wegen $\Psi_\nu \subseteq U_\nu^* \otimes_K F$ folgt $k_\nu = \dim_F(U_\nu^* \otimes_K F) \ge 1$.
- **Herleitung von `(T)` bei $u = 0$:** Aus $R = \bigoplus_\nu R_\nu$ folgt $\Psi = \sum_\nu \Psi_\nu \subseteq (\sum_\nu U_\nu^*) \otimes_K F$, also $\psi = \dim_F \Psi \le \sum_\nu k_\nu$. Damit:
  1. $a\psi \le a \sum_\nu k_\nu \le \sum_\nu d_\nu \le \sum_\nu j_\nu = j$.
  2. Aus $a k_\nu \le d_\nu$ und $k_\nu \ge 1$ folgt für jeden aktiven Block $(a - 1)k_\nu = a k_\nu - k_\nu \le d_\nu - 1$ (insbesondere ist bei $u = 0$ jeder aktive Block ein Ausnahmeblock mit $d_\nu \ge a \ge 2$). Summation über alle aktiven Blöcke ergibt mit `(BLOCK)`:
     $$(a - 1)\psi \le \sum_\nu (a - 1)k_\nu \le \sum_\nu (d_\nu - 1) \le \Delta \le \sigma.$$
  3. Da $j \ge 1$ (aus der ersten Ungleichung von `(C)` wegen $m \ge d + 1$), existiert mindestens ein aktiver Block $\nu_0$, und es gilt $\sigma \ge \Delta \ge d_{\nu_0} - 1 \ge (a - 1)k_{\nu_0} \ge a - 1 \ge 1$.
- **Schluss auf `(R)`:** Mit $b' = a(m - \psi) = am - a\psi \ge am - j$ ergibt `(RI)` im Fall $b' \ge d$:
  $$am + l - aj = B_* \ge b' + \min(d, b') = b' + d \ge am - j + d \iff l \ge d + (a - 1)j.$$

---

## Punkt 3: `(C)` und $\Delta \le \sigma \le d - 1$ in allen Formaten (`A §2`)

**Urteil: trägt.**

Geprüft wird die Länge $r = (n + p)m + d$ ($e = d$) für alle $d = n - 1 \ge 3$, $a = p - 1 \ge 2$, $m \ge d + 1$.
1. **Erste Ungleichung von `(C)`:** Nach Definition ist $\sigma = \sigma_w = w - h + d^2 = j - m - h + d^2$, und nach S1 `(4)` mit $e = d$ gilt $\dim D^\vee \ge m - d^2 + h$, also $\sigma \ge j - \dim D^\vee = \Delta \ge 0$. Das Sternbudget S1 `(2)` liefert $h \ge (d - 1)(d + u) + \delta + H(q)$ mit $H(q) = (d - 2)q/2$ für $d \ge 4$ und (aus dem verschärften Stern $h \ge 2\rho + \delta + t$ mit ganzzahligem $t \ge q/2$ aus S1 §4.1) $H(q) = \lceil q/2 \rceil$ für $d = 3$. Einsetzen ergibt exakt
   $$j = m - d^2 + h + \sigma \ge m - d + (d - 1)u + \delta + H(q) + \sigma.$$
   Wegen $m \ge d + 1$ und $u, \delta, H(q), \sigma \ge 0$ folgt daraus unmittelbar $j \ge 1$. *(Redaktionelle Randnotiz: `A §2` Z. 46 setzt „Insbesondere ist $j \ge 1$“ hinter den Satz zu S1 `(1),(10)`; sachlich ergibt es sich direkt aus der ersten Ungleichung von `(C)` und $m \ge d + 1$.)*
2. **Zweite Ungleichung von `(C)`:** Wegen $m \ge d + 1 > d$ greift `(CH)` aus `fable-delta-positiv.md` §7: $(a - 1)B_* \ge ad - \rho$. Einsetzen von $B_* = d + u + q - aw$ und $\rho = d + u$ liefert $a(a - 1)w \le au + (a - 1)q$, also $w \le \frac{u}{a - 1} + \frac{q}{a}$.
3. **Dritte Ungleichung von `(C)`:** Kombination von $w \ge -d + (d - 1)u + \delta + H(q) + \sigma$ mit $w \le \frac{u}{a - 1} + \frac{q}{a}$ ergibt exakt
   $$\delta + \sigma + \left(d - 1 - \frac{1}{a - 1}\right)u + H(q) - \frac{q}{a} \le d.$$
4. **Kontrolle $\Delta \le \sigma \le d - 1$:**
   - Für alle $d \ge 3, a \ge 2$ ist der $u$-Koeffizient $d - 1 - \frac{1}{a - 1} \ge 2 - 1 = 1 > 0$.
   - Ebenso ist $H(q) - \frac{q}{a} \ge 0$ für alle $q \ge 0$: bei $d \ge 4$ gilt $\frac{d - 2}{2} - \frac{1}{a} \ge 1 - \frac{1}{2} = \frac{1}{2} > 0$, bei $d = 3$ gilt $\lceil q/2 \rceil - \frac{q}{a} \ge \frac{q}{2} - \frac{q}{2} = 0$.
   - Aus `(C)` folgt daher $\sigma \le d$.
   - Wäre $\sigma = d$, müssten alle übrigen nichtnegativen Summanden verschwinden, insbesondere $u = 0$ (wegen positivem Koeffizienten) und $\delta = 0$. Dann gibt S1 `(1)` $k = \rho = d$, und wegen $a \ge 2, m \ge d + 1$ gilt $s = am - d \ge 2(d + 1) - d = d + 2 \ge 5 \ge 2$. S1 `(10)` verlangt aber $k \ge 2d - 1 > d$ (da $d \ge 3$), Widerspruch.
   - Da $\sigma$ ganzzahlig ist, folgt $\Delta \le \sigma \le d - 1$ in sämtlichen Formaten (auch ohne die Einschränkung $a \le d$). Folglich hat kein Block $d_\nu = n = d + 1$, denn schon ein solcher Block verbrauchte $d_\nu - 1 = d$ im Blockbudget `(BLOCK)`.

---

## Punkt 4: Alle Fälle $b' \ge d$ vor `(R)` (und vollständige Fallarithmetik in `A §§3–4`)

**Urteil: trägt.**

### 4.1 Gemeinsamer Beweis für $n \ge 5$ (`A §3`: $d \ge 4, a \ge 2, m \ge d + 1$)
- **Kneser-Kette und `(E)`:** Im Gegenfall $\sigma < d - l/a$ ist $\sigma \le d - 1$ (da $l \ge d \ge 1$), $w \le l/a < d - \sigma$ (wegen $B_* \ge 0$), $j \ge 1$ (aus `(C)`), und der zweite Zweig von `Q §1` erfüllt
  $$(d - \sigma + (a - 1)j) - l \ge (a - 1) + (a - 2)\sigma + \big((a - 1)(d - 1) - 1\big)u + (a - 1)\delta + \left((a - 1)\frac{d - 2}{2} - 1\right)q \ge 1 > 0.$$
  Somit gilt $\sigma \ge d - l/a$ rein aus `Q §1`, S1 `(1),(2),(4),(5)` und `(BLOCK)`. Einsetzen in `(C)` liefert exakt `(E)`:
  $$\delta + \left(d - 1 - \frac{1}{a - 1} - \frac{1}{a}\right)u + \left(\frac{d - 2}{2} - \frac{2}{a}\right)q \le \frac{d}{a}.$$
- **Erzwingung von $u = 0$ und $\delta \ge 1$:** Der $q$-Koeffizient ist für alle $d \ge 4, a \ge 2$ nichtnegativ ($\ge 1 - 1 = 0$). Für $a \ge 3$ ist der $u$-Koeffizient mindestens $d - \frac{11}{6}$, und $(d - \frac{11}{6}) - \frac{d}{3} = \frac{4d - 11}{6} \ge \frac{5}{6} > 0$, also $u = 0$. Für $a = 2, d \ge 6$ gilt $(d - \frac{5}{2}) - \frac{d}{2} = \frac{d - 5}{2} \ge \frac{1}{2} > 0$, also $u = 0$. Für $a = 2, d = 4$ lautet `(E)` $\delta + \frac{3}{2}u \le 2$; für $a = 2, d = 5$ lautet `(E)` $\delta + \frac{5}{2}u + \frac{1}{2}q \le \frac{5}{2}$. In beiden Fällen erzwingt $u \ge 1$ exakt $u = 1, \delta = 0$, also $k = d + 1 < 2d - 1$ bei $s = 2m - d - 1 \ge d + 1 \ge 5 \ge 2$, gegen S1 `(10)`. Schließlich erzwingt $\delta = 0$ bei $u = 0$ wieder $k = d < 2d - 1$ bei $s = am - d \ge 6 \ge 2$. Also stets $u = 0$, $\rho = d < am$, $\delta \ge 1$, und `(T)` greift.
- **Prüfung aller Fälle $b' \ge d$ vor `(R)`:**
  1. **$a \ge 3$:** Es gilt $a\big(\frac{d - 2}{2} - \frac{1}{a}\big) = \frac{a(d - 2)}{2} - 1 \ge 2$. Aus `(C)` mit $u = 0, \delta \ge 1$ folgt $2\frac{q}{a} \le \big(\frac{d - 2}{2} - \frac{1}{a}\big)q \le d - 1$, also $w \le \frac{q}{a} \le \frac{d - 1}{2}$. Mit `(T)` ($a\psi \le j$) ist
     $$b' \ge am - j = (a - 1)m - w \ge 2(d + 1) - \frac{d - 1}{2} = \frac{3d + 5}{2} > d.$$
  2. **$a = 2, w \le 1$:** $b' \ge am - j = m - w \ge (d + 1) - 1 = d$.
  3. **$a = 2, w \ge 2$:** Aus $2 \le w \le q/2$ folgt $q \ge 4$. Einsetzen von $u = 0, \delta \ge 1, a = 2, q \ge 4$ in `(C)` liefert $\sigma \le d - 1 - \frac{d - 3}{2}q \le d - 1 - 2(d - 3) = 5 - d \le 1$ (für $d \ge 6$ bereits $< 0$; für $d = 5$ im Widerspruch zu $\sigma \ge 1$). Aus `(T)` folgt $\psi = (a - 1)\psi \le \Delta \le \sigma \le 1$, also
     $$b' = 2(m - \psi) \ge 2(m - 1) \ge 2d > d.$$
- **Schlusswiderspruch:** `(R)` liefert $l \ge d + (a - 1)j$. Aus `(C)` mit $u = 0, d \ge 4$ gilt $H(q) = \frac{d - 2}{2}q \ge q$, also $j \ge m - d + \delta + H(q) + \sigma \ge 1 + 1 + q + 1 > q$, daher $l = d + q < d + j \le d + (a - 1)j$.

### 4.2 Viererformat `A §4.1` ($d = a = 3, m \ge 4$)
- **Kneser-Kette:** Im Gegenfall $\sigma < 3 - l/3$ ist $\sigma \le 1 \le d - 1$, $w \le l/3 < 3 - \sigma$, $j \ge m - 3 \ge 1$, und
  $$(3 - \sigma + 2j) - l \ge 2m - 6 + \sigma + 3u + 2\delta + (2\lceil q/2 \rceil - q) \ge 2 > 0$$
  für $m \ge 4$. Mit `Q §1` folgt $3\sigma \ge 9 - l$.
- **Reduktion auf $u = 0$:** `(C)` lautet $\frac{3}{2}u + \delta + \sigma + \lceil q/2 \rceil - \frac{q}{3} \le 3$.
  - $u \ge 2$ erzwingt $u = 2, \delta = \sigma = q = 0$ (da $\lceil q/2 \rceil - q/3 \ge q/6$), also $l = 5 < 9$, gegen $3\sigma \ge 9 - l$.
  - $u = 1$: Wäre $\delta = 0$, folgte $k = 4 < 5$ und $s = 3m - 4 \ge 8 \ge 2$, gegen `(10)`. Also $\delta \ge 1$, mithin $\sigma + \lceil q/2 \rceil - \frac{q}{3} \le \frac{1}{2}$, was $\sigma = 0$ und $q \in \{0, 2\}$ erzwingt (bei $q = 1$: $2/3 > 1/2$; bei $q = 3$: $1 > 1/2$; bei $q \ge 4$: $\ge q/6 \ge 2/3$). Dann $l = 4 + q \le 6 < 9$, gegen $3\sigma \ge 9 - l$.
- **Fall $u = 0$ und Prüfung $b' \ge d$ vor `(R)`:** Wegen `(10)` ist $\delta \ge 1$, und `(T)` greift. Aus `(C)` folgt $\frac{q}{6} \le \lceil q/2 \rceil - \frac{q}{3} \le 3 - \delta - \sigma \le 2$ (sogar $\le 1$ wegen $\sigma \ge 1$), also $q \le 12$ und $w \le \frac{q}{3} \le 4$. Mit `(T)` ($3\psi \le j$) gilt
  $$b' \ge 3m - j = 2m - w \ge 8 - 4 = 4 > 3 = d.$$
  `(R)` gibt $l \ge 3 + 2j$, während `(C)` $2j \ge 2(m - 3 + \delta + \sigma) + 2\lceil q/2 \rceil \ge 6 + q > q$ liefert, Widerspruch zu $l = 3 + q$.

### 4.3 Viererformat `A §4.2` ($d = 3, a = 2, m \ge 4$)
Aus `(C)` gilt $\delta + \sigma + u + (\lceil q/2 \rceil - q/2) \le 3$ und $w \ge -3 + 2u + \delta + \lceil q/2 \rceil + \sigma$, insbesondere $0 \le u \le 3$, $\Delta \le \sigma \le 2$ (Punkt 3), $am = 2m \ge 8 > 6 \ge \rho$ sowie
$$B_* = 3 + u + q - 2w \le 9 - 3u - 2(\delta + \sigma) - (2\lceil q/2 \rceil - q) \le 9 - 3u - 2(\delta + \sigma).$$
- **$u = 0$ (Prüfung $b' \ge d$ vor `(R)`):** Nach `(10)` ist $\delta \ge 1$, nach `(T)` gelten $2\psi \le j$, $\psi \le \sigma \le 2$ und $\sigma \ge 1$. Daraus folgt $b' = 2(m - \psi) \ge 2(m - 2) \ge 4 > 3 = d$, sodass `(R)` $l \ge 3 + j$ erzwingt. Wegen $P \subseteq \mathcal K$ (S1 §3) gilt $l \le m + e = m + 3$, also $q \le m$. Aus `(C)` ist $j \ge m - 3 + 1 + \lceil q/2 \rceil + 1 = m - 1 + \lceil q/2 \rceil$. Für alle $0 \le q \le m$ und $m \ge 4$ gilt $(m - 1 + \lceil q/2 \rceil) - q = m - 1 - \lfloor q/2 \rfloor \ge \lceil m/2 \rceil - 1 \ge 1 > 0$, also $j > q$, Widerspruch zu $l = 3 + q \ge 3 + j$.
- **$u = 1$ (direktes `(RI)`, kein `(R)`):** Nach `(10)` ist $\delta \ge 1$ (sonst $k = 4 < 5, s = 2m - 4 \ge 4 \ge 2$), also $\sigma \le 1$ und $\Delta \le 1$. Hätte der gemeinsame gewöhnliche rechte Träger Dimension $\ge 2$, lieferten ein oder zwei gewöhnliche Blöcke eine Vereinigung $I$ mit $c \le 2 \le d$ und $k(I) \ge 2$, entgegen dem verschärften `(RT)` $2k(I) \le 1 + c \le 3$. Wegen $\Delta \le 1$ existiert höchstens ein Zweierblock $E$ ($d_E = 2$), ebenfalls mit $2k_E \le 1 + 2 = 3 \implies k_E \le 1$. Somit $\psi \le 2$, $b' = 2(m - \psi) \ge 4 \ge 3$, und `(RI)` verlangt $B_* \ge 4 + 3 = 7$, gegen $B_* \le 4 - 2\sigma \le 4$.
- **$u = 2$ (direktes `(RI)`, kein `(R)`):** Es gilt $\delta + \sigma \le 1$ und $B_* \le 3 - 2(\delta + \sigma) \le 3$. Mit $\rho = 5, \kappa = \lfloor 5/2 \rfloor = 2 \le d - 1$ hat der gemeinsame gewöhnliche rechte Träger nach `(RT)` Dimension höchstens $2$ (sonst verletzten höchstens drei gewöhnliche Blöcke $2k(I) \le 5$). Wegen $\Delta \le 1$ gibt es höchstens einen Zweierblock $E$ ($k_E \le 2$). Hat er $k_E = 2$, muss jeder gewöhnliche Blockträger in $U_E^*$ liegen, da sonst die Vereinigung mit $E$ linke Kosten $c \le 3 = d$ und rechten Rang $\ge 3$ hätte, entgegen `(RT)` ($2 \cdot 3 \le 5$). Hat er $k_E \le 1$, ist die Summe ohnehin höchstens $1 + 2 = 3$. In allen Fällen gilt $\psi \le 3$, also $b' = 2(m - \psi) \ge 2$. Hier ist bei $m = 4, \psi = 3$ zwar $b' = 2 < d = 3$, doch wird nicht `(R)`, sondern unmittelbar `(RI)` angewandt: $B_* \ge b' + \min(3, b') \ge 2 + 2 = 4 > 3$.
- **$u = 3$:** Siehe Punkt 5.

### 4.4 Kontrollrechnung (Rechenblock)
Ein kurzes Python-Skript (Laufzeit unter einer Sekunde) hat symbolisch/exakt mit `fractions.Fraction` und ganzzahliger Profilaufzählung überprüft:
1. `(C)` und $\sigma \le d - 1$ für $3 \le d \le 40, 2 \le a \le 40, 0 \le q < 100$.
2. Kneser-Kette, `(E)`, Ausschluss von $u \ge 1$ sowie alle ganzzahligen zulässigen Tupel $(\delta, \sigma, q, w)$ bei $u = 0, m = d + 1$ in `A §3` für $4 \le d \le 29, 2 \le a \le 29$ (insbesondere alle drei $b' \ge d$-Zweige und $l < d + (a - 1)j$).
3. Vollständige Profilaufzählung für `A §4.1` ($d = a = 3$) und `A §4.2` ($d = 3, a = 2$, $m \in \{4, 5, 10\}$) inkl. Eindeutigkeit von $q = 0$ bei $m = 4, u = 3$.
4. Umorientierung `A §5` für $4 \le n \le 29, n < p \le 49, n \le m \le 39$.
Keine Abweichung.

---

## Punkt 5: Einzelkanal bei $\langle 4,3,4\rangle$, $m = 4$ (`A §4.2`, $u = 3$)

**Urteil: trägt.**

1. **Profil und Kanalzerlegung:** Bei $d = 3, a = 2, u = 3$ verlangt `(C)` $\delta + \sigma + (\lceil q/2 \rceil - q/2) \le 0$, also $\delta = \sigma = 0$ und gerades $q$. Die untere und die obere Schranke für $w$ aus `(C)` fallen bei $w = 3 + q/2$ zusammen, sodass $B_* = (6 + q) - 2(3 + q/2) = 0$. Aus S1 `(1)` folgt $k = \rho = 6$. Nach `(KZ) 5` (`fable-delta-positiv.md` §2) ist wegen $t' = B_* = 0$ zunächst $\iota = 0$, $P = P^1 \oplus P^2$, $D_R = D^1 \oplus D^2$, und die beiden Kanäle sind isomorph unter $M^1(\zeta) \mapsto M^2(\zeta)$ (was $B^1$ auf $B^2$ abbildet und mit Multiplikation durch $q_x$ vertauscht). Daher gilt für jeden Kanal $i \in \{1, 2\}$:
   $$k^i = \frac{k}{2} = 3, \qquad s^i = \dim D^i = m - 3, \qquad \mathcal A B(D^i) \subseteq B^i, \qquad \dim B^i = m, \qquad \dim P^i = \frac{\dim P}{2} = m + 3 + \frac{q}{2} = j.$$
2. **Fall $m \ge 5$:** Hier ist $s^i \ge 2$. Da $D^i \subseteq D_R$ und $\mathcal A B(D^i) \subseteq B^i$, liefert die Unterraumfassung von S1 §5.2 (`antigravity-gegenlesung-buendel-1218.md`, Punkt 1) $m = \dim B^i \ge \dim \mathcal A B(D^i) \ge s^i + 2d - 1 = m + 2$, Widerspruch.
3. **Fall $m = 4$ ($\langle 4,3,4\rangle$, Länge $r = 31$):**
   - Aus $P \subseteq \mathcal K$ (S1 §3) folgt $l \le m + e = 4 + 3 = 7$. Zusammen mit $l = 6 + q$ und geradem $q$ erzwingt das $q = 0$, also $\dim P^i = 7$ und $s^i = 1$.
   - Wähle $0 \ne \eta \in D^i \subseteq D_R$. Aus $\mathcal A B_\eta \subseteq B^i$ folgt nach erneuter Multiplikation mit $\mathcal A$:
     $$\mathcal A^2 B_\eta = \mathcal A(\mathcal A B_\eta) \subseteq \mathcal A B^i = P^i.$$
   - **Gewichtung:** In S1 §3 und §5.1 gilt $q_x = A_x / u$ und $\mu_\eta = B_\eta / u$ mit $u = A_{x_0} \in (F^\times)^r$. Für jedes homogene quadratische Polynom $Q \in \operatorname{Sym}^2(X_F)$ (vom Grad $2$) gilt daher koordinatenweise
     $$\mu_\eta \odot Q(A) = \frac{B_\eta}{u} \odot \big(u^2 \odot Q(q_X)\big) = u \odot \big(B_\eta \odot Q(q_X)\big).$$
     Die beiden gewichteten Auswertungsabbildungen $\operatorname{Sym}^2(X_F) \to F^r$ unterscheiden sich also exakt um die invertierbare Diagonaltransformation $\operatorname{diag}(u)$ mit S1s Normalisierungsvektor $u$.
   - **Injektivität in jeder Charakteristik (einschließlich Charakteristik $2$):** S1 §5.1 setzt nur $0 \ne \eta \in D_R$ voraus (keine Bedingung an $e$ oder $s \ge 2$; für $\eta \in D^i$ ist $E_\eta : X \to U$ nach `(SN)` injektiv, sogar bereits $\pi_i E_\eta : X \to Y$). Aus $\mu_\eta Q(A) = 0$ folgt koordinatenweise $(\partial_i \mu_\eta) Q(A) = 0$ (ohne Differentiation von $Q$), mit S1 `(9)` also $(T + T^T)(\pi_i E_\eta)^T = 0$ und wegen Surjektivität von $(\pi_i E_\eta)^T$ schließlich $T + T^T = 0$. In Charakteristik $\ne 2$ ist damit $Q = 0$. In Charakteristik $2$ verbleibt eine reine Quadratsumme $Q(\xi) = \sum_j c_j \xi_j^2$, die additiv ist und quadratisch skaliert; weil die aktiven linken Linearformen $\ell_t = \alpha_t(\cdot P_0)$ ($t \in \operatorname{supp} \mu_\eta$) nach `(SN)` den Raum $X_F^*$ aufspannen und $Q(\ell_t) = 0$ erfüllen, verschwindet $Q$ auf ganz $X_F^*$, insbesondere auf der dualen Basis (ohne Wurzelziehen). Somit ist $Q \mapsto B_\eta \odot Q(q_X)$ injektiv.
   - **Dimensionswiderspruch:** Das Bild von $\operatorname{Sym}^2(X_F)$ unter $Q \mapsto B_\eta \odot Q(q_X)$ ist genau $\mathcal A^2 B_\eta$. Für $n = \dim X_F = 4$ gilt daher
     $$10 = \binom{5}{2} = \dim_F \operatorname{Sym}^2(X_F) = \dim_F(\mathcal A^2 B_\eta) \le \dim_F P^i = 7,$$
     Widerspruch.

---

## Punkt 6: Versteckte Aufrufe von `(DG)`, `(G+)` oder S1 `(7)`

**Urteil: trägt (kein versteckter Aufruf im neuen Pfad `Q §1` + `A §§2–5`, relativ zu B-044).**

Vollständige Abhängigkeitsprüfung des neuen Pfades für $R_K(\langle n, p, m \rangle) \ge (n + p)m + n$ ($n \ge 4, p \ge 3, m \ge n$):

1. **Kürzere Längen und Umorientierung (`A §5`):** Für $p \le n$ werden kürzere Längen $r \le (n + p)m + n - 2$ durch **B-044** ausgeschlossen; für $p > n$ deckt B-044 die Zielschranke selbst ab:
   - Bei $n < p \le m$ liefert B-044 auf $\langle p, n, m \rangle$ ($4 \le p \le m, n \ge 3$) die Schranke $(p + n)m + p - 1 \ge (n + p)m + n$.
   - Bei $p > m$ liefert B-044 auf $\langle m, n, p \rangle$ ($4 \le m \le p, n \ge 3$) die Schranke $(m + n)p + m - 1 = (n + p)m + n + n(p - m - 1) + (m - 1) > (n + p)m + n$.
   Wichtig als Abgrenzung: B-044 (in Lean auf `stufe17`, vgl. `opus-gesamtdarstellung-plus-zwei.md` R0/R2) umgeht S1 `(7)` bereits über `(7w)` und `coupling_bound`. Ein Rückgriff auf die ursprüngliche Prosa S1 §§6, 7.2 ist nicht nötig und erfolgt im neuen Pfad nicht.
2. **Eingänge aus S1:** Benutzt werden ausschließlich S1 §3 (Normalform, $l \le m + e$), `(SN)`, `(1)`, `(2)` (inkl. verschärftem Stern bei $d = 3$), `(3)`, `(4)`, `(5)`, `(9)`, §5.1 (gewichtete Quadrikeninjektivität) und `(10)`/§5.2 (Zweikernbarriere). Alle diese Bausteine sind reine lineare Algebra bzw. Differentiation im Funktionenkörper $F$; keiner ruft `(DG)`, `(G+)` oder S1 `(7)` auf.
3. **`(KZ)`, `(CH)` und `(CH*)`:** `(KZ)` (`fable-delta-positiv.md` §2) nutzt nur S1 `(5)`, `(SN)` und S1 `(1)` im Einzelkanal; `(CH)` ist `(KZ) 4`; `(CH*)` kombiniert nur S1 `(2)`, `(4)` und `(CH)`. Kein Geometrie-Aufruf.
4. **`(BLOCK)` und `(Q1)`/`(Q2)`:** `(BLOCK)` beruht auf Mirandola–Zémor Lemma 2.7/2.10 und Satz 3.3 (linearer Kneser-Satz über beliebigem Körper). `Q §1` ersetzt den geometrischen Schritt 4 von `(K-DG)` vollständig durch `(Q1)`/`(Q2)` und den Hadamard-Schritt. Die daraus abgeleitete Kneser-Kette in `A §3` (Neon §2.1.2) und `A §4.1` (`opus-ch-luecken.md` §1) nutzt nur `(Q1)`/`(Q2)`, S1 `(1),(2),(4),(5)` und `(BLOCK)` — nicht `(G+)` und nicht `(K-P+)`.
5. **Verstärktes `(RT)`, `(T)` und `(RI)`:** `A §2` übernimmt aus `chatgpt-rt-verschaerfung-l5-l6.md` **nur** die elementare Koordinatenerweiterung (§1 dort) und das Blockargument, **nicht** aber den alten `(G+)`-Eingang aus dem Einleitungsteil jener Datei (Z. 25 dort, der $w \le 1 - a$ und $\Delta < d$ aus S2 `(G+)` bezog): Im neuen Pfad liefert `(C)` + S1 `(10)` die globale Schranke $\Delta \le \sigma \le d - 1$, und $b' \ge d$ kommt ausschließlich aus `(C)` + `(T)`.
6. **Nicht mehr benötigte Altbausteine:** Im neuen Pfad entfallen neben `(DG)`, `(G+)` und S1 `(7)` auch S2 `(12+)`, `(Q-out)`, `(P+)`, `(K-P+)`, Schur-Filter, `(HK+)`/`(P-sub)`/`(Q-inner)`, S1 §7.3/§7.4, sämtliche Schwellen $m_0$ und Restlisten sowie Peng–Wu für $\langle 4,3,4\rangle \ge 32$ und $\langle 4,4,4\rangle \ge 36$.

---

## Grenzen und Offenlegung

- Eine Sitzung, kein Subagent, keine Fremdmodell-Anfrage, kein Lean. Ein kurzer Python-Rechenblock zur Kontrolle der Fallarithmetik (unter einer Sekunde, nicht ins Repo gelegt).
- Die Antwort von Leser 1 wurde nicht gelesen; auch `STATUS.md`, `LOG.md`, `PROTOKOLL.md` und `pruefvermerke/` blieben unberührt.
- Ins Projektgedächtnis wurden keine Prüfurteile, Befunde oder Zwischenstände geschrieben, und es wurde nichts dergleichen eingeblendet.
- Die Gegenlesung prüft die Schlüssigkeit von `Q §1` und `A §§2–5` relativ zu den im Auftrag als gegeben gesetzten Eingängen (insbesondere B-044, S1 `(SN)`/`(5)`/`(9)`/`(10)`, `(CH)`/`(KZ)`, `(BLOCK)`, `(RT)`/`(RI)`). Für die Formalisierung in Lean bleiben die nicht-geometrischen, noch nicht formalisierten Bausteine — insbesondere Mirandola–Zémor Satz 3.3 (`(BLOCK)`), `(KZ)`/`(CH)` und `(RT)`/`(RI)` — eigenständig zu bauen.
