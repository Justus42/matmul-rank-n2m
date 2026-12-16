Außerhalb der Stufen, ungeprüft, kein Status.

# Die drei letzten Zustände bei ⟨5,2,5⟩, Länge 38 (Antigravity)

Auftrag: `erkundung/n2n/auftrag-antigravity-rest-525.md`.

## 0. Lesestand, Gelesenes und Ergebnisübersicht

**übernommen (Quelle: Git / Repo).** Erster Commit auf der ersten Elternlinie von `main`, der die Auftragsdatei `erkundung/n2n/auftrag-antigravity-rest-525.md` enthält, ist `a247424e01ceb241369f6e7e7e7c571d3a60cfc1` (`a247424`, Merge Pull Request #1372 von `Justus42/begleitchat-auftraege-445-525-stapleton-lean`; darin eingemergter Anlage-Commit `d28d5e6929d2821b989fd96916e2a6502c68bb0f`). Der Arbeitszweig `antigravity-rest-525` zweigt von `a247424` ab.

**übernommen (Gelesenes).** Gelesen wurden `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14), die Auftragsdatei, `versuche/` (insbesondere `V-S0-astra-block.md`, `V-R4M8-konstant-nr2.md` und `V-R4M-runde3-eigenwert.md`), `erkundung/werkzeugregister.md` (Abschnitt A) sowie unter `erkundung/n2n/`: `antigravity-gegenlesung-astra-s0.md`, `codex-astra-werkzeug-s0.md` (samt `codex-astra-werkzeug-s0/states.py`), `opus-gegenlesung-525-rest-tv.md`, `chatgpt-525-rest-v.md`, `chatgpt-525-werkzeuge.md`, `chatgpt-525-r38-sternprofile.md`, `opus-werkzeuge-n2m-allgemein.md`, `antigravity-rest-4m-m8-konstant.md` und `codex-astra-rest-4m.md`. Keine Subagenten vergeben, keine Fremdmodell-Anfragen gestellt, keine Mails/Posts/Einreichungen.

**hergeleitet (Hauptergebnis, relativ zu den übernommenen Eingängen).** Über jedem Körper (einschließlich Charakteristik 2) werden alle drei nach `antigravity-gegenlesung-astra-s0.md` §3 noch offenen Zustände von $\langle 5,2,5\rangle$ bei Länge 38 ausgeschlossen — mit je einem geschlossenen Ansatz:

1. **ID 75** — $(\rho, l, h, \delta) = (5, 6, 17, 0)$, $\Delta = 1, \gamma = 0$: **ausgeschlossen** (§2). Aus $h = 17$ folgt $\operatorname{rk} H_C \le 2$, sodass für generisches $W \in \operatorname{Gr}(3, X^*)$ der eindimensionale Schnitt $R_z \cap (W \otimes Y^*)$ aus einem Rang-1-Tensor besteht. Ein charakteristikfreies Tangentialraumlemma (Lemma B1) erzwingt, dass die linke Projektion der Rang-1-Varietät eine lineare 2-Ebene $\mathbb P(V_3) \subset \mathbb P(X^*)$ über $F$ ist. Das elementare Polynomwachstumslemma (Lemma A) auf $V_3$ widerspricht in allen Fällen ($k' = 1, 2, \ge 3$) dem Rechtecklemma auf $5 \times 4$ und $5 \times 3$ sowie SN auf $2 \times 5$.
2. **ID 82** — $(\rho, l, h, \delta) = (5, 8, 20, 0)$, $\Delta = 0$, Zweig $\kappa = 2, t_H = 5$, $R_z = R$ konstant ($\dim R = 13$): **ausgeschlossen** (§3). Die Koszul-Projektion auf die letzten beiden Komponenten hat Rang $5 = t_H$, woraus $\ker C'_2 \subseteq \ker C'_3 \cap \ker C'_4$ ($\dim K_W = 2$) und eine exakte Alternative für generisches $W \in \operatorname{Gr}(3, X_k^*)$ folgt: entweder (A) $\dim(R \cap (W \otimes k\lambda_W)) \ge 2$ oder (B') $\exists P \in \operatorname{Gr}(2, W), K \in \operatorname{Gr}(2, Y_k^*)$ mit $\dim(R \cap (P \otimes K)) \ge 3$. Fall (A) fällt sofort gegen `(C23)` auf $5 \times 3$ und `(CONE)` auf $5 \times 4$; Fall (B') liefert über ein zweites Tangentialraumlemma (Lemma B2) eine Hyperebene $H_4 \subset X_k^*$ mit generisch eindimensionaler rechter Faser, deren Spann nach Lemma A ($n = 4$) ebenfalls in allen Fällen ($k' = 1, 2, \ge 3$) gegen `(CONE)`, `(C23)` und SN widerspricht.
3. **ID 71** — $(\rho, l, h, \delta) = (5, 5, 15, 0)$, $\Delta = 2, \gamma = 0$: **ausgeschlossen** (§4). Die drei kommutierenden linearen Matrixbüschel $p_0 T_i^* + p_1 S_i^*$ ($i = 2, 3, 4$) aus `chatgpt-525-rest-v.md` §3.3 charakterisieren den Rang-1-Ort $\Gamma_z \subset \mathbb P(X^*_{\bar F})$ exakt als rein eindimensionale Kurve vom Gesamtgrad $\le 5$ (ohne isolierte Punkte, über die Eigentlichkeit der Fahnenmannigfaltigkeit). Die Produktpunktzählung (Astra §2.1, §3.2 und ein 7-Punkte-Vandermonde-Schluss für Hyperebenen) erzwingt eine eindeutige nicht-entartete Hauptkomponente $\Gamma_z^{\mathrm{main}}$ vom Grad $d \in \{4, 5\}$ und arithmetischem Geschlecht $p_a \le 1$. Alle rationalen und Grad-4-Fälle ($d = 4$ oder $p_a = 0$) fallen über $F$ gegen Astras $3 \times 3$-Rechtecklemma (für $(d, d') = (4, 4)$ mittels einer exakten dualen Koszul-Rechnung, die $\det(H_b) = 0$ erzwingt). Im verbleibenden Fall $d = 5, p_a = 1$ (glatte elliptische, nodale oder kuspidale Quintik, einschließlich inseparabler Charakteristik 2) liegen an generischen Spezialisierungen $z_1 \ne z_2 \in k$ je beide Kurven $E_{z_1}, E_{z_2}$ durch die acht konstanten Punkte $p_1, \dots, p_8 \in R^c$ auf einer eindeutig durch $E_{z_1}$ bestimmten Fläche minimalen Grades 3 in $\mathbb P^4_k$ (glatter kubischer Scroll $\mathbb F_1$ oder Kegel über einer kubischen Raumkurve). Alle 38 Originalzeilen werden auf einer zugehörigen konstanten Scheibe $U \otimes Y_k$ ($\dim U \in \{3, 4\}$) links-statisch oder null; $W(CB) = I$ erzwingt dann $\dim R^+ \ge 5 \dim U \in \{15, 20\}$, gegen $\dim R^+ \le 14$.

**offen.** Alle Herleitungen dieses Berichts sind Prosa ohne unabhängige Gegenlesung, ohne Lean-Formalisierung und ohne Prüfung nach Abschnitt 5 des Protokolls; sie setzen keinen Status. Insbesondere ist die Gesamtaussage $R_K(\langle 5,2,5\rangle) \ge 39$ erst relativ zur gesamten vorherigen Ausschlusskette (insbesondere `opus-gegenlesung-525-rest-tv.md` §5 und `codex-astra-werkzeug-s0.md`) formuliert und bleibt ungeprüft. Es gab keinen gescheiterten Ansatz je Zustand, daher wurde keine neue Datei unter `versuche/` angelegt.

---

## 1. Gemeinsame Grundlagen und neue allgemeine Lemmata

### 1.1 Übernommener Rahmen und $X \leftrightarrow Y$-Selbstdualität

**übernommen (Quellen: `chatgpt-525-werkzeuge.md` §§1–3, `chatgpt-525-rest-v.md` §§1–3, `opus-gegenlesung-525-rest-tv.md` §§2, 5, `codex-astra-werkzeug-s0.md` §§1–3, `antigravity-gegenlesung-astra-s0.md` §§1, 3).** Angenommen, es existiert eine bilineare Zerlegung von $\langle 5,2,5\rangle$ der Länge $r = 38$ über einem Körper. Nach Erweiterung des Konstantenkörpers zum algebraischen Abschluss $k$ arbeiten wir über $F = k(z)$ mit $X = F^5$, $Y = F^5$ (mit konstanten Basen, $X_k = k^5, Y_k = k^5$), nulltermfreien linearen Büscheln $a_t(z) = A_t + z C_t \in X^*$, $b_t(z) = B_t + z J_t \in Y^*$ ($t = 1, \dots, 38$) und konstantem surjektivem Ausgabekanal $W : F^{38} \to X \otimes Y$ mit den vier Brent-Identitäten (B4):
$$W(ab) = 0, \qquad W(\dot a b) = I, \qquad W(a \dot b) = -I, \qquad W(\dot a \dot b) = 0.$$
Die starke Normalisierung (SN) gilt über $\bar F$: $a(x) b(y) \ne 0$ für alle $0 \ne x \in X_{\bar F}$, $0 \ne y \in Y_{\bar F}$. Es ist $R_z = \operatorname{span}_F\{a_t(z) \otimes b_t(z)\} \subseteq X^* \otimes Y^*$ ($\dim_F R_z = 5 + l$), $R^c$ sein größter konstanter Anteil, $R^+$ seine kleinste konstante Hülle. Nach Astras Rechtecklemma (`codex-astra-werkzeug-s0.md` §§2.1–2.2, charakteristikfrei über $F$) gilt für beliebige $F$-Unterräume $U \subseteq X$ ($\dim U = p \ge 1$) und $V \subseteq Y$ ($\dim V = b \ge 1$):
1. $\dim_F(R_z|_{U \otimes V}) \ge p + b - 1 + \mathbf{1}_{\min(p, b) \ge 3}$;
2. unter den nichtverschwindenden Produktzeilen $(a_t|_U) \otimes (b_t|_V)$ gibt es mindestens $p \cdot b$ verschiedene projektive Punkte.

Für konstante Oberräume $R' \subseteq (V \otimes Y_k)^*$ aller eingeschränkten Originalproduktzeilen auf einer konstanten Scheibe $V \subseteq X_k$ ($\dim V = p$) gelten charakteristikfrei (und symmetrisch bei Vertauschung $X \leftrightarrow Y$):
- `(C23)` (`chatgpt-525-rest-v.md` §2.1): $p = 2 \implies \dim R' \ge 8$; $p = 3 \implies \dim R' \ge 10$;
- `(CONE)` (`chatgpt-525-rest-v.md` §2.2): $p = 4 \implies \dim R' \ge 11$; $p = 5 \implies \dim R' \ge 13$.

Nach `antigravity-gegenlesung-astra-s0.md` §3 verbleiben relativ zur Restliste in jeder Charakteristik genau die drei Zustände:
- ID 71: $(\rho, l, h, \delta) = (5, 5, 15, 0)$, $\Delta = 2, \gamma = 0$, $c = 0$, $\dim R_z = 10$;
- ID 75: $(\rho, l, h, \delta) = (5, 6, 17, 0)$, $\Delta = 1, \gamma = 0$, $c = 0$, $\dim R_z = 11$, $\dim R^c = 10$, $\dim R^+ = 13$;
- ID 82: $(\rho, l, h, \delta) = (5, 8, 20, 0)$, $\Delta = 0, \gamma = 0$, $\kappa = 2, t_H = 5, c = 0$, $R_z = R$ konstant ($\dim R = 13$).

**hergeleitet (Selbstdualität unter $X \leftrightarrow Y$).** Zu einer Zerlegung $(a_t, b_t, W)$ definiert die Transposition
$$\tilde a_t(z) := b_t(z), \qquad \tilde b_t(z) := a_t(z), \qquad \tilde W := -\tau \circ W$$
(mit $\tau : X \otimes Y \xrightarrow{\sim} Y \otimes X$, $x \otimes y \mapsto y \otimes x$) in jeder Charakteristik wieder eine Zerlegung von $\langle 5,2,5\rangle$ der Länge 38, die (B4) und (SN) erfüllt: $\tilde W(\tilde a \tilde b) = 0$, $\tilde W(\dot{\tilde a} \tilde b) = -\tau W(a \dot b) = I$, $\tilde W(\tilde a \dot{\tilde b}) = -\tau W(\dot a b) = -I$, $\tilde W(\dot{\tilde a} \dot{\tilde b}) = 0$. Ihr Produktdualraum ist $\tilde R_z = \tau^*(R_z)$, hat also dieselbe Dimension $5 + l$. Da die drei verbleibenden Zustände paarweise verschiedene Werte $l \in \{5, 6, 8\}$ besitzen (und nach §§2–3 ohnehin nur ID 71 bliebe), landet die transponierte Zerlegung stets in demselben Zustand (71, 75 oder 82). Insbesondere sind alle strukturellen Aussagen für ID 71 symmetrisch in $X$ und $Y$.

---

### 1.2 Lemma A: Elementares Polynomwachstumslemma (charakteristikfrei)

**hergeleitet (Lemma A).** Sei $K$ ein beliebiger Körper (beliebiger Charakteristik), $n \ge 2$, $d \ge 0$, $S^{(n)} = K[x_1, \dots, x_n]$ mit $S_1^{(n)} = \operatorname{span}_K\{x_1, \dots, x_n\}$. Für jeden $K$-Unterraum $W \subseteq S_d^{(n)}$ der Dimension $k' \ge 1$ gilt
$$\dim_K\bigl(S_1^{(n)} \cdot W\bigr) \ge f(n, k'),$$
wobei $f(n, k')$ rekursiv definiert ist durch $f(2, k') = k' + 1$ und für $n \ge 3$ durch
$$f(n, k') := \min\left\{\sum_{j=1}^m f(n - 1, u_j) + u_m \;:\; m \ge 1,\; u_1, \dots, u_m \in \mathbb Z_{\ge 1},\; \sum_{j=1}^m u_j = k'\right\}.$$
Insbesondere gelten folgende Werte:

| $n \backslash k'$ | $1$ | $2$ | $3$ | $4$ |
|---:|---:|---:|---:|---:|
| $2$ | $2$ | $3$ | $4$ | $5$ |
| $3$ | $3$ | $5$ | $6$ | $7$ |
| $4$ | $4$ | $7$ | $9$ | $10$ |

Außerdem ist $f(n, k')$ in $k'$ monoton wachsend, sodass für $k' \ge k_0$ stets $\dim_K(S_1^{(n)} \cdot W) \ge f(n, k_0)$ gilt (Übergang zu einem $k_0$-dimensionalen Unterraum $W' \subseteq W$).

**hergeleitet (Beweis).** Induktion nach $n$.
- *Induktionsanfang $n = 2$:* Sei $m = \max\{\deg_{x_2}(p) : 0 \ne p \in W\}$ und wähle $p_0 \in W$ mit $\deg_{x_2}(p_0) = m$. Dann gilt $\deg_{x_2}(x_2 p_0) = m + 1$, während jedes Element von $x_1 W$ in $x_2$ höchstens Grad $m$ hat. Also ist $x_2 p_0 \notin x_1 W$, und da Multiplikation mit $x_1$ im Integritätsbereich $K[x_1, x_2]$ injektiv ist, folgt $\dim_K(x_1 W + x_2 W) \ge \dim_K(x_1 W) + 1 = k' + 1$.
- *Induktionsschritt $n - 1 \to n$ ($n \ge 3$):* Filtriere $W$ nach dem $x_n$-Grad durch $W_{\le e} := \{p \in W : \deg_{x_n}(p) \le e\}$ ($-1 \le e \le d$). Sei $\operatorname{lc}_e : W_{\le e} \to S_{d-e}^{(n-1)}$ das Ablesen des Koeffizienten von $x_n^e$, und setze $U_e := \operatorname{im}(\operatorname{lc}_e) \subseteq S_{d-e}^{(n-1)}$ sowie $u_e := \dim_K U_e$. Da $\ker(\operatorname{lc}_e) = W_{\le e-1}$, gilt $U_e \cong W_{\le e} / W_{\le e-1}$ und folglich $\sum_{e=0}^d u_e = \dim_K W = k'$.
  Analog sei $V_e \subseteq S_{d+1-e}^{(n-1)}$ das Bild von $(S_1^{(n)} \cdot W)_{\le e}$ unter dem Ablesen des Koeffizienten von $x_n^e$; dann gilt $\dim_K(S_1^{(n)} \cdot W) = \sum_{e=0}^{d+1} \dim_K V_e$.
  Sei $E := \{e \in \{0, \dots, d\} : u_e > 0\} = \{e_1 < e_2 < \dots < e_m\}$ ($m \ge 1$).
  - Für jedes $e \in E$ und jedes $\ell \in S_1^{(n-1)}, p \in W_{\le e}$ liegt $\ell p$ in $(S_1^{(n)} \cdot W)_{\le e}$ mit $x_n^e$-Koeffizient $\ell \cdot \operatorname{lc}_e(p)$. Also gilt $S_1^{(n-1)} \cdot U_e \subseteq V_e$, und die Induktionsvoraussetzung ergibt $\dim_K V_e \ge f(n - 1, u_e)$.
  - Für $e_m = \max E$ und jedes $p \in W_{\le e_m}$ liegt $x_n p$ in $(S_1^{(n)} \cdot W)_{\le e_m + 1}$ mit $x_n^{e_m + 1}$-Koeffizient $\operatorname{lc}_{e_m}(p)$. Also gilt $U_{e_m} \subseteq V_{e_m + 1}$, mithin $\dim_K V_{e_m + 1} \ge u_{e_m}$.
  Da $e_m + 1 \notin E$, sind alle Indizes in $E \cup \{e_m + 1\}$ paarweise verschieden, sodass
  $$\dim_K\bigl(S_1^{(n)} \cdot W\bigr) \ge \sum_{j=1}^m \dim_K V_{e_j} + \dim_K V_{e_m + 1} \ge \sum_{j=1}^m f(n - 1, u_{e_j}) + u_{e_m} \ge f(n, k').$$
- *Tabellenwerte:*
  - $n = 3$: $f(3, 1) = 2 + 1 = 3$; $f(3, 2) = \min(3 + 2,\; 2 + 2 + 1) = 5$; $f(3, 3) = \min(4 + 3,\; 3 + 2 + 1,\; 2 + 3 + 2,\; 2 + 2 + 2 + 1) = 6$; $f(3, 4) = \min(5 + 4,\; 4 + 2 + 1,\; 3 + 3 + 2,\; \dots) = 7$.
  - $n = 4$: $f(4, 1) = 3 + 1 = 4$; $f(4, 2) = \min(5 + 2,\; 3 + 3 + 1) = 7$; $f(4, 3) = \min(6 + 3,\; 5 + 3 + 1,\; 3 + 5 + 2,\; 3 + 3 + 3 + 1) = 9$; $f(4, 4) = \min(7 + 4,\; 6 + 3 + 1,\; 5 + 5 + 2,\; 5 + 3 + 3 + 1,\; 12 + 1) = 10$. $\square$

**hergeleitet (Korollar A: Spann rationaler Rang-1-Fasern über $K$).** Sei $K$ ein unendlicher Körper (hier $K = F$ oder $K = k$), $R \subseteq X_K^* \otimes Y_K^*$ ein $K$-Unterraum ($\dim Y_K^* = 5$) und $V \subseteq X_K^*$ ein $K$-Unterraum der Dimension $n_V \ge 2$. Angenommen, für generisches $\alpha \in V$ hat die rechte Faser $F(\alpha) := \{\beta \in Y_K^* : \alpha \otimes \beta \in R\}$ Dimension genau $1$. Setze $K_{\mathrm{bild}} := \operatorname{span}_K\bigl(\bigcup_{\alpha \text{ gen.}} F(\alpha)\bigr) \subseteq Y_K^*$, $k' := \dim_K K_{\mathrm{bild}} \ge 1$, und $N := \operatorname{span}_K\{\alpha \otimes \beta : \alpha \in V \text{ gen.},\; \beta \in F(\alpha)\} \subseteq R \cap (V \otimes K_{\mathrm{bild}})$. Dann gilt
$$\dim_K N \ge f(n_V, k').$$

**hergeleitet (Beweis).** Wähle eine $K$-Basis $e_1, \dots, e_{n_V}$ von $V$ und schreibe $\alpha = \sum_{i=1}^{n_V} x_i e_i$. Die Bedingung $\alpha \otimes \beta \in R$ ist ein homogenes lineares Gleichungssystem $L(x)\beta = 0$ für $\beta \in K^5$, dessen Matrixeinträge homogene Linearformen in $x_1, \dots, x_{n_V}$ über $K$ sind. Da $\dim \ker L(x) = 1$ für generisches $x \in K^{n_V}$, hat $L(x)$ über dem Funktionenkörper $K(x_1, \dots, x_{n_V})$ Rang $4$. Wähle vier Zeilen von $L(x)$, deren $4 \times 5$-Teilmatrix $L_0(x)$ über $K(x_1, \dots, x_{n_V})$ Rang $4$ hat. Ihre fünf vorzeichenbehafteten $4 \times 4$-Minoren $g_1(x), \dots, g_5(x) \in S_4^{(n_V)}$ verschwinden nicht sämtlich und erfüllen $L_0(x) g(x) \equiv 0$, wegen $\ker L(x) = \ker L_0(x)$ über $K(x)$ also $L(x) g(x) \equiv 0$ in $S^{(n_V)}$. Somit liegt $\alpha(x) \otimes g(x)$ für jedes $x \in K^{n_V}$ in $R$, und für generisches $x$ spannt $g(x)$ gerade $F(\alpha(x))$.

Setze $W_g := \operatorname{span}_K\{g_1, \dots, g_5\} \subseteq S_4^{(n_V)}$. Ein Vektor $y \in Y_K$ annulliert $K_{\mathrm{bild}}$ genau dann, wenn $\sum_{j=1}^5 y_j g_j(x) = 0$ für generisches $x \in K^{n_V}$, über unendlichem $K$ also genau dann, wenn $\sum_{j=1}^5 y_j g_j = 0$ in $S_4^{(n_V)}$. Folglich gilt $\dim_K W_g = \dim_K K_{\mathrm{bild}} = k'$. Analog annulliert ein Funktional $\varphi = \sum_{i,j} c_{ij} e_i^* \otimes f_j^* \in (V \otimes Y_K^*)^*$ den Raum $N$ genau dann, wenn $\sum_{i=1}^{n_V} \sum_{j=1}^5 c_{ij} x_i g_j(x) = 0$ in $S_5^{(n_V)}$. Daher ist $\dim_K N = \dim_K(S_1^{(n_V)} \cdot W_g) \ge f(n_V, k')$ nach Lemma A. Keine Charakteristikeinschränkung und keine Körpererweiterung werden verwendet. $\square$

---

### 1.3 Lemma B: Zwei charakteristikfreie Tangentialraum-Lemmata in $\mathbb P^4$

**hergeleitet (Lemma B1: Grad-1-Kriterium für Flächen in $\mathbb P^4$).** Sei $\bar K$ ein algebraisch abgeschlossener Körper (beliebiger Charakteristik) und $Z_1 \subset \mathbb P^4_{\bar K}$ eine abgeschlossene irreduzible Fläche ($\dim Z_1 = 2$). Trifft eine generische 2-Ebene $\mathbb P(W) \subset \mathbb P^4_{\bar K}$ ($W \in \operatorname{Gr}(3, 5)$) die Fläche $Z_1$ in höchstens einem Punkt, so ist $Z_1 = \mathbb P(V_3)$ eine lineare 2-Ebene.

**hergeleitet (Beweis).** Angenommen, $Z_1$ ist keine lineare 2-Ebene. Da $Z_1$ reduziert und irreduzibel ist, ist der glatte Ort $Z_1^{\mathrm{sm}} \subseteq Z_1$ nichtleer Zariski-offen. Für jeden festen Punkt $q_2 \in Z_1^{\mathrm{sm}}$ ist die eingebettete projektive Tangentialebene $T_{q_2} Z_1 \cong \mathbb P^2$ irreduzibel der Dimension $2$; wegen $Z_1 \ne T_{q_2} Z_1$ ist $Z_1^{\mathrm{sm}} \setminus T_{q_2} Z_1$ nichtleer offen. Somit ist die abgeschlossene Bedingung $q_1 \in T_{q_2} Z_1$ auf $Z_1^{\mathrm{sm}} \times Z_1^{\mathrm{sm}}$ echt, und symmetrisch auch $q_2 \in T_{q_1} Z_1$. Es existiert daher ein Paar $(q_1, q_2) \in Z_1^{\mathrm{sm}} \times Z_1^{\mathrm{sm}}$ mit $q_1 \ne q_2$, $q_2 \notin T_{q_1} Z_1$ und $q_1 \notin T_{q_2} Z_1$.

In der Quotientengeradenmenge $\mathbb P(\bar K^5 / \langle q_1, q_2 \rangle) \cong \mathbb P^2$ sind die Bilder von $T_{q_1} Z_1$ und $T_{q_2} Z_1$ je eindimensionale projektive Geraden $\ell_1, \ell_2$ (da $T_{q_i} Z_1 \cap \overline{q_1 q_2} = \{q_i\}$). Wähle einen Punkt $[\mathbb P(W_0)] \in \mathbb P^2 \setminus (\ell_1 \cup \ell_2)$; dann gilt $\mathbb P(W_0) \cap T_{q_i} Z_1 = \{q_i\}$ für $i = 1, 2$.

Betrachte die glatte Inzidenzvarietät der Bisekanten-2-Ebenen
$$\mathcal J := \bigl\{(W, q_1', q_2') \in \operatorname{Gr}(3, 5) \times \bigl((Z_1^{\mathrm{sm}} \times Z_1^{\mathrm{sm}}) \setminus \Delta\bigr) \;:\; q_1', q_2' \in \mathbb P(W)\bigr\}$$
mit der ersten Projektion $p_1 : \mathcal J \to \operatorname{Gr}(3, 5)$. Als $\mathbb P^2$-Bündel über der glatten vierdimensionalen Varietät $(Z_1^{\mathrm{sm}} \times Z_1^{\mathrm{sm}}) \setminus \Delta$ ist $\mathcal J$ glatt von Dimension $4 + 2 = 6 = \dim \operatorname{Gr}(3, 5)$. Im Punkt $(W_0, q_1, q_2) \in \mathcal J$ besteht der Kern des Differentials $dp_1 : T_{(W_0, q_1, q_2)} \mathcal J \to T_{W_0} \operatorname{Gr}(3, 5)$ aus allen Tangentialvektoren $(0, \dot q_1, \dot q_2)$ mit $\dot q_i \in T_{q_i} Z_1 \cap T_{q_i} \mathbb P(W_0)$. Wegen $\mathbb P(W_0) \cap T_{q_i} Z_1 = \{q_i\}$ gilt $T_{q_i} Z_1 \cap T_{q_i} \mathbb P(W_0) = \{0\}$ für $i = 1, 2$, also $\ker(dp_1) = \{0\}$. Da beide Tangentialräume Dimension $6$ haben und $\mathcal J$ glatt ist, ist $dp_1$ ein Isomorphismus, $p_1$ also in $(W_0, q_1, q_2)$ étale und damit dominant. Folglich enthält eine generische 2-Ebene $\mathbb P(W)$ mindestens zwei verschiedene Punkte $q_1', q_2' \in Z_1$, im Widerspruch zur Voraussetzung. Der Beweis benutzt keinerlei Bertini-Satz und gilt in jeder Charakteristik. $\square$

**hergeleitet (Lemma B2: Große Geradenfamilien in $\mathbb P^4$).** Sei $k$ algebraisch abgeschlossen (beliebiger Charakteristik), $\Sigma_2' \subseteq \operatorname{Gr}(2, 5)$ eine irreduzible abgeschlossene Geradenfamilie der Dimension $\dim \Sigma_2' \ge 4$ und $U_1 := \bigcup_{P \in \Sigma_2'} \mathbb P(P) \subseteq \mathbb P^4_k$ ihre abgeschlossene Vereinigung. Dann ist entweder $U_1 = \mathbb P^4_k$ oder $U_1 = \mathbb P(H_4)$ eine Hyperebene ($\dim H_4 = 4$).

**hergeleitet (Beweis).** Die abgeschlossene Inzidenz $I_L := \{([\alpha], P) \in U_1 \times \Sigma_2' : [\alpha] \in \mathbb P(P)\}$ ist ein $\mathbb P^1$-Bündel über $\Sigma_2'$, also irreduzibel von Dimension $\dim I_L = \dim \Sigma_2' + 1 \ge 5$, und die Projektion $\pi : I_L \to U_1$ ist surjektiv. Für einen generischen, daher glatten Punkt $q \in U_1^{\mathrm{sm}}$ hat die Faser $\pi^{-1}(q)$ (die Menge aller Geraden aus $\Sigma_2'$ durch $q$) nach dem Faserdimensionssatz Dimension
$$\dim \pi^{-1}(q) = \dim I_L - \dim U_1 \ge 5 - \dim U_1.$$
Jede in $U_1$ enthaltene Gerade durch $q$ liegt im eingebetteten projektiven Tangentialraum $T_q U_1 \cong \mathbb P^{\dim U_1}$; die Menge aller Geraden durch $q$ in $T_q U_1$ ist $\mathbb P(T_q U_1 / q)$ von Dimension $\dim U_1 - 1$. Somit gilt $5 - \dim U_1 \le \dim U_1 - 1$, also $\dim U_1 \ge 3$.
- Ist $\dim U_1 = 4$, so $U_1 = \mathbb P^4_k$.
- Ist $\dim U_1 = 3$, so gilt $\dim \pi^{-1}(q) \ge 2 = \dim \mathbb P(T_q U_1 / q)$, mithin liegt jede Gerade durch $q$ in der Tangentialhyperebene $T_q U_1 \cong \mathbb P^3$ ganz in $U_1$. Damit gilt $T_q U_1 \subseteq U_1$, und aus Irreduzibilität und Dimensionsgleichheit folgt $U_1 = T_q U_1 = \mathbb P(H_4)$. $\square$

---

### 1.4 Lemma C: Schranke auf konstanten $5 \times 4$-Scheiben

**übernommen / hergeleitet (Lemma C).** Sei $K_0 \subset Y_k$ eine konstante Hyperebene ($\dim K_0 = 4$) und $R' \subseteq (X_k \otimes K_0)^*$ ein konstanter Unterraum, der alle eingeschränkten Originalproduktzeilen $a_t(z) \otimes b_t(z)|_{K_0}$ enthält. Dann gilt charakteristikfrei $\dim R' \ge 11$ (und insbesondere $\dim R' \ge 10$).

**übernommen / hergeleitet (Begründung).** Durch Transposition $X \leftrightarrow Y$ (§1.1) ist dies wörtlich `(CONE)` für $p = 4$ aus `chatgpt-525-rest-v.md` §2.2 (gegengelesen in `opus-gegenlesung-525-rest-tv.md` §2.2, einschließlich Charakteristik 2). Unabhängig davon folgt die für §§2–3 bereits ausreichende Schranke $\dim R' \ge 10$ direkt in drei Zeilen: Wäre $\dim R' < 20$, so gäbe es nach $W(CB) = I$ einen aktiven Index $t$ ($C_t \otimes B_t|_{K_0} \notin R'$), dessen drei Koeffizienten $U'_t \subseteq R' \cap (S_t \otimes K_0^*)$ charakteristikfrei Dimension $3$ haben ($\dim S_t = 2$); Restriktion auf $S_t^\perp \otimes K_0$ ($3 \times 4$) verliert $U'_t$ und hat nach Astras Rechtecklemma Rang $\ge 3 + 4 = 7$, sodass $\dim R' \ge 3 + 7 = 10$. $\square$

---

## 2. Zustand 75: $(\rho, l, h, \delta) = (5, 6, 17, 0)$, $\Delta = 1, \gamma = 0$ — ausgeschlossen

**hergeleitet (ein geschlossener Ansatz: Koszul-Rang-1-Erzwingung, Lemma B1 und Korollar A).** Wir zeigen, dass bereits die Profilzahlen $(\rho, l, h, \delta) = (5, 6, 17, 0)$ zusammen mit SN und Astras Rechtecklemma über jedem Körper (einschließlich Charakteristik 2) widersprüchlich sind — ohne $R^c$ oder $R^+$ zu benötigen.

### Schritt 1: Generischer Rang-1-Schnitt $R_W = F(\alpha_W \otimes \beta_W)$

**hergeleitet.** Für eine generische konstante Basis $(v, x_1, x_2, x_3, x_4)$ von $X_k$ sei $B = b(Y)$, $L = P/B$ ($\dim L = 6$), $f_i : Y \to L$ die Sterne ($i = 1, \dots, 4$), $I = \operatorname{im} f_1$ ($\dim I = \rho = 5$). Dann ist $L/I$ eindimensional; wähle einen Isomorphismus $L/I \cong F$. Die projizierten Sterne $C'_2, C'_3, C'_4 : Y \to L/I \cong F$ sind drei Linearformen $\lambda_2, \lambda_3, \lambda_4 \in Y^*$, die nicht alle verschwinden (da $\sum_{i=1}^4 \operatorname{im} f_i = L$).

Nach `chatgpt-525-rest-v.md` §3.1 (gegengelesen in `opus-gegenlesung-525-rest-tv.md` §2.6) hat die Projektion der Koszul-Abbildung $H : Y^6 \to L^4$ auf die letzten drei Komponenten Rang exakt $15 + \operatorname{rk} H_C$, wobei $H_C : Y^3 \to F^3$ gegeben ist durch
$$H_C(u_{23}, u_{24}, u_{34}) = \bigl(\lambda_3(u_{23}) + \lambda_4(u_{24}),\; -\lambda_2(u_{23}) + \lambda_4(u_{34}),\; -\lambda_2(u_{24}) - \lambda_3(u_{34})\bigr).$$
Aus $h = 17$ folgt $\operatorname{rk} H_C \le 17 - 15 = 2$.

Wären zwei der drei Formen $\lambda_2, \lambda_3, \lambda_4$ linear unabhängig (ohne Beschränkung der Allgemeinheit $\lambda_2, \lambda_3$), so wäre $u \mapsto (\lambda_3(u), -\lambda_2(u))$ surjektiv auf $F^2$ (auch in Charakteristik 2). Variieren von $u_{23}$ bei $u_{24} = u_{34} = 0$ träfe ganz $F^2 \times \{0\} \subset F^3$, und Wahl von $u_{24}$ mit $\lambda_2(u_{24}) \ne 0$ bei $u_{23} = u_{34} = 0$ gäbe $(\lambda_4(u_{24}), 0, -\lambda_2(u_{24}))$ mit nichtverschwindender dritter Koordinate. Dann wäre $\operatorname{rk} H_C = 3 > 2$, Widerspruch.

Folglich gilt $\dim \operatorname{span}_F\{\lambda_2, \lambda_3, \lambda_4\} = 1$, d. h. $\lambda_i = c_i \beta$ ($i = 2, 3, 4$) für ein $0 \ne \beta \in Y^*$ und $(c_2, c_3, c_4) \ne (0, 0, 0)$. Der eindimensionale Raum $R_{v, x_1} := R_z \cap (\langle v, x_1 \rangle^\perp \otimes Y^*)$ ist kanonisch dual zu $P/(B + q_{x_1} B) = L/I$; sein bis auf Skalar eindeutiger Erzeuger $\phi$ erfüllt $\phi(v, -) = \phi(x_1, -) = 0$ und $\phi(x_i, -) = \lambda_i = c_i \beta$ ($i = 2, 3, 4$), ist also ein **Rang-1-Tensor** $\phi = \alpha \otimes \beta$ mit $\alpha \in \langle v, x_1 \rangle^\perp \setminus \{0\}$.

Da die Koszul-Abbildung $H$ bis auf Basiswahl allein von der intrinsischen Bilinearabbildung $M_z : X \otimes Y \to P = (X \otimes Y)/\mathcal L_z$ abhängt und $\operatorname{rk} H \le 17$ eine abgeschlossene (durch das Verschwinden aller $18 \times 18$-Minoren gegebene) Bedingung auf der offenen Menge $\{M_z(v, -) \text{ injektiv}\} \subseteq X_{\bar F}^5$ ist, die auf einer nichtleeren offenen Menge des Zariski-dichten $X_k^5$ gilt, gilt $\operatorname{rk} H \le 17$ auf ganz $X_{\bar F}^5$. Auf der nichtleeren Zariski-offenen Teilmenge $\Omega^\perp \subseteq \operatorname{Gr}(3, X_{\bar F}^*)$, auf der $\dim(R_z \cap (W \otimes Y^*)) = 1$ gilt (nichtleer, da $\rho = 5$ am generischen konstanten Paar), wird $R_z \cap (W \otimes Y^*)$ daher für jedes $W \in \Omega^\perp$ von einem Rang-1-Tensor $\alpha_W \otimes \beta_W$ aufgespannt.

### Schritt 2: Lineare 2-Ebene $\mathbb P(V_3)$ über $F$

**hergeleitet.** Über $\bar F$ sei $\Sigma := \{[\phi] \in \mathbb P(R_z) : \operatorname{rk} \phi = 1\} \subset \mathbb P(R_z)$ der abgeschlossene projektive Rang-1-Ort. Die projektive Inzidenzvarietät
$$\mathcal I := \bigl\{(W, [\alpha \otimes \beta]) \in \operatorname{Gr}(3, X_{\bar F}^*) \times \Sigma \;:\; \alpha \in W\bigr\}$$
hat über jedem $W \in \Omega^\perp$ genau eine einpunktige Faser $p_1^{-1}(W) = \{(W, [\alpha_W \otimes \beta_W])\}$. Wähle eine irreduzible Komponente $\mathcal I_0 \subseteq \mathcal I$, die $\operatorname{Gr}(3, X_{\bar F}^*)$ (Dimension 6) dominiert, und setze $\Sigma_0 := p_2(\mathcal I_0) \subseteq \Sigma$ sowie $Z_1 := \pi_1(\Sigma_0) \subseteq \mathbb P(X_{\bar F}^*)$.

Für jedes $W \in \Omega^\perp$ gilt $\#(Z_1 \cap \mathbb P(W)) = 1$: Einerseits liegt $[\alpha_W]$ in $Z_1 \cap \mathbb P(W)$; andererseits hebt sich jeder Punkt von $Z_1 \cap \mathbb P(W)$ in $\Sigma_0$ und damit in die einpunktige Faser $p_1^{-1}(W)$. Folglich ist $\dim Z_1 \le 2$ (bei $\dim Z_1 \ge 3$ wäre $\dim(Z_1 \cap \mathbb P(W)) \ge 1$). Da über einem generischen $[\alpha] \in Z_1$ ein generisches $W \ni \alpha$ in $\Omega^\perp$ liegt, hat die Faser von $\Sigma_0 \to Z_1$ über generischem $[\alpha]$ Mächtigkeit $1$, also Dimension $0$; die Faser von $\mathcal I_0 \to Z_1$ hat somit Dimension $\dim \operatorname{Gr}(2, 4) = 4$, und $6 = \dim \mathcal I_0 = \dim Z_1 + 4$ gibt $\dim Z_1 = 2$.

Nach **Lemma B1** ist $Z_1 = \mathbb P(V_3)$ eine lineare 2-Ebene ($\dim V_3 = 3$).

*Rationalität von $V_3$ über $F$:* Da $F = k(z)$ unendlich ist, liegt $\operatorname{Gr}(3, X_F^*)$ Zariski-dicht in $\operatorname{Gr}(3, X_{\bar F}^*)$. Für jedes $W \in \Omega^\perp \cap \operatorname{Gr}(3, X_F^*)$ ist der eindimensionale $F$-Raum $R_z \cap (W \otimes Y^*)$ von einer über $F$ definierten Rang-1-Matrix $\alpha_W \otimes \beta_W$ erzeugt, deren linker Faktor $\alpha_W$ (eine nichtverschwindende Spalte) in $X_F^*$ liegt. Da $\mathbb P(W) \cap \mathbb P(V_3) \ne \emptyset$ in $\mathbb P^4$, muss $[\alpha_W] = \mathbb P(W) \cap \mathbb P(V_3)$ gelten. Diese $F$-rationalen Punkte liegen Zariski-dicht in $\mathbb P(V_3)$ (ein echter Unterraum $V' \subsetneq V_3$ würde nur von einer echten abgeschlossenen Menge von $W$ getroffen). Wahl dreier linear unabhängiger solcher $\alpha_{W_1}, \alpha_{W_2}, \alpha_{W_3} \in V_3 \cap X_F^*$ zeigt, dass $V_3$ über $F$ definiert ist.

### Schritt 3: Widerspruch über Korollar A und das Rechtecklemma

**hergeleitet.** Setze $M := R_z \cap (V_3 \otimes Y^*) \subseteq V_3 \otimes Y^*$ (über $F$). Auf dem $F$-rationalen $2 \times 5$-Rechteck $V_3^\perp \otimes Y$ liefert (SN) $\dim_F(R_z|_{V_3^\perp \otimes Y}) \ge 2 + 5 - 1 = 6$, also
$$\dim_F M \le \dim_F R_z - 6 = 11 - 6 = 5.$$
Für generisches $\alpha \in V_3$ existiert ein $W \in \Omega^\perp$ mit $W \cap V_3 = F\alpha$; daher ist die rechte Faser $F(\alpha) = \{\beta \in Y^* : \alpha \otimes \beta \in M\}$ genau eindimensional. Nach **Korollar A** (mit $K = F, n_V = 3$) liefert $N = \operatorname{span}_F\{\alpha \otimes \beta(\alpha) : \alpha \in V_3\} \subseteq M \cap (V_3 \otimes K_{\mathrm{bild}})$ mit $k' := \dim_F K_{\mathrm{bild}} \ge 1$:
$$\dim_F N \ge f(3, k').$$
Fallunterscheidung nach $k'$:
- **$k' = 1$:** $K_{\mathrm{bild}} = F\beta_0$ über $F$, und $N = V_3 \otimes F\beta_0 \subseteq R_z$ hat Dimension $3$. Einschränkung von $R_z$ auf das $F$-rationale $5 \times 4$-Rechteck $X \otimes \ker \beta_0$ liefert
  $$\dim_F\bigl(R_z|_{X \otimes \ker \beta_0}\bigr) \le 11 - 3 = 8 < 9 = 5 + 4,$$
  im Widerspruch zu Astras Rechtecklemma auf $5 \times 4$.
- **$k' = 2$:** $N \subseteq R_z \cap (X^* \otimes K_{\mathrm{bild}})$ hat nach Korollar A Dimension $\dim_F N \ge f(3, 2) = 5$. Einschränkung von $R_z$ auf das $F$-rationale $5 \times 3$-Rechteck $X \otimes K_{\mathrm{bild}}^\perp$ liefert nach Astras Rechtecklemma Rang $\ge 5 + 3 = 8$, also $\dim_F(R_z \cap (X^* \otimes K_{\mathrm{bild}})) \le 11 - 8 = 3 < 5 \le \dim_F N$, Widerspruch.
- **$k' \ge 3$:** Nach Korollar A gilt $\dim_F N \ge f(3, 3) = 6$, im Widerspruch zu $\dim_F N \le \dim_F M \le 5$.

Damit ist **Zustand 75 über jedem Körper (einschließlich Charakteristik 2) ausgeschlossen**. $\square$

---

## 3. Zustand 82: $(\rho, l, h, \delta) = (5, 8, 20, 0)$, $\Delta = 0, \kappa = 2, t_H = 5$ — ausgeschlossen

**hergeleitet (ein geschlossener Ansatz: Koszul-Alternative bei $t_H = 5$, Lemma B2 und Korollar A).** Hier ist $R = R_z$ konstant (über $k = \bar k$ definiert) von Dimension $5 + 8 = 13$. Der Zweig $\kappa = 1$ ist bereits nach `codex-astra-werkzeug-s0.md` §3.1 ausgeschlossen; es verbleibt allein $\kappa = 2, t_H = 5$.

### Schritt 1: Exakte Koszul-Alternative bei $\kappa = 2, q = 3, t_H = 5$

**hergeleitet.** Wähle eine generische konstante Basis $(v, x_1, x_2, x_3, x_4)$ von $X_k$ und setze $W := \langle v, x_1 \rangle^\perp \in \operatorname{Gr}(3, X_k^*)$. Dann ist $f_1 : Y_k \xrightarrow{\sim} I \subset L$ ein Isomorphismus ($\dim I = 5, \dim L = 8$), $Q := L/I$ hat Dimension $3$, die projizierten Sterne $C'_2, C'_3, C'_4 : Y_k \to Q$ spannen mit ihren Bildern ganz $Q$ auf, haben Maximalrang $\kappa = 2$ (insbesondere $\operatorname{rk} C'_2 = 2$ für generisches $x_2$), und die Rest-Koszul-Abbildung $H_C : Y_k^3 \to Q^3$,
$$H_C(u_{23}, u_{24}, u_{34}) = \bigl(C'_3(u_{23}) + C'_4(u_{24}),\; -C'_2(u_{23}) + C'_4(u_{34}),\; -C'_2(u_{24}) - C'_3(u_{34})\bigr),$$
hat Rang $t_H = 5$ (aus `chatgpt-525-rest-v.md` §3.1: $5 = b_0 \le t_H \le h - 15 = 5$).

Sei $I_2 := \operatorname{im} C'_2 \subset Q$ ($\dim I_2 = 2$) und betrachte die Projektion $\pi_{34} \circ H_C : Y_k^3 \to Q \oplus Q$ auf die letzten beiden Komponenten:
$$\pi_{34}(H_C(u_{23}, u_{24}, u_{34})) = \bigl(-C'_2(u_{23}) + C'_4(u_{34}),\; -C'_2(u_{24}) - C'_3(u_{34})\bigr).$$
- Setzen von $u_{34} = 0$ trifft ganz $I_2 \oplus I_2$ (Dimension $4$).
- Modulo $I_2 \oplus I_2$ liefert $u_{34}$ die Abbildung $u_{34} \mapsto (\mu_4(u_{34}), -\mu_3(u_{34})) \in (Q/I_2)^2 \cong k^2$, wobei $\mu_i := \overline{C'_i} : Y_k \to Q/I_2 \cong k$ ($i = 3, 4$). Wegen $\sum_{i=2}^4 \operatorname{im} C'_i = Q$ ist $(\mu_3, \mu_4) \ne (0, 0)$, sodass dieser Quotient mindestens Rang $1$ hat.
- Wären $\mu_3, \mu_4$ linear unabhängig, hätte $\pi_{34} \circ H_C$ Rang $4 + 2 = 6 > 5 = \operatorname{rk} H_C$, Widerspruch.

Folglich gilt $\dim \operatorname{span}_k\{\mu_3, \mu_4\} = 1$ und $\operatorname{rk}(\pi_{34} \circ H_C) = 5 = \operatorname{rk} H_C$. Somit ist $\pi_{34}|_{\operatorname{im} H_C}$ ein Isomorphismus, also $\ker(\pi_{34} \circ H_C) \subseteq \ker H_C$. Daraus folgen zwei Konsequenzen (in jeder Charakteristik):
1. Für jedes $u_{23} \in \ker C'_2$ liegt $(u_{23}, 0, 0)$ in $\ker(\pi_{34} \circ H_C)$, sodass die erste Komponente $C'_3(u_{23})$ verschwindet; analog ergibt $(0, u_{24}, 0)$ mit $u_{24} \in \ker C'_2$, dass $C'_4(u_{24}) = 0$. Also gilt
   $$M_W := \ker C'_2 \cap \ker C'_3 \cap \ker C'_4 = \ker C'_2, \qquad \dim(Y_k / M_W) = \operatorname{rk} C'_2 = 2.$$
   Damit liegt $R_W := R \cap (W \otimes Y_k^*)$ ($\dim R_W = 3$) in $W \otimes K_W$, wobei $K_W := M_W^\perp \subset Y_k^*$ Dimension $2$ hat.
2. Nach einem invertierbaren Basiswechsel in $\operatorname{span}_k\{x_3, x_4\}$ (der $W$, $C'_2$, $M_W$, $\operatorname{rk} H_C = 5$ und $\ker(\pi_{34} \circ H_C) \subseteq \ker H_C$ erhält) gilt $\mu_4 = 0$ und $\mu_3 = \lambda_0 \in K_W \setminus \{0\}$. Identifiziere $\bar Y := Y_k / M_W$ vermöge des Isomorphismus $C'_2 : \bar Y \xrightarrow{\sim} I_2$ mit $I_2$ und schreibe $Q = I_2 \oplus k e_3$. Dann lauten die induzierten Abbildungen auf $I_2$:
   $$C'_2(u) = (u, 0), \qquad C'_4(u) = (A u, 0), \qquad C'_3(u) = (B u, \lambda_0(u))$$
   mit $A, B \in \operatorname{End}_k(I_2)$ und $0 \ne \lambda_0 \in I_2^*$. Wähle $0 \ne w_0 \in \ker \lambda_0 \subset I_2$. Dann liegt $(u_{23}, u_{24}, u_{34}) = (A w_0, -B w_0, w_0) \in I_2^3$ in $\ker(\pi_{34} \circ H_C)$:
   $$-C'_2(A w_0) + C'_4(w_0) = (0, 0), \qquad -C'_2(-B w_0) - C'_3(w_0) = (B w_0 - B w_0, -\lambda_0(w_0)) = (0, 0).$$
   Also verschwindet die erste Komponente von $H_C$:
   $$C'_3(A w_0) + C'_4(-B w_0) = \bigl((B A - A B) w_0,\; \lambda_0(A w_0)\bigr) = (0, 0).$$
   Aus $\lambda_0(A w_0) = 0$ folgt $A w_0 = \alpha w_0$ für ein $\alpha \in k$, und damit $A(B w_0) = B(A w_0) = \alpha (B w_0)$. Da $\dim I_2 = 2$, tritt genau einer der beiden folgenden Fälle ein:
   - **Fall (A) ($B w_0 \in k w_0$):** Dann erhalten sowohl $A$ als auch $B$ die Gerade $k w_0 = \ker \lambda_0$. Wähle $0 \ne q_2 \in I_2^* \subset Q^*$ mit $q_2(w_0) = 0$ ($q_2(e_3) = 0$) und setze $q_3 := e_3^* \in Q^*$. Die beiden linear unabhängigen Funktionale $q_2, q_3 \in Q^*$ annullieren $C'_2(w_0), C'_3(w_0), C'_4(w_0)$ (und trivial $M_W$), sodass die entsprechenden beiden linear unabhängigen Elemente $\phi_2, \phi_3 \in R_W = Q^*$ auf ganz $X_k \otimes \ker \lambda_0$ verschwinden. Folglich gilt $\phi_2, \phi_3 \in R \cap (W \otimes k \lambda_0)$, also
     $$\exists\, [\lambda] \in \mathbb P(Y_k^*) \;:\; \dim\bigl(R \cap (W \otimes k \lambda)\bigr) \ge 2. \tag{A}$$
   - **Fall (B') ($B w_0 \notin k w_0$):** Dann bilden $\{w_0, B w_0\}$ eine Basis von $I_2$ aus $\alpha$-Eigenvektoren von $A$, also $A = \alpha I_2$ und $C'_4 - \alpha C'_2 = 0$. Somit verschwindet ganz $R_W$ auf $x_4 - \alpha x_2$; mit der 2-Ebene $P := W \cap \langle x_4 - \alpha x_2 \rangle^\perp \in \operatorname{Gr}(2, W)$ und $K := K_W \in \operatorname{Gr}(2, Y_k^*)$ gilt $R_W \subseteq P \otimes K$, also
     $$\exists\, P \in \operatorname{Gr}(2, W),\; \exists\, K \in \operatorname{Gr}(2, Y_k^*) \;:\; \dim\bigl(R \cap (P \otimes K)\bigr) \ge 3. \tag{B'}$$

*(Rechnerische Kontrolle:* Eine erschöpfende Aufzählung aller $3 \times 2$-Tripel $(C'_2, C'_3, C'_4)$ mit $\operatorname{rk} H_C \le 5$ über $\mathbb F_2$ — 720 Fälle — und aller normierten Tripel über $\mathbb F_3$ — 891 Fälle — bestätigt diese Alternative ohne eine einzige Ausnahme.)*

Beide Bedingungen (A) und (B') definieren als Projektionen abgeschlossener projektiver Inzidenzvarietäten **abgeschlossene** Teilmengen der irreduziblen Grassmannschen $\operatorname{Gr}(3, X_k^*)$. Da ihre Vereinigung eine nichtleere offene Menge überdeckt, gilt mindestens eine der Bedingungen (A) oder (B') für **alle** $W \in \operatorname{Gr}(3, X_k^*)$.

### Schritt 2: Ausschluss von Fall (A)

**hergeleitet.** Angenommen, (A) gilt für alle $W \in \operatorname{Gr}(3, X_k^*)$. Für $\lambda \in Y_k^* \setminus \{0\}$ setze $L(\lambda) := \{\alpha \in X_k^* : \alpha \otimes \lambda \in R\}$. Wähle eine irreduzible Komponente $\mathcal I_0$ der Inzidenz $\{(W, [\lambda]) \in \operatorname{Gr}(3, X_k^*) \times \mathbb P(Y_k^*) : \dim(W \cap L(\lambda)) \ge 2\}$, die $\operatorname{Gr}(3, X_k^*)$ (Dimension $6$) dominiert, und setze $S := \pi_2(\mathcal I_0) \subseteq \mathbb P(Y_k^*)$ ($d_S := \dim S$). Für generisches $[\lambda] \in S$ sei $\ell := \dim L(\lambda) \ge 2$.
- Wäre $d_S \ge 1$, so enthielte $S$ zwei linear unabhängige $\lambda_1, \lambda_2$ mit $\dim L(\lambda_i) \ge \ell \ge 2$. Mit $T := \langle \lambda_1, \lambda_2 \rangle \subset Y_k^*$ ($\dim T = 2$) läge $L(\lambda_1) \otimes \lambda_1 \oplus L(\lambda_2) \otimes \lambda_2$ (Dimension $\ge 4$) in $R \cap (X_k^* \otimes T)$, sodass Einschränkung auf die konstante $5 \times 3$-Scheibe $X_k \otimes T^\perp$ höchstens Dimension $13 - 4 = 9 < 10$ ließe, im Widerspruch zu `(C23)` auf $5 \times 3$.
- Also gilt $d_S = 0$ (ein einzelnes $[\lambda_0]$), und die Faser $\{W \in \operatorname{Gr}(3, 5) : \dim(W \cap L(\lambda_0)) \ge 2\}$ muss ganz $\operatorname{Gr}(3, 5)$ (Dimension $6$) sein. Für $\ell = 2$ hat diese Faser Dimension $2$, für $\ell = 3$ Dimension $\dim \operatorname{Gr}(2, 3) + \dim \mathbb P^2 = 4 < 6$. Somit gilt $\ell \ge 4$. Einschränkung von $R$ auf die konstante $5 \times 4$-Scheibe $X_k \otimes \ker \lambda_0$ verliert $L(\lambda_0) \otimes \lambda_0$ (Dimension $\ge 4$) und lässt höchstens Dimension $13 - 4 = 9$, im Widerspruch zu **Lemma C** ($\ge 11$, bzw. $\ge 10$).

### Schritt 3: Ausschluss von Fall (B')

**hergeleitet.** Angenommen, (B') gilt für alle $W \in \operatorname{Gr}(3, X_k^*)$. Setze
$$\Sigma_2 := \bigl\{P \in \operatorname{Gr}(2, X_k^*) \;:\; \exists\, K \in \operatorname{Gr}(2, Y_k^*),\; \dim(R \cap (P \otimes K)) \ge 3\bigr\} \subseteq \operatorname{Gr}(2, X_k^*).$$
Da für jedes feste $P \in \Sigma_2$ die Menge der $W \in \operatorname{Gr}(3, X_k^*)$ mit $P \subset W$ ein $\mathbb P^2$ (Dimension $2$) ist und jedes $W \in \operatorname{Gr}(3, X_k^*)$ ein $P \in \Sigma_2$ enthält, existiert eine irreduzible Komponente $\Sigma_2' \subseteq \Sigma_2$ der Dimension $\dim \Sigma_2' \ge 6 - 2 = 4$.

Für jedes $P \in \Sigma_2'$ (mit zugehörigem $K$, $\dim P = \dim K = 2$) und jedes $\alpha \in P \setminus \{0\}$ liegen $\alpha \otimes K$ (Dimension $2$) und $R \cap (P \otimes K)$ (Dimension $\ge 3$) im vierdimensionalen Raum $P \otimes K$; ihr Schnitt hat Dimension $\ge 2 + 3 - 4 = 1$. Somit ist für jedes $[\alpha] \in U_1 := \bigcup_{P \in \Sigma_2'} \mathbb P(P) \subseteq \mathbb P(X_k^*)$ die rechte Faser $F(\alpha) = \{\beta \in Y_k^* : \alpha \otimes \beta \in R\}$ nichtnull.

Nach **Lemma B2** ist entweder $U_1 = \mathbb P(H_4)$ eine Hyperebene oder $U_1 = \mathbb P(X_k^*)$. Wähle in beiden Fällen eine konstante Hyperebene $H_4 \subset X_k^*$ ($\dim H_4 = 4$) mit $\mathbb P(H_4) \subseteq U_1$.
- Für alle $\alpha \in H_4 \setminus \{0\}$ gilt $\dim F(\alpha) \ge 1$.
- Wäre $\dim F(\alpha) \ge 2$ für generisches $\alpha \in H_4$, so wegen der Oberhalbstetigkeit der Faserdimension für alle $\alpha \in H_4 \setminus \{0\}$. Für zwei linear unabhängige $\alpha_1, \alpha_2 \in H_4$ und $P := \langle \alpha_1, \alpha_2 \rangle$ läge $\alpha_1 \otimes F(\alpha_1) \oplus \alpha_2 \otimes F(\alpha_2)$ (Dimension $\ge 4$) in $R \cap (P \otimes Y_k^*)$, sodass auf der konstanten $3 \times 5$-Scheibe $P^\perp \otimes Y_k$ höchstens Dimension $13 - 4 = 9 < 10$ bliebe, gegen `(C23)` auf $3 \times 5$.
- Also gilt $\dim F(\alpha) = 1$ für generisches $\alpha \in H_4$.

Wende nun **Korollar A** (mit $K = k, V = H_4, n_V = 4$) auf $R$ an: Für $K_{\mathrm{bild}} = \operatorname{span}_k(\bigcup_{\alpha \in H_4 \text{ gen.}} F(\alpha))$, $k' := \dim_k K_{\mathrm{bild}} \ge 1$ und $N := \operatorname{span}_k\{\alpha \otimes \beta : \alpha \in H_4 \text{ gen.},\; \beta \in F(\alpha)\} \subseteq R \cap (H_4 \otimes K_{\mathrm{bild}})$ gilt $\dim_k N \ge f(4, k')$:
- **$k' = 1$:** $K_{\mathrm{bild}} = k\beta_0$, $N = H_4 \otimes k\beta_0 \subseteq R$ (Dimension $4$). Einschränkung auf $X_k \otimes \ker \beta_0$ ($5 \times 4$) gibt Dimension $\le 13 - 4 = 9 < 11$ (bzw. $< 10$), gegen **Lemma C**.
- **$k' = 2$:** $\dim_k N \ge f(4, 2) = 7$, während $N \subseteq R \cap (X_k^* \otimes K_{\mathrm{bild}})$ nach `(C23)` auf $X_k \otimes K_{\mathrm{bild}}^\perp$ ($5 \times 3$, Rang $\ge 10$) höchstens Dimension $13 - 10 = 3$ hat. Widerspruch ($7 \le 3$).
- **$k' \ge 3$:** $\dim_k N \ge f(4, 3) = 9$, während $N \subseteq R \cap (H_4 \otimes Y_k^*)$ nach (SN) auf $H_4^\perp \otimes Y_k$ ($1 \times 5$, Rang $5$) höchstens Dimension $13 - 5 = 8$ hat. Widerspruch ($9 \le 8$).

Damit ist **Zustand 82 über jedem Körper (einschließlich Charakteristik 2) ausgeschlossen**. $\square$

---

## 4. Zustand 71: $(\rho, l, h, \delta) = (5, 5, 15, 0)$, $\Delta = 2, \gamma = 0$ — ausgeschlossen

**hergeleitet (Vorbemerkung: strukturelle Grenze für festes $z$).** Für eine glatte elliptische Quintik $E \subset \mathbb P^4$ mit $X = Y = H^0(E, \mathcal O_E(5\infty))$ ($\dim = 5$) hat das Produktbild $P = H^0(E, \mathcal O_E(10\infty))$ Dimension $10$ ($l = 5$) und $AP = H^0(E, \mathcal O_E(15\infty))$ Dimension $15$ ($h = 15$), erfüllt (SN), alle Profilzahlen $(5, 5, 15, 0)$, $P = B \oplus q_1 B$, $AP = B \oplus q_1 B \oplus q_1^2 B$ sowie Astras Rechtecklemma $\dim(U \cdot V) \ge p + b$ für jedes $p, b \ge 3$ (rechnerisch auch über $\mathbb F_{101}$ an $y^2 = x^3 + x + 1$ überprüft). Kein rein an einem einzelnen festen $z$ operierendes Argument ohne die $z$-Abhängigkeit ($R^c, R^+$, lineare Büschel und $W(CB) = I$) kann daher ID 71 ausschließen. Der folgende geschlossene Ansatz klassifiziert zunächst den Rang-1-Ort $\Gamma_z$ bei festem $z$ und führt dann den verbleibenden Fall $d = 5, p_a = 1$ über die $z$-Variation und die acht konstanten Punkte in $R^c$ auf einen Widerspruch zu $W(CB) = I$ und $\dim R^+ \le 14$.

### Schritt 1: Exakte Struktur von $R^c$ und $R^+$

**hergeleitet.** Nach `codex-astra-werkzeug-s0.md` §3.2 (übernommen, gegengelesen in `antigravity-gegenlesung-astra-s0.md` §1.2) gelten bei ID 71 ($\dim R_z = 10, \Delta = 2, \gamma = 0$):
1. Je drei verschiedene Produktpunkte in $R_z$ haben auf jeder Seite linear unabhängige Faktoren; je fünf verschiedene Produktpunkte in $R_z$ sind linear unabhängig.
2. Der acht-dimensionale $A$-stabile Raum $D^\vee = T = A D^\vee \subset H^\vee \simeq R_z$ zerfällt nach links-statischen Punktklassen, und sein gesamter Funktionalraum liegt in $R^c$, also $\dim R^c \ge 8$.
3. Jede statische Klasse $I$ von $D^\vee$ hat $d_I = \dim D_I^\vee = 1$: Hätte sie $d_I \ge 2$, so verlöre Einschränkung von $R_z$ auf $\ker(p_I) \otimes Y$ ($4 \times 5$) den Block $p_I \otimes W_I \subseteq R^c \subseteq R_z$ (Dimension $d_I \ge 2$) und ließe höchstens Dimension $10 - 2 = 8 < 9$, im Widerspruch zu Astras Rechtecklemma auf $4 \times 5$.
4. Wäre $\dim R^c \ge 9$, so ergänzte höchstens eine Originalproduktzeile (deren drei Koeffizienten höchstens drei Dimensionen beitragen) $R^c$ zu $R_z$, sodass $\dim R^+ \le 9 + 3 = 12 < 13$, im Widerspruch zu `(CONE)`.

Folglich gilt exakt $\dim R^c = 8$,
$$R^c = \bigoplus_{i=1}^8 k (p_i \otimes w_i)$$
mit acht paarweise nichtproportionalen konstanten Formen $p_1, \dots, p_8 \in X_k^*$ (je drei unabhängig) und acht paarweise nichtproportionalen konstanten Formen $w_1, \dots, w_8 \in Y_k^*$ (je drei unabhängig), und zwei Originalproduktzeilen ergänzen $R^c$ zu $R_z$, sodass
$$13 \le \dim R^+ \le 8 + 3 + 3 = 14.$$

### Schritt 2: Charakterisierung des Rang-1-Orts $\Gamma_z$ durch kommutierende Büschel

**hergeleitet.** Nach `chatgpt-525-rest-v.md` §3.3 (übernommen, gegengelesen in `opus-gegenlesung-525-rest-tv.md` §2.6) gilt für eine generische Basis $(x_0, x_1, x_2, x_3, x_4)$ von $X$ die direkte Zerlegung $P = B \oplus q_1 B$, $AP = B \oplus q_1 B \oplus q_1^2 B$, und für $i = 2, 3, 4$ gibt es eindeutige $F$-lineare Endomorphismen $T_i, S_i \in \operatorname{End}_F(Y)$ mit $q_i b(y) = b(T_i y) + q_1 b(S_i y)$ ($\forall y \in Y$) und
$$[T_i, T_j] = [S_i, S_j] = 0, \qquad [T_i, S_j] + [S_i, T_j] = 0 \qquad (i, j \in \{2, 3, 4\}).$$
Dualisieren ergibt, dass die drei linearen Matrixbüschel $M_i(p_0, p_1) := p_0 T_i^* + p_1 S_i^* \in \operatorname{End}_F(Y^*)$ ($i = 2, 3, 4$) für alle $(p_0, p_1)$ paarweise kommutieren.

Für $p \in X_{\bar F}^* \setminus \{0\}$ (mit Koordinaten $p_j := p(x_j)$) und $w \in Y_{\bar F}^* \setminus \{0\}$ gilt **genau dann** $p \otimes w \in R_z = P^*$, wenn
$$\bigl(p_0 T_i^* + p_1 S_i^*\bigr) w = p_i w \qquad \text{für } i = 2, 3, 4.$$
*Begründung:* Liegt $p \otimes w \in P^*$, so liefert Anwendung auf $q_i b(y) = b(T_i y) + q_1 b(S_i y)$ unmittelbar $p_i w(y) = p_0 w(T_i y) + p_1 w(S_i y)$. Umgekehrt definiert jedes Paar $(p, w)$ mit dieser Gleichung über $\varphi(b(y)) := p_0 w(y)$, $\varphi(q_1 b(y)) := p_1 w(y)$ ein wohldefiniertes Funktional $\varphi \in (B \oplus q_1 B)^* = P^*$, das auch auf $q_i b(y)$ mit $p_i w(y)$ übereinstimmt, also $\varphi = p \otimes w \in R_z$.

Setze $\Gamma_z := \{[p] \in \mathbb P(X_{\bar F}^*) : \exists\, w \in Y_{\bar F}^* \setminus \{0\},\; p \otimes w \in R_z\}$.
- $\Gamma_z$ trifft die 2-Ebene $\{p_0 = p_1 = 0\}$ nicht (aus $p_0 = p_1 = 0$ folgt $p_i w = 0$, also $p = 0$).
- *Keine isolierten Punkte (charakteristikfrei):* Über dem algebraischen Abschluss $L = \overline{\bar F(t)}$ ($t = p_1 / p_0$) sind die drei kommutierenden $5 \times 5$-Matrizen $M_i(1, t)$ ($i = 2, 3, 4$) simultan obere-dreiecksförmig darstellbar (Induktion nach der Dimension über ein gemeinsames Eigenvektorpaar). Eine zugehörige vollständige Fahne $F_\bullet(t)$ ist über einem endlichen Funktionenkörper $K / \bar F(t)$ (glatte projektive Kurve $\widetilde C \to \mathbb P^1_{\bar F}$) definiert; da die vollständige Fahnenmannigfaltigkeit $\mathcal Fl(5)$ projektiv ist, setzt sich $F_\bullet$ zu einem Morphismus $\widetilde C \to \mathcal Fl(5)$ fort. Über jedem $t_0 \in \mathbb A^1_{\bar F}$ und einem Punkt $\tilde t_0 \in \widetilde C$ über $t_0$ bleibt die spezialisierte Fahne $F_\bullet(\tilde t_0)$ wegen der Abgeschlossenheit der Invarianzbedingung unter allen $M_i(1, t_0)$ invariant. In einer an $F_\bullet(\tilde t_0)$ angepassten Basis sind $M_2(1, t_0), M_3(1, t_0), M_4(1, t_0)$ simultan obere-dreiecksförmig mit Diagonaltripeln $(d_{2,r}(\tilde t_0), d_{3,r}(\tilde t_0), d_{4,r}(\tilde t_0))$ ($r = 1, \dots, 5$), die Grenzwerte der generischen Eigenwertfunktionen entlang $\widetilde C$ sind. Jeder gemeinsame Eigenwert $(p_2, p_3, p_4)$ an $t_0$ muss als Diagonaltripel auftreten (abgelesen an der letzten nichtverschwindenden Koordinate eines gemeinsamen Eigenvektors); dasselbe gilt bei $p_0 = 0$ über $s = p_0 / p_1$.
- Daher ist $\Gamma_z = \Gamma_1 \cup \dots \cup \Gamma_s$ rein eindimensional (jeder Punkt liegt auf dem Bild eines Zweigs $\tilde t \mapsto [1 : t : d_{2,r}(\tilde t) : d_{3,r}(\tilde t) : d_{4,r}(\tilde t)]$). Da $(x_0, x_1)$ generisch gewählt ist, ist eine generische Hyperebene $\{p_1 = t_0 p_0\}$ des Büschels durch $\{p_0 = p_1 = 0\}$ eine generische Hyperebene in $\mathbb P^4_{\bar F}$ und trifft jede irreduzible Komponente $\Gamma_j$ transversal in $\deg(\Gamma_j)$ paarweise verschiedenen Punkten (charakteristikfrei), die alle unter den höchstens $5$ gemeinsamen Eigenwerten von $(M_2(1, t_0), M_3(1, t_0), M_4(1, t_0))$ vorkommen. Somit gilt
  $$\sum_{j=1}^s \deg(\Gamma_j) \le 5.$$

### Schritt 3: Produktpunktzählung, Hauptkomponente und $p_a \le 1$

**hergeleitet.** Nach Astras §2.1 auf $5 \times 5$ gibt es unter den $38$ Originalproduktzeilen mindestens $25$ verschiedene projektive Produktpunkte $[a_t(z) \otimes b_t(z)]$; da nach Schritt 1 keine zwei verschiedenen Produktpunkte denselben linken Faktor teilen, liefern sie mindestens $25$ paarweise verschiedene **$F$-rationale Punkte** $[a_t(z)] \in \Gamma_z(F)$ (darunter die $8$ konstanten Punkte $[p_1], \dots, [p_8]$).

Wir beschränken die Anzahl dieser $F$-rationalen Produktpunkte auf kleinen geometrischen Teilmengen:
- *Gerade $\mathbb P(S) \subset \mathbb P(X^*)$ ($\dim S = 2$):* höchstens **$2$** Produktpunkte. Andernfalls spannen zwei der $F$-rationalen Punkte $S$ über $F$ auf ($S$ ist $F$-rational), und drei unabhängige Produktpunkte in $R_z \cap (S \otimes Y^*)$ lassen auf $S^\perp \otimes Y$ ($3 \times 5$) höchstens Rang $10 - 3 = 7 < 8$, gegen Astras Rechtecklemma.
- *2-Ebene $\mathbb P(V_3) \subset \mathbb P(X^*)$ ($\dim V_3 = 3$):* höchstens **$4$** Produktpunkte. Andernfalls spannen sie $V_3$ über $F$ auf (höchstens $2$ auf einer Geraden), und fünf nach Schritt 1 unabhängige Produktpunkte in $R_z \cap (V_3 \otimes Y^*)$ lassen auf $V_3^\perp \otimes Y$ ($2 \times 5$) höchstens Rang $10 - 5 = 5 < 6$, gegen (SN).
- *Beliebige Hyperebene $\mathbb P(H_4) \subset \mathbb P(X^*)$ ($\dim H_4 = 4$):* höchstens **$6$** Produktpunkte. *Beweis:* Angenommen, sieben verschiedene $F$-rationale Produktpunkte $a_1 \otimes b_1, \dots, a_7 \otimes b_7 \in R_z$ haben $a_r \in H_4$. Sie liegen nicht in einem 3-Raum (höchstens $4$), spannen also $H_4$ über $F$ auf ($H_4$ ist $F$-rational). Nach (SN) auf $H_4^\perp \otimes Y$ ($1 \times 5$) hat $M_H := R_z \cap (H_4 \otimes Y^*)$ Dimension höchstens $10 - 5 = 5$; da je fünf der sieben Produktpunkte nach Schritt 1 linear unabhängig sind, gilt $\dim_F M_H = 5$. Ihr zweidimensionaler Relationsraum $R_{\mathrm{rel}} \subset F^7$ hat an je zwei Stellen unabhängige Koordinatenfunktionale (sonst gäbe es eine Relation der Länge $\le 5$), besitzt also über dem unendlichen Körper $F$ eine Basis $(\lambda_r), (\lambda_r t_r)$ mit $\lambda_r \ne 0$ und paarweise verschiedenen $t_1, \dots, t_7 \in F$. Für die Spaltenräume $L \subset F^7$ von $[a_1, \dots, a_7]^T$ ($\dim L = 4$) und $B' \subset F^7$ von $[b_1, \dots, b_7]^T$ ($\dim B' \ge 3$, da je drei $b_r$ unabhängig sind) gilt mit $T = \operatorname{diag}(t_1, \dots, t_7)$:
  $$L + T L \subseteq (\operatorname{diag}(\lambda_r) B')^\perp \implies \dim(L + T L) \le 7 - \dim B' \le 4 = \dim L.$$
  Somit ist $T L = L$. Ein unter $T = \operatorname{diag}(t_1, \dots, t_7)$ mit paarweise verschiedenen Eigenwerten $t_r$ invarianter $4$-dimensionaler Unterraum $L \subset F^7$ wird von vier Standardbasisvektoren aufgespannt; die übrigen drei Zeilen $a_r$ wären identisch null, Widerspruch!

Da jede Komponente vom Grad $\le 3$ und jede entartete Komponente vom Grad $4$ oder $5$ in einer Hyperebene liegt und somit höchstens $6$ Produktpunkte trägt, trügen lauter solche Komponenten zusammen höchstens $6 + 4 = 10 < 25$ Produktpunkte. Folglich besitzt $\Gamma_z$ eine **eindeutige nicht-entartete irreduzible Hauptkomponente** $\Gamma_z^{\mathrm{main}} \subset \mathbb P^4_{\bar F}$ vom Grad $d \in \{4, 5\}$ (und symmetrisch nach §1.1 hat $\Gamma_z^{\mathrm{op}} \subset \mathbb P(Y_{\bar F}^*)$ eine eindeutige nicht-entartete irreduzible Hauptkomponente $\Gamma_z^{\mathrm{op,main}}$ vom Grad $d' \in \{4, 5\}$):
- Bei $d = 5$ gilt $\Gamma_z = \Gamma_z^{\mathrm{main}}$ (keine Restkomponente), und **alle** 38 Produktpunkte (einschließlich aller $8$ konstanten Punkte $p_1, \dots, p_8$) liegen auf $\Gamma_z$.
- Bei $d = 4$ hat der Rest höchstens Grad $1$ (eine Gerade, höchstens $2$ Produktpunkte), sodass $\Gamma_z^{\mathrm{main}}$ mindestens $23$ Produktpunkte trägt.

*Arithmetisches Geschlecht $p_a(\Gamma_z^{\mathrm{main}}) \le 1$ (charakteristikfrei):* Bei $d = 4$ ist eine nicht-entartete irreduzible Kurve vom Grad $4$ in $\mathbb P^4$ eine rationale Normalkurve ($p_a = 0$). Bei $d = 5$ sei $H \subset \mathbb P^4_{\bar F}$ eine generische Hyperebene; sie trifft $\Gamma := \Gamma_z^{\mathrm{main}}$ transversal in $5$ verschiedenen glatten Punkten, die $H \cong \mathbb P^3$ aufspannen. Wähle vier davon als $e_0, e_1, e_2, e_3$ und schreibe den fünften als $p = (a_0, a_1, a_2, a_3)$: Für $p$ gibt es zwei verschiedene $i, j$ mit $a_i a_j \ne 0$, und die Quadrik $x_i x_j$ trennt $p$ von $e_0, \dots, e_3$; für jedes $e_k$ gibt es $\ell \ne k$ mit $a_\ell \ne 0$, und die Quadrik $x_k(a_\ell x_k - a_k x_\ell)$ trennt $e_k$ von $p$ und den übrigen $e_m$ (charakteristikfrei). Somit stellen die $5$ Punkte fünf unabhängige Bedingungen an Quadriken in $H$. Für den homogenen Koordinatenring $S = \bar F[x_0, \dots, x_4] / I(\Gamma)$ liefert die exakte Sequenz $0 \to S_{m-1} \xrightarrow{\cdot H} S_m \to (S/HS)_m \to 0$ daher $\dim S_0 = 1$, $\dim S_1 = 5$ und $\dim S_m - \dim S_{m-1} = \dim(S/HS)_m \ge 5$ für alle $m \ge 2$, also $\dim S_m \ge 5m$ für alle $m \ge 1$. Vergleich mit dem Hilbert-Polynom $P_\Gamma(m) = 5m + 1 - p_a(\Gamma)$ für $m \gg 0$ ergibt $5m \le 5m + 1 - p_a(\Gamma)$, mithin $p_a(\Gamma) \le 1$.

### Schritt 4: Ausschluss aller Fälle mit $d = 4$ oder $(d = 5, p_a = 0)$ über $F$

#### Fall 4a: $(d = 5, p_a = 0)$ oder $(d, d') \in \{(4, 5), (5, 4)\}$

**hergeleitet.** Nach Symmetrie $X \leftrightarrow Y$ sei entweder $d = 5, p_a(\Gamma_z^{\mathrm{main}}) = 0$ (glatte rationale Quintik) oder $(d, d') = (4, 5)$ (links rationale Normalquartik). In beiden Fällen ist $\Gamma := \Gamma_z^{\mathrm{main}}$ geometrisch glatt vom Geschlecht $0$ und enthält mindestens $23$ $F$-rationale Punkte $q_1, \dots, q_{23} \in \Gamma(F)$.

*Rationalität von $\Gamma \cong \mathbb P^1_F$ über $F$ (charakteristikfrei):*
- Bei $d = 4$: Projektion von drei $F$-rationalen Punkten $q_1, q_2, q_3 \in \Gamma(F)$ nach $\mathbb P^1_F$ hat Grad $4 - 3 = 1$, ist also ein $F$-Isomorphismus $\Gamma \xrightarrow{\sim} \mathbb P^1_F$; die $F$-rationalen Punkte bestimmen die Parametrisierung $p(t) = (1, t, t^2, t^3, t^4)$ eindeutig über $F$.
- Bei $d = 5, p_a = 0$: Jede Quadrik bzw. Kubik, die auf den $25$ $F$-rationalen Punkten verschwindet, verschwindet nach Bézout ($2 \cdot 5 = 10 < 25$ bzw. $3 \cdot 5 = 15 < 25$) identisch auf $\Gamma$; also sind $I_2(\Gamma)$ und $I_3(\Gamma)$ über $F$ definiert. Projektion von einem $F$-rationalen Punkt $q \in \Gamma(F)$ nach $\mathbb P^3$ liefert eine nicht-entartete rationale Quartik $\Gamma' \subset \mathbb P^3$, die auf einer eindeutigen glatten Quadrik $Q' \cong \mathbb P^1 \times \mathbb P^1$ als $(1, 3)$-Kurve liegt und daher schematheoretisch von $Q'$ und Kubiken ausgeschnitten wird ($\mathcal O_{Q'}(3, 3) \otimes \mathcal O_{Q'}(-1, -3) = \mathcal O_{Q'}(2, 0)$ ist global erzeugt); Schnitt der Kegel über drei nicht-kollinearen $q_1, q_2, q_3 \in \Gamma(F)$ zeigt, dass $I_2(\Gamma)$ und $I_3(\Gamma)$ das reduzierte glatte Schema $\Gamma$ schematheoretisch über $F$ ausschneiden. Für einen $F$-rationalen Punkt $P_0 \in \Gamma(F)$ gilt nach Riemann–Roch (kompatibel mit Basiserweiterung $F \to \bar F$) $\dim_F H^0(\Gamma, \mathcal O_\Gamma(P_0)) = 2$; eine $F$-Basis $\{1, t\}$ liefert einen $F$-Isomorphismus $\Gamma \xrightarrow{\sim} \mathbb P^1_F$.

Unter diesem $F$-Isomorphismus ist $X \subseteq H^0(\mathbb P^1_F, \mathcal O(d)) = F[t]_{\le d}$ ($d \in \{4, 5\}$) ein über $F$ definierter $5$-dimensionaler Unterraum (Kodimension $d - 4 \le 1$). Für generisches $t \in F$ ist die rechte Faser $F(p(t))$ eindimensional (sonst $\dim(R_z|_{\ker p(t) \otimes Y}) \le 8 < 9$ gegen das Rechtecklemma auf $4 \times 5$) und über $F(t)$ eindeutig durch Lösen eines linearen Gleichungssystems bestimmt; sie definiert eine rationale Abbildung $t \mapsto w(t) \in \Gamma_z^{\mathrm{op,main}} \subset \mathbb P(Y_F^*)$ über $F$, die wegen der $X \leftrightarrow Y$-Symmetrie birational ist und daher durch fünf linear unabhängige Polynome $g_0, \dots, g_4 \in F[t]_{\le d'}$ ($d' \in \{4, 5\}$) gegeben ist. Damit ist auch $Y \subseteq F[t]_{\le d'}$ ein über $F$ definierter $5$-dimensionaler Unterraum (Kodimension $d' - 4 \le 1$).

Im Fall $d = 5$ liegen alle 38 Zeilen auf $\Gamma$, also $R_z = \operatorname{span}_F\{p(t) \otimes w(t)\}$; im Fall $(d, d') = (4, 5)$ ist $\dim_F(F[t]_{\le 4} \cdot Y) = 10 = \dim_F R_z$ (da $Y \subset F[t]_{\le 5}$ Kodimension $1$ hat: wäre $\dim(F[t]_{\le 4} \cdot Y) \le 9$, so enthielte $F[t]_{\le 4} \cdot Y \subseteq F[t]_{\le 9}$ mindestens $1$ Dimension weniger, aber für $Y \ne 0$ gilt bereits $\dim(F[t]_{\le 4} \cdot Y) \ge 5 + 5 - 1 = 9$, und Gleichheit $9$ tritt in $F[t]$ nur für $Y = h \cdot F[t]_{\le 4}$ auf, was $\deg h = 0$, also $d' = 4$ statt $5$ erzwingt!). In beiden Fällen gilt also $R_z = \operatorname{span}_F\{p(t) \otimes w(t)\}$.

Nun wähle über $F$:
- Für $X \subseteq F[t]_{\le d}$ ($d \le 5$, Kodimension $\le 1$): Die Bedingung $f(t) \cdot F[t]_{\le 2} \subseteq X$ für $f \in F[t]_{\le 3}$ (bei $d = 5$) besteht aus höchstens $3$ homogenen linearen Gleichungen in den $4$ Koeffizienten von $f$, hat also eine nichttriviale Lösung $0 \ne f \in F[t]_{\le 3}$; bei $d = 4$ setze $f = 1$. Damit liegt der $3$-dimensionale $F$-Unterraum $U := f(t) \cdot F[t]_{\le 2}$ in $X$.
- Analog existiert $0 \ne g \in F[t]_{\le 3}$ mit $V := g(t) \cdot F[t]_{\le 2} \subseteq Y$ ($\dim_F V = 3$, über $F$).

Auf dem $F$-rationalen $3 \times 3$-Rechteck $U \otimes V$ gilt $U \cdot V = f(t) g(t) \cdot F[t]_{\le 4}$, also
$$\dim_F\bigl(R_z|_{U \otimes V}\bigr) = 5 < 6 = 3 + 3,$$
im Widerspruch zu Astras Rechtecklemma auf $3 \times 3$.

#### Fall 4b: $(d, d') = (4, 4)$

**hergeleitet.** Beide Hauptkomponenten $\Gamma_z^{\mathrm{main}} \subset \mathbb P(X^*)$ und $\Gamma_z^{\mathrm{op,main}} \subset \mathbb P(Y^*)$ sind über $F$ definierte rationale Normalquartiken, die über die rationale Faserabbildung durch ein Element aus $\operatorname{PGL}_2(F)$ aufeinander bezogen sind. Nach $F$-linearen Basiswechseln auf $X^*$ und $Y^*$ gilt $p(t) = (1, t, t^2, t^3, t^4)$ und $w(t) = (1, t, t^2, t^3, t^4)$ auf den mindestens $25 - 4 = 21$ gemeinsamen Produktpunkten. Diese spannen den $9$-dimensionalen Hankel-Raum $H_9 = \{M \in F^{5 \times 5} : M_{ij} \text{ hängt nur von } i + j \text{ ab}\} \subset R_z$ auf. Da $\dim_F R_z = 10$ ist und die Originalzeilen $R_z$ aufspannen, gibt es eine Originalzeile $a_* \otimes b_* \in R_z \setminus H_9$ (über $F$), sodass
$$R_z = H_9 \oplus F (a_* \otimes b_*).$$

Schreibe $a_*(t^i) = \alpha_i$ und $b_*(t^j) = \beta_j$ ($0 \le i, j \le 4$) und betrachte die $3 \times 3$-Hankel-Matrix $H_b := (\beta_{u+v})_{0 \le u, v \le 2}$. Wir zeigen charakteristikfrei, dass $h = 15$ die Bedingung $\det(H_b) = 0$ erzwingt!

*Dualer Koszul-Beweis von $\det(H_b) = 0$:* Angenommen, $\det(H_b) \ne 0$. Da $a_* \ne 0$, gibt es ein $r \in \{0, 1, 2, 3, 4\}$ mit $\alpha_r \ne 0$; skaliere $a_*$ zu $\alpha_r = 1$. Betrachte die Koszul-Abbildung $H$ von $M(x, y) = (x(t) y(t),\; a_*(x) b_*(y)) \in F[t]_{\le 8} \oplus F$ zur Basis $(x_0, x_1, x_2, x_3, x_4)$ bestehend aus dem Anker $x_0 = t^r$ (mit $M(t^r, -)$ injektiv!) und den vier übrigen Monomen $\{t^i : i \in I_r := \{0,1,2,3,4\} \setminus \{r\}\}$. Da der Koszul-Rang an einer speziellen Basis höchstens gleich dem generischen Koszul-Rang $h = 15$ ist, gilt $\operatorname{rk} H \le 15$.

Identifiziere $L = P/B$ ($B = M(t^r, Y)$) mit $L^{\mathrm{poly}} \oplus F$, wobei $L^{\mathrm{poly}} = \operatorname{span}\{t^m : m \in \{0, \dots, 8\} \setminus [r, r+4]\}$ Dimension $4$ hat. Für $i \in I_r$ und $0 \le k \le 4$ sind die Komponenten von $f_i(t^k) = (f_i^{\mathrm{poly}}(t^k), \psi_i(t^k))$ gegeben durch:
$$f_i^{\mathrm{poly}}(t^k) = t^{i+k} \cdot \mathbf{1}_{i+k \notin [r, r+4]}, \qquad \psi_i(t^k) = \alpha_i \beta_k - \beta_{i+k-r} \cdot \mathbf{1}_{i+k \in [r, r+4]}.$$
Die Projektion $H^{\mathrm{poly}} : Y^6 \to (L^{\mathrm{poly}})^4$ hat Rang exakt $12$ (weil $F[t]_{\le 4} \cdot F[t]_{\le 8} / F[t]_{\le 8}$ Dimension $13 - 9 = 4$ hat und $\operatorname{im} H^{\mathrm{poly}}$ den Kern der Multiplikation $(L^{\mathrm{poly}})^4 \to F[t]_{\le 12}/F[t]_{\le 8}$ ausschöpft: die $12$ unabhängigen Kantenbilder $f_i^{\mathrm{poly}}(t^k)$ — etwa für $r = 0$ die drei Kanten $(1,2),(1,3),(1,4)$ — spannen den $12$-dimensionalen Kern auf, was in jeder Charakteristik gilt). Da $\operatorname{rk} H \le 15$ und $\dim L^4 = 20$, existiert ein Vektor $(L_i; c_i)_{i \in I_r} \in \ker(H^T)$ mit $c = (c_i)_{i \in I_r} \ne 0$ und $L_i \in (L^{\mathrm{poly}})^*$. Definiere für jedes $i \in I_r$ das Funktional $\Phi_i \in (F[t]_{\le 8})^*$ durch $\Phi_i(t^m) := c_i \beta_{m-r}$ für $r \le m \le r+4$ und $\Phi_i(t^m) := L_i(t^m)$ sonst. Dann lautet die Gleichung $(L_i; c_i) \in \ker(H^T)$ nach Umordnen exakt:
$$(c_i \alpha_j - c_j \alpha_i)\,\beta_k = \Phi_i(t^{j+k}) - \Phi_j(t^{i+k}) \qquad \forall\, i, j \in I_r,\; 0 \le k \le 4. \tag{$\star$}$$
Wir führen nun $(\star)$ in allen fünf Fällen für $r$ zum Widerspruch zu $\det(H_b) \ne 0$ (durch die Involution $t \mapsto 1/t$, die $\alpha_i \leftrightarrow \alpha_{4-i}$, $\beta_j \leftrightarrow \beta_{4-j}$ und $\det(H_b)$ unverändert lässt, genügen $r = 0, 1, 2$):

1. **$r = 0$ ($\alpha_0 = 1$, $I_0 = \{1, 2, 3, 4\}$):**
   - Einsetzen von $(i, j) = (1, 2)$ und $k = 0, 1, 2$ (hier liegen $1+k, 2+k \in [0, 4]$) ergibt $(c_1 \alpha_2 - c_2 \alpha_1)\beta_k + c_2 \beta_{k+1} - c_1 \beta_{k+2} = 0$, also $H_b \cdot (c_1 \alpha_2 - c_2 \alpha_1,\, c_2,\, -c_1)^T = 0$. Wegen $\det(H_b) \ne 0$ folgt $c_1 = c_2 = 0$, mithin $\Phi_1(t^m) = \Phi_2(t^m) = 0$ für $0 \le m \le 4$.
   - Einsetzen von $(i, j) = (1, 3)$ und $(2, 3)$ bei $k = 0, 1$ gibt $c_3(\beta_{k+1} - \alpha_1 \beta_k) = 0$ und $c_3(\beta_{k+2} - \alpha_2 \beta_k) = 0$. Wäre $c_3 \ne 0$, so folgte $\beta_1 = \alpha_1 \beta_0$, $\beta_2 = \alpha_1 \beta_1 = \alpha_2 \beta_0$, $\beta_3 = \alpha_2 \beta_1$; für $\beta_0 = 0$ wäre Zeile 1 von $H_b$ null, für $\beta_0 \ne 0$ gälte $\alpha_2 = \alpha_1^2$ und $\beta_3 = \alpha_1 \beta_2$, also wäre Zeile 2 von $H_b$ gleich $\alpha_1$-mal Zeile 1, gegen $\det(H_b) \ne 0$. Also $c_3 = 0$, folglich $c_4 \ne 0$ und $\Phi_3(t^m) = 0$ ($0 \le m \le 4$).
   - Aus $(i, j) = (1, 3)$ bei $k = 2, 3$ (LHS $= 0$) folgen $\Phi_1(t^5) = \Phi_3(t^3) = 0$ und $\Phi_1(t^6) = \Phi_3(t^4) = 0$. Nun gibt $(i, j) = (1, 4)$ bei $k = 0, 1, 2$: $-c_4 \alpha_1 \beta_k = \Phi_1(t^{4+k}) - c_4 \beta_{k+1} = -c_4 \beta_{k+1}$, also $\beta_{k+1} = \alpha_1 \beta_k$ ($k = 0, 1, 2$). Wieder ist Zeile 2 von $H_b$ gleich $\alpha_1$-mal Zeile 1, Widerspruch zu $\det(H_b) \ne 0$.

2. **$r = 1$ (nach Fall 1 und $t \mapsto 1/t$ darf $\alpha_0 = \alpha_4 = 0$, $\alpha_1 = 1$, $I_1 = \{0, 2, 3, 4\}$ angenommen werden):**
   - $(i, j) = (2, 3)$ bei $k = 0, 1, 2$ ($2+k, 3+k \in [1, 5]$) gibt $H_b \cdot (c_2 \alpha_3 - c_3 \alpha_2,\, c_3,\, -c_2)^T = 0 \implies c_2 = c_3 = 0$, also $\Phi_2(t^m) = \Phi_3(t^m) = 0$ ($1 \le m \le 5$).
   - $(i, j) = (0, 2)$ bei $k = 1, 2, 3$ ($k, 2+k \in [1, 5]$, $c_2 = \alpha_0 = 0$) gibt $c_0 \alpha_2 \beta_k = c_0 \beta_{k+1}$ ($k = 1, 2, 3$). Wäre $c_0 \ne 0$, so wäre Zeile 3 von $H_b$ gleich $\alpha_2$-mal Zeile 2, gegen $\det(H_b) \ne 0$. Also $c_0 = 0$ und $c_4 \ne 0$.
   - $(i, j) = (2, 3)$ bei $k = 3$ (LHS $= 0$) liefert $\Phi_2(t^6) = \Phi_3(t^5) = 0$. Dann gibt $(i, j) = (2, 4)$ bei $k = 0, 1, 2$ ($c_2 = \alpha_4 = 0$, $2+k \in [1, 5]$): $-c_4 \alpha_2 \beta_k = \Phi_2(t^{4+k}) - c_4 \beta_{k+1} = -c_4 \beta_{k+1}$, also $\beta_{k+1} = \alpha_2 \beta_k$ ($k = 0, 1, 2$). Erneut ist Zeile 2 von $H_b$ gleich $\alpha_2$-mal Zeile 1, Widerspruch.

3. **$r = 2$ (nach Fällen 1–2 darf $\alpha_0 = \alpha_1 = \alpha_3 = \alpha_4 = 0$, $\alpha_2 = 1$, $I_2 = \{0, 1, 3, 4\}$ angenommen werden):**
   - Hier verschwindet die linke Seite von $(\star)$ identisch für alle $i, j \in I_2$.
   - $(i, j) = (1, 3)$ bei $k = 1, 2, 3$ ($1+k, 3+k \in [2, 6]$) gibt $c_1 \beta_{k+1} - c_3 \beta_{k-1} = 0$, also $H_b \cdot (-c_3,\, 0,\, c_1)^T = 0 \implies c_1 = c_3 = 0$.
   - $(i, j) = (0, 1)$ bei $k = 2, 3, 4$ ($k, 1+k \in [2, 6]$) gibt $c_0 \beta_{k-1} = 0$ ($k = 2, 3, 4$); wegen $\det(H_b) \ne 0$ ist $(\beta_1, \beta_2, \beta_3) \ne 0$, also $c_0 = 0$.
   - $(i, j) = (3, 4)$ bei $k = 0, 1, 2$ ($3+k, 4+k \in [2, 6]$) gibt $-c_4 \beta_{k+1} = 0$ ($k = 0, 1, 2$), also $c_4 = 0$. Widerspruch zu $c \ne 0$!

Folglich gilt $\det(H_b) = 0$. Ein nichttrivialer Kernvektor $(g_0, g_1, g_2)^T \in \ker H_b$ über $F$ liefert ein Polynom $0 \ne g(t) = g_0 + g_1 t + g_2 t^2 \in F[t]_{\le 2}$ mit $b_*(g(t) \cdot t^j) = 0$ ($j = 0, 1, 2$), sodass der $3$-dimensionale $F$-Unterraum $V := g(t) \cdot F[t]_{\le 2} \subseteq Y$ in $\ker(b_*)$ liegt. Mit $U := F[t]_{\le 2} \subseteq X$ ($\dim_F U = 3$) verschwindet $a_* \otimes b_*$ auf $U \otimes V$, und es bleibt $H_9|_{U \otimes V} = g(t) \cdot F[t]_{\le 4}$ von Dimension $5 < 6$, im Widerspruch zu Astras Rechtecklemma auf $3 \times 3$.

---

### Schritt 5: Ausschluss von $d = 5, p_a = 1$ über die $z$-Variation und Flächen minimalen Grades

**hergeleitet.** Es verbleibt allein der Fall $d = 5, p_a(\Gamma_z) = 1$: Dann ist $\Gamma_z = E_z \subset \mathbb P(X_{\bar F}^*)$ geometrisch irreduzibel, nicht-entartet, vom Grad $5$ und arithmetischen Geschlecht $1$ (also entweder eine glatte elliptische Quintik oder eine nodale bzw. kuspidale rationale Quintik, einschließlich des inseparablen kuspidalen Falls in Charakteristik 2). Alle $38$ Produktpunkte $[a_t(z)]$ — insbesondere sämtliche $8$ konstanten Punkte $p_1, \dots, p_8 \in \mathbb P(X_k^*)$ — liegen auf $E_z$. Da nach Schritt 3 $\dim I_2(E_z) \ge 5$ gilt und jede Quadrik auf den $25 > 2 \cdot 5$ $F$-rationalen Punkten identisch auf $E_z$ verschwindet, ist $E_z$ als generische Faser einer über $k$ definierten Familie von Kurven $E_{z_0} \subset \mathbb P(X_k^*) = \mathbb P^4_k$ gegeben: Für generisches $z_0 \in k = \bar k$ ist die Spezialisierung $E_{z_0} \subset \mathbb P^4_k$ eine reduzierte irreduzible nicht-entartete Kurve vom Grad $5$ und arithmetischen Geschlecht $p_a(E_{z_0}) = 1$, die alle $8$ konstanten Punkte $p_1, \dots, p_8$ und alle spezialisierten Punkte $[a_t(z_0)]$ enthält.

1. **Bewegung von $E_{z_0}$:** Für generische $z_1 \ne z_2 \in k$ gilt $E_{z_1} \ne E_{z_2}$. Denn wäre $E_{z_0} = E$ konstant, so gäbe es wegen $\dim R^+ \le 14 < 25$ nach $W(CB) = I$ mindestens eine aktive Zeile $t$ mit projektiv bewegtem linkem Büschel $a_t(z) = A_t + z C_t$ ($\dim S_t = 2$); die gesamte projektive Gerade $\mathbb P(S_t) = \overline{\{[a_t(z_0)]\}}$ läge dann in $E$, im Widerspruch zur Irreduzibilität von $E$ ($\deg E = 5 > 1$).

2. **Quadriken durch $E_{z_1} \cup E_{z_2}$:** Jede irreduzible Kurve $E \subset \mathbb P^4_k$ vom Grad $5$ mit $p_a(E) = 1$ erfüllt $p_a(E) = p_g(\widetilde E) + \sum_P \delta_P = 1$, ist also entweder glatt elliptisch ($p_g = 1$), einfach nodal oder einfach kuspidal ($p_g = 0$, ein singulärer Punkt mit $\delta_P = 1$). In allen drei Fällen gilt $h^0(E, \mathcal O_E(2)) = 10$ (glatt nach Riemann–Roch; nodal/kuspidal auf der Normalisierung $\mathbb P^1_k$ als $11 - 1 = 10$ mit einer Verklebungsbedingung $P(a) = P(b)$ bzw. $P'(a) = 0$, charakteristikfrei), also $\dim I_2(E) \ge 15 - 10 = 5$.
   Ebenso gilt für jede der drei Kurvenarten und $8$ paarweise verschiedene Punkte $p_1, \dots, p_8 \in E$:
   $$\dim H^0\bigl(E,\; \mathcal O_E(2) \otimes \mathcal I_{\{p_1, \dots, p_8\}}\bigr) = 2.$$
   *Begründung (einschließlich Charakteristik 2):*
   - Glatt elliptisch: $\deg(\mathcal O_E(2)(-p_1 - \dots - p_8)) = 10 - 8 = 2 > 0$, nach Riemann–Roch also $h^0 = 2$.
   - Nodal/kuspidal mit $p_1, \dots, p_8$ sämtlich glatt: Verschwinden an den $8$ Urbildern $q_1, \dots, q_8 \in \mathbb P^1_k$ gibt $P(t) = Q(t) R(t)$ mit $Q(t) = \prod_{i=1}^8 (t - q_i)$ und $R \in H^0(\mathbb P^1_k, \mathcal O(2))$ ($\dim = 3$). Die eine Verklebungsbedingung $Q(a) R(a) = Q(b) R(b)$ (Node, $Q(a), Q(b) \ne 0$) bzw. $Q'(a) R(a) + Q(a) R'(a) = 0$ (Cusp, $Q(a) \ne 0$) ist auf $H^0(\mathbb P^1_k, \mathcal O(2))$ nichttrivial (für den Cusp auch in Charakteristik 2: $R(t) = t - a$ erfüllt $R(a) = 0, R'(a) = 1 \ne 0$), lässt also Dimension $3 - 1 = 2$.
   - Nodal/kuspidal mit einem der $p_i$ gleich dem singulären Punkt: Verschwinden an $7$ glatten Urbildern und beiden Zweigen $a, b$ (bzw. $P(a) = P'(a) = 0$) stellt $7 + 2 = 9$ unabhängige Bedingungen in $H^0(\mathbb P^1_k, \mathcal O(10))$ ($\dim = 11$), lässt also ebenfalls Dimension $11 - 9 = 2$.

   Einschränkung von $I_2(E_{z_2})$ ($\dim \ge 5$) auf $E_{z_1}$ landet in $H^0(E_{z_1}, \mathcal O_{E_{z_1}}(2) \otimes \mathcal I_{\{p_1, \dots, p_8\}})$ ($\dim = 2$), folglich gilt
   $$\dim\bigl(I_2(E_{z_1}) \cap I_2(E_{z_2})\bigr) \ge 5 - 2 = 3.$$

3. **Eindeutige Fläche minimalen Grades $S_0 \subset \mathbb P^4_k$ durch $E_{z_1} \cup E_{z_2}$:** Wähle drei linear unabhängige Quadriken $Q_1, Q_2, Q_3 \in I_2(E_{z_1}) \cap I_2(E_{z_2})$. $Q_1, Q_2$ haben keinen gemeinsamen Hyperebenenfaktor (sonst läge das nicht-entartete $E_{z_1}$ im anderen Hyperebenenfaktor), sodass $V(Q_1, Q_2)$ rein zweidimensional vom Gesamtgrad $2 \cdot 2 = 4$ ist. Jede irreduzible Komponente von $V(Q_1, Q_2)$, die $E_{z_1}$ (bzw. $E_{z_2}$) enthält, ist nicht-entartet in $\mathbb P^4_k$ und hat daher Grad $\ge 3$. Wegen Gesamtgrad $4$ gibt es genau eine solche nicht-entartete irreduzible Fläche $S_0 \subseteq V(Q_1, Q_2)$ (vom Grad $3$ oder $4$), und **beide** Kurven $E_{z_1}, E_{z_2}$ liegen auf $S_0$.
   - Wäre $\deg S_0 = 4$, so wäre $S_0 = V(Q_1, Q_2)$ ein vollständiger Schnitt zweier Quadriken; dann verschwände $Q_3 \notin \langle Q_1, Q_2 \rangle$ nicht identisch auf $S_0$, und $S_0 \cap V(Q_3)$ wäre eine Kurve vom Grad $4 \cdot 2 = 8$, im Widerspruch zu $E_{z_1} \cup E_{z_2} \subseteq S_0 \cap V(Q_3)$ vom Grad $5 + 5 = 10 > 8$.
   - Also gilt $\deg S_0 = 3$: $S_0 \subset \mathbb P^4_k$ ist eine irreduzible nicht-entartete Fläche minimalen Grades ($\deg = \operatorname{codim} + 1 = 3$). Nach der charakteristikfreien Klassifikation der Flächen minimalen Grades (Del Pezzo / Bertini / Eisenbud–Harris: hat $S_0$ einen singulären Punkt $v_0$, so projiziert $\pi_{v_0}$ die Fläche $S_0$ auf eine nicht-entartete Kurve $C_3 \subset \mathbb P^3_k$ vom Grad $3$, und $S_0 = \operatorname{Cone}_{v_0}(C_3)$; ist $S_0$ glatt, so projiziert $\pi_P$ von einem generischen Punkt $P \in S_0$ birational auf eine Quadrik $Q_P \subset \mathbb P^3_k$, deren eine Regelschar von Geraden eine Regelschar von Geraden auf $S_0$ liefert, was $S_0 \cong \mathbb F_1$ mit $H = C_0 + 2 F$ erzwingt) ist $S_0$ entweder
     - **(i) ein glatter kubischer Scroll $S_0 \cong \mathbb F_1 \subset \mathbb P^4_k$** ($H = C_0 + 2 F$, $C_0^2 = -1, C_0 \cdot F = 1, F^2 = 0$, $K_{\mathbb F_1} = -2 C_0 - 3 F$), oder
     - **(ii) ein Kegel $S_0 = \operatorname{Cone}_{v_0}(C_3) \subset \mathbb P^4_k$** über einer kubischen Raumkurve $C_3 \subset \mathbb P^3_k$ mit Scheitel $v_0$.

4. **Unabhängigkeit von $S_0$ von $z_2$:** Halte ein generisches $z_1 \in k$ fest und variiere generisches $z_2 \in k$:
   - *Im Fall (i) ($S_0 \cong \mathbb F_1$):* Jede irreduzible Kurve $E \subset \mathbb F_1$ vom Grad $5$ mit $p_a(E) = 1$ hat Klasse $E \sim a C_0 + b F$ mit $E \cdot H = a + b = 5$ und $0 = 2 p_a - 2 = E \cdot (E + K_{\mathbb F_1}) = -(3a - 5)(a - 2)$, also eindeutig $a = 2, b = 3$, d. h. $E \sim 2 C_0 + 3 F = 2 H - F$. Damit gilt $E_{z_1} \cdot E_{z_2} = (2 C_0 + 3 F)^2 = 8$. Da $p_1, \dots, p_8 \in E_{z_1} \cap E_{z_2}$ acht verschiedene Punkte sind, müssen sich $E_{z_1}$ und $E_{z_2}$ dort transversal schneiden; insbesondere sind alle $p_1, \dots, p_8$ glatte Punkte von $E_{z_1}$, und auf $E_{z_1}$ gilt die Isomorphie von Geradenbündeln
     $$\mathcal O_{E_{z_1}}(p_1 + \dots + p_8) \cong \mathcal O_{\mathbb F_1}(2 H - F)|_{E_{z_1}} \implies \mathcal O_{\mathbb F_1}(F)|_{E_{z_1}} \cong \mathcal O_{E_{z_1}}(2)(-p_1 - \dots - p_8).$$
     Die Regelschar-Geraden $F_\tau$ von $S_0$ sind exakt die Sekanten der Divisoren dieses eindeutig durch $E_{z_1}$ und $p_1, \dots, p_8$ bestimmten $g^1_2$ (unabhängig von $z_2$!). Damit ist $S_0 = \overline{\bigcup_\tau F_\tau} =: S_{\mathbb F_1}(z_1)$ eindeutig durch $z_1$ allein bestimmt.
   - *Im Fall (ii) ($S_0 = \operatorname{Cone}_{v_0}(C_3)$):* Auf der Aufblasung $\mathbb F_3$ am Scheitel $v_0$ ($C_0^2 = -3, C_0 \cdot F = 1, F^2 = 0, H = C_0 + 3 F$) hat die strikte Transformierte $\widetilde E \sim a C_0 + b F$ ($a \ge 1$) einer irreduziblen Grad-5-Kurve $E \subset S_0$ Grad $b = 5$ und Multiplizität $m = \widetilde E \cdot C_0 = 5 - 3a \ge 0$ am Scheitel, was eindeutig $a = 1, b = 5, m = 2$ erzwingt. Der Scheitel $v_0$ ist also notwendig der eindeutige singuläre Punkt von $E_{z_1}$, und $S_0 = \operatorname{Cone}_{v_0}(\overline{\pi_{v_0}(E_{z_1})}) =: S_{\mathrm{Kegel}}(z_1)$ ist erneut eindeutig durch $z_1$ allein bestimmt.

   Für jedes generische $z_2 \in k$ liegt $E_{z_2}$ somit in der Vereinigung von höchstens zwei festen abgeschlossenen Flächen $S_{\mathbb F_1}(z_1), S_{\mathrm{Kegel}}(z_1)$ (bei glattem $E_{z_1}$ sogar nur $S_{\mathbb F_1}(z_1)$). Da die abgeschlossene Bedingung $E_{z_2} \subseteq S$ über dem irreduziblen Parameterraum $\mathbb A^1_k$ gilt, liegt $E_{z_2}$ für **alle** generischen $z_2 \in k$ in **einer einzigen festen** Fläche $S_0 \subset \mathbb P^4_k$ vom Grad $3$.

5. **Abschlusswiderspruch über $W(CB) = I$ und $\dim R^+ \le 14$:** Für jeden der $38$ Indizes $t$ liegt $[a_t(z_2)]$ für alle generischen $z_2 \in k$ auf $E_{z_2} \subset S_0$. Ist Zeile $t$ links-bewegt ($\dim S_t = 2$), so liegt die gesamte projektive Gerade $\mathbb P(S_t) = \overline{\{[a_t(z_2)]\}}$ auf der abgeschlossenen Fläche $S_0$.
   - *Ist $S_0 \cong \mathbb F_1$:* Jede Gerade auf $\mathbb F_1$ ist entweder die eindeutige Leitgerade $C_0$ ($\dim C_0 = 2$ in $X_k^*$) oder eine Regelschar-Gerade $F_\tau$ (da jede effektive Klasse $\ell \sim a C_0 + b F$ mit $\ell \cdot (C_0 + 2 F) = a + b = 1$ gleich $F$ ist), und jede Regelschar-Gerade trifft $C_0$ in einem Punkt ($F \cdot C_0 = 1$). Setze $U := C_0^\perp \subset X_k$ ($\dim U = 5 - 2 = 3$, konstant).
   - *Ist $S_0 = \operatorname{Cone}_{v_0}(C_3)$:* Jede Gerade auf $S_0$ läuft durch den Scheitel $v_0$ (sonst enthielte die irreduzible kubische Raumkurve $C_3$ eine Gerade). Setze $U := v_0^\perp \subset X_k$ ($\dim U = 5 - 1 = 4$, konstant).

   In beiden Fällen gilt für **jeden** links-bewegten Index $t$, dass $S_t \cap U^\perp \ne \{0\}$, also $\dim(S_t|_U) \le 1$: Jede der $38$ Originalzeilen ist auf der konstanten Scheibe $U \otimes Y_k$ links-statisch oder null, d. h. $a_t(z)|_U = (\alpha_{t,0} + z \alpha_{t,1}) q_t$ mit konstantem $q_t \in U^*$. Da $R' := R^+|_{U \otimes Y_k}$ konstant ist und alle drei Koeffizienten von $a_t(z)|_U \otimes b_t(z)$ enthält — nämlich $\alpha_{t,0}(q_t \otimes B_t)$, $\alpha_{t,1}(q_t \otimes B_t) + \alpha_{t,0}(q_t \otimes J_t)$ und $\alpha_{t,1}(q_t \otimes J_t)$ — folgt in jeder Charakteristik (für $\alpha_{t,0} \ne 0$ aus dem ersten, für $\alpha_{t,0} = 0$ direkt aus dem zweiten Koeffizienten):
   $$C_t|_U \otimes B_t = \alpha_{t,1} (q_t \otimes B_t) \in R' \qquad \text{für alle } t = 1, \dots, 38.$$
   Für jeden Tensor $\zeta \in \mathcal L' := (R')^\perp \subseteq U \otimes Y_k \subseteq X_k \otimes Y_k$ ergibt $W(CB) = I$ damit $\zeta = W((C \otimes B)(\zeta)) = 0$, also $\mathcal L' = 0$ und $R' = (U \otimes Y_k)^*$. Folglich:
   $$14 \ge \dim R^+ \ge \dim R' = 5 \dim U \in \{15, 20\}.$$
   Widerspruch! Damit ist **Zustand 71 über jedem Körper (einschließlich Charakteristik 2) ausgeschlossen**. $\square$

---

## 5. Prüfpflichten für eine unabhängige Gegenlesung und Werkzeugregister-Hinweis

**offen (Prüfpunkte für eine Gegenlesung).**
1. **Lemma A und Korollar A (§1.2):** Induktion nach $n$ über die $x_n$-Gradfiltrierung; Nachrechnung der Tabellenwerte $f(3, 2) = 5, f(3, 3) = 6, f(4, 2) = 7, f(4, 3) = 9$; $F$-Rationalität der $4 \times 4$-Minoren $g_1, \dots, g_5$ und Gleichheit $\dim_K N = \dim_K(S_1^{(n_V)} \cdot W_g)$ ohne Körpererweiterung.
2. **Lemma B1 und B2 (§1.3):** Charakteristikfreiheit der Bisekanten-Étalheit in Lemma B1 (Existenz von $q_1, q_2 \in Z_1^{\mathrm{sm}}$ mit $q_2 \notin T_{q_1} Z_1, q_1 \notin T_{q_2} Z_1$; Wahl von $W_0$ außerhalb von $\ell_1 \cup \ell_2$; $\ker(dp_1) = 0$) sowie der Faserdimension am glatten Punkt in Lemma B2.
3. **Zustand 75 (§2):** Herleitung $\operatorname{rk} H_C \le 2 \implies \dim \operatorname{span}\{\lambda_2, \lambda_3, \lambda_4\} = 1$ (einschließlich Charakteristik 2); Ausdehnung von $\operatorname{rk} H \le 17$ von $X_k^5$ auf $X_{\bar F}^5$; $F$-Rationalität von $V_3$; Rechtecklemma-Widersprüche für $k' = 1, 2, \ge 3$.
4. **Zustand 82 (§3):** Koszul-Alternative (A)/(B') aus $\ker(\pi_{34} \circ H_C) \subseteq \ker H_C$ und dem Testvektor $(A w_0, -B w_0, w_0)$ (auch in Charakteristik 2); Ausschluss von (A) über `(C23)` und Lemma C; Ausschluss von (B') über Lemma B2 und Korollar A ($n_V = 4$).
5. **Zustand 71 (§4):**
   - Selbstdualität unter $X \leftrightarrow Y$ (§1.1) und $\dim R^c = 8$, $\dim R^+ \in \{13, 14\}$ (Schritt 1);
   - Eigentlichkeit der Fahnenmannigfaltigkeit $\mathcal Fl(5)$ für die Abwesenheit isolierter Punkte in $\Gamma_z$ (Schritt 2);
   - 7-Punkte-Vandermonde-Ausschluss für Hyperebenen und charakteristikfreie Schranke $p_a(\Gamma_z^{\mathrm{main}}) \le 1$ (Schritt 3);
   - $F$-Isomorphie $\Gamma \xrightarrow{\sim} \mathbb P^1_F$ im glatten Fall $p_a = 0$ (auch in Charakteristik 2) sowie alle drei Fälle $r = 0, 1, 2$ des dualen Koszul-Beweises von $\det(H_b) = 0$ bei $(d, d') = (4, 4)$ (Schritt 4);
   - Fall $d = 5, p_a = 1$ (Schritt 5): $h^0(\mathcal O_E(2) \otimes \mathcal I_{\{p_1,\dots,p_8\}}) = 2$ für glatte, nodale und kuspidale Quintiken (einschließlich Charakteristik 2); Existenz und Unabhängigkeit der Fläche minimalen Grades $S_0$ ($\mathbb F_1$ oder Kegel über kubischer Raumkurve) von $z_2$; Statischwerden aller 38 Zeilen auf $U \otimes Y_k$ und Widerspruch $14 \ge 15$ bzw. $20$ via $W(CB) = I$.

**hergeleitet (Vorschlag für `erkundung/werkzeugregister.md` Abschnitt A, nur als Hinweis — `werkzeugregister.md` wurde nicht geändert).**

| Werkzeug | Herkunft | Übertragen auf | Befund | Marke | Quelle |
|---|---|---|---|---|---|
| Polynomwachstumslemma (Lemma A), Tangentialraum-Lemmata (B1, B2) und Koszul-Rang-1/Rang-2-Alternative | neu, $\langle 5,2,5\rangle$ | $\langle 5,2,5\rangle$, Länge 38 (IDs 75, 82) | schließt ID 75 und ID 82 ($\kappa = 2$) über jedem Körper (inkl. char 2) aus | nur Prosa | `erkundung/n2n/antigravity-rest-525.md` §§1–3 |
| Kommutierende Büschel $\Gamma_z$, duales Koszul-Kriterium für $H_9 \oplus F(a_* \otimes b_*)$ und Minimalgradfläche $S_0$ durch $R^c$ | neu, $\langle 5,2,5\rangle$ | $\langle 5,2,5\rangle$, Länge 38 (ID 71) | schließt ID 71 über jedem Körper (inkl. char 2) aus | nur Prosa | `erkundung/n2n/antigravity-rest-525.md` §4 |

---

## 6. Tabelle der Zustände, die danach noch offen sind

**hergeleitet (relativ zu den Eingängen aus `opus-gegenlesung-525-rest-tv.md` §5 und `codex-astra-werkzeug-s0.md`).** Von den drei offenen Zuständen des Auftrags (71, 75, 82) ist nach §§2–4 über jedem Körper (einschließlich Charakteristik 2) **kein Zustand** mehr offen:

| ID | $(\rho, l, h, \delta)$ | $\Delta$ | $\gamma$ | Danach noch offene Restlage | Körperbedingung |
|---:|:---|---:|---:|:---|:---|
| *(keine)* | — | — | — | alle drei Zustände (71, 75, 82) in §§2–4 ausgeschlossen | jeder Körper |

Geändert wurde ausschließlich diese Datei (`erkundung/n2n/antigravity-rest-525.md`). Keine Mails, keine Posts, keine Einreichung.
