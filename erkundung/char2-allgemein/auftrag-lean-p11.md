Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Sätze ohne 2 ≠ 0 über Paket 11

Modell: Opus, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/bestandsaufnahme.md`, vor allem §5 (Vorlage ⟨3,2,14⟩) und die Zeilen zu m = 12, 13 und m ≡ 4 (mod 5)
- `erkundung/steigung-150-31/lean/paket-11/bericht-11.md` und `SlopeHasse.lean` (`zero_d_s_eq_zero`)
- `erkundung/steigung-150-31/lean/paket-10/` (`YangPlusOneSmall.lean`, `Challenge3212.lean`, `Challenge3213.lean`)
- `erkundung/steigung-150-31/lean/paket-7/SmallRanksAnyChar.lean` und `paket-9/YangPlusOne.lean`

## Ziel

Neues Paket `erkundung/steigung-150-31/lean/paket-12/` mit diesen Sätzen, **ohne** Voraussetzung `(2 : K) ≠ 0` und ohne `sorry`:

1. Die Aussagen von `Challenge3212` und `Challenge3213` für jeden Körper. Weg nach Bestandsaufnahme §5: in `exclude_yang_short_scaled_small` den Aufruf von K52 durch `zero_d_s_eq_zero` ersetzen.
2. Eins über Yang, also 24m + 7 ≤ 5R(⟨3,2,m⟩), für jedes m ≥ 14 mit m ≡ 4 (mod 5), für jeden Körper. Weg: das Argument von `rank_3_2_14_any` mit x = 4 für allgemeines m.

Reihenfolge: erst Ziel 1, dann Ziel 2. Gelingt Ziel 2 nicht, liefere Ziel 1 und beschreibe genau, wo Ziel 2 hängt.

## Regeln

- Bestehende Dateien unter `lean/` und unter den Paketen 2 bis 11 nicht ändern; neue Dateien nur in `paket-12/`. Hilfsdateien aus früheren Paketen importieren, nicht kopieren, außer der Build verlangt es.
- Build mit derselben Lean- und Mathlib-Fassung wie Paket 11. Für jeden Hauptsatz `#print axioms` ausgeben (nur `propext`, `Classical.choice`, `Quot.sound`).
- Für jeden Hauptsatz eine `Challenge…`-Datei mit der reinen Aussage und eine `Solution…`-Datei, nach dem Muster von Paket 8 bis 10.
- Höchstens drei Blöcke zu je 30 Minuten. Abbruch, wenn sich zeigt, dass die Profilrechnung der Bestandsaufnahme für ein Ziel nicht trägt; dann diesen Befund berichten.

## Lieferung

- Lean-Dateien in `paket-12/` (Englisch) und Bericht `paket-12/bericht-12.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Absätze mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“): Sätze mit Dateien und Zeilen, Build-Befehl und Ausgabe, Axiome, SHA-256 der neuen Dateien.
- Ein Zweig, ein Pull Request an `main`. Titel gleich Commit-Betreff, ohne Ziffern, Zahlwörter und Urteil. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
