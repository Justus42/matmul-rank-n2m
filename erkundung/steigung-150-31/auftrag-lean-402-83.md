Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket 17, Steigung 402/83 über jedem Körper

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle. Neuer Zweig von `main`, Pull Request an `main`.

## Ziel

Der Hauptsatz `402 * m ≤ 83 * tensorRank K 3 2 m` für jeden Körper K, ohne Voraussetzung an die Charakteristik.

Die Prosa ist `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` §2.3 (Lemma R43). Die Gegenlesung `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` gibt einen kurzen Weg ohne LP (§5.2, (C8) und (C1)) und einen Bauplan (§6, „Minimaler Lean-Weg“). Folge diesem Bauplan. Die Dreieckszeugen und das LP liegen nicht auf dem kritischen Pfad.

## Schritte, in dieser Reihenfolge

1. **C_T und κ:** C_T als Bild von T × T unter dem c-Paar, injektiv über `c_comb_Kprime`. κ als Dimension des Quotienten (ψ(H) + C_T)/C_T, mit den Schranken κ ≤ B und κ ≤ B + dim EE − 2t.
2. **R43:** s ≤ t + 3κ + 4ν.
   - Die Bedingungen C1–C3 sind Kerne dreier Quotientenabbildungen.
   - C4 und C5 sind Kerne der Y-Fehler.
   - C6 und C7 sind Kerne nach linearer Umkehrung des c-Paars auf C_T.
   - Die beiden Liftrechnungen aus §1.2 der Gegenlesung laufen über `psi_liftH_eq` und `c_comb_Kprime`.
3. **Q19 ohne Halbierung:** B + R ≤ ε + σ ≤ 2g + 4d − ν, über `pair_rank_bound` und `nu_add_sigma_le` aus Paket 14, ohne `(2 : K) ≠ 0`.
4. **Elimination:** (C8) 3s ≤ 8g + 16d − 2ν − R, dann mit DIM1/DIM2 die gewichtete Form (C1) 18m + 35v + 15g + 160e + 65h* + 20ν + 10R ≤ 83x. Daraus 402m ≤ 83r im bewegten Rahmen. Ganzzahlige Rechnung, kein Simplex in Lean.
5. **Rangbrücke** wie in Paket 14 (`slope_150_31_algorithm_length`, `lower_bound_slope_150_31`), dann der Hauptsatz für `YangBounds.tensorRank`.
6. **Challenge und Solution** (`ChallengeSlope40283.lean`, `SolutionSlope40283.lean`) mit dem Definitionsblock aus `Challenge.lean`, Aussagen-Abgleich mit `cmp`, Probe über `ZMod 2` und `ZMod 3`.

Gelingt ein Schritt nicht, liefere die erreichten Sätze und beschreibe genau, wo es hängt. Trägt ein Prosa-Schritt nicht, ist das ein Befund und wird berichtet, nicht umgangen. R43 allein ist ein eigener Gewinn und wird als eigener Satz geliefert.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` §2.3
- `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` §0, §1, §4, §5.1, §5.2, §6
- `erkundung/steigung-150-31/lean/paket-14/` (Vorlage, `SlopeTwentyOne.lean`, `bericht-14.md`) und die dort importierten Dateien, soweit nötig

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 16 nicht ändern. Neue Dateien nur in `erkundung/steigung-150-31/lean/paket-17/`.
- Build wie Paket 14. `#print axioms` für jeden Hauptsatz (nur `propext`, `Classical.choice`, `Quot.sound`). Kopien unter `lean/` nach dem Abgleich löschen; `lean/` bleibt unverändert.
- Commit-Betreffe und Titel ohne Ziffern, Zahlwörter und Urteil. Kein Force-Push.
- Höchstens drei Blöcke zu je 30 Minuten. Nach jedem erreichten Schritt committen und pushen.

## Lieferung

- Lean-Dateien in `paket-17/` (Englisch).
- Bericht `paket-17/bericht-17.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Absätze mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“): Sätze mit Datei und Zeile, Build-Befehl und Ausgabe, Axiome, SHA-256.
- Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
