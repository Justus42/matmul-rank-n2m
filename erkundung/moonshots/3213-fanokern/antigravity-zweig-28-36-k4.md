Außerhalb der Stufen, ungeprüft, kein Status.

# Zweig 28/36, die 16 offenen Profile mit K <= 4: Halbschnitt-Starrheit und Ausgangsraum-Schranken

Auftragsnummer: `antigravity-zweig-28-36-k4`. Antigravity (Gemini 4 Neon). Begleitprogramm und vollständige Ausgabe liegen unter `erkundung/moonshots/3213-fanokern/antigravity-zweig-28-36-k4/` (`verify_k4.py`, `verify_k4.txt`, `README.md`). Gescheiterte Profil-Ausschlussversuche liegen unter `versuche/V-2836-k4-halbschnitt-starrheit.md` und `versuche/V-2836-k4-ausgangsraum-starrheit.md`.

## Kurzfassung der Ergebnisse

1. **Kein vollständiger Ausschluss eines der 16 Gesamtprofile mit $K \le 4$** unter der Abbruchregel (höchstens zwei Ansätze): Alle 16 Profile (ID 25, 28, 30, 32, 33, 34, 35, 38, 39 für $K = 4$; ID 40, 42, 43, 44, 45 für $K = 3$; ID 46, 47 für $K = 2$) bleiben offen (nachgerechnet).
2. **Ansatz 1 (Halbschnitt-Starrheit, verallgemeinerter Satz 1C und Schritt A/B):**
   - **Normalgraph-Entkopplung auf $K_i$-Eingaben (hergeleitet):** Die in `opus-gegenlesung-zweig-28-36.md` (Teil 2, Punkt 2) benannte Normalgraph-Hürde entfällt auf $K_i$-Eingaben in **allen 48 Profilen** vollständig — kein Graphbudget-Term tritt auf.
   - **Nullprojektions-Schranke (hergeleitet):** Für jede Farbe $j$ gilt $\dim U_j^0 - (K - k_j) \le \sigma_j$, wobei $U_j^0 = \{u \in U : \pi_{G_j}(H \otimes u) = 0\}$.
   - **Verallgemeinerter Satz 1C bei $\sigma_j = 0$ und $K = 4$ (hergeleitet):** $\dim(T_j(L_H, Z_j^{\mathrm{ker}}) \bmod (N \otimes W_j^{\mathrm{half}})) \le \min(2, 2k_j)$.
   - **Scheitern auf den 16 Profilen (nachgerechnet):** Selbst unter der optimistischen Annahme $\mathrm{cap} = 0$ für jede Schlupf-0-Empfängerfarbe leert Ansatz 1 **0 von 16 Profilen** und **0 von 149 offenen kanonischen Ausgabeprofilen** $(r_j, k_j, g_j)$.
3. **Ansatz 2 (Ausgangsraum-Starrheit auf $G_j$ und $W_{\mathrm{col}}^{(j)}$):**
   - **Satz 3 (Schlupf-0-$G_j$-Struktursatz, über $\mathbb{F}_2$, hergeleitet):** Für jede Farbe $j$ mit $\sigma_j = 0$ (beliebiges $K \le t$, beliebiges $g_j \ge 2k_j$) gilt $\operatorname{im}(\Psi_{v_a}) = G^{(b)} \oplus G^{(c)}$, $\dim G^{(a)} \le k_j$ und daher **$g_j \le 3k_j$** (also $h_j := g_j - 2k_j \le k_j$). Bei $\sigma_j = 0, k_j = 1, c := t - K = 1$ schließt ein $\mathbb{F}_2$-Schubfachargument zusätzlich $h_j = 1$ ($g_j = 3$) aus, erzwingt also **$g_j = 2$** ($h_j = 0$) und $\dim \pi_{G_j}(H \otimes u_*) = 1$.
   - **Satz 4A (Links-Rang-Schranke auf $W_{\mathrm{col}}^{(j)}$, körperunabhängig, hergeleitet):** Für jede Farbe $j$ gilt $\dim W_{\mathrm{col}}^{(j)} = d_j + g_j - z_j$ (mit $z_j = \dim Z_j^{\mathrm{all}}$) und **$\operatorname{rk}_{\mathrm{left}}(F_j) \le d_j + g_j - z_j - 1$**. Bei $c = 1, k_j = 0, g_j = 2, d_j = E_j$ ergibt das $4 \le 3$ — ein Widerspruch über jedem Körper.
   - **Satz 4B ($\mathbb{F}_2$-Rang-1-Schranke auf $W_{\mathrm{col}}^{(j)}$, hergeleitet):** Über $\mathbb{F}_2$ spannen die Rang-1-Elemente von $S_j$ einen Unterraum der Dimension mindestens $d_j + g_j - z_j - (2^{g_j} - 1)$ auf.
   - **Teilausschluss auf Ausgabeprofilen (nachgerechnet):** Satz 3 schließt **10** (ID 32, 34, 43, 44) und Satz 4A **2** (ID 38, 39) der **149 offenen kanonischen Ausgabeprofile** mit $K \le 4$ aus — zusammen **12 von 149** (137 bleiben offen; bei den 154 Ausgabeprofilen aus `opus-gegenlesung-zweig-28-36.md` waren die 5 nun geleerten $K = 5$-Profile mitgezählt).
   - **Exakter Ausschluss des Miniaturfalls $m = 5, t = 2$ (hergeleitet und nachgerechnet):** Kein Außenmodell mit $m = 5, t = 2$ existiert für irgendein $K \in \{0, 1, 2\}$. Bei $K = 1$ erzwingt Satz 3 $g_0 = 2$, Satz 4A schließt $(2,2,0)$ und $(2,0,2)$ aus, und eine vollständige exakte Aufzählung über alle 12 eindeutigen Farbe-0-Lösungen und alle 840 ungeordneten Basen von $\mathbb{F}_2^4$ für Farbe 1 und Farbe 2 schließt $(2, 1, 1)$ aus.
4. **Kontrolle an nicht ausgearteten Außenmodellen (hergeleitet und nachgerechnet):** Vier explizite $G = H \otimes U$-Außenmodelle **M1–M4** über $\mathbb{F}_2$ wurden konstruiert, darunter **M1** ($m = 4, t = 1$) mit **$r_\Theta = 1 > 0$**, $\dim N_Z = 2 = 2 r_\Theta$ und nichttrivialem Normalgraphen, **M2** ($m = 3, t = 1$) mit **$\dim N_Z = 1 > 0$ bei $\sigma_2 = 0$**, **M3** ($m = 6, t = 2, K = 2$) mit **$\sigma_0 = 0, k_0 = 1, \dim Z_0^{\mathrm{ker}} = 1, \dim N_Z = 1 > 0$ zugleich**, sowie **M4** ($m = 6, t = 2, K = 1$) mit $K < t$, $g_0 = 3 > 2k_0$, nichttrivialem Normalgraphen und $N_Z \neq 0$. Alle übernommenen und neuen Sätze halten jeder direkten Kontrolle auf M1–M4 stand.

---

## 1. Übernommene Grundlagen und Bezeichnungen

