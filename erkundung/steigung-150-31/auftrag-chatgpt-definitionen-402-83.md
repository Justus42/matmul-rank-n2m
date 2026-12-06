Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Definitionsabgleich der Kette zu 402/83

Fortsetzung deines Abgleichs von Paket 17 (`quadratisch/chatgpt-abgleich-paket-17.md`). Dort blieb offen, ob die importierten Definitionen der Größen, mit denen Paket 17 rechnet, die Größen der Prosa sind. Diese Lücke wird hier geschlossen. Ergebnis als neue Datei `chatgpt-definitionen-402-83.md`; Justus legt sie ab. Kein Lean-Lauf nötig.

## Lies

**Ausgangspunkt:**
- `erkundung/steigung-150-31/lean/paket-17/SlopeKappa.lean`
- Die Kopierliste der Abhängigkeiten in `erkundung/steigung-150-31/lean/paket-14/bericht-14.md` (Abschnitt Build, Zeilen „Quelle → Ziel“). Sie sagt, welche Datei hinter welchem `YangBounds.…`-Modul steht.

**Lean-Dateien mit den Definitionen** (Pfad auf `main`):
- `erkundung/steigung-bauplan/paket-b/SlopeFrame.lean`: `Moves`, `exists_moving_frame`
- `erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean` (wird als `SlopeDimensions` gebaut): s, v, g, d, e, `hStar`, x, `slope_dimension_identities`, `koszul_defects_nonneg`
- `erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean`
- `erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean`: `directionalU`
- `erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean`: `GoodDirection`, `nu`, `bE`, `rE`, `exists_good_direction`
- `erkundung/steigung-150-31/lean/paket-14/SlopeRestProfiles.lean`: `Tsp`, `HE`, `EE`
- `erkundung/steigung-150-31/lean/paket-14/SlopeTwentyOne.lean`: `psi`, `tPair`, `cVec`, `Kprime`
- `lean/MatMulRank/Solution.lean`: `tensorRank_eq_yangBounds`
- `lean/YangBounds/Basic.lean`: `tensorRank_attained`
- Zu jeder dieser Dateien der zugehörige `bericht*.md` im selben Ordner, falls vorhanden.

Steht eine gesuchte Definition nicht in diesen Dateien, darfst du den `import`-Zeilen dieser Dateien folgen, aber nur bis zu der Datei, die sie definiert. Nenne jede so geöffnete Datei.

**Prosa:**
- `erkundung/steigung-bauplan/bauplan.md` §3 bis §5
- `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` §0 und §1 (Notation)
- `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` §0 bis §2

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Kontrollpunkte

1. **Rahmen:**
   - Was verlangen `Moves alg M` und `Scaled M`?
   - Stellt `exists_moving_frame` sie für jedes skalierte Verfahren her, ohne Annahme an Charakteristik oder Profil?
2. **Räume:** Sind `H`, `V0`, `HE`, `Tsp`, `EE`, `Kprime`, ψ und die Paarabbildung die Räume und Abbildungen H, W = V₀, E = ker ψ, T = E ∩ W, EE, K′, ψ, (x, y) ↦ c₁x + c₂y der Prosa?
3. **Defekte:**
   - Sind s, v, g, d, e, h* und x die Größen der Prosa?
   - Sind DIM1 (x = v + g + 2d + 2e + h*) und DIM2 (5s = 3m − 8x + 10g + 15d + 15e + 5h*) in `slope_dimension_identities` genau so ausgesagt?
   - Folgt die Nichtnegativität in `koszul_defects_nonneg` ohne Zusatzannahme?
4. **Richtungsgrößen:**
   - Sind `GoodDirection`, ν (`nu`), R (`rE`), B (`bE`) und `directionalU` die Größen der Prosa?
   - Achte auf die Definitionsbereiche: H gegen H_λ, Ω gegen Y.
   - Wählt `exists_good_direction` über einem unendlichen Körper eine Richtung mit allen benutzten Eigenschaften?
5. **Rangbrücke:**
   - Ist `tensorRank_eq_yangBounds` eine Gleichheit der öffentlichen mit der internen Rangdefinition?
   - Liefert `tensorRank_attained` ein Verfahren der Länge R?

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: stimmt überein, stimmt mit Abweichung (welche, und ob sie stört) oder stimmt nicht.
- Zitiere Definitionen und Satzköpfe wörtlich, mit Datei und Zeile. Nenne die Blob-SHAs der gelesenen Dateien.
