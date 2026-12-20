Außerhalb der Stufen, ungeprüft, kein Status.

# Fester Fano-Zweig 28/36: Globale Dimensionsbilanzen der Außengruppen und des inneren Resttensors

Auftragsnummer: `antigravity-ungesaettigte-profile`. Lesestand: `main` (`e07d1b6`). Grundlagen (übernommen): `chatgpt-3213-rand25-normalzeilen.md`, `chatgpt-3213-ausgabequotient.md`, `chatgpt-3213-zweig-28-36.md` sowie die Profildatei `zweig-28-36-pruefer/profile.csv`. Begleitprogramm und Ausgabe: `antigravity-ungesaettigte-profile/verify_28_36.py` und `antigravity-ungesaettigte-profile/verify_28_36.out`.

| Gegenstand | Ergebnis | Belegart | Reichweite |
|---|---|---|---|
| **Ansatz 1 — Satz 1 (Halbschnitt-Bilanz):** In jedem Außenmodell des Zweigs 28/36 gilt für jede Farbe $j \in \{1,2,3\}$ die Ungleichung $d_j \ge 5 + 2k_j$ (äquivalent $r_j + 2k_j \le 8$). | **Trägt:** leert **27 der 48** Breiten-/Kernprofile (19 von 24 bei $K=5$, 7 von 16 bei $K=4$, 1 von 6 bei $K=3$, 0 von 2 bei $K=2$) und **66 der 220** Ausgabeprofile $(r_j,k_j,g_j)$. Darunter fallen alle fünf Profile ID 0–4 aus `zweig-28-36`. | hergeleitet; alle 48/220 Profile und explizite Vergleichsmodelle nachgerechnet | Alle 48 Profile von 28/36 ($\delta = g = 10, t = 5, e = 0$); allgemeiner $d_j \ge t + 2k_j$ bei $G = H \otimes U$ |
| **Ansatz 1 — Satz 1B (Starrheit bei Schlupf 0):** Bei $d_j = t + 2k_j$ und $g_j = 2k_j$ zerfallen $N_Z = N_0 \oplus N_1 \oplus N_2$ und $G_j = \pi_H(V_0) \oplus \pi_H(V_1) \oplus \pi_H(V_2)$; bei $K=t$ gilt $T_j(A_H,z) \equiv e_2 \otimes y^{(j)}_{A_H\xi_j, u_z} \pmod{N \otimes W_j^{\mathrm{half}}}$ mit $\dim\{u_z\} \le \lfloor 2(t-k_j)/3 \rfloor$. | **Trägt im Spielzeugtest, hängt bei $m=13$:** schließt das geteilte-Helfer-Modell $m=5, t=2, r=(1,1,3), k=(1,1,0)$ aus, leert aber keines der fünf verbleibenden $K=5$-Profile (ID 5, 9, 12, 19, 23; bei ID 19 scharfe Gleichheit $2 \le 2$). | hergeleitet; Spielzeugtest und alle fünf $K=5$-Restprofile nachgerechnet | Farben mit Schlupf 0 und $g_j = 2k_j$ |
| **Ansatz 2 — Sätze 2A/2B (ganzer innerer Resttensor):** In jedem Modell von 28/36 gilt exakt $\dim S_H = 26$, also $\dim(\Pi_{\mathrm{in}}/S_H) = 2$ und $\dim(S_N/(S_N \cap S_H)) \le 2$; der Dualcode $S_H^\perp \subset \Pi_{\mathrm{in}}^*$ hat Minimalgewicht $\ge 3$ und Trägergröße $\ge 5$ (höchstens 23 Basisprodukte in $S_H$). | **Hängt als Gesamtausschluss:** das Nebenklassenbudget über $\mathbb{F}_2$ ($15 \cdot 2 = 30 > 28$) schließt ohne äußere Rang-1-Schranke für $S_H$ nichts aus; abstrakt existieren passende Kodimension-2-Räume bereits in vier Strassen-Blöcken. | hergeleitet; Shitov-Schranken, 4×Strassen-Beispiel und $m=13$-Teilmodelle nachgerechnet | Alle 48 Profile von 28/36 |
| **F₂-Kontrolle** | Benannt: Ansatz 1 nutzt $\mathbb{F}_2$ am Eintritt in den dreifarbigen Fano-Zweig ($|\mathbb{P}^1(\mathbb{F}_2)| = 3$); Ansatz 2 zusätzlich im Nebenklassenbudget ($|L_H^*\setminus\{0\}|=15$, $|\Pi_{\mathrm{in}}/S_H \setminus \{0\}|=3$). Über $|F|\ge 3$ umgeht ein 64er den dreifarbigen Zweig. | hergeleitet | Geltungsgrenze beider Ansätze |

---

## 1. Übernommene Daten des Zweigs 28/36

**Übernommen** (aus `chatgpt-3213-rand25-normalzeilen.md` §§1, 4; `chatgpt-3213-ausgabequotient.md` §§1, 3; `chatgpt-3213-zweig-28-36.md` §1):

