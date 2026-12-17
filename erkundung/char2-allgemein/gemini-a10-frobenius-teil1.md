Außerhalb der Stufen, ungeprüft, kein Status.
Arbeitsplan für den Auftrag (A_{10} mit j=1, Char. 2, L=17, echte Nichtinzidenz)
 * Teilschritt 1 (dieser Schritt): Lesestand, Abgrenzung zu Astra #1418 (Bestätigung, dass Auftragspunkt 1 greift), explizite Rolle von j=1 in der Frobenius-Projektion \rho : \mathcal V \to V_{\mathrm{Frob}}, Beweis der elementaren Vollständige-Inzidenz-Obstruktion in V_{\mathrm{Frob}} (ohne A_9-Lean) und daraus der unbedingte Ausschluss \rho(k) \neq 0 mit \vert{}K_{\mathrm{Frob}}\vert{} \ge 3.
 * Teilschritt 2 (nach deinem OK): Vollständige Frobenius-Klassifikation kleiner Defektträger K_{\mathrm{Frob}} (\vert{}K_{\mathrm{Frob}}\vert{} = 3, 4, 5): unbedingter Ausschluss aller nichtinzidenten Fünfpunkt-Frobeniusträger (r_\omega^{\mathrm{Frob}} \ge 6), vollständiger Ausschluss aller nichtkollinearen Viererträger (\vert{}K_{\mathrm{Frob}}\vert{} = 4), Verschärfung für vier kollineare Punkte (r_\omega^{\mathrm{Frob}} \ge 7) und exakte Analyse der 5-Bogen-Defekte auf einem glatten Kegelschnitt.
 * Teilschritt 3 (nach deinem OK): Globale Vereinbarkeit der einzelnen Defektrichtung D_{\mathrm{op}} = Fk mit dem Frobenius-Abschluss (L=17) — entweder globaler Ausschluss weiterer Zweige bzw. des gesamten Nichtinzidenzfalls, oder Isolierung der ersten nicht ableitbaren Implikation mit explizitem kleinem Gegenmodell (und genauer Benennung der fehlenden Brent-Bedingung) — anschließend Zusammenführung als kurzer Markdown-Bericht für Claude.
