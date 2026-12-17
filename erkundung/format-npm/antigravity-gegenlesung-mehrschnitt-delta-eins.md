Außerhalb der Stufen, ungeprüft, kein Status.

| Punkt | Gegenstand in M2 (`chatgpt-mehrschnitt-delta-eins.md`) | Urteil |
|---|---|---|
| 1 | Konstanter Annullator $E_\nu$ außergewöhnlicher Blöcke (M2 §1) | **trägt** |
| 2 | `(MM)`: zwei generische Schnitte, Quotient nach ihrer Wahl, Erzeugung (M2 §2) | **trägt** (relativ zu S1 §§3 und 4.3) |
| 3 | Blockpreis `(M)` (M2 §2) | **trägt** (relativ zu M2 §1 und Antigravity §2.1.1 `(BLOCK)`) |

# Gegenlesung Mehrschnitt bei $\Delta \ge 1$ in `chatgpt-mehrschnitt-delta-eins.md` §§1–2 (Leser 2)

**übernommen (Auftrag und Lesestand).** Leser 2: Antigravity (Gemini 4 Neon). Lesestand: `main` bei Commit `8cfc4c866603b3c53e21180e441f55e80c3466e6` (`8cfc4c8`, Merge von PR #1503). Auftrag: `erkundung/format-npm/auftrag-gegenlesung-mehrschnitt-delta-eins.md`, Abschnitt „Leser 2: Antigravity (Gemini 4 Neon, Reasoning high)“. Gelesene Repo-Dateien: `CLAUDE.md`, `erkundung/format-npm/auftrag-gegenlesung-mehrschnitt-delta-eins.md`, `erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md` (**M2**, §§1–2) sowie nach Bedarf als Verweis aus M2 `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (**S1**, §§3 und 4.3), `erkundung/format-npm/antigravity-stapleton-potential.md` (§2.1.1, `(BLOCK)`) und `erkundung/format-npm/chatgpt-l2-restprofile.md` (§2, `(MS4)`). Keine Antwort von Leser 1 gelesen, keine gesperrten Dateien (`STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`), keine Fremdmodelle, keine Subagenten.

---

## Punkt 1: Konstanter Annullator $E_\nu$ (M2 §1)

**Urteil: trägt.**

**übernommen (S1 §§3 und 4.3, Antigravity §2.1.1 `(BLOCK)`).** Über einem beliebigen Körper $K$ sei eine Zerlegung der Länge $r$ für $\langle n, 3, m \rangle$ ohne Nullprodukte gegeben, mit $X_K = K^n$, $Y_K = K^m$, $V_K = K^3$, $F = K(z_1, z_2)$, generischer innerer Zeile $p = (1, z_1, z_2)$, unnormierter surjektiver Ausgabeabbildung $W_0: K^r \to X_K \otimes_K Y_K$, $W_0(c) = \sum_{i=1}^r c_i O_i$, und normierter Abbildung $\widehat{W} = (W_0 \otimes_K F)\operatorname{diag}(u_0)$ mit $u_0 \in (F^\times)^r$. Die Stabilisatorzerlegung von $G = \mathcal{A} D^\vee$ liefert disjunkte nichtleere Blöcke $I_\nu \subseteq \{1, \dots, r\}$ mit $G = \bigoplus_\nu G_\nu$, $G_\nu = G \cap F^{I_\nu}$, $b_\nu = \dim_F G_\nu \ge 1$ und $d_\nu = \dim_F(\mathcal{A}|_{I_\nu}) \ge 1$.

**hergeleitet (Einschluss $S'_\nu \subseteq H_\nu \otimes_K F$ und Charakterisierung von $H_\nu$).** Zu jedem Block $I_\nu$ ist $K^{I_\nu} \subseteq K^r$ als Koordinatenraum über der endlichen Indexmenge über $K$ definiert, sodass
\[
H_\nu := (W_0^*)^{-1}\!\bigl((\ker W_0)^\perp \cap K^{I_\nu}\bigr) \subseteq (X_K \otimes_K Y_K)^*
\]
ein $K$-Unterraum ist. Unter der Standardpaarung hat $W_0^*(\phi)$ die Koordinaten $(\phi(O_1), \dots, \phi(O_r))$, und $\operatorname{im}(W_0^*) = (\ker W_0)^\perp$. Daher liegt $\phi \in (X_K \otimes_K Y_K)^*$ genau dann in $H_\nu$, wenn $\phi(O_i) = 0$ für alle $i \notin I_\nu$ gilt (und entsprechend $\phi \in H_\nu \otimes_K F \iff \forall i \notin I_\nu,\, \phi(O_i) = 0$). Für jedes $\phi \in S'_\nu := (\widehat{W}^*)^{-1}(G_\nu)$ gilt $\widehat{W}^*(\phi) = \operatorname{diag}(u_0)(W_0^* \otimes_K F)(\phi) \in G_\nu \subseteq F^{I_\nu}$. Da $\operatorname{diag}(u_0)$ invertierbar und diagonal ist, folgt $(W_0^* \otimes_K F)(\phi) \in (\ker W_0 \otimes_K F)^\perp \cap F^{I_\nu} = \bigl((\ker W_0)^\perp \cap K^{I_\nu}\bigr) \otimes_K F$, mithin $S'_\nu \subseteq H_\nu \otimes_K F$.

**hergeleitet (Definition, Konstanz und Dimension von $E_\nu$).** Definiere über $K$:
\[
E_\nu := \bigcap_{\phi \in H_\nu,\, y \in Y_K} \ker\!\bigl(x \mapsto \phi(x \otimes y)\bigr)
= \{x \in X_K : \forall \phi \in H_\nu,\, \forall y \in Y_K,\, \phi(x \otimes y) = 0\} \subseteq X_K.
\]
Nach Konstruktion verschwindet jede Form aus $H_\nu$ identisch auf $E_\nu \otimes_K Y_K$. Wählt man $K$-Basen $\{\phi_a\}$ von $H_\nu$ und $\{y_b\}$ von $Y_K$, so ist $E_\nu$ der Lösungsraum des homogenen $K$-linearen Gleichungssystems $\{\phi_a(x \otimes y_b) = 0\}_{a,b}$ in $X_K$. Dessen Lösungsraum über $F$ ist exakt die Skalarerweiterung $E_\nu \otimes_K F$, und aus $F$-Bilinearität folgt
\[
E_\nu \otimes_K F = \{x \in X_F : \forall \phi \in H_\nu \otimes_K F,\, \forall y \in Y_F,\, \phi(x \otimes y) = 0\}.
\]
Nun betrachte die linke Auswertungsabbildung $X_F \to \mathcal{A}|_{I_\nu} \subseteq F^{I_\nu}$, $x \mapsto q_x|_{I_\nu}$. Ihr Kern $N_\nu \subseteq X_F$ hat nach der Dimensionsformel $\dim_F N_\nu = \dim_F X_F - \dim_F(\mathcal{A}|_{I_\nu}) = n - d_\nu$. Weil $u_{0,i} \in F^\times$ für jedes $i$, ändert die Normierung den Kern nicht: $N_\nu = \{x \in X_F : \forall i \in I_\nu,\, \alpha_i(x p) = 0\}$.

Wähle $v_0 \in V_F$ mit $p v_0 = 1$ (etwa $v_0 = e_0 = (1, 0, 0)^{\mathsf T}$). Einsetzen von $A = x p$ ($x \in N_\nu$) und $B = v_0 y^{\mathsf T}$ ($y \in Y_F$) in die über $F$ erweiterte Brent-Identität gibt wegen $p v_0 = 1$:
\[
x \otimes y = x y^{\mathsf T} = (x p)(v_0 y^{\mathsf T}) = \sum_{i=1}^r \alpha_i(x p)\, \beta_i(v_0 y^{\mathsf T})\, O_i.
\]
Anwenden einer beliebigen Form $\phi \in H_\nu \otimes_K F$ liefert
\[
\phi(x \otimes y) = \sum_{i=1}^r \alpha_i(x p)\, \beta_i(v_0 y^{\mathsf T})\, \phi(O_i) = 0,
\]
denn für $i \in I_\nu$ ist $\alpha_i(x p) = 0$ (da $x \in N_\nu$) und für $i \notin I_\nu$ ist $\phi(O_i) = 0$ (da $\phi \in H_\nu \otimes_K F$). Folglich gilt $N_\nu \subseteq E_\nu \otimes_K F$ — unabhängig davon, ob $N_\nu$ selbst über $K$ definiert ist. Daraus folgt unmittelbar
\[
\dim_K E_\nu = \dim_F(E_\nu \otimes_K F) \ge \dim_F N_\nu = n - d_\nu.
\]
Das Argument ist vollständig charakteristikfrei und gilt für jeden Körper $K$ (einschließlich endlicher Körper und Charakteristik $2$; auch im degenerierten Fall $H_\nu = \{0\}$ trivial mit $E_\nu = X_K$).

---

## Punkt 2: `(MM)` — zwei generische Schnitte, Quotient nach ihrer Wahl, Erzeugung (M2 §2)

**Urteil: trägt (relativ zu S1 §§3 und 4.3).**

**hergeleitet (Gemeinsamer Erweiterungskörper, Unabhängigkeit und Generizität von $p_1, p_2$).** Sei $E \subset X_K$ konstant mit $c = \dim_K E \in \{1, 2\}$, und sei $L := K(s, t, z, z')$ der rationale Funktionenkörper in vier über $K$ algebraisch unabhängigen Unbestimmten, mit
\[
v = (s, t, 1)^{\mathsf T} \in V_L, \qquad p_1 = (1, z, -s - tz) \in V_L^*, \qquad p_2 = (1, z', -s - tz') \in V_L^*.
\]
1. *Orthogonalität und Basis:* Es gilt $p_1 v = s + tz + (-s - tz) = 0$ und $p_2 v = s + tz' + (-s - tz') = 0$, also $p_1, p_2 \in v^\perp$ (und $v \in \ker p_1 \cap \ker p_2$). Der $2 \times 2$-Minor der ersten beiden Spalten von $(p_1, p_2)$ ist $z' - z \ne 0$ in $L$, sodass $\{p_1, p_2\}$ eine $L$-Basis des $2$-dimensionalen Raums $v^\perp$ bildet.
2. *Individuelle Generizität:* Setze $u_1 := z$ und $u_2 := -s - tz \in L$. Wegen $s = -u_2 - t u_1$ erzeugen $\{u_1, u_2, t, z'\}$ den Körper $L = K(s, t, z, z')$ über $K$; da $\operatorname{tr.deg}_K(L) = 4$, sind sie algebraisch unabhängig über $K$, also insbesondere $\{u_1, u_2\}$. (Elementar ohne Transzendenzgrad: Gilt $P(z, -s - tz) = 0$ in $K[s, t, z, z']$, so liefert Einsetzen von $t = 0$ die Gleichung $P(z, -s) = 0$ in $K[s, z]$, also $P = 0$ in $K[X, Y]$.) Daher definiert $(z_1, z_2) \mapsto (z, -s - tz)$ einen injektiven $K$-Körperhomomorphismus $\iota_1: F = K(z_1, z_2) \hookrightarrow L$; symmetrisch (mit $z \leftrightarrow z'$) definiert $(z_1, z_2) \mapsto (z', -s - tz')$ einen injektiven $K$-Körperhomomorphismus $\iota_2: F \hookrightarrow L$. Dies gilt über jedem Körper $K$ und in jeder Charakteristik.

**hergeleitet (Transport von $S'_F$, Dualinklusion und Budget $B_*$ ohne Spezialisierung).** Für jedes $k \in \{1, \dots, c\}$ macht $\iota_k: F \hookrightarrow L$ den Körper $L$ zu einer Körpererweiterung von $F$ (die $K$ punktweise festlässt und daher die gesamte über $K$ gegebene Brent-Zerlegung unverändert lässt). Unter Skalarerweiterung $-\otimes_{F, \iota_k} L$ gilt:
- $P_0 = (1, z_1, z_2)$ geht in $p_k$ über, und $T = \ker P_0$ geht in $\ker p_k = p_k^\perp \subset V_L$ über;
- der über $K$ definierte Ausgabedualraum $(X_F \otimes_F Y_F)^* = (X_K \otimes_K Y_K)^* \otimes_K F$ identifiziert sich für jedes $k$ kanonisch mit demselben $L$-Vektorraum $(X_L \otimes_L Y_L)^* = (X_K \otimes_K Y_K)^* \otimes_K L$;
- $u_0 \in (F^\times)^r$ geht wegen der Injektivität des Körperhomomorphismus $\iota_k$ in $\iota_k(u_0) \in (L^\times)^r$ über (keine Nullstelle, keine Polstelle), sodass die rohen Zeilen $L_i(p_k) \otimes (B_i|_{p_k^\perp})$ denselben Raum $\mathscr{R}_k := \mathscr{R} \otimes_{F, \iota_k} L$ aufspannen wie die normierten;
- der transportierte Dualraum $S'_k := S'_F \otimes_{F, \iota_k} L \subseteq (X_L \otimes_L Y_L)^*$ erfüllt wegen der Exaktheit der Skalarerweiterung unverändert die Dualinklusion S1 (5) $S'_k \otimes_L (p_k^\perp)^* \subseteq \mathscr{R}_k$ mit Kodimension $\dim_L\bigl(\mathscr{R}_k / (S'_k \otimes_L (p_k^\perp)^*)\bigr) = \dim_F\bigl(\mathscr{R} / (S'_F \otimes_F T^*)\bigr) = B_*$.

**hergeleitet (Gemeinsamer Quotient $Q$ nach Wahl der Schnitte).** Setze im gemeinsamen Raum $(E_L \otimes_L Y_L)^*$
\[
D := \sum_{k=1}^c S'_k\big|_{E_L \otimes_L Y_L}, \qquad Q := (E_L \otimes_L Y_L)^* / D,
\]
und sei $\pi_D: (X_L \otimes_L Y_L)^* \xrightarrow{\operatorname{res}_{E_L}} (E_L \otimes_L Y_L)^* \twoheadrightarrow Q$. Für jedes $k \in \{1, \dots, c\}$ liegt $S'_k|_{E_L \otimes_L Y_L}$ nach Definition in $D$, also $\pi_D(S'_k) = \{0\}$. Damit annihiliert $\pi_D \otimes \operatorname{id}_{(p_k^\perp)^*}$ den Unterraum $S'_k \otimes_L (p_k^\perp)^* \subseteq \mathscr{R}_k$, sodass das Bild von $\mathscr{R}_k$ in $Q \otimes_L (p_k^\perp)^*$ Dimension höchstens $B_*$ hat. Die $L$-lineare Auswertung bei $v \in p_k^\perp$ liefert daher für jedes $k \in \{1, \dots, c\}$:
\[
\dim_L W_k \le B_*, \qquad W_k := \operatorname{span}_L \bigl\{[A_i(p_k) \otimes B_i(v)] : 1 \le i \le r\bigr\} \subseteq Q.
\]
Entscheidend ist, dass alle $W_k$ im **selben** Quotientenraum $Q$ liegen, ohne dass $S'_1$ und $S'_2$ übereinstimmen oder konstant sein müssten.

**hergeleitet (Zusammenführen in $W_1, \dots, W_c$ und Erzeugung durch den Spur-1-Schnitt).** Wähle $p_0 \in V_L^*$ mit $p_0 v = 1$ (etwa $p_0 = (0, 0, 1)$, da die dritte Koordinate von $v$ gleich $1$ ist).

- **Fall $c = 2$:** Für jedes $i \in \{1, \dots, r\}$ ist $A_i: V_K^* \to E_K^*$ eine $K$-lineare Abbildung von Dimension $3$ nach Dimension $2$, besitzt also einen nichtnulligen konstanten Kernvektor $\kappa_i = (a_i, b_i, c_i) \in V_K^* \setminus \{0\}$. Weil $s, t, 1$ in $L = K(s, t, z, z')$ über $K$ linear unabhängig sind, ist $\kappa_i(v) = a_i s + b_i t + c_i \ne 0$ in $L$. Damit liegt $p'_i := p_0 - \kappa_i / \kappa_i(v)$ in $v^\perp$ ($p'_i v = 1 - 1 = 0$) und erfüllt $A_i(p'_i) = A_i(p_0)$. Entwicklung in der gemeinsamen Basis $\{p_1, p_2\}$ von $v^\perp$ liefert $p'_i = c_{i,1} p_1 + c_{i,2} p_2$, also nach Tensorieren mit demselben $B_i(v)$ und Projektion nach $Q$:
  \[
  [A_i(p_0) \otimes B_i(v)] = c_{i,1}[A_i(p_1) \otimes B_i(v)] + c_{i,2}[A_i(p_2) \otimes B_i(v)] \in W_1 + W_2.
  \]
- **Fall $c = 1$:** Ist $A_i = 0$, so ist $[A_i(p_0) \otimes B_i(v)] = 0 \in W_1$ trivial. Ist $A_i \ne 0$, so repräsentiert $A_i$ (nach Wahl eines Basisvektors $e_E \in E \setminus \{0\}$) eine nichtnullige Linearform $(\lambda_0, \lambda_1, \lambda_2) \in K^3 \setminus \{0\}$ auf $V_K^*$. Auswertung an $p_1 = (1, z, -s - tz)$ ergibt $\lambda_0 + \lambda_1 z - \lambda_2 s - \lambda_2 t z \ne 0$ in $K[s, t, z] \subset L$ (da die Monome $1, z, s$ linear unabhängig sind). Somit ist $A_i(p_1) \ne 0$ in dem $1$-dimensionalen Raum $E_L^*$, sodass $A_i(p_0) = \mu_i A_i(p_1)$ für ein $\mu_i \in L$ gilt. Tensorieren mit $B_i(v)$ und Projektion nach $Q$ geben $[A_i(p_0) \otimes B_i(v)] = \mu_i [A_i(p_1) \otimes B_i(v)] \in W_1$.

In beiden Fällen gilt also $\operatorname{span}_L \{[A_i(p_0) \otimes B_i(v)] : 1 \le i \le r\} \subseteq \sum_{k=1}^c W_k$. Schließlich liefert die $L$-erweiterte Brent-Identität am Spur-1-Paar $(x p_0, v y^{\mathsf T})$ für alle $x \in E_L, y \in Y_L$ die Gleichung $x \otimes y = \sum_{i=1}^r A_i(p_0)(x) B_i(v)(y) O_i$. Da jedes $\psi \in (E_L \otimes_L Y_L)^*$ zu einem $\tilde{\psi} \in (X_L \otimes_L Y_L)^*$ fortsetzbar ist, folgt $\psi = \sum_{i=1}^r \tilde{\psi}(O_i)\bigl(A_i(p_0) \otimes B_i(v)\bigr)$. Die Zeilen $A_i(p_0) \otimes B_i(v)$ erzeugen ganz $(E_L \otimes_L Y_L)^*$, ihre Restklassen also ganz $Q$. Damit ergibt sich `(MM)`:
\[
cm - \dim_L D = \dim_L Q \le \dim_L\!\left(\sum_{k=1}^c W_k\right) \le \sum_{k=1}^c \dim_L W_k \le c B_*.
\]
*(Kleiner Schreibhinweis ohne Lücke: M2 verwendet das Symbol $j$ sowohl für $\dim_F G$ als auch als Schnittindex $j = 1, \dots, c$; inhaltlich bleibt beides sauber getrennt.)*

---

## Punkt 3: Blockpreis `(M)` (M2 §2)

**Urteil: trägt (relativ zu M2 §1 und Antigravity §2.1.1 `(BLOCK)`).**

**hergeleitet (Gleichheit $S'_\nu = H_\nu \otimes_K F$ auf gewöhnlichen Blöcken).** Sei $\nu$ ein gewöhnlicher Block ($d_\nu = \dim_F(\mathcal{A}|_{I_\nu}) = 1$). Wegen $1 = q_{x_0} \in \mathcal{A}$ und $I_\nu \ne \emptyset$ spannt $1_{I_\nu}$ den Raum $\mathcal{A}|_{I_\nu}$ auf; jedes $q_x \in \mathcal{A}$ nimmt also auf $I_\nu$ einen konstanten Skalarwert $c_{x,\nu} \in F$ an. Ist $\phi \in H_\nu \otimes_K F$, so liegt $v := \widehat{W}^*(\phi) = \operatorname{diag}(u_0)(W_0^* \otimes_K F)(\phi)$ in $(\ker \widehat{W})^\perp \cap F^{I_\nu}$. Für alle $q_x \in \mathcal{A}$ und $k \in \ker \widehat{W}$ gilt dann
\[
\langle v, q_x \odot k \rangle = \sum_{i \in I_\nu} v_i (q_x)_i k_i = c_{x,\nu} \langle v, k \rangle = 0,
\]
also $v \in (\mathcal{A}\ker\widehat{W})^\perp = D^\vee \subseteq G$. Wegen $v \in G \cap F^{I_\nu} = G_\nu$ folgt $\phi \in (\widehat{W}^*)^{-1}(G_\nu) = S'_\nu$. Zusammen mit $S'_\nu \subseteq H_\nu \otimes_K F$ aus Punkt 1 gilt daher exakt $S'_\nu = H_\nu \otimes_K F$ für jeden gewöhnlichen Block.

Weil die Blöcke $I_\nu$ paarweise disjunkt sind und $W_0^*$ injektiv ist, ist die Summe $S_{\mathrm{ord}} := \bigoplus_{d_\nu = 1} H_\nu \subseteq (X_K \otimes_K Y_K)^*$ direkt und über $K$ definiert, mit
\[
\dim_K S_{\mathrm{ord}} = \sum_{d_\nu = 1} \dim_K H_\nu = \sum_{d_\nu = 1} \dim_F S'_\nu = \sum_{d_\nu = 1} b_\nu = j - \sum_{d_\nu > 1} b_\nu,
\]
wobei $\sum_\nu b_\nu = \dim_F G = j$ aus $G = \bigoplus_\nu G_\nu$ eingeht.

**hergeleitet (Abschätzung von $\dim_L D$ nach drei Blocktypen).** Aus $S'_F = \bigoplus_\nu S'_\nu$ folgt unter jeder Einbettung $\iota_k: F \hookrightarrow L$ ($k \in \{1, \dots, c\}$) die Zerlegung
\[
S'_k = \bigoplus_{d_\nu = 1} S'_{\nu, k} \;\oplus\; \bigoplus_{\nu \in J} S'_{\nu, k} \;\oplus\; \bigoplus_{d_\nu > 1,\, \nu \notin J} S'_{\nu, k},
\qquad S'_{\nu, k} := S'_\nu \otimes_{F, \iota_k} L,
\]
wobei $J$ eine Menge außergewöhnlicher Blöcke ($d_\nu > 1$) ist, deren $H_\nu$ auf $E \otimes_K Y_K$ verschwinden. Für die drei Anteile gilt in $D = \sum_{k=1}^c S'_k|_{E_L \otimes_L Y_L}$:

1. *Gewöhnliche Blöcke ($d_\nu = 1$):* Weil $S'_\nu = H_\nu \otimes_K F$ über $K$ definiert ist, gilt für **jedes** $k \in \{1, \dots, c\}$ exakt $S'_{\nu, k} = (H_\nu \otimes_K F) \otimes_{F, \iota_k} L = H_\nu \otimes_K L$. Die gewöhnliche Teilsumme $\bigoplus_{d_\nu = 1} S'_{\nu, k} = S_{\mathrm{ord}} \otimes_K L$ ist also für alle $c$ Schnitte **derselbe** Unterraum. Ihr Gesamtbeitrag zu $D$ ist $(S_{\mathrm{ord}} \otimes_K L)|_{E_L \otimes_L Y_L}$ und hat Dimension höchstens $\dim_L(S_{\mathrm{ord}} \otimes_K L) = \dim_K S_{\mathrm{ord}} = j - \sum_{d_\nu > 1} b_\nu$ (zählt also nur **einmal**).
2. *Annullierte außergewöhnliche Blöcke ($\nu \in J$):* Aus $S'_\nu \subseteq H_\nu \otimes_K F$ folgt $S'_{\nu, k} \subseteq H_\nu \otimes_K L$ für jedes $k$. Da alle Formen in $H_\nu$ auf $E \otimes_K Y_K$ verschwinden, verschwinden alle Formen in $H_\nu \otimes_K L$ auf $E_L \otimes_L Y_L$, also $S'_{\nu, k}|_{E_L \otimes_L Y_L} = \{0\}$ (Beitrag $0$).
3. *Übrige außergewöhnliche Blöcke ($d_\nu > 1, \nu \notin J$):* Für jedes $k \in \{1, \dots, c\}$ hat $S'_{\nu, k}$ Dimension $\dim_L S'_{\nu, k} = \dim_F S'_\nu = b_\nu$; seine Einschränkung auf $E_L \otimes_L Y_L$ hat daher Dimension höchstens $b_\nu$. Über alle $c$ Schnitte ergibt sich höchstens $c \sum_{d_\nu > 1,\, \nu \notin J} b_\nu$.

Subadditivität der Dimension von Unterraumsummen liefert unmittelbar `(M)`:
\[
\dim_L D \le j - \sum_{\nu\ \text{außergewöhnlich}} b_\nu + c \sum_{\nu\ \text{außergewöhnlich},\, \nu \notin J} b_\nu.
\]
Auch die Randfälle $J = \emptyset$ sowie $\Delta = 0$ (keine außergewöhnlichen Blöcke) sind sauber abgedeckt.
