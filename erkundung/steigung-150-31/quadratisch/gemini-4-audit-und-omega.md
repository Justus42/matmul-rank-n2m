Teil I: Unabhängige Prüfung von ChatGPTs neuen Prosabeweisen (339/70 & Astra A)
Gesamturteil: Beide neuen Prosabeweise von ChatGPT halten der vollständigen, isolierten Gegenprüfung stand ([Prosabeweis], 2 \ne 0, generischer bewegter Rahmen, ohne FE/SN2/FB/d=0/p=0). Bemerkenswerte strukturelle Einsicht: Weil 5n - 5v = 5s ist, verkürzt sich der neue 339/70-Beweis im Kern auf die direkte Verschärfung von (L7) von 5s \le 15g + 30d auf 5s \le 14g + 27d — er bleibt damit weiterhin unterhalb der V_0-Decke 39/8 = 4{,}875, schöpft diese aber noch weiter aus.
1. Zielraumabschätzung \dim HP_2 \le n + 5v [Prosabeweis, charakteristikfrei]
 * Schritt HP_1: Da a_1 V_0, a_2 V_0 \subseteq H, faktorisieren die beiden Abbildungen h \mapsto a_i h \bmod H (i = 1, 2) über H / V_0 (Dimension v = n - s). Also \dim HP_1 \le n + 2v.
 * Schritt HP_2: Für jedes h \in V_0 gilt a_1 h, a_2 h \in H, daher liegen a_1^2 h = a_1(a_1 h), a_1 a_2 h = a_1(a_2 h) und a_2^2 h = a_2(a_2 h) sämtlich in a_1 H + a_2 H \subseteq HP_1. Alle drei quadratischen Multiplikationen modulo HP_1 verschwinden somit auf V_0 und kosten jeweils höchstens v Dimensionen:
   
 * Fazit: Elementar, lückenlos, gilt charakteristikfrei in jedem skalierten Rahmen.
2. Quadratischer Kern Q3–Q6: \dim \mathcal{K}_2(L) \le q_{\rm err} + 3 \dim E_e für L \subseteq H_e [Prosabeweis, 2 ≠ 0]
 * Für (h_{ij})_{0 \le i \le j \le 2} \in \mathcal{K}_2(L) bilde die symmetrische Matrix M = (M_{ik}) über L \subseteq H_e mit M_{ii} = 2 h_{ii} und M_{ik} = M_{ki} = h_{ik} (i < k). Definiere die Zeilensummen j_i := \sum_{k=0}^2 a_k M_{ik} \in J und die drei Zeilenfehler e_i := u_1(M_{i1}) + u_2(M_{i2}) \in E_e (i = 0, 1, 2). Wegen \sum_i a_i j_i = 2 \sum_{i \le k} a_i a_k h_{ik} = 0 liegt j = (j_0, j_1, j_2) in J^3_0.
 * Aus u_k(h) = \pi(a_k h) - a_k \pi(h) + (b_k - a_k b_0) h (u_0 = 0) folgt für jedes h \in H_e wegen (\pi(h) + b_0 h)\vert{}_\Omega = 0 exakt \pi(a_k h)\vert{}_\Omega = -b_k h\vert{}_\Omega + u_k(h)\vert{}_\Omega. Summieren über k für Zeile m^{(i)} := (M_{i0}, M_{i1}, M_{i2}) ergibt
   
 * Multiplikation mit a_i, Summieren über i und Symmetrie M_{ik} = M_{ki} (also \sum_i a_i \Theta(m^{(i)}) = \sum_{i,k} a_i b_k M_{ik} = \Theta(j)) liefert auf \Omega:
   
 * Injektivität der linearen Abbildung (h_{ij}) \mapsto (u(j)\vert{}_\Omega,\ e_0\vert{}_\Omega,\ e_1\vert{}_\Omega,\ e_2\vert{}_\Omega) \in u(J^3_0)\vert{}_\Omega \times (E_e\vert{}_\Omega)^3:
   * Verschwinden alle vier Komponenten, folgt aus 2 \ne 0 zuerst \Theta(j)\vert{}_\Omega = 0. Da j \in J^3_0 auf Y automatisch \Theta(j)\vert{}_Y = 0 erfüllt, ist \Theta(j) = 0 auf ganz K^r; die Injektivität von \Theta erzwingt j = 0, also j_0 = j_1 = j_2 = 0.
   * Damit liegt jede Zeile m^{(i)} selbst in J^3_0. Einsetzen von j_i = 0 und e_i\vert{}_\Omega = 0 in \pi(j_i)\vert{}_\Omega = -\Theta(m^{(i)})\vert{}_\Omega + e_i\vert{}_\Omega gibt \Theta(m^{(i)})\vert{}_\Omega = 0, wegen m^{(i)} \in J^3_0 wieder \Theta(m^{(i)}) = 0, und \Theta-Injektivität liefert M = 0, also (h_{ij}) = 0 (2 \ne 0).
 * Folglich gilt sogar in jedem skalierten Rahmen bei 2 \ne 0: \dim \mathcal{K}_2(L) \le q_{\rm err} + 3 \dim(E_e\vert{}_\Omega) \le q_{\rm err} + 3 \dim E_e. Lückenlos.
