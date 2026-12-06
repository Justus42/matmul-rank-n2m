Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: Abgleich der Lean-Aussagen von Paket 16 (Yang + 1 für m = 16 über jedem Körper)

Modell: **Gemini 4 Neon, Reasoning hoch.** Abgleich einer Lean-Fassung von Claude Code durch eine andere Modellfamilie. Ergebnisdatei `erkundung/steigung-150-31/lean/paket-16/antigravity-abgleich-paket-16.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil. Ein Lean-Lauf ist nicht nötig. Wenn du bauen kannst, ist er willkommen; dann mit Befehl und Rohausgabe.

## Gegenstand

`erkundung/steigung-150-31/lean/paket-16/`. Hauptsatz `lower_bound_yang_plus_one_sixteen_any` in `SlopeSixteenCharTwoWzeroR1.lean`, dazu `ChallengeYangPlusOneSixteenAny.lean` und `SolutionYangPlusOneSixteenAny.lean`. Er sagt 24·16 + 7 ≤ 5·R_K(⟨3,2,16⟩) für jeden Körper K.

## Kontrollpunkte

1. **Hauptaussage:**
   - Sagt `rank_three_two_yang_plus_one_sixteen_any` in Challenge und Solution wörtlich dasselbe?
   - Steht dort nur `[Field K]`, ohne Annahme an die Charakteristik?
   - Ist der Definitionsblock der Challenge gleich dem von `lean/MatMulRank/Definitions.lean`?
2. **Zusammenbau ohne Lücke:** Verfolge den Beweis des Hauptsatzes bis zur Fallunterscheidung.
   - Deckt die Fallunterscheidung jeden Fall ab? Gemeint sind die Charakteristik (2 ≠ 0 und 2 = 0), die Werte von B und im Fall B = 3 die Zweige w und R.
   - Werden Hilfsannahmen wie `FiberProp`, `Scaled`, `Moves` oder eine gute Richtung für jedes Verfahren hergestellt, statt vorausgesetzt?
   - Nenne die Kette der Satznamen mit Datei und Zeile.
3. **Fall 2 ≠ 0:** Ist `lower_bound_yang_plus_one_sixteen` die Aussage, die der neue Satz verwendet, ohne zusätzliche Annahme?
4. **Fall 2 = 0, Zweig B = 3:** Entsprechen `c16_B3_char_two_w_zero`, `c16_B3_char_two_R0_false`, `c16_w0_R1_false`, `c16_Yline_false` und `c16_B3_char_two_false` den Prosa-Schritten? Die Prosa steht in `chatgpt-c16-char2-abschluss.md` und `chatgpt-c16-w0-r1.md`.
   - Sind die Satzköpfe gleich stark wie die Prosa oder stärker?
   - Fehlt eine Voraussetzung, die die Prosa macht, oder kommt eine hinzu, die die Prosa nicht macht?
5. **Bericht:** Stimmen die Angaben im letzten Abschnitt von `bericht-16.md` zu Satzzeilen, Abweichungen von der Prosa und `cmp` mit den Dateien überein?

## Lies

- `CLAUDE.md`
- `erkundung/steigung-150-31/lean/paket-16/` (Lean-Dateien und `bericht-16.md`; im Bericht vor allem die letzten drei Abschnitte)
- `lean/MatMulRank/Definitions.lean`, `lean/MatMulRank/Solution.lean` (nur `tensorRank_eq_yangBounds`)
- `erkundung/char2-allgemein/chatgpt-c16-w0-r1.md`, `erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md` §0 bis §3
- Bei Bedarf `erkundung/char2-allgemein/chatgpt-c16.md` (Fall 2 ≠ 0) und die Lean-Dateien der Pakete 14 und 15, nur Satzköpfe

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: stimmt überein, stimmt mit Abweichung (welche, und ob sie stört) oder stimmt nicht.
- Zitiere Lean-Satzköpfe wörtlich, mit Datei und Zeile.
