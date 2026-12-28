Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6SL: Der Fall (12, 1, 12) bei u = 0, ρ′ = 1, j = 12 – Ansätze ohne Ergebnis

- **Ziel:** Den Fall (12, 1, 12) schließen. Dort bestehen 53 Slotbahnen in Fall I den Brent-Test modulo X_in (Satz Q aus `erkundung/char2-allgemein/opus-14-3-h6-gleichheit.md`).
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-slot.md`, zweiter Teil.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-slot.md` und der gleichnamige Ordner. Dort steht, was getragen hat: Satz Q bei j = 10 ist vollständig gerechnet, mit und ohne Lemma A. Hier stehen nur die Ansätze zu (12, 1, 12), die nicht getragen haben.
- **Idee und Scheitern:**
  1. **Lemma A bei j = 12 (Aufstieg nach j = 13).** Liegt ein x̄ in m ≥ 2 Slotgruppen, so ist dim B ∩ (A⊗U)³ ≥ f₁₂ + m ≥ 24 = f₁₃ mit U = X_in + ⟨x⟩.
     - Grund des Scheiterns: Bei j = 13 besteht Satz Q in allen 3 Slotkonfigurationen. Der Aufstieg schließt also nichts aus.
  2. **Zahl der Aktiven.** Satz 1 aus OST liefert genau 17 − κ₀ = 5 Vektoren e_j. In der Relaxierung von Satz Q ist ihre Zahl frei.
     - Grund des Scheiterns: Bei d = 2 hat das Ziel (A⊗Q̄)/φ_E(B^E) höchstens die Dimension 4. Fünf Vektoren reichen, die Schranke greift nicht.
  3. **Dimensionszählung in E.** Aus E = B^E + C_in + ⟨e_1, …, e_5⟩ und 42 = 25 + 12 + 5 folgt: Die Summe ist direkt, dim B^E = 25, dim C_in = 12, und die e_j sind modulo B^E + C_in unabhängig.
     - Grund des Scheiterns: Modulo X_in folgt daraus nichts Neues. Die s + 5 − 6 Relationen zwischen φ_E(B^E) (Dimension s) und den ē_j heben sich zu Elementen von A⊗X_in. Diese ergänzen (B^E ∩ A⊗X_in) ⊕ C_in genau zu A⊗X_in, und die Zählung geht für jedes s auf: (25 − s) + 12 + (s − 1) = 36. Ein Widerspruch müsste die X_in-Anteile der x_j, y_j kennen. Die sieht der Quotient nicht.
- **Was man daraus lernt:**
  - (12, 1, 12) ist mit Information aus dem Quotienten X/X_in allein nicht zu schließen. Keiner der drei Ansätze verlässt den Quotienten wirklich.
  - Ein Werkzeug muss die Lage in A⊗X_in modellieren: B_in (Dimension 22), C_in = ⟨q_i⊗x_i⟩ mit K = K_loc (e = 0), die Punktrelation in B_in und die X_in-Anteile der fünf Aktiven. Erst dann lässt sich die Zerlegung A⊗X_in = (B^E ∩ A⊗X_in) ⊕ C_in ⊕ L aus Ansatz 3 prüfen.
- **Wiedereinstieg:**
  - (a) Die 53 Slotbahnen mit ihren Y-Formen auflisten (`quot 2 0 list=200` im Ordner von `opus-14-3-h6-gleichheit`). Für jede ein Inaktivmodell in X_in aufstellen, mit den Spalten von ORR bei j = 12 und K = K_loc.
  - (b) Zuerst prüfen, ob in den 53 Bahnen dim φ_E(B^E) = 3 gilt. Dann wäre B^E ∩ A⊗X_in = B_in^E, und L hätte die Dimension 2.
- **Runde und Datum:** außerhalb der Stufen, 28.12.2026.