3. Fehlerhaushalt und Budgetrechnung zu (Q13) / 339/70 [Prosabeweis]
 * Rang-Nullität auf H_e^6 \to HP_2 gibt 6(n - b_e) \le n + 5v + q_{\rm err} + 3\dim E_e. Mit 5n - 5v = 5s ist das exakt
   
 * Mit \dim E_e \le 2r_e, (L5) (b_e + r_e \le 2g + 4d) und (L3a) (q_{\rm err} \le 2g + 3d) passen die Koeffizienten 6 und 3 exakt in das 1:2-Verhältnis von \dim E_e \le 2r_e:
   
 * Einsetzen in (DIM2) (3m - 8x + 10g + 15d + 15e + 5h_* = 5s) ergibt 3m + 15e + 5h_* \le 8x + 4g + 12d. Substitution von 12d = 6x - 6v - 6g - 12e - 6h_* aus 6 \times \text{(DIM1)} liefert exakt (Q13):
   
 * Wegen Nichtnegativität aller Terme links folgt 3m \le 14(5r - 24m) \iff 339m \le 70r, also R_K(\langle 3,2,m\rangle) \ge \frac{339}{70}m \approx 4{,}842857\,m (+9/2170 über 150/31). Kein Fehler, direkt auf Basis von PR 386 formalisierbar.
4. Zweites Ergebnis (Falsifikationstest für Astra A) [Prosabeweis, 2 ≠ 0]
 * \rho_H \ge 2s: Die beiden Koszul-Einbettungen w \mapsto (-a_1 w, w, 0) und w \mapsto (-a_2 w, 0, w) von V_0 in R_H := \ker(\sigma_H : H^3 \to J) bilden eine direkte Summe (alternativ: \rho_H = 3n - \dim HP_1 \ge 3n - (n + 2v) = 2s).
 * Symmetrisierung \Sigma : R_H^3 \to \mathcal{K}_2(H) mit M = R + R^T (h_{ii} = r^{(i)}_i, h_{ij} = r^{(i)}_j + r^{(j)}_i): Das Bild liegt in \mathcal{K}_2(H), und \ker \Sigma besteht genau aus den schiefsymmetrischen 3 \times 3-Matrizen über H mit Zeilen in R_H, die exakt durch x \in V_0 (y = a_1 x, z = a_2 x) parametrisiert sind. Also \dim(\operatorname{im} \Sigma) = 3\rho_H - s (charakteristikfrei).
 * Zeilenkontraktion \Phi_{\rm row} : \mathcal{K}_2(H) \to J^3_0: Für M = R + R^T \in \operatorname{im} \Sigma landet \Phi_{\rm row}(M) im (3n - s)-dimensionalen Koszul-Unterraum \mathcal{K}_{\rm Kosz}(H) \subseteq J^3_0. Umgekehrt liefert jedes M \in \mathcal{K}_2(H) mit \Phi_{\rm row}(M) = k_1(h_1) + k_2(h_2) + k_3(h_3) \in \mathcal{K}_{\rm Kosz}(H) über die zugehörige schiefsymmetrische Matrix A bei 2 \ne 0 die Zerlegung R := \frac{1}{2}(M + A) \in R_H^3 mit R + R^T = M. Daher induziert \Phi_{\rm row} eine Injektion \mathcal{K}_2(H) / \operatorname{im} \Sigma \hookrightarrow J^3_0 / \mathcal{K}_{\rm Kosz}(H), sodass
   
   
   (Kleine Präzisierung: Für $\chi \le h_$ wird 2 \ne 0 benötigt; da Astra A ohnehin 2 \ne 0 voraussetzt, ist das unproblematisch.)*
 * Falsifikationsschranke: Mit \rho_H \ge 2s, \chi \ge 0 und \dim \mathcal{K}_2(H_{N3}) \le q_{\rm err} \le 2g + 3d folgt t_2 \ge 5s - q_{\rm err} \ge 5s - 2g - 3d. Astra A (t_2 \le 4g + 4d) erzwingt damit tatsächlich 5s \le 6g + 7d. Lückenlos.
