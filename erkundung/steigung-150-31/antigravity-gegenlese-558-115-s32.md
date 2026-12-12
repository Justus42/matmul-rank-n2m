Außerhalb der Stufen, ungeprüft, kein Status.

Gegenlesung von §3.2 aus `astra-steigung-558-115.md` (PR #1004) durch Antigravity (Gemini 4 Neon, Reasoning hoch), unverändert übernommen am 12.12.2026 (Werkzeugprotokoll am Anfang gekürzt).

# Prüfung von §3.2 („Faktorisierung“) in `erkundung/steigung-150-31/astra-steigung-558-115.md`

Geprüft wurden ausschließlich §1 bis §3 (Zweig `codex/astra-steigung-558-115`, Zeilen 1–218) sowie die darin herangezogenen Lean-Sätze in `lean/YangBounds/`. Es wurden keine Repo-Änderungen vorgenommen und keine Abschnitte ab §4 gelesen oder geprüft.

---

## 1. Abgleich der Lean-Eingänge (§2 und §3.1)

Die in §2 und §3.1 zitierten Lean-Sätze stimmen auf `main` (unverändert gegenüber dem zitierten Commit `0bd8d8ae`) in Aussage und Hypothesen mit dem Text überein:

- **Inklusionen (3), Zeilen 106–117:**
  - $u_B(\mathcal J) \subseteq \mathscr S$: [`moving_brent_range`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeBrentMoving.lean#L170-L178) (nur über `Moves alg M`, erste Parameterderivation, ohne Charakteristikannahme).
  - $w_B(\mathcal J) \subseteq K'$ und $G(\mathcal J) \subseteq V_\Omega$: [`brent_pair_mem`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeBrentFixed.lean#L334-L359) und [`brent_G_formula`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeBrentFixed.lean#L325-L331) zusammen mit der Partition $\Omega \sqcup Y$ aus [`scaled_basics_gen`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/FamBasics.lean#L33-L71).
  - $w_B(\ker u_B) \subseteq U_S$: [`second_hasse_relation`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeHasse.lean#L339-L372) liefert die angegebene Darstellung $w_B(j) = \sum_i a_i Q(\xi_i^{[2]}) - u_B(j')$, und [`moving_second_brent_range'`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeHasse.lean#L376-L387) beweist $(\ker u_B).\mathrm{map}(w_B) \le \mathscr S \cap U$. Wegen $\mathscr S \subseteq K'$ gilt $\mathscr S \cap U = \mathscr S \cap K' \cap V_\Omega = \mathscr S \cap V_\Omega = U_S$.
- **Vorzeichen und Richtungspaar (4), Zeilen 120–133:**
  - Für $h \in H$ liegt $j = (-a_\rho h, \rho_1 h, \rho_2 h)$ in $\mathcal J$, und es gilt $(u_\rho(h), w_\rho(h)) = -(u_B(j), w_B(j))$ (vgl. [`directional_factor`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeBrentFixed.lean#L377-L411)).
  - Direkt nachgerechnet gilt $b_0 u_\rho(h) - w_\rho(h) = c_\rho(\pi(h) + b_0 h) = c_\rho \psi(h)$ wegen $c_\rho|_Y = 0$ (vgl. [`directional_d2`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeBrentFixed.lean#L414-L424)).
- **Schranken (5) in §3.1, Zeilen 158–169:**
  - [`finrank_S_inf_L0`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeBrentFixed.lean#L176-L183) liefert $\dim\{x \in \mathscr S : b_0 x \in K''\} = d$ (nur `Scaled M`).
  - [`omega_projection_bound`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeOmega.lean#L178-L181) liefert $q = \dim \mathrm{pr}(V_\Omega) \le g + d$ (nur `Infinite F` und `Scaled M`).
  - Wegen $U_S \subseteq \mathcal F + U_S \subseteq \mathscr S$ ist der Kern der $Y$-Restriktion auf $\mathcal F + U_S$ exakt $(\mathcal F + U_S) \cap V_\Omega = U_S$, und ihr Bild stimmt wegen $U_S|_Y = 0$ mit $\{u_B(j)|_Y : j \in \mathcal J\}$ (Dimension $q_Y$) überein. Zusammen mit $b_0 u_B(j) = G(j) + w_B(j) \in V_\Omega + K'$ ist (5), $f \le \dim(\mathcal F + U_S) = b + q_Y \le d + q \le y$, vollständig korrekt.

---

## 2. Schritt-für-Schritt-Prüfung von §3.2

1. **Raum $\mathcal M = U_S + G(\mathcal J)$, $\mu = \dim \mathcal M$ (Zeilen 177–183):**
   - Wegen $U_S \subseteq \mathcal M$ ist der Quotient $\mathcal M / U_S \subseteq V / U_S$ wohldefiniert und hat Dimension $\mu - b$.
   - Für jede Richtung $\rho \in F^2$ und $h \in H$ liegt $-j = (a_\rho h, -\rho_1 h, -\rho_2 h)$ in $\mathcal J$ (da $H$ und $J$ über $F$ linear sind), und $G(-j) = b_0 u_\rho(h) - w_\rho(h) = c_\rho \psi(h) \in G(\mathcal J) \subseteq \mathcal M$. Korrekt.

2. **Faktorisierung $\beta : \mathcal F \to V / U_S$, $\beta(u_B(j)) = [w_B(j)]$ (Zeilen 191–198):**
   - **Wohldefiniertheit:** Sind $j, j' \in \mathcal J$ mit $u_B(j) = u_B(j')$, so gilt $u_B(j - j') = 0$, also $j - j' \in \ker u_B$. Nach (3) ([`moving_second_brent_range'`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeHasse.lean#L376-L387)) folgt $w_B(j) - w_B(j') = w_B(j - j') \in U_S$, mithin $[w_B(j)] = [w_B(j')]$ in $V/U_S$.
   - **$F$-Linearität:** Folgt unmittelbar aus der $F$-Linearität von $u_B, w_B$ und der Quotientenprojektion $V \to V/U_S$.
   - **Zielraum $V/U_S$:** Sinnvoll gewählt (statt etwa $K'/U_S$), weil im nächsten Schritt $[b_0 x]$ für $x \in \mathcal F$ addiert wird und $b_0 x$ im Allgemeinen nicht in $K'$ liegt.

3. **Übergang zu $\gamma(x) = [b_0 x] - \beta(x)$ (Zeilen 200–207):**
   - Als Differenz der $F$-linearen Abbildungen $x \mapsto [b_0 x]$ und $\beta$ ist $\gamma : \mathcal F \to V/U_S$ wohldefiniert und $F$-linear.
   - Für $x = u_B(j)$ gilt $\gamma(u_B(j)) = [b_0 u_B(j)] - [w_B(j)] = [b_0 u_B(j) - w_B(j)] = [G(j)]$.
   - Das Bild von $\gamma$ ist $\{[G(j)] : j \in \mathcal J\} = (U_S + G(\mathcal J))/U_S = \mathcal M / U_S$ mit Dimension $\mu - b$. Korrekt.

4. **Kernaussage $u_1(E) + u_2(E) \subseteq \ker \gamma$ und obere Schranke in (6) (Zeile 209):**
   - Für $h \in E = \ker \psi \subseteq H$ und $i \in \{1, 2\}$ liegt $j^{(i)}(h) = (-a_i h, \delta_{i1} h, \delta_{i2} h)$ in $\mathcal J$ mit $(u_B(j^{(i)}(h)), w_B(j^{(i)}(h))) = -(u_i(h), w_i(h))$.
   - Da **beide** Vorzeichen gemeinsam wechseln, erfüllt $-j^{(i)}(h) \in \mathcal J$ die Gleichungen $u_B(-j^{(i)}(h)) = u_i(h) \in \mathcal F$ und $w_B(-j^{(i)}(h)) = w_i(h)$. (Insbesondere liegt $u_i(E)$ im Definitionsbereich $\mathcal F$ von $\gamma$.)
   - Damit folgt $\beta(u_i(h)) = [w_i(h)]$ und nach (4):
     $$\gamma(u_i(h)) = [b_0 u_i(h)] - [w_i(h)] = [b_0 u_i(h) - w_i(h)] = [c_i \psi(h)] = [0] = 0.$$
   - Da $\ker \gamma$ ein Unterraum von $\mathcal F$ ist, gilt $u_1(E) + u_2(E) \subseteq \ker \gamma$, also $\dim \ker \gamma \ge T$.
   - Der Rangsatz für $\gamma : \mathcal F \to V/U_S$ ergibt
     $$\mu - b = \dim(\mathcal M / U_S) = \dim(\operatorname{im} \gamma) = f - \dim(\ker \gamma) \le f - T,$$
     also $\mu \le b + f - T$. Korrekt.

5. **Untere Schranke $B \le \mu$ in (6) (Zeile 209):**
   - Da $F = k(z)$ unendlich ist und auf $\Omega$ für jede Koordinate $(c_1(\omega), c_2(\omega)) \neq (0, 0)$ gilt ([`scaled_basics_gen`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/FamBasics.lean#L38-L39)), verschwindet $c_\lambda(\omega) = c_1(\omega) + t c_2(\omega)$ für jedes $\omega \in \Omega$ für höchstens ein $t \in F$. Es existiert also $\lambda = (1, t) \in F^2$ mit $c_\lambda(\omega) \neq 0$ für alle $\omega \in \Omega$.
   - Die koordinatenweise Multiplikation mit $c_\lambda$ ist daher auf $V_\Omega$ injektiv. Wegen $\psi(H) \subseteq V_\Omega$ (Nullfortsetzung außerhalb $\Omega$) gilt $\dim(c_\lambda \psi(H)) = \dim \psi(H) = B$.
   - Da $c_\lambda \psi(H) \subseteq G(\mathcal J) \subseteq \mathcal M$ (Schritt 1), folgt $B \le \mu$. Korrekt. (Auch im Randfall $\Omega = \emptyset$ gilt $B = \mu = b = 0 \le f - T$, da $u_1(E) + u_2(E) \subseteq \mathcal F$.)

6. **Folgerung (7): $B + T + q_Y \le 2y$ (Zeilen 211–215):**
   - Aus (6) folgt $B + T \le b + f$. Addition von $q_Y$ liefert mit (5) ($b + q_Y \le y$ und $f \le b + q_Y \le y$):
     $$B + T + q_Y \le (b + q_Y) + f \le y + y = 2y.$$
   - Korrekt. (Auch die Zahlenvergleiche in Zeile 217 mit den Punkten aus #1002 und #1000 — $12+12=24$ statt $30$ bzw. $90+90=180$ statt $204$ — stimmen rechnerisch.)

---

## 3. Antworten auf die drei Leitfragen

1. **Gilt die Faktorisierung auf dem ganzen Raum $\mathcal F = u_B(J^3_0)$, auch wenn der $Y$-Anteil nicht verschwindet?**
   **Ja.** Für zwei Urbilder $j, j' \in \mathcal J$ mit $u_B(j) = u_B(j')$ stimmen die *vollen* Vektoren überein, also insbesondere auch ihre $Y$-Anteile; damit verschwindet die Differenz $u_B(j - j')$ auf allen Koordinaten ($\Omega \cup Y$), selbst wenn $u_B(j)|_Y \neq 0$. Somit gilt $j - j' \in \ker u_B$, und [`moving_second_brent_range'`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeHasse.lean#L376-L387) liefert ohne jede Voraussetzung über $Y$ oder $q_Y$, dass $w_B(j - j') \in U_S$. Wie in Zeile 198 korrekt hervorgehoben, wird gerade *nicht* über $u_B(\cdot)|_\Omega$ faktorisiert (wo das Argument bei $q_Y > 0$ scheitern würde).

2. **Wird $\beta(u_B(j)) = [w_B(j)]$ richtig von $\gamma(x) = [b_0 x] - \beta(x)$ unterschieden?**
   **Ja.** Beide Abbildungen sind in Einleitung (Zeile 14) und §3.2 (Zeilen 194–209) sauber getrennt:
   - $\beta$ trägt die eigentliche Faktorisierung des zweiten Fehlers modulo $U_S$ mit Bild $(U_S + w_B(\mathcal J))/U_S$; auf $u_i(E)$ gilt $\beta(u_i(h)) = [w_i(h)] = [b_0 u_i(h)]$, was modulo $U_S$ im Allgemeinen *nicht* verschwindet.
   - $\gamma(x) = [b_0 x] - \beta(x)$ bildet $u_B(j)$ auf $[G(j)]$ ab, hat das Bild $\mathcal M / U_S$ und vernichtet $u_1(E) + u_2(E)$ exakt wegen des Terms $[b_0 x]$. Der Hinweis in Zeile 207 trifft den Kern genau.

3. **Gilt das Argument in Charakteristik $2$ und in Charakteristik $\neq 2$?**
   **Ja, in beiden Fällen.**
   - **Charakteristik $2$:** Es wird nirgends durch $2$ dividiert. Die kritische Stelle $w_B(\ker u_B) \subseteq U_S$ nutzt [`second_hasse_relation`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeHasse.lean#L339-L372) und [`moving_second_brent_range'`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeHasse.lean#L376-L387) über das Hasse-Paar $(D_1, D_2)$ aus [`exists_hasse_pair`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeHasse.lean#L123-L133), nicht die ältere Version [`moving_second_brent_range`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeBrentMoving.lean#L318-L328) mit `2 ≠ 0`. Auch `finrank_S_inf_L0`, `omega_projection_bound` und die Wahl von $\lambda = (1, t)$ über dem stets unendlichen Körper $F = k(z)$ sind charakteristikfrei.
   - **Charakteristik $\neq 2$:** Hier sind die Vorzeichen echt relevant; sie stimmen durchgehend — insbesondere beim gleichzeitigen Vorzeichenwechsel $(u_i(h), w_i(h)) = -(u_B(j^{(i)}(h)), w_B(j^{(i)}(h)))$, wodurch $\beta(u_i(h)) = +[w_i(h)]$ und $\gamma(u_i(h)) = [b_0 u_i(h) - w_i(h)] = [c_i \psi(h)]$ exakt aufgehen.

---

## 4. Lücken und redaktionelle Kleinigkeiten

Es wurden **keine mathematischen Lücken** in §3.2 (oder den dort genutzten Eingängen aus §2 und §3.1) gefunden. Lediglich zwei harmlose, sofort aus dem Kontext folgende Zwischenschritte sind im Text implizit gelassen:

- **Zeile 135 (§2):** Dass für jedes $\omega \in \Omega$ höchstens ein $t \in F$ die Gleichung $c_\lambda(\omega) = c_1(\omega) + t c_2(\omega) = 0$ löst, nutzt $(c_1(\omega), c_2(\omega)) \neq (0, 0)$ auf dem Rang-zwei-Teil $\Omega$ (in Zeile 66 wird explizit nur $c_1|_Y = c_2|_Y = 0$ erwähnt, während die Äquivalenz aus [`scaled_basics_gen`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/FamBasics.lean#L38-L39) im Hintergrund steht).
- **Zeile 209 (§3.2):** Dass $u_i(h)$ überhaupt im Definitionsbereich $\mathcal F = u_B(\mathcal J)$ von $\gamma$ liegt, wird über die Negation des Richtungspaars aus Zeile 129 implizit mitverwendet ($u_i(h) = u_B(-j^{(i)}(h)) \in \mathcal F$).

Beides sind keine Beweislücken und erfordern keine mathematische Reparatur.

---

**Urteil: trägt.**