- Für $\langle 3,2,13 \rangle$ über $\mathbb{F}_2$ zerfällt ein hypothetischer 64er im Zweig 28/36 ($\delta = 10, g = 10, t = 5, e = 0, s = \dim U^* = 5$) in $36 = 26 + 10$ Außenterme und $r = 28$ Innenterme: $T_{\mathrm{Brent}} = T_{\mathrm{out}} + T_{\mathrm{in}}$.
- Der Spaltenraum zerfällt exakt als $Y = R_1 \oplus R_2 \oplus R_3$ mit $r_j = \dim R_j$, $r_1 + r_2 + r_3 = 13$ und $Y_j = \bigoplus_{i \neq j} R_i$, $d_j = \dim Y_j = 13 - r_j$, $d_1 + d_2 + d_3 = 26$.
- Die Normalzeile $L_N$ hat über $\mathbb{F}_2$ genau die drei von null verschiedenen Linearformen $\xi_1, \xi_2, \xi_3$ mit $\xi_1 + \xi_2 + \xi_3 = 0$. Jede Außengruppe $T_j$ ($j \in \{1,2,3\}$) trägt auf $L_N$ die Form $\xi_j$; die zugehörige Rechtsprojektion $q_j : \mathbb{F}_2^2 \otimes Y \to Y_j$ erfüllt für $i \neq j$ die Regel $q_j(\xi_i \otimes y) = p_i(y)$ (und damit $q_j(\xi_j \otimes y) = p_i(y) + p_k(y)$ mit $\{i,j,k\} = \{1,2,3\}$).
- $U \subseteq Y$ hat Dimension $t = 5$, $K_j = U \cap Y_j = \ker(p_j|_U)$ hat Dimension $k_j$, die Summe $\bigoplus_j K_j \subseteq U$ ist direkt mit $K = k_1 + k_2 + k_3 \in \{2,3,4,5\}$.
- Die inneren Ausgabeprojektionen $G_j = \pi_H(W_j)$ der Gruppenausgaberäume $W_j = \operatorname{span}\{c_t : t \in T_j\}$ erfüllen $G = G_1 \oplus G_2 \oplus G_3 = H \otimes U$ mit $g_j = \dim G_j$, $g_1 + g_2 + g_3 = 10$ und $H \otimes K_j \subseteq G_j$ (also $g_j \ge 2k_j$). Jede Gruppe hat exakt $|T_j| = d_j + g_j$ Terme, deren Ausgaben $\{c_t : t \in T_j\}$ eine Basis von $W_j$ bilden. Dabei gilt $N \otimes Y_j \subseteq W_j$ und $\ker(\pi_H|_{W_j}) = N \otimes Y_j$.
- Wegen $e = 0$ verschwinden alle 28 Innenterme auf $L_N \times (\mathbb{F}_2^2 \otimes Y)$ und auf $L_H \times (\mathbb{F}_2^2 \otimes U)$. Auf beiden Schnitten liefert $T_{\mathrm{out}}$ die volle Brent-Multiplikation (einschließlich Normalzeilentilgung).
- Die bisherigen Filter ($5 - k_j \le r_j \le 13 - 3k_j$, $2 \le K \le 5$) lassen bis auf Farbpermutation genau 48 Breiten-/Kernprofile $(r_j, k_j)$ und 220 Ausgabeprofile $(r_j, k_j, g_j)$ offen (`zweig-28-36-pruefer/profile.csv`).

---

## 2. Ansatz 1: Halbschnitt-Dimensionsbilanz der Außengruppen (trägt)

### 2.1 Satz 1: Die Schranke $d_j \ge 5 + 2k_j$ (hergeleitet)

Fixiere eine Farbe $j \in \{1,2,3\}$ und die beiden übrigen Farben $i, k$. Betrachte den zweidimensionalen linken Halbschnitt
$$L_H^{(j)} := \{ A_H \in L_H : A_H \xi_j = 0 \}$$
(bei $A_N = 0$) mit einer Basis $A_H^{(0)}, A_H^{(1)}$. Zerlege die Termmenge $T_j$ in
$$I_j := \{ t \in T_j : \alpha_t(A) = 0 \text{ für alle } A \text{ mit } A\xi_j = 0 \}, \qquad T_j \setminus I_j,$$
und setze $X'_j := \operatorname{span}\{c_t : t \in I_j\}$, $Z'_j := \operatorname{span}\{c_t : t \in T_j \setminus I_j\}$. Da $\{c_t : t \in T_j\}$ eine Basis von $W_j$ ist, gilt $W_j = X'_j \oplus Z'_j$. Setze zudem
$$N_X := X'_j \cap (N \otimes Y_j), \qquad N_Z := Z'_j \cap (N \otimes Y_j).$$

