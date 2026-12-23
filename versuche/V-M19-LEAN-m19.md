# V-M19-LEAN – R_F₂(⟨3,2,19⟩) ≥ 94 in Lean; Schritt 3 (straffe Lage) nicht begonnen

- **Ziel:** Endsatz `94 ≤ tensorRank (ZMod 2) 3 2 19` ohne `sorry`, ohne Zusatzaxiome, ohne Voraussetzung über kleinere Breiten. Außerhalb der Stufen. Auftrag `erkundung/char2-allgemein/auftrag-opus-lean-m19.md`, Bericht `erkundung/char2-allgemein/opus-lean-m19.md`.
- **Erreicht (in Lean, lokal ohne `sorry`, nur Standardaxiome; Actions-Lauf steht mit dem Pull Request an):** Paket `erkundung/char2-allgemein/lean/paket-m19/`.
  - Schritt 1: (NS) `normal_syzygy`, (K+) `saturated_relKer_eq_bot` und `coupling_plus_of_moves`, das Profil `binary_profile` mit d > 0 ⇒ m ≥ 9k + 2, (B) `lower_bound_B_zmod_two`, `lower_bound_slope_44_9_add_two_zmod_two` (44m + 2 ≤ 9R ab m = 20).
  - Schritt 2: `profile_m19` (Länge genau 93, Profil (2, 0, 0, 0, 3, 6), dim S = 36).
  - Schritt 4 als eigenständige endliche Aussage: `image_rank_le` (∑ dim E_N ≤ 4j − 4) nach Dots Kurzbeweis, ohne Aufzählung.
- **Nicht begonnen:** Schritt 3, also Dimensionsanschluss, β-Erweiterung von `BinaryFrame`, binärer Abstieg mit den Q_ν, Punktkerne und augmentierte Zeilen. Damit fehlt der Endsatz. Grund: Umfang. Den Abstieg gibt es im Repo nirgends in Lean, und allein er ist größer als das ganze Paket. Ein mathematisches Hindernis habe ich nicht gesehen. Die genaue Liste steht im Bericht, §6, mit der Zielaussage `no_tight_m19`.
- **Was hilft (hergeleitet):**
  - (K+) geht ohne dΩ und ohne M_{Y,0}. Im Gleichheitsfall gibt `uS_add_nu_le` für beide Koordinatenrichtungen ν = 0, und damit verschwinden die Richtungsfehler auf Y.
  - Dots Fehlertripel E, E′ sind die Brent-Fehler der drei Koszul-Syzygien (0, −a₂h, a₁h), (a₂h, 0, −h), (−a₁h, h, 0).
  - Für m = 19 schließt die Profilarithmetik einen Rahmen kürzer als 93 von selbst aus. 44m + 1 ≤ 9r ist dafür nicht nötig.
  - Schritt 4 braucht nur Wertetabellen und die Fano-Parität. Mit f(0) = 0 und dem Nullpunkt in der Geradensumme wird (5) randfallfrei.
- **Technisches:**
  - `decide` über F₂³: ∀/∃ über `Fin 3 → ZMod 2` vorher auf Tripel umschreiben (`forall_V3`, `exists_V3`).
  - Eigene `Decidable`-Instanzen über `match` und kein `classical` im selben Beweis; sonst Heartbeat-Grenzen bei `rw`/`change`.
  - `Finset.card_filter` gibt `filter (fun i => P i)`. Für `omega` eine `rfl`-Gleichung zu `filter P` dazulegen.
- **Runde und Datum:** Auftragsnummer `opus-lean-m19`, 23.12.2026.
