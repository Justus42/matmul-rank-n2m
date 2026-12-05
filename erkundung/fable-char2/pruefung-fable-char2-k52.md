Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Chats zu `fable-char2-k52-antwort.md`

Die Antwort stammt von Claude Fable 5.2. Justus hat sie am 05.12.2026 über die Claude Console gestellt, mit dem Auftrag und Material aus `fable-char2-k52.md`; das ist dieselbe Frage wie im ersten Astra-Batch. Der Chat außerhalb der Stufen hat die Antwort gelesen. Das ist keine Prüfung nach Abschnitt 5. Fable ist ein Claude-Modell, eine Lesung durch ein Nicht-Claude-Modell steht aus.

## Kern der Antwort

- **Fall B fällt.** In `moving_second_brent_range` ersetzt die zweite Hasse-Ableitung die Division durch 2. Daraus folgt T-17′: brentQ(ker brentU) ⊆ S ⊓ Usp, ohne Voraussetzung an 2. Bei d = 0 mit Fasereigenschaft ist S ⊓ Usp = 0, also brentQ = 0 und damit s = 0. Fall B hat s = 1.
- **Fall A fällt durch Zählung nicht.** Der Ersatz für K52 ist 6n − κ ≤ dim S. Fall A erfüllt ihn mit Gleichheit (κ = 1). Fable gibt zusätzlich eine Fassung ohne bewegten Rahmen an: 𝒳 = {Ξ ∈ k^{3×m} : α_tᵀ Ξ β_tᵀ ∈ k·1₂ für alle t} mit dim 𝒳 = 10.

## Kontrolle des Chats

- **(H2) nachgerechnet.** Für Hasse-Ableitungen gilt D^[2](fg) = D^[2]f·g + D^[1]f·D^[1]g + f·D^[2]g in jeder Charakteristik. Für 𝔾 = G₀ + zG₁ − z²G₂ ist 𝔾^[2] = −G₂. Aus 𝔾ξ = 0 folgt G₂ξ = 𝔾^[1]ξ^[1] + 𝔾ξ^[2].
- **Stelle der 2 in T-42 bestätigt.** In `paket-3/SlopeQuadratic.lean`, Zeilen 246–252 und 279, steht die 2 genau auf den Diagonaleinträgen (`(2 : K) • x 0`, `x 3`, `x 5`), also als Ableitung von aᵢ². Das deckt sich mit Fables §4. Fable hatte diese Datei nicht.
- **Ohne `hTwo` bestätigt.** `zero_d_brentU`, `usp_le_g` (einschließlich S ⊓ Usp = ⊥ im Beweis), `c_comb_injective` und `c_square_mem_usp` tragen kein `hTwo`.
- **Schluss punktweise.** Aus c₁²·h = 0 folgt c₁·h = 0 in jeder Charakteristik, weil der Schluss im Körper geschieht.
- **Nicht nachgerechnet** ist die Übersetzung von (H2) in (H2′) über `second_normalized`, `first_normalized` und `sum_normalized`. Fable kannte diese Definitionen nur aus ihren Verwendungen. Genau dort liegt die Fehlerquelle.

## Einordnung des Chats

Wenn T-17′ hält, fällt Fall B. Die Restbilanz hatte ihn als „ganz offen, neuer Gedanke nötig“ geführt. Der entscheidende Test ist eine Lean-Fassung von `moving_second_brent_range'`, denn der Lean-Kernel prüft genau die fehlende Übersetzung. Fall A bleibt offen. Die Fassung über 𝒳 ist eine kompakte neue Formulierung, die mit der bisherigen Fall-A-Kette abzugleichen wäre.
