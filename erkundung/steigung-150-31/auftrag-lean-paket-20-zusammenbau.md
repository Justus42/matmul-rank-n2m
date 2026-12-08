Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket 20, Zusammenbau der Steigung 63/13 bei 2 ≠ 0 und zwei Umbauten für 2 = 0

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle.

Neuer Zweig von `main`. Neuer Ordner `erkundung/steigung-150-31/lean/paket-20/`.

## Stand

**übernommen (Quelle)** — `erkundung/char2-allgemein/opus-kette-63-13.md` (Bestandstabelle, §1, §3.4, §4): Alle Zeilen des kurzen Zertifikats zu 63/13 außer RET-v stehen in Lean auf `main`, über jedem Körper. Bei 2 ≠ 0 ist δ_T = 0, und RET-v gilt trivial. Bei 2 = 0 fehlt die Rückkehrkette; sie ist nicht Teil dieses Auftrags. Zwei kleine Umbauten bereiten sie vor.

## Ziele

1. **Zertifikatssatz `weighted_Z63`** nach dem Muster von `weighted_N2` (`SlopePairSpace.lean`). Voraussetzungen: `Moves`, `Scaled`, eine Richtung l mit `GoodDirection` und `l 0 = 1`, dazu eine natürliche Zahl δ mit zwei Annahmen:
   - LPQ mit δ an der Stelle von δ_T, in der Lean-Fassung mit 3·dim EE;
   - RET-v: δ ≤ N + 4v + q_Y + 4R − 2·dim EE + 2ν, ohne Subtraktion in ℕ geschrieben.

   Schluss: 63·m ≤ 13·r. Benutze nur die Zeilen der Bestandstabelle. Statt der drei Zeilen zu ℓ₀ und d_Ω nimm `qY_le_ell` mit `ell_eq`. Die Gleichung für ℓ ist entbehrlich. Wähle die Form der LPQ-Annahme so, dass sie bei 2 ≠ 0 aus `quadratic_dimension_budget` und bei 2 = 0 aus `six_E_le` mit Ziel 4 folgt. Beschreibe die Wahl im Bericht.
2. **Endsatz bei 2 ≠ 0:** `slope_63_13_moving_ne_two` und `slope_63_13_algorithm_length_ne_two` nach dem Muster von `slope_1647_340_moving` und `slope_1647_340_algorithm_length`, mit δ = 0.
   - **Zusatz, nur wenn er ohne neue Zeilen schließt:** Mit δ = 0 geben dieselben Zeilen im LP mehr, nämlich x/m = 102/427, also 2070·m ≤ 427·r (`erkundung/char2-allgemein/bauplan-rueckkehrkette.md` §5). Dann zusätzlich `slope_2070_427_moving_ne_two` und der zugehörige Längensatz. Die Gewichte bestimmst du selbst.
3. **`exists_good_direction'`:** wie `exists_good_direction` (`SlopeQuadratic.lean`), zusätzlich mit t ≠ 0 für l = ![1, t].
4. **`triangle_witness'` bei 2 = 0:** wie `triangle_witness` (`SlopeSixteenCharTwoClose.lean`), aber mit dim 𝒟′ statt dim D_E. Dabei ist 𝒟′ = {f ∈ D_E : u₁(f₁) = u₂(f₂) = 0, u_B(j(f)) = 0} wie in §3.4 der Bestandsaufnahme.

**Abbruchregel:** Schließt Ziel 4 nicht in einem Block, liefere den Zwischenstand und beschreibe genau, wo es hängt. Die Ziele 1 bis 3 gehen vor.

## Probe

- Build in Actions ohne `sorry`.
- `#print axioms` für die Sätze aus den Zielen 1 bis 4, nur `propext`, `Classical.choice` und `Quot.sound`.
- Instanz des Endsatzes über `ZMod 3`.

## Lies

- `CLAUDE.md`, `versuche/`
- `erkundung/char2-allgemein/opus-kette-63-13.md`
- `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md`, nur §3.3 und §4, so weit nötig
- `erkundung/steigung-150-31/lean/paket-18/` und `paket-19/` (Bericht, Einbindung von `lean/`, Build)
- Die Kopfsätze der in der Bestandstabelle genannten Sätze unter `lean/YangBounds/`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 19 nicht ändern.
- Höchstens zwei Blöcke zu je 30 Minuten.
- Commit-Betreffe und Titel ohne Ziffern, Zahlwörter und Urteil. Kein Force-Push.

## Lieferung

- Lean-Dateien in `paket-20/`, auf Englisch.
- `bericht-20.md` auf Deutsch, mit den Marken **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Inhalt:
  - Sätze mit Datei und Zeile;
  - Form der LPQ-Annahme und die benutzten Zeilen mit Gewichten;
  - Build-Befehl und Ausgabe;
  - Axiome;
  - SHA-256.
- Pull Request an `main`. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