Alle Rahmenannahmen des festen Fano-Zweigs 28/36 ($\delta = g = 10$, $t = 5$, $e = 0$, $m = 13$, $r_0 + r_1 + r_2 = 13$, $d_j = 13 - r_j$, $g_0 + g_1 + g_2 = 10$, $g_j \ge 2k_j$, $G = G_0 \oplus G_1 \oplus G_2 = H \otimes U$ direkt, $H \otimes K_j \subseteq G_j$, $q$-Regel, Ausgabebasis $\{c_t\}_{t \in T_j}$ von $W_j$ der Dimension $d_j + g_j$ mit $N \otimes Y_j \subseteq W_j$) sind **übernommen** aus `chatgpt-3213-rand25-normalzeilen.md`, `chatgpt-3213-ausgabequotient.md` und `chatgpt-3213-zweig-28-36.md` in der gegengelesenen Fassung von `opus-gegenlesung-zweig-28-36.md` (mit Hilfsfakten **(H1)** $e_2 \otimes z = \sum_{t \in T_j} \beta_t(z) c_t$ und **(H2)** $\ker(\pi_H|_{W_j}) = N \otimes Y_j$ sowie den Präzisierungen **P1–P6**).

Ebenfalls **übernommen** (in der gegengelesenen Fassung von `opus-gegenlesung-zweig-28-36.md`) sind:

- **Satz 1 (übernommen):** $d_j \ge t + 2k_j$ für jede Farbe $j$, mit Schlupf $\sigma_j := d_j - (t + 2k_j) \ge 0$ und $\sum_j \sigma_j = 2m - 3t - 2K = 11 - 2K$.
- **Satz 1B (übernommen, mit P2, P3):** Bei $\sigma_j = 0$ gelten Punkte 1–5 **ohne** die Voraussetzungen $K = t$ und $g_j = 2k_j$: insbesondere $\pi_H(X'_j) = H \otimes K_j$, $Z_j^{\mathrm{half}} = W_j^{\mathrm{half}}$, $N_X = N \otimes \ker \Phi$, $N_Z = N_0 \oplus N_1 \oplus N_2$ direkt, $G_j = G^{(0)} \oplus G^{(1)} \oplus G^{(2)}$ direkt (mit $G^{(a)} := \pi_H(V_a)$) und $Y_j = W_j^{\mathrm{half}} \oplus y^{(j)}(H, K_j)$.
- **Satz 1C (übernommen, mit P4):** Bei $\sigma_j = 0$ und $K = t$ gilt $u_z = 0$ und $T_j(A_H, z) \in N \otimes W_j^{\mathrm{half}}$ für alle $z \in Z_j^{\mathrm{ker}}$ und $A_H \in L_H$.
- **Satz 2 (übernommen, mit P5):** Für jede Farbe $i$ in jedem der 48 Profile (ohne $K = t$ und ohne $g_i = 2k_i$) gilt $\dim(y^{(i)}(H, K_i) \cap W_i^{\mathrm{half}}) \le r_\Theta \le \sigma_i$, und $(N_0 \oplus N_1 \oplus N_2) \oplus \Phi_0(Q) \oplus \Phi_1(Q) \subseteq N_Z$ direkt, insbesondere $\dim N_Z \ge 2 r_\Theta$.

Für den vorliegenden Auftrag setzen wir $c := t - K = 5 - K \in \{1, 2, 3\}$, $h_j := g_j - 2k_j \ge 0$ ($\sum_j h_j = 2c$), $\operatorname{spare}_j := \dim(R_j / p_j(U)) = r_j + k_j - t$ und $E_j := \dim(p_i(U) \oplus p_k(U)) = 2t - K + k_j = 10 - K + k_j \le d_j$. Wegen $U = K_0 \oplus K_1 \oplus K_2 \oplus L$ hat ein gewähltes Komplement $L$ die Dimension $c = 5 - K$.

Aus `zweig-28-36-pruefer/profile.csv` und `opus-gegenlesung-zweig-28-36/profilarithmetik.py` ist **nachgerechnet** (`verify_k4.py`, Abschnitt 1): Von den 220 kanonischen Ausgabeprofilen $(r_j, k_j, g_j)$ überstehen 154 den Satz 1; nach dem Ausschluss aller 5 verbliebenen $K = 5$-Profile verbleiben **16 offene Profile mit $K \le 4$** und genau **149 offene kanonische Ausgabeprofile**:

| $K$ | $c = 5 - K$ | $\sum \sigma_j$ | $\sum h_j$ | Offene Profil-IDs | Offene Ausgabeprofile |
|---:|---:|---:|---:|---|---:|
| 4 | 1 | 3 | 2 | 25, 28, 30, 32, 33, 34, 35, 38, 39 (9 Profile) | 48 |
| 3 | 2 | 5 | 4 | 40, 42, 43, 44, 45 (5 Profile) | 69 |
| 2 | 3 | 7 | 6 | 46, 47 (2 Profile) | 32 |
| **Gesamt** | | | | **16 Profile** | **149** |

---

## 2. Ansatz 1: Normalgraph-Entkopplung, verallgemeinerter Satz 1C und Schritt A/B

### 2.1 Wegfall der Normalgraph-Hürde auf $K_i$-Eingaben (hergeleitet)

In `opus-gegenlesung-zweig-28-36.md` (Präzisierung P6 und Teil 2, Punkt 2) wurde die Vermutung aufgestellt, dass bei $K \le 4$ die Normalgraphen $\Gamma_m : G_m \to N \otimes R_m$ das Haupthindernis für eine Übertragung von Schritt A bilden, weil Gruppe $c_0$ über ihren Normalgraphen fremde Richtungen in ihr eigenes $R_{c_0}$ schicken könnte. Auf Eingaben aus $K_i$ tritt dieser Effekt jedoch **nie** auf:

**Lemma 1 (Normalgraph-Entkopplung auf $K_i$, hergeleitet).** *In jedem der 48 Profile (beliebiges $K \le t$, beliebiges $g_m \ge 2k_m$, beliebige Normalgraphen in $W_m$) sei $u \in K_i$, $A_H \in L_H$ und $B = \xi_c \otimes u$ ($c \in \{0, 1, 2\}$). Dann gilt für jede der beiden anderen Gruppen $m \neq i$:*
$$\pi_H\big(T_m(A_H, q_m(B))\big) = 0 \qquad \text{und daher} \qquad T_m(A_H, q_m(B)) \in N \otimes Y_m.$$
*Insbesondere gibt Gruppe $m$ auf $(A_H, \xi_c \otimes u)$ identisch $0$ in ihr eigenes $R_m$ aus — ohne jeden Graphbudget-Term.*

*Herleitung:* Wegen $e = 0$ verschwinden alle Innenterme auf $B = \xi_c \otimes u$, sodass $T_{\mathrm{out}}(A_H, B) = (A_H \xi_c) \otimes u \in H \otimes K_i \subseteq G_i$. Weil $G = G_0 \oplus G_1 \oplus G_2$ direkt ist und die $H$-Ausgabe von Gruppe $m$ in $G_m$ liegt, folgt $\pi_H(T_m(A_H, q_m(B))) = \pi_{G_m}((A_H \xi_c) \otimes u) = 0$ für jedes $m \neq i$. Nach **(H2)** (übernommen) ist $\ker(\pi_H|_{W_m}) = N \otimes Y_m$. Damit liegt die gesamte Ausgabe von Gruppe $m$ bereits in $N \otimes Y_m$ und hat keinen Anteil in $N \otimes R_m$. $\square$

### 2.2 Nullprojektions-Schranke (hergeleitet)

**Lemma 2 (Nullprojektions-Schranke, hergeleitet).** *Für jede Farbe $j$ mit Schlupf $\sigma_j \ge 0$ definiere $U_j^0 := \{u \in U : \pi_{G_j}(H \otimes u) = 0\}$. Es gilt $K_i \oplus K_k \subseteq U_j^0$ und:*
$$\dim U_j^0 - (K - k_j) \le \sigma_j, \qquad \text{insbesondere} \qquad 2 g_j \ge (t - K) + k_j - \sigma_j.$$

*Herleitung:* Für jedes $u \in U_j^0$ und $A_H \in L_H^{(j)}$ liefert die Eingabe $B = \xi_k \otimes u$ in Gruppe $j$ die Eingabe $q_j(B) = p_i(u)$ (bzw. $p_k(u)$ je nach Paarungskonvention) und den $H$-Anteil $\pi_{G_j}((A_H \xi_k) \otimes u) = 0$, also $p_i(u) \in Z_j^{\mathrm{half}}$. Damit liegt $W_j^{\mathrm{half}} + p_i(U_j^0)$ in $Z_j^{\mathrm{half}}$. Es gilt $\dim W_j^{\mathrm{half}} = t$ und $\dim p_i(U_j^0) = \dim U_j^0 - k_i$ (da $K_i = \ker p_i \subseteq U_j^0$). Ein Element $p_i(u)$ ($u \in U_j^0$) liegt genau dann in $W_j^{\mathrm{half}}$, wenn es ein $u' \in U$ mit $p_i(u) = p_i(u') + p_k(u')$ gibt, also wegen $R_i \cap R_k = 0$ genau dann, wenn $u' \in K_k$ und $u - u' \in K_i$, d. h. $u \in K_i \oplus K_k$. Der Schnitt $W_j^{\mathrm{half}} \cap p_i(U_j^0) = p_i(K_k)$ hat Dimension $k_k$. Folglich gilt:
$$\dim Z_j^{\mathrm{half}} \ge t + \dim U_j^0 - k_i - k_k = t + \dim U_j^0 - (K - k_j).$$
Mit Satz 1, Schritt 4 (übernommen: $\dim Z_j^{\mathrm{half}} - t \le \sigma_j$) folgt $\dim U_j^0 - (K - k_j) \le \sigma_j$. Da $U_j^0$ der Kern der linearen Abbildung $u \mapsto (\pi_{G_j}(e_0 \otimes u), \pi_{G_j}(e_1 \otimes u)) \in G_j \oplus G_j$ ist, gilt $\dim U_j^0 \ge t - 2g_j$, woraus die zweite Ungleichung folgt. $\square$

### 2.3 Verallgemeinerter Satz 1C für Schlupf-0-Farben bei $K < t$ (hergeleitet)

Sei $\sigma_j = 0$ bei $K < t$ ($c = t - K \ge 1$) und $U = K_j \oplus (K_i \oplus K_k) \oplus L$ ($\dim L = c$). Nach Satz 1B(1)–(4) (übernommen) ist $b : W_j^{\mathrm{half}} \twoheadrightarrow N_0 \oplus N_1 \oplus N_2$ surjektiv und $G_j = G^{(0)} \oplus G^{(1)} \oplus G^{(2)}$ direkt. Für jedes $z \in Z_j^{\mathrm{ker}} := p_k(K_i) \oplus p_i(K_k) \subseteq W_j^{\mathrm{half}}$ liegt $x(z) \in N_X = N \otimes \ker \Phi \subseteq N \otimes W_j^{\mathrm{half}}$, also existiert ein eindeutiges $\tilde{u}_z = u_z + z'_z + \ell_z \in U$ ($u_z \in K_j$, $z'_z \in K_i \oplus K_k$, $\ell_z \in L$) mit $x(z) = e_2 \otimes q_j(\xi_j \otimes \tilde{u}_z)$.

