Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu Lean-Paket 19 (PR #620, Bündel Yang + 1 ab m = 12 und Steigung 1647/340)

**übernommen (Quelle)** — Claude Code (Opus, ein Block von etwa einer Viertelstunde, Auftrag `auftrag-lean-paket-19-buendel.md`, Zweig `ccr-554fb14a-gdmvnh`, Commit `47d45c9`) meldet für `erkundung/steigung-150-31/lean/paket-19/`:
- **Bündelsatz** `MatMulRank.yang_plus_one_from_twelve` (`YangPlusOneBundle.lean`): 24m + 7 ≤ 5·R_K(⟨3,2,m⟩) für jeden Körper und jedes m ≥ 12, per Fallunterscheidung nach m mod 5 aus den Paketen 12, 14, 15, 16 und B-036/B-037.
- **Aussagen-Datei** `ChallengeBundle.lean` mit `rank_three_two_yang_plus_one` und `rank_three_two_slope_1647_340`, dazu `SolutionBundle.lean` und `comparatorBundle.json` mit beiden Namen.
- **Prüfungen:** Build ohne `sorry`, Axiome nur `propext`, `Classical.choice`, `Quot.sound`, Probe über ZMod 2 und ZMod 3 fehlerfrei, `cmp` der `#check`-Ausgaben gegen eine zweite getippte Fassung ohne Unterschied.
- **Import-Abschluss:** 114 Module, mit Lean erzeugt und aus den `import`-Zeilen gegengerechnet; unter `erkundung/` genau die 26 Dateien aus §3 von `erkundung/stufe14-vorbereitung.md`.
- **Offen gemeldet:** `comparator` nicht ausgeführt; Gleichheit der 17 Kettendateien mit `stufe13` nicht geprüft; keine Abhängigkeitsliste auf Ebene der Konstanten.

**hergeleitet (Prosa)** — Vom Chat nachgesehen, ohne eigenen Lean-Lauf:
- **Umfang:** PR #620 fügt nur die fünf Dateien unter `paket-19/` hinzu. Erste Zeile des Berichts wie vorgeschrieben; „bewiesen“ und „gelöst“ kommen nicht vor.
- **Prüfsummen:** SHA-256 der drei Lean-Dateien beginnen mit `3ea96a30ed3b8c58` (Bündel), `56465c5d7a8b077a` (Challenge), `42d286d3f295baf8` (Solution), wie im Bericht.
- **Verbotene Wörter:** In Bündel- und Lösungsdatei kein `sorry`, `admit`, `native_decide`, `axiom`, `opaque` oder `decide` außerhalb von Kommentaren. Die Challenge hat genau die zwei gewollten `sorry`.
- **Definitionsblock:** Der Block zwischen `BEGIN` und `END SHARED DEFINITIONS` in `ChallengeBundle.lean` ist bytegleich mit dem in `lean/MatMulRank/Challenge.lean`, `Challenge328.lean` und `ChallengeFamily3.lean` (gleicher SHA-256).
- **Aussagen:** Challenge und Solution nennen wörtlich `24 * m + 7 ≤ 5 * tensorRank K 3 2 m` mit `(hm : 12 ≤ m)` und `1647 * m ≤ 340 * tensorRank K 3 2 m` ohne weitere Voraussetzung, beide mit nur `[Field K]`. Das ist die Zielaussage aus §1 der Vorarbeit.
- **Satzköpfe der Bausteine** (aus den Quellen gelesen):
  - `lower_bound_yang_plus_one_four_mod_five` verlangt `14 ≤ m` und `m % 5 = 4` (Paket 12, Zeile 92).
  - `lower_bound_yang_plus_one_seventeen_all` verlangt `17 ≤ m` und `m % 5 = 0 ∨ m % 5 = 1` (Paket 14, Zeile 902).
  - `lower_bound_yang_plus_one_fifteen` und `lower_bound_yang_plus_one_sixteen_any` sind die Einzelfälle m = 15 und m = 16 (Paket 15, Zeile 1419; Paket 16, Zeile 1135).
  - `lower_bound_family` verlangt `1 ≤ k`, `lower_bound_family3` verlangt `2 ≤ k` (`lean/MatMulRank/SolutionFamily*.lean`, Zeile 33).
  - `lower_bound_slope_1647_340` ohne Voraussetzung (Paket 18, Zeile 700).
- **Fallunterscheidung von Hand:** Aus m ≥ 12 folgt in jedem Zweig die verlangte Voraussetzung. Bei m ≡ 0 und m ≠ 15 ist m ≥ 20; bei m ≡ 1 und m ≠ 16 ist m ≥ 21; bei m ≡ 4 ist m ≥ 14; bei m = 5k + 2 und m = 5k + 3 ist k ≥ 2. Umrechnung: 5·(24k + 11) = 24m + 7 für m = 5k + 2, und 5·(24k + 16) = 24m + 8 für m = 5k + 3. B-037 ist dort also um eins stärker als Yang + 1.
- **Offener Punkt des Berichts nachgeholt:** Die 17 Kettendateien sind blobgleich mit Dateien unter `lean/YangBounds/` auf `stufe13` (Stand `ed265de` bzw. Kopf von `stufe13` beim Abruf). Darunter ist `paket-f/SlopeDimensionsIntegrated.lean` gleich `lean/YangBounds/SlopeDimensions.lean`. Die neun neuen Dateien haben dort keine Entsprechung, wie §3 der Vorarbeit erwartet.

**hergeleitet (Prosa)** — Einordnung: Das Bündel ist Klebstoff. Seine Fallunterscheidung ist kurz und von `omega` getragen; inhaltlich hängt es ganz an den neun neuen Dateien und an der Kette. Für Stufe 14 ist damit Punkt 2 der Reihenfolge in §4 der Vorarbeit erfüllt, sobald PR #620 auf `main` liegt.

**offen** — Kein eigener Build, kein eigener `cmp`, `comparator` nicht ausgeführt. Die Aussagen sind nicht durch ein Nicht-Claude-Modell gelesen; Auftrag dazu `erkundung/steigung-150-31/auftrag-chatgpt-abgleich-paket-19.md`. Voraussetzung 1 der Vorarbeit (Stufe 13 beendet, B-039 geprüft, `stufe13` auf `main`) steht noch aus. Ein Status entsteht erst durch eine Prüfung nach Abschnitt 5.
