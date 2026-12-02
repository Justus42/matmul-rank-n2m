Außerhalb der Stufen, ungeprüft, kein Status. Gemini-App als unabhängiger Prüfer des Rangbeweises für ⟨3,2,9⟩, r = 44 (Auftrag `gemini-pruefung-m9.md` vom Chat), Schritte 1–5 unverändert eingefügt.

Schritt 1 · Prüfung von A.0 (Gemeinsame Rahmenwahl)
Fehler gefunden: Nein (kein Gegenbeispiel unter den Voraussetzungen von A.0: SC, FE, FB im Ausgangsrahmen). Ein kleiner Zusatzbefund betrifft lediglich die Vollständigkeit von Claudes Kurzargument sowie den nicht dokumentierten Status von SN2.
Fundstelle: Anhang B, Teil A.0 („Gemeinsame Rahmenwahl“).
Nachgerechnet
Sei im Ausgangsrahmen über dem (ggf. unendlich erweiterten) Körper K an jeder Stelle t die 3×2-Matrix M_t = [A(t), B(t)] skaliert mit A_0(t) = 1, A(t) = (1, A_1(t), A_2(t)), B(t) = (B_0(t), B_1(t), B_2(t)) und C_i(t) = B_i(t) - A_i(t)*B_0(t) (i = 1, 2). Im Scherrahmen über K(z) gilt:
 * a(z, t) = (A(t) + zB(t)) / (1 + zB_0(t))
 * b(z, t) = B(t) / (1 + z*B_0(t))
 * Wohldefiniertheit, Skalierung (SC) und Gültigkeit als bilineares Verfahren:
   * Der Nenner 1 + z*B_0(t) hat bei z = 0 den Wert 1 ≠ 0, ist also in K[z] ungleich 0 und in K(z) invertierbar (für jedes t, auch bei B_0(t) = 0).
   * a_0(z, t) = (1 + zB_0(t)) / (1 + zB_0(t)) = 1. Die Skalierung bleibt exakt erhalten.
   * Als Basiswechsel des Verfahrens: M_t(z) = (1 + zB_0(t))^(-1) * M_t * [[1, 0], [z, 1]]; kompensiert durch die inverse Transformation [[1, 0], [-z, 1]] und Skalierung mit (1 + zB_0(t)) auf dem zweiten Faktor [π; j] bleibt das Produkt M_t * [π; j] exakt unverändert. (Falls A_0(t) ≠ 1, aber A_0(t) ≠ 0, teilt man zuerst durch A_0(t) oder nutzt A_0(t) + z*B_0(t), was bei z = 0 ebenfalls ≠ 0 ist.)
 * Y/Ω und Ableitungsidentität ∂_z a_i = c_i:
   * Mit B_i = C_i + A_iB_0 ergibt sich
     a_i(z, t) = (A_i(t)(1 + zB_0(t)) + zC_i(t)) / (1 + zB_0(t)) = A_i(t) + (z / (1 + zB_0(t))) * C_i(t).
   * Für c_i(z, t) = b_i(z, t) - a_i(z, t)b_0(z, t) ergibt sich:
     c_i(z, t) = B_i(t)/(1 + zB_0(t)) - (A_i(t) + zB_i(t))B_0(t)/(1 + zB_0(t))^2
     = (B_i(t)(1 + zB_0(t)) - A_i(t)B_0(t) - zB_i(t)B_0(t)) / (1 + zB_0(t))^2
     = C_i(t) / (1 + zB_0(t))^2.
   * Da (1 + z*B_0(t))^2 ≠ 0 in K(z), gilt (c_1(z, t), c_2(z, t)) = (0, 0) genau dann, wenn (C_1(t), C_2(t)) = (0, 0). Die Partition Y und Ω bleibt punktweise exakt erhalten.
   * Außerdem gilt charakteristikfrei:
     ∂_z a_i(z, t) = C_i(t) * ((1 + zB_0(t)) - zB_0(t)) / (1 + zB_0(t))^2 = C_i(t) / (1 + zB_0(t))^2 = c_i(z, t).
 * Erhalt von FE:
   Angenommen a_i(z, t) = a_i(z, t') in K(z) für i = 1, 2.
   * Einsetzen von z = 0 (beide Nenner sind 1) liefert A_i(t) = A_i(t') für i = 1, 2.
   * Subtraktion von A_i(t) und Kürzen durch z ≠ 0 liefert C_i(t)(1 + zB_0(t')) = C_i(t')(1 + zB_0(t)) in K[z].
   * Koeffizientenvergleich in z:
     * z^0: C_i(t) = C_i(t') für i = 1, 2.
     * z^1: C_i(t)*B_0(t') = C_i(t')*B_0(t) für i = 1, 2.
   * Fall 1 (t ∈ Y): C_1(t) = C_2(t) = 0 ⇒ C_1(t') = C_2(t') = 0 ⇒ auch t' ∈ Y (beide Rang eins).
   * Fall 2 (t ∈ Ω): Mindestens ein C_i(t) ≠ 0 ⇒ C_i(t') = C_i(t) ≠ 0 (also t' ∈ Ω) und aus der z^1-Gleichung folgt B_0(t) = B_0(t'). Damit ist auch B_j(t) = C_j(t) + A_j(t)*B_0(t) = B_j(t') für j = 1, 2, also M_t = M_t' und folglich M_t(z) = M_t'(z) (gleiche Form).
   * FE gilt im Scherrahmen sogar automatisch ohne altes FE.
 * Erhalt von FB (und Gegenprobe ohne altes FE):
   Seien t, t' ∈ Ω mit a(z, t) ≠ a(z, t').
   * Wäre A(t) = A(t'), so hätten t und t' nach altem FE im Ausgangsrahmen proportionale 3×2-Formen; wegen SC (A_0 = 1) folgt M_t = M_t', also B(t) = B(t') und damit a(z, t) = a(z, t'), Widerspruch.
   * Also gilt A(t) ≠ A(t'). Nach altem FB folgt B_0(t) ≠ B_0(t').
   * Dann ist
     b_0(z, t) - b_0(z, t') = B_0(t)/(1 + zB_0(t)) - B_0(t')/(1 + zB_0(t'))
     = (B_0(t) - B_0(t')) / ((1 + zB_0(t))(1 + z*B_0(t'))) ≠ 0
     in K(z). Also bleibt FB exakt erhalten.
   * Gegenprobe (Warum altes FE für FB unverzichtbar ist): Lässt man altes FE weg, gibt es ein triviales Gegenbeispiel gegen den Erhalt von FB:
     A(t) = A(t') = (1, 0, 0), B(t) = (0, 1, 0), B(t') = (0, 0, 1).
     Beide Stellen liegen in Ω, SC und altes FB gelten (FB leer, da A(t) = A(t')). Nach der Scherung gilt a(z, t) = (1, z, 0) ≠ (1, 0, z) = a(z, t'), aber b_0(z, t) = 0 = b_0(z, t') — neues FB bricht.
     ChatGPTs A.0 verwendet altes FE explizit im ersten Stichpunkt (kein Zerfallen alter Rang-2-Fasern); in der Kurzfassung von Claudes Argument fehlte dieser Schritt („altes FE verhindert Faserspaltung“) explizit, er ist aber unter den Voraussetzungen von A.0 sofort erfüllt.
Skizze
 * Dass K(z) über dem ggf. erweiterten Körper K weiterhin unendlich ist und char K(z) = char K ≠ 2 gilt, ist unmittelbar klar; der Ausschluss eines Verfahrens der Länge 44 über K(z) schließt es auch über K aus.
Nicht geprüft
 * Die Existenz und genaue Spezifikation des Ausgangsrahmens aus YangBounds.R328.frame_b0 (R328Frame.lean, insbesondere die dortige Bedingung SN2, die in Anhang A nicht definiert ist und deren Erhalt unter der Scherung A.0 nicht eigens prüft).
Warte auf dein OK für Schritt 2.


---

Schritt 2 · Prüfung des Starrheitssatzes K43 (Teil B.2)
Fehler gefunden: Nein (kein mathematischer Fehler im Beweis; alle fünf Schritte tragen). Lediglich zwei fehlende Voraussetzungen im Satzkopf von B.2 (unendlicher Körper bzw. |K| > |Ω| für die Wahl von λ sowie K35 / bewegter Rahmen für Schritt 2) sind anzumerken — beide stehen im Gesamtrahmen aus A.0 aber zur Verfügung (K35 wird im Statussatz am Ende von B.2 auch nachgetragen).
Fundstelle: Anhang B, Teil B.2 („Neues Lemma: Starrheit eines zweidimensionalen Fehlerbildes“, Schritte 1–5).
Nachgerechnet
Vorabprüfung der beiden Kernfragen zu D2* und (u_i(h), w_i(h)) ∈ U × U
Für h ∈ H gilt h ∈ J und a_ih ∈ J (i = 1, 2). Aus den Brent-Gleichungen (π(j) - b_0j ∈ K', a_iπ(j) - b_ij ∈ K' und b_k*π(j) ∈ K' für j ∈ J, k = 0, 1, 2) folgt direkt:
 * u_i(h) := π(a_ih) - a_iπ(h) + c_ih = (π(a_ih) - b_0a_ih) - (a_iπ(h) - b_ih) ∈ K'.
 * w_i(h) := b_0π(a_ih) - b_i*π(h) ∈ K'.
 * Exakte algebraische Identität auf ganz {1, ..., r} (charakteristikfrei, für i = 1, 2 und damit per Linearität für jedes λ = (λ_1, λ_2) ∈ K^2, nicht nur generisches λ):
   b_0u_i(h) - w_i(h)
   = b_0(π(a_ih) - a_iπ(h) + c_ih) - (b_0π(a_ih) - b_iπ(h))
   = (b_i - a_ib_0)π(h) + c_ib_0h
   = c_i*(π(h) + b_0*h).
 * Auf Y gilt c_1|_Y = c_2|_Y = 0, also (b_0*u_i(h) - w_i(h))|_Y = 0. Da u_i(h), w_i(h) ∈ K', folgt (u_i(h), w_i(h)) ∈ D.
 * Mit der Voraussetzung D = U × U und U = Kw folgt unmittelbar u_i(h) ∈ Kw und w_i(h) ∈ Kw für i = 1, 2 (und damit auch u_λ(h), w_λ(h) ∈ Kw für jedes λ ∈ K^2). Da w|_Y = 0 und (π(h) + b_0h)|_Ω = ψ(h), gilt D2 in der Form c_λψ(h) = b_0u_λ(h) - w_λ(h) ∈ span(w, b_0*w) sowohl für generisches λ als auch für λ = e_1, e_2.
Schrittweise Prüfung der fünf Beweisschritte in B.2
 * Schritt 1 (Trägerlokalisierung):
   * U = Kw (w ≠ 0) liegt in K^Ω, also I = supp(w) ⊆ Ω.
   * Existenz von λ mit c_λ(t) ≠ 0 für alle t ∈ Ω: Für jedes t ∈ Ω ist (c_1(t), c_2(t)) ≠ (0, 0), sodass λ_1c_1(t) + λ_2c_2(t) = 0 genau eine Gerade in K^2 ausschließt. Da Ω endlich und der Körper (K(z) aus A.0) unendlich ist, existiert λ. (Im Satzkopf von B.2 fehlt die explizite Annahme „K unendlich“ bzw. |K| > |Ω|.)
   * Aus c_λψ(h) ∈ span(w, b_0w) und c_λ(t) ≠ 0 auf Ω folgt supp(ψ(h)) ⊆ I für alle h ∈ H; ebenso supp(u_i(h)) ⊆ I wegen u_i(h) ∈ Kw.
   * Wegen s > 0 existiert h_0 ∈ V_0 \ {0}, also h_0 ∈ H und a_ih_0 ∈ H. Auf Ω gilt:
     ψ(a_ih_0) - a_iψ(h_0) + c_ih_0 = (π(a_ih_0) + b_0a_ih_0) - a_i(π(h_0) + b_0h_0) + c_ih_0 = π(a_ih_0) - a_iπ(h_0) + c_i*h_0 = u_i(h_0).
   * Für t ∈ Ω \ I verschwinden u_i(h_0)(t), ψ(a_i*h_0)(t) und ψ(h_0)(t), also c_1(t)*h_0(t) = c_2(t)*h_0(t) = 0; wegen (c_1(t), c_2(t)) ≠ (0, 0) folgt h_0(t) = 0. Somit supp(h_0|_Ω) ⊆ I. Korrekt.
 * Schritt 2 (Mindestens drei verschiedene b_0-Werte auf I):
   * j^1 = (-a_1h_0, h_0, 0), j^2 = (-a_2h_0, 0, h_0), j^12 = (0, -a_2h_0, a_1h_0) liegen in J^3 (da h_0 ∈ V_0 ⊆ H) und in ker σ (direktes Nachrechnen: -a_1h_0 + a_1h_0 = 0, -a_2h_0 + a_2h_0 = 0, -a_1a_2h_0 + a_2a_1h_0 = 0).
   * Lineare Unabhängigkeit: Aus αj^1 + βj^2 + γj^12 = 0 folgt in Komponente 2 und 3: αh_0 - γa_2h_0 = 0 und βh_0 + γa_1h_0 = 0. Nach K35 (D = 1) sind h_0, a_1h_0, a_2*h_0 linear unabhängig, also α = β = γ = 0. (Wichtig: K35 ist hier tatsächlich unverzichtbar — für j^1, j^2 allein genügt h_0 ≠ 0, aber für die dritte Syzygie j^12 braucht man K35. Im Satzkopf von B.2 fehlt K35 als Voraussetzung, im Statussatz am Ende wird sie erwähnt.)
   * Bilder unter Θ: Θ(j^1) = c_1h_0, Θ(j^2) = c_2h_0, Θ(j^12) = (a_1b_2 - a_2b_1)h_0 = (a_1c_2 - a_2*c_1)h_0 = ω_12h_0. Da Θ auf J^3 injektiv ist, sind diese drei Vektoren linear unabhängig und verschwinden auf Y.
   * Fasern-Argument (Prüffrage 3): Auf jeder Rang-2-Faser F_ν ⊆ Ω erzwingen FE und SC (a_0 = 1), dass die gesamte 3×2-Form konstant ist, also c_1, c_2, ω_12 auf F_ν konstant sind. Mit h_{0,ν} := h_0 * χ_{F_ν} liegen c_1h_0, c_2h_0, ω_12*h_0 alle in span{h_{0,ν} : h_{0,ν} ≠ 0}. Da sie Dimension 3 aufspannen, gibt es mindestens 3 verschiedene Rang-2-Fasern F_{ν_1}, F_{ν_2}, F_{ν_3} mit h_{0,ν_j} ≠ 0.
   * Jede dieser drei Fasern enthält ein t_j ∈ Ω mit h_0(t_j) ≠ 0, also t_j ∈ I (Schritt 1). Da die drei Fasern verschiedene (a_1, a_2)-Werte haben, sind b_0(t_1), b_0(t_2), b_0(t_3) nach FB paarweise verschieden. Korrekt.
 * Schritt 3 (Sättigung des zweidimensionalen Fehlerraums):
   * Aus c_λψ(H) ⊆ span(w, b_0w) und Injektivität der Multiplikation mit c_λ auf Ω gilt ohnehin rk ψ ≤ 2.
   * Unter der Annahme rk ψ = 2 hat c_λψ(H) Dimension 2. Da b_0|_I mindestens 3 (also insbesondere ≥ 2) verschiedene Werte annimmt und w|_I nirgends 0 ist, sind w und b_0w linear unabhängig; also dim span(w, b_0w) = 2 und damit Gleichheit c_λψ(H) = span(w, b_0*w).
   * Aus D2* für i = 1, 2 (oben geprüft) gilt c_iψ(H) ⊆ span(w, b_0w). Mit f_i := c_i/c_λ (auf Ω wohldefiniert wegen c_λ ≠ 0) folgt für jedes v = c_λψ(h) ∈ span(w, b_0w): f_iv = c_iψ(h) ∈ span(w, b_0*w).
   * Einschränkung auf I und punktweise Division durch w|_I (überall ≠ 0 auf I) liefert f_i|_I * span(1_I, b_0|_I) ⊆ span(1_I, b_0|_I). Korrekt.
 * Schritt 4 (Konstanz von f_i auf I — Prüffrage 4):
   * Mit X := b_0|_I und L := span(1_I, X) ⊆ K^I ergibt 1_I ∈ L die Darstellung f_i = α_i1_I + β_iX auf I, und X ∈ L liefert f_iX = α_iX + β_iX^2 = γ_i1_I + δ_i*X für gewisse γ_i, δ_i ∈ K.
   * Das Polynom P(T) := β_i*T^2 + (α_i - δ_i)*T - γ_i ∈ K[T] verschwindet an den mindestens 3 paarweise verschiedenen Werten x_1, x_2, x_3 ∈ K von X auf I. Über jedem Körper K (charakteristikfrei) erzwingt das P = 0 in K[T], also β_i = 0.
   * Folglich gilt f_i = α_i auf I und damit c_i = α_i*c_λ auf I. Vollkommen lückenlos.
 * Schritt 5 (Widerspruch zur Brent-Injektivität):
   * Global in K^r gilt c_ih_0 = α_ic_λ*h_0 für i = 1, 2: auf I wegen Schritt 4, auf Ω \ I wegen h_0 = 0 (Schritt 1), auf Y wegen c_1 = c_2 = c_λ = 0.
   * Damit liegen c_1h_0 und c_2h_0 im höchstens eindimensionalen Raum K*(c_λ*h_0), sind also linear abhängig — im Widerspruch zu Schritt 2.
   * Also ist rk ψ = 2 unmöglich, und wegen rk ψ ≤ 2 folgt b_e = rk ψ ≤ 1. Korrekt.
Skizze
Keine Teile nur skizziert; jeder algebraische Schritt von K43 ist oben direkt nachgerechnet.
Nicht geprüft
 * Die Beweise der aus Anhang A übernommenen Voraussetzungen (insbesondere K35 im bewegten Rahmen und die Lean-Bausteine Brent-Gruppen / Injektivität von Θ).
Warte auf dein OK für Schritt 3.


---

Schritt 3 · Prüfung des Restfalls (Teil B.1: p = 1 und p = 2)
Fehler gefunden: Nein (alle Schlüsse in B.1 sind im bewegten Rahmen aus A.0 und unter Voraussetzung der Faseridentität aus A.3 richtig). Anzumerken sind zwei fehlende explizite Verweise/Definitionen im Text: (1) Die Begriffe E_e, L_0 und q_Y sind in Anhang A/B.1 nicht definiert, und (2) E_e ⊆ S (Teil von L1/L2) folgt nicht allein aus d = 0 und den statischen Brent-Gleichungen, sondern zwingend erst aus dem bewegten Rahmen (Ableitung nach z).
Fundstelle: Anhang B, Teil B.1 („Die verbleibenden Bedingungen“, „Ausschluss von p = 1“, „Konsequenzen für p = 2“).
Nachgerechnet
1. Konsistenz der Fall-9-Parameter
Mit m = 9, r = 44, v = 3, g = 1, d = 0, e = 0, h_* = 0, n = 4, s = 1:
 * k = r - 3m = 44 - 27 = 17, dim S = k - g = 16, x = 5r - 24m = 4.
 * DIM1: v + g + 2d + 2e + h_* = 3 + 1 + 0 + 0 + 0 = 4 = x.
 * DIM3: 5n = 3m - 3x + 5(g + d + e) = 27 - 12 + 5 = 20, also n = 4 und s = n - v = 1.
 * z_J = 6m - r + g = 11, h_* = z_J - 3n + s = 11 - 12 + 1 = 0, dim K'' = k + z_J + d = 28, e = 3k - 3m + n - dim K'' = 51 - 27 + 4 - 28 = 0.
2. Prüfung von E_e ⊆ S ∩ L_0 = 0
Mit E_e := span{ u_i(h) : h ∈ H_e, i = 1, 2 } und L_0 := { u ∈ K' : b_0*u ∈ K' }:
 * E_e ⊆ L_0: Für h ∈ H_e gilt psi(h) = (pi(h) + b_0h)|_Omega = 0. Aus D2 (in Schritt 2 nachgerechnet) folgt b_0u_i(h) - w_i(h) = c_i(pi(h) + b_0h) = 0 global (auf Y wegen c_i|_Y = 0, auf Omega wegen psi(h) = 0). Also gilt b_0u_i(h) = w_i(h) ∈ K', d. h. u_i(h) ∈ L_0.
 * S ∩ L_0 = 0 (wegen d = 0): Sei u ∈ S ∩ L_0, also u = sigma(j) = j_0 + a_1j_1 + a_2j_2 für ein j ∈ J^3. Dann gilt
   b_0u = b_0sigma(j) = Theta(j) - (c_1j_1 + c_2j_2).
   Nach Brent liegt c_ij_i = (b_ij_i - a_ipi(j_i)) + a_i(pi(j_i) - b_0j_i) in K' + a_iK' ⊆ K''. Wegen d = 0 ist K'' = K' (+) Z; also existiert eine Zerlegung c_1j_1 + c_2j_2 = v + Theta(j') mit v ∈ K' und j' ∈ J^3_0. Einsetzen liefert b_0u + v = Theta(j - j'). Da b_0u ∈ K' (wegen u ∈ L_0) und v ∈ K', liegt Theta(j - j') in K' ∩ Theta(J^3) = 0. Injektivität von Theta erzwingt j = j' ∈ J^3_0, also u = sigma(j) = 0.
 * E_e ⊆ S (braucht zwingend den bewegten Rahmen aus A.0): Im bewegten Rahmen aus Schritt 1 transformieren sich die Basisschnitte von J als j_alpha(z) = (1 + zB_0)(j_alpha - zpi_alpha) und pi(j_alpha(z)) = (1 + zB_0)pi_alpha. Differenzieren ergibt
   d_z j_alpha(z) = B_0(j_alpha - zpi_alpha) - (1 + zB_0)pi_alpha = b_0j_alpha(z) - pi(j_alpha(z)).
   Für jedes j = Sum f_alpha(z)j_alpha(z) ∈ J(z) liegt daher T(j) := d_z j - b_0j + pi(j) = Sum f'alpha(z)j_alpha(z) wieder in J(z). Für h ∈ H(z) (also h, a_ih ∈ J(z)) liefert die Produktregel mit d_z a_i = c_i:
   T(a_ih) = d_z(a_ih) - b_0a_ih + pi(a_ih) = c_ih + a_i*(d_z h - b_0h + pi(h)) - a_ipi(h) + pi(a_ih) = a_iT(h) + u_i(h).
   Damit gilt u_i(h) = T(a_ih) - a_iT(h) ∈ J + a_i*J ⊆ S sogar für alle h ∈ H.
   *(Gegenprobe ohne bewegten Rahmen: In einem rein statischen Rahmen wäre E_e ⊆ S bei d = 0, g = 1, p = 1 falsch — man kann an ein Verfahren mit g = d = p = 0 eine Dummy-Rang-1-Koordinate t_0 ∈ Y mit e{t_0} ∈ K', j(t_0) = 0 und pi(j)(t_0) = phi(j) anhängen; bei phi(a_1*h) != a_1(t_0)phi(h) gilt u_1(h) = e_{t_0} ∈ L_0 \ S. Im bewegten Rahmen aus A.0 ist dieser Defekt aber ausgeschlossen.)
 * Zusammen folgt E_e ⊆ S ∩ L_0 = 0, also u_1(h) = u_2(h) = 0 für alle h ∈ H_e. Korrekt.
3. Prüfung von b_e <= p
Wähle eine Richtung lambda = (lambda_1, lambda_2) mit c_lambda(t) != 0 für alle t ∈ Omega (existiert, weil K(z) unendlich ist und (c_1(t), c_2(t)) != (0, 0) auf Omega gilt).
 * Die lineare Abbildung Phi_lambda: H -> D, h |-> (u_lambda(h), w_lambda(h)), landet in D (in Schritt 2 nachgerechnet: u_i(h), w_i(h) ∈ K' und (b_0*u_i(h) - w_i(h))|_Y = 0).
 * Mit L: D -> K^Omega, (u, w) |-> (b_0u - w)|_Omega, liefert D2 exakt L(Phi_lambda(h)) = c_lambda|_Omega * psi(h).
 * Da punktweise Multiplikation mit c_lambda|Omega auf K^Omega invertierbar ist, faktorisiert psi linear über D:
   psi = M{c_lambda}^(-1) o L o Phi_lambda.
 * Folglich gilt b_e = rk(psi) <= dim D = p (sowohl für p = 1 als auch für p = 2). Korrekt.
4. Prüfung von 6*dim H_e <= dim S + q_Y, q_Y <= p und q_Y = 0 (bei p = 2)
Direkte Nachrechnung der quadratischen Kopplung bei E_e = 0 und char K != 2:
 * Betrachte mu_2: (H_e)^6 -> S, x = (h_0, h_1, h_2, h_11, h_12, h_22) |-> h_0 + a_1h_1 + a_2h_2 + a_1^2h_11 + a_1a_2h_12 + a_2^2h_22, mit K_2(H_e) := ker(mu_2). Dann gilt 6*dim H_e = dim(im mu_2) + dim K_2(H_e) <= dim S + dim K_2(H_e).
 * Für x ∈ K_2(H_e) definiere zwei Syzygien in J^3_0:
   j(x)  := (h_0,  h_1 + a_1h_11 + (1/2)a_2h_12,  h_2 + (1/2)a_1h_12 + a_2h_22),
   j'(x) := (2h_0 + a_1h_1 + a_2h_2,  h_1 + 2a_1h_11 + a_2h_12,  h_2 + a_1h_12 + 2a_2*h_22).
 * Aus E_e = 0 folgt pi(a_ih) = a_ipi(h) - c_ih für alle h ∈ H_e, und aus psi|_{H_e} = 0 folgt pi(h)|_Omega = -b_0h|_Omega. Damit ergibt direktes Ausmultiplizieren von u(j(x)) = Sum a_ipi(j(x)_i) - Theta(j(x)) auf Omega:
   u(j(x))|_Omega = -c_1(h_1 + 2a_1h_11 + a_2h_12)|_Omega - c_2(h_2 + a_1h_12 + 2a_2*h_22)|_Omega = -Theta(j'(x))|_Omega.
 * Liegt x im Kern der linearen Abbildung x |-> u(j(x))|_Y, so verschwindet u(j(x)) + Theta(j'(x)) sowohl auf Y als auch auf Omega, ist also global 0. Wegen K' ∩ Z = 0 und Injektivität von Theta folgt j'(x) = 0.
 * Dann sind j^(1)(x) := (h_1, 2h_11, h_12) und j^(2)(x) := (h_2, h_12, 2h_22) ebenfalls in J^3_0. Für j^(1)(x) gilt auf Omega wieder u(j^(1)(x))|_Omega = -Theta(j^(1)(x))|_Omega (wegen pi(h)|_Omega = -b_0h|_Omega). Auf Y gilt wegen h_1 = -2a_1h_11 - a_2h_12 und pi(a_ih)|_Y = a_ipi(h)|_Y (da u_i(h) = 0 und c_i|_Y = 0) automatisch:
   u(j^(1)(x))|_Y = (pi(h_1) + 2a_1pi(h_11) + a_2pi(h_12))|_Y = 0.
   Also gilt u(j^(1)(x)) + Theta(j^(1)(x)) = 0 global, folglich j^(1)(x) = 0, also h_1 = 0, h_11 = 0 (char K != 2), h_12 = 0. Analog liefert j^(2)(x) = 0, also h_2 = 0, h_22 = 0, und aus 2h_0 = -a_1h_1 - a_2h_2 = 0 folgt h_0 = 0.
 * Damit ist x |-> u(j(x))|_Y auf K_2(H_e) injektiv, also dim K_2(H_e) <= q_Y := dim{ u(j)|_Y : j ∈ J^3_0 } und somit 6*dim H_e <= dim S + q_Y.
 * q_Y <= p: Für jedes j ∈ J^3_0 liegen u(j) = Sum (a_ipi(j_i) - b_ij_i) und w(j) = Sum b_ipi(j_i) in K', und es gilt
   b_0u(j) - w(j) = -c_1*(pi(j_1) + b_0j_1) - c_2(pi(j_2) + b_0*j_2),
   was auf Y verschwindet. Also liegt das Fehlerpaar Phi_D(j) = (u(j), w(j)) in D. Die Abbildung j |-> u(j)|_Y faktorisiert über D, folglich q_Y <= dim D = p. Korrekt.
5. Ausschluss von p = 1 und Folgerungen bei p = 2
 * Fall p = 1: Aus b_e <= p = 1 und n = 4 folgt dim H_e = 4 - b_e >= 3. Mit q_Y <= p = 1 und dim S = 16 liefert Q18: 18 <= 6*dim H_e <= 16 + 1 = 17, Widerspruch. Korrekt.
 * Fall p = 2: Aus 1 <= p <= 2 bleibt nur p = 2. Die Faseridentität (A.3) liefert dim U = p - g = 1, also U = Kw (w != 0). Wegen U ⊆ K' ∩ K^Omega gilt U x U ⊆ D; Dimensionsvergleich dim(U x U) = 2 = p erzwingt D = U x U.
 * q_Y = 0 bei p = 2: Jedes (u, w') ∈ D = U x U erfüllt u ∈ U ⊆ K^Omega, also u|_Y = 0. Insbesondere gilt u(j)|_Y = 0 für alle j ∈ J^3_0, also q_Y = 0.
 * dim H_e = 2 und b_e = 2: Q18 gibt 6*dim H_e <= 16 + 0 = 16, also dim H_e <= 2. Andererseits gibt b_e <= p = 2 zusammen mit dim H_e + b_e = 4 die Ungleichung dim H_e >= 2. Also exakt dim H_e = 2 und b_e = 2.
 * Strukturelle Situation am Ende von B.1: s = dim V_0 = 1 liefert V_0 = Kh_0 (h_0 != 0). Wegen h_0P_1 ⊆ H gilt h_0P_2 ⊆ J; K35 mit D = 3 liefert lineare Unabhängigkeit der Monome bis Grad 3 auf supp(h_0), also dim(h_0P_1) = 3 (daher H = h_0P_1 (+) Kh'), dim(h_0P_2) = 6 und dim(h_0P_3) = 10. Wegen (u_i(h), w_i(h)) ∈ D = Kw x Kw existieren die linearen Funktionale R_i, S_i auf H mit u_i(h) = R_i(h)*w, w_i(h) = S_i(h)*w. Korrekt.
Skizze
Keine Teile nur skizziert; b_e <= p, E_e ⊆ S ∩ L_0 = 0, 6*dim H_e <= dim S + q_Y, q_Y <= p und die p = 2-Folgerungen sind oben direkt nachgerechnet.
Nicht geprüft
 * Die aus Teil A.3 übernommene Faseridentität (d = 0 => g <= p <= 2g und dim U = p - g), die für 1 <= p <= 2 und dim U = 1 verwendet wird (wird in Schritt 4 geprüft).
 * Ob die in den externen Lean-/Prosa-Dateien verwendete Definition von q_Y exakt mit dim{ u(j)|_Y : j ∈ J^3_0 } (oder dessen Einschränkung auf K_2(H_e)) übereinstimmt; unter dieser Definition ist der Beweis lückenlos.
 * K35 selbst (als Voraussetzung aus Anhang A übernommen).
Warte auf dein OK für Schritt 4.


---

Schritt 4 · Prüfung der Fälle 1–8 (Teile A.1–A.3)
Fehler gefunden: Nein (alle Beweise in A.1–A.3 sind mathematisch tragfähig; insbesondere K39, K42, die Faseridentität g <= p <= 2g und der Ausschluss von Fall 8 über E2 halten der Nachrechnung stand). Anzumerken sind lediglich zwei im Text von A.3 ohne Beweis zitierte Bausteine (a_i Z ⊆ K'' und T8: K^r = K'' + b_0 K'), die sich aber beide elementar direkt aus den Brent-Gleichungen nachrechnen lassen.
Fundstelle: Anhang B, Teile A.1 („Vollständiger Beweis von K39“), A.2 („Alternative über das Wachstum von HP_1“) und A.3 („Vollständige Herleitung von E2 im achten Fall“).
Nachgerechnet
1. Wachstumslemma und K39 (Teil A.1)
 * *Schritt 1 (Schnitt h*P_1 ∩ h'P_1 für linear unabhängige h, h' ∈ H):
   * Für jedes h ∈ J \ {0} gilt hP_0 ⊆ J, also liefert K35 (D = 1), dass 1, a_1, a_2 auf supp(h) linear unabhängig sind, d. h. dim(hP_1) = 3. Für h ∈ H \ {0} gilt h*P_1 ⊆ J, also liefert K35 (D = 2), dass die sechs Monome vom Grad <= 2 in a_1, a_2 auf supp(h) linear unabhängig sind.
   * Angenommen dim(h*P_1 ∩ h'P_1) >= 2. Dann gibt es zwei linear unabhängige Schnittvektoren v_1 = hf_1(a) = h'g_1(a) und v_2 = hf_2(a) = h'*g_2(a) mit homogenen Linearformen f_1, f_2, g_1, g_2 ∈ K[X_0, X_1, X_2], ausgewertet bei a = (1, a_1, a_2). Da v_1, v_2 unabhängig sind, sind sowohl (f_1, f_2) als auch (g_1, g_2) linear unabhängig.
   * Koordinatenweise Elimination in K^r ergibt h * (f_1g_2 - f_2g_1)(a) = h' * g_1(a) * g_2(a) - h' * g_2(a) * g_1(a) = 0.
   * Da Dehomogenisierung bei X_0 = 1 homogene Polynome vom Grad 2 in (X_0, X_1, X_2) bijektiv auf Polynome vom Grad <= 2 in (X_1, X_2) abbildet, erzwingt K35 (D = 2) bereits f_1g_2 - f_2g_1 = 0 in K[X_0, X_1, X_2].
   * Im faktoriellen Ring K[X_0, X_1, X_2] (charakteristikfrei) sind die linear unabhängigen Linearformen f_1, f_2 teilerfremd. Aus f_1g_2 = f_2g_1 folgt daher f_1 | g_1, also g_1 = muf_1 mit mu ∈ K \ {0}, und wegen Nullteilerfreiheit g_2 = muf_2.
   * Einsetzen in die erste Relation liefert (h - mu*h')f_1(a) = 0. Weil h, h' unabhängig sind, ist h - muh' ∈ J \ {0}, was K35 (D = 1) widerspricht.
   * Folglich gilt dim(h*P_1 ∩ h'P_1) <= 1 und dim(hP_1 + h'P_1) = 3 + 3 - dim(hP_1 ∩ h'*P_1) >= 5. Lückenlos.
 * Schritt 2 (Stufenbasisargument und Anwendung auf V_0):
   * Wähle für W (dim W = t) eine Zeilenstufenbasis h_1, ..., h_t mit streng wachsenden ersten Nichtnullkoordinaten p_1 < p_2 < ... < p_t. Koordinatenweise Multiplikation mit f ∈ P_1 erzeugt keine neuen Nichtnullkoordinaten vor der jeweiligen Pivotposition.
   * Für W ⊆ J, t >= 1: U_t := h_tP_1 ⊆ WP_1 hat Dimension 3 (K35, D = 1), und alle Vektoren in U_t verschwinden auf allen Koordinaten q < p_t. Jede nichttriviale Linearkombination c_1*h_1 + ... + c_{t-1}*h_{t-1} (kleinster Index i_0 mit c_{i_0} != 0) hat an Koordinate p_{i_0} < p_t den Wert c_{i_0}h_{i_0}(p_{i_0}) != 0, liegt also nicht in U_t. Somit span(h_1, ..., h_{t-1}) ∩ U_t = 0 und dim(WP_1) >= (t - 1) + 3 = t + 2.
   * Für W ⊆ H, t >= 2: U_{t-1, t} := h_{t-1}P_1 + h_tP_1 ⊆ WP_1 hat nach Schritt 1 Dimension >= 5, und alle Vektoren in U_{t-1, t} verschwinden auf allen Koordinaten q < p_{t-1}. Dasselbe Pivotargument gibt span(h_1, ..., h_{t-2}) ∩ U_{t-1, t} = 0 und dim(WP_1) >= (t - 2) + 5 = t + 3.
   * Anwendung auf W = V_0 ⊆ H (mit V_0*P_1 ⊆ H): s >= 1 => n >= s + 2 (v >= 2); s >= 2 => n >= s + 3 (v >= 3). Das ist K39. Lückenlos.
2. K42 und Eliminierung der Fälle 1–7 (Teil A.2)
 * Anwendung des Hilfssatzes auf W = H liefert für n >= 2 direkt dim(HP_1 / H) >= 3, also mit Delta_H := 2v - dim(HP_1 / H) sofort Delta_H <= 2v - 3 (für n >= 1 gilt Delta_H <= 2v - 2).
 * Direkt nachgerechnet auch für die aus Anhang A zitierten Bausteine K33 und K37:
   * K33 (dim(V_0 / V_1) <= Delta_H): Die surjektive lineare Abbildung phi: (H/V_0) (+) (H/V_0) -> HP_1 / H, (x, y) |-> a_1x + a_2y (mod H) hat ker(phi) der Dimension 2v - dim(HP_1 / H) = Delta_H. Die Abbildung V_0 -> ker(phi), h |-> (a_2h mod V_0, -a_1h mod V_0) ist wohldefiniert (da a_1*(a_2h) + a_2(-a_1*h) = 0) und hat exakt Kern V_1. Also dim(V_0 / V_1) <= dim(ker phi) = Delta_H.
   * K37 (m <= 9 => V_1 = 0): Wäre h ∈ V_1 \ {0}, so gälte hP_3 ⊆ J. Nach K35 (D = 4, sogar schon D = 3 genügt für die 10 Monome vom Grad <= 3) wären die 10 Monome bis Grad 3 auf supp(h) linear unabhängig, also m = dim J >= dim(hP_3) = 10, Widerspruch zu m <= 9.
 * Damit folgt für m <= 9 und n >= 2 tatsächlich K42: s <= 2v - 3.
 * Kontrolle der Falltabelle (alle Fälle 1–7 haben n ∈ {4, 5, 6} >= 2):
   * Fälle 1–4: v = 1, s ∈ {3, 4, 4, 5}, Schranke 2v - 3 = -1 => Widerspruch.
   * Fälle 5–7: v = 2, s ∈ {2, 2, 3}, Schranke 2v - 3 = 1 => Widerspruch. (Die schwächere Schranke 2v - 2 = 2 hätte Fälle 5 und 6 tatsächlich nicht ausgeschlossen; K39 allein eliminiert allerdings ebenfalls alle 7 Fälle.) Lückenlos.
3. Faseridentität und Fall 8 (Teil A.3)
 * Schritt 1 (a_i-Invarianz von K'' bei d = 0 und Faserindikatoren):
   * Aus Z ⊆ K'' (in Schritt 3 des ersten Durchgangs geprüft) und K' ∩ Z = 0 folgt mit d = dim K'' - k - dim Z = 0 die Zerlegung K'' = K' (+) Z.
   * Nach Definition gilt a_iK' ⊆ K''. Die im Text unbegründete Inklusion a_iZ ⊆ K'' lässt sich exakt nachrechnen: Für j = (j_0, j_1, j_2) ∈ J^3_0 (also j_0 + a_1j_1 + a_2j_2 = 0) setze u_0 := pi(j_0) - b_0j_0 ∈ K' und v_{i,l} := a_ipi(j_l) - b_ij_l ∈ K'. Dann gilt
     v_{1,0} - a_1u_0 + a_2v_{1,2} - a_1v_{2,2}
     = (a_1b_0 - b_1)j_0 + (a_1b_2 - a_2b_1)j_2
     = a_1b_0j_0 + b_1(-j_0 - a_2j_2) + a_1b_2j_2
     = a_1(b_0j_0 + b_1j_1 + b_2j_2) = a_1Theta(j).
     Die linke Seite liegt offensichtlich in K' + a_1K' + a_2K' = K''. Analog gilt a_2Theta(j) = v_{2,0} - a_2u_0 + a_1v_{2,1} - a_2v_{1,1} ∈ K''. (Dies gilt sogar ohne d = 0.)
   * Zusammen ergibt sich a_i*K'' ⊆ K'' für i = 1, 2.
   * Faserindikatoren chi_T ∈ K[a_1, a_2]: Sind P_1, ..., P_M ∈ K^2 die paarweise verschiedenen Werte von (a_1(t), a_2(t)), so wähle für jedes Paar alpha != beta eine Koordinate mit x_beta != x_alpha (oder y_beta != y_alpha) und bilde das Produkt der normierten Linearfaktoren (X - x_beta)/(x_alpha - x_beta) bzw. (Y - y_beta)/(y_alpha - y_beta). Auswertung bei (a_1, a_2) liefert exakt chi_{T_alpha} ∈ K[a_1, a_2] (über jedem Körper K). Daher chi_T*K'' ⊆ K''. Lückenlos.
 * Schritt 2 (K^Omega ⊆ K''):
   * Nachrechnung von T8 (K^r = K'' + b_0*K'): Jedes x ∈ K^r hat wegen K^r = K' (+) Theta(J^3) die Form x = k' + Theta(j) = (k' + c_1j_1 + c_2j_2) + b_0sigma(j). Hier liegt c_ij_i = (b_ij_i - a_ipi(j_i)) + a_i*(pi(j_i) - b_0j_i) in K' + a_iK' ⊆ K'' und sigma(j) ∈ S ⊆ K', also x ∈ K'' + b_0*K'.
   * Nach FE und SC (a_0 = 1) vermischt keine Faser Y und Omega, und auf jeder Faser T ⊆ Omega sind die 3×2-Formen identisch, insbesondere ist b_0|_T konstant mit Wert b_0(T) ∈ K.
   * Multiplikation von K^r = K'' + b_0K' mit chi_T liefert K^T = chi_TK'' + b_0(T)chi_TK' = chi_T*K'' ⊆ K'' (da K' ⊆ K''). Summation über alle Fasern T ⊆ Omega ergibt K^Omega ⊆ K''. Lückenlos.
 * Schritt 3 (g <= p <= 2g und Ausschluss von Fall 8):
   * Aus Z ⊆ K^Omega ⊆ K'' = K' (+) Z folgt nach dem Modulargesetz K^Omega = (K' ∩ K^Omega) (+) Z = U (+) Z, also |Omega| = dim U + dim Z.
   * Nachrechnung von D1 (p + |Y| = 2k): Betrachte L_Y: K' x K' -> K^Y, (u, w) |-> (b_0u - w)|_Y mit ker L_Y = D. Zu jedem y ∈ K^Y zerlege die Nullfortsetzung y~ ∈ K^r als y~ = -w + Theta(j) (w ∈ K', j ∈ J^3). Auf Y gilt c_1 = c_2 = 0, also Theta(j)|_Y = (b_0sigma(j))|_Y. Mit u := sigma(j) ∈ S ⊆ K' folgt L_Y(u, w) = y. Also ist L_Y stets surjektiv, und p + |Y| = 2k gilt allgemein.
   * Arithmetik: |Omega| = r - |Y| = r - (2k - p) = 6m - r + p und dim Z = 3m - dim S = 6m - r + g, also dim U = p - g >= 0 (d. h. p >= g). Wegen U x U ⊆ D folgt 2(p - g) <= p, also p <= 2g (mit Gleichheit D = U x U bei p = 2g).
   * Fall 8: (v, g, d, h*, n, s) = (3, 0, 0, 1, 3, 0) mit m = 9, r = 44, k = 17, dim S = 17. Aus g = d = 0 folgt 0 <= p <= 0, also p = 0 und nach D1 sofort |Y| = 2k.
   * E2 (6n <= dim S bei |Y| = 2k und 2 != 0): Aus p = 0 folgt D = 0, also u_i(h) = w_i(h) = 0 für alle h ∈ H, damit psi(h) = 0 (H_e = H, E_e = 0) sowie u(j) = 0 für alle j ∈ J^3_0 (q_Y = 0). Die in Schritt 3 nachgerechnete quadratische Kopplung bei 2 != 0 liefert 6n = 6dim H_e <= dim S + 0. Hier ergibt das 18 = 63 <= 17, Widerspruch. Lückenlos.
Skizze
Keine Teile nur skizziert; sämtliche im Text verwendeten oder kurz zitierten Identitäten (inkl. K33, K37, a_i*Z ⊆ K'', T8, D1 und E2) wurden oben direkt nachgerechnet.
Nicht geprüft
 * K35 selbst (als Voraussetzung aus Anhang A übernommen; hängt an der Ableitung nach z im bewegten Rahmen und an K' ∩ Z = 0).
 * Die Vollständigkeit der in Anhang A vorgegebenen Fallliste der neun Tupel (insbesondere die Kernungleichung 5s <= 12g + 24d + h* - 2*nu und der Satz über invariante Räume, aus denen die Liste der neun Fälle stammt).
Warte auf dein OK für Schritt 5 (Fazit).


---

Schritt 5 · Fazit
Fehler gefunden: Nein — der geprüfte Prosabeweis in Anhang B (Teile A.0–A.3 und B.1–B.3, insbesondere die Rahmenwahl mit Scherung, K39/K42, die Faseridentität g <= p <= 2g und das Starrheitslemma K43) hält in allen nachgerechneten Schritten stand. Der schwächste und darstellerisch empfindlichste Schritt ist B.1 beim Schluss E_e ⊆ S ∩ L_0 = 0, weil E_e ⊆ S im rein statischen Rahmen falsch ist und zwingend an der Ableitung im bewegten Rahmen aus A.0 hängt, im Text aber ohne Definition von E_e, L_0, q_Y nur über L1/L2 zitiert wird. Für eine Lean-Formalisierung sind zudem kleinere redaktionelle Lücken zu schließen: im Satzkopf von K43 (B.2) fehlen die tatsächlich benutzten Voraussetzungen „K unendlich“ und „K35“, und in A.3 sollten die beiden zitierten, aber elementar nachrechenbaren Bausteine a_iZ ⊆ K'' und T8 (K^r = K'' + b_0K') explizit ausgeführt werden. Der neue Ausschluss des Restfalls (Fall 9, p = 2) über K43 ist dagegen überraschend robust, elementar und charakteristikfrei. Nicht geprüft (und damit das einzig verbleibende Risiko für R_K(<3,2,9>) = 45 bei char K != 2) sind die als bekannt vorausgesetzten Bausteine aus Anhang A: der Ausgangsrahmen aus R328Frame.lean (inklusive SN2), der Beweis von K35 im bewegten Rahmen sowie die Kernungleichung (Q17–Q21) samt Vollständigkeit der neun Fälle.