Setze $Z_j^0 := \{z \in Z_j^{\mathrm{ker}} : \ell_z = 0\}$ und $B_j^0 := b(Z_j^0) \subseteq N_0 \oplus N_1 \oplus N_2$. Da $W_j^{\mathrm{half}} = K_j \oplus Z_j^{\mathrm{ker}} \oplus q_j(\xi_j \otimes L)$ und $K_j \subseteq \ker b$ gilt, hat $b(Z_j^{\mathrm{ker}})$ in $N_0 \oplus N_1 \oplus N_2$ Kodimension $r_L := \dim(b(q_j(\xi_j \otimes L)) / (b(q_j(\xi_j \otimes L)) \cap b(Z_j^{\mathrm{ker}})))$, während $\ell : Z_j^{\mathrm{ker}} \to L$ über einen Quotienten von $b(Z_j^{\mathrm{ker}})$ faktorisiert, dessen Bilddimension $d_L$ wegen $d_L + r_L \le \dim L = c$ die exakte Schranke $\operatorname{codim}_{N_0 \oplus N_1 \oplus N_2}(B_j^0) = d_L + r_L \le c$ ergibt (hergeleitet).

Im Fall $K = 4$ ($c = 1$) ist $B_j^0$ entweder ganz $N_0 \oplus N_1 \oplus N_2$ (dann liefert die unveränderte Rechnung aus Satz 1C sogar $u_z = 0$ auf $Z_j^0$) oder eine Hyperebene $\ker(\psi_0, \psi_1, \psi_2)$: Für mindestens zwei der drei Indizes $a \in \{0, 1, 2\}$ oder durch Restriktion auf $\ker \psi_a \subseteq N_a$ verschwindet $F_{a, v}$ auf einer Hyperebene von $N_a$, und auf der einzigen verbleibenden Koordinate $\psi(b(z)) \in \mathbb{F}_2$ sowie dem eindimensionalen Anteil $\ell_z \in L$ entstehen modulo $N \otimes W_j^{\mathrm{half}}$ höchstens 2 Richtungen in $H \otimes K_j$, also (hergeleitet):
$$\dim\big(T_j(L_H, Z_j^{\mathrm{ker}}) \bmod (N \otimes W_j^{\mathrm{half}})\big) \le \min(2, 2k_j).$$

### 2.4 Warum Ansatz 1 an allen 16 Profilen scheitert (nachgerechnet)

In `verify_k4.py` (Abschnitt 2) wird exakt nachgerechnet: **Selbst unter der optimistischen Annahme $\mathrm{cap} = 0$** (also der vollen $K = 5$-Starrheit aus Satz 1C ohne jeden Fehlerterm auf $Z_j^{\mathrm{ker}}$ für jede Schlupf-0-Empfängerfarbe) schließt der verallgemeinerte Schritt A/B **0 von 16 Profilen** aus, und Lemma 2 schließt **0 von 149 Ausgabeprofilen** aus. Der Grund ist je $K$-Stufe arithmetisch festgenagelt:

