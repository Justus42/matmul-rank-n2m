Außerhalb der Stufen, ungeprüft, kein Status.

# V-R4M-runde3: Eigenwertzählung auf der Hülle (⟨4,2,9⟩, q = 6, Lage b) und Fasersumme bei ⟨4,2,8⟩ (7,10,16,0,1)

- **Ziel:**
  - ⟨4,2,9⟩: Lage (b) von (7,11,16,0,2) bei q = 6 ausschließen. Dort gilt X*⊗K ⊆ R^c mit konstantem K, und A₂, A₃ kommutieren.
  - ⟨4,2,8⟩: den konstanten Zustand (7,10,16,0,1) ausschließen.

  Bericht: `erkundung/n2n/opus-rest-4m-runde3.md`.
- **Idee:** Antigravitys Schritt 4 aus dem Ausschluss von (7,9,15,0,1) übertragen. Jede aktive Wurzelgerade soll einen gemeinsamen Eigenwert liefern. Mit wenigen Eigenwerten und eindimensionalen Fasern ergibt sich dann ein Widerspruch zu dim ℒ. Als allgemeine Form dient das Zähllemma WZ: dim ℒ ≤ Σ f(p_i).
- **Woran es scheiterte:**
  1. ⟨4,2,9⟩, Lage (b): R_z ist bewegt, also gibt es ROOT nur auf der Hülle (HROOT). Die Hüllensterne auf K^⊥ haben Rang ρ⁺ − 2 ≥ 6 in einem Ziel der Dimension 5 + e und sind nicht bijektiv. Die kommutierenden A₂, A₃ leben nur auf dem echten Quotienten. Die Hüllenfasern lassen sich nur durch f + e beschränken.
  2. ⟨4,2,8⟩: Ohne vollen Block X*⊗β₀ ist die Rangabfallmenge der Schar (f₂ − λ₂f₁, f₃ − λ₃f₁) : U² → L nicht als endlich erwiesen. Damit fehlt eine Schranke für die Fasersumme.
- **Was man daraus lernt:**
  - Für ⟨4,2,9⟩ braucht man eine Wurzelfassung für bewegte R_z, etwa eine Spezialisierung bei z = z_t mit Kontrolle des flachen Grenzwerts von R_z. Oder man zeigt e = 0 auf dem Block K^⊥.
  - Für ⟨4,2,8⟩ braucht man eine Grad- oder Längenschranke für die Rangabfallmenge einer 14 → 10-Schar mit kommutationsartiger Zusatzstruktur aus h = 16.
- **Runde und Datum:** außerhalb der Stufen, 2026-12-16.
