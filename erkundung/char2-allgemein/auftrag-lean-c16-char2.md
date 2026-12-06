Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Paket 16 in Charakteristik 2

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle.

Arbeite auf dem Zweig `claude/auftrag-lean-c16-22b6od` (PR #531, noch offen) weiter. Prüfe vorher, ob PR #531 inzwischen gemergt ist. Wenn ja, lege einen neuen Zweig von `main` an.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-c16.md`, vor allem §0, §1, §4 und §5
- `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md`, soweit die Ungleichungen unten dort herkommen
- `erkundung/steigung-150-31/lean/paket-16/bericht-16.md` und `SlopeSixteen.lean`, dazu `paket-15/` als Vorlage

## Ziele, in dieser Reihenfolge

1. **Die drei offenen Ungleichungen** aus Punkt 2 des letzten Auftrags, über jedem Körper: ν + σ ≤ g + 2d; „R = 1 und a_U = 0 ⇒ ν ≥ 1“; die Ungleichungen mit p. Fehlt eine Voraussetzung, nenne genau welche.
2. **Restliste in Charakteristik 2:** Engt B = 3 in Charakteristik 2 auf die Zweige w = 1, B = 3, R = 0 und w = 1, B = 3, R = 1 von `chatgpt-c16.md` ein, wie es `c16_B3_branch` für 2 ≠ 0 tut.
3. **§4:** w = 1, B = 3, R = 0 (Teilfälle ν = 0 und ν = 1, gemeinsamer Schluss §4.3).
4. **§5:** w = 1, B = 3, R = 1 (§5.1 bis §5.4).
5. **Hauptsatz ohne Charakteristikannahme:** 24·16 + 7 ≤ 5·R_K(⟨3,2,16⟩) für jeden Körper K, zusammengesetzt aus dem Fall 2 ≠ 0 und dem neuen Fall 2 = 0. Neue Challenge- und Solution-Dateien ohne `(2 : K) ≠ 0`, Aussagen-Abgleich, Probe über `ZMod 2`.

Gelingt ein Ziel nicht, liefere die erreichten Sätze und beschreibe genau, wo es hängt. Trägt ein Prosa-Schritt nicht, ist das ein Befund und wird berichtet, nicht umgangen. „B = 3 fällt in Charakteristik 2 im Zweig R = 0“ ist ein eigener Gewinn und wird als eigener Satz geliefert.

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 15 nicht ändern. In `paket-16/` die vorhandenen Sätze nicht abschwächen; neue Sätze möglichst in einer neuen Datei `SlopeSixteenCharTwo.lean`.
- Build wie Paket 15. `#print axioms` für jeden neuen Hauptsatz (nur `propext`, `Classical.choice`, `Quot.sound`).
- Commit-Betreffe und Titel ohne Ziffern, Zahlwörter und Urteil. Kein Force-Push.
- Höchstens drei Blöcke zu je 30 Minuten. Nach jedem erreichten Ziel committen und pushen.

## Lieferung

- Lean-Dateien in `paket-16/` (Englisch). `bericht-16.md` nur ergänzen (Deutsch, Absätze mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“): Sätze mit Datei und Zeile, Build-Befehl und Ausgabe, Axiome, SHA-256.
- Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