- **$K = 4$ ($\sum \sigma_j = 3$):** Genau zwei Profile haben zwei Schlupf-0-Farben — ID 30 ($\sigma = (0, 0, 3)$, $r = (4, 4, 5)$, $k = (2, 2, 0)$) und ID 32 ($\sigma = (0, 3, 0)$, $r = (2, 5, 6)$, $k = (3, 0, 1)$). Bei beiden hat die dritte Farbe $c_0$ gerade $k_{c_0} = 0$ und $r_{c_0} = 5$, sodass $\operatorname{spare}_{c_0} = r_{c_0} + k_{c_0} - 5 = 0$ (Schritt A trivial erfüllt) und $5 + 2k_{c_0} - \sigma_{c_0} = 2 \le 6 = E_{c_0}$ (Schritt B trivial erfüllt). Die fünf Profile mit einer Schlupf-0-Farbe (ID 28, 33, 34, 35, 38) und die beiden ohne Schlupf-0-Farbe (ID 25, 39) haben keinen zweiten Schlupf-0-Empfänger.
- **$K = 3$ ($\sum \sigma_j = 5$):** Nur ID 43 und ID 44 haben eine Schlupf-0-Farbe; ID 40, 42, 45 haben gar keine.
- **$K = 2$ ($\sum \sigma_j = 7$):** ID 46 und ID 47 haben keine Schlupf-0-Farbe und überall $\operatorname{spare}_j = 0$ ($R_j = p_j(U)$).

Ansatz 1 ist damit erschöpft und in `versuche/V-2836-k4-halbschnitt-starrheit.md` festgehalten.

---

## 3. Ansatz 2: Ausgangsraum-Starrheit auf $G_j$ und $W_{\mathrm{col}}^{(j)}$

Statt nur den zweidimensionalen Halbschnitt $L_H^{(j)}$ auf Normalkomponenten auszuwerten, untersucht Ansatz 2 die direkte Wirkung der Halbschnitt- und Vollschnitt-Operatoren auf den Ausgangsraum $G_j$ selbst.

### 3.1 Satz 3: Schlupf-0-$G_j$-Struktursatz über $\mathbb{F}_2$ (hergeleitet)

