Ergebnis von Schritt 1: ChatGPTs Hasse-Ableitungsbeweis (C4)–(C6) hält der isolierten Feinprüfung in Charakteristik 2 vollständig stand ([Prosabeweis]). Darüber hinaus liefert die Kombination desselben Charakteristik-2-Ranghaushalts mit (L6) statt (C6) eine deutlich schärfere Grundungleichung, in der g und d komplett von der rechten Seite verschwinden, sowie eine strukturelle Invarianzeigenschaft von \ker(u_\lambda\vert{}_{H_\lambda}) für Schritt 3.
1. Feinprüfung des Hasse-Schmidt-Schritts: (C4) und (C5) [Prosabeweis]
Körpererweiterung und formale Potenzreihe: Ausgehend von einem skalierten Verfahren ohne Null-\alpha-Summanden über K (\operatorname{char} K = 2) geht man wie in PR 370 über eine unendliche Erweiterung (z. B. K(u_1, u_2)) zu einem generischen Zeilen-0-Rahmen über, sodass (A_{t,0}, B_{t,0}) \neq (0,0) für alle t gilt, und setzt L = K(u_1, u_2, T) sowie F_T = L(z). (Alternativ lässt sich T \in K(u_1, u_2) als Konstante außerhalb endlich vieler Polynomnullstellen wählen; in beiden Fällen ist T konstant unter z-Ableitungen.)
 * Wohldefiniertheit ohne Separabilität oder Division durch 2: Der L-Algebra-Homomorphismus \Phi_t : L[z] \to L[z][[t]], z \mapsto z + t, setzt sich eindeutig zu einer Einbettung \Phi_t : F_T \hookrightarrow F_T[[t]] fort, da für jedes Q \in L[z] \setminus \{0\} der konstante Term von Q(z+t) gleich Q(z) \in F_T^\times und damit invertierbar in F_T[[t]] ist. Für jedes f \in F_T gilt
   
   
   mit D^{[1]} = \partial_z und der zweiten Hasse-Schmidt-Ableitung D^{[2]} = (\cdot)^{[2]}.
 * Exakte Koeffizienten von R_\lambda: Für h = q_z \xi \in H_\lambda mit eindeutiger Fortsetzung q_z \eta = \ell h (\xi, \eta \in F_T^m) lautet
   
   
   mit C_1(u, v) = (B_0 q v - A_0 p_\beta v) - (B_\lambda q u - A_\lambda p_\beta u) und C_2(u, v) = -B_0 p_\beta v + B_\lambda p_\beta u. Die Auswertungen
   
   
   gelten charakteristikfrei.
 * Koeffizientenvergleich in F_T[[t]]: Die Identität R_\lambda(z+t; u, v) = R_\lambda(z; u, v) + t R_\lambda'(z; u, v) + t^2 C_2(u, v) ist exakt in jeder Charakteristik. Koordinatenweise Anwendung von \Phi_t auf R_\lambda(z; \xi, \eta) = 0 liefert:
   * [t^0]:\ R_\lambda(z; \xi, \eta) = 0,
   * [t^1]:\ R_\lambda(z; \dot\xi, \dot\eta) + R_\lambda'(z; \xi, \eta) = 0,
   * [t^2]:\ R_\lambda(z; \xi^{[2]}, \eta^{[2]}) + R_\lambda'(z; \dot\xi, \dot\eta) + C_2(\xi, \eta) = 0.
 * Spezialisierung auf \operatorname{char} K = 2 und h \in \ker(u_\lambda\vert{}_{H_\lambda}):
   * Wegen 2 = 0 fällt der 2z C_2-Term weg; es gilt R_\lambda'(z; u, v) = C_1(u, v), und alle Einträge des Operators C_1 liegen im Konstantenkörper L = \ker \partial_z.
   * Aus u_\lambda(h) = 0 folgt C_1(\xi, \eta) = 0 in F_T^r. Differenzieren nach z liefert direkt C_1(\dot\xi, \dot\eta) = 0, also R_\lambda'(z; \dot\xi, \dot\eta) = 0. Eine F_T-Linearität von \partial_z oder (\cdot)^{[2]} wird nirgends benötigt; das Argument ist punktweise.
   * Einsetzen in [t^2] und Division durch den koordinatenweise invertierbaren Vektor A_0(z) ergibt
     
   * Da (D2*) b_0 u_\lambda(h) - w_\lambda(h) = c_\lambda(\pi(h) + b_0 h) charakteristikfrei gilt, folgt aus u_\lambda(h) = 0 sofort (0, w_\lambda(h)) \in D und damit w_\lambda(h) \in K' \cap K^\Omega = U.
   * Zusammen ergibt sich (C4) w_\lambda(\ker(u_\lambda\vert{}_{H_\lambda})) \subseteq S_\lambda \cap U. Das völlig analoge Argument für R(X; \xi) = \sum_{i=0}^2 A_i(X) q_X \xi_i auf J^3_0 liefert Q(j) = \sum_i a_i q_z \xi_i^{[2]} \in S \cap U, also (C5).
