Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Lean-Paket E (`erkundung/steigung-150-31/lean/paket-a9-e/`, PR #940)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Rückmeldung von Claude Code, die Dateiliste und der Stand der Actions. Den Lean-Code habe ich nicht gelesen.

**übernommen (Quelle)** — Drei neue Dateien mit zusammen 858 Zeilen, ohne `sorry`, 60 Sätze mit höchstens den drei Standardaxiomen:

- **`RigidContractE.lean`, Nr. 10 (`block_contraction`):** π₀ ist surjektiv, dim V∞ = 8, π n = π₀ ∘ A n, A(n_t) z_t ∈ D an jeder Stelle, und u + dim D ≤ 8.
- **`RigidCubicE.lean`, Nr. 11 (`cubic_kernel`):** ker ev₃ = range mulR₀ und S⁽¹⁾ = J.
- **`RigidLiftE.lean`, Nr. 12 (`pair_lifts`):** die Lifts, B(V∞) = 0 × U′ und **u + dim D = 8**.

Dazu zwei Folgerungen für die späteren Pakete:

- `finrank_Dsp_le_one`: Aus u ≥ 7 folgt dim D ≤ 1.
- `finrank_Dsp_eq_one`: Aus u ≥ 7 und D ≠ ⊥ folgen dim D = 1 und u = 7.

Abweichungen: Alle Köpfe nehmen `hA` und `hf`. π₀ hat einen expliziten Schnitt. Für den Annihilator ist nur die Einbettung in J als eigener Satz bewiesen; die Gleichheit folgt aus den Dimensionen.

**hergeleitet (Prosa)** — Beide Actions-Läufe des PR sind grün. Mit den beiden Folgerungen bleibt für u = 7 nur noch Q2, also u ≥ 7 aus der Quotientenbasis. Dazu kommt Nr. 15 (D ≠ ⊥). Das ist der Inhalt von F′ bzw. H.
