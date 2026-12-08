Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket 23, quadratische Rückkehr und RET0 (Paket D der Rückkehrkette)

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle.

Neuer Zweig von `main`. Neuer Ordner `erkundung/steigung-150-31/lean/paket-23/`.

## Stand

**übernommen (Quelle)** — Paket 22 (`paket-22/bericht-22.md`) liefert H2 ohne Annahme (`H2_of_moves`). Dein eigener Plan für D steht dort im Abschnitt zur Einschätzung. Die Prosa ist RET = `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` §3.1 und §3.2.

## Ziele

Alles bei 2 = 0, über dem Rahmen der Pakete 20 bis 22.

0. **Abstimmung, zuerst.** Das Zertifikat `weighted_Z63` (Paket 20) benutzt `v M` (`SlopeDimensions.lean`) und `qY M` (`SlopeQuadratic.lean`). Zeige:
   - die Kosten der Bedingung aᵢf ∈ W in (17), also die Kodimension von E₀ ∩ W ∩ aᵢ⁻¹W in E₀ ∩ W, sind höchstens `v M`;
   - die Kosten der Bedingung u_B(j(F(f)))|_Y = 0 in (18) sind höchstens `qY M`.
1. **(15) bis (17)** als Rangsätze, additiv ohne Subtraktion in ℕ.
2. **(18):** F(f) ∈ 𝒟₀ für f ∈ Mᵢ⁰, w(F(f)) = cᵢ²f, cᵢ² injektiv auf H, also r_w ≥ dim Mᵢ⁰.
3. **(19) und RET0:** dim 𝒟₀ ≤ N₀ + 3α + v + q_Y, mit `v M` und `qY M` aus Ziel 0, in einer Form, die Paket E ohne Umbau übernimmt.

**Abbruchregel:** Schließt Ziel 0 nicht, weil die Größen der Prosa größer sein können als die Lean-Größen des Zertifikats, höre auf. Liefere dann eine genaue Beschreibung der Lücke und, wenn möglich, die Größe, mit der es schließt. Im Übrigen: Schließt Ziel 2 im zweiten Block nicht, liefere den Zwischenstand mit dem fehlenden Satz in Prosa.

## Probe

- Lokaler Bau ohne `sorry`, mit den nötigen Dateien aus den Paketen 20 bis 22.
- `#print axioms` für die Sätze der Ziele 0 bis 3, nur `propext`, `Classical.choice` und `Quot.sound`.

## Lies

- `CLAUDE.md`, `versuche/`
- RET §1.1, §3.1, §3.2, für Ziel 3 auch §3.3 bis (22)
- `erkundung/steigung-150-31/lean/paket-22/` (Bericht, Lean-Datei), `paket-21/` und `paket-20/`, so weit nötig
- Definitionen von `v`, `n`, `s` (`SlopeDimensions.lean`) und `qY` (`SlopeQuadratic.lean`) unter `lean/YangBounds/`, dazu weitere Kopfsätze, so weit nötig

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, die Übergaben.

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 22 nicht ändern. Private Hilfssätze nicht noch einmal kopieren; beschreibe im Bericht, welche öffentlich sein müssten.
- Höchstens zwei Blöcke zu je 30 Minuten.
- Commit-Betreffe und Titel ohne Ziffern, Zahlwörter und Urteil. Kein Force-Push.

## Lieferung

- Lean-Dateien in `paket-23/`, auf Englisch.
- `bericht-23.md` auf Deutsch, mit den Marken **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Inhalt:
  - Sätze mit Datei und Zeile;
  - Abweichungen von der Prosa;
  - die genaue Aussage von RET0 in Lean;
  - was Paket E dann noch braucht, um die RET-v-Annahme von `weighted_Z63_two` einzulösen;
  - Build-Befehl und Ausgabe, Axiome, SHA-256.
- Pull Request an `main`. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