**Schritt 1 (Einschluss in $X'_j$).** Für jedes $u \in K_j$ gilt $p_j(u) = 0$, also $q_i(\xi_j \otimes u) = q_k(\xi_j \otimes u) = 0$ und $q_j(\xi_j \otimes u) = u$. Da $u \in U$ ist, verschwinden alle Innenterme auf $\xi_j \otimes u$, sodass Gruppe $j$ allein $T_j(A, u) = (A\xi_j) \otimes u$ für alle $A$ berechnet. Für $A\xi_j = 0$ verschwindet $\sum_{t \in T_j} \alpha_t(A)\beta_t(u) c_t$; aus der linearen Unabhängigkeit von $\{c_t\}$ folgt $\beta_t(u) = 0$ für alle $t \notin I_j$ und alle $u \in K_j$. Damit liegt $T_j(A, u) = (A\xi_j)\otimes u$ für alle $A$ in $X'_j$, also $(H \otimes K_j) \oplus (N \otimes K_j) \subseteq X'_j$. Da $\ker(\pi_H|_{X'_j}) = X'_j \cap \ker(\pi_H|_{W_j}) = N_X$, liefert der Rangsatz
$$\dim N_X = |I_j| - \dim \pi_H(X'_j) \le |I_j| - 2k_j.$$

**Schritt 2 (Surjektivität von $\pi_H|_{Z'_j}$).** Für beliebiges $A_H \in L_H^{(j)}$ (mit $A_N = 0$) verschwinden alle $t \in I_j$, sodass $T_j(A_H, B) \in Z'_j$ für jedes $B$. Setzt man $B = \xi_i \otimes u$ ($u \in U$), so gilt $T_{\mathrm{out}}^H(A_H, \xi_i \otimes u) = (A_H \xi_i) \otimes u \in G = G_1 \oplus G_2 \oplus G_3$. Weil die Summe direkt ist, folgt $\pi_H(T_j(A_H, \xi_i \otimes u)) = \pi_{G_j}((A_H \xi_i)\otimes u)$. Da $\xi_i, \xi_j$ linear unabhängig sind, durchläuft $A_H \xi_i$ ganz $H$, wenn $A_H$ den Raum $L_H^{(j)}$ durchläuft. Zusammen mit $u \in U$ spannt $(A_H\xi_i)\otimes u$ ganz $H \otimes U = G$ auf, also $\pi_H(Z'_j) = G_j$. Der Rangsatz auf $\pi_H|_{Z'_j}$ liefert
$$\Delta_j := \dim N_Z = \dim Z'_j - \dim G_j = (d_j + g_j - |I_j|) - g_j = d_j - |I_j|.$$
(Hier geht $G = H \otimes U$ wesentlich ein; für Modelle mit $G \supsetneq H \otimes U$ verbleibt ein Zusatzterm $g_j - \dim \pi_H(Z'_j) \ge 0$.)

**Schritt 3 (Halbschnitt-Kern $Z_j^{\mathrm{half}}$).** Definiere
$$Z_j^{\mathrm{half}} := \{ z \in Y_j : T_j^H(A_H, z) = 0 \text{ für alle } A_H \in L_H^{(j)} \}.$$
Für jedes $u \in U$ und jedes $A_H \in L_H^{(j)}$ ist $A_H(\xi_j \otimes u) = (A_H \xi_j)\otimes u = 0$. Da $T_{\mathrm{in}}$ auf $\mathbb{F}_2^2 \otimes U$ verschwindet und $G = G_1 \oplus G_2 \oplus G_3$ direkt ist, verschwindet jeder einzelne Gruppensummand in $G_m$, insbesondere $T_j^H(A_H, q_j(\xi_j \otimes u)) = 0$. Somit liegt der Bildraum
$$W_j^{\mathrm{half}} := \{ q_j(\xi_j \otimes u) : u \in U \} = \{ p_i(u) + p_k(u) : u \in U \} \subseteq Y_j$$
vollständig in $Z_j^{\mathrm{half}}$. Die Abbildung $u \mapsto p_i(u) + p_k(u)$ ist auf $U$ injektiv: aus $p_i(u) + p_k(u) = 0$ in $R_i \oplus R_k$ folgt $p_i(u) = p_k(u) = 0$, also $u \in K_i \cap K_k = \{0\}$ wegen der Direktheit von $K_1, K_2, K_3$. Daher gilt
$$\dim Z_j^{\mathrm{half}} \ge \dim W_j^{\mathrm{half}} = \dim U = t = 5.$$

**Schritt 4 (Abbruch des $|I_j|$-Terms über die Halbschnitt-Abbildung $\Phi$).** Definiere die lineare Abbildung
$$\Phi : Z_j^{\mathrm{half}} \longrightarrow N_Z \oplus N_Z, \qquad z \longmapsto \big(\Phi_0(z), \Phi_1(z)\big) := \big(T_j(A_H^{(0)}, z), \; T_j(A_H^{(1)}, z)\big).$$
Sie ist wohldefiniert, weil für $z \in Z_j^{\mathrm{half}}$ und $A_H \in L_H^{(j)}$ einerseits $T_j(A_H, z) \in Z'_j$ (alle $t \in I_j$ verschwinden) und andererseits $\pi_H(T_j(A_H, z)) = 0$ gilt, also $T_j(A_H, z) \in Z'_j \cap \ker(\pi_H|_{W_j}) = N_Z$.

Zerlege $T_j \setminus I_j$ in $S_0 := \{ t \in T_j \setminus I_j : \alpha_t(A_H^{(0)}) \neq 0 \}$ und $S_1 := (T_j \setminus I_j) \setminus S_0$, und setze $U_0 := \operatorname{span}\{c_t : t \in S_0\}$, $U_1 := \operatorname{span}\{c_t : t \in S_1\}$ (so $Z'_j = U_0 \oplus U_1$).
- Es gilt $\operatorname{im}(\Phi_0) \subseteq N_Z \cap U_0$.
- Für $z \in \ker(\Phi_0)$ folgt aus der linearen Unabhängigkeit von $\{c_t : t \in S_0\}$ und $\alpha_t(A_H^{(0)}) \neq 0$, dass $\beta_t(z) = 0$ für alle $t \in S_0$. Daher liegt $\Phi_1(z) = \sum_{t \in S_1} \alpha_t(A_H^{(1)})\beta_t(z)c_t$ in $N_Z \cap U_1$.
- Weil $U_0 \cap U_1 = \{0\}$ ist, summieren $(N_Z \cap U_0) \oplus (N_Z \cap U_1) \subseteq N_Z$ direkt, und die exakte Sequenz $0 \to \ker \Phi \to \ker \Phi_0 \xrightarrow{\Phi_1} \Phi_1(\ker \Phi_0) \to 0$ liefert
$$\operatorname{rk}(\Phi) = \dim \operatorname{im}(\Phi_0) + \dim \Phi_1(\ker \Phi_0) \le \dim(N_Z \cap U_0) + \dim(N_Z \cap U_1) \le \dim N_Z = \Delta_j = d_j - |I_j|.$$
- Ferner hat jedes $t \in S_1$ nach Definition von $I_j$ die Eigenschaft $\alpha_t(A_H^{(1)}) \neq 0$, sodass $z \in \ker \Phi$ genau $\beta_t(z) = 0$ für alle $t \in T_j \setminus I_j$ bedeutet. Auf $L_N \times Y_j$ ergibt die Normalzeilen-Identität $e_2 \otimes z = \sum_{t \in T_j} \beta_t(z) c_t = \sum_{t \in I_j} \beta_t(z) c_t \in X'_j \cap (N \otimes Y_j) = N_X$. Also ist $N \otimes \ker \Phi \subseteq N_X$, mithin
$$\dim(\ker \Phi) \le \dim N_X = |I_j| - \dim \pi_H(X'_j).$$

Addiert man beide Schranken, so hebt sich $|I_j|$ exakt weg:
$$t \le \dim Z_j^{\mathrm{half}} = \operatorname{rk}(\Phi) + \dim(\ker \Phi) \le (d_j - |I_j|) + (|I_j| - \dim \pi_H(X'_j)) = d_j - \dim \pi_H(X'_j) \le d_j - 2k_j.$$
Für den Zweig 28/36 ($t = 5$, $d_j = 13 - r_j$) lautet das Ergebnis:
$$5 + 2k_j \le d_j \qquad \Longleftrightarrow \qquad r_j + 2k_j \le 8 \qquad (j = 1, 2, 3).$$

### 2.2 Wirkung auf die 48 Profile und 220 Ausgabeprofile (nachgerechnet)

Aus `verify_28_36.py` (abgeglichen mit allen 48 Zeilen von `zweig-28-36-pruefer/profile.csv`):

| $K = \sum k_j$ | Profile gesamt | durch $d_j \ge 5 + 2k_j$ geleert | verbleibend |
|---:|---:|---:|---:|
| 5 | 24 | **19** | 5 (ID 5, 9, 12, 19, 23) |
| 4 | 16 | **7** (ID 24, 26, 27, 29, 31, 36, 37) | 9 |
| 3 | 6 | **1** (ID 41) | 5 |
| 2 | 2 | **0** | 2 |
| **Gesamt** | **48** | **27** | **21** |

- Insbesondere sind alle fünf Profile **ID 0–4**, auf denen `zweig-28-36` zuvor 77.442 Motivdatensätze geprüft hatte, vollständig ausgeschlossen.
- Auf den 220 Breiten-/Kern-/Ausgabeprofilen $(r_j, k_j, g_j)$ mit $\sum g_j = 10$ und $g_j \ge 2k_j$ entfallen **66** Profile (154 bleiben offen).
- **Alle fünf verbleibenden $K = 5$-Profile** haben denselben Gesamtschlupf $\sum_j (d_j - 5 - 2k_j) = 26 - 25 = 1$, also jeweils genau **zwei Farben mit Schlupf 0** und eine Farbe mit Schlupf 1:
  - ID 5: `((4,2),(4,2),(5,1))`, $d = (9,9,8)$, Schlupf $(0,0,1)$;
  - ID 9: `((2,3),(5,1),(6,1))`, $d = (11,8,7)$, Schlupf $(0,1,0)$;
  - ID 12: `((3,2),(4,2),(6,1))`, $d = (10,9,7)$, Schlupf $(1,0,0)$;
  - ID 19: `((2,3),(4,2),(7,0))`, $d = (11,9,6)$, Schlupf $(0,0,1)$;
  - ID 23: `((2,3),(3,2),(8,0))`, $d = (11,10,5)$, Schlupf $(0,1,0)$.

Alle Zwischenidentitäten von Satz 1 wurden zusätzlich an drei expliziten $G = H \otimes U$-Außenmodellen nachgerechnet (`m=3` Rang-15-Modell, `m=3` `constructZ`-Baustein, `m=6` disjunktes Zwei-Baustein-Modell; `verify_28_36.out` Abschnitt 3).

### 2.3 Satz 1B: Starrheit bei Schlupf 0 und Grenze von Ansatz 1 (hergeleitet / nachgerechnet)

Hat eine Farbe $j$ Schlupf 0 ($d_j = t + 2k_j$) und $g_j = 2k_j$ (bei $K = t$ stets erfüllt), so wird jede Ungleichung in Satz 1 zur Gleichung:
1. $Z_j^{\mathrm{half}} = W_j^{\mathrm{half}}$, $\pi_H(X'_j) = H \otimes K_j$, $N_X = N \otimes \ker \Phi$.
2. Zerlegt man $T_j \setminus I_j = S_{10} \sqcup S_{01} \sqcup S_{11}$ nach den drei von null verschiedenen Linearformen $\ell_t \in H^* \setminus \{0\}$ auf $L_H^{(j)}$ mit $V_a = \operatorname{span}\{c_t : t \in S_a\}$ ($Z'_j = V_0 \oplus V_1 \oplus V_2$) und $N_a := N_Z \cap V_a$, so liefert Gleichheit in $\dim(N_Z \cap U_0) + \dim(N_Z \cap U_1) = \dim N_Z$ für jede der drei Wahlen von $A_H^{(0)} \in L_H^{(j)} \setminus \{0\}$ die direkte Zerlegung $N_Z = N_0 \oplus N_1 \oplus N_2$.
3. Für jedes $z \in W_j^{\mathrm{half}}$ liegen $b_0(z)+b_2(z) \in N_Z$ und $b_1(z)+b_2(z) \in N_Z$, also $b_a(z) \in N_a$ und $b(z) = b_0(z)+b_1(z)+b_2(z) \in N_Z \subseteq N \otimes Y_j$, somit $x(z) = e_2 \otimes z - b(z) \in N_X$. Aus $\dim(N_X \oplus N_Z) = d_j - 2k_j = t = \dim W_j^{\mathrm{half}}$ folgt $N_X \oplus N_Z = N \otimes W_j^{\mathrm{half}}$.
4. Wegen $\ker(\pi_H|_{V_a}) = N_a$ gilt $\sum_{a=0}^2 \dim \pi_H(V_a) = |T_j \setminus I_j| - \dim N_Z = g_j$, also eine direkte Zerlegung $G_j = \pi_H(V_0) \oplus \pi_H(V_1) \oplus \pi_H(V_2)$.
5. Bezeichnet $v \otimes u + e_2 \otimes y^{(j)}_{v,u} \in Z'_j$ ($v \in H, u \in K_j$) die Gruppenausgabe auf $A_H \in L_H^{(j)}$, $A_H \xi_i = v$, $B = \xi_i \otimes u$, so projiziert $\pi_H \circ \pi_{X'}$ den Raum $N \otimes W_j^{\mathrm{half}}$ auf 0 und $e_2 \otimes y^{(j)}_{v,u}$ auf $v \otimes u$, also $Y_j = W_j^{\mathrm{half}} \oplus y^{(j)}_{e_0, K_j} \oplus y^{(j)}_{e_1, K_j}$.
6. **Normalübertragung bei $K = t$:** Für $z \in Z_j^{\ker} := p_k(K_i) \oplus p_i(K_k)$ gilt $T_j^H(A_H, z) = 0$ für alle $A_H \in L_H$. Zerlegt man $x(z) = e_2 \otimes u_z + e_2 \otimes z'$ mit $u_z \in K_j$ und $z' \in \ker \Phi \cap Z_j^{\ker}$, so haben die $I_j$-Beiträge bei $A_H \xi_j = w, A_H \xi_i = 0$ inneren Anteil $w \otimes u_z$. Wegen $T_j^H = 0$ muss der $Z'_j$-Anteil $\sum_a B_a(w, z)$ diesen exakt tilgen; aus der Direktheit $G_j = \bigoplus_a \pi_H(V_a)$ folgen:
   - $T_j(A_H, z) \equiv e_2 \otimes y^{(j)}_{A_H\xi_j, u_z} \pmod{N \otimes W_j^{\mathrm{half}}}$ für alle $A_H \in L_H$;
   - da jedes $B_a(w, z)$ nur von $b_a(z) \in N_a$ abhängt und jedes Komponentenpaar von $u \mapsto (p_0(u), p_1(u), p_2(u))$ auf $K_j$ injektiv ist (aus $p_a(u)=p_b(u)=0$ folgt $w \otimes u = 0$ für ein $w \neq 0$), genügt $s_j := \dim\{u_z : z \in Z_j^{\ker}\}$ den drei Ungleichungen $\dim N_a + \dim N_b \ge s_j$ ($a \neq b$), also
   $$s_j \le \left\lfloor \frac{2\Delta_j}{3} \right\rfloor \le \left\lfloor \frac{2(t - k_j)}{3} \right\rfloor.$$

**Wo Ansatz 1 trägt und wo er hängt (hergeleitet / nachgerechnet):**
- Im Spielzeugfall mit einem geteilten Helfer $m = 5, t = 2, K = 2, r = (1,1,3), k = (1,1,0)$ (alle drei Farben haben Schlupf 0) erzwingt Gruppe 0 als Sender in $R_2$ mindestens $\dim(R_2 / p_2(U)) = 1$ Dimension außerhalb $p_2(U)$, während Gruppe 1 als Empfänger nur $2 s_1 \le 2\lfloor 2/3 \rfloor = 0$ Dimensionen liefern kann: Widerspruch. (Das unkomprimierte Zwei-Baustein-Modell $m = 6, r = (1,1,4), k = (1,1,0)$ existiert dagegen explizit; nachgerechnet in `verify_28_36.py`.)
- Auf den **fünf verbleibenden $K = 5$-Profilen** bei $m = 13$ liefert die entsprechende Bedingung $r_k + k_k - 5 \le 2\min(k_i, \lfloor 2(5-k_j)/3 \rfloor)$ für kein Schlupf-0-Paar $(i,j)$ einen Widerspruch (`verify_28_36.out` Abschnitt 2): bei ID 19 steht mit $2 \le 2$ (und bei ID 23 mit $0 \le 0$) exakte Gleichheit, bei ID 5, 9, 12 bleibt Spielraum.
- Für die **16 verbleibenden Profile mit $K \le 4$** lässt Satz 1 positiven Schlupf (oder $g_j > 2k_j$) offen; dort bleiben zusätzlich die Wahl von $G_1, G_2, G_3$ modulo $H \otimes \bigoplus K_j$ und die Normalgraphen frei.

---

## 3. Ansatz 2: Globale Rang- und Dimensionsbilanz des ganzen inneren Resttensors (hängt)

### 3.1 Satz 2A: Exakter innerer Ausgabescheibenrang $\dim S_H = 26$ (hergeleitet)

Sei $T_{\mathrm{in}} = T_{\mathrm{Brent}} - T_{\mathrm{out}}$ der innere Resttensor auf $L_H \times (\mathbb{F}_2^2 \otimes Y)$. Weil $T_{\mathrm{in}}$ auf $\mathbb{F}_2^2 \otimes U$ verschwindet, faktorisiert er über $\overline{Y} = Y/U$ ($\dim \overline{Y} = 8$). Seine 28 inneren Rang-eins-Terme $p_s = \alpha_s \otimes \beta_s$ spannen einen Unterraum $\Pi_{\mathrm{in}} \subseteq L_H^* \otimes (\mathbb{F}_2^2 \otimes \overline{Y})^*$ auf. Da die Projektion von $T_{\mathrm{in}}$ nach $H \otimes \overline{Y}$ exakt $\langle 2,2,8 \rangle$ ist und der übernommene Shitov-Schnitt $\operatorname{rk}(\langle 2,2,8 \rangle) = 28$ erzwingt, sind $p_1, \dots, p_{28}$ linear unabhängig ($\dim \Pi_{\mathrm{in}} = 28$).

Sei $S_H := \{ \omega \circ T_{\mathrm{in}} : \omega \in (H \otimes Y)^* \} \subseteq \Pi_{\mathrm{in}}$ der Spann der 26 inneren Ausgabescheiben und $S_N := \{ \omega \circ T_{\mathrm{in}} : \omega \in (N \otimes Y)^* \} \subseteq \Pi_{\mathrm{in}}$ der Spann der 13 Normalzeilen-Scheiben.

**Behauptung (hergeleitet):** In jedem Modell des Zweigs 28/36 gilt $\dim S_H = 26$.

**Herleitung:** Sei $\omega = e_0^* \otimes y_0^* + e_1^* \otimes y_1^* \in (H \otimes Y)^*$ mit $\omega(T_{\mathrm{in}}(A_H, B)) = 0$ für alle $A_H \in L_H, B \in \mathbb{F}_2^2 \otimes Y$. Dann gilt $\omega(A_H B) = \sum_{m=1}^3 \omega_m(T_m^H(A_H, q_m(B)))$ mit $\omega_m = \omega|_{G_m}$. Für festes $j$, $i \neq j$ und $y \in R_i$ ergibt Einsetzen von $B = \xi_j \otimes y$ (hier gilt $q_j(\xi_j \otimes y) = y$, während $q_i = q_k = 0$):
$$\omega_j(T_j^H(A_H, y)) = \omega(A_H(\xi_j \otimes y)) = \langle A_0, \xi_j \rangle y_0^*(y) + \langle A_1, \xi_j \rangle y_1^*(y).$$
Da dies auf beiden Summanden von $Y_j = R_i \oplus R_k$ gilt, verschwindet $\omega_j(T_j^H(A_H, y))$ für alle $A_H \in L_H^{(j)}$ und alle $y \in Y_j$. Wählt man nun beliebiges $u \in U$, $v \in H$ und $A_H \in L_H^{(j)}$ mit $A_H \xi_i = v$, so folgt aus $T_j^H(A_H, q_j(\xi_i \otimes u)) = \pi_{G_j}(v \otimes u)$ die Gleichung $\omega_j(\pi_{G_j}(v \otimes u)) = 0$ für alle $v \in H, u \in U$. Weil $H \otimes U = G$ surjektiv auf $G_j$ projiziert, ist $\omega_j = 0$ für alle $j$, also $\omega|_G = 0$, damit $\omega(T_{\mathrm{out}}) = 0$, damit $\omega(A_H B) = 0$ für alle $A_H, B$, also $\omega = 0$.

**Folgerung (hergeleitet):** Es besteht stets die Kette
$$\Sigma_{\langle 2,2,8\rangle}\;(\dim 16) \;\subset\; S_H\;(\dim 26) \;\subseteq\; S_H + S_N \;\subseteq\; \Pi_{\mathrm{in}}\;(\dim 28),$$
also insbesondere $\dim(\Pi_{\mathrm{in}} / S_H) = 2$ und $\dim(S_N / (S_N \cap S_H)) \le 2$ (mindestens elf lineare Kombinationen der 13 normalen Restscheiben müssen bereits in $S_H$ liegen).

### 3.2 Satz 2B: Dualcode-Gewichtsschranken aus Shitov (hergeleitet / nachgerechnet)

In der Basis $\{p_1, \dots, p_{28}\}$ von $\Pi_{\mathrm{in}}$ bildet der Annullator $S_H^\perp \subset \Pi_{\mathrm{in}}^*$ einen zweidimensionalen binären linearen Code der Länge 28 im Dualcode von $\Sigma_{\langle 2,2,8\rangle}$, d. h. jede Form $\psi \in S_H^\perp$ erfüllt $\sum_{s=1}^{28} \psi(p_s)\,\pi_{\overline{H}}(C_s) = 0$ in $H \otimes \overline{Y}$.

- **Minimalgewicht $\ge 3$:** Hätte ein $\psi \in S_H^\perp \setminus \{0\}$ Gewicht $w \le 2$, so lägen die $w$ beteiligten Ausgabevektoren $\pi_{\overline{H}}(C_s)$ in einem Unterraum der Dimension $g' \le w - 1 \le 1$ (mit $t' = 0$). Quotientieren von $H \otimes \overline{Y}$ nach diesem Unterraum löscht $w$ Terme und liefert für den Quotienten von $\langle 2,2,8 \rangle$ höchstens $28 - w$ Terme; bei $w = 2$ widerspricht $2 \cdot 26 = 52 < 53 = 7\cdot 8 - 3\cdot 1 - 0$ der übernommenen Shitov-Schranke.
- **Trägergröße $\ge 5$:** Hat die Vereinigung der Träger aller $\psi \in S_H^\perp$ die Größe $m'$, so genügen die $m'$ zugehörigen Ausgabevektoren zwei unabhängigen Relationen, spannen also höchstens Dimension $g' \le m' - 2$ (mit $t' \le \lfloor g'/2 \rfloor$) auf. Quotientieren löscht $m'$ Terme; für $m' \le 4$ liefert Shitov $2(28 - 4) = 48 < 49 = 56 - 3\cdot 2 - 1$, Widerspruch (nachgerechnet in `verify_28_36.out` Abschnitt 4). Somit liegen höchstens $28 - 5 = 23$ der 28 inneren Basisprodukte $p_s$ in $S_H$.

### 3.3 Wo Ansatz 2 hängt (hergeleitet / nachgerechnet)

1. **Nebenklassenbudget über $\mathbb{F}_2$ reicht nicht:** Im Quotienten $\Pi_{\mathrm{in}} / S_H \cong \mathbb{F}_2^2$ (drei von null verschiedene Nebenklassen) trägt jede der 15 von null verschiedenen binären Linksformen $\alpha \in L_H^* \setminus \{0\}$ höchstens zwei unabhängige Dimensionen zu $\Pi_{\mathrm{in}} / R_0(S_H)$ bei (wobei $R_0(S_H)$ der Spann aller Rang-eins-Tensoren in $S_H$ ist). Anders als im Kodimension-1-Fall (27/37 in `chatgpt-3213-rand25-normalzeilen.md` §3) ist $15 \cdot 2 = 30 > 28$, sodass die Nebenklassenzählung allein ohne äußere Obergrenze für $\dim R_0(S_H)$ oder die Zahl aktiver Linksformen keinen Widerspruch erzwingt.
2. **Abstrakte Realisierbarkeit in $4 \times \text{Strassen}$:** Der Dualcode einer einzelnen Strassen-Zerlegung von $\langle 2,2,2 \rangle$ über $\mathbb{F}_2$ ist ein $[7,3]$-Code mit Gewichtsverteilung $(3,3,3,4,4,4,7)$. Wählt man in vier Strassen-Blöcken für $\langle 2,2,8 \rangle$ je ein Gewicht-3-Dualwort aus Block 1 und Block 2, so definiert deren gemeinsamer Kern einen 26-dimensionalen Raum $S_H \supset \Sigma_{\langle 2,2,8\rangle}$, der sämtliche Bedingungen aus Satz 2A und Satz 2B mit Dualgewichten $(3,3,6)$, Trägergröße 6 und 22 Basisprodukten in $S_H$ erfüllt (nachgerechnet in `verify_28_36.out` Abschnitt 4).
3. **Normalzeilenbedingung allein nicht widersprüchlich:** Die Folgerung $\dim(S_N/(S_N \cap S_H)) \le 2$ schließt für sich nicht aus; in allen drei $m=13$-Teilmodellen aus `chatgpt-3213-rand25-normalzeilen.md` §3 gilt sogar $S_N \subseteq S_H$ ($\dim S_H = \dim(S_H + S_N) = 26$, nachgerechnet in `verify_28_36.out` Abschnitt 3).

Ein globaler Ausschluss aus dem inneren Resttensor bräuchte daher eine Kopplung, die die konkrete Struktur von $S_H / \Sigma_{\langle 2,2,8\rangle}$ (zehn Scheiben, die über die drei Projektionen $q_1, q_2, q_3$ aus $T_{\mathrm{out}}$ entstehen) mit der Struktur minimaler 28-Term-Zerlegungen von $\langle 2,2,8 \rangle$ verschränkt.

---

## 4. Kontrolle: Wo $\mathbb{F}_2$ gebraucht wird (hergeleitet)

Über jedem Körper $F$ mit $|F| \ge 3$ existiert ein 64-Term-Verfahren für $\langle 3,2,13 \rangle$. Die beiden hier untersuchten Ansätze widersprechen dem aus klar benennbaren Gründen nicht:

- **In Ansatz 1 (Satz 1):** Die Herleitung von $d_j \ge t + 2k_j$ selbst benutzt nur lineare Algebra unter den Voraussetzungen des dreifarbigen Fano-Zweigs ($\xi_1 + \xi_2 + \xi_3 = 0$, exakte Außenspaltung $Y = R_1 \oplus R_2 \oplus R_3$, $G = G_1 \oplus G_2 \oplus G_3 = H \otimes U$, $e = 0$); unter diesen Voraussetzungen gälte sie über jedem Körper. **$\mathbb{F}_2$ wird entscheidend beim Eintritt in den festen Fano-Zweig 28/36 gebraucht:** nur über $\mathbb{F}_2$ besitzt die projektive Gerade $\mathbb{P}^1(\mathbb{F}_2)$ genau drei Punkte $\xi_1, \xi_2, \xi_3$, sodass jeder Außenterm zwangsläufig in eine der drei Gruppen fällt und die exakte Außenspaltung mit $26 + \delta$ Termen erzwingt. Über $|F| \ge 3$ gilt $|\mathbb{P}^1(F)| = |F| + 1 \ge 4$; ein 64er nutzt mindestens vier Normalrichtungen und liegt gar nicht im dreifarbigen Zweig. (Auch in Satz 1B gilt die abstrakte Zerlegung $N_Z = \bigoplus_{a \in \mathbb{P}^1(F)} N_a$ über jedem Körper, während die konkrete Dreiteilung $N_0 \oplus N_1 \oplus N_2$ die Kardinalität $|H^* \setminus \{0\}| = 3$ von $\mathbb{F}_2$ nutzt.)
- **In Ansatz 2 (Sätze 2A/2B und Nebenklassenbudget):** Satz 2A und die Shitov-Schranken in Satz 2B nutzen $\mathbb{F}_2$ ebenfalls über die dreifarbige Außenspaltung (Eintritt in 28/36). Im Nebenklassenbudget tritt $\mathbb{F}_2$ zusätzlich direkt auf: $|L_H^* \setminus \{0\}| = 15$ und $|\Pi_{\mathrm{in}}/S_H \setminus \{0\}| = 3$ (über $|F| \ge 3$ gibt es mindestens 40 projektive Linksrichtungen in $\mathbb{P}(L_H^*)$ und mindestens 4 projektive Nebenklassen).

---

## 5. Abbruch und verbleibender Stand

Nach der Abbruchregel endet die Untersuchung nach diesen beiden Ansätzen. Im Zweig 28/36 verbleiben nach Ansatz 1 noch **21 der 48 Breiten-/Kernprofile** (fünf mit $K=5$, neun mit $K=4$, fünf mit $K=3$, zwei mit $K=2$) beziehungsweise **154 der 220 Ausgabeprofile**. Für einen vollständigen Ausschluss von 28/36 wäre als Nächstes entweder eine Nutzung der Schlupf-0-Gleichungen aus Satz 1B in den fünf verbliebenen $K=5$-Profilen (insbesondere ID 19 mit $2 \le 2$) oder eine Kopplung der drei Projektionen $q_j$ an die Zerlegungsstruktur von $\langle 2,2,8 \rangle$ in Ansatz 2 erforderlich.
