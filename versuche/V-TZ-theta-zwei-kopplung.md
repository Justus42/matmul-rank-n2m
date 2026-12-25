Außerhalb der Stufen, ungeprüft, kein Status.

# V-TZ: Ausschluss der θ ≥ 2-Zweige über die Kopplung der gemeinsamen ℰ mit nicht gemeinsamen Normalen

- **Ziel:** Ein Werkzeug, das H4 außen, H5 bei θ = 2, 3 und H6 bei θ ≥ 2 zugleich ausschließt. Es soll ohne m und ohne Profilzahlen auskommen. Auftrag: `erkundung/moonshots/auftrag-opus-theta-zwei-allgemein.md`. Bericht und Programme: `erkundung/moonshots/claude/opus-theta-zwei-allgemein.md` und der gleichnamige Ordner.
- **Was trägt (siehe Bericht):** die exakte Mehrebenen-Kontraktion (Satz KM mit Punktform des Defekts) und der Keilquotientensatz Q. Q besagt: Modulo der Keilkoordinate M_σ ist ℰ binär und ausgerichtet, mit Ū = A ⊗ M̄_bin, h̄ = a − r_σ und π(M_f) gleich für alle f.
- **Idee und Scheitern, drei Ansätze:**
  1. **Summe über alle Ebenen.** Mit A ⊗ M_f ⊆ U + Δ_f für jedes f folgt A ⊗ M_bin ⊆ U + Σ_f Δ_f. Hoffnung: Der Summenspann ist klein, und 3·dim M_bin übersteigt m − dim K₂ + dim Σ Δ_f. Scheitert: Σ_f Δ_f kann die ganze Keilkoordinate A_F ⊗ M_σ (über F₂ beliebig groß) füllen. Ohne die Lage von U_σ gibt das keine Schranke.
  2. **Saubere Ebenen im Modell r_σ = 1.** Zwei Formen f ohne Defekt mit verschiedenem M_f gäben 6 > 5 bei m = 14. Scheitert: Nach Satz KM ist δ_f(b) = 0 genau dann, wenn die Ebene von b in ker f liegt. Eine saubere Form gibt es also nur, wenn alle nicht ausgerichteten Ω in einer Ebene liegen. Das ist schon Satz K.
  3. **Punktform mit Dimensionszählung.** Modulo U ist der Defekt P ⊗ ν_b mit P = Ebene(b) ∩ ker f. Zusammen mit Q ergibt das 3c_f ≤ d_σ + δ_f^σ mit d_σ = m − dim K₂ − 3(a − r_σ). Scheitert: Das ist genau Dots Rangtest (rank Z\* ≥ 3h − 14) in Keilkoordinaten. Die Register werden nicht kleiner, weil Dots Z\* schon dort liegt.
- **Hängestelle:** Offen ist nur die Lage von U_σ = U ∩ (A_F ⊗ M_σ) zum labelbestimmten Defektspann Δ_f. Ihre Dimension d_σ ist durch m festgelegt. (R1) sieht X_σ = ker ℰ̄ nicht direkt, (KW) bestimmt nur Δ_f.
- **Was man daraus lernt:**
  - Außerhalb der Keilkoordinate ist alles bestimmt und für alle Ebenen gleich.
  - Ein Ausschluss muss in der r_σ-dimensionalen Keilkoordinate geschehen.
  - Wiedereinstieg: die Polynomnormalform (Bericht §4). Bei r_σ = 1 ist die Keilkoordinate Σ z^i α_i(x) mit binären α_i. Bei Grad eins ist sie dasselbe wie farbweise ausgerichtete binäre Tripel (α₀, α₁, α₀+α₁) mit Σ_c ℓ_c ∧ α_{c+1}(ρ_c) = 0. Dort sind U_σ und Δ_f durch dieselben Daten ausgedrückt.
- **Nicht abgedeckt:** keine Neuberechnung der Masken aus H4 und H5; kein Modell der neun Labeltypen aus H6 §7; Grad größer als eins in der Polynomnormalform.
- **Runde und Datum:** außerhalb der Stufen, 25.12.2026.
