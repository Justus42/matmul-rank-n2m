Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Machbarkeit des erweiterten Plus-eins-Pakets in Lean

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15).

## Hintergrund

Der Entwurf `erkundung/stufe17-protokollentwurf.md` plant einen Lean-Eintrag in vier Teilen. Der Kern sind Yang + 1 und Stapleton + 1, dazu Schärfe bei p = 2. Den Ausbau soll Justus möglichst ganz bekommen. Gesucht ist eine nüchterne Schätzung, was davon in den nächsten ein bis drei Wochen in Lean realistisch ist. Diese Analyse schreibt **keinen** Lean-Beweis.

## Fragen

Je Satz: Aufwand in Zeilen und Läufen, vorhandene Bausteine, fehlende Bibliotheksteile, größtes Risiko. Die Sätze:

1. **Kern.**
   - **Stapleton + 1, E5 und E6:** `erkundung/format-npm/lean/paket-stapleton/bericht.md` §E4.6. Bestätige oder korrigiere die Schätzung kurz.
   - **Schärfe:** ⟨4,2,4⟩ = 26 und ⟨4,2,5⟩ = 32 (`erkundung/n2n/lean/paket-425-obergrenze/`). Passen die Definitionen zusammen (`tensorRank` gegen `YangBounds.tensorRank`)? Der Satz `rank_four_two_five_eq_32` schlägt die Brücke.
2. **Stapleton + 2.** Quellen: S2 `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md`, (KD) und (K-DG) in `erkundung/format-npm/antigravity-stapleton-potential.md` §2.1. Die Lesung `opus-gegenlesung-stapleton-kdg.md` darfst du lesen.
   - **(DG) und (KD):** Lean-Aufwand auf dem Paket `paket-stapleton`.
   - **(K-DG):** Dafür braucht es den linearen Kneser-Satz (Mirandola–Zémor, arXiv:1501.06419, Thm 3.3). Ist er oder ein Baustein davon in Mathlib? Was kostet die Formalisierung der benötigten Fassung, etwa nur der Teil mit der Stabilisatorzerlegung?
   - **R(⟨4,4,5⟩) ≥ 44:** Welcher kürzeste Weg trägt genau diesen Fall? Geht er ohne Kneser, etwa über (KD) bei Δ = 0 oder über eine elementare Fassung bei Δ = 1?
3. **⟨4,2,m⟩ ≥ 6m + 3 ab m = 8.** Prosa: `erkundung/n2n/chatgpt-familie-4m-einheitlich.md` (m ≥ 11), die Pakete und Reste zu m = 8, 9 und die Kette ⟨4,2,10⟩ ≥ 63. Das Gerüst `erkundung/n2n/opus-beweisfassung-4m-geruest.md` hat Lesebedarf L1–L16. Was davon setzt auf `paket-n4` auf, was ist neu? Grobe Schätzung genügt.
4. **⟨5,2,5⟩ ≥ 39.** Prosa: `erkundung/n2n/antigravity-rest-525.md` mit der Lesung `opus-gegenlesung-525-rest.md` und die Ausschlusskette davor. Wo ist Lean realistisch, wo nicht? Zustand 71 braucht die Klassifikation der Flächen minimalen Grades in ℙ⁴. Siehst du einen elementaren Ersatz, etwa über die acht konstanten Punkte und lineare Algebra statt Flächengeometrie? Skizze genügt.

## Ergebnis

Eine Tabelle: Satz, Lean-Aufwand (Zeilen, Läufe), fehlende Mathlib-Teile, Risiko (niedrig/mittel/hoch), empfohlene Reihenfolge. Dazu dein Vorschlag, welche Teile realistisch in einen gemeinsamen Eintrag passen und welche besser in einen zweiten.

## Regeln

- Keine Fremdmodelle, keine Subagenten.
- Kleine Lean-Proben zur Prüfung von Mathlib sind erlaubt, Rechenblöcke höchstens 30 Minuten.
- Keine Änderung unter `lean/` oder an Lean-Paketen.

## Form

Bericht `erkundung/opus-machbarkeit-plus-eins-paket.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
