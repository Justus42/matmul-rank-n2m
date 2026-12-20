Außerhalb der Stufen, ungeprüft, kein Status.

# Zweig 28/36: Vollständiger Ausschluss aller fünf verbleibenden Profile mit K = 5

Auftragsnummer: `antigravity-zweig-28-36-k5`. Lesestand: `main` (`df6ce8c`). Übernommene Grundlagen: `chatgpt-3213-rand25-normalzeilen.md`, `chatgpt-3213-ausgabequotient.md`, `chatgpt-3213-zweig-28-36.md`, `zweig-28-36-pruefer/profile.csv` sowie Satz 1 und Satz 1B aus `antigravity-ungesaettigte-profile.md`. Begleitprogramm, README und vollständige Ausgabe: `antigravity-zweig-28-36-k5/verify_k5.py`, `antigravity-zweig-28-36-k5/README.md` und `antigravity-zweig-28-36-k5/verify_k5.txt`.

| Gegenstand | Ergebnis | Belegart | Reichweite |
|---|---|---|---|
| **Satz 1C (Verschwinden von $u_z$ bei Schlupf 0):** Für jede Farbe $j$ mit Schlupf $\sigma_j = d_j - (t + 2k_j) = 0$ bei $K = t$ gilt $u_z = 0$ und $T_j(A_H, z) \in N \otimes W_j^{\mathrm{half}}$ für alle $A_H \in L_H$ und alle $z \in Z_j^{\ker}$ (verschärft $s_j \le \lfloor 2(t-k_j)/3 \rfloor$ aus dem übernommenen Satz 1B zu $s_j = 0$). | **Trägt (Schritt A):** erzwingt für die eindeutige Schlupf-1-Farbe $c_0$ jedes verbliebenen $K=5$-Profils $\dim(R_{c_0}/p_{c_0}(U)) = r_{c_0} + k_{c_0} - 5 = 0$, also $k_{c_0} = 2$. Leert **ID 5, ID 9, ID 19**. | hergeleitet (auf Basis der übernommenen Sätze 1 und 1B); an expliziten Modellen und an `profile.csv` nachgerechnet | Alle Farben mit $\sigma_j = 0$ bei $K = t$ im Zweig 28/36 |
| **Satz 2 (Schlupfschranke für den Schnitt):** Für jede Farbe $i$ mit Schlupf $\sigma_i = d_i - (t + 2k_i)$ gilt $\dim(y^{(i)}(H, K_i) \cap W_i^{\mathrm{half}}) \le \sigma_i$ (über die $\mathbb{F}_2$-Dreisummanden-Zerlegung $Z'_i = V_0 \oplus V_1 \oplus V_2$). | **Trägt (Schritt B):** zusammen mit Satz 1C für die beiden Schlupf-0-Farben $c_1, c_2$ folgt $4 + 2k_{c_0} \le 5 + k_{c_0}$, also $k_{c_0} \le 1$, im Widerspruch zu $k_{c_0} = 2$. Leert **ID 12 und ID 23**. | hergeleitet; an expliziten Modellen und an `profile.csv` nachgerechnet | Alle Farben im Zweig 28/36 über $\mathbb{F}_2$ |
| **Gesamtwirkung auf $K = 5$** | **Alle fünf** verbliebenen Profile (**ID 5, 9, 12, 19, 23**) sind ausgeschlossen; zusammen mit dem übernommenen Satz 1 (19 Profile) ist der gesamte Fall $K = 5$ (alle 24 Profile) im Zweig 28/36 leer. | hergeleitet und nachgerechnet | Alle 24 Profile mit $K = 5$ im Zweig 28/36; die 16 nach Satz 1 offenen Profile mit $K \le 4$ bleiben außerhalb dieses Auftrags |
| **$\mathbb{F}_2$-Kontrolle** | Benannt: (1) Eintritt in den dreifarbigen Fano-Zweig ($|\mathbb{P}^1(\mathbb{F}_2)| = 3$, übernommen); (2) direkt in Satz 1C und Satz 2 die Dreisummanden-Zerlegung $Z'_i = V_0 \oplus V_1 \oplus V_2$ aus $|H^*\setminus\{0\}| = 3$ (mit explizitem $\mathbb{F}_3$-Gegenbeispiel für vier Summanden). | hergeleitet und nachgerechnet | Geltungsgrenze über $\mathbb{F}_2$ gegenüber $|F| \ge 3$ |

---

## 1. Übernommene Daten und Stand vor diesem Auftrag

**Übernommen** (aus `chatgpt-3213-zweig-28-36.md` §1, `zweig-28-36-pruefer/profile.csv` sowie `antigravity-ungesaettigte-profile.md` §§1–2):

- Im festen Fano-Zweig 28/36 ($\delta = g = 10, t = \dim U = 5, e = 0$) mit $K = k_0 + k_1 + k_2 = 5$ gilt $U = K_0 \oplus K_1 \oplus K_2$ und $G_j = H \otimes K_j$ ($g_j = 2k_j$) für alle drei Farben $j \in \{0,1,2\}$. Der Gruppenausgaberaum ist exakt $W_j = (N \otimes Y_j) \oplus (H \otimes K_j)$ ohne Normalgraph modulo $Y_j$; die $d_j + g_j$ Ausgabevektoren $\{c_t : t \in T_j\}$ bilden eine Basis von $W_j$ mit $\ker(\pi_H|_{W_j}) = N \otimes Y_j$.
- Für jede Farbe $j$ mit den beiden übrigen Farben $i, k$ bezeichnet $L_H^{(j)} := \{A_H \in L_H : A_H \xi_j = 0\}$ (mit Basis $A_H^{(0)}, A_H^{(1)}$ so gewählt, dass $A_H^{(0)}\xi_i = e_0$ und $A_H^{(1)}\xi_i = e_1$), $I_j := \{t \in T_j : \alpha_t|_{L_H^{(j)}} = 0\}$, $X'_j := \operatorname{span}\{c_t : t \in I_j\}$, $Z'_j := \operatorname{span}\{c_t : t \in T_j \setminus I_j\}$, $N_X := X'_j \cap (N \otimes Y_j)$ und $N_Z := Z'_j \cap (N \otimes Y_j)$ der Dimension $\Delta_j := d_j - |I_j|$.
- Über $\mathbb{F}_2$ zerfällt $T_j \setminus I_j = S_0 \sqcup S_1 \sqcup S_2$ nach den drei von null verschiedenen Linearformen auf $L_H^{(j)}$:
  - $S_0$: $\alpha_t(A_H^{(0)}) = 1, \alpha_t(A_H^{(1)}) = 0$;
  - $S_1$: $\alpha_t(A_H^{(0)}) = 0, \alpha_t(A_H^{(1)}) = 1$;
  - $S_2$: $\alpha_t(A_H^{(0)}) = 1, \alpha_t(A_H^{(1)}) = 1$.
  Mit $V_a := \operatorname{span}\{c_t : t \in S_a\}$ und $N_a := N_Z \cap V_a$ gilt $Z'_j = V_0 \oplus V_1 \oplus V_2$.
- Es ist $W_j^{\mathrm{half}} := \{q_j(\xi_j \otimes u) : u \in U\} = K_j \oplus Z_j^{\ker} \subseteq Z_j^{\mathrm{half}}$ der Dimension $t = 5$, wobei $Z_j^{\ker} := p_k(K_i) \oplus p_i(K_k)$ für jedes $A_H \in L_H$ die Gleichung $T_j^H(A_H, z) = 0$ erfüllt. Die Halbschnitt-Abbildung $\Phi(z) = (\Phi_0(z), \Phi_1(z)) = (T_j(A_H^{(0)}, z), T_j(A_H^{(1)}, z))$ auf $Z_j^{\mathrm{half}}$ schreibt sich mit $b_a(z) := \sum_{t \in S_a} \beta_t(z) c_t \in V_a$ als
  $$\Phi_0(z) = b_0(z) + b_2(z) \in N_Z, \qquad \Phi_1(z) = b_1(z) + b_2(z) \in N_Z.$$
- **Übernommen (Satz 1 aus `antigravity-ungesaettigte-profile.md` §2.1):** Für jede Farbe $j$ gilt der nichtnegative Schlupf $\sigma_j := d_j - (5 + 2k_j) \ge 0$. Dies schließt 19 der 24 Profile mit $K = 5$ aus; wegen $\sum_j d_j = 26$ und $\sum_j (5 + 2k_j) = 25$ erfüllt jedes der **fünf verbleibenden Profile** (**ID 5, 9, 12, 19, 23**) die Schlupfsumme $\sigma_0 + \sigma_1 + \sigma_2 = 1$, besitzt also genau **zwei Farben mit Schlupf 0** und **eine Farbe mit Schlupf 1**.
- **Übernommen (Satz 1B aus `antigravity-ungesaettigte-profile.md` §2.3):** Hat eine Farbe $j$ Schlupf $\sigma_j = 0$ bei $K = t$, so gelten:
  1. $Z_j^{\mathrm{half}} = W_j^{\mathrm{half}} = K_j \oplus Z_j^{\ker}$, $\pi_H(X'_j) = H \otimes K_j$, $N_X = N \otimes \ker \Phi$ mit $K_j \subseteq \ker \Phi$, und $\operatorname{rk}(\Phi) = \Delta_j$;
  2. $N_Z = N_0 \oplus N_1 \oplus N_2$ und $N_X \oplus N_Z = N \otimes W_j^{\mathrm{half}}$;
  3. $G_j = H \otimes K_j = \pi_H(V_0) \oplus \pi_H(V_1) \oplus \pi_H(V_2)$;
  4. $Y_j = W_j^{\mathrm{half}} \oplus y^{(j)}_{e_0, K_j} \oplus y^{(j)}_{e_1, K_j}$, wobei $v \otimes u + e_2 \otimes y^{(j)}_{v, u} \in Z'_j$ die Ausgabe von Gruppe $j$ auf $A_N = 0, A_H \in L_H^{(j)}, A_H\xi_i = v \in H$ und $B = \xi_i \otimes u$ ($u \in K_j$) ist.

---

## 2. Ansatz: Exakte Verschärfung der Halbschnitt-Starrheit (Satz 1C und Satz 2)

Ein einziger rein linear-algebraischer Ansatz leert sämtliche fünf verbliebenen Profile mit $K = 5$. Eine Fallsuche oder ein zweiter Ansatz ist nicht erforderlich.

### 2.1 Satz 1C: Verschwinden von $u_z$ und normale Einsperrung bei Schlupf 0 (hergeleitet)

**Aussage (hergeleitet auf Basis der übernommenen Sätze 1 und 1B):** Sei $j$ eine Farbe mit Schlupf $\sigma_j = 0$ bei $K = t$. Dann gilt für jedes $z \in Z_j^{\ker}$ und jedes $A_H \in L_H$:
$$u_z = 0 \qquad \text{und} \qquad T_j(A_H, z) \in N \otimes W_j^{\mathrm{half}}.$$

**Herleitung:**

1. **Surjektivität von $b = (b_0, b_1, b_2) : Z_j^{\ker} \twoheadrightarrow N_0 \oplus N_1 \oplus N_2$.**
   Für jedes $z \in W_j^{\mathrm{half}}$ liegen nach dem übernommenen Satz 1B(2) die Summen $\Phi_0(z) = b_0(z) + b_2(z)$ und $\Phi_1(z) = b_1(z) + b_2(z)$ in $N_Z = N_0 \oplus N_1 \oplus N_2$; wegen der Direktheit von $V_0 \oplus V_1 \oplus V_2$ folgt $b_a(z) \in N_a$ für $a = 0, 1, 2$. Die lineare Abbildung $(w_0, w_1, w_2) \mapsto (w_0 + w_2, w_1 + w_2)$ ist auf $N_0 \oplus N_1 \oplus N_2$ injektiv (aus $w_0 + w_2 = w_1 + w_2 = 0$ in $V_0 \oplus V_1 \oplus V_2$ folgt $w_0 = w_1 = w_2 = 0$), sodass $\Phi$ über $b : W_j^{\mathrm{half}} \to N_0 \oplus N_1 \oplus N_2$ mit demselben Rang faktorisiert. Wegen $\operatorname{rk}(\Phi) = \Delta_j = \dim(N_0 \oplus N_1 \oplus N_2)$ aus dem übernommenen Satz 1B(1)–(2) ist $b : W_j^{\mathrm{half}} \to N_0 \oplus N_1 \oplus N_2$ surjektiv. Da $b$ auf $K_j \subseteq \ker \Phi$ verschwindet und $W_j^{\mathrm{half}} = K_j \oplus Z_j^{\ker}$ gilt, ist bereits die Einschränkung
   $$b = (b_0, b_1, b_2) : Z_j^{\ker} \twoheadrightarrow N_0 \oplus N_1 \oplus N_2$$
   surjektiv.

2. **Komponentengleichung in $G_j = \pi_H(V_0) \oplus \pi_H(V_1) \oplus \pi_H(V_2)$.**
   Für jedes $u \in K_j$ liefert die Auswertung von $T_j^H(A_H, p_i(u)) = (A_H\xi_i)\otimes u$ auf den drei Richtungen $A_H^{(0)}, A_H^{(1)}, A_H^{(0)} + A_H^{(1)} \in L_H^{(j)}$ die Einschlüsse $e_0 \otimes u \in \pi_H(V_0) \oplus \pi_H(V_2)$, $e_1 \otimes u \in \pi_H(V_1) \oplus \pi_H(V_2)$ und $(e_0 + e_1) \otimes u \in \pi_H(V_0) \oplus \pi_H(V_1)$. Wegen der Direktheit aus dem übernommenen Satz 1B(3) existieren eindeutige lineare Abbildungen $p_a : K_j \to \pi_H(V_a)$ ($a = 0, 1, 2$) mit
   $$e_0 \otimes u = p_0(u) + p_2(u), \qquad e_1 \otimes u = p_1(u) + p_2(u), \qquad (e_0 + e_1) \otimes u = p_0(u) + p_1(u).$$
   Insbesondere impliziert das Verschwinden beliebiger zwei der drei Komponenten $p_0(u), p_1(u), p_2(u)$ sofort $w \otimes u = 0$ für ein $w \in H \setminus \{0\}$, also $u = 0$.

   Sei nun $z \in Z_j^{\ker}$. Zerlege $e_2 \otimes z \in N \otimes W_j^{\mathrm{half}} = N_X \oplus N_Z$ als
   $$e_2 \otimes z = x(z) + b_0(z) + b_1(z) + b_2(z)$$
   mit $x(z) \in N_X = N \otimes \ker \Phi$ und $b_a(z) \in N_a$. Wegen $K_j \subseteq \ker \Phi \subseteq K_j \oplus Z_j^{\ker}$ schreibt sich $x(z) = e_2 \otimes u_z + e_2 \otimes z'$ mit eindeutigen $u_z \in K_j$ und $z' \in \ker \Phi \cap Z_j^{\ker}$. In der Basis $\{c_t : t \in I_j\}$ von $X'_j$ bedeutet das $\beta_t(z) = \beta_t(u_z) + \beta_t(z')$ für alle $t \in I_j$.

   Für jedes $w \in H$ sei $A_H^{(w, 0)} \in L_H$ die eindeutige Matrix mit $A_H^{(w, 0)}\xi_j = w$ und $A_H^{(w, 0)}\xi_i = 0$. Auf $I_j$ liefert $u_z \in K_j$ den reinen inneren Anteil $T_j(A_H^{(w, 0)}, u_z) = w \otimes u_z$, während $z' \in \ker \Phi \cap Z_j^{\ker}$ den rein normalen Anteil $T_j(A_H^{(w, 0)}, z') \in N_X$ liefert. Auf $S_a$ ($a \in \{0, 1, 2\}$) hängt der Beitrag $B_a(w, z) := \sum_{t \in S_a} \alpha_t(A_H^{(w, 0)}) \beta_t(z) c_t \in V_a$ wegen der linearen Unabhängigkeit von $\{c_t : t \in S_a\}$ linear allein von $b_a(z) = \sum_{t \in S_a} \beta_t(z) c_t \in N_a$ ab; schreibe $F_{a, w}(b_a(z)) := \pi_H(B_a(w, z)) \in \pi_H(V_a)$ für den zugehörigen linearen Operator $F_{a, w} : N_a \to \pi_H(V_a)$.

   Da $z \in Z_j^{\ker}$ verschwindenden inneren Gesamtanteil $\pi_H(T_j(A_H^{(w, 0)}, z)) = 0$ hat, folgt in $G_j = \pi_H(V_0) \oplus \pi_H(V_1) \oplus \pi_H(V_2)$:
   $$w \otimes u_z = F_{0, w}(b_0(z)) + F_{1, w}(b_1(z)) + F_{2, w}(b_2(z)) \qquad \text{für alle } w \in H, \; z \in Z_j^{\ker}.$$
   Koeffizientenvergleich für $w = e_0$ und $w = e_1$ ergibt für alle $z \in Z_j^{\ker}$:
   $$F_{0, e_0}(b_0(z)) = p_0(u_z), \quad F_{1, e_0}(b_1(z)) = 0, \quad F_{2, e_0}(b_2(z)) = p_2(u_z),$$
   $$F_{0, e_1}(b_0(z)) = 0, \quad F_{1, e_1}(b_1(z)) = p_1(u_z), \quad F_{2, e_1}(b_2(z)) = p_2(u_z).$$

