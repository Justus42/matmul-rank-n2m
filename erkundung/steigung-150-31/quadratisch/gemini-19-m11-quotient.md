Außerhalb der Stufen, ungeprüft, kein Status.

# Unabhängige Gegenlesung: Quotientenschluss bei $m = 11$

Gegenstand dieser Gegenlesung sind die ausgewählten Abschnitte aus `Unterlagen-m11-Quotient.md` (Teile A, B, C, D, E, F, G, H, I, J). Alle Urteile gelten ausdrücklich relativ zu den jeweils separat aufgeführten übernommenen Eingängen.

---

## Schritt 1: Blockzerlegung und (25.10)

**Urteil:** nachgerechnet, kein Einwand (relativ zu den genannten Eingängen).

### Übernommene Eingänge
* Aus Teil A (§1.1, §5.1): Brent-Gruppen, T7 ($F^r = K' \oplus \Theta(J^3)$, $\Theta$ injektiv), T17 ($(a_l b_i - a_i b_l) J \subseteq K''$), K1 ($K' \oplus Z \subseteq K''$, $a_l Z \subseteq K''$), Zerlegung $Y \cup \Omega$ mit $c_1|_Y = c_2|_Y = 0$ und $(c_1, c_2) \neq (0,0)$ auf $\Omega$, unendlicher Körper $F = K(z)$ bzw. $F_0(z)$ sowie generische Richtung $\lambda = (1, T)$ mit $c_\lambda|_\Omega$ nirgends null.
* Aus Teil B (B.3), C (§1), D (§1.2), H (§0): Rahmeneigenschaften SC und FE (Faserkonstanz von $b_0, c_1, c_2$ und damit $b_i = c_i + a_i b_0$ auf den $a$-Fasern von $\Omega$) sowie $M_\Omega = M = K'' \cap F^\Omega$.
* Speziell für Teil H (25.10): Tupelvoraussetzungen $g = 0$ ($K' = S = J P_1$), $d = d_\Omega = 1$, $R = 1$.

### Eigene Nachrechnung
1. **Blockzerlegung (Teil B, B.3):** Die Stabilisatoralgebra $\mathcal{A}_M = \{\varphi \in \mathcal{F} : \varphi M_\Omega \subseteq M_\Omega\}$ in der Algebra $\mathcal{F}$ der $a$-Faserfunktionen auf $\Omega$ ist eine unitale $F$-Unteralgebra und partitioniert die $a$-Fasern in Blöcke $B_1, \dots, B_s$. Da $F$ unendlich ist, trennt eine geeignete Funktion $\varphi_0 \in \mathcal{A}_M$ alle Blöcke; Lagrange-Interpolation ergibt $\chi_B \in \mathcal{A}_M$. Somit liegt $\chi_B w$ für jedes $w \in M_\Omega$ wieder in $M_\Omega$, und es gilt $M_\Omega = \bigoplus_B M_B$ mit $M_B = \chi_B M_\Omega = M_\Omega \cap F^B$. Ebenso zerfällt $\hat N = \{w \in M_\Omega : a_1 w, a_2 w \in M_\Omega\} = \bigoplus_B \hat N_B$, und aus $U \oplus Z \subseteq \hat N$ (K1) folgt $\sum_B \delta_B \le d_\Omega$.
2. **Invarianz unter $a_i, b_i, c_i$:**
   * Auf Blöcken mit $\delta_B = 0$ gilt $M_B = \hat N_B$, also Invarianz unter $a_1, a_2$ und durch Polynominterpolation unter allen $a$-Faserfunktionen auf $B$ (insbesondere besteht jeder solche Block sogar aus einer einzigen $a$-Faser). Unter FE folgt daraus die Invarianz unter $a_i, b_i, c_i$ ($i = 0, 1, 2$).
   * Auf Blöcken mit $\delta_B > 0$ ist $M_B$ nicht unter beiden $a_1, a_2$ invariant.
   * Im Fall $d_\Omega = 1, R = 1$ gilt $N = \hat N$, es gibt genau einen Ausnahmeblock $B_*$ mit $\delta_{B_*} = 1$, und genau auf allen Blöcken $B \neq B_*$ ist $M_B = N_B$ unter $a_i, b_i, c_i$ invariant.
3. **Prüfung von (25.10) (Teil H, §1.3):** Aus T17 folgt $c_\lambda J \subseteq M_\Omega$, also $(c_\lambda|_B)(J|_B) \subseteq M_B$. Für $B \neq B_*$ ist $c_\lambda|_B$ unter FE ein invertierbarer Diagonaloperator auf $F^B$, der $M_B$ stabilisiert, mithin bijektiv auf $M_B$. Also $J|_B \subseteq M_B$, und durch $a_i, b_i$-Invarianz folgen $S|_B \subseteq M_B$ und $\Theta(J^3)|_B \subseteq M_B$. Mit $g = 0$ ($K' = S$) und T7 ($F^r = K' \oplus \Theta(J^3)$) folgt $F^B = K'|_B + \Theta(J^3)|_B \subseteq M_B$, also $M_B = F^B$. Damit gilt $P(F^{\Omega \setminus B_*}) = 0$ und $P(F^\Omega) = P(F^{B_*})$. Wegen $K'' = K' + M_\Omega$ und $m_0 M_\Omega \subseteq M_\Omega$ ist $\bar m_0$ auf $F^r / K''$ wohldefiniert; da $m_0|_\Omega \in \mathcal{A}_M$ auf $B_*$ konstant gleich $t_*$ ist, folgt $(\bar m_0 - t_*) P(F^\Omega) = 0$.

---

## Schritt 2: Teil I (C27), §3

**Urteil:**
* **(27.13)–(27.15):** nachgerechnet, kein Einwand.
* **Einzige $Y$-Faser (27.16)–(27.17):** nachgerechnet, kein Einwand.
* **(27.18)–(27.20) und Endwiderspruch:** nachgerechnet, kein Einwand.

### Übernommene Eingänge
* Ergebnisse aus Schritt 1 (inkl. (25.10)).
* Aus C27 §0 / SOL1 / SOL2 / C24: $g = 0$, $d = d_\Omega = R = 1$, $L = F v_0 = \ker(B|_{K'})$, $L \cap U = 0$, $\Xi(b_0 v_0) = v_0$, $c_\lambda v_0 \in M$, Unabhängigkeit von $\lambda, \mu$, sowie FP4/FP5-Eigenschaften des bewegten Blocks (primitive Rohnormale $n(z) = n^{(0)} + z n^{(1)} = (-t_*, \mu_1, \mu_2)$ mit unabhängigen konstanten $n^{(0)}, n^{(1)}$, Nichtaffinität von $b_0|_{B_*}$, $c_\mu|_{B_*}$ nirgends null).
* Aus C27 §0 / C25 (25.20), (25.24)–(25.25) (in den Unterlagen nicht hergeleitet): Unabhängigkeit von $\delta$ und $\mu$, $\delta' = a_d \delta + b_d \mu$, $a_k \neq 0$, $t_\delta = s_\delta + b_d / a_k$, $g_\delta = (d_\delta - t_\delta) v_0 \in E \cap U$, sowie $e_{\mathcal R} = a_k^2 b_d (d_\delta - s_\delta) v_0$ mit $e_{\mathcal R}|_Y = a_k b_d^2 v_0|_Y \neq 0$ (also $b_d \neq 0$, $t_\delta - s_\delta \neq 0$) und $e_{\mathcal R}|_\Omega \in Z$.

### Eigene Nachrechnung
* **Hilfsidentitäten aus SOL1:** SOL1 (1) ($P(\ell y) = q \zeta$ für $y \in K''$ mit $\Xi(y) = q v_0$) und SOL1 (3)–(4) ($b_0 c_\mu = \alpha_d c_\mu + \beta_d c_\lambda$ mit $\beta_d \neq 0$, eindeutiger konstanter Punkt $P_*$ mit $\mu(P_*) = t_*$, $c_\mu = -\beta_d(\ell - \ell_*)$ und $b_0(\ell - \ell_*) = \alpha_d(\ell - \ell_*) - c_\lambda$ auf $B_*$) wurden direkt aus den Rohgleichungen und K1 nachgerechnet.
* **(27.13)–(27.15):** Mit $v = v_0|_\Omega$, $y = v_0|_Y \neq 0$ folgt aus $(d_\delta - s_\delta) v \in Z$ und $g_\delta = (d_\delta - t_\delta) v \in U$ durch Subtraktion $(t_\delta - s_\delta) v \in N$, also $v \in N \subseteq M$. Mit $\delta = d_\lambda \lambda + d_\mu \mu$ ($d_\lambda \neq 0$) liefert SOL1 (1) zusammen mit $m_0 K'' \subseteq K''$ exakt $B(g_\delta) = d_\lambda \zeta \neq 0$ (27.13). Auf $B_*$ folgt aus SOL1 (4) punktweise $b_0 g_\delta = \alpha_d g_\delta + (d_* - t_\delta)(b_0 - \alpha_d) v - d_\lambda c_\lambda v$ (27.14). Die Differenz zu beiden Seiten verschwindet auf $Y \cup B_*$ und liegt auf $\Omega \setminus B_*$ in $M$ (Blockinvarianz bzw. $M_B = F^B$); Projektion $P$ ergibt $0 \neq d_\lambda \zeta = (d_* - t_\delta) P(b_0 v)$ (27.15), also $d_* \neq t_\delta$ und $P(b_0 v) \neq 0$.
* **(27.16)–(27.17):** Die $a$-Faserpunkte auf $Y$ sind wegen $c_1|_Y = c_2|_Y = 0$ strikt konstant in $z$ (charakteristikfrei). Aus $g_\delta \in U$ folgt $\delta(P) = t_\delta$ für jeden Punkt $P$ des nichtleeren $Y$-Trägers $\mathcal{Y}_0$ von $y$. Für $P_1, P_2 \in \mathcal{Y}_0$ und $\Delta = P_1 - P_2 \in F_0^2$ gilt $\delta \cdot \Delta = 0$ und durch $\partial_z$-Ableitung $\delta' \cdot \Delta = 0$. Die Koeffizientenmatrix hat Determinante $b_d(\delta_1 \mu_2 - \delta_2 \mu_1) \neq 0$ (27.16), also $\Delta = 0$. Damit existiert genau ein konstanter Punkt $P_Y$ mit $0 \neq y \in F^{Y_{P_Y}}$ und $t_\delta = \delta(P_Y)$ (27.17).
* **(27.18)–(27.20) und Widerspruch:** Aus $B(v_0) = 0$ folgt $\xi_Y := P(b_0 y) = -P(b_0 v) =: -\xi_\Omega \neq 0$ (27.18). Aus (25.10) folgt $\bar m_0 \xi_Y = t_* \xi_Y$, andererseits ergibt $b_0 y \in F^{Y_{P_Y}}$ direkt $\bar m_0 \xi_Y = P(m_0 b_0 y) = \mu(P_Y) \xi_Y$, also $\mu(P_Y) = t_*$ (27.19). Mit $\mu(P_*) = t_*$ und Konstanz von $P_Y, P_*$ liefert das homogene System $\mu \cdot (P_Y - P_*) = \mu' \cdot (P_Y - P_*) = 0$ wegen $\det = \beta_d(\mu_1 \lambda_2 - \mu_2 \lambda_1) \neq 0$ sofort $P_Y = P_*$ (27.20). Daraus folgt $t_\delta = \delta(P_Y) = \delta(P_*) = d_*$, im Widerspruch zu (27.15).

---

## Schritt 3: Teil J (C28)

**Urteil:**
* **(28.3)–(28.7) (inkl. doppelter Lokalisierung):** nachgerechnet, kein Einwand.
* **Schluss (28.9)–(28.16):** nachgerechnet, kein Einwand.

### Übernommene Eingänge
* Ergebnisse aus Schritt 1 (inkl. $M_B = F^B$ für $B \neq B_*$) und Schritt 2 (SOL1 (1), (4) und Konstanz der $Y$-Faserpunkte).
* Aus SOL2 / C24 / C28 §1.1 für das Profil $t_\lambda = 1$: $g = 0$ ($K' = S = J P_1$), $d = d_\Omega = R = 1$, $L = F v_0 = \ker(B|_{K'})$, $\Xi(b_0 v_0) = v_0$, $u_\lambda|_H = \varphi p$, $u_\mu|_H = \varphi v_0$ mit $\varphi \neq 0$, $E = \langle p, v_0 \rangle \subseteq K'$ und $B(p) = b \zeta \neq 0$.

### Eigene Nachrechnung
* **Hilfsaussagen aus §1.1:** $c_\lambda v_0 \in M$ folgt aus der dritten Fehleridentität $c_\mu u_\lambda(h) - c_\lambda u_\mu(h) \in K''$ zusammen mit $P(c_\mu S) = 0$. Die Kopplung $(m_0 - \sigma) p = (\ell + \tau_0) v_0$ mit $\sigma = t_* - 1/b$ (28.1) folgt aus $u(s_{\lambda,\mu}(h)) = m_0 p - \ell v_0 \in E = \langle p, v_0 \rangle$ durch Anwendung von $B$ und SOL1 (1).
* **(28.3)–(28.7):** (28.3) und (28.4) ($P(F^\Omega) = P(F^{B_*}) \subseteq V_* := \ker(\bar m_0 - t_* I)$) folgen wie in Schritt 1; $\bar m_0$ ist über $F$ charakteristikfrei diagonalisierbar. Für jede $Y$-Faser $Y_Q$ liegen $x_Q$ und $b_0 x_Q$ in $F^{Y_Q}$, also gilt $\bar m_0 P(x_Q) = \mu(Q) P(x_Q)$ und $\bar m_0 P(b_0 x_Q) = \mu(Q) P(b_0 x_Q)$ (28.5). Wegen der Konstanz der $Y$-Faserpunkte und $\det = \beta_d(\mu_1 \lambda_2 - \mu_2 \lambda_1) \neq 0$ (28.6) sind alle $\mu(Q)$ paarweise verschieden, und $\mu(Q) = t_* \iff Q = P_*$. Für jedes $x \in K'$ mit $B(x) \in V_*$ liegen sowohl $P(x_Y) = -P(x_\Omega)$ als auch $P(b_0 x_Y) = B(x) - P(b_0 x_\Omega)$ in $V_*$. Da Eigenräume zu paarweise verschiedenen Eigenwerten eine direkte Summe bilden, verschwinden alle Beiträge $P(x_Q)$ und $P(b_0 x_Q)$ für $Q \neq P_*$, und es folgt $P(x_Y) = P(x_{P_*})$, $P(b_0 x_Y) = P(b_0 x_{P_*})$ (28.7).
* **(28.9)–(28.16):** Mit $k_* = b(\ell_* + \tau_0)$ und $G = p - k_* v_0 \in E \subseteq K'$ (28.9) gilt $B(G) = b \zeta \in V_* \setminus \{0\}$. Auf $Y_{P_*}$ liefert (28.1) mit $t_* - \sigma = 1/b$ sofort $G_{P_*} = 0$ (28.10). Doppelte Lokalisierung (28.7) gibt $P(G_Y) = P(b_0 G_Y) = 0$ (28.11), also $P(G_\Omega) = 0$ und $P(b_0 G_\Omega) = B(G) = b \zeta \neq 0$ (28.12). Auf $B_*$ liefert (28.1) $G|_{B_*} = b(\ell - \ell_*) v_0|_{B_*}$ (28.13), und Multiplikation mit $b_0$ mittels (28.2) ergibt $(b_0 G)|_{B_*} = \alpha_d G|_{B_*} - b (c_\lambda v_0)|_{B_*}$ (28.14). Der Vektor $b_0 G_\Omega - \alpha_d G_\Omega + b c_\lambda v_0$ ist daher auf $\Omega \setminus B_*$ getragen und hat nach (28.3) Projektion null; mit $P(G_\Omega) = 0$ und $P(c_\lambda v_0) = 0$ folgt $P(b_0 G_\Omega) = 0$ (28.15), im Widerspruch zu (28.12) (28.16).

---

## Schritt 4: Prüfung auf „Beweis von zu viel“ (Abgleich mit Teil E, F, G)

**Urteil:** nachgerechnet, kein Einwand — dieselbe Rechnung schließt keine Lage aus, die nach Teil E, F oder G möglich sein muss.

### Reichweite und Abbruchgrenzen
* **Kein Widerspruch zu Teil E, F, G:** Weder Teil E (SOL1) noch Teil F (SOL2) noch Teil G (C24 §1) behauptet die Existenz eines Verfahrens in einer der dortigen Lagen; die Tabellenzeilen in Teil F sind ausdrücklich als offen markiert.
* **Tatsächliche Reichweite:** Der Schluss aus Teil J hängt nicht an $m = 11, r = 54, n = 4, s = 0, e = 0, h_* = 0, \rho \in \{1, 2\}, q_Y$ oder $Q17$. Mit $G = (d_\delta - d_*) v_0$ schließt dieselbe Rechnung auch die bewegten $t_\lambda = 0$-Profile aus Teil F (und den bewegten Zweig mit $u_\mu(H) \neq 0, B(p) \neq 0$ von Tupel B in Teil E) aus; alle diese Lagen sind in Teil E, F, G nicht als möglich ausgewiesen.
* **Scharfe Abbruchgrenzen:**
  * Bei $g \ge 1$ (z. B. Tupel A in Teil E) bricht (28.3) ab ($M_B = F^B$ braucht $K' = S$).
  * Beim festen Ausnahmeblock (FP5 Grad 0, Teil E/F/G) ist $\beta_d = 0$, sodass sowohl (28.6) als auch (28.2) wegfallen.
  * In den Nullzweigen ($R = 0$ oder $t_{\rm all} = 0$) fehlt der Ausnahmeblock bzw. $B(G) \neq 0$.
  * Im reinen Lift (Teil H, (25.9)–(25.13)) liegt $B(j)$ im $\sigma$-Eigenraum ($\sigma \neq t_*$), sodass der $b_0$-Teil von (28.7) nicht auf $j$ anwendbar ist.
  * Ohne eine Kopplung wie (28.1) ergibt die Anwendung auf allgemeines $S = J + (m_0 - t_*) J + (\ell - \ell_*) J$ lediglich $B((m_0 - t_*) J + (\ell - \ell_*) J) \subseteq \operatorname{im}(\bar m_0 - t_* I)$, aber keinen Widerspruch zu $B(S) \cap V_* \neq \{0\}$.

---

## Schritt 5: Übersichtstabelle

| Prüfgegenstand | Urteil | Nicht nachgerechnete Eingänge |
|---|---|---|
| **Teil B (B.3): Blockzerlegung** $M_\Omega = \bigoplus_B M_B$, $\chi_B M_\Omega \subseteq M_\Omega$, Invarianz unter $a_i, b_i, c_i$ | nachgerechnet, kein Einwand | K1 (Teil A §1.1); unendlicher Körper $F$ (Teil A §5.1); Rahmeneigenschaften SC und FE (Faserkonstanz von $b_0, c_1, c_2$ auf $\Omega$, Teil B/C/D); Definition $M_\Omega = K'' \cap F^\Omega$ (Teil C/H); für die eindeutige Ausnahmeblock-Aussage zusätzlich $d_\Omega = 1, R = 1$ (Teil C/D). |
| **Teil H (§1.3, (25.10)):** $M_B = F^B$ für $B \neq B_*$ und $(\bar m_0 - t_*) P(F^\Omega) = 0$ | nachgerechnet, kein Einwand | Brent-Gruppen, T7, T17, K1 (Teil A §1.1); generische Richtung $\lambda$ mit $c_\lambda|_\Omega$ nirgends null (Teil A §5.1); SC, FE; Tupeldaten $g = 0$ ($K' = S = J P_1$), $d = d_\Omega = 1, R = 1$ (Teil H §0). |
| **Teil I (C27 §3.1, (27.13)–(27.15)):** Nichtnullprojektion $d_\lambda \zeta = (d_* - t_\delta) P(b_0 v) \neq 0$ | nachgerechnet, kein Einwand | Eingänge aus Schritt 1; FP4/FP5-Eigenschaften des bewegten Ausnahmeblocks (Teil B/D); $L = F v_0 = \ker(B|_{K'})$, $L \cap U = 0$, $\Xi(b_0 v_0) = v_0$, $c_\lambda v_0 \in M$ (SOL1/SOL2/C24); Unabhängigkeit von $\delta, \mu$, $a_k \neq 0$, $t_\delta = s_\delta + b_d / a_k$, $g_\delta = (d_\delta - t_\delta) v_0 \in E \cap U$, sowie Q17-Zeuge $e_{\mathcal R} = a_k^2 b_d (d_\delta - s_\delta) v_0$ mit $e_{\mathcal R}|_Y \neq 0$ ($b_d \neq 0$) und $e_{\mathcal R}|_\Omega \in Z$ (C25 (25.20), (25.24)–(25.25), in den Unterlagen nicht hergeleitet). |
| **Teil I (C27 §3.2, (27.16)–(27.17)):** Einzige $Y$-Faser $P_Y$ von $v_0|_Y$ | nachgerechnet, kein Einwand | $c_1|_Y = c_2|_Y = 0$ und $A_0(z)$ invertierbar (Teil A §1, §5.1); $L \cap U = 0$ (also $v_0|_Y \neq 0$); $g_\delta = (d_\delta - t_\delta) v_0 \in U$, Unabhängigkeit von $\delta, \mu$ und $\delta' = a_d \delta + b_d \mu$ mit $b_d \neq 0$ (C25 / C27 §0). |
| **Teil I (C27 §§3.3–3.4, (27.18)–(27.20)):** Eigenwert $\mu(P_Y) = t_*$, $P_Y = P_*$ und Endwiderspruch | nachgerechnet, kein Einwand | Eingänge aus Schritt 1 (insbesondere (25.10)) und C27 §§3.1–3.2; FP5-Eigenschaften des bewegten Blocks (konstantes $P_*$ mit $\mu(P_*) = t_*$, $\mu' = \alpha_d \mu + \beta_d \lambda$ mit $\beta_d \neq 0$ und Unabhängigkeit von $\mu, \lambda$). |
| **Teil J (C28 §§1.2–1.3, (28.3)–(28.7)):** Projektion der $\Omega$-Blöcke und doppelte Lokalisierung | nachgerechnet, kein Einwand | Eingänge aus Schritt 1 (T7, T17, K1, SC, FE, $g = 0, d = d_\Omega = 1, R = 1$); $c_1|_Y = c_2|_Y = 0$ (Teil A); FP5-Eigenschaften des bewegten Blocks ($\beta_d \neq 0$, eindeutiges konstantes $P_*$ mit $\mu(P_*) = t_*$). |
| **Teil J (C28 §2, (28.9)–(28.16)):** Gemeinsamer Quotientenschluss | nachgerechnet, kein Einwand | Eingänge aus C28 §§1.2–1.3; Profil-Eingänge aus SOL2 / C24 / C28 §1.1: $L = F v_0 = \ker(B|_{K'})$, $\Xi(b_0 v_0) = v_0$, $u_\lambda|_H = \varphi p$, $u_\mu|_H = \varphi v_0$ ($\varphi \neq 0$), $E = \langle p, v_0 \rangle \subseteq K'$, $B(p) = b \zeta \neq 0$. |
| **Schritt 4: Prüfung auf „Beweis von zu viel“ (Abgleich mit Teil E, F, G)** | nachgerechnet, kein Einwand | Bestand und Statusangaben der Lagen und Profile in Teil E (SOL1), Teil F (SOL2) und Teil G (C24 §1) sowie die in Schritten 1–3 übernommenen Eingänge. |