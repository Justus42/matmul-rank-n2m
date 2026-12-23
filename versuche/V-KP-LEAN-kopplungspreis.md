# V-KP-LEAN – Steigung 44/9 über F₂ in Lean; §§3–4 (NS, K+) nicht begonnen

- **Ziel:** Endsatz über `ZMod 2`: für jedes m und jedes Verfahren der Länge r für ⟨3,2,m⟩ gilt 44·m ≤ 9·r, ohne `sorry`, ohne Zusatzaxiome, ohne Voraussetzung über kleinere Breiten; wenn billig auch die Fassung mit +1. Außerhalb der Stufen. Auftrag `erkundung/char2-allgemein/auftrag-opus-lean-kopplungspreis.md`, Bericht `erkundung/char2-allgemein/opus-lean-kopplungspreis.md`.
- **Erreicht (hergeleitet, in Lean, lokal ohne `sorry`, nur Standardaxiome; Actions-Lauf steht mit dem Pull Request an):** Paket `erkundung/char2-allgemein/lean/paket-kopplungspreis/`.
  - `lower_bound_slope_44_9_zmod_two`: 44m ≤ 9·R_{F₂}(⟨3,2,m⟩) für jedes m.
  - `lower_bound_slope_44_9_add_one_zmod_two`: 44m + 1 ≤ 9·R_{F₂} für m ≥ 1.
  - Weg: Teil 2 Punkt 1 von `opus-gegenlesung-kopplungspreis.md`, mit den vier Bausteinen (a)–(d) als eigene Sätze. Der Null-Defekt-Satz `six_n_le_S` kommt aus `paket-lemma-f`.
- **Nicht begonnen:** Dots §3 (NS) und §4 (K+), damit auch 9R ≥ 44m + 2 ab m = 20 und die Schranke (B). Grund: nicht Teil des Ziels. Ein mathematisches Hindernis habe ich nicht gesehen. Was fehlt, steht im Bericht, §7.
- **Was hilft (hergeleitet):**
  - ℛ direkt mit ℓ = C·a bilden (C = adj(Sᵀ) aus `BinaryFrame`), statt h-Koordinaten umzurechnen. Gebraucht wird nur dim ℛ ≥ 3n − m, und das gilt für jedes konstante C, weil ℓ_j H ⊆ J.
  - Das Verschwinden auf Y braucht keinen Rangbegriff für die binäre Matrix c_t. Außerhalb von Ω gibt der Hauptbaum b = b₀a (`scaled_basics_gen`). Im Rahmen ist das ein Kernvektor w ≠ 0 von c_t, und w ≠ 0 folgt aus det T ≠ 0. Mit c² = c bleiben drei Fälle: eine Spalte null oder beide gleich.
  - s = 0 ist für 44/9 nicht nötig.
- **Technisches:**
  - Im Namensraum `YangBounds.Slope.Binary` löst `Jspace` zu `YangBounds.Slope.Jspace` auf; das ist eine Abkürzung nur für `RatFunc`. Für allgemeine Körper `S4BedingterAusschluss.Jspace` schreiben.
  - `simp` mit `LinearMap.coeFn_sum` gibt es in dieser Mathlib nicht. Für Summen linearer Abbildungen besser punktweise Gleichungen (`relSum_eq`, `frobRel_eq`) beweisen und mit `rw` einsetzen.
  - `elan toolchain install` lädt von `release.lean-lang.org`; in Sitzungen ohne diesen Host das Archiv aus den GitHub-Releases von `leanprover/lean4` nehmen und unter `~/.elan/toolchains/leanprover--lean4---v4.36.0` ablegen.
- **Runde und Datum:** Auftragsnummer `opus-lean-kopplungspreis`, 23.12.2026.
