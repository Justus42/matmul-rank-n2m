Außerhalb der Stufen, ungeprüft, kein Status. Gemini-App, Gegnerauftrag zu n ≤ C·v, Schritt 3 (2D-Polynommodell), unverändert eingefügt; einige Formelzeilen fehlen in der Vorlage.

Schritt 3 (abgewandelt): Prüfung des 2D-Modells J = P_{D+1}, H = P_D
Die Antwort zerfällt scharf in zwei Regime für das reine Modell J = P_{D+1} — und zeigt im dritten Schritt, was beim naheliegenden Gegner-Rettungsversuch J = P_{D+1} \oplus J_2 passiert.
1. Basisdaten des reinen 2D-Modells (J = P_{D+1}, H = P_D, D \ge 1)
Auf r generischen Punkten (a_1(t), a_2(t)) \in K^2 (mit r \ge \binom{D+5}{2}) sind die Monome bis Grad D+3 linear unabhängig, K35 ist erfüllt, und es gilt:
 * m = \dim P_{D+1} = \frac{(D+2)(D+3)}{2}, \quad n = \dim P_D = \frac{(D+1)(D+2)}{2}, \quad s = \dim P_{D-1} = \frac{D(D+1)}{2}.
 * v = n - s = D + 1, also n/v = \frac{D+2}{2} \to \infty.
 * S = J \cdot P_1 = P_{D+2} mit \dim S = \frac{(D+3)(D+4)}{2}.
 * z_J = 3m - \dim S = (D+1)(D+3) = D^2 + 4D + 3 = 3n - s, also $h^ = 0$*.