Teilschritt 1: Lesestand, Abgrenzung und unbedingter Ausschluss von \rho(k) = 0
1.1 Lesestand und Abgrenzung gegen Astra #1418
Übernommen (Quelle):
 * Lesestand: Hauptdossier 02d22491a3e438a583116fd5a039c7c160972179 (Merge #1422, 16.12.2026) samt Anhängen A–M sowie Nachtrag 8cf7d606ce34ada8e3c5b2a3a20a61d11ada452d (Merge #1437, 17.12.2026).
 * Was Astra #1418 (codex-astra-a10-a11.md, Prosa, noch nicht gegengelesen) in A_{10} erledigt hat:
   * §6: Jeder reine Träger hat exakt drei Punkte (beide Charakteristiken, L \in \{17, 18\}).
   * §7: Im Charakteristik-2-Frobeniuszweig L = 17 fällt die gesamte Geradenlage (S_\omega \subset L_\omega für alle 11 Stellen, für beide Defekthaushalte u_\Omega = 9 und u_\Omega = 8).
   * §8.1: Bei L = 18 fällt ein Teilbereich der Geradenlage (paarweise verschiedene h_\omega, keine gemeinsame Nullstelle von \kappa auf Rohgeraden, 2D-Spann der eingeschränkten Kubiken).
 * Status von Auftragspunkt 1: Auch nach dem Nachtrag #1437 ist in Charakteristik 2 bei L = 17 genau der echte Nichtinzidenzfall (u_\Omega = 8, \dim D_{\mathrm{op}} = 1, \exists\omega\in\Omega mit s_\omega \neq 0) offen. Damit greift Auftragspunkt 1 (keine Arbeit an L = 18, keine Übertragung auf A_{11}/A_{12}).
1.2 Rahmen, Frobenius-Projektion und explizite Nutzung von j = 1
Übernommen (Quelle: AF §§0–3, §6.1; GO §§1–3; Astra §7.1 — Prosa-Eingänge, nicht neu aus Brent hergeleitet):
Arbeite über dem algebraischen Abschluss F in Charakteristik 2 im fixierten A_{10}-Frobeniusrahmen (r=49, m=10, L=17, j=m-9=1):
 * A = F^3, H_c = F^3 (Frobeniusbasis), G_0 = F (\dim G_0 = j = 1), W = (A\otimes H_c)\oplus G_0 (\dim W = 10), E = A\otimes W (\dim E = 30).
 * \mathcal V = \mathcal X^\perp \subset E (\dim\mathcal V = 19) zerfällt direkt als \mathcal V = \bigoplus_{P\in\mathcal Y} X_P mit P_0 = 1 (generische affine Karte X_0, die die endlich vielen Y-Punkte und \Omega-a-Punkte meidet) und
   
   
   wobei \ell \in \mathcal P_1\setminus\{0\} (L_0 := \{\ell = 0\}) und F_2 \in (\mathcal P_2)^3.
 * T, N \in \operatorname{End}(\mathcal V) erhalten jeden Block X_P.
 * 11 \Omega-Stellen mit unabhängigen a_\omega, b_\omega \in A (a_{\omega,0} = 1), Normalen n_\omega = a_\omega\times b_\omega, \nu_\omega = n_\omega^{[2]}, q_\omega = (a_\omega\otimes h_\omega, x_\omega), p_\omega = (b_\omega\otimes h_\omega, y_\omega), z_\omega = a_\omega\otimes q_\omega, Tz_\omega = b_\omega\otimes q_\omega + a_\omega\otimes p_\omega, Nz_\omega = b_\omega\otimes p_\omega.
 * Operatordefekt: D_{\mathrm{op}} = \ker(\pi_0, \pi_0 T, \pi_0 N) = Fk (k \neq 0, u_\Omega = 8), mit A_{n_\omega} z_\omega = s_\omega k, also blockweise
   
   
   und mindestens ein \omega \in \Omega hat s_\omega \neq 0 (echte Nichtinzidenz).
Explizite Nutzung von j = 1:
 * (Alle 11 \Omega-Stellen sind H-aktiv): Da p_\omega, q_\omega \in W nach AF (12) linear unabhängig sind und \dim G_0 = j = 1 gilt, ist h_\omega = 0 unmöglich (sonst lägen p_\omega, q_\omega beide im eindimensionalen Raum G_0). Folglich gilt h_\omega = \lambda_\omega \nu_\omega mit \lambda_\omega \neq 0 für alle elf Stellen, und die elf Normalen n_\omega haben nach AF §2.3, §6.1 Kubik-Auswertungsrang 10 (insbesondere mindestens 10 verschiedene Rohgeraden L_\omega).
 * (Exakte Projektion auf V_{\mathrm{Frob}}): Sei \rho : E \to A\otimes A\otimes H_c das Weglassen der einzigen Ergänzungskoordinate, und V_{\mathrm{Frob}} := \ker(\operatorname{tr} : \Gamma^2 A \otimes H_c \to F) (\dim V_{\mathrm{Frob}} = 6\cdot 3 - 1 = 17, wobei \Gamma^2 A \subset A\otimes A der 6-dimensionale Raum symmetrischer 3\times 3-Tensoren und \operatorname{tr}(u) = \sum_{i=0}^2 u_{ii,i} ist). Es gilt \rho(\mathcal V) \subseteq V_{\mathrm{Frob}}, und der Kern
   
   
   hat wegen j = 1 exakt Dimension 2. Wegen \dim\mathcal V = 19 folgt \dim\rho(\mathcal V) = 19 - 2 = 17, also exakt \rho(\mathcal V) = V_{\mathrm{Frob}}.
(Hinweis: Wir setzen keine T,N-Invarianz von K_G und keine Frobenius-Stabilität von k voraus; im Gegenteil wird \rho(k) \neq 0 im Folgenden unmittelbar aus den Gleichungen bewiesen.)
1.3 Vollständige-Inzidenz-Obstruktion in V_{\mathrm{Frob}} und Beweis von \rho(k) \neq 0
Satz 1.1 (Vollständige-Inzidenz-Obstruktion in V_{\mathrm{Frob}}) — hergeleitet (Prosa). Es existieren keine direkte Summenzerlegung V_{\mathrm{Frob}} = \bigoplus_{P\in\mathcal Y'} \bar X_P mit \bar X_P \subseteq P^2\otimes (P^{[2]})^\perp (\bar d_P := \dim\bar X_P \in \{1, 2\}, \sum_P \bar d_P = 17) und keine Menge \mathcal L_{\mathrm{dist}} von mindestens 10 paarweise verschiedenen projektiven Geraden L \subset \mathbb P^2 mit Kubik-Auswertungsrang 10 ihrer Normalen n_L, sodass für jede Gerade L \in \mathcal L_{\mathrm{dist}} gilt:

Beweis. Fixiere eine Gerade L \in \mathcal L_{\mathrm{dist}} und wähle homogene Koordinaten auf \mathbb P^2 mit L = \{X_2 = 0\} sowie die Frobenius-duale Basis auf H_c (also \nu_L = (0,0,1)). Für jeden Punkt P = (r,s,0) \in \mathcal Y'\cap L gilt (P^{[2]})^\perp = \operatorname{span}((s^2, r^2, 0), (0,0,1)). Setze


Dann ist \dim\bar X_L = m_L + j_L. Betrachte die Querprojektion q_L : \bar X_L \to \Gamma^2(\ker n_L)\otimes (H_c/F\nu_L). Ihr Kern ist \bar X_L \cap (\Gamma^2(\ker n_L)\otimes F\nu_L) = \bar X_L \cap U_L = U_L (Dimension 3). Jeder der j_L Punkte liefert in \operatorname{im} q_L ein Nichtnullvielfaches von (r^2, rs, s^2)\otimes (s^2, r^2), dessen Einträge bis auf Wiederholung exakt die 5 binären Quartikmonome r^4, r^3 s, r^2 s^2, r s^3, s^4 sind. An j_L verschiedenen Punkten von \mathbb P^1 hat deren Auswertungsmatrix Rang \min(5, j_L). Also gilt


Damit ist jedes L \in \mathcal L_{\mathrm{dist}} entweder regulär (j_L \le 5 \implies m_L = 3, genau 3 markierte Punkte) oder eine Ausnahmegerade (j_L \ge 6 \implies \dim\bar X_L = 8). Sei e die Anzahl der Ausnahmegeraden in \mathcal L_{\mathrm{dist}}.
 * Fall e \ge 3: Wähle drei verschiedene Ausnahmegeraden E_1, E_2, E_3. Da \bigoplus_{P\in\mathcal Y'} \bar X_P eine direkte Summe ist und \bar d_P \le 2 gilt:
   * Sind E_1, E_2, E_3 konkurrent in einem Punkt P, so gilt \dim(\bar X_{E_1} + \bar X_{E_2} + \bar X_{E_3}) = 24 - 2\bar d_P \ge 20 > 17.
   * Bilden sie ein Dreieck mit drei verschiedenen Ecken Q_{12}, Q_{13}, Q_{23}, so gilt \dim(\bar X_{E_1} + \bar X_{E_2} + \bar X_{E_3}) = 24 - (\bar d_{Q_{12}} + \bar d_{Q_{13}} + \bar d_{Q_{23}}) \ge 24 - 6 = 18 > 17.
 * Fall e = 2: Die zwei Ausnahmegeraden E_1, E_2 überdecken mindestens 8 + 8 - 2 = 14 Dimensionen, sodass außerhalb von E_1\cup E_2 höchstens 3 Blockdimensionen verbleiben. Jede der mindestens 8 regulären Geraden L \in \mathcal L_{\mathrm{dist}}\setminus\{E_1, E_2\} hat m_L = 3 markierte Punkte, davon höchstens 2 auf E_1\cup E_2, also mindestens einen außerhalb.
   * Liegen außerhalb höchstens 2 Punkte von \mathcal Y', so liegen alle \ge 8 regulären Normalen auf der Vereinigung von höchstens 2 dualen Geraden. Die Kubiken, die auf zwei dualen Geraden verschwinden, haben Dimension \ge 3, sodass der Auswertungsrang auf diesen Normalen höchstens 10 - 3 = 7 beträgt; zusammen mit E_1, E_2 ist der Gesamtrang \le 9 < 10, Widerspruch.
   * Liegen außerhalb genau 3 Punkte von \mathcal Y', so hat jeder Dimension \bar d_Q = 1. Da verschiedene Geraden wegen der Frobenius-Injektivität in Charakteristik 2 verschiedene Richtungen \nu_L = n_L^{[2]} besitzen, kann jeder eindimensionale Block von höchstens einer regulären Geraden markiert werden. Das erlaubt höchstens 3 < 8 reguläre Geraden, Widerspruch.
 * Fall e = 1: \dim\bar X_E = 8 lässt außerhalb von E genau 9 Blockdimensionen übrig. Setze S_1 := \{Q\notin E : \bar d_Q = 1\} (\vert{}S_1\vert{} = a_1) und S_2 := \{Q\notin E : \bar d_Q = 2\} (\vert{}S_2\vert{} = a_2), also a_1 + 2a_2 = 9. Jede der \vert{}R\vert{} \ge 9 regulären Geraden L \in R := \mathcal L_{\mathrm{dist}}\setminus\{E\} markiert mindestens 2 Punkte in S_1\cup S_2. Zerlege R = R_{22}\sqcup R_{12}\sqcup R_{11} je nachdem, ob L mindestens zwei Punkte in S_2, genau einen in S_1 und einen in S_2, oder mindestens zwei in S_1 markiert. Da je zwei Geraden höchstens einen Punkt teilen und jeder Punkt in S_1 von höchstens einer Geraden markiert wird, gelten \vert{}R_{22}\vert{} \le \binom{a_2}{2} und \vert{}R_{12}\vert{} + 2\vert{}R_{11}\vert{} \le a_1.
   * Für a_2 = 0 ist R_{22} = R_{12} = \varnothing, also \vert{}R\vert{} = \vert{}R_{11}\vert{} \le \lfloor 9/2\rfloor = 4 < 9.
   * Für a_2 \in \{1, 2, 3, 4\} gilt \vert{}R\vert{} \le \binom{a_2}{2} + a_1 = \binom{a_2}{2} + 9 - 2a_2 \in \{7, 6, 6, 7\}, stets < 9, Widerspruch.
 * Fall e = 0: Alle \vert{}R\vert{} \ge 10 Geraden in R := \mathcal L_{\mathrm{dist}} sind regulär mit m_L = 3. Mit S_1 = \{Q\in\mathcal Y' : \bar d_Q = 1\} (\vert{}S_1\vert{} = a_1) und S_2 = \{Q\in\mathcal Y' : \bar d_Q = 2\} (\vert{}S_2\vert{} = a_2) gilt a_1 + 2a_2 = 17. Zerlege R = R_0\sqcup R_1\sqcup R_2\sqcup R_3 nach der Zahl j der markierten Punkte in S_1 (also 3-j in S_2, r_j = \vert{}R_j\vert{}). Dann gelten r_1 + 2r_2 + 3r_3 \le a_1 und 3r_0 + r_1 \le \binom{a_2}{2}.
   * Für a_2 = 0: r_0=r_1=r_2=0 \implies \vert{}R\vert{} = r_3 \le \lfloor 17/3\rfloor = 5 < 10.
   * Für a_2 = 1: r_0=r_1=0 \implies \vert{}R\vert{} = r_2+r_3 \le \lfloor 15/2\rfloor = 7 < 10.
   * Für a_2 \in \{2,\dots,7\}: Mit r_0 \le (\binom{a_2}{2}-r_1)/3, r_2+r_3 \le (a_1-r_1)/2 und r_1 \le \min(a_1, \binom{a_2}{2}) folgt
     
     
     Für a_2 = 2, 3, 4, 5, 6, 7 liefert dies die ganzzahligen Obergrenzen 7, 7, 7, 8, 8, 9, alle < 10.
   * Für a_2 = 8, a_1 = 1: Es folgen r_2 = r_3 = 0 und r_1 \in \{0, 1\}. Bei r_1 = 0 ist 3r_0 \le 28 \implies \vert{}R\vert{} \le 9 < 10. Bei r_1 = 1 erzwingt \vert{}R\vert{} = r_0 + 1 \ge 10 sofort r_0 = 9 und 3r_0 + r_1 = 28 = \binom{8}{2}. Die 9 Geraden aus R_0 und die eine Gerade aus R_1 zerlegen also die Kantenmenge des vollständigen Graphen K_8 auf S_2 exakt in 9 Dreiecke und eine einzelne Kante e_0 = \{u_1, u_2\}. Jedes Dreieck trägt geraden Grad 2 zu jedem Knoten bei, e_0 trägt Grad 0 zu den übrigen 6 Knoten bei; diese 6 Knoten hätten somit geraden Gesamtgrad in K_8, im Widerspruch zum ungeraden Grad 7. \square
Korollar 1.2 (Nichtverschwinden und Minimalträger von \rho(k)) — hergeleitet (Prosa). Im A_{10}-Frobeniuszweig (j = 1, L = 17, Char. 2, u_\Omega = 8, D_{\mathrm{op}} = Fk) gelten unbedingt (ohne Annahme von R(9) = 45):
 * \rho(k) \neq 0.
 * Setze K_{\mathrm{Frob}} := \operatorname{supp}(\rho(k)) = \{P\in K : h_P \neq 0\}. Dann gilt \vert{}K_{\mathrm{Frob}}\vert{} \ge 3, und bei \vert{}K_{\mathrm{Frob}}\vert{} = 3 sind die drei Punkte kollinear.
Beweis.
Zu 1: Angenommen, \rho(k) = 0. Dann liegt jeder Nichtnullanteil k_P = P\otimes(0, x_P) (P\in K) in X_P \cap K_G, wobei \dim K_G = 2j = 2. Da \bigoplus_{P\in\mathcal Y} X_P direkt ist, sind die \vert{}K\vert{} Vektoren k_P in K_G linear unabhängig, also \vert{}K\vert{} \le 2. Aus \pi_0(k) = 0 folgt \sum_{P\in K} x_P = 0, also \vert{}K\vert{} \ge 2. Folglich ist \vert{}K\vert{} = 2, K = \{P_1, P_2\} \subset L_0, und K_G = (X_{P_1}\cap K_G) \oplus (X_{P_2}\cap K_G) = \bigoplus_{P\in\mathcal Y}(X_P \cap K_G). Damit zerfällt der Quotient V_{\mathrm{Frob}} = \mathcal V/K_G direkt als


Für k' \in \{Tk, Nk\} gilt wegen der Blocktreue \operatorname{supp}(k') \subseteq K = \{P_1, P_2\} und wegen k \in D_{\mathrm{op}} ebenso \pi_0(k') = 0, also P_1\otimes h'_{P_1} + P_2\otimes h'_{P_2} = 0. Da die zwei verschiedenen Punkte P_1, P_2 mit P_{1,0} = P_{2,0} = 1 linear unabhängig in A sind, folgt h'_{P_1} = h'_{P_2} = 0, d. h. \rho(Tk) = \rho(Nk) = 0.
Für jede Stelle \omega \in \Omega liefern die Gleichungen n_\omega(P)\rho((T^a N^b z_\omega)_P) = s_\omega\rho((T^a N^b k)_P) = 0 ((a,b)\in\{(0,0),(1,0),(0,1)\}) wegen der Direktheit von \bigoplus_P \rho(X_P) sofort \rho(z_\omega), \rho(Tz_\omega), \rho(Nz_\omega) \in \bigoplus_{P\in L_\omega} \rho(X_P). Da h_\omega = \lambda_\omega\nu_\omega \neq 0 (über j = 1), spannen diese drei Vektoren den vollen Raum U_{L_\omega} auf. Wählt man aus den 11 \Omega-Stellen je einen Vertreter pro verschiedener Rohgeraden, erhält man \vert{}\mathcal L_{\mathrm{dist}}\vert{} \ge 10 mit Kubik-Auswertungsrang 10 — im Widerspruch zu Satz 1.1. Also \rho(k) \neq 0.
Zu 2: Aus \pi_0(k) = 0 folgt \sum_{P\in K_{\mathrm{Frob}}} P\otimes h_P = 0. Wären die Vektoren \{P : P\in K_{\mathrm{Frob}}\} in A linear unabhängig, so folgte h_P = 0 für alle P\in K_{\mathrm{Frob}}, entgegen \rho(k) \neq 0. Also sind sie linear abhängig, was \vert{}K_{\mathrm{Frob}}\vert{} \ge 3 und bei Gleichheit Kollinearität erzwingt. \square
Kurzbilanz Teilschritt 1 & Übergang zu Teilschritt 2
 * Bewiesen (Prosa, zur Gegenlesung): Ohne A_9-Lean und ohne unbewiesene Stabilitätsannahmen ist der rein ergänzende Defekt \rho(k) = 0 ausgeschlossen; der Frobenius-Träger K_{\mathrm{Frob}} = \operatorname{supp}(\rho(k)) hat mindestens 3 Punkte (bei 3 Punkten kollinear).
 * Nächster Schritt (Teilschritt 2): Exakte Frobenius-Klassifikation kleiner Defektträger \vert{}K_{\mathrm{Frob}}\vert{} \in \{3, 4, 5\} — insbesondere Beweis von r_\omega^{\mathrm{Frob}} \ge 6 für jede nichtinzidente Stelle (vollständiger Ausschluss nichtinzidenter Fünfpunktträger in Char. 2, L=17), vollständiger Ausschluss von \vert{}K_{\mathrm{Frob}}\vert{} = 4 nichtkollinear, sowie Untersuchung der 5-Bogen-Defekte.
Warte auf dein OK für Teilschritt 2.
