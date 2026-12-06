Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Abgleich von Lean-Paket 17 gegen die Prosa (Steigung 402/83)

Abgleich einer Lean-Fassung von Claude Code durch ein Modell einer anderen Familie. Ergebnis als neue Datei `chatgpt-abgleich-paket-17.md`; Justus legt sie ab. Kein Lean-Lauf nötig; es geht um das Lesen der Aussagen.

## Lies

- **Lean, Zweig `claude/lean-paket17-steigung` (PR #559), falls noch nicht gemergt, sonst `main`:**
  - `erkundung/steigung-150-31/lean/paket-17/SlopeKappa.lean`
  - `erkundung/steigung-150-31/lean/paket-17/ChallengeSlope40283.lean`
  - `erkundung/steigung-150-31/lean/paket-17/SolutionSlope40283.lean`
  - `erkundung/steigung-150-31/lean/paket-17/bericht-17.md`
- **Definitionen:** `lean/MatMulRank/Challenge.lean` bzw. die Datei, die `bericht-17.md` für den gemeinsamen Definitionsblock nennt.
- **Prosa:**
  - `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` §2.3 (R43)
  - `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` §0, §1, §4, §5.2, §6 (deine eigene Gegenlesung mit Bauplan)
- **Bei Bedarf** die Aussagen der benutzten Sätze aus Paket 14, nur die Satzköpfe: `erkundung/steigung-150-31/lean/paket-14/SlopeTwentyOne.lean`, `bericht-14.md`.

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Kontrollpunkte

1. **Hauptaussage:**
   - Sagt `rank_three_two_slope_402_83` in `ChallengeSlope40283.lean` wirklich 402·m ≤ 83·R_K(⟨3,2,m⟩) für jeden Körper K und jedes m?
   - Ist `tensorRank` dort der übliche Tensorrang (Minimum der Längen bilinearer Verfahren), ohne versteckte Einschränkung?
   - Ist die Solution-Aussage dieselbe?
2. **Keine versteckten Voraussetzungen:**
   - Gehen in `lower_bound_slope_402_83` und `slope_402_83_algorithm_length` Annahmen ein, die die Prosa nicht macht, etwa an die Charakteristik, an m, an einen Rahmen oder an eine Faser-Eigenschaft?
   - Werden Hilfsannahmen im bewegten Rahmen über die Rangbrücke wirklich für jedes Verfahren hergestellt?
3. **Definitionen:** Entsprechen C_T, κ (`finrank_CT`, `kappa_le_bE`, `kappa_add_two_T_le`) und die Größen s, t, ν, B, R, d, g, e, h*, x der Prosa? Achte besonders auf κ als Quotientendimension und auf die gute Richtung.
4. **Satz für Satz:** Sind `s_le_R43`, `bE_add_rE_le_nu`, `three_s_le`, `weighted_C1` und `slope_402_83_moving` die Lean-Fassungen von R43, Q19, (C8), (C1) und 402m ≤ 83r? Sind sie gleich stark oder schwächer formuliert, und reicht das für die Kette?
5. **Bericht:** Stimmen die Angaben in `bericht-17.md` zu Satzzeilen und Abgleich mit den Dateien überein, soweit sie lesbar sind?

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: stimmt überein, stimmt mit Abweichung (welche, und ob sie stört) oder stimmt nicht.
- Zitiere Lean-Satzköpfe wörtlich, mit Datei und Zeile.
