Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Abgleich von Lean-Paket 18 gegen deine Prosa (Steigung 1647/340)

Abgleich einer Lean-Fassung von Claude Code durch ein Modell einer anderen Familie. Ergebnis als neue Datei `chatgpt-abgleich-paket-18.md`; Justus legt sie ab. Kein Lean-Lauf nötig.

## Gegenstand

`erkundung/steigung-150-31/lean/paket-18/`: `SlopePairSpace.lean`, `ChallengeSlope1647340.lean`, `SolutionSlope1647340.lean`, `bericht-18.md`. Hauptsatz: 1647·m ≤ 340·R_K(⟨3,2,m⟩) für jeden Körper K. Die Prosa ist deine: `quadratisch/chatgpt-ecke-deltaA-vier.md` §5.

Claude Code meldet drei Stellen, an denen Lean anders gebaut ist als die Prosa:
- (N1) und die Zeile u + ν ≤ … stehen mit d statt d_Ω, weil d_Ω und ℓ₀ in Lean fehlen.
- Die Kappe (8) ist durch D_S ≤ u + d + q und u ≤ u_S + g ersetzt. Die Ersparnis ν ≤ ℓ₀ ist durch u + u_S + ν ≤ D_S ersetzt.
- V₃ in (18) ist durch einen Teilraum von W ersetzt, auf dem u_λ auf Y verschwindet.

## Kontrollpunkte

1. **Hauptaussage:**
   - Sagt `rank_three_two_slope_1647_340` in Challenge und Solution dasselbe, nur mit `[Field K]`, für jedes m?
   - Ist der Definitionsblock gleich dem von `lean/MatMulRank/Definitions.lean`?
2. **Die drei Abweichungen:**
   - Gilt jede der Ersatzungleichungen?
   - Sind sie zusammen mit den übrigen Zeilen stark genug für das Zertifikat (23)? Rechne das Zertifikat mit den Lean-Zeilen neu, exakt und rational. Skript mit Rohausgabe.
   - Was geht gegenüber der Prosa verloren?
3. **Definitionen:** Entsprechen die neu eingeführten Größen in `SlopePairSpace.lean` (𝒟_S, D_S, u, u_S, q, a″_S, die gemischten Fehler) deinen Prosa-Größen? Achte auf Definitionsbereiche (H, W, Ω, Y) und darauf, welche Richtung verwendet wird.
4. **Kette:** Ist die Folge der Satznamen bis zum Hauptsatz lückenlos? Werden Hilfsannahmen hergestellt statt vorausgesetzt? Nenne Datei und Zeile.
5. **Bericht:** Stimmen die Angaben in `bericht-18.md` zu Satzzeilen, Abweichungen und `cmp` mit den Dateien überein?

## Lies

- `erkundung/steigung-150-31/lean/paket-18/` (alles)
- `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md` §1, §5, Anhang A
- `erkundung/steigung-150-31/quadratisch/chatgpt-definitionen-402-83.md` (Definitionen der Kette von Paket 17)
- `lean/MatMulRank/Definitions.lean`
- Bei Bedarf die Satzköpfe der Pakete 14 bis 17, die `SlopePairSpace.lean` importiert

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: stimmt überein, stimmt mit Abweichung (welche, und ob sie stört) oder stimmt nicht.
- Zitiere Lean-Satzköpfe wörtlich, mit Datei und Zeile.
