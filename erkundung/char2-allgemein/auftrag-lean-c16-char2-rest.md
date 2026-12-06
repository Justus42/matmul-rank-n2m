Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Rest von Paket 16 in Charakteristik 2

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle.

Arbeite auf dem Zweig `claude/auftrag-lean-c16-22b6od` (PR #531) weiter, falls PR #531 noch offen ist. Sonst lege einen neuen Zweig von `main` an.

## Stand

In `paket-16/SlopeSixteenCharTwo.lean` gilt für Charakteristik 2:
- **`c16_B3_branch_any`:** die Zweigliste bei B = 3, in jeder Charakteristik.
- **`c16_B3_square_plane`:** E ∩ h₀P₂ = Quadrat-Ebene, für ν = 0.
- **`c16_R0_nu0_false`:** Der Zweig w = 1, B = 3, R = 0, ν = 0 fällt.
- **`c16_B3_branch_two`:** Bei w = 1 bleiben die Zweige (ν, R) = (1, 0) und (0, 1).

Offen sind w = 0, ν = 1 bei R = 0 und R = 1 (Bericht, Abschnitt „Wo es hängt“).

## Ziele, in dieser Reihenfolge

1. **Halbstetigkeit der Ränge.** Die Rang- und Dimensionsgrößen der guten Richtung (ν, R, B + R, ε, σ) nehmen ihren generischen Wert für alle Richtungen außerhalb einer endlichen Ausnahmemenge an. Über einem unendlichen Körper gibt es also beliebig viele, insbesondere zwei unabhängige gute Richtungen mit denselben Werten. Formuliere das als allgemeines Lemma über Matrizen, deren Einträge linear von der Richtung abhängen (Minoren als Polynome). Es wird für §5 gebraucht und vereinfacht vielleicht den Rest.
2. **w = 0 bei B = 3**, nach `chatgpt-restprofile-15-16.md`:
   - §2.1: Kernabrechnung mit dem δ_T-Budget;
   - §2.3: Diagonalschranke in Charakteristik 2;
   - §4.2: w = 0 und B = 3;
   - §4.3: Normalformlemma in Charakteristik 2.
   Prüfe vorher, ob das schon in Paket 15 oder 16 steht (`bericht-15.md`, `bericht-16.md`).
3. **ν = 1 bei w = 1, B = 3, R = 0**, nach `chatgpt-c16.md` §4.2 und §4.3. Die Gleichung (24) ist dort aus der Vorarbeit übernommen. Leite sie für ν = 1 her, entweder mit dem δ_T-Budget aus Ziel 2 oder auf einem eigenen Weg. Benenne genau, welcher Schritt fehlt, wenn es nicht gelingt.
4. **R = 1 bei w = 1, B = 3**, nach `chatgpt-c16.md` §5.1 bis §5.4, mit dem Lemma aus Ziel 1.
5. **Hauptsatz über jedem Körper:** 24·16 + 7 ≤ 5·R_K(⟨3,2,16⟩) ohne Voraussetzung an die Charakteristik, zusammengesetzt aus dem Fall 2 ≠ 0 (`lower_bound_yang_plus_one_sixteen`) und dem neuen Fall 2 = 0. Neue Challenge- und Solution-Dateien ohne `(2 : K) ≠ 0`, Aussagen-Abgleich mit `cmp`, Probe über `ZMod 2`.

Gelingt ein Ziel nicht, liefere die erreichten Sätze und beschreibe genau, wo es hängt. Trägt ein Prosa-Schritt nicht, ist das ein Befund und wird berichtet, nicht umgangen. Jeder ausgeschlossene Zweig ist ein eigener Satz.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-150-31/lean/paket-16/bericht-16.md`, `SlopeSixteen.lean`, `SlopeSixteenCharTwo.lean`; `paket-15/` als Vorlage
- `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md` §0, §2, §3.1, §4.1 bis §4.5
- `erkundung/char2-allgemein/chatgpt-c16.md` §0, §1, §4, §5
- `erkundung/char2-allgemein/pruefung-paket-16-char2.md`

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 15 nicht ändern. In `paket-16/` vorhandene Sätze nicht abschwächen; neue Sätze in `SlopeSixteenCharTwo.lean` oder einer weiteren neuen Datei.
- Build wie Paket 15. `#print axioms` für jeden neuen Hauptsatz (nur `propext`, `Classical.choice`, `Quot.sound`).
- Commit-Betreffe und Titel ohne Ziffern, Zahlwörter und Urteil. Kein Force-Push.
- Höchstens drei Blöcke zu je 30 Minuten. Nach jedem erreichten Ziel committen und pushen.

## Lieferung

- Lean-Dateien in `paket-16/` (Englisch). `bericht-16.md` nur ergänzen (Deutsch, Absätze mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“): Sätze mit Datei und Zeile, Build-Befehl und Ausgabe, Axiome, SHA-256.
- Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
