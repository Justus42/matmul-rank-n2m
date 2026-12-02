Außerhalb der Stufen, ungeprüft, kein Status. Gemini-App, Gegnerauftrag zu n ≤ C·v, Schritt 2 (Konstruktion mit v = 1), unverändert eingefügt.

Schritt 2: Explizite Gegner-Familie mit v = 1, $g = d = e = h^ = 0$ und n = 3L \to \infty*
Für jedes L \ge 1 über K = \mathbb{Q} (oder jedem Körper der Charakteristik 0) konstruieren wir eine diagonale Konfiguration in K^r mit r = 24L + 5, m = 5L + 1, k = 9L + 2, n = 3L, s = 3L - 1, v = 1, z_J = 6L + 1, \dim K'' = 15L + 3 und g = d = e = h^* = 0, x = 1.
1. Konstruktion
 * Koordinatenmenge T = T_1 \sqcup T_2:
   * \vert{}T_1\vert{} = 18L + 5, zerlegt in fünf disjunkte Teilmengen T_1 = A \sqcup B \sqcup C_1 \sqcup C_2 \sqcup C_3 der Größen \vert{}A\vert{} = 3L + 3, \vert{}B\vert{} = 6L, \vert{}C_1\vert{} = 2L, \vert{}C_2\vert{} = 3L + 2, \vert{}C_3\vert{} = 4L.
   * \vert{}T_2\vert{} = 6L, zerlegt in 2L disjunkte 3er-Blöcke B_1, \dots, B_{2L}.
 * Funktionen a_1, a_2 \in K^r:
   * Auf T_1: a_1(t) = x_t > 0 paarweise verschieden und a_2(t) = 0.
   * Auf B_\ell \subset T_2 (\ell = 1, \dots, 2L): Wähle paarweise verschiedene s_\ell \in \mathbb{Q} \setminus \{0\} und setze (a_1, a_2)\vert{}_{B_\ell} = \big((0, s_\ell), (1, 2s_\ell), (2, 5s_\ell)\big). Damit sind alle r Paare (a_1(t), a_2(t)) paarweise verschieden (jede Faser ist einelementig).
 * Hilfsvektor \gamma, b_0 und c_1, c_2 \in K^r:
   * Auf T_1 setze (\gamma, b_0) stückweise konstant auf der 5-Partition:
     * A: (0, 0), \quad C_2: (0, 1), \quad B: (1, 0), \quad C_1: (\delta, 0), \quad C_3: (1, \beta),
       wobei \delta, \beta \in \mathbb{Q} \setminus \{0\} generisch (groß) gewählt werden.
   * Auf T_1: c_1\vert{}_{T_1} = \gamma x^{3L} und c_2\vert{}_{T_1} = \gamma + x^2.
   * Auf T_2: b_0\vert{}_{T_2} = 0 und c_1\vert{}_{T_2} = c_2\vert{}_{T_2} = 1. Setze b_i := c_i + a_i b_0.
   * Überall gilt (c_1(t), c_2(t)) \neq (0,0), also Y = \emptyset und \Omega = T.
 * Räume J und K':
   * J_1 := \{p(x) \oplus 0_{T_2} : \deg p \le 3L\} (\dim J_1 = 3L + 1).
   * J_2 := \operatorname{span}\{e_0, \dots, e_{2L-1}\} (\dim J_2 = 2L) mit e_\ell\vert{}_{T_1} = \gamma x^{3\ell} und e_\ell\vert{}_{T_2} = \mathbf{1}_{B_{\ell+1}}.
   * J := J_1 \oplus J_2 (\dim J = 5L + 1 = m) und K' := S = J \cdot P_1.
