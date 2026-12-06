Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu Lean-Paket 17 (PR #559, Steigung 402/83)

**übernommen (Quelle)** — Claude Code (Opus 5.5, ein Block von 15:22 bis etwa 15:40 UTC, Auftrag `auftrag-lean-402-83.md`, Zweig `claude/lean-paket17-steigung`) meldet für `erkundung/steigung-150-31/lean/paket-17/`:
- **Sätze in `SlopeKappa.lean`, alle sechs Schritte erreicht:**
  - `finrank_CT`, `kappa_le_bE`, `kappa_add_two_T_le` (C_T und κ);
  - `s_le_R43` (R43 als eigener Satz);
  - `bE_add_rE_le_nu` (Q19 ohne Halbierung);
  - `three_s_le`, `weighted_C1`, `slope_402_83_moving` ((C8), (C1), 402m ≤ 83r im bewegten Rahmen);
  - `lower_bound_slope_402_83` (Hauptsatz).
- **Challenge und Solution:** `ChallengeSlope40283.lean`, `SolutionSlope40283.lean`. Die `#check`-Ausgaben sind nach `cmp` gleich. Der Definitionsblock ist bytegleich mit `Challenge.lean`, `Definitions.lean` und Paket 14.
- **Prüfungen:** Build mit Exitcode 0, Axiome nur `propext`, `Classical.choice`, `Quot.sound`, Probe über ZMod 2 und ZMod 3 fehlerfrei. Die Kopien unter `lean/` sind gelöscht.
- Kein Prosaschritt hat sich als falsch erwiesen.
- **Regelabweichung:** Die Betreffe der beiden ersten Commits enthalten ein Zahlwort und Ziffern. Das ist im Bericht vermerkt.

**hergeleitet (Prosa)** — Vom Chat nachgesehen, ohne eigenen Lean-Lauf:
- PR #559 fügt nur die vier Dateien unter `paket-17/` hinzu.
- `SlopeKappa.lean` hat 396 Zeilen; SHA-256 beginnt mit `271e43771eef44f8`.
- Es gibt keine `sorry`, `admit`, `native_decide`, `axiom` oder `opaque` außerhalb von `#print axioms` in `SlopeKappa.lean` und `SolutionSlope40283.lean`; in `SlopeKappa.lean` stehen 10 `#print axioms`-Zeilen.
- Der Hauptsatz `lower_bound_slope_402_83` lautet `402 * m ≤ 83 * YangBounds.tensorRank K 3 2 m` und verlangt nur `[Field K]`, keine Voraussetzung an die Charakteristik.
- Die Challenge-Aussage `rank_three_two_slope_402_83` ist dieselbe Ungleichung.
- `bericht-17.md` enthält weder „bewiesen“ noch „gelöst“.

**offen** — Kein eigener Build und kein eigener `cmp`. Die Lean-Aussagen sind nicht durch ein Nicht-Claude-Modell gegen die Prosa gelesen (Autor der Lean-Fassung und Begleitchat sind Claude). Die Prosa dazu ist zweifach gelesen (Claude Code als Autor, ChatGPT als Gegenleser). Ein Status entsteht erst durch eine Prüfung nach Abschnitt 5, etwa in einer Stufe 13.
