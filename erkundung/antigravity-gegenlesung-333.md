Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: R_K(⟨3,3,m⟩) ≥ 6m + 2 für m ≥ 7 (Antigravity, 16.12.2026)

Auftrag: `erkundung/auftrag-antigravity-gegenlesung-333.md`.
Gegenstand: `erkundung/fable-333-plus-eins.md` (Fable, #1392) einschließlich der dort neu aufgeschriebenen Bausteine aus `erkundung/chatgpt-dimension-drei-gesamtbericht.md` (Teile II.1, II.2, III.4).
Lesestand: `main` bei `e7441a37b91e3d85227852838be015de98cda1fe` (`e7441a3`, Merge #1393; Zweig-Commit der Auftragsdatei: `b378648`).

Marken in diesem Bericht: **hergeleitet** (in dieser Sitzung Schritt für Schritt nachvollzogen bzw. gerechnet), **übernommen** (aus den genannten Repo-Dateien), **vermutet**, **offen**. Kein Status im Sinne von `PROTOKOLL.md` (Regeln 5 und 6 von `CLAUDE.md`).

## Gesamturteil

**hergeleitet (Gegenlesung).** Alle Prüfpunkte aus §10 von `erkundung/fable-333-plus-eins.md` **tragen**. Eine Lücke, die den Schluss auf $R_K(\langle 3,3,m \rangle) \ge 6m + 2$ über jedem Körper $K$ für alle $m \ge 7$ stört, habe ich nicht gefunden. Eine Datei unter `versuche/` wird daher nicht angelegt.

| # (§10) | # (Auftrag) | Prüfpunkt | Urteil | Bemerkung |
|---:|---:|---|---|---|
| 1 | 1a | Lemma B, Schritt 1 | **trägt** | Kartenwechsel nutzt explizit, dass $S_0$ über $K$ definiert ist (mit der Einkarten-Bemerkung ganz vermeidbar). |
| 2 | 1b | Lemma B, Schritte 3 und 4 (sowie Schritt 2) | **trägt** | Gilt auch in Charakteristik 2 und 3; Schritt 4 unabhängig an einer echten Zerlegung mit $\dim Q' = 1 = \lfloor 3/3 \rfloor$ getestet. |
| 3 | 2 | Lemma A | **trägt** | Nicht-konstantes trennendes $x \in X$ über $F$ stört die $K$-Rationalität von $\bigoplus_\gamma H_\gamma$ nicht. |
| 4 | 3 | Bilanz (Bil) und volle (N) | **trägt** | Alle Glieder der Kette und (N) für beliebiges $x' \in X$ ohne Zusatzannahme schlüssig. |
| 5 | 4 | (MAC2), Schritte (b) und (c) | **trägt** | Alle Schritte, (GI), (L12) und Folgerung (K) schlüssig. |
| 6 | 5 | (AS) in Charakteristik $p$ | **trägt** | Abstieg auf $F^p$ gilt auch über imperfekten Körpern und für nicht-konstante $x_c$. |
| 7 | 6 | Arithmetik in §6 | **trägt** | Symbolisch und per Programm für $m = 1,\dots,50$ bestätigt; Randhinweis $s \ge 1$ für $k = \lceil s/2 \rceil - 1 \ge 0$ bei $g = 2$. |
| 8 | 7 | Normalform ohne Erweiterung von $K$ | **trägt** | Weder endliches $K$ noch nicht-konstante Basis $x_0, x_1, x_2 \in F^3$ erzeugen eine Lücke in §§1–6. |

---

## Prüfpunkte in der Reihenfolge von §10

### 1. Lemma B, Schritt 1 (Auftrag 1a) — **trägt**

**hergeleitet.** Prüffragen: (i) Hat das Bild von $R$ in $Q_F \otimes T^*$ am generischen Punkt tatsächlich die Dimension $\operatorname{rk} M - 2\dim S_0 = t_0$? (ii) Trägt die Halbstetigkeit an Spezialpunkten über jedem (auch endlichen) Körper $K$? (iii) Ist die Matrix in jeder der drei Karten polynomial mit demselben generischen Rang $t_0$?

- **Dimension in $Q_F \otimes T^*$:** Setze $Q = (X_K \otimes Y_K)^*/S_0$ über $K$ und $Q_F = Q \otimes_K F \cong (X \otimes Y)^*/(S_0 \otimes_K F)$. Der Kern der Quotientenabbildung $(X \otimes Y)^* \otimes_F T^* \to Q_F \otimes_F T^*$ ist genau $(S_0 \otimes_K F) \otimes_F T^*$ und hat über $F$ die Dimension $2 \dim_K S_0$. Nach Voraussetzung gilt $S_0 \otimes_K F \subseteq S$, also nach Definition von $S$ gerade $(S_0 \otimes_K F) \otimes_F T^* \subseteq S \otimes_F T^* \subseteq R$. Damit liegt der gesamte Kern der Projektion in $R$, und der Homomorphiesatz liefert exakt
  $$\dim_F \operatorname{im}(R \to Q_F \otimes_F T^*) = \dim_F R - 2 \dim_K S_0 = (2m + l) - 2 \dim_K S_0 = t_0.$$
- **Polynomialität und Halbstetigkeit in Karte 1:** Für $p = (1, z_1, z_2)$ und $\tau_1 = e_2 - z_1 e_1$, $\tau_2 = e_3 - z_2 e_1$ sind die Einträge der Zeilen $([L_t(p) \otimes B_t(\tau_1)], [L_t(p) \otimes B_t(\tau_2)])$ bezüglich einer festen $K$-Basis von $Q$ Polynome in $K[z_1, z_2]$ (vom Grad höchstens 2). Da ihr Rang über $F = \operatorname{Frac}(K[z_1, z_2])$ gleich $t_0$ ist, verschwinden sämtliche $(t_0+1)$-Minoren in $F$, sind also das Nullpolynom in $K[z_1, z_2]$. Der Auswertungshomomorphismus $K[z_1, z_2] \to K$ an jeder Stelle $(a_1, a_2) \in K^2$ sendet das Nullpolynom auf $0$ — unabhängig von der Größe oder Charakteristik von $K$ (insbesondere auch über $\mathbb{F}_2$). Skaliert man ein $p' = (c_0, c_1, c_2) \in K^3$ mit $c_0 \ne 0$ auf $(1, c_1/c_0, c_2/c_0)$, so ändert der Skalar $c_0 \ne 0$ den Rang nicht, sodass die Zeilenmatrix an $p'$ höchstens Rang $t_0$ über $K$ hat.
- **Die beiden anderen Karten (Präzisierung):** In Karte 2 mit $p^{(2)} = (w_1, 1, w_2)$ und Basis $\sigma_1 = e_1 - w_1 e_2$, $\sigma_2 = e_3 - w_2 e_2$ von $(p^{(2)})^\perp$ ist die analoge Matrix $N^{(2)}(w_1, w_2)$ polynomial über $K[w_1, w_2]$. Der $K$-Körperisomorphismus $\iota : K(w_1, w_2) \xrightarrow{\sim} K(z_1, z_2)$ mit $\iota(w_1) = 1/z_1$, $\iota(w_2) = z_2/z_1$ erfüllt
  $$\iota(p^{(2)}) = \frac{1}{z_1} p, \qquad \iota(\sigma_1) = -\frac{1}{z_1}\tau_1, \qquad \iota(\sigma_2) = \tau_2 - \frac{z_2}{z_1}\tau_1.$$
  Entscheidend dafür, dass $\iota$ mit der Projektion nach $Q$ vertauscht, ist, dass $S_0$ über $K$ definiert ist (die Projektionsmatrix hat Einträge in $K$, bleibt also unter $\iota$ fest). Daher entsteht $\iota(N^{(2)})$ aus $N^{(1)}$ durch Skalarmultiplikation mit $1/z_1 \ne 0$ und Rechtsmultiplikation mit der invertierbaren Blockmatrix $\begin{pmatrix} -1/z_1 & -z_2/z_1 \\ 0 & 1 \end{pmatrix} \otimes I_{\dim Q} \in \mathrm{GL}_{2\dim Q}(F)$, hat also denselben generischen Rang $t_0$. Karte 3 folgt symmetrisch.
  *Hinweis:* Auch die Bemerkung in Fable §5.2 trägt: Die vier Punkte $(1,0,0), (1,1,0), (1,0,1), (1,1,1)$ liegen alle in Karte 1, je drei haben Determinante $\pm 1$, und die Matrix mit Zeilen $(-p_1, p_2, p_3)$ liegt in $\mathrm{GL}_3(\mathbb{Z})$ und überführt den Standardrahmen $(e_1^*, e_2^*, e_3^*, e_1^*+e_2^*+e_3^*)$ projektiv in diese vier Punkte (in jeder Charakteristik; zusätzlich direkt über $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5$ geprüft). Damit ist der Kartenwechsel gar nicht nötig.
- **Übergang auf $Q$:** Hat der Zeilenraum $W_1 \subseteq Q \oplus Q$ an $p'$ höchstens die Dimension $t_0$, so ist $\operatorname{span}_K\{[L_t(p') \otimes B_t(v)] : t,\, v \in p'^\perp\} = \operatorname{pr}_1(W_1) + \operatorname{pr}_2(W_1)$ von Dimension höchstens $\dim \operatorname{pr}_1(W_1) + \dim \operatorname{pr}_2(W_1) \le 2 t_0$.

