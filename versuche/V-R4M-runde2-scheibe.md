Außerhalb der Stufen, ungeprüft, kein Status.

# V-R4M-runde2: Hülle und Kommutation bei m = 8, s ≤ 1, und das Produktlemma bei m = 9, q = 6

- **Ziel:**
  - ⟨4,2,8⟩: (6,10,15,1,0) und (6,10,15,1,1) bei q = 5.
  - ⟨4,2,9⟩: (7,11,16,0,2) bei q = 6.

  Bericht: `erkundung/n2n/opus-rest-4m-runde2.md`.
- **Idee:**
  1. Den m = 9-Weg HH9 → GL → KZ übertragen, wie im Bericht `opus-rest-4m-m9.md`.
  2. Aus X*⊗K ⊆ R_z (Folgerung PR, Gleichheitsfall) einen Widerspruch über die eingeschränkte Zerlegung auf X⊗K^⊥ gewinnen.
- **Woran es scheiterte:**
  1. Bei m = 8 und ρ = 6 gibt HH nur ρ⁺ ≥ 6. Den konstanten Zweikern gibt es nur bei ρ⁺ = 6, und den schließt s ≤ 1 schon aus. KZ braucht s ≥ 2. GL liefert dim G^c ≥ 4, und das gilt ohnehin, weil S_Z⊗J₀ ⊆ G^c.
  2. Die eingeschränkte Zerlegung hat bei m = 9 und q = 6 kommutierende Sterne A₂, A₃ auf H/D(v), die Dimension 5 hat. Ein gemeinsamer Eigenvektor gibt einen Dreierscheiben-Rückkehrvektor außerhalb von D(v). Daraus folgt ohne Konstanz kein Widerspruch. Ein Dimensionsschluss über Rang-1-Tensoren im Kern (Segre) greift ebenfalls nicht.
- **Was man daraus lernt:** Der Hebel bei m = 8 und s ≤ 1 muss am Produktanteil X*⊗J₀ ⊆ R^c ansetzen, nicht an der Hülle. Etwa so: B4 auf der Zerlegung P̄ = p(X⊗Y₀) ⊕ X⊗(Y/Y₀) auswerten. Bei m = 9 und q = 6 lohnt sich vielleicht eine Dreierscheiben-Quadrikschranke wie bei Antigravity Nr. 1, angewandt auf den gemeinsamen Eigenvektor.
- **Runde und Datum:** außerhalb der Stufen, 2026-12-16.
