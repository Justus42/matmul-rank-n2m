Außerhalb der Stufen, ungeprüft, kein Status.

# V-ES: Aus zwei Rahmen eine Steigung über 39/8 oder die Grenze 54/11 gewinnen

- **Ziel:** Für ⟨3,2,m⟩ aus der Rahmenanalyse entweder m ≥ 11k für jede Ersparnis k = 5m − r herleiten (Steigung 54/11) oder wenigstens eine untere Steigung über 39/8, ohne die Annahme s = 0. Gehört zu keiner Stufe. Auftrag: `erkundung/moonshots/auftrag-fable-ersparnis-und-steigung.md`. Bericht und Programme: `erkundung/moonshots/claude/fable-ersparnis-und-steigung.md` und der gleichnamige Ordner.
- **Idee:**
  1. **Vierte Kopie.** Der Syzygienraum K_φ (Dimension m + k + g) enthält drei Kopien des Transporterraums H (Koszul-Syzygien, zusammen 3n − s). Eine vierte, davon unabhängige Kopie gäbe 4n ≤ m + k, also mit n ≥ 3k die Grenze m ≥ 11k. Kandidat: Y_G = Σ_{t∈Ω} t_t(G)·C_t, wobei G·B_tᵀJ = t_t·A_t auf den Rang-zwei-Stellen gilt.
  2. **Kopplung der beiden Rahmen.** Der erste Rahmen (Farbe fest, Zeilen bewegt) hat die Kette P ⊇ H ⊇ W, der transponierte (Zeile fest, Farben bewegt) die Kette P′ ⊇ H′ ⊇ W′ ⊇ I′. Zwischen beiden gilt ⟨p, q·θ⟩ = 0 für p ∈ P, θ ∈ P′ und q ∈ 𝔸 = ⟨1, a₁, a₂, ε⟩. Die Hoffnung war eine Ungleichung, die n = dim H und T = dim W′ gemeinsam gegen m beschränkt.
  3. **Körperkriterium aus dem Profil.** Am Profil ablesen, warum die Breiten 13 bis 15 ein drittes Körperelement brauchen.
- **Woran es scheiterte:**
  1. Der Kandidat Y_G ist nicht wohldefiniert. Skaliert man eine Stelle mit (a, b, c), abc = 1, so ändert sich t_t um b/a und C_t um c. Das Produkt t_t·C_t ändert sich um 1/a². Kanonisch sind nur die Koszul-Elemente; sie entsprechen in den Koordinaten K ≅ K^Ω den Vektoren (t_t·L_t(w))_t mit der Geraden L_t der Stelle, und das sind genau drei Kopien. Die Rechnung zeigt dasselbe (`koszul_strand.py`): Bei den Dateien für m = 13 bis 27 ist Y_G von den Koszul-Elementen unabhängig, beim 486er überlappt es in neun Dimensionen. Das hängt an der zufälligen Normierung der Dateien.
  2. Die Orthogonalität sagt nur P′ ⊆ (P + a₁P + a₂P + εP)^⊥, in den Blöcken mit Gleichheit. Die Kette des zweiten Rahmens ist damit das Dual des ε-Wachstums von P + a₁P + a₂P + εP, und alle daraus gezogenen Ungleichungen sind Umformungen von dim W′ = 2k + 2g′ + z und der Konvexität der Kette. Für sich gibt der zweite Rahmen nur m ≥ 3k (bei I′ = 0). Die Wachstumstabellen (`bigraded.py`) zeigen kein weiteres Gesetz: Das reine ε-Wachstum von P ist nicht einmal einheitlich in k.
  3. Beide Profile sind Größen über dem algebraischen Abschluss. Die binären Blöcke unterscheiden sich im ersten Rahmen (n = 5, Schlupf 2), aber die Rechnung sagt nicht, warum es über F₂ keinen Block ohne Schlupf gibt.
- **Was man daraus lernt:**
  - Mit den Zählidentitäten beider Rahmen ist das Profil m = 9k (ohne lineare Relationen in H) und sogar m = 8k (mit solchen) verträglich. Die Grenze 54/11 braucht einen geometrischen Eingang von der Art der Kapazitätsschranke in `erkundung/moonshots/openrouter/astra-32m-dichte-netze.md` §4.
  - Kandidaten für zusätzliche Elemente im Syzygienraum müssen unter der Skalierung der Stellen invariant sein. Unter den Ausdrücken t_t·f(L_t)·C_t ist das nur der lineare.
  - Ein Wiedereinstieg wäre die Ω-Identität aus §8 des Berichts (W wird modulo der symmetrischen Tensoren nur von Rang-zwei-Stellen getragen) oder ein Beweis, dass der zweite Rahmen keine Blöcke L₃ hat und je Block L₂ vier Blöcke L₁ braucht.
- **Nicht abgedeckt:** Verfahren mit s > 0 oder ρ_H > 0 (es liegt keines vor); die Blöcke der Breiten 37, 96 bis 98 und 195 bis 197; der Abgleich mit dem linearen Programm der Grenzanalyse.
- **Runde und Datum:** außerhalb der Stufen, 22./23.12.2026.