### 2. Lemma B, Schritte 3 und 4 (sowie Schritt 2; Auftrag 1b) — **trägt**

**hergeleitet.**

- **Schritt 2 (mitgeprüft):** Die Spurabbildung $\operatorname{tr} : V^* \otimes V \to K$, $p' \otimes v \mapsto p'v$, ist über jedem Körper surjektiv (da $\operatorname{tr}(e_1^* \otimes e_1) = 1$), also hat $\mathfrak{sl} = \ker(\operatorname{tr})$ in jeder Charakteristik — auch in Charakteristik 2 und 3 — die Dimension 8. Die ersten drei Punkte liefern die sechs Nebendiagonaltensoren $e_i^* \otimes e_j$ ($i \ne j$), der vierte liefert modulo diesen die Tensoren $\sum_{j=1}^3 v_j e_j^* \otimes e_j$ mit $v_1 + v_2 + v_3 = 0$ (etwa $e_1^* \otimes e_1 - e_3^* \otimes e_3$ und $e_2^* \otimes e_2 - e_3^* \otimes e_3$). Die acht Tensoren sind über jedem Körper unabhängig, spannen also $\mathfrak{sl}$ auf. Da $\Phi_t : V^* \otimes V \to (X_K \otimes Y_K)^*$ linear ist, wird $Q_0 = \sum_t [\Phi_t(\mathfrak{sl})]_Q$ von den vier Teilräumen aus Schritt 1 erzeugt, also $\dim Q_0 \le 8 t_0$.
- **Schritt 3 (Spurfaktorisierung):** In $Q' = Q/Q_0$ verschwindet $\psi_t := [\Phi_t]_{Q'} : V^* \otimes V \to Q'$ nach Konstruktion auf $\mathfrak{sl} = \ker(\operatorname{tr})$. Da $\operatorname{tr} : V^* \otimes V \to K$ surjektiv ist, existiert nach der universellen Eigenschaft des Quotienten ein eindeutiges $z_t \in Q'$ mit $\psi_t(\omega) = \operatorname{tr}(\omega) z_t$ für alle $\omega \in V^* \otimes V$, insbesondere $[L_t(p') \otimes B_t(v)]_{Q'} = (p'v) z_t$. Dies benutzt keine direkte Zerlegung $V^* \otimes V = \mathfrak{sl} \oplus K \cdot I_3$ und trägt daher auch in Charakteristik 3 (wo $I_3 \in \mathfrak{sl}$ liegt).
  Die Brent-Gleichung (BR) ergibt sich direkt durch Auswerten von $AB = \sum_t \alpha_t(A)\beta_t(B) C_t$ an $A = x p'$ und $B = v y^T$ (wobei $AB = (p'v) x y^T$) und Anwenden von $\varphi \in (X_K \otimes Y_K)^*$. Für ein Paar $(p', v)$ mit $p'v = 1$ (etwa $e_1^*, e_1$) folgt nach Projektion auf $Q'$ die Gleichung $[\varphi]_{Q'} = \sum_t \varphi(C_t) z_t$ für jedes $\varphi$, also spannen die $z_t$ ganz $Q'$ auf.
