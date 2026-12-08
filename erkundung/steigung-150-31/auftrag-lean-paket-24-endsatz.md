Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket 24, Fehlerkappe und Endsatz 63/13 über jedem Körper (Paket E der Rückkehrkette)

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle.

Neuer Zweig von `main`. Neuer Ordner `erkundung/steigung-150-31/lean/paket-24/`.

## Stand

**übernommen (Quelle)** — Paket 23 (`paket-23/bericht-23.md`) liefert `ret0_v`: dim 𝒟₀ ≤ dim E₀ + 4·`v M` + `qY M` bei 2 = 0. Paket 20 liefert `weighted_Z63_two` mit der Annahme RET-v für δ = dim 𝒟′, dazu den Endsatz bei 2 ≠ 0 und `exists_good_direction'` (l = ![1, t], t ≠ 0). Prosa: RET = `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` §3.3, mit der Fassung für 𝒟′ aus `erkundung/char2-allgemein/opus-kette-63-13.md` §3.4.

## Ziele

1. **(20) für 𝒟′:** dim 𝒟′ ≤ dim 𝒟₀ + 3a_* − r₁ − r₂, mit a_* = dim A₁₂ und r_i = Rang von u_i auf E.
2. **Zählung:** dim E₀ = N − a_* und N = n − B, in der Form, die `weighted_Z63` benutzt.
3. **(21):** a_* ≤ R + r₁ + r₂ − dim EE, mit R = `rE M l` für eine gute Richtung l = ![1, t], t ≠ 0. Dazu r_i ≤ R aus `GoodDirection`.
4. **RET-v:** Aus 1 bis 3 und `ret0_v` folgt die RET-v-Annahme von `weighted_Z63` für δ = dim 𝒟′. Nach der Rechnung in `pruefung-paket-23.md` geht das ohne den Summanden 2ν.
5. **Endsätze über jedem Körper:** `slope_63_13_moving`, `slope_63_13_algorithm_length` und `lower_bound_slope_63_13`. Fallunterscheidung 2 = 0 oder 2 ≠ 0 nur im Beweis, nicht in der Aussage.

**Abbruchregel:** Schließt Ziel 1 oder 3 nicht, liefere den Zwischenstand mit dem fehlenden Satz in Prosa und höre auf. Weiche nicht auf eine schwächere Steigung aus.

## Probe

- Lokaler Bau ohne `sorry`, mit den nötigen Dateien aus den Paketen 20 bis 23.
- `#print axioms` für alle neuen Sätze, nur `propext`, `Classical.choice` und `Quot.sound`.
- Instanzen des Endsatzes über `ZMod 2` und über `ZMod 3`.

## Lies

- `CLAUDE.md`, `versuche/`
- RET §3.3; `erkundung/char2-allgemein/opus-kette-63-13.md` §3.4 und §4
- Berichte und Lean-Dateien der Pakete 20 bis 23, so weit nötig
- `GoodDirection` und `rank_EE_le` (`SlopeQuadratic.lean`), dazu weitere Kopfsätze unter `lean/YangBounds/`, so weit nötig

Nicht öffnen: Dateien `pruefung-*.md` außer `steigung-150-31/lean/pruefung-paket-23.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, die Übergaben.

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 23 nicht ändern. Private Hilfssätze nicht noch einmal kopieren; beschreibe im Bericht, welche öffentlich sein müssten.
- Höchstens zwei Blöcke zu je 30 Minuten.
- Commit-Betreffe und Titel ohne Ziffern, Zahlwörter und Urteil, auch keine Bezeichner mit Ziffern. Kein Force-Push.

## Lieferung

- Lean-Dateien in `paket-24/`, auf Englisch.
- `bericht-24.md` auf Deutsch, mit den Marken **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Inhalt:
  - Sätze mit Datei und Zeile;
  - die genaue Aussage der Endsätze;
  - die Liste aller Dateien der Pakete 20 bis 24, die für den Bau nach `lean/YangBounds/` kopiert werden müssen, in Bau-Reihenfolge, als Vorlage für die Portierung;
  - Build-Befehl und Ausgabe, Axiome, SHA-256.
- Pull Request an `main`. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