**Satz 3 (hergeleitet).** *Sei $j \in \{0, 1, 2\}$ eine Farbe mit Schlupf $\sigma_j = 0$ (beliebiges $K \le t$, beliebiges $g_j \ge 2k_j$; setze $c := t - K$ und $h_j := g_j - 2k_j$). Nach Satz 1B(1),(4) (übernommen) gilt $\pi_H(X'_j) = H \otimes K_j$ und $G_j = G^{(0)} \oplus G^{(1)} \oplus G^{(2)}$ direkt, mit Projektionen $\pi_a : G_j \to G^{(a)}$ ($a \in \{0, 1, 2\}$) und Dimensionen $g_a := \dim G^{(a)}$. Für die drei Richtungen $v_0 = e_0, v_1 = e_1, v_2 = e_0 + e_1 \in H \setminus \{0\}$ sei $A_H^{(v_a)} \in L_H^{(j)}$ die Matrix mit $A_H^{(v_a)} \xi_j = 0$, $A_H^{(v_a)} \xi_i = A_H^{(v_a)} \xi_k = v_a$, welche $V_a$ annulliert und auf $U_0(v_a) := V_b \oplus V_c$ ($\{a, b, c\} = \{0, 1, 2\}$) als Identität wirkt, und $\Psi_{v_a} : Y_j \to G_j$, $\Psi_{v_a}(z) := \pi_H(T_j(A_H^{(v_a)}, z))$. Dann gilt:*

1. *$\operatorname{im}(\Psi_{v_a}) = (G^{(b)} \oplus G^{(c)}) \cap ((H \otimes K_j) + G^{(a)}) = G^{(b)} \oplus G^{(c)}$ für jedes $a \in \{0, 1, 2\}$.*
2. *Für jedes $a \in \{0, 1, 2\}$ gilt $g_a \le k_j$, und daher:*
   $$g_j \le 3 k_j \qquad \text{(äquivalent } h_j \le k_j \text{)}.$$
3. *Mit $s_a := \dim\big(\pi_{G_j}(v_a \otimes U) / (v_a \otimes K_j)\big) \le c$ gilt $s_a \ge c + h_j - g_a$ für alle $a \in \{0, 1, 2\}$ (insbesondere $g_a \ge h_j$ und $k_j \ge c$).*
4. *($\mathbb{F}_2$-Schubfach bei $k_j = 1, c = 1$:) Ist $\sigma_j = 0$, $k_j = 1$ und $c = t - K = 1$, so ist $h_j = 1$ ($g_j = 3$) über $\mathbb{F}_2$ unmöglich. Es folgt zwingend **$g_j = 2$** ($h_j = 0$) sowie $\dim \pi_{G_j}(H \otimes u_*) = 1$ für ein erzeugendes $u_*$ von $L$.*

*Herleitung:*
- *Zu 1:* Zerlege $W_j = U_0(v_a) \oplus (X'_j \oplus V_a)$. Ein Vektor $w = w_0 + w_1 \in W_j$ ($w_0 \in U_0(v_a)$, $w_1 \in X'_j \oplus V_a$) liegt nach **(H2)** genau dann in $N \otimes Y_j$, wenn $\pi_H(w_0) = \pi_H(w_1)$. Nach **(H1)** liefert $w = e_2 \otimes z$ gerade $w_0 = T_j(A_H^{(v_a)}, z)$, also $\operatorname{im}(\Psi_{v_a}) = \pi_H(U_0(v_a)) \cap \pi_H(X'_j \oplus V_a) = (G^{(b)} \oplus G^{(c)}) \cap ((H \otimes K_j) + G^{(a)})$. Da $G_j = G^{(0)} \oplus G^{(1)} \oplus G^{(2)}$ direkt ist, besteht dieser Schnitt genau aus $\{(\pi_b + \pi_c)(x) : x \in H \otimes K_j\}$.
- *Zu 2:* Für jedes $u \in K_j$ liefert $B = \xi_i \otimes u$ in Gruppe $j$ den $H$-Anteil $\Psi_{v_a}(q_j(B)) = \pi_{G_j}(v_a \otimes u) = v_a \otimes u \in \operatorname{im}(\Psi_{v_a}) \subseteq G^{(b)} \oplus G^{(c)}$, also $\pi_a(v_a \otimes u) = 0$. Setzt man $p_0(u) := \pi_0(e_1 \otimes u)$, $p_1(u) := \pi_1(e_0 \otimes u)$ und $p_2(u) := \pi_2(e_0 \otimes u)$ ($u \in K_j$), so folgt wegen $\pi_2((e_0 + e_1) \otimes u) = 0$ auch $\pi_2(e_1 \otimes u) = p_2(u)$. Jedes $x = e_0 \otimes u_0 + e_1 \otimes u_1 \in H \otimes K_j$ hat in $G^{(0)} \oplus G^{(1)} \oplus G^{(2)}$ die Komponenten $(p_0(u_1), p_1(u_0), p_2(u_0 + u_1))$. Da $u_0$ und $u_0 + u_1$ unabhängig ganz $K_j$ durchlaufen, gilt $\operatorname{im}(\Psi_{v_0}) = \operatorname{im}(p_1) \oplus \operatorname{im}(p_2)$ und analog für $v_1, v_2$. Wegen $G_j = \pi_{G_j}(H \otimes U) = \pi_{G_j}(v_0 \otimes U) + \pi_{G_j}(v_1 \otimes U) \subseteq \operatorname{im}(\Psi_{v_0}) + \operatorname{im}(\Psi_{v_1}) = \operatorname{im}(p_0) \oplus \operatorname{im}(p_1) \oplus \operatorname{im}(p_2) \subseteq G_j$ folgt $G^{(a)} = \operatorname{im}(p_a)$ und $\operatorname{im}(\Psi_{v_a}) = G^{(b)} \oplus G^{(c)}$. Damit ist $g_a = \operatorname{rk}(p_a) \le k_j$, also $g_j = g_0 + g_1 + g_2 \le 3k_j$.
- *Zu 3:* Auf $p_i(U) \oplus p_k(U) \subseteq Y_j$ hat $\Psi_{v_a}$ das Bild $\pi_{G_j}(v_a \otimes U)$ der Dimension $k_j + s_a$, und die Kodimension von $p_i(U) \oplus p_k(U)$ in $Y_j$ beträgt bei $\sigma_j = 0$ genau $d_j - E_j = (t + 2k_j) - (2t - K + k_j) = k_j - c$ (was $k_j \ge c$ erzwingt). Also gilt $2k_j + h_j - g_a = g_j - g_a = \dim \operatorname{im}(\Psi_{v_a}) \le (k_j + s_a) + (k_j - c)$, mithin $s_a \ge c + h_j - g_a$. Da $s_a \le c$, folgt $g_a \ge h_j$.
- *Zu 4:* Für beliebiges $u \in L$ gilt $\pi_{G_j}(v_a \otimes u) \in \operatorname{im}(\Psi_{v_a}) = G^{(b)} \oplus G^{(c)}$ und $\sum_{a=0}^2 \pi_{G_j}(v_a \otimes u) = 0$. Es gibt daher $\alpha_0(u), \alpha_1(u), \alpha_2(u) \in K_j$ mit
  $$\pi_{G_j}(e_0 \otimes u) = (0, p_1(\alpha_1(u)), p_2(\alpha_2(u))), \quad \pi_{G_j}(e_1 \otimes u) = (p_0(\alpha_0(u)), 0, p_2(\alpha_2(u))), \quad \pi_{G_j}((e_0+e_1) \otimes u) = (p_0(\alpha_0(u)), p_1(\alpha_1(u)), 0).$$
  Wäre nun $k_j = 1, c = 1$ ($L = \operatorname{span}\{u_*\}$) und $h_j = 1$ ($g_j = 3$), so folgte aus $1 = h_j \le g_a \le k_j = 1$ sofort $g_0 = g_1 = g_2 = 1$ (also alle $p_a$ injektiv) und nach Punkt 3 $s_0 = s_1 = s_2 = 1$. Die Bedingung $s_0 = 1$ bedeutet $\pi_{G_j}(e_0 \otimes u_*) \notin e_0 \otimes K_j$, also $\alpha_1(u_*) \neq \alpha_2(u_*)$; analog geben $s_1 = 1$ und $s_2 = 1$ die Bedingungen $\alpha_0(u_*) \neq \alpha_2(u_*)$ und $\alpha_0(u_*) \neq \alpha_1(u_*)$. Drei paarweise verschiedene Elemente in $K_j \cong \mathbb{F}_2$ existieren nicht. Also ist $h_j = 0$ ($g_j = 2$), $(g_0, g_1, g_2)$ ist eine Permutation von $(0, 1, 1)$ (etwa $g_0 = 0, g_1 = g_2 = 1$), was $s_0 = 1$, $s_1 = s_2 = 0$ und damit $\dim \pi_{G_j}(H \otimes u_*) = 1$ erzwingt. $\square$

### 3.2 Satz 4A und Satz 4B: Spaltenraum $W_{\mathrm{col}}^{(j)}$, Links-Rang und Rang-1-Schranke (hergeleitet)

Für eine **beliebige** Farbe $j$ (beliebiges $\sigma_j \ge 0$, beliebiges $K \le t$, beliebiges $g_j$) betrachte die $H$-Ausgabe-Bilinearabbildung $F_j : L_H \times Y_j \to G_j$, $F_j(A_H, z) := \pi_H(T_j(A_H, z)) = \sum_{t \in T_j} \alpha_t(A_H) \beta_t(z) h_t$ ($h_t := \pi_H(c_t) \in G_j$), sowie ihren vollen Rechtskern:
$$Z_j^{\mathrm{all}} := \{z \in Y_j : F_j(L_H, z) = 0\}, \qquad z_j := \dim Z_j^{\mathrm{all}}.$$
Definiere die lineare Abbildung $M_j : \mathbb{F}^{T_j} \to \mathbb{F}^5 \otimes G_j$ mit Spalten $v_t := (1, \alpha_t(A_1), \dots, \alpha_t(A_4)) \otimes h_t$ (für eine Basis $A_1, \dots, A_4$ von $L_H$) und ihren Spaltenraum $W_{\mathrm{col}}^{(j)} := \operatorname{im}(M_j)$ sowie den Schnittraum $S_j := \{(0, F_j(\cdot, z)) : z \in Y_j\} \subseteq \{0\} \times (L_H^* \otimes G_j)$ der Dimension $d_j - z_j$.

**Satz 4A (Links-Rang-Schranke, über jedem Körper $\mathbb{F}$, hergeleitet).** *Es gilt $\ker(M_j) = \beta(Z_j^{\mathrm{all}})$, also $\dim W_{\mathrm{col}}^{(j)} = r_j^{\mathrm{col}} := d_j + g_j - z_j$. Ist $g_j > 0$, so genügt der Links-Rang $\operatorname{rk}_{\mathrm{left}}(F_j) := \dim\{F_j(A_H, \cdot) : A_H \in L_H\}$ der Schranke:*
$$\operatorname{rk}_{\mathrm{left}}(F_j) \le d_j + g_j - z_j - 1.$$
*Insbesondere ist jedes Ausgabeprofil mit einer Farbe $j$ der Daten **$c = t - K = 1$, $k_j = 0$, $g_j = 2$ und $d_j = E_j = 2t - K$** über jedem Körper unmöglich.*

*Herleitung:* Liegt $x \in \ker(M_j)$, so gibt Zeile 0 die Gleichung $\sum_{t \in T_j} x_t h_t = 0$, also $\sum_{t \in T_j} x_t c_t \in \ker(\pi_H|_{W_j}) = N \otimes Y_j$ nach **(H2)**. Nach **(H1)** existiert ein eindeutiges $z \in Y_j$ mit $x = \beta(z)$, und die Zeilen 1–4 besagen $F_j(L_H, z) = 0$, also $z \in Z_j^{\mathrm{all}}$. Die Umkehrung folgt direkt aus **(H1)**. Mithin ist $\dim \ker(M_j) = z_j$ und $r := \dim W_{\mathrm{col}}^{(j)} = |T_j| - z_j = d_j + g_j - z_j$.

Wähle nun eine Basis $v_{t_1}, \dots, v_{t_r}$ von $W_{\mathrm{col}}^{(j)}$ aus den Spalten von $M_j$ und setze $H : \mathbb{F}^r \to G_j$, $c \mapsto \sum_{s=1}^r c_s h_{t_s}$. Da $\operatorname{im}(H) = G_j$ Dimension $g_j$ hat, besitzt $\ker(H)$ Dimension $r - g_j = d_j - z_j = \dim S_j$, sodass $c \mapsto \sum_{s=1}^r c_s v_{t_s}$ einen Isomorphismus $\ker(H) \xrightarrow{\sim} S_j$ liefert. Für eine Basis $b^{(1)}, \dots, b^{(d_j - z_j)}$ von $\ker(H)$ betrachte die lineare Abbildung
$$\Lambda : \mathbb{F}^r \longrightarrow G_j^{d_j - z_j}, \qquad (\gamma_1, \dots, \gamma_r) \longmapsto \Big(\sum_{s=1}^r \gamma_s b^{(1)}_s h_{t_s}, \dots, \sum_{s=1}^r \gamma_s b^{(d_j - z_j)}_s h_{t_s}\Big).$$
Jedes $A_H \in L_H$ liefert das Tupel $(F_j(A_H, z_1), \dots, F_j(A_H, z_{d_j - z_j})) = \Lambda(\alpha_{t_1}(A_H), \dots, \alpha_{t_r}(A_H)) \in \operatorname{im}(\Lambda)$, also $\operatorname{rk}_{\mathrm{left}}(F_j) \le \operatorname{rk}(\Lambda)$. Andererseits liegt wegen $b^{(q)} \in \ker(H)$ der Einsvektor $\mathbf{1} = (1, \dots, 1) \in \mathbb{F}^r$ im Kern von $\Lambda$, sodass $\operatorname{rk}(\Lambda) \le r - 1 = d_j + g_j - z_j - 1$.

Im Spezialfall $c = 1, k_j = 0, g_j = 2, d_j = E_j$ gilt $Y_j = p_i(U) \oplus p_k(U)$ und $U = (K_i \oplus K_k) \oplus \operatorname{span}\{u_*\}$. Für $z = p_i(u_1) + p_k(u_2) \in Y_j$ gilt $F_j(A_H, z) = \pi_{G_j}((A_H \xi_i) \otimes u_1 + (A_H \xi_k) \otimes u_2)$ (bis auf Vertauschung von $i, k$ je nach Paarungskonvention). Da $\pi_{G_j}(H \otimes (K_i \oplus K_k)) = 0$ und $\pi_{G_j}(H \otimes u_*) = G_j$ (Dimension 2) gilt, ist $Z_j^{\mathrm{all}} = p_i(K_k) \oplus p_k(K_i)$ von Dimension $z_j = K$, also $d_j - z_j = 2$ und $r_j^{\mathrm{col}} - 1 = 2 + 2 - 1 = 3$. Andererseits bestimmen $F_j(A_H, p_i(u_*)) = \pi_{G_j}((A_H \xi_i) \otimes u_*)$ und $F_j(A_H, p_k(u_*)) = \pi_{G_j}((A_H \xi_k) \otimes u_*)$ sowohl $A_H \xi_i$ als auch $A_H \xi_k$ eindeutig, also $\operatorname{rk}_{\mathrm{left}}(F_j) = 4 > 3$. Widerspruch. $\square$

**Satz 4B ($\mathbb{F}_2$-Rang-1-Schranke auf $W_{\mathrm{col}}^{(j)}$, hergeleitet).** *Über $\mathbb{F}_2$ spannen die Rang-1-Elemente von $S_j$ (also Vektoren $z \in Y_j$ mit $\dim F_j(L_H, z) = 1$) einen Unterraum von $S_j$ der Dimension mindestens $d_j + g_j - z_j - (2^{g_j} - 1)$ auf.*

*Herleitung:* In der Basis $v_{t_1}, \dots, v_{t_r}$ von $W_{\mathrm{col}}^{(j)}$ ist jedes $h_{t_s} \in G_j \setminus \{0\}$. Zerlegt man $\{1, \dots, r\}$ nach den $u \le |G_j \setminus \{0\}| = 2^{g_j} - 1$ auftretenden Werten von $h_{t_s}$, so liefern die Differenzen innerhalb jeder Klasse genau $r - u \ge r - (2^{g_j} - 1)$ linear unabhängige Gewichts-2-Vektoren $e_a + e_b \in \ker(H)$ ($h_{t_a} = h_{t_b}$). Deren Bilder unter dem Isomorphismus $\ker(H) \xrightarrow{\sim} S_j$ sind linear unabhängige Rang-1-Matrizen $v_{t_a} + v_{t_b} = (0, \alpha_{t_a} + \alpha_{t_b}) \otimes h_{t_a} \in S_j$. $\square$

### 3.3 Anwendung auf die 149 offenen Ausgabeprofile (nachgerechnet)

Die exakte Auswertung von Satz 3 und Satz 4A auf allen 149 offenen kanonischen Ausgabeprofilen mit $K \le 4$ (`verify_k4.py`, Abschnitt 3) ergibt **12 ausgeschlossene Ausgabeprofile** (137 bleiben offen):

| Profil-ID | $K$ | $(r_0, k_0), (r_1, k_1), (r_2, k_2)$ | $\sigma$ | Offen vorher | Ausgeschlossen | Regel | Ausgeschlossene Ausgabeprofile $(r_j, k_j, g_j)$ |
|---:|---:|---|---|---:|---:|---|---|
| 32 | 4 | (2,3), (5,0), (6,1) | (0, 3, 0) | 6 | 3 | Satz 3 ($k_2=1, \sigma_2=0 \Rightarrow g_2=2$) | ((2,3,6),(5,0,0),(6,1,4)), ((2,3,6),(5,0,1),(6,1,3)), ((2,3,7),(5,0,0),(6,1,3)) |
| 34 | 4 | (3,2), (4,1), (6,1) | (1, 2, 0) | 6 | 3 | Satz 3 ($k_2=1, \sigma_2=0 \Rightarrow g_2=2$) | ((3,2,4),(4,1,2),(6,1,4)), ((3,2,4),(4,1,3),(6,1,3)), ((3,2,5),(4,1,2),(6,1,3)) |
| 38 | 4 | (2,3), (4,1), (7,0) | (0, 2, 1) | 6 | 1 | Satz 4A ($c=1, k_2=0, g_2=2, d_2=E_2$) | ((2,3,6),(4,1,2),(7,0,2)) |
| 39 | 4 | (3,2), (3,2), (7,0) | (1, 1, 1) | 4 | 1 | Satz 4A ($c=1, k_2=0, g_2=2, d_2=E_2$) | ((3,2,4),(3,2,4),(7,0,2)) |
| 43 | 3 | (4,1), (4,2), (5,0) | (2, 0, 3) | 15 | 3 | Satz 3 ($g_1 \le 3k_1 = 6$) | ((4,1,2),(4,2,7),(5,0,1)), ((4,1,2),(4,2,8),(5,0,0)), ((4,1,3),(4,2,7),(5,0,0)) |
| 44 | 3 | (2,3), (5,0), (6,0) | (0, 3, 2) | 15 | 1 | Satz 3 ($g_0 \le 3k_0 = 9$) | ((2,3,10),(5,0,0),(6,0,0)) |
| übrige 10 IDs | 2–4 | | | 97 | 0 | — | — |
| **Gesamt** | | | | **149** | **12** | **10 Satz 3 + 2 Satz 4A** | **137 Ausgabeprofile offen, 16 Gesamtprofile offen** |

### 3.4 Exakter Ausschluss des Miniaturfalls $m = 5, t = 2$ (hergeleitet und nachgerechnet)

Um zu testen, ob ein kleines $K < t$-Bausteinmodell existiert (aus dessen direkten Summen mit `m = 3 (8/7)` und `constructZ` sich sofort explizite 36-Term-Außenmodelle für alle sieben Profile mit $K \in \{2, 3\}$ bauen ließen), wurde der kleinste Fall mit $m < 3t$ vollständig untersucht (`verify_k4.py`, Abschnitt 4):

- **$K = 0$ (hergeleitet):** $d_j \ge E_j = 2t - K + k_j = 4$ ergibt $\sum d_j \ge 12 > 10 = 2m$ — unmöglich.
- **$K = 2$ (übernommen + hergeleitet):** $\sum(t + 2k_j) = 10 = 2m$ erzwingt $\sigma = (0, 0, 0)$; der übernommene Schritt A/B bei $K = t$ erzwingt $k_j \le \sigma_j = 0$ für alle $j$, im Widerspruch zu $K = 2$.
- **$K = 1$ (hergeleitet und nachgerechnet):** Bis auf Permutation bleibt eindeutig $r = (1, 2, 2)$, $k = (1, 0, 0)$, $d = (4, 3, 3)$, $\sigma = (0, 1, 1)$, $E = (4, 3, 3)$.
  1. Satz 3 auf Farbe 0 ($\sigma_0 = 0, k_0 = 1, c = 1$) schließt $g_0 = 4$ und $g_0 = 3$ aus und erzwingt $g_0 = 2$ sowie (bis auf die transitive $\mathrm{GL}_2(\mathbb{F}_2)$-Wirkung auf $H$) eine eindeutige Projektion $\pi_{G_0}(H \otimes u_*)$ der Dimension 1 (hergeleitet).
  2. Satz 4A auf Farbe 1 bzw. Farbe 2 ($c = 1, k_j = 0, g_j = 2, d_j = E_j = 3$) schließt $(g_0, g_1, g_2) = (2, 2, 0)$ und $(2, 0, 2)$ aus (hergeleitet).
  3. Im einzig verbleibenden Ausgabeprofil $(2, 1, 1)$ gibt es für Farbe 0 (6 Terme) nach vollständiger exakter Aufzählung genau **12 eindeutige Lösungen** (8 mit $N_Z = 0$, 4 mit $N_Z = 1$; der Unterfall $r \neq 0$ ist leer). Für alle 12 Farbe-0-Lösungen, alle 6 Paare linear unabhängiger Funktionale $(\lambda_1, \lambda_2)$ auf $H$, alle 16 Normalgraph-Paare $(\gamma_1, \gamma_2) \in R_1 \times R_2$ und alle 840 ungeordneten Basen von $\mathbb{F}_2^4$ für Farbe 1 bzw. Farbe 2 existieren 12 Farbe-1-Treffer und 48 Farbe-2-Treffer, aber **0 gemeinsame Treffer** (nachgerechnet).

Damit existiert über $\mathbb{F}_2$ **kein Außenmodell mit $m = 5, t = 2$**. Der Grund des Scheiterns bei $(2, 1, 1)$ ist aufschlussreich: Der 2-dimensionale Raum $y^{(0)}(H, K_0)$ muss $p_1(u_*) \equiv p_2(u_*) \pmod{W_0^{\mathrm{half}}}$ überdecken, zwingt also auf $u_0$-Eingaben mindestens eine der beiden anderen Farben, auf ihrem $Z_j^{\mathrm{all}}$-Vektor eine Komponente aus $u_*$ zu annullieren — und die beiden Bedingungen an Farbe 1 und Farbe 2 schließen einander paarweise aus.

---

## 4. Diagnose je $K$-Stufe: Woran beide Ansätze hängen

Da nach Abbruchregel (höchstens zwei Ansätze) keines der 16 Profile mit $K \le 4$ vollständig geleert ist, fasst diese Tabelle die exakte Hürde jeder $K$-Stufe zusammen:

- **$K = 4$ (9 Profile: ID 25, 28, 30, 32, 33, 34, 35, 38, 39; $\sum \sigma_j = 3, \sum h_j = 2$):**
  - *ID 25, 39 ($\sigma = (1, 1, 1)$):* Keine Schlupf-0-Farbe; Satz 1B/1C und Satz 3 greifen nicht. Satz 4A streicht bei ID 39 nur $g_2 = 2$ (3 von 4 Ausgabeprofilen bleiben offen).
  - *ID 28, 33, 34, 35, 38 (eine Schlupf-0-Farbe):* Die beiden verbleibenden Schlüpfe addieren sich zu 3 und decken alle Spare-Quotienten in Ansatz 1 ab. Satz 3 halbiert ID 34 (erzwingt $g_2 = 2$), Satz 4A streicht $g_2 = 2$ bei ID 38. Bei ID 28, 33, 35 hat die Schlupf-0-Farbe $k_j \ge 2 \ge \sum h_m$, sodass $h_j \le k_j$ stets erfüllt ist.
  - *ID 30 ($\sigma = (0, 0, 3)$) und ID 32 ($\sigma = (0, 3, 0)$):* Die dritte Farbe hat $k_{c_0} = 0, r_{c_0} = 5$, sodass Schritt A ($\operatorname{spare}_{c_0} = 0$) und Schritt B ($0 \le 3$) in Ansatz 1 leerlaufen. In ID 32 erzwingt Satz 3 zwar $g_2 = 2$ (wie im Miniaturfall $m = 5, t = 2, K = 1$), aber anders als dort hat Farbe 1 in ID 32 zwei Spare-Spalten ($d_1 - E_1 = 2$, nicht $0$), sodass Satz 4A/4B auf $g_1 = 2$ nicht mehr anschlagen. In ID 30 haben beide Schlupf-0-Farben $k_j = 2$ und $d_j - E_j = 1$.
- **$K = 3$ (5 Profile: ID 40, 42, 43, 44, 45; $\sum \sigma_j = 5, \sum h_j = 4$):**
  - *ID 40, 42, 45:* Keine Schlupf-0-Farbe.
  - *ID 43, 44:* Eine Schlupf-0-Farbe mit $k_j \in \{2, 3\}$; Satz 3 streicht $g_1 \in \{7, 8\}$ bei ID 43 (3 von 15) und $g_0 = 10$ bei ID 44 (1 von 15). Wegen $c = 2$ lässt $g_j = 2$ bei $k_j = 0, d_j = E_j$ zwei eindimensionale Projektionen auf $L$ zu ($\dim S_j = 4$, $r_j^{\mathrm{col}} - 1 = 5 \ge 4$), sodass Satz 4A kein Ausgabeprofil mehr ausschließt.
- **$K = 2$ (2 Profile: ID 46, 47; $\sum \sigma_j = 7, \sum h_j = 6$):**
  - Keine Schlupf-0-Farbe ($\sigma = (1, 3, 3)$ bzw. $(2, 2, 3)$), und überall $\operatorname{spare}_j = 0$ ($d_j = E_j$ für alle drei Farben). Schritt A ist leer, Satz 3 greift nicht, und wegen $c = 3$ ist $d_j - z_j \ge 4$, sodass Satz 4A kein Ausgabeprofil ausschließt (alle $16 + 16 = 32$ Ausgabeprofile bleiben offen).

Was für ein Weiterkommen fehlt (vermutet): Wie der Miniaturfall $m = 5, t = 2, K = 1$ zeigt, liegen jenseits einfärbiger $G_j$- und $W_{\mathrm{col}}^{(j)}$-Schranken noch **dreifarbige Normalkopplungen** über die $u_*$-Anteile von $y^{(j)}(H, K_j)$ sowie die bisher ungenutzten **28 Innenterme $T_{\mathrm{in}}$** des Zweigs 28/36.

---

## 5. Kontrolle an nicht ausgearteten Außenmodellen (hergeleitet und nachgerechnet)

In `opus-gegenlesung-zweig-28-36.md` (Teil 2, Punkt 3) wurde darauf hingewiesen, dass alle bisherigen Kontrollmodelle bei Schlupf 0 stets $N_Z = 0$ und in Satz 2 stets $r_\Theta = 0$ hatten. Für die Kontrolle der übernommenen und neuen Sätze wurden vier explizite $G = H \otimes U$-Außenmodelle über $\mathbb{F}_2$ konstruiert und in `verify_k4.py` (Abschnitt 5) vollständig auf allen Brent-Gleichungen ($L_N \times B$ und $L_H \times (\mathbb{F}_2^2 \otimes U)$) sowie allen Teilraum-Identitäten nachgerechnet:

| Modell | $(m, t, K)$ | $r$, $k$, $g$, $\sigma$ | Nicht ausgeartete Merkmale | Kontrollierte Sätze (alle nachgerechnet) |
|---|---|---|---|---|
| **M1** | $(4, 1, 0)$ | $r=(1,2,1)$, $k=(0,0,0)$, $g=(1,1,0)$, $\sigma=(2,1,2)$ | Farbe 0: **$r_\Theta = 1 > 0$**, **$\dim N_Z = 2 = 2 r_\Theta$** (scharf in Satz 2); Farbe 1: **nichttrivialer Normalgraph**; Farbe 2: $\dim N_Z = 1$ | Satz 1, Satz 2 (nicht ausgeartet!), Lemma 1, Lemma 2, Satz 4A (scharf: $3 \le 3$ und $2 \le 2$), Satz 4B (scharf: $3 \ge 3$ und $2 \ge 2$) |
| **M2** | $(3, 1, 1)$ | $r=(0,1,2)$, $k=(1,0,0)$, $g=(2,0,0)$, $\sigma=(0,1,0)$ | `constructZ`-Variante mit **$\dim N_Z = \dim N_1 = 1 > 0$ bei $\sigma_2 = 0$** | Satz 1, Satz 1B(2) (mit $N_Z \neq 0$!), Satz 1C, Satz 2, Lemma 1, Lemma 2, Satz 3, Satz 4A/4B |
| **M3** | $(6, 2, 2)$ | $r=(2,1,3)$, $k=(1,1,0)$, $g=(2,2,0)$, $\sigma=(0,1,1)$ | Direkte Summe `constructZ` + permutiertes M2; Farbe 0 hat **$\sigma_0 = 0, k_0 = 1, \dim Z_0^{\mathrm{ker}} = 1$ und $\dim N_Z = 1 > 0$ zugleich** | Satz 1B(2), Satz 1C (nicht ausgeartet!), Satz 2, Lemma 1, Lemma 2, Satz 3, Satz 4A/4B (scharf: $4 \le 4, 2 \ge 2$) |
| **M4** | $(6, 2, 1)$ | $r=(1,2,3)$, $k=(1,0,0)$, $g=(3,1,0)$, $\sigma=(1,2,1)$ | Direkte Summe `constructZ` + `m=3 (8/7)`; **$K < t$**, **$g_0 = 3 > 2k_0$** ($h_0 = 1$), **nichttrivialer Normalgraph** in Farbe 1, $\dim N_Z = 1$ in Farbe 2 | Satz 1, Satz 2, Lemma 1 (auf $K_0$ trotz Normalgraph in Farbe 1!), Lemma 2, Satz 4A/4B |

---

## 6. Kontrolle: Wo $\mathbb{F}_2$ gebraucht wird

Entsprechend der Präzisierung aus `opus-gegenlesung-zweig-28-36.md` (übernommen): Über $|F| \ge 3$ erzwingt die Zählung den dreifarbigen Zweig nicht mehr (und über $|F| \ge 3$ existiert ein 64er für $\langle 3, 2, 13 \rangle$). Für die neuen Aussagen dieses Berichts trennt die Kontrolle sauber zwischen körperunabhängigen und $\mathbb{F}_2$-spezifischen Schritten:

| Aussage | $\mathbb{F}_2$ gebraucht? | Genaue Stelle / Gegenbeispiel über $\mathbb{F}_3$ |
|---|---|---|
| Eintritt in den dreifarbigen Zweig (Eingänge, übernommen) | **ja** | Über $|F| \ge 3$ erzwingt die Zählung den dreifarbigen Zweig nicht mehr. |
| Lemma 1 (Normalgraph-Entkopplung auf $K_i$) & Lemma 2 (Nullprojektions-Schranke) | **nein** | Benutzen nur $e = 0$, Direktheit von $G = \bigoplus G_j$, **(H2)** und Satz 1 (alle körperunabhängig). |
| **Satz 3**, Punkte 1–3 ($g_j \le 3k_j$) | **ja** | Nutzt die genau $|\mathbb{P}^1(\mathbb{F}_2)| = 3$ Klassen $G^{(0)} \oplus G^{(1)} \oplus G^{(2)}$; über $\mathbb{F}_q$ schwächt sich die Schranke auf $g_j \le (q + 1)k_j$ ab. |
| **Satz 3**, Punkt 4 ($k_j = 1, c = 1, \sigma_j = 0 \Rightarrow h_j = 0$) | **ja** | Nutzt $|K_j| = |\mathbb{F}_2| = 2 < 3$. Über $\mathbb{F}_3$ besitzt $K_j \cong \mathbb{F}_3$ drei paarweise verschiedene Skalare $(0, 1, 2)$, sodass $\alpha_1 \neq \alpha_2, \alpha_0 \neq \alpha_2, \alpha_0 \neq \alpha_1$ lösbar ist (nachgerechnet in `verify_k4.py`, Abschnitt 6a). |
| **Satz 4A** ($\operatorname{rk}_{\mathrm{left}}(F_j) \le d_j + g_j - z_j - 1$ und Ausschluss von ID 38, 39 bei $g_2 = 2$) | **nein** | Gilt über jedem Körper unter den Rahmenannahmen des dreifarbigen Zweigs (weil $\Lambda(\mathbf{1}) = 0$ körperunabhängig ist). |
| **Satz 4B** (Rang-1-Spann $\ge r_j^{\mathrm{col}} - (2^{g_j} - 1)$) | **ja** | Nutzt $|G_j \setminus \{0\}| = 2^{g_j} - 1$ (bei $g_j = 2$: $3 < 4$). Über $\mathbb{F}_3$ liefern 4 Rang-1-Matrizen mit paarweise nicht proportionalen $h_t \in \mathbb{F}_3^2$ (Links-Rang 3) einen 2-dimensionalen Raum $S = \ker(H)$ ohne jede Rang-1-Matrix (nachgerechnet in `verify_k4.py`, Abschnitt 6b). |
| Exakter Ausschluss von $m = 5, t = 2, K = 1$ | **ja** | Nutzt Satz 3 (insbesondere Punkt 4 über $\mathbb{F}_2$) und die endliche $\mathbb{F}_2$-Aufzählung über $(2, 1, 1)$. |