- **Schritt 4 (direkte Summe der $Y_t$):** Ist $z_t \ne 0$, so ist $L_t : V^* \to X_K^*$ injektiv (wäre $L_t(p') = 0$ für $p' \ne 0$, so wähle $v \in V$ mit $p'v = 1$ und erhalte $z_t = [L_t(p') \otimes B_t(v)]_{Q'} = 0$, Widerspruch) und ebenso $B_t : V \to Y_K^*$ injektiv (wähle zu $v \ne 0$ ein $p'$ mit $p'v = 1$).
  Wegen $\dim V^* = 3 = \dim X_K^*$ (hier geht $n = k = 3$ ein) ist $L_t$ dann bijektiv; ebenso ist $B_t : V \xrightarrow{\sim} Y_t := \operatorname{im} B_t$ bijektiv und $\dim Y_t = 3$. Für alle $\xi \in X_K^*$ und $y \in Y_t$ ist
  $$[\xi \otimes y]_{Q'} = [L_t(L_t^{-1}\xi) \otimes B_t(B_t^{-1}y)]_{Q'} = \langle L_t^{-1}\xi, B_t^{-1}y \rangle\, z_t.$$
  Wähle eine Basis $z_{t_1}, \dots, z_{t_\kappa}$ von $Q'$ aus den Erzeugern $\{z_t\}$ ($\kappa = \dim Q'$). Dann ist jedes $z_{t_i} \ne 0$. Aus $\sum_{i=1}^\kappa y_i = 0$ mit $y_i \in Y_{t_i}$ folgt für jedes $\xi \in X_K^*$ die Gleichung
  $$0 = \left[\xi \otimes \sum_{i=1}^\kappa y_i\right]_{Q'} = \sum_{i=1}^\kappa \langle L_{t_i}^{-1}\xi, B_{t_i}^{-1}y_i \rangle\, z_{t_i}.$$
  Lineare Unabhängigkeit der $z_{t_i}$ liefert $\langle L_{t_i}^{-1}\xi, B_{t_i}^{-1}y_i \rangle = 0$ für alle $i$ und alle $\xi \in X_K^*$. Weil $L_{t_i}$ surjektiv ist, durchläuft $L_{t_i}^{-1}\xi$ ganz $V^*$; die Nichtausgeartetheit der Paarung $V^* \times V \to K$ erzwingt $B_{t_i}^{-1}y_i = 0$, also $y_i = 0$. Die Summe $\bigoplus_{i=1}^\kappa Y_{t_i} \subseteq Y_K^*$ ist daher direkt, also $3\kappa \le m$ und $\dim Q' = \kappa \le \lfloor m/3 \rfloor$ (auch für $\kappa = 0$ und $m < 3$ gültig). Zusammen folgt $3m - \dim S_0 = \dim Q = \dim Q_0 + \dim Q' \le 8 t_0 + \lfloor m/3 \rfloor$.

### 3. Lemma A (Auftrag 2) — **trägt**

**hergeleitet.** Prüffragen: (i) Folgt aus $\mathcal{A}L = L$ wirklich $L = \bigoplus_\gamma H_\gamma$? (ii) Ist $\bigoplus_\gamma H_\gamma$ über $K$ definiert, obwohl zur Trennung der Klassen ein $x \in X$ über $F$ (nicht notwendig über $K$) gewählt wird?

- **Zerlegung $L = \bigoplus_\gamma H_\gamma$:** Die Relation $t \sim t' \iff (\forall x \in X : q_x(t) = q_x(t'))$ partitioniert die endliche Indexmenge $\{1,\dots,r\}$ in disjunkte Klassen $I_\gamma$. Auf $I_\gamma$ ist $q_x(t) = \lambda_\gamma(x)$ mit linearem $\lambda_\gamma : X \to F$; für $\gamma \ne \gamma'$ ist $\lambda_\gamma \ne \lambda_{\gamma'}$, also $\ker(\lambda_\gamma - \lambda_{\gamma'}) \subsetneq X$ ein echter $F$-Unterraum. Da $F = K(z_1, z_2)$ stets unendlich ist (auch für endliches $K$) und es nur endlich viele Paare $(\gamma, \gamma')$ gibt, existiert ein $x^* \in X$ mit paarweise verschiedenen Werten $c_\gamma = \lambda_\gamma(x^*) \in F$.
  Der Diagonaloperator $D^* : f \mapsto q_{x^*} \odot f$ lässt $L$ invariant (da $\mathcal{A}L = L$) und wirkt auf $F^{I_\gamma}$ als Skalar $c_\gamma$. Das Lagrange-Interpolationspolynom $P_{\gamma_0}(T) = \prod_{\gamma \ne \gamma_0} (T - c_\gamma)/(c_{\gamma_0} - c_\gamma) \in F[T]$ (bzw. $1$ bei nur einer Klasse) liefert als $P_{\gamma_0}(D^*)$ exakt die Koordinatenprojektion $\pi_{I_{\gamma_0}}$ auf $F^{I_{\gamma_0}}$. Weil $L$ unter $D^*$ invariant ist, ist $L$ auch unter allen $\pi_{I_\gamma}$ invariant, also $L = \bigoplus_\gamma (L \cap F^{I_\gamma})$.
  Wegen $1 = q_0 \in \mathcal{A}$ ist $\mathcal{K} \subseteq \mathcal{A}\mathcal{K}$, also $L = (\mathcal{A}\mathcal{K})^\perp \subseteq \mathcal{K}^\perp = \operatorname{im} W^T$, mithin $L \cap F^{I_\gamma} \subseteq H_\gamma := \operatorname{im} W^T \cap F^{I_\gamma}$. Umgekehrt gilt für jedes $f \in H_\gamma$, $\kappa \in \mathcal{K}$ und $x \in X$:
  $$\langle f, q_x \odot \kappa \rangle = \sum_{t \in I_\gamma} f_t \lambda_\gamma(x) \kappa_t = \lambda_\gamma(x) \langle f, \kappa \rangle = 0,$$
  also $f \in (\mathcal{A}\mathcal{K})^\perp = L$. Somit $H_\gamma = L \cap F^{I_\gamma}$ und $L = \bigoplus_\gamma H_\gamma$.
- **Definition über $K$ trotz nicht-konstantem $x^*$:** Der Vektor $x^* \in F^3$ wird ausschließlich dazu verwendet, die Mengengleichheit $L = \bigoplus_\gamma H_\gamma$ über $F$ herzuleiten; im Ergebnis kommt $x^*$ nicht mehr vor. Jede Indexmenge $I_\gamma \subseteq \{1,\dots,r\}$ definiert den $K$-Unterraum $K^{I_\gamma} \subseteq K^r$ mit $F^{I_\gamma} = K^{I_\gamma} \otimes_K F$, und $W = W_K \otimes_K F$ hat konstante Einträge in $K$, sodass $\operatorname{im} W^T = (\operatorname{im} W_K^T) \otimes_K F$. Da Skalarerweiterung über einem Körper Schnitte erhält (äquivalent: der Lösungsraum eines homogenen linearen Systems über $K$ über $F$ ist der $F$-Spann seines Lösungsraums über $K$), gilt
  $$H_\gamma = \operatorname{im} W^T \cap F^{I_\gamma} = (\operatorname{im} W_K^T \cap K^{I_\gamma}) \otimes_K F.$$
  Wegen der Disjunktheit der $I_\gamma$ ist $H_K := \bigoplus_\gamma (\operatorname{im} W_K^T \cap K^{I_\gamma}) \subseteq \operatorname{im} W_K^T$ ein $K$-Unterraum mit $H_K \otimes_K F = L$. Da $W_K$ surjektiv ist (etwa nach (E3) über $K$: $W_K((\alpha_t(x e_1^T)\beta_t(e_1 y^T))_t) = x \otimes y$), ist $W_K^T : (X_K \otimes Y_K)^* \to K^r$ injektiv. Mit $S_0 = (W_K^T)^{-1}(H_K)$ folgt $W^T(S_0 \otimes_K F) = L$, also $\dim_K S_0 = \dim_F L = d$, und wegen $L \subseteq \mathcal{A} \odot L \subseteq W^T(S)$ nach (N) sowie Injektivität von $W^T$ auch $S_0 \otimes_K F \subseteq S$.

### 4. Bilanz (Bil) und volle Dualinklusion (N) (Auftrag 3) — **trägt**

**hergeleitet.**

- **Budget (Bu):** $\dim \mathcal{K} = r - 3m = 3m + e$ (da $W$ nach (E3) surjektiv ist), $\dim J = 2m$ (da $b$ nach (E2) injektiv ist und $u$ keine Nullkoordinate hat), $J \subseteq P \subseteq \mathcal{K}$, also $l = \dim(P/J) \le m + e$. Die Abbildung $(P/J)^2 \to \mathcal{A}P/P$, $([p_1],[p_2]) \mapsto [q_1 p_1 + q_2 p_2] \pmod P$, ist wegen $q_i J \subseteq P$ wohldefiniert, surjektiv und verschwindet auf dem Bild von $U \to (P/J)^2$, $\eta \mapsto (F_2\eta, -F_1\eta)$ (Kommutativität von $\odot$), dessen Kern $D = \ker F_1 \cap \ker F_2$ und dessen Bilddimension $2m - s = h$ ist. Also $\dim(\mathcal{A}P/P) \le 2l - h$. Die surjektive Abbildung $(\mathcal{K}/P)^3 \to \mathcal{A}\mathcal{K}/\mathcal{A}P$ liefert $\dim(\mathcal{A}\mathcal{K}/\mathcal{A}P) \le 3(m + e - l)$. Addiert man $\dim P = 2m + l$, fällt $l$ weg: $\dim \mathcal{A}\mathcal{K} \le 5m + 3e - h$, mithin $d = r - \dim \mathcal{A}\mathcal{K} \ge m - 2e + h$. Das gilt auch dann ohne Ausnahme, wenn $e \le 0$ ist (weil $J \subseteq \mathcal{K}$ bereits $m + e \ge l \ge 0$ erzwingt).
- **Volle Dualinklusion (N):** Zu prüfen war $\mathcal{A} \odot L \subseteq W^T(S)$ für beliebiges $x' \in X = F^3$.
  Zunächst stimmt die äquivalente Beschreibung von $S$ in §1: Mit der zu $\tau_1, \tau_2$ dualen Basis $\tau_1^*, \tau_2^*$ von $T^*$ gilt für $\zeta = \sum_c x_c \otimes \eta_c \in \ker M$ genau $(\varphi \otimes \tau_i^*)(\zeta) = \varphi(\pi_i \zeta)$, sodass $\varphi \otimes T^* \subseteq R = (\ker M)^\perp$ genau dann gilt, wenn $\varphi$ auf $\pi_1(\ker M)$ und $\pi_2(\ker M)$ verschwindet.
  Für festes $\zeta = \sum_c x_c \otimes \eta_c \in \ker M$, $i \in \{1, 2\}$ und $\omega = \sum_c a(x_c) \odot \dot b(\pi_i \eta_c)$ gilt nach (E3) (die $F$-linear in $x_c \in F^3$ ist) $W(\omega) = \pi_i(\zeta)$. Für jedes $x' \in X$ gilt mit $\kappa_c = a(x') \odot \dot b(\pi_i \eta_c) - a^i(x') \odot b(\eta_c)$:
  $$\sum_c a(x_c) \odot \kappa_c = a(x') \odot \omega - a^i(x') \odot \sum_c a(x_c) \odot b(\eta_c) = a(x') \odot \omega - a^i(x') \odot M(\zeta) = a(x') \odot \omega.$$
  Nach (E2) und (E3) — beide $F$-linear in $x'$, also auch für nicht-konstantes $x' \in F^3$ gültig — ist $W(\kappa_c) = x' \otimes \pi_i(\eta_c) - x' \otimes \pi_i(\eta_c) = 0$, also $\kappa_c \in \mathcal{K}$. Koordinatenweise Division durch das nullstellenfreie $u = a(x_0)$ gibt $q_{x'} \odot \omega = \sum_c q_{x_c} \odot \kappa_c \in \mathcal{A}\mathcal{K}$.
  Für $f \in L = (\mathcal{A}\mathcal{K})^\perp$ und jedes $x' \in X$ folgt:
  1. Für alle $\kappa \in \mathcal{K}$ ist $\langle q_{x'} \odot f, \kappa \rangle = \langle f, q_{x'} \odot \kappa \rangle = 0$, also $q_{x'} \odot f \in \mathcal{K}^\perp = \operatorname{im} W^T$, mithin $q_{x'} \odot f = W^T \varphi$ für ein (eindeutiges) $\varphi \in (X \otimes Y)^*$.
  2. Für alle $\zeta \in \ker M$ und $i \in \{1, 2\}$ ist $\varphi(\pi_i \zeta) = \varphi(W(\omega)) = \langle W^T \varphi, \omega \rangle = \langle q_{x'} \odot f, \omega \rangle = \langle f, q_{x'} \odot \omega \rangle = 0$, also $\varphi \in S$.
  Damit ist $\mathcal{A} \odot L \subseteq W^T(S)$ vollständig und charakteristikfrei hergeleitet.
- **(Z2) und die Bilanzkette (Bil):** Wegen $S \otimes T^* \subseteq R$ ist $2\dim S \le \dim R = 2m + l$. Mit $j = \dim \mathcal{A}L$ gilt $d \le j$ (wegen $1 \in \mathcal{A}$) und $j \le \dim W^T(S) = \dim S$ (wegen (N) und Injektivität von $W^T$). Zusammen ergibt sich die Kette
  $$2(m - 2e + h) \le 2d \le 2j \le 2\dim S \le 2m + l.$$
  Mit $\varepsilon_1 = d - (m - 2e + h) \ge 0$, $\varepsilon_2 = j - d \ge 0$ und $t_1 = 2m + l - 2j \ge 0$ folgt identisch $g + 2\varepsilon_1 + 2\varepsilon_2 + t_1 = 4e$.
  Da $g = 2h - l \ge 0$ gilt (Surjektivität von $(U/D)^2 \to P/J$), schließt das sofort $e < 0$ aus, erzwingt $g = 0$ für $e = 0$, und erzwingt für $e = 1, g \ge 3$ sofort $2\varepsilon_1 + 2\varepsilon_2 + t_1 \le 1$, also $\varepsilon_1 = \varepsilon_2 = 0$, d. h. $d = m - 2 + h$, $\mathcal{A}L = L$ (aus $L \subseteq \mathcal{A}L$ und $\dim \mathcal{A}L = \dim L$) sowie $t_0 = 2m + l - 2d = t_1 = 4 - g \in \{0, 1\}$.

### 5. Die Wachstumsschranke (MAC2) (Auftrag 4) — **trägt**

**hergeleitet.** Zunächst zu §4.1: Die Definition $C_{-1} = J$, $C_k = \{v \in J : q_1^\alpha q_2^\beta \odot v \in J\ \forall \alpha + \beta \le k+1\}$ ergibt $C_0 = u \odot b(D)$, $\dim V_0 = l$, $\dim V_1 = h$, wohl-definierte vertauschende Abbildungen $t_1, t_2 : V_{j+1} \to V_j$ für alle $j \ge 0$, und die gemeinsame Injektivität (GI) folgt direkt durch Aufspalten jedes Monoms vom Grad $j+1 \ge 2$ als $q_1 \cdot (\text{Grad } j)$ oder $q_2 \cdot (\text{Grad } j)$. Auch (L12) trägt: $w \mapsto (t_2 w, -t_1 w)$ bildet $V_2$ nach (GI) injektiv in den Kern der surjektiven Abbildung $V_1 \oplus V_1 \to V_0$ ab, der Dimension $2h - l = g$ hat.

Zu den Schritten von (MAC2) für $j \ge 1$:
- **Schritt (a):** Induktion nach $j$ mittels (GI): Ist $0 \ne k \in V_j$, so existiert ein Monom vom Grad $j$ in $t_1, t_2$, das $k$ auf ein Element $\ne 0$ in $V_0$ abbildet.
- **Schritt (b):** Seien $\ell_0, \dots, \ell_j$ paarweise nicht proportionale (insbesondere von null verschiedene) Linearformen in $t_1, t_2$; solche $j+1$ Formen existieren, weil $F$ unendlich ist (schon $|F| \ge j$ genügt). Setze $K_i = \ker(\ell_i : V_j \to V_{j-1})$ (wohldefiniert, da $j \ge 1$). Ist $\sum_{i=0}^j k_i = 0$ mit $k_i \in K_i$ und $i_0$ fest, so hat $G = \prod_{i \ne i_0} \ell_i$ den Grad $j$. Wegen der Vertauschbarkeit der $t_i$ lässt sich für jedes $i \ne i_0$ der Faktor $\ell_i$ nach rechts ziehen, sodass $G(k_i) = 0 \in V_0$; aus $\sum_i k_i = 0$ folgt $G(k_{i_0}) = 0 \in V_0$. Ebenso tötet jede Form $\ell_{i_0} \cdot G'$ vom Grad $j$ das Element $k_{i_0}$. Im $(j+1)$-dimensionalen Raum der Formen vom Grad $j$ bilden die Vielfachen von $\ell_{i_0}$ eine Hyperebene (Dimension $j$), und $G$ liegt nicht darin (ein Vektor $v_0 \ne 0$ mit $\ell_{i_0}(v_0) = 0$ erfüllt $\ell_i(v_0) \ne 0$ für alle $i \ne i_0$, also $G(v_0) \ne 0$). Also spannen $G$ und die Vielfachen von $\ell_{i_0}$ alle Formen vom Grad $j$ auf; damit tötet jedes Monom vom Grad $j$ das Element $k_{i_0}$, und nach (a) ist $k_{i_0} = 0$. Die Summe $\bigoplus_{i=0}^j K_i \subseteq V_j$ ist daher direkt, also $\sum_{i=0}^j \dim K_i \le \dim V_j$ und $\min_i \dim K_i \le \lfloor \dim V_j / (j+1) \rfloor$.
- **Schritt (c):** Für eine Linearform $\ell$ und ein linear unabhängiges $\ell'$:
  1. *Richtiger Zielkern:* Für $w \in \ker(\ell|_{V_{j+1}})$ gilt $\ell'(\ell(w)) = 0$, wegen der Vertauschbarkeit also $\ell(\ell'(w)) = \ell'(\ell(w)) = 0 \in V_{j-1}$ (wieder wohldefiniert für $j \ge 1$). Damit landet $\ell'(w)$ tatsächlich in $\ker(\ell|_{V_j})$.
  2. *Injektivität:* Gilt für $w \in \ker(\ell|_{V_{j+1}})$ zudem $\ell'(w) = 0 \in V_j$, so sind sowohl $\ell(w) = 0$ als auch $\ell'(w) = 0$. Da $(\ell, \ell')$ eine Basis von $\operatorname{span}(t_1, t_2)$ bildet, sind $t_1, t_2$ Linearkombinationen von $\ell, \ell'$, also $t_1(w) = t_2(w) = 0 \in V_j$, und nach (GI) ist $w = 0$.
  3. *Abschätzung:* $\dim V_{j+1} = \dim \ker(\ell|_{V_{j+1}}) + \operatorname{rk}(\ell|_{V_{j+1}}) \le \dim \ker(\ell|_{V_j}) + \dim V_j$. Mit dem $\ell_i$ aus (b) folgt (MAC2).
- **Folgerung (K):** Ist $g \le 2$, so liefert (L12) $\dim V_2 \le g \le 2$. Per Induktion ab $j = 2$ gilt $\lfloor \dim V_j / (j+1) \rfloor = 0$ (wegen $\dim V_j \le 2 < 3 \le j+1$), also $\dim V_j \le \dim V_2 \le g$ für alle $j \ge 2$. Summieren über $j = 2, \dots, k+1$ (mit $V_j = C_{j-2}/C_{j-1}$) ergibt $\dim C_0 - \dim C_k = \sum_{j=2}^{k+1} \dim V_j \le k g$, also $\dim C_k \ge s - k g$ für jedes $k \ge 0$.

### 6. (AS) in Charakteristik $p$ (Auftrag 5) — **trägt**

**hergeleitet.** Prüffragen: (i) Trägt die Ableitungsrechnung für nicht-konstante $x_c \in F^3$ und in beliebiger Charakteristik? (ii) Trägt der Abstieg auf den Teilkörper $F^p$ in Charakteristik $p > 0$?

- **Ableitung und nicht-konstante $x_c$:** Die partiellen Ableitungen $\partial_i = \partial/\partial z_i$ sind wohl-definierte $K$-Derivationen auf $F = K(z_1, z_2)$ in jeder Charakteristik. Für $x_c = \sum_{\alpha=1}^3 x_{c,\alpha} e_\alpha \in F^3$ gilt
  $$\partial_i(a(x_c)_t) = \partial_i\!\left(\sum_{\alpha=1}^3 x_{c,\alpha}\,\alpha_t(e_\alpha p)\right) = \sum_{\alpha=1}^3 (\partial_i x_{c,\alpha})\,\alpha_t(e_\alpha p) + \sum_{\alpha=1}^3 x_{c,\alpha}\,\alpha_t(e_\alpha e_{i+1}^T) = a(\partial_i x_c)_t + a^i(x_c)_t,$$
  weil die Werte $\alpha_t(e_\alpha e_\beta^T) \in K$ im Kern von $\partial_i$ liegen.
  Sei $\Pi \ne 0$ eine homogene Relation minimalen Grades $j$ ($1 \le j \le k+2$) mit $b(\eta) \odot \Pi(a) = 0$. In jeder Koordinate $t$ ist $b(\eta)_t = 0$ oder $\Pi(a)_t = 0$ in $F$, also auch $b(\eta) \odot \partial_i(\Pi(a)) = 0$ (es wird nie $b(\eta)$ abgeleitet).
  Für jede Form $P$ vom Grad $j - 1 \le k + 1$ gilt $P(1, q_1, q_2) \odot v \in J = u \odot b(U)$ (wegen $v = u \odot b(\eta) \in C_k$), also $P(1, q_1, q_2) \odot b(\eta) = b(\varepsilon(P))$ und nach Multiplikation mit $u^{j-1}$ exakt $b(\eta) \odot P(a) = u^{j-1} \odot b(\varepsilon(P))$ (auch im Randfall $j = 1$ mit $u^0 = 1$).
  Die Produkt- und Kettenregel liefert $\partial_i(\Pi(a)) = (\partial_i \Pi)(a) + \sum_c \Pi_c(a) \odot a(\partial_i x_c) + \sum_c \Pi_c(a) \odot a^i(x_c)$. Die Zerlegung $(\partial_i \Pi)(X) = \sum_{c=0}^2 X_c P_c(X)$ mit Formen $P_c$ vom Grad $j - 1$ benutzt **nicht** die Eulersche Formel (die bei $p \mid j$ scheitern würde), sondern schlicht die Tatsache, dass jedes Monom vom Grad $j \ge 1$ durch mindestens ein $X_c$ teilbar ist — also gültig über jedem Ring.
  Nach Multiplikation mit $b(\eta)$, Division durch das nullstellenfreie $u^{j-1}$ und Anwenden von $W$ verschwinden die ersten beiden Summen nach (E1) (die für alle $x \in F^3$, insbesondere für $\partial_i x_c$, gilt), und die dritte liefert nach (E2) $\sum_{c=0}^2 x_c \otimes \pi_i(\varepsilon(\Pi_c)) = 0$ für $i = 1, 2$. Da $x_0, x_1, x_2$ eine Basis von $X$ und $(\pi_1, \pi_2)$ injektiv ist, folgt $\varepsilon(\Pi_c) = 0$, also $b(\eta) \odot \Pi_c(a) = 0$ für alle $c$. Wegen der Minimalität von $j$ (bei $j = 1$: weil $b(\eta) \ne 0$ und $\Pi_c \in F$ konstant ist) folgt $\Pi_c = 0$ als formales Polynom für $c = 0, 1, 2$.
- **Abstieg auf $F^p$ in Charakteristik $p > 0$:** Aus $\Pi_c = 0$ für alle $c$ folgt in Charakteristik $p > 0$, dass in jedem vorkommenden Monom von $\Pi \ne 0$ alle Exponenten durch $p$ teilbar sind; insbesondere gilt $p \mid j$, $j' := j/p$ erfüllt $1 \le j' < j$, und $\Pi(X) = \sum_{|\nu|=j'} c_\nu X^{p\nu}$ mit nicht sämtlich verschwindenden $c_\nu \in F$.
  In Charakteristik $p$ ist der Frobenius $y \mapsto y^p$ ein injektiver Körperhomomorphismus, sein Bild $F^p = \{y^p : y \in F\}$ also ein Teilkörper von $F$ (ohne Perfektheitsannahme an $K$ oder $F$). Auf dem Träger $T_\eta = \operatorname{supp}(b(\eta)) \ne \varnothing$ lautet die Bedingung $b(\eta) \odot \Pi(a) = 0$ genau
  $$\sum_{|\nu|=j'} c_\nu (a_t^\nu)^p = 0 \qquad \forall t \in T_\eta,$$
  wobei $a_t^\nu = a(x_0)_t^{\nu_0} a(x_1)_t^{\nu_1} a(x_2)_t^{\nu_2} \in F$. Alle Matrixeinträge $(a_t^\nu)^p$ liegen im Teilkörper $F^p$. Da dieses homogene lineare System über $F$ eine nichttriviale Lösung besitzt und der Rang einer Matrix unter der Körpererweiterung $F/F^p$ unverändert bleibt, besitzt es auch eine nichttriviale Lösung $(\tilde c_\nu)$ in $F^p$ (Fable wiederverwendet für diese neue Lösung den Buchstaben $c_\nu$; gemeint ist ausdrücklich eine neue Lösung über $F^p$). Schreibe $\tilde c_\nu = d_\nu^p$ mit $d_\nu \in F$ (nicht alle null). Dann gilt für jedes $t \in T_\eta$:
  $$0 = \sum_{|\nu|=j'} d_\nu^p (a_t^\nu)^p = \left(\sum_{|\nu|=j'} d_\nu a_t^\nu\right)^p,$$
  und da $F$ ein Körper ist (nullteilerfrei), folgt $\sum_{|\nu|=j'} d_\nu a_t^\nu = 0$ für jedes $t \in T_\eta$. Das liefert die nichttriviale homogene Relation $\widetilde\Pi(X) = \sum_{|\nu|=j'} d_\nu X^\nu$ vom Grad $j' = j/p$ mit $1 \le j' < j \le k+2$ gegen die Minimalität von $j$.
- **Folgerung $\binom{k+3}{2} \le 2m$:** Für jede Form $\Pi$ vom Grad $k+1$ ist $u^k \odot (\Pi(1,q_1,q_2) \odot v) = b(\eta) \odot \Pi(a(x_0), a(x_1), a(x_2))$. Da $u^k$ keine Nullkoordinate hat, ist $\Pi \mapsto \Pi(1,q_1,q_2) \odot v \in J$ nach dem obigen Satz (für $j = k+1 \le k+2$) injektiv, also $\binom{(k+1)+2}{2} = \binom{k+3}{2} \le \dim J = 2m$.

### 7. Arithmetik in §6 (Auftrag 6) — **trägt**

**hergeleitet (symbolisch und per Python-Programm in Anhang A für $m = 1,\dots,50$).**

Aus $r \le 6m + 1$ wird nach Streichen von Nullprodukten $r = 6m + e$ mit $e \le 1$; (Bil) erzwingt $0 \le g \le 4e$, also $e \in \{0, 1\}$ und $g \in \{0, 1, 2, 3, 4\}$ (bei $e = 0$ nur $g = 0$). Weiter gilt $l = 2h - g \le m + e$, also $h \le \lfloor (m + e + g)/2 \rfloor$ und $s = 2m - h \ge (3m - e - g)/2$.

- **$g = 0$ ($e \in \{0, 1\}$):** $s \ge (3m - 1)/2 \ge 1$ für alle $m \ge 1$; nach (K) ist $\dim C_k \ge s > 0$ für alle $k \ge 0$, gegen (AS) ($\binom{k+3}{2} \le 2m$ für alle $k$). Widerspruch für jedes $m \ge 1$.
- **$g = 1, e = 1$:** $s \ge (3m - 2)/2$, also $s \ge 1$ für alle $m \ge 1$. Mit $k = s - 1 \ge 0$ ist $\dim C_{s-1} \ge 1$, also $\binom{s+2}{2} \le 2m$. Für $m \ge 2$ gilt $\binom{s+2}{2} \ge \frac{(3m+2)\cdot 3m}{8} > 2m \iff 9m^2 > 10m$; für $m = 1$ ist $s \ge 1$ und $\binom{3}{2} = 3 > 2$. Widerspruch für jedes $m \ge 1$.
- **$g = 2, e = 1$:** $s \ge (3m - 3)/2$. Für $m \ge 2$ ist $s \ge 2 \ge 1$, also $k = \lceil s/2 \rceil - 1 = \lfloor (s-1)/2 \rfloor \ge 0$ und $s - 2k \ge 1 > 0$, mithin $C_k \ne 0$ und $\binom{k+3}{2} \le 2m$. (Kleine Randbemerkung: Bei $m = 1, h = 2, s = 0$ wäre $k = -1 < 0$; für den Satz ab $m \ge 6$ bzw. $m \ge 7$ ist $s \ge 8$ und $k \ge 3 \ge 0$ automatisch erfüllt.) Es gilt
  $$k + 3 = \lceil s/2 \rceil + 2 \ge \frac{s}{2} + 2 \ge \frac{3m - 3}{4} + 2 = \frac{3m + 5}{4},$$
  also $\binom{k+3}{2} \ge \frac{(3m+5)(3m+1)}{32}$. Die Ungleichung $\frac{(3m+5)(3m+1)}{32} > 2m$ ist äquivalent zu $9m^2 - 46m + 5 = (9m - 1)(m - 5) > 0$, also für alle **$m \ge 6$** erfüllt.
  Exakte ganzzahlige Prüfung für $m \le 50$: Überlebende sind genau $m \in \{1, 2, 3, 5\}$ ($m = 4$ fällt ebenfalls wegen $s \ge 5, k = 2, \binom{5}{2} = 10 > 8$; bei $m = 5$ ist $h = 4, l = 6, s = 6, k = 2, \binom{5}{2} = 10 = 2m$ scharf).
- **$g = 4, e = 1$:** Lemma A und B liefern $h \ge 2m + 2 - \lfloor m/3 \rfloor$, während $h \le (m + 5)/2$. Zusammen $3m - 1 \le 2\lfloor m/3 \rfloor \le 2m/3$, also $7m \le 3$: Widerspruch für jedes $m \ge 1$.
- **$g = 3, e = 1$:** Lemma A und B liefern $h \ge 2m - 6 - \lfloor m/3 \rfloor$, während $h \le (m + 4)/2$. Zusammen $3m - 16 \le 2\lfloor m/3 \rfloor$. Wegen $2\lfloor m/3 \rfloor \le 2m/3$ ist $3m - 16 - 2\lfloor m/3 \rfloor \ge (7m - 48)/3 > 0$ für alle **$m \ge 7$**.
  Exakte ganzzahlige Prüfung für $m \le 50$: Überlebende sind genau $m \in \{1, 2, 3, 4, 5, 6\}$; bei $m = 6$ ist $h_{\text{lo}} = 12 - 6 - 2 = 4 \le 5 = h_{\text{hi}}$, also sind $h \in \{4, 5\}$ tatsächlich möglich. Auch die fünf Tabellenzeilen in §7.1 für $m = 4, 5, 6$ wurden exakt reproduziert.

### 8. Normalform ohne Erweiterung von $K$ (Auftrag 7) — **trägt**

**hergeleitet.** Zu prüfen waren zwei Punkte: (i) Existiert eine Basis $x_0, x_1, x_2$ von $X = F^3$ mit nullstellenfreiem $u = a(x_0)$ für beliebige (auch endliche) Körper $K$? (ii) Benötigt irgendein Schritt in §§1–6 eine Erweiterung des Konstantenkörpers $K$ oder die Konstanz der Basis $x_0, x_1, x_2$?

- **Wählbarkeit von $u = a(x_0)$ ohne Nullkoordinate:** Nach Streichen von Nullprodukten ist kein $\alpha_t$ null. Für $p = (1, z_1, z_2)$ bedeutet $L_t(p) = 0$ in $X^*$, dass $\alpha_t(e_i e_1^T) + z_1 \alpha_t(e_i e_2^T) + z_2 \alpha_t(e_i e_3^T) = 0$ in $K[z_1, z_2]$ für $i = 1, 2, 3$; wegen der $K$-Unabhängigkeit von $1, z_1, z_2$ erzwingt das $\alpha_t = 0$, Widerspruch. Somit ist jedes $\ker L_t(p) \subsetneq X = F^3$ eine echte Hyperebene über $F$. Da $F = K(z_1, z_2)$ stets unendlich ist (selbst für $K = \mathbb{F}_2$), überdeckt eine endliche Vereinigung echter Unterräume nicht ganz $X$ (konstruktiv: $\prod_{t=1}^r L_t(p)(1, T, T^2) \in F[T]$ ist ein nichttriviales Polynom vom Grad $\le 2r$, hat also eine Nicht-Nullstelle $\lambda \in F$, und $x_0 = (1, \lambda, \lambda^2)^T$ leistet das Gewünschte). Ergänzung zu einer Basis $x_0, x_1, x_2$ von $F^3$ benötigt keine Erweiterung von $K$.
- **Verträglichkeit im gesamten Beweis (§§1–6):**
  - (E1)–(E3) und $\partial_i a(x) = a(\partial_i x) + a^i(x)$ gelten für alle (auch nicht-konstanten) $x \in F^3$.
  - §3 ((Bu), (N), (Z2), (Bil)) und §4.1–§4.2 ((GI), (L12), (MAC2)) sind reine lineare Algebra über dem unendlichen Körper $F$; nirgends wird Konstanz von $x_0, x_1, x_2$ oder eine Körpererweiterung von $K$ benötigt.
  - §4.3 ((AS)) berücksichtigt nicht-konstante $x_c$ explizit durch den Term $\sum_c \Pi_c(a) \odot a(\partial_i x_c)$ und bleibt für den Frobenius-Abstieg im Teilkörper $F^p \subseteq F$.
  - §5.1 (Lemma A) wählt das trennende $x^*$ über $F$, erhält aber $S_0$ direkt über $K$ selbst (vgl. Punkt 3).
  - §5.2 (Lemma B) verwendet weder $u$ noch $x_0, x_1, x_2$; die vier Auswertungspunkte liegen in $\{0, 1\}^3 \subseteq K^3$, und die Halbstetigkeit arbeitet direkt mit dem Polynomring $K[z_1, z_2]$ über $K$.
  *(Die nur zur Anschauung genannte Kronecker-Normalform in §2 und die nur in §7.1 für $m \le 5$ erwähnte Schranke (Z) gehen nicht in den Beweis für $m \ge 7$ ein.)*

---

## Unabhängige Proben (zu §10 und §11)

**hergeleitet (exakte Rechnungen modulo $p = 10007$ mit Python 3 ohne Fremdbibliotheken; Code in Anhang A, Laufzeit unter 5 Sekunden).** Fable merkt in §10 und §11 an, dass in seinen 58 Läufen weder $Q' \ne 0$ noch bewegliches $S$ noch $C_1 \ne 0$ vorkamen. Alle drei Lücken der numerischen Proben lassen sich schließen:

1. **Echte Zerlegung mit beweglichem $S$ ($\langle 3, 3, 1 \rangle$, $r = 21$):**
   Betrachte Terme der Form $\alpha_t(A) = \operatorname{tr}((v_t u_t^T + c_t I_3)^T A)$, $\beta_t(b) = v_t^T b$ ($v_t, u_t \in K^3$, $c_t \in K$). Für jeden solchen Term verschwindet $L_t(p) \otimes B_t|_T$ auf dem beweglichen Kernvektor $\zeta(p) = \tau_1 \otimes \tau_2 - \tau_2 \otimes \tau_1 \in X \otimes T$, weil $L_t(p)|_T$ und $B_t|_T$ proportional sind. Die zugehörigen Tensoren spannen einen 21-dimensionalen Unterraum von $K^{3\times 3} \otimes K^3$ auf, der alle drei Scheiben von $\langle 3, 3, 1 \rangle$ enthält. Die resultierende **Brent-geprüfte** Zerlegung der Länge $r = 21$ ($e = 15$) hat:
   - $l = 3$, $h = 2$, $s = 0$, $g = 1$, $d = j = 0$, $\varepsilon_1 = 27$, $\varepsilon_2 = 0$, $t_1 = 5$ (Bilanz $1 + 54 + 0 + 5 = 60 = 4e$);
   - **bewegliches $S(p) = F \cdot p$:** $\dim S = \sigma_R = 1$, konstanter Schnitt $\dim S_0 = 0$, also **$c = \sigma_R - \dim S_0 = 1 > 0$** und $\Delta = 1$. Dies grenzt Lemma A konkret gegen den Fall $\Delta > 0$ ab;
   - in Lemma B: $t_0 = t + 2c = 3 + 2 = 5$, Ränge an allen vier Sonderpunkten $(5, 5, 5, 5)$ (scharf in Schritt 1 an allen vier Punkten — sowohl im Standardrahmen als auch im Einkarten-Rahmen), $\dim Q = \dim Q_0 = 3 \le 40$, $\dim Q' = 0$.

2. **Echte Zerlegung mit $Q' \ne 0$ ($\langle 3, 3, 3 \rangle$, $r = 91$, scharf in Lemma B Schritt 4):**
   Wählt man alle Terme so, dass $\sum_{i=1}^3 L_t(p)(e_i) B_t(v)(e_i) = c_t (pv)$ (d. h. $V_t U_t = c_t I_3$ in Matrixschreibweise, realisiert durch Paare $(g, g^{-1})$ mit $g \in \mathrm{GL}_3$ sowie Rang-1-Paare mit $V_t U_t = 0$, zusammen Dimension $81 - 8 = 73$ für die Diagonaleinträge von $AB$, ergänzt um die 18 Nebendiagonalterme der Schulmethode), so erhält man eine **Brent-geprüfte** Zerlegung von $\langle 3, 3, 3 \rangle$ der Länge $r = 91$ ($e = 73$) mit:
   - $l = 10$, $h = 6$, $s = 0$, $g = 2$, $d = j = 6$, $\sigma_R = \dim S_0 = 8$ ($S = S_0 = I_3^\perp$, $c = 0$, $\Delta = 2$);
   - **Lemma B Schritt 4 scharf:** $t_0 = 2m + l - 2\dim S_0 = 6 + 10 - 16 = 0$, Ränge an allen vier Sonderpunkten $(0, 0, 0, 0)$, $\dim Q = 1$, $\dim Q_0 = 0 \le 8 t_0 = 0$, und **$\dim Q' = 1 = \lfloor 3/3 \rfloor$** (Gleichheit in (B): $3m - \dim S_0 = 1 = 8 \cdot 0 + \lfloor 3/3 \rfloor$, auch im Einkarten-Rahmen). Durch direkte Summe von $k$ Kopien erhält man ebenso $\dim Q' = k = \lfloor 3k/3 \rfloor$ bei $t_0 = 0$.

3. **Künstliche Einzelschnitt-Modelle mit langer Kette ($C_1 \ne 0$, teils $C_2 \ne 0$) und scharfer Bilanz:**
   - *2D-Hankel-Einzelschnitt-Modell ($m = 6, r = 38, e = 2$) mit explizitem $(A, B, M, S, \mathcal{K})$:* 15 generische Punkte $(u_i, v_i) \in \mathbb{F}_p^2$, alle mit Gewichten $w \in \{(1,0), (0,1)\}$, die ersten 8 zusätzlich mit $w = (1,1)$ (zusammen $r = 38$ Koordinaten); $Y = \mathbb{F}_p[u, v]_{\le 2}$ ($\dim Y = 6 = m$), $J = T \otimes Y$ ($\dim 12$), $\mathcal{K} = P = T \otimes \mathbb{F}_p[u, v]_{\le 3}$ ($\dim 20, l = 8$). Ergebnis:
     - Kette $(J, C_0, C_1, C_2) = (12, 6, 2, 0)$ (**$C_1 \ne 0$**), Schichten $V_j = (8, 6, 4, 2)$, $h = 6$, $s = 6$, $g = 4$, **$\dim V_2 = 4 = g$ (scharf in (L12))**, (MAC2) erfüllt, (AS) auf $C_1$ erfüllt (Rang $10/10$ bis Grad 3, $\binom{4}{2} = 6 \le 12$);
     - Zeilenraum und Dualseite: $\sigma_R = \dim S = 10$, **$t = 0$ (scharf in (Z2))**, $d = 8 = m - 2e + h$ (**$\varepsilon_1 = 0$, scharf in (Bu)**), $\mathcal{A}L = L$ ($j = 8$, **$\varepsilon_2 = 0$**), $t_1 = 4$, Bilanz $g + 2\varepsilon_1 + 2\varepsilon_2 + t_1 = 4 + 0 + 0 + 4 = 8 = 4e$. Bemerkenswert: Hier gilt $\mathcal{A}L = L$ ($\varepsilon_2 = 0$) bei $\Delta = \sigma_R - d = 2 > 0$.
   - *Duplizierte-Punkte-2D-Polynommodelle für $e = 1$ (reine Koordinatenraum-Modelle $(q_0, q_1, q_2, J, \mathcal{K})$ ohne $T \otimes Y$-Zerlegung und ohne (E2)/(E3)):*
     - $D = 2$ ($m = 3, r = 19, e = 1$, 15 generische Punkte mit 4 Duplikaten): Kette $(6, 3, 1, 0)$ ($C_1 \ne 0$), $V_j = (4, 3, 2, 1)$, $g = 2$, $d = j = 4$, $\varepsilon_1 = \varepsilon_2 = 0$, $t_1 = 2$, (L12) und (AS) ($\binom{4}{2} = 6 = 2m$) scharf.
     - $D = 3$ ($m = 5, r = 31, e = 1$, 24 generische Punkte mit 7 Duplikaten): Kette $(10, 6, 3, 1, 0)$ ($C_1 \ne 0$ und $C_2 \ne 0$), $V_j = (5, 4, 3, 2, 1)$, $g = 3$, $d = j = 7$, $\varepsilon_1 = \varepsilon_2 = 0$, $t_1 = 1$, Bilanz $3 + 0 + 0 + 1 = 4 = 4e$, (L12), (Bu) und (AS) ($\binom{5}{2} = 10 = 2m$) alle scharf. Dies entspricht dem Zahlenprofil $(m,g,h,l,s,d) = (5,3,4,5,6,7)$ aus §7.1.

   **offen:** Keine dieser Einzelschnitt-Konstruktionen ist auf Komplettierbarkeit zu (E2)/(E3) oder zu einer echten Zerlegung geprüft; sie dienen wie im Auftrag gefragt als unabhängige Stimmigkeits- und Schärfeproben der einzelnen Schranken.

4. **Charakteristik-Probe (Lemma B, Schritt 2):** Für $p \in \{2, 3, 5\}$ wurde direkt verifiziert, dass sowohl der Standardrahmen $\{e_1^*, e_2^*, e_3^*, e_1^*+e_2^*+e_3^*\}$ als auch der Einkarten-Rahmen $\{(1,0,0), (1,1,0), (1,0,1), (1,1,1)\}$ einen 8-dimensionalen Teilraum (also ganz $\mathfrak{sl}_3(\mathbb{F}_p)$) aufspannen.

---

## Grenzen und Offenlegung

- Eine Sitzung, keine Subagenten, keine Fremdmodelle (Regeln 13 und 14 von `CLAUDE.md`).
- Rechenzeit insgesamt unter 10 Sekunden (Regel 15).
- Nicht geprüft wurden die Literaturangaben (Peng–Wu, Ivanov, Bläser), die Lean-Zeilenschätzung in §9 sowie die übrigen Teile von `erkundung/chatgpt-dimension-drei-gesamtbericht.md` außerhalb von II.1, II.2 und III.4.
- Die positiven Urteile dieses Berichts sind eine Gegenlesung außerhalb der Stufen und kein formaler Status im Sinne von `PROTOKOLL.md`.

---

## Anhang A: Prüfprogramm (Arithmetik §6, Charakteristik-Probe und unabhängige Proben)

Ausführung ohne Fremdbibliotheken mit `python3` (Laufzeit unter 5 Sekunden).

```python
#!/usr/bin/env python3
"""Independent verification script for erkundung/antigravity-gegenlesung-333.md.

Pure Python 3 (no external dependencies). Verifies:
1. Section 6 arithmetic and Section 7.1 profile table (m = 1..50).
2. Spanning of sl_3 by both 4-point frames in char 2, 3, 5.
3. Probe 1: Real Brent-verified <3,3,3> decomposition (r=91) with t0=0, dim Q'=1=floor(3/3).
4. Probe 2: Real Brent-verified <3,3,1> decomposition (r=21) with moving S (dim S=1, dim S0=0).
5. Probe 3: Artificial single-slice models with C_1 != 0 (and C_2 != 0) and sharp Bilanz.
"""
import random
from math import comb, ceil

P = 10007


def rref(M, p=P):
    A = [[x % p for x in row] for row in M]
    m = len(A)
    n = len(A[0]) if m else 0
    r = 0
    piv = []
    for c in range(n):
        pidx = next((i for i in range(r, m) if A[i][c]), None)
        if pidx is None:
            continue
        A[r], A[pidx] = A[pidx], A[r]
        inv = pow(A[r][c], p - 2, p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(m):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [(A[i][j] - f * A[r][j]) % p for j in range(n)]
        piv.append(c)
        r += 1
        if r == m:
            break
    return A, piv


def rank(M, p=P):
    return len(rref(M, p)[1]) if M and M[0] else 0


def nullspace(M, p=P):
    if not M:
        return []
    n = len(M[0])
    R, piv = rref(M, p)
    piv_set = set(piv)
    free = [j for j in range(n) if j not in piv_set]
    basis = []
    for f in free:
        v = [0] * n
        v[f] = 1
        for idx, pc in enumerate(piv):
            v[pc] = (-R[idx][f]) % p
        basis.append(v)
    return basis


def transpose(M):
    return [[M[i][j] for i in range(len(M))] for j in range(len(M[0]))] if M else []


def colspace_cap(B1, B2, p=P):
    if not B1 or not B2:
        return []
    N = len(B1[0])
    M = transpose(B1 + [[(-x) % p for x in v] for v in B2])
    ns = nullspace(M, p)
    k1 = len(B1)
    out = [[sum(sol[i] * B1[i][j] for i in range(k1)) % p for j in range(N)] for sol in ns]
    if not out:
        return []
    R, piv = rref(out, p)
    return R[:len(piv)]


def mat_inv(A, p=P):
    n = len(A)
    aug = [A[i][:] + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    R, piv = rref(aug, p)
    return [row[n:] for row in R] if len(piv) == n else None


def brent_ok(n, k, m, U, V, W, p=P):
    r = len(U)
    for a in range(n):
        for b in range(k):
            for c in range(k):
                for d in range(m):
                    for e in range(n):
                        for f in range(m):
                            val = sum(U[t][a][b] * V[t][c][d] * W[t][e][f] for t in range(r)) % p
                            want = 1 if (a == e and b == c and d == f) else 0
                            if val != want:
                                return False
    return True


def check_section6():
    for g in (0, 1, 2):
        surv = []
        for m in range(1, 51):
            for e in ([0, 1] if g == 0 else [1]):
                h_max = (m + e + g) // 2
                s_min = 2 * m - h_max
                if g == 0:
                    if s_min <= 0:
                        surv.append((m, e))
                elif s_min == 0 or comb((s_min - 1) // g + 3, 2) <= 2 * m:
                    surv.append((m, e))
        print(f"Section 6.1 g={g}: surviving (m,e) in 1..50 = {surv}")
        if g in (0, 1):
            assert surv == []
        else:
            assert surv == [(1, 1), (2, 1), (3, 1), (5, 1)]
    for g in (3, 4):
        surv = [m for m in range(1, 51) if 2 * m + 2 - 8 * (4 - g) - (m // 3) <= (m + 1 + g) // 2]
        print(f"Section 6.2 g={g}: surviving m in 1..50 = {surv}")
        assert surv == ([1, 2, 3, 4, 5, 6] if g == 3 else [])


def check_sl3_char_p():
    for q in (2, 3, 5):
        for label, pts in [("std", [[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]]),
                           ("1-chart", [[1, 0, 0], [1, 1, 0], [1, 0, 1], [1, 1, 1]])]:
            tensors = [[(pv[i] * tau[j]) % q for i in range(3) for j in range(3)]
                       for pv in pts for tau in nullspace([pv], q)]
            assert rank(tensors, q) == 8, (q, label)
    print("Char 2, 3, 5 sl_3 spanning (std & 1-chart): OK")


def analyse_decomp(name, n, k, m, U, V, W, p=P, seed=1):
    assert (n, k) == (3, 3) and brent_ok(n, k, m, U, V, W, p)
    rng = random.Random(seed)
    r = len(U)

    def rows_at(pvec):
        taus = nullspace([pvec], p)
        lp = [[sum(U[t][i][j] * pvec[j] for j in range(3)) % p for i in range(3)] for t in range(r)]
        parts = []
        for tau in taus:
            bt = [[sum(tau[j] * V[t][j][c] for j in range(3)) % p for c in range(m)] for t in range(r)]
            parts.append([[(lp[t][i] * bt[t][c]) % p for i in range(3) for c in range(m)] for t in range(r)])
        return parts

    def s_space(pvec):
        parts = rows_at(pvec)
        Mmat = [parts[0][t] + parts[1][t] for t in range(r)]
        rkM = rank(Mmat, p)
        ker = nullspace(Mmat, p)
        proj = [v[:3 * m] for v in ker] + [v[3 * m:] for v in ker]
        S_bas = nullspace(proj, p) if proj else [[1 if i == j else 0 for j in range(3 * m)] for i in range(3 * m)]
        return S_bas, rkM

    pvec = [1, rng.randrange(2, p), rng.randrange(2, p)]
    S0, rkM = s_space(pvec)
    sigR = len(S0)
    l = rkM - 2 * m
    for _ in range(5):
        Sp, rk_p = s_space([1, rng.randrange(2, p), rng.randrange(2, p)])
        assert len(Sp) == sigR and rk_p == rkM
        S0 = colspace_cap(S0, Sp, p)
    d0 = len(S0)
    t0 = 2 * m + l - 2 * d0
    Qproj = nullspace(S0, p) if S0 else [[1 if i == j else 0 for j in range(3 * m)] for i in range(3 * m)]
    dimQ = len(Qproj)
    all_q, rk_sp = [], []
    for pv in [[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]]:
        parts = rows_at(pv)
        mp = []
        for t_idx in range(r):
            v0 = [sum(Qproj[q][j] * parts[0][t_idx][j] for j in range(3 * m)) % p for q in range(dimQ)]
            v1 = [sum(Qproj[q][j] * parts[1][t_idx][j] for j in range(3 * m)) % p for q in range(dimQ)]
            mp.append(v0 + v1)
            all_q.extend([v0, v1])
        rk_sp.append(rank(mp, p))
    dimQ0 = rank(all_q, p) if dimQ else 0
    dimQp = dimQ - dimQ0
    print(f"{name}: r={r}, l={l}, sigR={sigR}, d0={d0}, c={sigR-d0}, t0={t0}, rk_sp={rk_sp}, dimQ0={dimQ0}, dimQ'={dimQp}")
    assert all(x <= t0 for x in rk_sp) and dimQ0 <= 8 * t0 and dimQp <= m // 3


def run_probes():
    rng = random.Random(42)
    # Probe 1: Q'-sharp <3,3,3>
    mats, vecs = [], []
    for _ in range(90):
        g = [[rng.randrange(P) for _ in range(3)] for _ in range(3)]
        gi = mat_inv(g, P)
        if gi is not None:
            mats.append((g, gi))
            gf = [g[i][j] for i in range(3) for j in range(3)]
            gif = [gi[i][j] for i in range(3) for j in range(3)]
            vecs.append([(gf[a] * gif[b]) % P for a in range(9) for b in range(9)])
    for _ in range(60):
        a_col = [rng.randrange(P) for _ in range(3)]
        b_row = [rng.randrange(P) for _ in range(3)]
        c_col = [rng.randrange(P) for _ in range(3)]
        ns_d = nullspace([a_col], P)
        if not ns_d:
            continue
        c1, c2 = rng.randrange(1, P), (rng.randrange(1, P) if len(ns_d) > 1 else 0)
        d_row = [(ns_d[0][i] * c1 + (ns_d[1][i] * c2 if len(ns_d) > 1 else 0)) % P for i in range(3)]
        Um = [[(a_col[i] * b_row[j]) % P for j in range(3)] for i in range(3)]
        Vm = [[(c_col[i] * d_row[j]) % P for j in range(3)] for i in range(3)]
        mats.append((Um, Vm))
        uf = [Um[i][j] for i in range(3) for j in range(3)]
        vf = [Vm[i][j] for i in range(3) for j in range(3)]
        vecs.append([(uf[a] * vf[b]) % P for a in range(9) for b in range(9)])
    _, piv = rref(transpose(vecs), P)
    Vbas = [vecs[idx] for idx in piv]
    coeffs = [[0, 0, 0] for _ in range(len(piv))]
    for k_idx in range(3):
        T = [0] * 81
        for j in range(3):
            T[(3 * k_idx + j) * 9 + (3 * j + k_idx)] = 1
        sol = nullspace(transpose(Vbas + [[(-x) % P for x in T]]), P)[0]
        inv_l = pow(sol[-1], P - 2, P)
        for idx in range(len(piv)):
            coeffs[idx][k_idx] = (sol[idx] * inv_l) % P
    U1, V1, W1 = [], [], []
    for i in range(3):
        for c in range(3):
            if i == c:
                continue
            for j in range(3):
                a, b, cc = [[0] * 3 for _ in range(3)], [[0] * 3 for _ in range(3)], [[0] * 3 for _ in range(3)]
                a[i][j] = b[j][c] = cc[i][c] = 1
                U1.append(a); V1.append(b); W1.append(cc)
    for idx in range(len(piv)):
        if any(coeffs[idx]):
            um, vm = mats[piv[idx]]
            U1.append(um); V1.append(vm)
            W1.append([[coeffs[idx][i] if i == j else 0 for j in range(3)] for i in range(3)])
    analyse_decomp("Probe 1 (Q'-sharp <3,3,3>)", 3, 3, 3, U1, V1, W1)

    # Probe 2: Moving S in <3,3,1>
    mats2, vecs2 = [], []
    for _ in range(60):
        vc = [rng.randrange(P) for _ in range(3)]
        ur = [rng.randrange(P) for _ in range(3)]
        cs = rng.randrange(P)
        Um = [[(vc[i] * ur[j] + (cs if i == j else 0)) % P for j in range(3)] for i in range(3)]
        Vm = [[vc[i]] for i in range(3)]
        mats2.append((Um, Vm))
        uf = [Um[i][j] for i in range(3) for j in range(3)]
        vecs2.append([(uf[a] * vc[b]) % P for a in range(9) for b in range(3)])
    _, piv2 = rref(transpose(vecs2), P)
    Vbas2 = [vecs2[idx] for idx in piv2]
    coeffs2 = [[0, 0, 0] for _ in range(len(piv2))]
    for i in range(3):
        T = [0] * 27
        for j in range(3):
            T[(3 * i + j) * 3 + j] = 1
        sol = nullspace(transpose(Vbas2 + [[(-x) % P for x in T]]), P)[0]
        inv_l = pow(sol[-1], P - 2, P)
        for idx in range(len(piv2)):
            coeffs2[idx][i] = (sol[idx] * inv_l) % P
    U2, V2, W2 = [], [], []
    for idx in range(len(piv2)):
        if any(coeffs2[idx]):
            um, vm = mats2[piv2[idx]]
            U2.append(um); V2.append(vm)
            W2.append([[coeffs2[idx][i]] for i in range(3)])
    analyse_decomp("Probe 2 (Moving S <3,3,1>)", 3, 3, 1, U2, V2, W2)


def run_chain_probe():
    # Probe 3: 2D-Hankel single-slice model (m=6, r=38, e=2) with C_1 != 0 and sharp Bilanz
    m, D, e = 6, 2, 2
    r = 6 * m + e
    rng = random.Random(555)
    base_pts = [(rng.randrange(P), rng.randrange(P)) for _ in range(15)]
    coords = []
    for idx, pt in enumerate(base_pts):
        coords.extend([(pt, (1, 0)), (pt, (0, 1))])
        if idx < 8:
            coords.append((pt, (1, 1)))
    qvecs = [[1] * r, [c[0][0] for c in coords], [c[0][1] for c in coords]]
    monos = [(a, b) for a in range(D + 1) for b in range(D + 1 - a)]
    J_vecs = [[(c[1][i] * pow(c[0][0], a, P) * pow(c[0][1], b, P)) % P for c in coords]
              for i in range(2) for (a, b) in monos]
    Mmat = [[(qvecs[cq][t] * coords[t][1][i] * pow(coords[t][0][0], a, P) * pow(coords[t][0][1], b, P)) % P
             for i in range(2) for cq in range(3) for (a, b) in monos] for t in range(r)]
    rkM = rank(Mmat, P)
    l = rkM - 2 * m
    kerM = nullspace(Mmat, P)
    sigR = 3 * m - rank([v[:3 * m] for v in kerM] + [v[3 * m:] for v in kerM], P)
    P_vecs = [[(qvecs[cq][t] * jv[t]) % P for t in range(r)] for cq in range(3) for jv in J_vecs]
    K_vecs = rref(P_vecs, P)[0][:rkM]
    AK_vecs = [[(qvecs[cq][t] * kv[t]) % P for t in range(r)] for cq in range(3) for kv in K_vecs]
    d = r - rank(AK_vecs, P)
    L_bas = nullspace(AK_vecs, P)
    j_val = rank([[(qvecs[cq][t] * lv[t]) % P for t in range(r)] for cq in range(3) for lv in L_bas], P)
    cur = rref(J_vecs, P)[0][:2 * m]
    cd = [len(cur)]
    while cur:
        kk = len(cur)
        Msys = []
        for t in range(r):
            Msys.append([(qvecs[1][t] * cur[a][t]) % P for a in range(kk)] + [(-cur[a][t]) % P for a in range(kk)] + [0] * kk)
            Msys.append([(qvecs[2][t] * cur[a][t]) % P for a in range(kk)] + [0] * kk + [(-cur[a][t]) % P for a in range(kk)])
        sols = nullspace(Msys, P)
        nxt_raw = [[sum(sol[a] * cur[a][t] for a in range(kk)) % P for t in range(r)] for sol in sols]
        if not nxt_raw:
            cd.append(0)
            break
        Rn, pivn = rref(nxt_raw, P)
        cur = Rn[:len(pivn)]
        cd.append(len(cur))
    h = 2 * m - cd[1]
    g = 2 * h - l
    eps1, eps2, t1 = d - (m - 2 * e + h), j_val - d, 2 * m + l - 2 * j_val
    as_vecs = [[(pow(c[0][0], a, P) * pow(c[0][1], b, P) * c[1][0]) % P for c in coords]
               for a in range(4) for b in range(4 - a)]
    rk_as = rank(as_vecs, P)
    print(f"Probe 3 (2D-Hankel m=6,r=38,e=2): l={l}, h={h}, g={g}, sigR={sigR}, d={d}, j={j_val}, "
          f"eps1={eps1}, eps2={eps2}, t1={t1}, chain={cd}, AS_rk={rk_as}/10")
    assert cd == [12, 6, 2, 0] and g + 2 * eps1 + 2 * eps2 + t1 == 4 * e and rk_as == 10


if __name__ == "__main__":
    check_section6()
    check_sl3_char_p()
    run_probes()
    run_chain_probe()
```