Teil II: Charakteristik-2-Linie — Unterschritt 2.2 (Struktur von W_\lambda = w_\lambda(\ker u_\lambda))
Wir arbeiten im bewegten Rahmen über F_T = L(z) mit \operatorname{char} K = 2, y := z^2, L(y) = \ker(\partial_z), K_1 := \{(\xi, \eta) \in F_T^{2m} : R_\lambda(z;\xi,\eta) = 0,\ C_1(\xi,\eta) = 0\} \cong \ker(u_\lambda\vert{}_{H_\lambda}) und W_\lambda := w_\lambda(\ker(u_\lambda\vert{}_{H_\lambda})) (\dim W_\lambda = \omega_\lambda).
1. Entkopplung in ein y-Matrizenbüschel & Rolle der höheren Hasse-Ableitungen [Prosabeweis]
 * Reduktion auf L(z^2): In Charakteristik 2 lautet das Definitionsgleichungssystem von K_1
   
   
   wobei C_0, C_1, C_2 sämtlich Einträge im Konstantenkörper L besitzen. Die einzige z-Abhängigkeit ist y = z^2. Deshalb besitzt K_1 eine Basis in L(y)^{2m}.
 * Alle Hasse-Ableitungen auf einmal: Da C_1 konstante Einträge hat, liefert \Phi_t(C_1(\xi,\eta)) = 0 in F_T[[t]] sofort C_1(\xi^{[k]}, \eta^{[k]}) = 0 für alle k \ge 0. Die Koeffizientengleichung [t^k] von R_\lambda(z+t;\xi(z+t),\eta(z+t)) = 0 kollabiert damit für alle k \ge 0 auf
   
   
   Auf der L(y)-Basis von K_1 verschwinden alle ungeraden Hasse-Ableitungen, und D^{[2]} ist schlicht die gewöhnliche Derivation \partial_y = \frac{d}{dy} auf L(y):
   * k = 2: w_\lambda(h) = q_z \eta^{[2]} + \ell q_z \xi^{[2]} \in S_\lambda (C4).
   * k = 4: b_0 \pi(q_z \eta^{[2]}) + b_\lambda \pi(q_z \xi^{[2]}) = q_z \eta^{[4]} + \ell q_z \xi^{[4]} \in S_\lambda, während C_1(\xi^{[2]}, \eta^{[2]}) = 0 gerade \pi(q_z \eta^{[2]}) + \ell \pi(q_z \xi^{[2]}) = b_0 w_\lambda(h) + c_\lambda q_z \xi^{[2]} liefert.
 * Exakte Charakterisierung von \omega_\lambda über das Büschel: Auf K_1 gilt w_\lambda(h) = 0 \iff C_2(\xi,\eta) = 0 \iff C_0(\xi,\eta) = C_1(\xi,\eta) = C_2(\xi,\eta) = 0. Der Kern von w_\lambda\vert{}_{K_1} besteht also exakt aus den konstanten Lösungen K_{\rm const} = (\ker C_0 \cap \ker C_1 \cap \ker C_2) \otimes_L F_T (Dimension f_\lambda). Folglich zählt \omega_\lambda = \dim K_1 - f_\lambda in der Kronecker-Normalform des linearen Büschels (C_0 + y C_2)\vert{}_{\ker C_1} genau die Anzahl der nichtkonstanten Kronecker-Spaltenblöcke mit Minimalgrad \epsilon \ge 1.
