Außerhalb der Stufen, ungeprüft, kein Status.

| Punkt | Urteil | Begründung in einem Satz |
|---|---|---|
| 1. Neuer Filter `(RT)` und `(RI)` (`fable-critical-pairs.md` §§5.1–5.4) | **trägt mit Lücke (Abhängigkeit beim `u=3`-Profil in L1)** | `(RT)`, `(RI)`, §5.3 sowie der Ausschluss aller Restprofile von L3 und L2 tragen vollständig; in L1 entzieht sich jedoch das `u=3`-Profil `(3,0,0,6,6,12,3)` aus der 65er-Hauptliste der Bedingung $\kappa \le d - 1$ und hängt am Zusatzfilter `(KZ-Q)` bzw. `(KZ) 5` + S1 `(10)`, der diesen Fall für alle $m \ge 5$ aber ebenfalls schließt. |
| 2. $\langle 3,3,m\rangle$ ab 18 (`chatgpt-333-unter-28.md` §§2–3) | **trägt** | Beide transportierten Ausnahmeblock-Kopien landen in demselben konstanten Bild von $H_0$ auf $E \otimes Y$, `(P)` gilt über $\bar K$ durch nachträgliche generische Schnittwahl mit anschließendem $8\times 8$-Determinantenargument bei $m=19$, und in `(DK)` liegt der Polynombildraum definitionsgemäß ganz im $m$-dimensionalen Kanal $J^\tau$. |
| 3. $\langle 3,3,m\rangle$ ab 16 (`chatgpt-333-schwelle-16.md` §§1–2) | **trägt** | Die Kürzung `(K)` nutzt den konstanten Annullator $E_\nu$ der Dimension $\ge 2$ eines gewöhnlichen Blocks für `(MM)`, die Rückkehrbilanz `(R)` folgt sauber aus `(SN)`, $\dim J_I \ge 2k$ und $C_0 \subseteq \ker F_x$ für jedes $x \in X_F$, und die Verknüpfung über globale Invarianten erzwingt $m \le 15$. |
| 4. L6 (`chatgpt-schwellenrand.md`, Zeile zu L6 und §4; `opus-plus-zwei-ueberall.md` §§1, 3) | **trägt** | In der korrigierten, zirkelfreien Reihenfolge `(K-P+)` $\to u = 0 \to$ `(Q-out)` $\to s = 0 \to$ `(1)` $\to \delta \ge a \to q = 0$ gilt die Reduktion auf $(u, q, s) = (0, 0, 0)$ samt $a \le \delta \le \lfloor d/a \rfloor - a + 1 \le \lfloor d/2 \rfloor - 1$ im gesamten nichtleeren L6-Bereich ($a \ge 3$, $d \ge 2a^2 - a$, $n \le m < m_0(n,p)$). |
| 5. Quadratischer Preis in Charakteristik 2 (`chatgpt-quadratischer-preis-hasse.md` §2) | **trägt** | Nach Beseitigung der Nebendiagonale durch `(A)` annulliert die reine Quadratsumme alle aktiven Formen $\lambda_t$ ($t \in \operatorname{supp}\mu$), die wegen der Injektivität von $x \mapsto \mu A_x = B_{Ex}$ den Raum $H^*$ aufspannen, und liefert durch Additivität und quadratische Skalierung auf der dualen Basis $h_k^*$ ohne Wurzelziehen $c_{kk} = 0$. |

# Gebündelte Gegenlesung (Antigravity, 18.12.2026)

Auftrag: `erkundung/format-npm/auftrag-antigravity-gegenlesung-buendel-1218.md` (Stand `main` bei `1278bf1`). Alle Urteile gelten relativ zu den jeweils genannten Eingängen; ein Projektstatus wird nicht vergeben.

---

## Punkt 1: Neuer Filter `(RT)` und `(RI)` (`fable-critical-pairs.md` §§5.1–5.4)

**Urteil: trägt mit Lücke (Abhängigkeit beim `u=3`-Profil in L1).**

Prüfung der Prüfpunkte 1 bis 6 aus `fable-critical-pairs.md` §10 und der zentralen Fragen des Auftrags:

### Prüfpunkt 1: `(RT)`, Schritt 2 — enthält $\operatorname{span}_K\{\beta_t : t \in I\}$ den Raum $V_K^* \otimes U^*$ für beliebige $I$?

**Ja, vollständig schlüssig.**
- Sei $I \subseteq \{1,\dots,r\}$ beliebig und $H_0(I) = \{\phi \in (X_K \otimes Y_K)^* : \phi(O_t) = 0 \text{ für alle } t \notin I\}$.
- Setzt man in die Brent-Identität $A M = \sum_{t=1}^r \alpha_t(A)\beta_t(M) O_t$ die Rang-1-Matrix $A = x' p'$ ($x' \in X_K$, $p' \in V_K^*$) und eine beliebige rechte Matrix $M \in V_K \otimes Y_K$ ein und wendet $\phi \in H_0(I)$ an, so entfallen alle Summanden mit $t \notin I$ nach Definition von $H_0(I)$:
  $$\phi(x' \otimes (p' M)) = \sum_{t \in I} \big(\phi(O_t)\alpha_t(x' p')\big)\,\beta_t(M).$$