3. **Unabhängige Wahl von $(b_0, b_1, b_2)$ erzwingt $u_z = 0$.**
   Sei $w_0 \in N_0$ beliebig. Nach Schritt 1 gibt es ein $z \in Z_j^{\ker}$ mit $b(z) = (w_0, 0, 0)$. Dafür gelten $p_1(u_z) = F_{1, e_1}(0) = 0$ und $p_2(u_z) = F_{2, e_1}(0) = 0$, also $e_1 \otimes u_z = 0$, mithin $u_z = 0$ und daher $F_{0, e_0}(w_0) = p_0(0) = 0$. Somit ist $F_{0, e_0}|_{N_0} \equiv 0$. Analog liefern $(0, w_1, 0)$ (über $e_0 \otimes u_z = 0$) die Gleichung $F_{1, e_1}|_{N_1} \equiv 0$ und $(0, 0, w_2)$ (über $(e_0 + e_1)\otimes u_z = 0$) die Gleichung $F_{2, e_0}|_{N_2} \equiv 0$.

   Folglich verschwinden $p_0(u_z) = p_1(u_z) = p_2(u_z) = 0$ und damit $u_z = 0$ für **alle** $z \in Z_j^{\ker}$. Zugleich verschwindet $\pi_H(B_a(w, z)) = F_{a, w}(b_a(z)) = 0$ für alle $a \in \{0, 1, 2\}$ und alle $w \in H$, sodass $B_a(w, z) \in \ker(\pi_H|_{V_a}) = N_a \subseteq N_Z$ liegt. Zusammen mit dem $I_j$-Anteil $T_j(A_H^{(w, 0)}, z') \in N_X$ gilt $T_j(A_H^{(w, 0)}, z) \in N_X \oplus N_Z = N \otimes W_j^{\mathrm{half}}$ für jedes $w \in H$. Da für $A_H \in L_H^{(j)}$ ohnehin $T_j(A_H, z) \in N_Z \subseteq N \otimes W_j^{\mathrm{half}}$ gilt, folgt durch Addition $T_j(A_H, z) \in N \otimes W_j^{\mathrm{half}}$ für alle $A_H \in L_H$ und alle $z \in Z_j^{\ker}$.

### 2.2 Satz 2: Schlupfschranke für den Schnitt $y^{(i)}(H, K_i) \cap W_i^{\mathrm{half}}$ (hergeleitet)

**Aussage (hergeleitet):** Für jede Farbe $i$ im Zweig 28/36 mit Schlupf $\sigma_i = d_i - (t + 2k_i)$ gilt
$$\dim\big(y^{(i)}(H, K_i) \cap W_i^{\mathrm{half}}\big) \le \sigma_i,$$
und damit insbesondere
$$\dim\big(W_i^{\mathrm{half}} + y^{(i)}(H, K_i)\big) \ge t + 2k_i - \sigma_i.$$

**Herleitung:**

1. **Die Projektion $\Theta = \pi_H \circ \pi_{X'}$.**
   Sei $\pi_{X'} : W_i \to X'_i$ die Projektion längs $Z'_i$ und $\Theta := \pi_H \circ \pi_{X'} : N \otimes Y_i \to G_i$. Für jedes $v \in H$ und $u \in K_i$ liegen $v \otimes u \in H \otimes K_i \subseteq X'_i$ und $v \otimes u + e_2 \otimes y^{(i)}_{v, u} \in Z'_i$; daher gilt $\pi_{X'}(e_2 \otimes y^{(i)}_{v, u}) = v \otimes u$ und $\Theta(e_2 \otimes y^{(i)}_{v, u}) = v \otimes u$. Somit bildet $\Theta$ den Raum $N \otimes y^{(i)}(H, K_i)$ isomorph auf $H \otimes K_i$ (Dimension $2k_i$) ab. Insbesondere ist $\dim y^{(i)}(H, K_i) = 2k_i$, und
   $$\dim\big(y^{(i)}(H, K_i) \cap W_i^{\mathrm{half}}\big) \le r_\Theta := \dim \Theta(N \otimes W_i^{\mathrm{half}}).$$

2. **Charakterisierung von $W_0 := \{z \in W_i^{\mathrm{half}} : \Theta(e_2 \otimes z) = 0\}$ über $\mathbb{F}_2$.**
   Für $z \in W_i^{\mathrm{half}}$ schreibe $e_2 \otimes z = x(z) + b(z)$ mit $x(z) \in X'_i$ und $b(z) = b_0(z) + b_1(z) + b_2(z) \in Z'_i = V_0 \oplus V_1 \oplus V_2$. Wegen $\pi_H(e_2 \otimes z) = 0$ gilt $\Theta(e_2 \otimes z) = \pi_H(x(z)) = \pi_H(b(z))$, also $\Theta(e_2 \otimes z) = 0 \Leftrightarrow b(z) \in Z'_i \cap \ker(\pi_H|_{W_i}) = N_Z$.

   Weil $z \in W_i^{\mathrm{half}} \subseteq Z_i^{\mathrm{half}}$ liegt, gehören stets $\Phi_0(z) = b_0(z) + b_2(z)$ und $\Phi_1(z) = b_1(z) + b_2(z)$ zu $N_Z$. Liegt außerdem $b(z) = b_0(z) + b_1(z) + b_2(z)$ in $N_Z$, so liefern die Differenzen (über $\mathbb{F}_2$ mit genau drei Summanden $V_0, V_1, V_2$):
   $$b_1(z) = b(z) + \Phi_0(z) \in N_Z \cap V_1 = N_1, \quad b_0(z) = b(z) + \Phi_1(z) \in N_Z \cap V_0 = N_0, \quad b_2(z) = \Phi_0(z) + \Phi_1(z) + b(z) \in N_Z \cap V_2 = N_2.$$
   Umgekehrt folgt aus $b_a(z) \in N_a$ für alle $a \in \{0,1,2\}$ trivial $b(z) \in N_Z$. Also gilt exakt
   $$W_0 = \big\{ z \in W_i^{\mathrm{half}} : b_a(z) \in N_a \text{ für } a = 0, 1, 2 \big\}, \qquad \dim W_0 = t - r_\Theta.$$

3. **Direkte Summe in $N_Z$ und Abbruch von $|I_i|$.**
   Wähle ein Komplement $Q$ zu $W_0$ in $W_i^{\mathrm{half}}$, also $W_i^{\mathrm{half}} = W_0 \oplus Q$ mit $\dim Q = r_\Theta$. Dann ist die Summe
   $$(N_0 \oplus N_1 \oplus N_2) \;\oplus\; \Phi_0(Q) \;\oplus\; \Phi_1(Q) \;\subseteq\; N_Z$$
   direkt und erfüllt $\dim \Phi_0(Q) = \dim \Phi_1(Q) = r_\Theta$:
   - Gilt $w_0 + w_1 + w_2 + (b_0(z) + b_2(z)) + (b_1(z') + b_2(z')) = 0$ mit $w_a \in N_a$ und $z, z' \in Q$, so liefert die $V_0$-Komponente $b_0(z) = w_0 \in N_0 \subseteq N_Z$. Zusammen mit $b_0(z) + b_2(z) = \Phi_0(z) \in N_Z$ folgt $b_2(z) \in N_2$, dann aus $b_1(z) + b_2(z) = \Phi_1(z) \in N_Z$ auch $b_1(z) \in N_1$, also $z \in W_0 \cap Q = \{0\}$ und $w_0 = 0$.
   - Ebenso erzwingt die $V_1$-Komponente $b_1(z') = w_1 \in N_1$, damit $b_2(z') \in N_2$, $b_0(z') \in N_0$, also $z' = 0$ und $w_1 = 0$; aus der $V_2$-Komponente folgt $w_2 = 0$.
   - Setzt man $w_a = 0$ und $z' = 0$ (bzw. $z = 0$), so folgt zugleich die Injektivität von $\Phi_0|_Q$ und $\Phi_1|_Q$.

   Dimensionsvergleich in $N_Z$ liefert
   $$\dim N_0 + \dim N_1 + \dim N_2 + 2 r_\Theta \le \dim N_Z = \Delta_i = d_i - |I_i|.$$
   Andererseits hat $b|_{W_0} : W_0 \to N_0 \oplus N_1 \oplus N_2$ denselben Kern $\ker \Phi \subseteq W_0$ (mit $\dim \ker \Phi \le \dim N_X = |I_i| - \dim \pi_H(X'_i)$ wie im übernommenen Satz 1), sodass
   $$\dim W_0 \le \dim N_X + \dim N_0 + \dim N_1 + \dim N_2.$$
   Addiert man $r_\Theta$ auf beiden Seiten, so hebt sich $|I_i|$ wieder exakt weg:
   $$t = \dim W_0 + r_\Theta \le (|I_i| - \dim \pi_H(X'_i)) + (d_i - |I_i| - 2 r_\Theta) + r_\Theta = d_i - \dim \pi_H(X'_i) - r_\Theta \le d_i - 2k_i - r_\Theta.$$
   Umgestellt ergibt dies $r_\Theta \le d_i - (t + 2k_i) = \sigma_i$, und mit Schritt 1 folgt $\dim(y^{(i)}(H, K_i) \cap W_i^{\mathrm{half}}) \le \sigma_i$.

### 2.3 Vollständiger Ausschluss aller fünf Profile ID 5, 9, 12, 19, 23 (hergeleitet & nachgerechnet)

Sei ein beliebiges der fünf nach dem übernommenen Satz 1 verbliebenen $K = 5$-Profile gegeben. Benenne die Farben so um, dass $c_0$ die eindeutige Farbe mit Schlupf $\sigma_{c_0} = 1$ ist und $c_1, c_2$ die beiden Farben mit Schlupf $\sigma_{c_1} = \sigma_{c_2} = 0$ sind. Aus $\sigma_{c_0} = d_{c_0} - (5 + 2k_{c_0}) = 1$ und $d_{c_0} = 13 - r_{c_0}$ folgt
$$r_{c_0} + 2k_{c_0} = 7.$$

- **Schritt A (Satz 1C für das Schlupf-0-Paar $c_1, c_2$ erzwingt $r_{c_0} + k_{c_0} = 5$, also $k_{c_0} = 2$):**
  Nach dem übernommenen Satz 1B(4) für die Schlupf-0-Farbe $c_1$ gilt $Y_{c_1} = W_{c_1}^{\mathrm{half}} \oplus y^{(c_1)}(H, K_{c_1})$. Wegen $R_{c_2} + W_{c_1}^{\mathrm{half}} = R_{c_2} \oplus p_{c_0}(U)$ surjektiert die $R_{c_0}$-Komponente $y^{(c_1)}_{c_0}(H, K_{c_1})$ auf den Quotienten $R_{c_0} / p_{c_0}(U)$ (auch im Randfall $k_{c_1} = 0$, in dem bereits $W_{c_1}^{\mathrm{half}} = Y_{c_1}$ gilt).

  Auf $A_N = 0, A_H\xi_{c_1} = 0, A_H\xi_{c_2} = v \in H$ und $B = \xi_{c_2} \otimes u$ ($u \in K_{c_1}$) liefert Farbe $c_0$ keinen Beitrag in $R_{c_0}$, während Farbe $c_2$ den Eingang $q_{c_2}(\xi_{c_2} \otimes u) = p_{c_0}(u) \in Z_{c_2}^{\ker}$ erhält und daher $y^{(c_1)}_{c_0}(v, u) = \pi_{R_{c_0}}(T_{c_2}(A_H, p_{c_0}(u)))$ tilgen muss. Da Farbe $c_2$ ebenfalls Schlupf 0 hat, liefert **Satz 1C** die Inklusion $T_{c_2}(A_H, p_{c_0}(u)) \in N \otimes W_{c_2}^{\mathrm{half}}$, also
  $$y^{(c_1)}_{c_0}(v, u) \in \pi_{R_{c_0}}(W_{c_2}^{\mathrm{half}}) = p_{c_0}(U).$$
  Zusammen mit der Surjektivität auf $R_{c_0}/p_{c_0}(U)$ folgt $R_{c_0} = p_{c_0}(U)$, also $r_{c_0} = 5 - k_{c_0}$ bzw. $r_{c_0} + k_{c_0} = 5$. Subtraktion von $r_{c_0} + 2k_{c_0} = 7$ erzwingt
  $$k_{c_0} = 2.$$
  Damit scheiden **ID 5** ($k_{c_0} = 1, r_{c_0} + k_{c_0} = 6$), **ID 9** ($k_{c_0} = 1, r_{c_0} + k_{c_0} = 6$) und **ID 19** ($k_{c_0} = 0, r_{c_0} + k_{c_0} = 7$) aus.

- **Schritt B (Satz 2 für $c_0$ + Satz 1C für $c_1, c_2$ erzwingen $k_{c_0} \le 1$):**
  Betrachte nun die Schlupf-1-Farbe $c_0$ auf $A_N = 0, A_H\xi_{c_0} = 0, A_H\xi_{c_1} = A_H\xi_{c_2} = v \in H$ und $B = \xi_{c_1} \otimes u$ ($u \in K_{c_0}$). Die Normalausgabe $y^{(c_0)}(v, u) = y^{(c_0)}_{c_1}(v, u) + y^{(c_0)}_{c_2}(v, u) \in R_{c_1} \oplus R_{c_2}$ wird in $R_{c_2}$ allein von Farbe $c_1$ (Eingang $p_{c_2}(u) \in Z_{c_1}^{\ker}$) und in $R_{c_1}$ allein von Farbe $c_2$ (Eingang $p_{c_1}(u) \in Z_{c_2}^{\ker}$) getilgt. Da **beide** Farben $c_1, c_2$ Schlupf 0 haben, ergibt **Satz 1C** zweimal:
  $$y^{(c_0)}_{c_2}(v, u) \in \pi_{R_{c_2}}(W_{c_1}^{\mathrm{half}}) = p_{c_2}(U), \qquad y^{(c_0)}_{c_1}(v, u) \in \pi_{R_{c_1}}(W_{c_2}^{\mathrm{half}}) = p_{c_1}(U).$$
  Folglich liegt $W_{c_0}^{\mathrm{half}} + y^{(c_0)}(H, K_{c_0})$ vollständig in $p_{c_1}(U) \oplus p_{c_2}(U)$. Der Zielraum hat Dimension $(5 - k_{c_1}) + (5 - k_{c_2}) = 10 - (5 - k_{c_0}) = 5 + k_{c_0}$. Andererseits liefert **Satz 2** für $\sigma_{c_0} = 1$:
  $$4 + 2k_{c_0} = 5 + 2k_{c_0} - 1 \le \dim\big(W_{c_0}^{\mathrm{half}} + y^{(c_0)}(H, K_{c_0})\big) \le 5 + k_{c_0},$$
  also $k_{c_0} \le 1$, im direkten Widerspruch zu $k_{c_0} = 2$ aus Schritt A. Insbesondere scheiden **ID 12** ($8 \le 7$) und **ID 23** ($8 \le 7$) aus.

### Nachgerechnete Übersicht über alle fünf Profile (`verify_k5.txt` Abschnitt 1)

| ID | Profil $(r_j, k_j)$ | $d_j$ | Schlupf $\sigma_j$ | Schlupf-1-Farbe $c_0$ $(r_{c_0}, k_{c_0})$ | Schritt A: $\dim(R_{c_0}/p_{c_0}(U))$ | Schritt B: $4+2k_{c_0} \le 5+k_{c_0}$ | Ausschluss |
|---:|---|---|---|---:|---:|---|---|
| **5** | `((4,2),(4,2),(5,1))` | `(9,9,8)` | `(0,0,1)` | Farbe 2: `(5,1)` | $1 > 0$ | — | **ausgeschlossen (Schritt A)** |
| **9** | `((2,3),(5,1),(6,1))` | `(11,8,7)` | `(0,1,0)` | Farbe 1: `(5,1)` | $1 > 0$ | — | **ausgeschlossen (Schritt A)** |
| **12** | `((3,2),(4,2),(6,1))` | `(10,9,7)` | `(1,0,0)` | Farbe 0: `(3,2)` | $0$ ($k_0 = 2$) | $8 \le 7$ falsch | **ausgeschlossen (Schritt B)** |
| **19** | `((2,3),(4,2),(7,0))` | `(11,9,6)` | `(0,0,1)` | Farbe 2: `(7,0)` | $2 > 0$ | — | **ausgeschlossen (Schritt A)** |
| **23** | `((2,3),(3,2),(8,0))` | `(11,10,5)` | `(0,1,0)` | Farbe 1: `(3,2)` | $0$ ($k_1 = 2$) | $8 \le 7$ falsch | **ausgeschlossen (Schritt B)** |

---

## 3. Unabhängige Gegenkontrollen an expliziten Modellen (nachgerechnet)

In `antigravity-zweig-28-36-k5/verify_k5.py` (Ausgabe in `verify_k5.txt` Abschnitt 2) werden sämtliche Zwischenidentitäten von Satz 1C und Satz 2 direkt an vier expliziten $G = H \otimes U$-Außenmodellen über $\mathbb{F}_2$ nachgerechnet:

1. `m = 3` volles Rang-15-Modell (`8/7`), $\sigma = (1,1,1)$;
2. `m = 3` `constructZ`-Baustein, $\sigma = (0,1,0)$;
3. `m = 6` Zwei-Baustein-Modell Option A mit $r = (1,1,4), k = (1,1,0), t = 2, \sigma = (1,1,0)$;
4. `m = 6` Zwei-Baustein-Modell Option B mit $r = (2,1,3), k = (1,1,0), t = 2, \sigma = (0,1,1)$ — hier besitzt Farbe 0 Schlupf 0, $k_0 = 1$ **und** einen nichttrivialen Kern $Z_0^{\ker}$ der Dimension 1, sodass Satz 1C ($T_0(A_H, z) \in N \otimes W_0^{\mathrm{half}}$ für alle $A_H \in L_H$ und $z \in Z_0^{\ker}$) an einem konkreten nichttrivialen Beispiel direkt verifiziert ist.

---

## 4. Kontrolle: Wo $\mathbb{F}_2$ gebraucht wird (hergeleitet & nachgerechnet)

Über jedem Körper $F$ mit $|F| \ge 3$ existiert ein 64er-Verfahren für $\langle 3,2,13 \rangle$. In der obigen Herleitung wird $\mathbb{F}_2$ an zwei Stellen gebraucht:

1. **Eintritt in den festen Fano-Zweig 28/36 (übernommen aus `antigravity-ungesaettigte-profile.md` §4):** Nur über $\mathbb{F}_2$ hat $\mathbb{P}^1(\mathbb{F}_2)$ genau drei Richtungen $\xi_1, \xi_2, \xi_3$ ($\xi_1 + \xi_2 + \xi_3 = 0$), sodass alle Außenterme in genau drei Gruppen zerfallen und die exakte Außenspaltung erzwingen. Über $|F| \ge 3$ gilt $|\mathbb{P}^1(F)| \ge 4$; ein 64er nutzt mindestens vier Normalrichtungen und liegt gar nicht im dreifarbigen Zweig.
2. **Direkt in Satz 1C und insbesondere Satz 2 (hergeleitet & nachgerechnet):** Beide Sätze nutzen wesentlich, dass $H^* \setminus \{0\}$ über $\mathbb{F}_2$ genau **drei** von null verschiedene Linearformen besitzt, also $Z'_i = V_0 \oplus V_1 \oplus V_2$ genau drei Summanden hat. In Satz 2 beruht die Charakterisierung $b(z) \in N_Z \Leftrightarrow b_a(z) \in N_a\ \forall a \in \{0,1,2\}$ (und damit die direkte Summe $(N_0 \oplus N_1 \oplus N_2) \oplus \Phi_0(Q) \oplus \Phi_1(Q) \subseteq N_Z$) unmittelbar auf diesen genau drei Summanden und Charakteristik 2.
   - **Explizites Gegenbeispiel über $\mathbb{F}_3$ (nachgerechnet in `verify_k5.txt` Abschnitt 3):** Mit vier Richtungen $V_0 \oplus V_1 \oplus V_2 \oplus V_3 = \mathbb{F}_3^4$ ($\Phi_0(b) = (b_0,0,b_2,b_3)$, $\Phi_1(b) = (0,b_1,b_2,-b_3)$) hat der zweidimensionale Unterraum $N_Z = \operatorname{span}\{(1,0,1,1), (0,0,1,2)\} \subseteq \mathbb{F}_3^4$ die Schnitte $N_0 = N_1 = N_2 = N_3 = \{0\}$, dennoch erfüllt $b = (1,0,1,1)$ alle drei Bedingungen $\Phi_0(b) \in N_Z$, $\Phi_1(b) \in N_Z$ und $b \in N_Z$. Die Dreisummanden-Äquivalenz von Satz 2 gilt also spezifisch über $\mathbb{F}_2$ und scheitert über Körpern mit $|F| \ge 3$.

---

## 5. Ergebnis und offener Rest im Zweig 28/36

Alle fünf verbliebenen Profile mit $K = 5$ (**ID 5, 9, 12, 19, 23**) sind damit durch rein lineare Algebra über $\mathbb{F}_2$ ohne Suchlauf ausgeschlossen. Zusammen mit den 19 bereits durch den übernommenen Satz 1 ausgeschlossenen $K = 5$-Profilen ist der gesamte Teilzweig $K = 5$ (alle 24 Profile) im Zweig 28/36 leer. Im Zweig 28/36 bleiben außerhalb dieses Auftrags nur noch die 16 nach Satz 1 offenen Profile mit $K \in \{2, 3, 4\}$ (ID 25, 28, 30, 32, 33, 34, 35, 38, 39, 40, 42, 43, 44, 45, 46, 47).
