Außerhalb der Stufen, ungeprüft, kein Status.

# V-OTZL: Ausschluss des nichtbinären Typs (3,1) bei θ = 2 über die Länge

- **Ziel:** H4 außen und H5 bei θ = 2 im nichtbinären Typ (3,1) (r_σ = 1, Grade ≤ 1) ausschließen, und zwar über einen Eingang, der die Länge sieht. Auftrag: `erkundung/moonshots/auftrag-opus-theta-zwei-laenge.md`. Bericht und Programme: `erkundung/moonshots/claude/opus-theta-zwei-laenge.md` und der gleichnamige Ordner. Ausgangspunkt: `versuche/V-FTZ-theta-zwei-laenge.md`.
- **Was trägt (siehe Bericht §§2–3):**
  - die Kreuzidentität s∘Π = (id ⊗ ℰ)∘χ;
  - Satz P als Gleichung: δ + dim(𝒰 ∩ 𝔗) = 1 bei ω_L = 0;
  - der Labelisomorphismus V/B ≅ (a₀ ∧ A) ⊗ J\* mit starren Labels;
  - die Paketgeometrie: a₀ = P bei gleichen Punkten, a₀ = (δ₂, δ₁, 1) bei verschiedenen Punkten;
  - die Trennung des H4-Registers: 888 der 1 040 nichtbinären Masken sind mit Typ (3,1) verträglich.
- **Idee und Scheitern, drei Ansätze:**
  1. **Punktpreis in der verdrehten Normalform.** Satz B (Injektivität am Punkt) auf Ω mit x = p ⊗ ν + ñ ⊗ t, y = q ⊗ ν + ñ ⊗ s übertragen. Scheitert:
     - Modulo p bleibt der Kreuzwert durch die Farbe-0-Rechte bestimmt, aber pro Punkt bleibt ein Rest bis zu drei Dimensionen in p ⊗ A ⊗ J\*.
     - Die Summe über alle Punkte kommt nicht unter 17. Selbst die verlustfreie Form |Ω| ≤ 2 min_c dim D_c träfe nur Masken mit min β_c = 6 (208 der 888 verträglichen). Bei β = (7,7,9) und (7,8,8) gibt sie 18.
  2. **Lemma S mit Schlupf.** Unter (IH₁₄) muss in jedem 69-Verfahren für jedes U′ mit 3 ≤ dim U′ ≤ 11 der Schnitt R ∩ A² ⊗ U′² mehr enthalten als den Spann seiner Basisprodukte. Scheitert: Das ist kein Widerspruch. Eine Schranke für diesen Schlupf nach oben fehlt. Die Twist-Teile m ⊗ t, m ⊗ s mit m ∈ ⟨P, a₀⟩ erlauben gerade die Summen über gemeinsame linke Faktoren, die den Schlupf erzeugen.
  3. **Eingeschränkter Rang, lokale Suche.** Minimales dim R mit R = Σ_L L ⊗ R_L ⊇ τ(A ⊗ U), R_L normalförmig. Scheitert:
     - Die Heuristik liegt bei den ausgerichteten Typen 1 bis 3 über dem bekannten Optimum (31 statt 30, 48 statt 45).
     - Beim verdrehten Analogon (0,1) mit m = 5 findet sie 26 gegen die Untergrenze 25.
     - 69 gegen 70 bei m = 14 kann sie nicht auflösen.
- **Was man daraus lernt:**
  - Die Länge geht über Satz P nur als Dimensionsbilanz ein, und die Bilanz lässt genau eine Einheit frei.
  - Alle drei Wege brauchen eine Untergrenze für einen Teilraum von R, der nicht von Produkten erzeugt ist: den Kreuzwertraum, R ∩ A² ⊗ U′², oder den eingeschränkten Rang exakt.
  - Bei η₀ = 0 gilt ρ(3,1) ≤ 45 + ρ(0,1). Das eingeschränkte Modell kommt also vermutlich genau auf 70. Die Frage entscheidet sich an einer Einheit.
- **Wiedereinstieg:**
  - Fallunterscheidung nach Satz 2.2. Im Fall δ = 0 sind die Hüllen direkt, und Satz B gilt farbweise bis auf den Twist-Rest. Das ist ein endliches Teilproblem.
  - Nur die 208 verträglichen Masken mit min β_c = 6 können überhaupt einem Punktpreis erliegen.
  - Gekoppelter eingeschränkter Rang in A ⊗ F₂⁵: Können Ω, die C und X_σ mischen, eine Einheit gegenüber der direkten Summe sparen?
- **Nicht abgedeckt:** das H5-Register; die übrigen Typen; θ = 3; Grade ≥ 2; Fables Weg (b) (Aufzählung der Kodimension ≥ 2); der binäre Teil.
- **Runde und Datum:** außerhalb der Stufen, 25.12.2026.