- Auf jedem reinen Tensor $M = v \otimes y$ gilt $\phi(x' \otimes (p'M)) = p'(v)\,\phi(x' \otimes y) = (p' \otimes \phi(x', \cdot))(v \otimes y)$. Als Identität in $(V_K \otimes Y_K)^* \cong V_K^* \otimes Y_K^*$ gilt daher $p' \otimes \phi(x', \cdot) \in \operatorname{span}_K\{\beta_t : t \in I\}$ für alle $p' \in V_K^*$, $x' \in X_K$, $\phi \in H_0(I)$ ohne weitere Annahme an $I$ oder den Körper $K$. Da die Kontraktionen $\phi(x', \cdot)$ den rechten Träger $U^* \subseteq Y_K^*$ aufspannen, folgt $V_K^* \otimes U^* \subseteq \operatorname{span}_K\{\beta_t : t \in I\}$.
- Nach Skalarerweiterung nach $F = K(z_1, \dots, z_a)$ und Einschränkung auf $T \otimes Y_F$ ($T = \ker P_0 \subset V_F$, $\dim_F T = a$) ist die Restriktion $V_F^* \to T^*$ surjektiv, sodass $T^* \otimes U_F^*$ (Dimension $a \cdot k(I)$) im Raum $\operatorname{span}_F\{\beta_t|_{T \otimes Y_F} : t \in I\}$ liegt.
- In S1 §3 ist $B = \{B_\eta : \eta \in U\}$ tatsächlich mit den rohen Funktionalen $\beta_t|_{T \otimes Y_F}$ definiert (nicht durch $u$ dividiert; selbst eine invertierbare Diagonalskalierung änderte den Rang nicht). Die Projektion $\operatorname{pr}_I|_B : T \otimes Y_F \to F^I$ hat duale Abbildung $e_t^* \mapsto \beta_t|_{T \otimes Y_F}$, also $\operatorname{rk}\operatorname{pr}_I(B) = \dim_F \operatorname{span}_F\{\beta_t|_{T \otimes Y_F} : t \in I\} \ge a \cdot k(I)$.

### Prüfpunkt 2: `(RT)`, Schritt 1 — $\dim \ker F_x = \dim(q_x B \cap B)$ und Bedeutung von $\rho$ in `opus-ch-luecken.md`

**Ja, vollständig schlüssig.**
- Für $x \in X_F \setminus \{0\}$ ist $u = A_{x_0}$ koordinatenweise nichtnull, also ist $\eta \mapsto q_x B_\eta = (A_x/u) B_\eta$ nach `(SN)` injektiv. Damit bildet $\eta \mapsto q_x B_\eta$ den Kern $\ker F_x = \{\eta \in U : q_x B_\eta \in B\}$ isomorph auf $q_x B \cap B$ ab.
- Verschwindet $q_x$ auf $I \subseteq Z(x)$, so gilt $q_x B \subseteq \ker \operatorname{pr}_I$, also $q_x B \cap B \subseteq B \cap \ker \operatorname{pr}_I = \ker(\operatorname{pr}_I|_B)$. Mit Rang-Defekt-Satz folgt $\dim \ker F_x \le b - \operatorname{rk}\operatorname{pr}_I(B)$, also $\operatorname{rk} F_x = b - \dim \ker F_x \ge \operatorname{rk}\operatorname{pr}_I(B)$.
- In S1 §3 ist $\rho := \max_{x \in X_F} \operatorname{rk} F_x$ über alle $x \in X_F$ definiert, und `opus-ch-luecken.md` §1 (sowie `fable-delta-positiv.md` §2 für `(KZ)`/`(CH)`) übernimmt genau dieses $\rho = d + u$. Für eine Blockmenge $\mathcal C$ mit $\sum_{\nu \in \mathcal C} d_\nu \le d = n - 1$ ist $\bigcap_{\nu \in \mathcal C} N_\nu \subseteq X_F$ ein nichttrivialer $F$-Unterraum; das gewählte $x \ne 0$ liegt also in $X_F$, und $\operatorname{rk} F_x \le \rho = d + u$ gilt definitionsgemäß auch an dieser speziellen Stelle.

### Prüfpunkt 3: `(RI)` — Rang der Einschränkung von $M$ und Zusatzterm $\min(d, a(m-\psi))$

**Ja, vollständig schlüssig.**
- Sei $\Psi \subseteq Y_F^*$ der rechte Träger von $R$, $\psi = \dim_F \Psi$, $Y_0 = \Psi^\perp \subseteq Y_F$ ($\dim_F Y_0 = m - \psi$). Für jedes $\phi \in R$, $x \in X_F$, $y \in Y_0$ ist $\phi(x \otimes y) = \phi(x, \cdot)(y) = 0$. Daher verschwindet jede Form aus $R \otimes T^*$ auf $W_0 := X_F \otimes T \otimes Y_0$.
- Sei $\iota : W_0 \hookrightarrow X_F \otimes U$ die Inklusion und $M_0 = M \circ \iota$. Dann gilt $\operatorname{im}(M_0^*) = \iota^*(\operatorname{im} M^*) = \iota^*(\operatorname{row} M)$. Weil nach S1 `(5)` die Inklusion $R \otimes T^* \subseteq \operatorname{row} M$ mit Kodimension $(b + l) - aj = B_*$ gilt und $R \otimes T^* \subseteq \ker \iota^*$ ist, faktorisiert $\iota^*|_{\operatorname{row} M}$ über den $B_*$-dimensionalen Quotienten $\operatorname{row} M / (R \otimes T^*)$. Somit $\operatorname{rk} M_0 = \dim \iota^*(\operatorname{row} M) \le B_*$.
- Untere Schranke: Das Bild von $M_0$ ist $\mathcal A B'$ mit $B' = B(T \otimes Y_0)$ und $\dim_F B' = a(m - \psi) =: b'$ (Injektivität von $B$). Für $c := \min(d, b')$ existieren $c$ Koordinaten $S_c$, auf die $B'$ surjektiv projiziert. Wegen $c \le d < n = \dim_F X_F$ gibt es $x \in X_F \setminus \{0\}$ mit $(q_x)_t = 0$ für alle $t \in S_c$. Nach `(SN)` ist $\dim_F(q_x B') = b'$, und $q_x B' \cap B' \subseteq \ker(\operatorname{pr}_{S_c}|_{B'})$ hat Dimension höchstens $b' - c$. Wegen $1 \in \mathcal A$ gilt $\operatorname{rk} M_0 = \dim_F(\mathcal A B') \ge \dim_F(B' + q_x B') \ge b' + c = a(m - \psi) + \min(d, a(m - \psi))$. Auch die Randfälle $\psi = m$ ($b'=c=0$) und $b' < d$ ($c = b'$) stimmen exakt.

### Prüfpunkt 4: §5.3 `(G1)`, `(G2)`, `(G3)`

**Ja, vollständig schlüssig.**
- `(G1)`: Bei $\kappa = \lfloor \rho/a \rfloor \le d - 1$ liefert gieriges Hinzunehmen gewöhnlicher Blöcke ($d_\nu = 1$), falls $\dim \sum_{\text{gew.}} U_\nu^* \ge \kappa + 1$, nach höchstens $\kappa + 1 \le d$ Blöcken einen Widerspruch zu `(RT-𝒞)`: $a(\kappa + 1) \le \rho$.
- `(G2)`: Für einen Ausnahmeblock $E$ mit $2 \le d_E \le d$ ist zunächst $k_E = \dim U_E^* \le \kappa$ (via `(RT-𝒞)` für $\mathcal C = \{E\}$). Ist $d_E + \kappa + 1 - k_E \le d$, so benötigt das Auffüllen ab $E$ bis zur Dimension $\ge \kappa + 1$ höchstens $(\kappa + 1) - k_E$ gewöhnliche Blöcke, also $\sum d_\nu \le d_E + \kappa + 1 - k_E \le d$, Widerspruch zu `(RT-𝒞)`; es bleibt $\dim(U_E^* + \sum_{\text{gew.}} U_\nu^*) \le \kappa$. Andernfalls ist ganzzahlig $d_E + \kappa + 1 - k_E \ge d + 1$, also $k_E \le d_E + \kappa - d$ (bei $d_E + \kappa - d < 0$ unmöglich, da $k_E \ge 0$), und mit `(G1)` folgt $\dim(U_E^* + \sum_{\text{gew.}} U_\nu^*) \le k_E + \kappa \le \kappa + \min(\kappa, d_E + \kappa - d)$. Speziell im kritischen L1-Fall $d = 3, \kappa = 2, d_E = 2$ tritt für $k_E = 2$ der erste Fall ($\le 2$), für $k_E = 0$ trivial $\le 2$ und für $k_E = 1$ der zweite Fall ($\le 1 + 2 = 3$) ein, exakt passend zur Formel $\kappa + \max(0, \min(\kappa, d_E + \kappa - d)) = 3$.
- `(G3)`: Jeder weitere Ausnahmeblock mit $d_\nu \le d$ hat $\dim U_\nu^* \le \kappa$ und erhöht die Summendimension um höchstens $\kappa$.

### Prüfpunkt 6: $R_\nu \subseteq H_0(I_\nu) \otimes F$ und $K$-Definition von $H_0(I_\nu)$

**Ja, vollständig schlüssig.**
- Da $\widehat W = W_0 \operatorname{diag}(u)$ mit koordinatenweise nichtnulligem $u = A_{x_0}$ gilt und $W_0$ surjektiv ist, ist $\widehat W^* = \operatorname{diag}(u) W_0^*$ injektiv mit Bild $\mathcal K^\perp$, und es gilt $(\widehat W^* \phi)_t = u_t \phi(O_t) = 0 \iff \phi(O_t) = 0$.
- Da $I_\nu \subseteq \{1,\dots,r\}$ eine reine Indexmenge ist, hat das lineare System $\{\phi \in (X_F \otimes Y_F)^* : \phi(O_t) = 0 \ \forall t \notin I_\nu\}$ Koeffizienten in $K$, sein $F$-Lösungsraum ist also $H_0(I_\nu) \otimes_K F$.
- Aus $G = \bigoplus_\nu G_\nu$ mit $G_\nu = G \cap F^{I_\nu} \subseteq \mathcal K^\perp \cap F^{I_\nu}$ folgt $R = \bigoplus_\nu R_\nu$ mit $R_\nu = (\widehat W^*)^{-1}(G_\nu) \subseteq H_0(I_\nu) \otimes_K F$, damit $\Psi \subseteq (\sum_\nu U_\nu^*) \otimes_K F$ und für $\mathcal C$ mit $I = \bigcup_{\nu \in \mathcal C} I_\nu$ entsprechend $\sum_{\nu \in \mathcal C} H_0(I_\nu) \subseteq H_0(I)$, also $k(I) \ge \dim_K \sum_{\nu \in \mathcal C} U_\nu^*$.

### Prüfpunkt 5: Vollständigkeit der Fallliste in §5.4 und Schluss auf L1, L3 (und L2)

**L3 und L2 vollständig; L1 mit einer präzise benennbaren Lücke/Abhängigkeit beim Profil `u = 3`.**
- **L3 ($\langle 5,3,m\rangle$, $d = 4, a = 2$, $m \ge 5$):** Alle 13 Restprofile aus `opus-ch-luecken.md` §4 / Anhang B haben $u = 0$ ($\rho = 4, \kappa = 2 \le 3$), $\sigma_w \in \{0, 1\}$, $B_* \le 6$ (bei $\sigma_w = 1$: $B_* \le 5$). Aus $\sum (d_\nu - 1) \le \Delta \le 1$ sind nur keine Ausnahmeblöcke ($\psi \le 2$) oder ein Zweierblock ($\psi \le 2 + \max(0, \min(2, 0)) = 2$) möglich. Kein Block hat $d_\nu = 5$. Für $m \ge 5$ ist $2(m - 2) \ge 6 \ge 4$, `(RI)` verlangt $B_* \ge 2m \ge 10 > 6$. Alle 13 Restprofile fallen für jedes $m \ge 5$.
- **L2 ($\langle 4,4,m\rangle$, $d = a = 3$, $m \ge 6$):** Beide Restprofile haben $u = 0$ ($\rho = 3, \kappa = 1 \le 2$), $\sigma_w = 0$ ($\Delta = 0$), $B_* = 3$. Also $\psi \le 1$, `(RI)` verlangt $B_* \ge 3(m - 1) + 3 = 3m \ge 18 > 3$. Beide fallen für jedes $m \ge 6$.
- **L1 ($\langle 4,3,m\rangle$, $d = 3, a = 2$, $m \ge 5$):**
  - Ein Abgleich mit `opus-ch-luecken.md` Anhang B (86 Zeilen nach `(CH)`) ergibt: 9 Zeilen `S1par7`, 1 Zeile `KZ5`, 73 Zeilen `rest`, 1 Zeile `KZQ/rest` und 2 Zeilen `KZQ`, nämlich `(2, 1, 4, 9, 6, 13, 4) | 0 1` ($m \ge 6$) und `(3, 0, 0, 6, 6, 12, 3) | 0 0` ($m \ge 5$).
  - Für sämtliche Profile mit $u \le 2$ (alle 74 Zeilen mit `'rest'` plus `(2, 1, 4, 9, 6, 13, 4)`) ist die Fallliste in §5.4 vollständig:
    - $u = 0$ ($\kappa = 1$), $\sigma_w \in \{0,1,2\}$, $B_* \le 5$ (bei $\sigma_w = 2$: $B_* \le 3$): Für $\Delta = 0$ ist $\psi \le 1$; für $\Delta = 1$ höchstens ein Zweierblock ($\psi \le 1$); für $\Delta = 2$ kein Ausnahmeblock ($\psi \le 1$), ein Zweierblock ($\psi \le 1$), ein Dreierblock ($\psi \le 2$) oder zwei Zweierblöcke ($\psi \le 1 + 1 = 2$). Kein Block hat $d_\nu = 4$ (erforderte $\Delta \ge 3$). `(RI)` verlangt mindestens $2m - 1 \ge 9 > 5$ (für $\Delta \le 1$ sogar $2m + 1 \ge 11$).
    - $u \in \{1, 2\}$ ($\kappa = 2$), $\sigma_w \in \{0, 1\}$, $B_* \le 4$ (bei $\sigma_w = 1$: $B_* \le 2$; die Tabelle in §5.4 rechnet konservativ mit $B_* \le 5$): Für $\Delta = 0$ ist $\psi \le 2$, `(RI)` verlangt $2m - 1 \ge 9 > 4$; für $\Delta = 1$ höchstens ein Zweierblock ($\psi \le 3$), `(RI)` verlangt $2(m - 3) + 3 = 2m - 3 \ge 7 > 2$ (selbst gegen $5$).
    - *(Hinweis zu `(SÄT)`: Ohne `(SÄT)` ließe `(BLOCK)` bei $\Delta > 0$ formal auch den Fall ohne Ausnahmeblock zu, der aber $\psi \le \kappa$ liefert und die Schranke nur verschärft; `(SÄT)` wird in §5.4 also tatsächlich nicht gebraucht.)*
  - **Lücke / Abhängigkeit bei `u = 3`:** Das Profil `(3, 0, 0, 6, 6, 12, 3) | 0 0` ($m \ge 5$) gehört in `opus-ch-luecken.md` §5 zur 65er-Hauptrestliste (weil dort §7 den Zusatzfilter `(KZ-Q)` ausdrücklich als nicht gegengelesen aus der Ergebnistabelle heraushält). Es hat $\rho = 6$ und $\kappa = \lfloor 6/2 \rfloor = 3 = d$, verletzt also $\kappa \le d - 1$: **`(RT)+(RI)` schließt dieses Profil nicht aus.** `fable-critical-pairs.md` §5.4 (Z. 221) verweist für $u = 3$ auf `(KZ) 5` und `(KZ-Q)` — damit hängt die vollständige Schließung von L1 an diesem ungeprüften Zusatzfilter; zudem beschreibt Z. 307 die 74 `'rest'`-Zeilen ungenau als „die 65 Profile für $m \ge 10$ und die, die nur bei kleinerem $m$ auftreten“, obwohl die beiden `KZQ`-Zeilen nicht unter den 74 sind (62 `rest` + 1 `KZQ/rest` + 11 nur bei $m=5$ = 74).
  - **Tragfähigkeit der Reparatur:** Mathematisch lässt sich `(3, 0, 0, 6, 6, 12, 3)` für alle $m \ge 5$ dennoch unmittelbar ohne das volle `(KZ-Q)` schließen, allein aus `(KZ) 5` (`fable-delta-positiv.md` §2) und S1 §5.2 `(10)`: Wegen $B_* = 0$ zerfällt der Schnitt nach `(KZ) 5` in zwei isomorphe Kanäle mit $k^i = k/2 = 3$ und $s^i = m - 3 \ge 2$ (für $m \ge 5$). Anwendung von S1 §5.2 auf $D^i \subseteq D_R$ mit $\mathcal A B(D^i) \subseteq B^i$ ($\dim B^i = m$) liefert $m \ge \dim \mathcal A B(D^i) \ge s^i + 2d - 1 = (m - 3) + 5 = m + 2$, Widerspruch. Mit dieser expliziten Ergänzung fallen dann tatsächlich alle Restprofile von L1 und L3 für jedes $m \ge 5$.

---

## Punkt 2: $\langle 3,3,m\rangle$ ab 18 (`chatgpt-333-unter-28.md` §§2–3)

**Urteil: trägt.**

### §2: $\Delta = 1$, konstantes Bild auf $E = N + Kx$, Erweiterung auf $\bar K$ und Büschel bei $m = 19$

1. **Liegen beide Kopien im selben konstanten Bild?**
   **Ja.** Der gewöhnliche Teil $S_{\mathrm{ord}} \subseteq (X_K \otimes Y_K)^*$ (Dimension $j - b$) und die Ausgabehülle $H_0 = (W_0^*)^{-1}(K^I) \subseteq (X_K \otimes Y_K)^*$ (Dimension $h_I = b + u$) sind über $K$ definiert, und der generische Dualraum erfüllt $S' = (S_{\mathrm{ord}} \otimes_K F) \oplus S'_I$ mit $S'_I \subseteq H_0 \otimes_K F$. Die beiden Schnitteinbettungen $\iota_1, \iota_2 : F = K(z_1, z_2) \hookrightarrow L = K(s,t,z,z')$ lassen $K$ elementweise fest. Daher landen beide transportierten Kopien $S'_1, S'_2$ in $(S_{\mathrm{ord}} + H_0) \otimes_K L$. Auf $E = N \oplus Kx$ ($x \notin N$) verschwindet jedes $\phi \in H_0$ auf $N \otimes Y_K$, sodass seine Einschränkung $\phi|_{E \otimes Y_K} = x^* \otimes \phi(x, \cdot)$ ganz im konstanten Raum $x^* \otimes \{\phi(x, \cdot) : \phi \in H_0\}$ der Dimension $r_x$ liegt. Damit hat $D = S'_1|_{E_L \otimes Y_L} + S'_2|_{E_L \otimes Y_L}$ höchstens Dimension $(j - b) + r_x$, und `(MM)` ($2m \le \dim_L D + 2t$) liefert $r_x \ge 2m - j - 2t + b = b + d$, also `(P)`.

2. **Gilt `(P)` für alle Richtungen über dem algebraischen Abschluss $\bar K$?**
   **Ja.** Man hält die bestehende, über $F = K(z_1, z_2)$ gewonnene Zerlegung $S' = (S_{\mathrm{ord}} \otimes_K F) \oplus S'_I$ samt $S' \otimes T^* \subseteq \operatorname{row} M$ (Kodimension $t$) fest, wählt $x \in X_{\bar K} \setminus N_{\bar K}$ und $E = N_{\bar K} + \bar K x \subseteq X_{\bar K}$ und bildet anschließend $\bar L = \bar K(s, t, z, z')$ mit den beiden $K$-Einbettungen $\bar\iota_1, \bar\iota_2 : F \hookrightarrow \bar L$. Weil $s, t, z, z'$ über $\bar K$ algebraisch unabhängig sind, bleiben die Einbettungen injektiv (Ränge, Dimensionen und Kodimension $t$ bleiben exakt erhalten), und für jede Abbildung $A_i : V_{\bar K}^* \to E^*$ ist $\kappa_i(v) \in \bar K[s,t]$ für einen Kernvektor $\kappa_i \in V_{\bar K}^* \setminus \{0\}$ weiterhin ein Nichtnullpolynom, also in $\bar L$ invertierbar. Eine neue Blockzerlegung über $\bar K(z_1, z_2)$ ist nicht erforderlich.

3. **Ist das Büschelargument bei $m = 19$ richtig?**
   **Ja.** Aus $r_x \le h_I = b + u$, $r_x \le k$, $r_x \ge b + d$, $b \ge d$ und `(A)` ($u + 2k \le m + 1$) folgt $m + 1 \ge u + 2k \ge 5d \ge 5\lceil(m - 2 - 3t)/2\rceil$. Für $t \le 2$ folgt $m \le 14$; für $t = 3$ und $m = 18$ ergibt $j \le 26$ schon $d \ge 4$, $5d \ge 20 > 19$. Bei $m = 19, t = 3$ ergibt $j \le 28$ wieder $d \ge 4$, und $20 \ge u + 2k \ge 5d \ge 20$ erzwingt Gleichheit überall: $d = 4, j = 28, b = 4, u = 4, k = 8, h_I = 8$, sowie $r_x \ge 8$ für jedes $x \in X_{\bar K} \setminus N_{\bar K}$. Weil $N$ als **Gerade** ($\dim_K N = 1$) im gemeinsamen linken Annullator von $H_0$ gewählt ist, hat $X_K / N$ stets Dimension $2$ (selbst falls der volle Annullator Dimension $2$ hätte, läge ein $x \notin N$ im Annullator und widerspräche `(P)` sofort). Mit Repräsentanten $x_1, x_2 \in X_K$ einer Basis von $X_K/N$ sind die Kontraktionen $A_1, A_2 : H_0 \to U^*$ quadratische $8 \times 8$-Matrizen. Wegen $x_2 \notin N_{\bar K}$ ist $A_2$ nach `(P)` invertierbar ($\det A_2 \ne 0$). Also ist $\det(A_1 + s A_2) \in \bar K[s]$ ein Polynom vom Grad exakt $8 \ge 1$ und besitzt über $\bar K$ (in jeder Charakteristik) eine Nullstelle $s_0$. Für $x = x_1 + s_0 x_2 \notin N_{\bar K}$ ist dann $r_x = \operatorname{rk}(A_1 + s_0 A_2) < 8$, Widerspruch zu `(P)`.

### §3: $\Delta = 2$ — liegt der Polynombildraum in `(DK)` wirklich in einem Kanal der Dimension $m$?

**Ja, vollständig schlüssig.**
- Nach Definition in `fable-delta-positiv.md` §1 ist $C_a^\tau = \{v \in J^\tau : q_1^\alpha q_2^\beta \odot v \in J^\tau \text{ für alle } \alpha + \beta \le a + 1\}$. Für jedes $0 \ne v \in C_a^\tau$ liegt daher das Bild jedes Polynoms in $(q_1, q_2)$ vom Gesamtgrad $\le a + 1$ unter Multiplikation mit $v$ durch $F$-Linearität von $J^\tau$ vollständig in $J^\tau$, und $\dim_F J^\tau = m$.
- Da $C_a^\tau \subseteq C_a$, bleibt die Auswertungsabbildung $P \mapsto P(q_1, q_2) \odot v$ nach `(AS)` injektiv, liefert also $\binom{a+3}{2} \le \dim_F J^\tau = m$.
- Auch die ganzzahlige Arithmetik ist exakt: $l^\tau \le (l+t)/2 \le (m+3)/2$ und $g^\tau \le 2$ geben $s^\tau = m - (l^\tau + g^\tau)/2 \ge \lceil(3m-7)/4\rceil$. Für jedes $m \in \mathbb Z$ gilt $\lfloor(3m-8)/8\rfloor = \lfloor(\lceil(3m-7)/4\rceil - 1)/2\rfloor$ (nachgeprüft für alle Restklassen mod $8$), sodass $s^\tau - 2a \ge 1$ und damit $C_a^\tau \ne 0$ (via `(K)` im Kanal, $\dim C_a^\tau \ge s^\tau - 2a$ auch für $g^\tau \in \{0, 1\}$). Aus $m \ge 11$ folgt $a \ge 3$ und $m \le (8a+15)/3$; wegen $6(\binom{a+3}{2} - (8a+15)/3) = 3a^2 - a - 12 > 0$ für alle $a \ge 3$ folgt der Widerspruch für jedes $m \ge 11$. Der Sonderfall `(INV)` in `(KS)` gilt ohnehin für alle $m \ge 1$.

---

## Punkt 3: $\langle 3,3,m\rangle$ ab 16 (`chatgpt-333-schwelle-16.md` §§1–2)

**Urteil: trägt.**

### §1: Kürzung eines gewöhnlichen Blocks `(K)`

- Ein gewöhnlicher Block $I_\nu$ ($\dim \mathcal A|_{I_\nu} = 1$, $b_\nu = \dim G_\nu \ge 1$) hat nach `chatgpt-mehrschnitt-delta-eins.md` §1 einen konstanten Ausgabedualraum $H_\nu$ der Dimension $b_\nu$ und einen über $K$ definierten linken Annullator $E_\nu \subseteq X_K$ der Dimension $\dim_K E_\nu \ge n - 1 = 2$ (da $N_\nu \subseteq E_\nu \otimes_K F$ und $\dim_F N_\nu = 2$).
- Anwendung von `(MM)` auf eine konstante Ebene $E \subseteq E_\nu$ tötet $H_\nu$ in beiden Schnitten, während die übrigen gewöhnlichen Blöcke als konstante Räume zusammen nur einmal zählen:
  - **$\Delta = 0$ ($t \le 5$):** Bei $j = 0$ gibt `(MM)` sofort $2m \le 2t \le 10$, unmöglich für $m \ge 16$. Bei $j \ge 1$ existiert ein gewöhnlicher Block mit $b_\nu \ge 1$, also $2m \le j - 1 + 2t \le (3m + 2 - t)/2 - 1 + 2t$, umgeformt $m \le 3t \le 15$.
  - **$\Delta = 1$ mit mindestens einem gewöhnlichen Block:** Der Ausnahmeblock kostet höchstens $2b$ in beiden Kopien, die übrigen gewöhnlichen Blöcke kosten höchstens $j - b - b_\nu$, also $2m \le j + b - b_\nu + 2t$, d. h. $b \ge d + b_\nu \ge d + 1$ mit $d = 2m - j - 2t$. Das ist `(K)`.

### §2: Rückkehrbilanz `(R)` und $C_0 \subseteq \ker F_x$

- Für eine generische Block-Nullrichtung $x \in X_F \setminus \{0\}$ ($q_x|_I = 0$, existent wegen $\dim \mathcal A|_I = 2 < 3$) ist Multiplikation mit $q_x$ auf $J$ nach `(SN)` injektiv, also $\dim \ker F_x = \dim(q_x J \cap J) \le \dim(J \cap \ker \operatorname{pr}_I) = 2m - \dim J_I$. Mit dem Brent-Trägerschritt $\dim J_I \ge 2k$ (`chatgpt-333-schwelle.md` §3) folgt $\operatorname{rk} F_x \ge \dim J_I \ge 2k$.
- **Prüfung von $C_0 \subseteq \ker F_x$:** Es ist $C_0 = \ker F_1 \cap \ker F_2 = \{v \in J : q_1 v \in J \text{ und } q_2 v \in J\}$. Da $1, q_1, q_2$ den Raum $\mathcal A = \{q_y : y \in X_F\}$ über $F$ aufspannen, lässt sich jedes $q_x$ als $c_0 \cdot 1 + c_1 q_1 + c_2 q_2$ ($c_i \in F$) schreiben. Für jedes $v \in C_0$ liegt also $q_x v = c_0 v + c_1 q_1 v + c_2 q_2 v$ in $J$, d. h. $v \in \ker F_x$. Folglich $\dim \ker F_x \ge \dim C_0$ und $\operatorname{rk} F_x = 2m - \dim \ker F_x \le 2m - \dim C_0 = h$. Zusammen ergibt das `(R)`: $2k \le \operatorname{rk} F_x \le h$.
- **Fall ohne gewöhnlichen Block bei $\Delta = 1$, $t = g = 3$, $\epsilon_1 = 0$:** Dann ist $b = j$, also nach `chatgpt-333-unter-28.md` §2 $k \ge b + d = j + (2m - j - 6) = 2m - 6$, andererseits $h = (l + 3)/2 \le (m + 5)/2$. `(R)` verlangt $(m + 5)/2 \ge 4m - 12$, also $m \le 4$, Widerspruch für $m \ge 16$. Somit existiert ein gewöhnlicher Block, und `(K)` darf angewendet werden.
- **Kombination und Arithmetik:** `(K)` und $k \ge b + d$ verwenden verschiedene Ebenen, beschränken aber dieselben globalen Invarianten $(b, d, k, j, h, t)$ des generischen Schnitts und dürfen daher kombiniert werden. Mit $t = g = 3$ gilt $l = 2j - 2m + 3$ und $h = (l + 3)/2 = j - m + 3$. Aus `(R)`, $k \ge b + d$ und `(K)` ($b \ge d + 1$) folgt
  $$j - m + 3 = h \ge 2k \ge 4d + 2 = 8m - 4j - 22 \iff 9m \le 5j + 25.$$
  Mit $j \le (3m - 1)/2$ (wegen $l \le m + 2$, $t = 3$) ergibt sich $18m \le 15m + 45$, also $m \le 15$. (Für $t \le 2$ schließt `chatgpt-333-unter-28.md` §2 bereits ab $m \ge 15$, für $\Delta = 2$ bereits ab $m \ge 11$.)

---

## Punkt 4: L6 (`chatgpt-schwellenrand.md`, Zeile zu L6 und §4; `opus-plus-zwei-ueberall.md` §§1, 3)

**Urteil: trägt.**

*(Formale Bemerkung zur Fundstelle: `chatgpt-schwellenrand.md` endet mit §4; der Absatz zu L6 steht dort in §4, Z. 88, zusammen mit der Tabellenzeile Z. 7. In `opus-plus-zwei-ueberall.md` §3, Z. 103–104, sind die Schritte 1 und 2 in umgekehrter Reihenfolge notiert, obwohl `(Q-out)` für $s = 0$ bereits $u = 0$ aus `(K-P+)` nutzt. In der im Auftrag genannten Reihenfolge ist der Schluss vollständig zirkelfrei.)*

### Bereich L6

Nach `opus-plus-zwei-ueberall.md` §1 ist L6 definiert durch $n \ge 7$, $4 \le p \le \lfloor(n-1)/2\rfloor + 1$, $n \le m < m_0(n,p)$, also $a = p - 1 \ge 3$, $d = n - 1 \ge 6$, $m \ge d + 1$, und
$$m_0(n,p) = \max\!\left(n,\; \left\lfloor \frac{d + (d - 1)\max(0, \lfloor d/a \rfloor - a + 1)}{a} \right\rfloor + 1\right).$$
Damit L6 für $(n, p)$ nicht leer ist ($m_0(n,p) > d + 1$), muss $d + (d - 1)(\lfloor d/a \rfloor - a + 1) \ge a(d + 1)$, also $(d - 1)(\lfloor d/a \rfloor - a + 1) \ge (a - 1)(d - 1) + 2a - 1$ gelten. Ganzzahlig erzwingt das $\lfloor d/a \rfloor - a + 1 \ge a$, also $d \ge a(2a - 1) = 2a^2 - a$ (insbesondere $d \ge 15$ für $a = 3$, und $d \ge 2a^2 - a$ allgemein).

### Prüfung der Kette `(K-P+) → u = 0 → (Q-out) → s = 0 → (1) → δ ≥ a → q = 0`

1. **Gültigkeit von `(K-P+)` in ganz L6:**
   - In `(12+)` $Lu + a\delta + Cq \le d(a + 1)$ ($L = a(d - 1) - 1 > C = \frac{a(d - 2)}{2} - 1$) gilt für $a \ge 3, d \ge 5$ (erst recht $d \ge 15$): $6C - d(a + 1) = (2a - 1)d - 6a - 6 \ge 5d - 24 \ge 1 > 0$. Also $u + q \le 5$, mithin $l = d + u + q \le d + 5 < 3d \le ad$ (Klein-$j$-Zweig $w \le d - 1$).
   - Wegen $d \ge 4$, $a \ge 2$, $m \ge d + 1$ gilt `(K-DG-Kette)` $\sigma_w \ge d - l/a > 0$ (`antigravity-stapleton-potential.md` §2.1.2). Aus dem Sternbudget folgt damit $w \ge -d + \sigma_w \ge 1 - d$ (unabhängig davon gilt auch `(W)` wegen $m \ge n$ und $a < d$). Somit gilt `(G+)` $l \ge d + a + w - 1$ und damit **`(K-P+)`**:
     $$\delta + \left(d - 2 - \frac{1}{a}\right)u + \left(\frac{d - 4}{2} - \frac{1}{a}\right)q \le \frac{d}{a} - a + 1.$$

2. **`(K-P+) → u = 0`:**
   Wegen $a \ge 3$ und $d \ge 15$ ist der $q$-Koeffizient $\frac{d - 4}{2} - \frac{1}{a} > 0$, und der $u$-Koeffizient übersteigt die rechte Seite:
   $$\left(d - 2 - \frac{1}{a}\right) - \left(\frac{d}{a} - a + 1\right) = d\left(1 - \frac{1}{a}\right) + a - 3 - \frac{1}{a} \ge \frac{29}{3} > 0.$$
   Da $\delta, q \ge 0$, folgt $u = 0$.

3. **`u = 0 → (Q-out) → s = 0`:**
   Wäre $s > 0$, so verlangte `(Q-out)` $k + l \ge Q_n - 1 = 2d + (d - 1)\frac{d}{2}$. Mit $u = 0$ und S1 `(1)` ist $k + l \le 2d + (d - 1)\delta + q$. Da $(d - 1)\big(\frac{d - 4}{2} - \frac{1}{a}\big) \ge 14 \cdot (\frac{11}{2} - \frac{1}{3}) > 1$, liefert `(K-P+)` mit $u = 0$:
   $$k + l \le 2d + (d - 1)\left(\frac{d}{a} - a + 1\right) < 2d + (d - 1)\frac{d}{2},$$
   denn $\frac{d}{a} - a + 1 \le \frac{d}{3} - 2 < \frac{d}{2}$. Widerspruch zu `(Q-out)`. Also $s = 0$ und $k = am$. (S1 `(10)` wird dafür nicht benötigt.)

4. **`s = 0 → (1) → δ ≥ a`:**
   Aus $k = am \ge a(d + 1)$ und S1 `(1)` bei $u = 0$ ($k \le d + (d - 1)\delta$) folgt
   $$(d - 1)\delta \ge (a - 1)d + a = (a - 1)(d - 1) + (2a - 1) > (a - 1)(d - 1),$$
   ganzzahlig also $\delta \ge a$.

5. **`δ ≥ a → q = 0`:**
   Einsetzen von $u = 0$ und $\delta \ge a$ in `(K-P+)` ergibt
   $$\left(\frac{d - 4}{2} - \frac{1}{a}\right) q \le \frac{d}{a} - 2a + 1 \iff \big(a(d - 4) - 2\big) q \le 2d - 4a^2 + 2a.$$
   Für alle $a \ge 3$ und $d \ge 15$ (sogar alle $d \ge 5$) ist der Nenner $a(d - 4) - 2 \ge 31 > 0$, und die Differenz Nenner minus Zähler lautet
   $$\big(a(d - 4) - 2\big) - (2d - 4a^2 + 2a) = (a - 2)d + 4a^2 - 6a - 2 > 0.$$
   Also $q < 1$, ganzzahlig $q = 0$. (Zudem fällt $\frac{d/a - 2a + 1}{(d-4)/2 - 1/a}$ bei nichtnegativem Zähler streng in $a$, sodass der in `opus-plus-zwei-ueberall.md` §3 angegebene Wert $(2d - 30)/(3d - 14)$ für $a = 3$ tatsächlich obere Schranke für alle $a \ge 3$ ist.)

6. **Übertragung auf `chatgpt-schwellenrand.md`:**
   Mit $(u, q, s) = (0, 0, 0)$ folgt $\rho = l = d$, $k = am$ und $3 \le a \le \delta \le \lfloor d/a \rfloor - a + 1 \le \lfloor d/2 \rfloor - 2 < \lfloor d/2 \rfloor - 1$ sowie $b = am \ge 3(d + 1) > 2(d + 1)$. Alle Voraussetzungen der §§2–4 von `chatgpt-schwellenrand.md` sind damit in ganz L6 erfüllt.

---

## Punkt 5: Quadratischer Preis in Charakteristik 2 (`chatgpt-quadratischer-preis-hasse.md` §2)

**Urteil: trägt.**

Prüfung des Rangschritts in §2 (insbesondere der Diagonalterme über einem beliebigen Körper $K$ der Charakteristik 2, $F = K(z_1, \dots, z_a)$):

1. **Reduktion auf die Diagonale durch `(A)`:**
   Eine $F$-lineare Relation $\sum_{1 \le j \le k \le e} c_{jk} q_{h_j} q_{h_k} B_\eta = 0$ ($c_{jk} \in F$) ist nach Multiplikation mit dem koordinatenweise nichtnulligen $u_0$ gleichwertig zu $\mu f(A_h) = 0$ mit $f(Z) = \sum_{j \le k} c_{jk} Z_j Z_k$. Auf $S = \operatorname{supp}(\mu) = \operatorname{supp}(B_\eta)$ gilt daher $f(A_h)_t = 0$; außerhalb von $S$ ist $\mu_t = 0$ und somit auch $(\partial_i \mu)_t = 0$. Daraus folgt $(\partial_i \mu) f(A_h) = 0$ koordinatenweise ohne Differenzieren von $c_{jk}$ oder $h_j$.
   Anwendung von $W$ und der viertermigen Identität `(A)` (die in §1 ohne Voraussetzung an $\partial_i x \in H$ oder $\partial_i(Ex) \in E(H)$ über jeder Charakteristik hergeleitet ist) ergibt mit der oberen Dreiecksmatrix $C = (c_{jk})$ und $M = C + C^{\mathsf T}$:
   $$0 = -\sum_{j=1}^e h_j \otimes \pi_i E\!\left(\sum_{k=1}^e M_{jk} h_k\right) \qquad (i = 1, \dots, a).$$
   Da $h_1, \dots, h_e$ linear unabhängig sind, die Kanäle $\pi_i$ den Raum $U$ trennen und $E : H \to U$ nach `(SN)` injektiv ist, folgt $M = 0$. Für $j < k$ ist $M_{jk} = c_{jk}$, also verschwinden alle Nebendiagonalkoeffizienten $c_{jk} = 0$ ($j < k$). In Charakteristik 2 ist $M_{jj} = 2 c_{jj} = 0$, sodass genau die reine Quadratsumme $f(Z) = \sum_{j=1}^e c_{jj} Z_j^2$ verbleibt.

2. **Vollständigkeit des Diagonal-Rangschritts über die duale Basis:**
   - Für jedes $t \in S$ definiere $\lambda_t \in H^*$ durch $\lambda_t(x) := (A_x)_t$. Wäre $x \in H$ im gemeinsamen Kern aller $\lambda_t$ ($t \in S$), so gälte $(\mu A_x)_t = 0$ auf $S$ und wegen $\mu_t = 0$ auch außerhalb von $S$, also $B_{Ex} = \mu A_x = 0$; wegen Injektivität von $B$ und $E$ folgt $x = 0$. Im endlichdimensionalen $F$-Vektorraum $H$ bedeutet $\bigcap_{t \in S} \ker \lambda_t = \{0\}$ genau $\operatorname{span}_F\{\lambda_t : t \in S\} = H^*$.
   - Betrachte $Q : H^* \to F$, $Q(\lambda) := \sum_{j=1}^e c_{jj}\,\lambda(h_j)^2$. Wegen $\operatorname{char} F = 2$ gilt für alle $\lambda, \lambda' \in H^*$ und $\alpha \in F$:
     $$Q(\lambda + \lambda') = Q(\lambda) + Q(\lambda'), \qquad Q(\alpha \lambda) = \alpha^2 Q(\lambda).$$
   - Aus $f(A_h)_t = 0$ für alle $t \in S$ folgt $Q(\lambda_t) = 0$ für alle $t \in S$. Für jede $F$-Linearkombination $\lambda = \sum_{t \in S} \alpha_t \lambda_t$ ($\alpha_t \in F$) gilt damit $Q(\lambda) = \sum_{t \in S} \alpha_t^2 Q(\lambda_t) = 0$ — hierbei werden Skalare nur quadriert, nirgends Quadratwurzeln gezogen; Imperfektheit von $F = K(z_1, \dots, z_a)$ spielt keine Rolle.
   - Insbesondere lässt sich jedes duale Basiselement $h_k^* \in H^*$ ($h_k^*(h_j) = \delta_{jk}$) als $F$-Linearkombination der $\lambda_t$ schreiben, sodass $c_{kk} = Q(h_k^*) = 0$ für alle $k = 1, \dots, e$ folgt.
   - Auch die äquivalente Matrixformulierung stimmt vollständig: Wählt man $e$ aktive Formen $\lambda_{t_1}, \dots, \lambda_{t_e}$ als Basis von $H^*$ mit invertierbarer Auswertungsmatrix $L = (\lambda_{t_r}(h_j))$, so lautet das System $L^{[2]}(c_{11}, \dots, c_{ee})^{\mathsf T} = 0$, und da der Frobenius $x \mapsto x^2$ in Charakteristik 2 ein Ringhomomorphismus ist, gilt $\det(L^{[2]}) = (\det L)^2 \ne 0$ im Integritätsbereich $F$. Damit ist der Rang über ganz $F$ (und nicht nur über $F^2$) gleich $\binom{e+1}{2}$.

---

## Offenlegung (nach `PROTOKOLL.md` Abschnitt 5.4)

- **Gelesen:** Ausschließlich `PROTOKOLL.md` Abschnitt 5 (Zeilen 904–958, Zeilenbereich per Überschriftensuche bestimmt), der Auftrag `erkundung/format-npm/auftrag-antigravity-gegenlesung-buendel-1218.md` sowie die im Auftrag genannte Positivliste (`fable-critical-pairs.md`, `chatgpt-stapleton-plus-eins.md`, `antigravity-stapleton-potential.md`, `opus-ch-luecken.md`, `chatgpt-333-schwelle.md`, `chatgpt-333-unter-28.md`, `chatgpt-333-schwelle-16.md`, `chatgpt-mehrschnitt-delta-eins.md`, `fable-delta-positiv.md`, `chatgpt-schwellenrand.md`, `opus-plus-zwei-ueberall.md`, `chatgpt-quadratischer-preis-hasse.md`).
- **Nicht gelesen:** Alle übrigen Abschnitte von `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, alle früheren Gegenlesungen und Prüfvermerke sowie alle nicht auf der Positivliste stehenden Dateien.
- **Offenlegung bloßer Spuren früherer Prüfungen in den Positivlisten-Dateien:** Mehrere Dateien der Positivliste nennen Dateinamen und Verweise auf frühere Gegenlesungen/Prüfstände (`opus-gegenlesung-333-schwelle.md`, `opus-gegenlesung-kanalzerlegung.md`, `opus-gegenlesung-stapleton-kdg.md`, `opus-gegenlesung-mehrschnitt-delta-eins.md`, `antigravity-gegenlesung-mehrschnitt-delta-eins.md`, `opus-gegenlesung-schwellenrand.md`, `antigravity-gegenlesung-schwellenrand.md`, `opus-gegenlesung-l4-ms4.md`, `antigravity-gegenlesung-ms4.md`, `sol-drittlesung-stapleton-plus-zwei.md`, `opus-pruefstand-lemmata.md`) sowie Kurzhinweise wie „von Opus gegengelesen“ (etwa in `fable-critical-pairs.md` §5.1, `chatgpt-333-unter-28.md` §2, `chatgpt-333-schwelle-16.md` §2) und Statushinweise zu `B-044` in `opus-plus-zwei-ueberall.md`. Keine dieser verlinkten Gegenlesungen oder Prüfvermerke wurde gelesen.
- **Rechnerische Kontrolle:** Zur Prüfung von Punkt 1 (§5.4 / Prüfpunkt 5) wurde ein kurzes lokales Python-Skript über die Profiltabelle in `opus-ch-luecken.md` Anhang B laufen gelassen (nur Zählung der Marken `rest`, `KZQ`, `KZQ/rest`, `KZ5`, `S1par7` und der Maximalwerte von $B_*$ je $(u, \sigma_w)$; keine Datei im Repo abgelegt).