2. Verschärfte Einschließung & die unskalierte y-Identität [Prosabeweis]
 * Schärfere Zielmenge: Wegen 2 = 0 gilt \pi(h) + b_0 h = \kappa(h) \in K', sodass (D2*) auf K_1 exakt w_\lambda(h) = c_\lambda \kappa(h) ergibt. Zusammen mit (C4) folgt
   
 * Unskalierte F_0-Identität (spezifisch für 2 = 0): Im bewegten Rahmen gilt K' = A_0(z)^{-1} K'_{\rm raw} mit K'_{\rm raw} = \ker C \subseteq L^r, c_\lambda(z) = \Delta_\lambda / (A_0^2 + y B_0^2) (\Delta_\lambda = A_0 B_\lambda + A_\lambda B_0 \in L^r) und wegen 2 = 0 exakt
   
   
   (die 2z B_0 p_\beta \xi-Terme fallen exakt bei 2 = 0 heraus). Einsetzen in A_0(z) w_\lambda(h) = C_2(\xi, \eta) = A_0(z) c_\lambda \kappa(h) liefert für jedes (\xi, \eta) \in K_1 die polynomiale Identität in L(y)^r:
   
 * L1-Zerlegung von \omega_\lambda: Da W_\lambda \subseteq S_\lambda \subseteq S, gilt nach (L1) \dim(W_\lambda \cap L_0) \le d und daher
   
3. Nüchterne Diagnose des verbleibenden Engpasses ([offen / zu prüfen])
 * Warum B(W_\lambda) und [t^4] das \tau-Problem nicht lokal brechen: Anders als bei u_\lambda (wo B(u_\lambda(h)) = -P(c_\lambda \kappa(h)) \in P(c_\lambda K') den Grad in b senkt und \le g+d kostet), ergibt B(w_\lambda(h)) = P(b_0 c_\lambda \kappa(h)) einen in b quadratischen Term, der nicht mehr in P(c_\lambda K') liegt. Auch das Multiplizieren der C_1(\xi^{[2]},\eta^{[2]})=0-Relation mit b_0 liefert lediglich b_0^2 y_0 + b_0 b_\lambda y_1 \in K'', was bereits aus (B2) folgt und P(b_0 w_\lambda(h)) unbeschränkt lässt.
 * Kernunterschied zu 2 \ne 0: Bei 2 \ne 0 koppelt der 2z C_2-Term in R_\lambda'(z) = C_1 + 2z C_2 den zweiten Fehler C_2 beim Ableiten zwingend zurück in E_\lambda. Bei 2 = 0 entkoppelt C_1 vollständig von z: Selbst im defektfreien Grenzfall g = d = 0 schließt keine der lokalen Brent-Projektionen nichtkonstante Kronecker-Blöcke (\epsilon \ge 1) von (C_0 + y C_2)\vert{}_{\ker C_1} aus.
 * Einziger bisher ungenutzter Hebel aus Unterschritt 2.2: Die neue Identität (A_0^2 + y B_0^2) C_2(\xi, \eta) = \Delta_\lambda F_0 \xi erzwingt auf jeder polynomialen Kronecker-Lösung (\xi(y), \eta(y)) der Ordnung \epsilon \ge 1 koordinatenweise Teilbarkeit (A_{0,t}^2 + y B_{0,t}^2) \mid (F_0 \xi(y))_t für alle t \in \Omega, koppelt also \omega_\lambda direkt an die Diagonalpolstruktur von \rho_t = A_{0,t}^2 / B_{0,t}^2 auf \operatorname{im}(F_0)\vert{}_\Omega (und damit an k_0 = \dim \ker F_0).
In Unterschritt 2.3 prüfe ich gezielt, ob diese polynomiale Teilbarkeitsbedingung bzw. die Kopplung an k_0 / (CHAR2) eine echte Schranke für \omega_\lambda liefert — oder ob wir daraus ein exaktes Diagnose- und Falsifikationsprotokoll für den Codex-Lauf über \mathbb{F}_{2^{16}} formulieren sollten. Soll ich mit Unterschritt 2.3 weitermachen? Ich warte auf dein „weiter“.