> Nebenbefund aus [t^1] für Schritt 3 ([Prosabeweis]): Bei 2 = 0 erzwingt u_\lambda(h) = 0 neben R_\lambda(z; \dot\xi, \dot\eta) = 0 (also h' := q_z \dot\xi \in H_\lambda) zugleich C_1(\dot\xi, \dot\eta) = 0, also u_\lambda(h') = 0. In Charakteristik 2 ist der Kern \ker(u_\lambda\vert{}_{H_\lambda}) daher \partial_z-invariant (während bei 2 \neq 0 genau u_\lambda(h') = -2 w_\lambda(h) gilt).
> 
2. Feinprüfung von (C1), (L3b), (L5) und (C6) bei 2 = 0 [Prosabeweis]
 * (L1), (P2), (L2) und (L3b): Sämtliche Bausteine für \varepsilon_\lambda \le g + 2d sind charakteristikfrei. Einzige heikle Stelle war die Projektionsformel B(u_\lambda(h)) = -P(c_\lambda \kappa(h)) über \pi(h) + b_0 h = 2\pi(h) - \kappa(h): Bei 2 = 0 vereinfacht sich das sogar direkt zu \pi(h) + b_0 h = \kappa(h).
 * (L5) bei 2 = 0: Die Kerngleichheit \ker(F_\lambda\vert{}_H) = \ker(u_\lambda\vert{}_{H_e}) folgt allein aus (D2*) und c_\lambda(t) \neq 0 auf \Omega, bleibt also charakteristikfrei gültig. Mit Rang-Nullität und (C4) folgt
   
 * (C1) und (C6): Aus R_i(z+t) = -t A_0(z) u_i(h) - t^2 A_0(z) w_i(h) folgt charakteristikfrei R_1 \equiv R_2 \equiv 0 \iff F_1(h) = F_2(h) = 0 \iff h \in H_e \text{ und } u_1(h) = u_2(h) = 0, also exakt n - f = b_e + \operatorname{rk}((u_1, u_2)\vert{}_{H_e}). Da E_e = u_1(H_e) + u_2(H_e) \subseteq S \cap L_0 (Dimension \le d nach L1/L2) und \operatorname{rk}((u_1, u_2)\vert{}_{H_e}) \le 2r_e mit r_e \le \dim E_e \le d, folgt (C6) n - f \le g + 3d + \mu_\lambda. Auch ChatGPTs nachfolgende Arithmetik 4m + 15e \le 24x + 15\mu_\lambda und die Steigung \frac{24}{5} + \frac{4}{120 + 75C} für \mu_\lambda \le Cx sind exakt.
3. Verschärfung in Schritt 1: Verwertung über (L6) statt (C6) [Prosabeweis]
Nutzt man denselben Charakteristik-2-Ranghaushalt b_e + r_e \le g + 2d + \mu_\lambda nicht in (C6), sondern direkt in der ebenfalls vollständig charakteristikfreien Koszul-Schranke (L6) (2\dim(V_0 \cap H_e) \le b_e + \min(d, 2r_e)), erhält man eine deutlich stärkere Ungleichung:
 * Aus \dim(V_0 \cap H_e) \ge s - b_e und (L6) folgt charakteristikfrei
   
 * Einsetzen von 10s \le 15g + 30d + 15\mu_\lambda in 2 \times \text{(DIM2)} (10s = 6m - 16x + 20g + 30d + 30e + 10h_*) kürzt 30d vollständig weg und belässt 5g auf der linken Seite:
   
 * Ertrag & Plausibilitätscheck:
   * Für jedes \mu_\lambda \le C x ergibt sich 6m \le (16 + 15C)x, also
     
     
     Das dominiert die (C6)-Route (\frac{24}{5} + \frac{4}{120 + 75C}) für jedes C \ge 0 (z. B. erreicht C = 1 bereits exakt 150/31 \approx 4{,}8387 statt 4{,}8205).
   * Ersetzt man probehalber \mu_\lambda durch die 2 \neq 0-Schranke \varepsilon_\lambda \le g + 2d = x - v - 2e - h_*, reproduziert die Ungleichung exakt (S2): 6m + 15v + 60e + 25h_* + 5g \le 31x.
Vorschau auf Schritt 2: Obwohl (C4)–(C6) und die schärfere (L6)-Variante algebraisch sauber stehen, springt für die Zielgröße \mu_\lambda = \dim((J + \ell J) \cap K^\Omega) sofort ein harter Lackmustest ins Auge: Da J \subseteq S_\lambda \subseteq K' stets Dimension m hat, gilt automatisch \mu_\lambda \ge \dim(J \cap K^\Omega) \ge m - \vert{}Y\vert{} — im Extremfall \vert{}Y\vert{} = 0 also \mu_\lambda \ge m.
Soll ich mit Schritt 2 fortfahren und prüfen, ob T7, T17 und L1 überhaupt eine \tau- bzw. \vert{}Y\vert{}-freie Schranke für \mu_\lambda zulassen (oder ob wir damit direkt die Notwendigkeit von Schritt 3 begründen)? Ich warte auf dein „OK“ / „weiter“.
