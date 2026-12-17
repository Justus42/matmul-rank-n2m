Außerhalb der Stufen, ungeprüft, kein Status.

| Punkt | Gegenstand in M | Urteil |
|---|---|---|
| 1 | Konstanz des Ausgabedualraums bei $\Delta = 0$ (M §1) | **trägt** |
| 2 | Rangbudget je Schnitt $\le B_*$ auch an speziellen Punkten (M §2) | **trägt** (relativ zu Punkt 1 sowie S1 §§3 und 4.3) |
| 3 | Gemeinsame rechte Richtung, Zusammenführen und Erzeugung: `(MS4)`, $3m - \dim_K D_E \le 3 B_*$ (M §2) | **trägt** (relativ zu Punkt 2) |

# Gegenlesung Mehrschnitt (MS4) in `chatgpt-l2-restprofile.md` (Leser 2)

**übernommen (Auftrag und Lesestand).** Leser 2: Antigravity (Gemini 4 Neon). Lesestand: `main` bei Commit `1fb66c74eeac0583500e8ec42e7a6098e8e4cdf1` (`1fb66c7`, Merge von PR #1496). Auftrag: `erkundung/format-npm/auftrag-gegenlesung-l4-ms4.md`, Abschnitt „Leser 2: Antigravity (Gemini 4 Neon, Reasoning high)“. Gelesene Repo-Dateien: `CLAUDE.md`, `erkundung/format-npm/auftrag-gegenlesung-l4-ms4.md`, `erkundung/format-npm/chatgpt-l2-restprofile.md` (im Folgenden **M**, vollständig) sowie auf Verweis von M ausschließlich `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (**S1**, §§3 und 4.3) und `erkundung/format-npm/antigravity-stapleton-potential.md` (§2.1, insbesondere `(KD)`). Keine anderen Gegenlesungen, keine gesperrten Dateien (`STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`), keine Fremdmodelle, keine Subagenten.

---

## Punkt 1: Konstanz des Ausgabedualraums bei $\Delta = 0$ (M §1)

**Urteil: trägt.**

**übernommen (S1 §§3 und 4.3, Antigravity §2.1).** Ausgangspunkt ist eine Zerlegung der Länge $r$ für $\langle 4, 4, m \rangle$ über einem beliebigen Körper $K$ ohne Nullprodukte ($\alpha_t \ne 0, \beta_t \ne 0, O_t \ne 0$ für alle $t \in \{1, \dots, r\}$), mit $X_K = K^4$, $Y_K = K^m$, $V_K = K^4$, $F = K(z_1, z_2, z_3)$ und $P_0 = (1, z_1, z_2, z_3)$. Die unnormierte Ausgabeabbildung $W_0: K^r \to X_K \otimes_K Y_K$, $W_0(c) = \sum_{t=1}^r c_t O_t$, ist surjektiv, und $\mathcal{K}_0 := \ker W_0 \subseteq K^r$. Unter der Standardpaarung $\langle a, b \rangle = \sum_t a_t b_t$ identifiziert die duale Abbildung $W_0^*: (X_K \otimes_K Y_K)^* \xrightarrow{\sim} \mathcal{K}_0^\perp \subseteq K^r$ den konstanten Ausgabedualraum mit $\mathcal{K}_0^\perp$. Da für jedes $t$ die Form $x \mapsto \alpha_t(x P_0)$ über $F$ nicht identisch verschwindet (als Dehomogenisierung der nichtnulligen Linearform $P \mapsto \alpha_t(x P)$ für ein geeignetes $x \in X_K$) und $F$ unendlich ist, existiert $x_0 \in X_F$ mit $u_0 := A_{x_0} \in (F^\times)^r$. Mit $q_x := \operatorname{diag}(u_0)^{-1} A_x$, $\mathcal{A} := \{q_x : x \in X_F\}$, $\widehat{W} := (W_0 \otimes_K F)\operatorname{diag}(u_0)$ und $\mathcal{K} := \ker \widehat{W}$ gilt $1 = q_{x_0} \in \mathcal{A}$, $D^\vee = (\mathcal{A}\mathcal{K})^\perp$, $G = \mathcal{A} D^\vee$, $j = \dim_F G$, $\Delta = \dim_F G - \dim_F D^\vee$ sowie $S'_F = (\widehat{W}^*)^{-1} G$.

**hergeleitet (Renormalisierung und exakte Kürzung von $\operatorname{diag}(u_0)$).** Da Skalarerweiterung exakt ist, gilt $\ker(W_0 \otimes_K F) = \mathcal{K}_0 \otimes_K F$, also
\[
\mathcal{K} = \ker\big((W_0 \otimes_K F)\operatorname{diag}(u_0)\big) = \operatorname{diag}(u_0)^{-1}(\mathcal{K}_0 \otimes_K F).
\]
Weil komponentenweise Multiplikation kommutativ und assoziativ ist, folgt $\mathcal{A}\mathcal{K} = \operatorname{diag}(u_0)^{-1}(\mathcal{A}(\mathcal{K}_0 \otimes_K F))$. Für jede invertierbare Diagonalmatrix $\Lambda = \operatorname{diag}(u_0)$ und jeden Unterraum $U \subseteq F^r$ gilt unter der symmetrischen Standardpaarung $(\Lambda^{-1} U)^\perp = \Lambda(U^\perp)$. Mit $D_0 := (\mathcal{A}(\mathcal{K}_0 \otimes_K F))^\perp$ ergibt das exakt
\[
D^\vee = \operatorname{diag}(u_0)\, D_0.
\]
Andererseits gilt für alle $\phi \in (X_F \otimes_F Y_F)^*$ und $c \in F^r$:
\[
\langle \widehat{W}^*(\phi), c \rangle = \phi\big((W_0 \otimes_K F)(\operatorname{diag}(u_0) c)\big) = \langle \operatorname{diag}(u_0)(W_0^* \otimes_K F)(\phi), c \rangle,
\]
also $\widehat{W}^* = \operatorname{diag}(u_0)(W_0^* \otimes_K F)$. Wegen $1 \in \mathcal{A}$ ist $D_0 \subseteq (\mathcal{K}_0 \otimes_K F)^\perp = \operatorname{im}(W_0^* \otimes_K F)$. Bei $\Delta = 0$ erzwingen $D^\vee \subseteq \mathcal{A} D^\vee = G$ und $\dim_F G = \dim_F D^\vee$ sofort $G = D^\vee$ und $\mathcal{A} D^\vee = D^\vee$. Da $\operatorname{diag}(q_x)$ mit $\operatorname{diag}(u_0)$ kommutiert und $\operatorname{diag}(u_0)$ invertierbar ist, folgt $\mathcal{A} D_0 = D_0$ sowie
\[
S'_F = (\widehat{W}^*)^{-1}(D^\vee) = (W_0^* \otimes_K F)^{-1}\!\big(\operatorname{diag}(u_0)^{-1} \operatorname{diag}(u_0) D_0\big) = (W_0^* \otimes_K F)^{-1}(D_0).
\]
Der Faktor $\operatorname{diag}(u_0)$ kürzt sich exakt heraus.

**hergeleitet (Klassenzerlegung, Interpolation und Abstieg nach $K$).** Definiere auf der endlichen Indexmenge $\{1, \dots, r\}$ die Äquivalenzrelation $s \sim t :\Leftrightarrow \forall x \in X_F,\, (q_x)_s = (q_x)_t$ mit Klassen $I_1, \dots, I_M$. Als Teilmengen von $\{1, \dots, r\}$ definieren die $I_\nu$ die $K$-Unterräume $K^{I_\nu} \subseteq K^r$ mit $K^{I_\nu} \otimes_K F = F^{I_\nu}$. Für je zwei verschiedene Klassen $I_\mu \ne I_\nu$ ist $H_{\mu,\nu} := \{x \in X_F : (q_x)|_{I_\mu} = (q_x)|_{I_\nu}\}$ eine echte Hyperebene in $X_F$. Da $F = K(z_1, z_2, z_3)$ unabhängig von $|K|$ unendlich ist, existiert $x^* \in X_F \setminus \bigcup_{\mu < \nu} H_{\mu,\nu}$. Der Diagonaloperator $T := \operatorname{diag}(q_{x^*})$ lässt $D_0$ invariant und nimmt auf den Blöcken $I_\nu$ paarweise verschiedene Skalare $\lambda_\nu \in F$ an. Mittels Lagrange-Interpolation $L_\nu(t) = \prod_{\mu \ne \nu} \frac{t - \lambda_\mu}{\lambda_\nu - \lambda_\mu} \in F[t]$ (gültig in jeder Charakteristik, da nur durch $\lambda_\nu - \lambda_\mu \ne 0$ geteilt wird; bei $M = 1$ trivial $L_1 = 1$) ist jede Koordinatenprojektion $\pi_\nu = L_\nu(T)$ ein Polynom in $T$, bildet also $D_0$ nach $D_0$ ab. Daraus folgt $D_0 = \bigoplus_{\nu=1}^M (D_0 \cap F^{I_\nu})$.

**hergeleitet (Identifizierung der Blockteile und Dimension).** Für jede Klasse $I_\nu$ gilt
\[
D_0 \cap F^{I_\nu} = (\mathcal{K}_0 \otimes_K F)^\perp \cap F^{I_\nu}.
\]
Die Inklusion „$\subseteq$“ folgt aus $1 \in \mathcal{A}$ (also $D_0 \subseteq (\mathcal{K}_0 \otimes_K F)^\perp$). Für „$\supseteq$“ sei $w \in (\mathcal{K}_0 \otimes_K F)^\perp \cap F^{I_\nu}$. Für jedes $q_x \in \mathcal{A}$ ist $(q_x)_t = c_{x,\nu} \in F$ für alle $t \in I_\nu$ konstant, sodass für jedes $k \in \mathcal{K}_0 \otimes_K F$ gilt:
\[
\langle w, q_x \odot k \rangle = \sum_{t \in I_\nu} w_t (q_x)_t k_t = c_{x,\nu} \langle w, k \rangle = 0.
\]
Also liegt $w$ in $D_0$. Nun ist $(\mathcal{K}_0 \otimes_K F)^\perp \cap F^{I_\nu}$ der Lösungsraum über $F$ eines homogenen linearen Gleichungssystems mit Koeffizienten in $K$ (Verschwinden außerhalb von $I_\nu$ sowie Orthogonalität zu einer $K$-Basis von $\mathcal{K}_0$), mithin gleich $(\mathcal{K}_0^\perp \cap K^{I_\nu}) \otimes_K F$. Da direkte Summen mit $-\otimes_K F$ vertauschen, folgt $D_0 = D_{0,K} \otimes_K F$ mit $D_{0,K} := \bigoplus_\nu (\mathcal{K}_0^\perp \cap K^{I_\nu}) \subseteq \mathcal{K}_0^\perp$. Mit $S_0 := (W_0^*)^{-1}(D_{0,K}) \subseteq (X_K \otimes_K Y_K)^*$ gilt daher
\[
S'_F = S_0 \otimes_K F \qquad\text{und}\qquad \dim_K S_0 = \dim_F S'_F = \dim_F G = j.
\]
Das gilt über jedem Körper $K$ (einschließlich $\mathbb{F}_2$ und Charakteristik $2$) und auch im Randfall $j = 0$.

*(Anmerkung ohne Lücke: Die verwendete Partition $\{I_\nu\}$ ist die elementare gemeinsame Eigenraumzerlegung zu $\mathcal{A}$ aus dem `(KD)`-Hinweis in Antigravity §2.1.1, nicht die unter Umständen feinere Stabilisatorzerlegung $\operatorname{Stab}(G)$ von `(K-DG)`. Der Schluss in M §1 ist dadurch vollständig elementar und benötigt Mirandola–Zémor nicht.)*

---

## Punkt 2: Rangbudget je Schnitt auch an speziellen Punkten (M §2)

**Urteil: trägt (relativ zu Punkt 1 sowie S1 §§3 und 4.3).**

**übernommen (S1 §§3 und 4.3).** Am generischen Punkt $P_0 = (1, z_1, z_2, z_3)$ bildet $v_j^{(0)} = e_j - z_j e_0$ ($j = 1, 2, 3$) eine Basis von $T = P_0^\perp \subset V_F$. Unter der Identifikation $U = Y_F^3 \cong Y_F \otimes_F T$, $(y_1, y_2, y_3) \leftrightarrow \sum_{j=1}^3 y_j \otimes v_j^{(0)}$, hat die Produktabbildung $M: X_F \otimes_F U \to P \subseteq F^r$, $M(x \otimes \eta) = q_x B_\eta$, das Bild $P = \mathcal{A} B$ der Dimension $\dim_F P = 3m + l$. Ihr Zeilenraum $\mathscr{R} = \operatorname{row} M = (\ker M)^\perp \subseteq (X_F \otimes_F U)^* \cong (X_F \otimes_F Y_F)^* \otimes_F T^*$ hat daher Dimension $\dim_F \mathscr{R} = 3m + l$. Die Dualinklusion S1 (5) besagt genau $S'_F \otimes_F T^* \subseteq \mathscr{R}$ (Dimension $3j$), sodass
\[
\dim_F\!\big(\mathscr{R} / (S'_F \otimes_F T^*)\big) = 3m + l - 3j = B_*.
\]

**hergeleitet (Rohe Zeilen und konstanter Quotient $Q_E$).** Die $i$-te normierte Zeile von $M$ ist $u_{0,i}^{-1} \cdot \big(L_i(P_0) \otimes (B_i|_T)\big)$, wobei $L_i(p)(x) = \alpha_i(xp)$ und $B_i(v)(y) = \beta_i(v y^{\mathsf T})$. Da $u_{0,i} \in F^\times$ für alle $i = 1, \dots, r$ von Null verschieden ist, erzeugen die rohen Zeilen $\{L_i(P_0) \otimes (B_i|_T)\}_{i=1}^r$ denselben $F$-Unterraum $\mathscr{R}$. Für einen festen $3$-dimensionalen $K$-Unterraum $E \subset X_K$ sind nach Punkt 1 der Raum $D_E = S_0|_{E \otimes_K Y_K} \subseteq (E \otimes_K Y_K)^*$ und die Projektion
\[
\pi_E: (X_K \otimes_K Y_K)^* \xrightarrow{\operatorname{res}_E} (E \otimes_K Y_K)^* \twoheadrightarrow Q_E := (E \otimes_K Y_K)^*/D_E
\]
über $K$ definiert (konstant). Weil $\pi_E(S_0) = 0$ gilt, annihiliert $\pi_E \otimes \operatorname{id}_{T^*}$ den Unterraum $S'_F \otimes_F T^* = (S_0 \otimes_K F) \otimes_F T^*$. Das Bild $(\pi_E \otimes \operatorname{id}_{T^*})(\mathscr{R})$ — erzeugt von den projizierten rohen Zeilen $[A_i(P_0) \otimes (B_i|_T)]$ mit $A_i(p) = L_i(p)|_E$ — faktorisiert daher über $\mathscr{R} / (S'_F \otimes_F T^*)$ und hat Dimension höchstens $B_*$.

**hergeleitet (Polynomielle Minoren und Übergang zwischen den vier Karten).** Wähle eine feste $K$-Basis von $Q_E$ (der Dimension $q_E = 3m - \dim_K D_E$). In der Karte $s = 0$ ($P_0 = (1, z_1, z_2, z_3)$, Basis $v_j^{(0)} = e_j - z_j e_0$ von $T(P_0)$) hat die $r \times 3q_E$-Matrix $M^{(0)}(z_1, z_2, z_3)$ der Koordinaten von $\big([A_i(P_0) \otimes B_i(v_j^{(0)})]\big)_{j \in \{1,2,3\}}$ Einträge im Polynomring $K[z_1, z_2, z_3]$ (höchstens quadratisch) und Rang höchstens $B_*$ über $F = K(z_1, z_2, z_3)$.

Für jede andere Karte $s \in \{1, 2, 3\}$ betrachte den generischen Punkt $P^{(s)}$ mit $p_s = 1$ und über $K$ algebraisch unabhängigen übrigen Koordinaten $(w_j)_{j \ne s}$ über $F^{(s)} := K((w_j)_{j \ne s})$, sowie die Standardbasis $v_j^{(s)} = e_j - w_j e_s$ ($j \ne s$) von $T(P^{(s)})$ und die zugehörige polynomielle $r \times 3q_E$-Matrix $M^{(s)}((w_j)_{j \ne s})$ über derselben festen $K$-Basis von $Q_E$. Der $K$-Körperisomorphismus $\sigma_s: F \xrightarrow{\sim} F^{(s)}$ mit $\sigma_s(z_s) = w_0^{-1}$ und $\sigma_s(z_j) = w_j / w_0$ ($j \notin \{0, s\}$) erfüllt $P^{(s)} = w_0 \cdot \sigma_s(P_0)$. Wegen der Linearität von $A_i(p)$ in $p$ ist $A_i(P^{(s)}) = w_0 \cdot A_i(\sigma_s(P_0))$, und es gilt $T(P^{(s)}) = T(\sigma_s(P_0))$ mit einer invertierbaren $3 \times 3$-Basiswechselmatrix $C_s \in \operatorname{GL}_3(F^{(s)})$ zwischen $\{v_j^{(s)}\}_{j \ne s}$ und $\{\sigma_s(v_j^{(0)})\}_{j=1}^3$. Entscheidend geht hier Punkt 1 ein: Weil $\pi_E$ und die gewählte Basis von $Q_E$ über $K$ konstant sind, wirkt $\sigma_s$ trivial auf die Koeffizienten von $\pi_E$, sodass über $F^{(s)}$ die Matrixidentität
\[
M^{(s)} = w_0 \cdot \sigma_s\!\big(M^{(0)}\big) \cdot \big(I_{q_E} \otimes C_s^{-1}\big)
\]
gilt. Da $w_0 \in (F^{(s)})^\times$, $\sigma_s$ ein Körperisomorphismus und $I_{q_E} \otimes C_s^{-1}$ invertierbar ist, hat $M^{(s)}$ über $F^{(s)}$ denselben Rang $\le B_*$ wie $M^{(0)}$ über $F$. Folglich verschwinden in **jeder** der vier Karten $s \in \{0, 1, 2, 3\}$ sämtliche $(B_* + 1) \times (B_* + 1)$-Minoren von $M^{(s)}$ identisch als Elemente des Polynomrings $K[(w_j)_{j \ne s}]$.

**hergeleitet (Spezialisierung an beliebigem $p \ne 0$ und Auswertung bei $v \in p^\perp$).** Sei nun $L / K$ eine beliebige Körpererweiterung, $p \in V_L^* \setminus \{0\}$ und $v \in p^\perp \subset V_L$. Wähle ein $s \in \{0, 1, 2, 3\}$ mit $p_s \ne 0$ und setze $\tilde{p} := p_s^{-1} p$. Dann ist $\tilde{p}_s = 1$, $\tilde{p}^\perp = p^\perp$ und $A_i(p) = p_s A_i(\tilde{p})$. Spezialisierung von $M^{(s)}$ unter dem $K$-Algebrenhomomorphismus $K[(w_j)_{j \ne s}] \to L$, $w_j \mapsto \tilde{p}_j$, sendet jeden $(B_* + 1)$-Minor auf $0 \in L$ (ohne jede Größenbedingung an $K$ oder $L$ und ohne Auswertung der rationalen Normierung $u_0^{-1}$, sodass auch Punkte $p$ mit $\alpha_i(x_0 p) = 0$ keine Polstellen erzeugen). Damit gilt $\operatorname{rk}_L M^{(s)}(\tilde{p}) \le B_*$, also
\[
\dim_L \operatorname{span}_L \big\{[A_i(\tilde{p}) \otimes (B_i|_{p^\perp})] : 1 \le i \le r\big\} \le B_*.
\]
(Die Grenzfälle $B_* = 0$ oder $B_* \ge \min(r, 3q_E)$ sind offensichtlich eingeschlossen.) Die Auswertung im Faktor $(p^\perp)^*$ an $v \in p^\perp$ ist eine $L$-lineare Abbildung $(Q_E \otimes_K L) \otimes_L (p^\perp)^* \to Q_E \otimes_K L$, die $[A_i(\tilde{p}) \otimes (B_i|_{p^\perp})]$ auf $[A_i(\tilde{p}) \otimes B_i(v)] = p_s^{-1}[A_i(p) \otimes B_i(v)]$ schickt. Als lineares Bild eines Raums der Dimension $\le B_*$ folgt
\[
\dim_L \operatorname{span}_L \big\{[A_i(p) \otimes B_i(v)] : 1 \le i \le r\big\} \le B_*. \tag{Schnitt}
\]

---

## Punkt 3: Gemeinsame rechte Richtung, Zusammenführen und Erzeugung (M §2)

**Urteil: trägt (relativ zu Punkt 2).**

**hergeleitet (Kerne $\kappa_i$ und gemeinsame rechte Richtung $v$).** Für jedes Produkt $i \in \{1, \dots, r\}$ ist $A_i: V_K^* \to E^*$ eine $K$-lineare Abbildung aus einem $4$-dimensionalen Raum in einen $3$-dimensionalen Raum. Nach der Dimensionsformel ist $\dim_K \ker A_i \ge 4 - 3 = 1$, sodass für jedes $i$ ein nichtnulliger Vektor $\kappa_i \in \ker A_i \subseteq V_K^*$ existiert (insbesondere auch dann, wenn $A_i = 0$). Gehe zur rationalen Körpererweiterung $L := K(t_1, t_2, t_3, t_4)$ über und setze $v := (t_1, t_2, t_3, t_4)^{\mathsf T} \in V_L$. Weil jedes $\kappa_i \in V_K^* \setminus \{0\}$ konstante, nicht sämtlich verschwindende Koordinaten in $K$ hat, ist $\kappa_i(v) = \kappa_i v \in K[t_1, t_2, t_3, t_4] \subset L$ ein nichtnulliges lineares Polynom, also $\kappa_i(v) \ne 0$ in $L$ für alle $i = 1, \dots, r$ — ohne jede Mindestgröße von $K$. Da $v \ne 0$, hat $v^\perp := \{p \in V_L^* : pv = 0\}$ Dimension $3$ über $L$. Wähle eine $L$-Basis $p_1, p_2, p_3$ von $v^\perp$ (jedes $p_j$ ist nichtnull und erfüllt $v \in p_j^\perp$) sowie ein $p_0 \in V_L^*$ mit $p_0 v = 1$.

**hergeleitet (Produktweise Verschiebung $p'_i$ und Einbettung in drei feste Schnitte).** Für jedes feste $i \in \{1, \dots, r\}$ definiere
\[
p'_i := p_0 - \frac{1}{\kappa_i(v)}\, \kappa_i \in V_L^*.
\]
Es gilt $p'_i v = p_0 v - \kappa_i(v)^{-1}(\kappa_i v) = 1 - 1 = 0$, also $p'_i \in v^\perp$, und wegen der $L$-Linearität der Skalarerweiterung von $A_i$ sowie $A_i(\kappa_i) = 0$ gilt $A_i(p'_i) = A_i(p_0)$. Entwickle $p'_i$ in der **gemeinsamen** Basis $p_1, p_2, p_3$ von $v^\perp$:
\[
p'_i = \sum_{j=1}^3 c_{i,j}\, p_j \qquad (c_{i,j} \in L).
\]
Anwenden von $A_i$, Tensorieren von rechts mit dem **unveränderten** Vektor $B_i(v) \in Y_L^*$ (der nur von $i$ und dem festen $v$, nicht aber von $j$ abhängt) und Projektion modulo $D_E \otimes_K L$ liefern für jedes $i \in \{1, \dots, r\}$:
\[
[A_i(p_0) \otimes B_i(v)]
= \left[\left(\sum_{j=1}^3 c_{i,j} A_i(p_j)\right) \otimes B_i(v)\right]
= \sum_{j=1}^3 c_{i,j}\, [A_i(p_j) \otimes B_i(v)].
\]
Setze $W_j := \operatorname{span}_L \big\{[A_t(p_j) \otimes B_t(v)] : 1 \le t \le r\big\} \subseteq Q_E \otimes_K L$ für $j = 1, 2, 3$. Im $j$-ten Summanden liegt $[A_i(p_j) \otimes B_i(v)]$ als Erzeuger zu $t = i$ in $W_j$, also auch das skalare Vielfache $c_{i,j} [A_i(p_j) \otimes B_i(v)] \in W_j$. Damit gilt für jedes $i$:
\[
[A_i(p_0) \otimes B_i(v)] \in W_1 + W_2 + W_3,
\]
und folglich $\operatorname{span}_L \{[A_i(p_0) \otimes B_i(v)] : 1 \le i \le r\} \subseteq W_1 + W_2 + W_3$. Entscheidend ist, dass `(Schnitt)` aus Punkt 2 **ausschließlich** auf die drei festen Paare $(p_1, v), (p_2, v), (p_3, v)$ angewandt wird — nirgends auf die produktabhängigen Punkte $p'_i$. Die $i$-Abhängigkeit der Koeffizienten $c_{i,j}$ ist unschädlich, weil für jedes $i$ derselbe Zeilenindex $t = i$ in den drei festen Unterräumen $W_1, W_2, W_3$ angesprochen wird. Somit gilt
\[
\dim_L (W_1 + W_2 + W_3) \le \sum_{j=1}^3 \dim_L W_j \le 3 B_*.
\]

**hergeleitet (Erzeugung durch den Spur-1-Schnitt und Abschluss von `(MS4)`).** Die über $L$ erweiterte Brent-Identität $AB = \sum_{i=1}^r \alpha_i(A)\beta_i(B) O_i$ liefert nach Einsetzen von $A = x p_0$ ($x \in X_L$) und $B = v y^{\mathsf T}$ ($y \in Y_L$) wegen $p_0 v = 1$:
\[
x \otimes y = x y^{\mathsf T} = (x p_0)(v y^{\mathsf T}) = \sum_{i=1}^r L_i(p_0)(x)\, B_i(v)(y)\, O_i.
\]
Sei $\psi \in (E_L \otimes_L Y_L)^*$ beliebig. Da $E_L \otimes_L Y_L$ ein Unterraum von $X_L \otimes_L Y_L$ über dem Körper $L$ ist, lässt sich $\psi$ zu einem Funktional $\tilde{\psi} \in (X_L \otimes_L Y_L)^*$ fortsetzen. Anwenden von $\tilde{\psi}$ auf die obige Identität für $x \in E_L$ und $y \in Y_L$ ergibt
\[
\psi(x \otimes y) = \tilde{\psi}(x \otimes y) = \sum_{i=1}^r \tilde{\psi}(O_i)\, A_i(p_0)(x)\, B_i(v)(y).
\]
Weil elementare Tensoren $x \otimes y$ den Raum $E_L \otimes_L Y_L$ aufspannen und in endlicher Dimension $E_L^* \otimes_L Y_L^* \cong (E_L \otimes_L Y_L)^*$ kanonisch gilt, folgt $\psi = \sum_{i=1}^r \tilde{\psi}(O_i)\, (A_i(p_0) \otimes B_i(v))$. Die Zeilen $A_i(p_0) \otimes B_i(v)$ erzeugen also ganz $(E_L \otimes_L Y_L)^*$, und ihre Restklassen modulo $D_E \otimes_K L$ erzeugen ganz $Q_E \otimes_K L$. Da Skalarerweiterung Dimensionen erhält, schließt sich die Kette zu
\[
3m - \dim_K D_E = \dim_K Q_E = \dim_L(Q_E \otimes_K L) = \dim_L \operatorname{span}_L \{[A_i(p_0) \otimes B_i(v)]\} \le \dim_L(W_1 + W_2 + W_3) \le 3 B_*.
\]
Damit trägt die Herleitung von `(MS4)` in M §2 vollständig.

---

## Stichprobenartige Kontrollrechnungen (Plausibilitätsprobe)

**hergeleitet.** Begleitend zur symbolischen Prüfung wurden sämtliche Teilschritte an drei konkreten Zerlegungen für $\langle 4, 4, 4 \rangle$ mit $\Delta = 0$ numerisch stichprobengeprüft (Standardzerlegung $r = 64$, Strassen $\otimes$ Standard $r = 56$, Strassen $\otimes$ Strassen $r = 49$; über $\mathbb{F}_{1000003}$ sowie für Strassen² über $\mathbb{F}_2$ mit Erweiterung $L = \mathbb{F}_{2^8}$ in Charakteristik $2$). In allen Proben bestätigten sich die Konstanz von $S_0$ nach der Blockformel aus Punkt 1, die Schnittschranke $\le B_*$ am speziellen Punkt $p = (0, 1, 0, 0)$ in Karte $s = 1$ (mit $p_0 = 0$) bei $v = (1, 0, 2, 3) \in p^\perp$, der volle Rang $3m = 12$ des Spur-1-Schnitts sowie die Inklusion der Spur-1-Zeilen in $W_1 + W_2 + W_3$.
