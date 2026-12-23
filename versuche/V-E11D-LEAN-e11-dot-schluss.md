# V-E11D-LEAN: E₁₁ in Lean, der Fall u = 1 ausgeschlossen, Satz 55 ohne Annahme gebaut

- **Ziel:** `NoE11U1` und damit 55 ≤ R_F₂(⟨3,2,11⟩) in Lean, außerhalb der Stufen.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-lean-e11-dot-schluss.md`. Bericht: `erkundung/char2-allgemein/opus-lean-e11-dot-schluss.md`.
- **Erreicht (hergeleitet, in Lean, ohne `sorry`, ungeprüft):** Modul `E11DotSchluss.lean` in `erkundung/char2-allgemein/lean/paket-e11-rang-drei/`.
  - `u_one_false`, `u_ne_one_AB`, `noE11U1`.
  - `eleven_rank : 55 ≤ tensorRank (ZMod 2) 3 2 11`, ohne Hypothesen. Achsen: propext, Classical.choice, Quot.sound.
- **Weg:** Dots §§3–5 mit denselben Objekten (X, Y, j, k, i, ⟨2,2,3⟩), aber:
  - keine Lokalisierung an P₀, sondern klassenweise Auswertung über die sieben binären Punkte (`hfA`, `pi_par`, `pi_perp`);
  - Normalform aus einer Zerlegung der Relation ρy = X(y)ρw₁ + Y(y)ρw₂ (Tabelle `wtab`, `decide`), nicht aus der formalen Gleichung für 𝒬;
  - Eindeutigkeit der ersten Fehlersyzygie über eine kubische Identität in Rel₃ (`cubic_zero`) und ebene Geometrie (`par_of_quad`);
  - Schluss mit dem vorhandenen Endtest `E11Schluss.dot_targets` und `E11EndtestZwei.sec2_core` aus dem Fall u = 2, mit f = κ_J/κ_B und g = κ_J/κ_C.
- **Gescheitert:** nichts Mathematisches. Eine Lücke in Dots Prosa habe ich nicht gefunden.
- **Technisches:**
  - Den Beweis von `E11UEins.first_syzygy_line` habe ich als `syz_data` kopiert und erweitert (Spannaussage für K′ mit Y-Teil in M_Y), statt `E11UEins` zu ändern.
  - Bei `Submodule`-Skalarmultiplikation vor `linear_combination` erst `Submodule.coe_smul` mit `simp` auflösen.
  - `rw [mul_left_comm, …]` greift in großen Produkten oft an der falschen Stelle; besser eine Hilfsgleichung mit `ring` beweisen und dann umschreiben.
  - Kopien unter `lean/YangBounds/` vor dem Commit löschen.
- **Runde und Datum:** Auftragsnummer `opus-lean-e11-dot-schluss`, 23.12.2026.