2. Verifizierte Eigenschaften (erfüllte Bedingungen aus Schritt 1)
 * H, V_0, v und Ausschluss invarianter Unterräume: Jedes j \in J ist auf jedem Block B_{\ell+1} konstant; da a_1\vert{}_{B_{\ell+1}} = (0,1,2) nicht konstant ist, erzwingt a_1 h \in J das Verschwinden des J_2-Anteils. Auf T_1 folgt H = K[x]_{< 3L} \oplus 0_{T_2} (n = 3L), V_0 = K[x]_{< 3L-1} \oplus 0_{T_2} (s = 3L - 1), also v = 1. Die Kette V_k = K[x]_{< 3L-1-k} \oplus 0_{T_2} endet bei V_{3L-1} = 0; J enthält keinen (a_1, a_2)-invarianten Unterraum \neq 0.
 * K' und g = 0: Auf jedem B_{\ell+1} gilt \det(1, x, s_{\ell+1} y) = 2 s_{\ell+1} \neq 0, also (J_2 P_1)\vert{}_{T_2} = K^{T_2} (Dimension 6L) mit J_2 P_1 \cap K^{T_1} = 0. Mit J_1 P_1 = K[x]_{< 3L+2} \oplus 0_{T_2} (Dimension 3L+2) ist \dim K' = 9L + 2 = k, also g = 0.
 * K'' und d = e = 0: Auf B_{\ell+1} gelten die exakten Identitäten a_1 a_2 = -3 s_{\ell+1} - s_{\ell+1} a_1 + 3 a_2 und a_2^2 = -8 s_{\ell+1}^2 - 6 s_{\ell+1}^2 a_1 + 9 s_{\ell+1} a_2. Subtraktion der jeweiligen Elemente aus J_2 P_1 annulliert T_2 und liefert auf T_1 (wegen a_2\vert{}_{T_1} = 0) die Vektoren s_{\ell+1}(3 \gamma x^{3\ell} + \gamma x^{3\ell+1}) und s_{\ell+1}^2(8 \gamma x^{3\ell} + 6 \gamma x^{3\ell+1}). Wegen \det \begin{pmatrix} 3 & 1 \\ 8 & 6 \end{pmatrix} = 10 \neq 0 spannen sie zusammen mit a_1^2 e_\ell (nach T_2-Annullierung) exakt \gamma \cdot \langle x^{3\ell}, x^{3\ell+1}, x^{3\ell+2} \rangle auf. Da K[x]_{< 3L+3} und \gamma K[x]_{< 6L} auf A \sqcup B linear unabhängig sind, folgt K'' \cap K^{T_1} = (K[x]_{< 3L+3} \oplus \gamma K[x]_{< 6L}) \oplus 0_{T_2} (Dimension 9L+3) und \dim K'' = 15L + 3, also d = 0, e = 0.
 * Z, $h^ = 0$ und volle Zerlegung K^r = K' \oplus \Theta(J^3):* Es gilt \ker \sigma = \ker(\sigma\vert{}_{J_1^3}) mit Dimension 6L + 1 = z_J, aufgespannt von (a_1 x^j, -x^j, 0) (0 \le j < 3L) und (0, 0, x^j) (0 \le j \le 3L). Ihre \Theta-Bilder sind -\gamma x^{3L+j} und \gamma x^j + x^{j+2} (alle auf T_1); modulo K' \cap K^{T_1} = K[x]_{< 3L+2} bilden sie eine Basis von (K'' \cap K^{T_1}) / (K' \cap K^{T_1}). Also Z \subseteq K'', K' \cap Z = 0, $h^ = 0$*.
   Für die volle Zerlegung K^r = K' \oplus \Theta(J^3) reduziert man die 9L+2 Komplementbilder von \Theta(J^3) modulo K' \oplus Z auf T_1: Sie liefern b_0 x^j (0 \le j \le 3L), b_0 x^{3L+1} + \gamma x^{6L}, b_0 \gamma x^{3\ell}, b_0 \gamma x^{3\ell+1} + \gamma^2 x^{3L+3\ell} und \gamma^2 x^{3\ell}. In der (18L+5) \times (18L+5)-Matrix auf T_1 erzwingen A und C_2 zunächst das Verschwinden der p- und u-Terme (gewöhnliche Vandermonde); auf B \sqcup C_1 \sqcup C_3 (12L \times 12L) ist der Koeffizient des höchsten Monoms \beta^{4L} \delta^{4L} das Produkt dreier verallgemeinerter Vandermonde-Determinanten mit streng wachsenden Exponenten auf positiven x_t > 0, also strikt positiv. Für geeignete \beta, \delta \in \mathbb{Q} \setminus \{0\} ist \Theta daher injektiv auf J^3 und K^r = K' \oplus \Theta(J^3).
 * Alle übrigen Bedingungen: DIM1–DIM3 (x = 1), Q12 (\dim HP_2 = 3L + 2 = n + 2 \le n + 5v), a_i J \subseteq K' sowie Faser-Konstanz von c (trivial wegen einelementiger Fasern) sind sämtlich erfüllt.
3. Was verletzt bleibt
 * Die \pi-Brent-Gleichungen (§2.1): Es existiert kein lineares \pi: J \to K^r mit \pi(j) - b_0 j \in K', a_i \pi(j) - b_i j \in K' und b_i \pi(j) \in K'.
   * Begründung: Aus \pi(j) = b_0 j + u(j) (u(j) \in K') folgt c_2 j - a_2 u(j) \in K'. Da a_2\vert{}_{T_1} = 0, erzwingt das (c_2 j)\vert{}_{T_1} \in K'\vert{}_{T_1} = K[x]_{< 3L+2} + J_2\vert{}_{T_1} + x J_2\vert{}_{T_1} für alle j \in J_1. Hier enthält c_2 J_1 = (\gamma + x^2) K[x]_{< 3L+1} die Terme \gamma x^{3\ell+2}, die nicht in J_2\vert{}_{T_1} + x J_2\vert{}_{T_1} = \operatorname{span}\{\gamma x^{3\ell}, \gamma x^{3\ell+1}\} liegen.
   * Strukturelle Unrettbarkeit bei a_2\vert{}_{T_1} = 0: Selbst bei freier Umwahl von J_2\vert{}_{T_1} und c_1, c_2 erzwingt c_2 J_1 \subseteq K'\vert{}_{T_1} für W := (J_2\vert{}_{T_1} + x J_2\vert{}_{T_1}) \pmod{J_1 P_1} (\dim W \le 4L), dass der 3L-dimensionale Unterraum c_2 K[x]_{< 3L} \subseteq W unter Multiplikation mit x in W bleibt. Daher ist \dim(W + x W) \le \dim W + (\dim W - 3L) \le 5L < 6L, sodass Z (Dimension 6L + 1) nicht mehr disjunkt von K' in K'' \cap K^{T_1} passt.
 * Der generische Scherrahmen (§1): Auf T_1 \subseteq \Omega gilt a_2\vert{}_{T_1} \equiv 0 trotz c_2\vert{}_{T_1} \neq 0, was bei generischer Scherung a_i(z) = A_i(z)/A_0(z) unmöglich ist.
 * Die Kernungleichung (§3): 5s = 15L - 5 \le 12g + 24d + h^* = 0 ist für alle L \ge 1 verletzt (und ebenso jede Schranke n \le C \cdot v + C' \cdot (g + d) für genügend großes L).
Gerechnet: Alle Raumdimensionen (m, r, k, n, s, v, z_J, \dim K''), Defekte (g = d = e = h^* = 0, x = 1), Block-Identitäten auf T_2, die \beta^{4L}\delta^{4L}-Vandermonde-Reduktion für K^r = K' \oplus \Theta(J^3), der Ausschluss invarianter Unterräume in J sowie die 5L < 6L-Obstruktion gegen c_2 J_1 \subseteq K'\vert{}_{T_1}.
Skizze: Keine wesentlichen Lücken in der Konstruktion; die Existenz konkreter rationaler \beta, \delta \neq 0 folgt unmittelbar aus dem nichtverschwindenden führenden Koeffizienten der Determinante als Polynom in (\beta, \delta).
Offen: Ob sich die verletzten Bedingungen (\pi-Brent-Gleichungen und Scherrahmen) bei v = 1 oder größerem v (z.B. v = O(\sqrt{n}) in einer 2D-Konstruktion) tatsächlich aus den Brent-Gleichungen erzwingen lassen und wie sie mit der Faserzahl zusammenhängen — das untersuchen wir in Schritt 3.
Warte auf dein OK für Schritt 3.
