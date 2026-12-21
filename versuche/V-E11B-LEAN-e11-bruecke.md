# V-E11B-LEAN – E₁₁ über F₂ in Lean: Brücke zum Hauptbaum und Kubikbudget, Abbruch vor Teil (c)

- **Ziel (offen):** `Slope.Binary.NoProfile11 (ZMod 2) Slope.Binary.profileE11` in Lean, außerhalb der Stufen. Zweiter Abschnitt: die Räume aus `paket-e11` als Rahmenräume des Hauptbaums, dann Astras Kubikbudget (§2 von `erkundung/a10-a12/codex-astra-e11-c12-f2.md`). Auftrag `erkundung/char2-allgemein/auftrag-opus-lean-e11-bruecke.md`, Bericht `erkundung/char2-allgemein/opus-lean-e11-bruecke.md`.
- **Erreicht (hergeleitet, in Lean, ohne `sorry`):** Paket `erkundung/char2-allgemein/lean/paket-e11-bruecke/`.
  - Bei a₀ = 1 sind `subP1`, `f0N`, `V0`, `HP2` und `J30` des Hauptbaums die Räume `mulP1`, `Hsp` und `Tsp` des Pakets. Bei g = 0 kommt K′ = S, K″ = C dazu.
  - Für das Profil E₁₁ (m = 11, r = 54) gelten dim J = 11, dim S = 21, dim C = 34, dim H = 4, dim T = 12, V₀ = 0 und K35a (`e11_data`).
  - Vom Kubikbudget stehen (a), (b), (d) und (e) (`e11_cubic`), dazu der Fall k = 11 mit Astras §4, erstem Absatz (`e11_frame_k11`).
- **Woran es hängt:** Zweierlei fehlt. Erstens Teil (c), dim HP₃ ≥ L − u + 12: die Inklusion λ⁻¹Z₄ ⊆ HP₃ über die binären Außenkoordinaten und die zwölf Dimensionen über der Einschränkung auf Y. In Lean steht davon nur die Normalenidentität `binary_normal`. Zweitens u ≤ 2. Beide gehen in `e11_cubic` als Voraussetzungen ein. Grund des Abbruchs: Aufwand, kein mathematisches Hindernis gefunden.
- **Was hilft (hergeleitet):**
  - Die Rahmendimensionen brauchen keinen neuen Beweis. Sie folgen aus dem Profil-Tupel mit `decomp_finrank_Kprime`, `syzygy_dimension` und `finrank_Jspace`. K35a ist `degree_one_independent` des Hauptbaums.
  - Teil (d) braucht keinen Erzeugungssatz. Gleichheit in der Koszul-Schranke (bei E₁₁: 34 + 33 = 63 + 4) gibt durch Dimensionsvergleich, dass die quadratischen Relationen genau koszul(T³) sind. Die Projektion auf das Komplement geht als Reduktion modulo HP₁.
- **Technisches:**
  - Ein Paket kann über seine Bauliste unveränderte Dateien anderer Pakete mitbauen.
  - Bei `M : BilinearAlgorithm _ 3 2 11 54` ist `rw` mit Gleichungen `… = 11` gefährlich, weil das Motiv nicht mehr typkorrekt ist; `omega` statt `rw` nehmen.
  - `HP a H 2` und `mulP1 a (mulP1 a H)` sind für `omega` verschiedene Atome. Abhilfe: `rfl`-Gleichungen der Dimensionen mitgeben.
- **Runde und Datum:** Auftragsnummer `opus-lean-e11-bruecke`, 21.12.2026.