2. Erste Bedingung, die bei kleinem g bricht: K' \oplus Z \subseteq K'' (d \ge 0)
Jede Ergänzung (\pi, b_0, c_1, c_2, K'), die die \pi-Brent-Gleichungen und K^r = K' \oplus \Theta(J^3) erfüllt, erzwingt zwei nichtnegative Defekte:
 * e \ge 0 (folgt allein aus S \subseteq K'): Die Koszul-Abbildung \Phi: J^3 \to (K')^3, (j_1, j_2, j_3) \mapsto (a_1 j_1 + a_2 j_2,\, -j_1 + a_2 j_3,\, -j_2 - a_1 j_3) landet im Kern von \sigma_{K'}: (K')^3 \to K'', (w_0, w_1, w_2) \mapsto w_0 + a_1 w_1 + a_2 w_2, und hat Kern \ker \Phi = \{(a_2 j_3, -a_1 j_3, j_3) : j_3 \in H\} \cong H. Also \dim \ker \sigma_{K'} \ge 3m - n, d.h. e = 3k - 3m + n - \dim K'' \ge 0.
 * d \ge 0 (folgt aus \pi-Brent + K^r = K' \oplus \Theta(J^3)): Setze u(j) := \pi(j) - b_0 j \in K' und w_i(j) := b_i j - a_i \pi(j) \in K' (i = 0,1,2). Für jedes (j_0, j_1, j_2) \in \ker \sigma gilt
   
   
   Also Z \subseteq K''. Zusammen mit K' \cap Z = 0 folgt K' \oplus Z \subseteq K'', also d = \dim K'' - k - z_J \ge 0.
Addiert man d und e, fällt \dim K'' heraus:


Einsetzen der Polynomdimensionen liefert exakt:


Damit gilt für jede Ergänzung von J = P_{D+1}:

 * Konkretes Brechen bei g = 0 (K' = P_{D+2}): Hier ist K'' = P_{D+3} mit \dim K'' = \frac{D^2+9D+20}{2} und e = 0, aber k + z_J = \frac{3D^2+15D+18}{2}. Es bricht als erste Bedingung d \ge 0 (also K' \oplus Z \subseteq K''):
   
 * Konsequenz für n \le C \cdot v + C' \cdot (g + d): Das reine 2D-Modell J = P_{D+1} kann kein Gegenbeispiel mit kleinem g, d sein — g \ge n - 1 folgt schon rein dimensionsmäßig aus S \subseteq K', Z \subseteq K'' und K' \cap Z = 0, noch bevor b_i \pi(j) \in K' oder die Kernungleichung überhaupt ins Spiel kommen.
3. Lässt sich das reine 2D-Modell bei großem g voll ergänzen? Ja.
Erlaubt man großes g, so existiert für jedes D \ge 1 über jedem unendlichen Körper K eine vollständige Ergänzung (sogar ein echtes bilineares Verfahren für \langle 3, 2, m \rangle) der Länge


Wähle (a_1, a_2, b_0, b_1, b_2) und v_\alpha := \pi(j_\alpha) \in K^r (\alpha = 1,\dots,m, \{j_\alpha\} Basis von P_{D+1}) generisch und setze

 * Alle \pi-Brent-Gleichungen gelten nach Definition von K'.
 * Nach Spaltenoperation (Addition von b_i j_\alpha zu a_i v_\alpha - b_i j_\alpha) hat [K' \mid \Theta(J^3)] dieselbe Determinante wie die r \times r-Matrix M = [S \mid b_0 J, b_1 J, b_2 J \mid (a_i v_\alpha, b_i v_\alpha)_{\alpha=1}^m].
 * Spezialisierung für \det M \not\equiv 0: Zerlege \{1,\dots,r\} = T_S \sqcup T_0 \sqcup T_1 \sqcup T_2 \sqcup T_{v,1} \sqcup \dots \sqcup T_{v,m} mit \vert{}T_S\vert{} = \dim S, \vert{}T_i\vert{} = m, \vert{}T_{v,\alpha}\vert{} = 6. Setze v_\alpha = \mathbf{1}_{T_{v,\alpha}} (mit invertierbarer 6 \times 6-Matrix (1,a_1,a_2,b_0,b_1,b_2)\vert{}_{T_{v,\alpha}}) und b_i = \mathbf{1}_{T_i} auf T_S \cup T_0 \cup T_1 \cup T_2. Dann ist M untere Blockdreiecksmatrix mit invertierbaren Diagonalblöcken (P_{D+2}\vert{}_{T_S}, P_{D+1}\vert{}_{T_i}, 6\times 6-Blöcke). Also \det M \not\equiv 0, und für generische Parameter gelten K^r = K' \oplus \Theta(J^3), \Omega = T und K35.
 * Parameter: g = 6m = 3(D+2)(D+3), d = \dim S = \binom{D+4}{2}, h^* = 0. Die Kernungleichung 5s = \frac{5}{2}D(D+1) \le 12g + 24d = 36(D+2)(D+3) + 12(D+3)(D+4) ist weit übererfüllt — aber wegen g = 6m \approx 6n stützt dies n \le C \cdot v + C' \cdot (g+d), statt es zu widerlegen.
4. Gegner-Gegenprobe: Rettungsversuch J = P_{D+1} \oplus J_2 (wie in Schritt 2)
Um g \ge n - 1 zu umgehen, fügt man wie in Schritt 2 einen Komplementärraum J_2 (\dim J_2 = m_2) hinzu, sodass H = P_D, V_0 = P_{D-1}, v = D+1, n/v \to \infty erhalten bleiben. Mit \dim S = \dim P_{D+2} + 3m_2 - h^* lautet die Bilanz:

 * Fall $h^ = 0$, g = d = e = 0* (also 3m_2 = D^2 + 3D - 1, ganzzahlig für D \equiv 1,2 \pmod 3; z.B. D = 1: m_1 = 6, m_2 = 1, m = 7, r = 34, x = v = 2):
   * Die Kernungleichung bricht sofort für jedes D \ge 1: 5s = \frac{5}{2}D(D+1) > 0 = 12g + 24d + h^*.
   * Im 3er-Block-Ansatz (wie Schritt 2) bricht bereits Z \subseteq K'' bei D = 1 (m_2 = 1): Für generischen T_1-Anteil f_1 = \gamma ist K'' \cap K^{T_1} = P_4 \oplus \gamma \cdot \langle a_1^2 - L_{11}, a_1 a_2 - L_{12}, a_2^2 - L_{22} \rangle. Aus c_1, a_1 c_1, a_2 c_1 \in K'' \cap K^{T_1} folgt (da \deg(a_i Q) = 3 > 2), dass der \gamma-Anteil von c_1 verschwindet, also c_1 \in P_3 \subseteq K' — Widerspruch zu K' \cap Z = 0.
   * Allgemeine \pi-Brent-Obstruktion (ohne Blockannahme, bei e = 0): Aus w_i(j) = c_i j - a_i u(j) \in K' liefert jedes q \in H die exakte Syzygie
     
     
     Bei e = 0 (\ker \sigma_{K'} = \operatorname{im} \Phi) existiert j_3(q) \in J, sodass y(q) := u(q) + j_3(q) \in K' die drei Kongruenzen
     
     
     erfüllt (genau hier tritt die Charakteristik-Bedingung 2 \neq 0 auf).
 * Fall g = d = e = 0, aber $h^ \ge 5s$* (z.B. h^* = 5s, 3m_2 = (D^2+3D-1) + 15s): Hier wären numerisch g = d = 0, n/v \to \infty und sogar die Kernungleichung 5s \le 12g + 24d + h^* erfüllt. Ob sich dieser Fall mit \pi-Brent und K^r = K' \oplus \Theta(J^3) realisieren lässt, ist der einzige verbleibende offene Angriffspunkt gegen n \le C \cdot v + C' \cdot (g + d) (ohne h^*).
Gerechnet: Sämtliche Dimensionen und Defekte für J = P_{D+1} (h^* = 0, d + e = 2g - (2n - 3), erzwungene Schranke g \ge n - 1, konkretes Brechen d = 3 - 2n < 0 bei g = 0); Blockdreiecks-Beweis für die volle Existenz bei g = 6m (r = 5D^2 + 26D + 33); Bilanz d + e = 2g - (D^2+3D-1) + 3m_2 - 3h^* für J = P_{D+1} \oplus J_2; exakte Syzygie \tilde{\xi}(q) \in \ker \sigma_{K'} und die 2-Faktor-Kongruenzen für y(q).
Skizze: Die Existenz einer generischen Spezialisierung mit gleichzeitig \det M \neq 0, \Omega = T und K35 folgt über nichtleere Zariski-offene Mengen über unendlichem K.
Offen: (1) Welches minimale g \in [n-1,\, 6m] für reines J = P_{D+1} noch volle \pi-Brent-Ergänzungen erlaubt (für n \le C v + C'(g+d) irrelevant, da g \ge n - 1 schon erzwungen ist). (2) Ob im erweiterten 2D-Modell J = P_{D+1} \oplus J_2 der Schlupfwinkel g = d = e = 0 mit h^* \ge 5s (der sogar die Kernungleichung erfüllt) an den \pi-Brent-Gleichungen scheitert oder realisierbar ist.
Warte auf dein OK für Schritt 4.
