Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag: Gegenlesung von Fables Klassenraum und Farbquotienten-Ungleichung (Schritt S0)

**Auftragsnummer:** `gegenlesung-fable-13-3-rest`. **An:** Claude Code, Opus 5.5, Effort high. **Ziel:** `main`.

Alle Pfade unter `erkundung/moonshots/3213-fanokern/`.

## Gegenstand

`fable-13-3-rest.md`, Schritt S0 aus seinem §7: Sätze 1 bis 4 und §5.1.
- Klassenraum mit Klassenformel (§1), Farbspannsatz (§2), starre Farben mit Gradsatz (§3).
- Farbquotienten-Ungleichung, Satz U (§4.1), mit der Folgerung 2ŵ_c + β_b ≥ 24 bei β_a = 5 (§4.2) und dem Gleichheitsfall (§4.3).
- Der Ausschluss der Signatur β = (5, 5, 11) mit Breite 9 (§5.1).

Fable nennt die Prüfstellen selbst: Schritte 1 und 4 im Beweis von Satz U, (R2) bei mehreren Basisvektoren an einem Punkt, t₂ = 0 in §5.1. §6 ist nicht Gegenstand, §5.2 nur als Zählung (`lauf3.py`).

Übernommen sind die gegengelesenen Eingänge: `gegenlesung-paarzahl.md`, `gegenlesung-13-3-pi-drei-kern.md`, `gegenlesung-13-3-pi-vier-werkzeuge.md`, dazu Lemma S und Lemma H. Prüfe nur ihren Anschluss.

## Teil 1: Urteil (zuerst und vollständig)

Urteil zu jedem Schritt: trägt, trägt mit Präzisierung, Lücke oder falsch, mit Begründung. Stichproben mit eigenem Code sind erwünscht, besonders Satz U an Spannen, die Fable nicht benutzt hat. Am Ende ein Gesamturteil: Gilt Satz U für jeden binären Produktspann? Fällt (5, 5, 11) mit Breite 9 in jeder Zeile?

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte, etwa zu S3 (eine zweite Ungleichung für den Schlupf) oder S4 (Klasse (7,7,7)). Keine ausgeführten Beweise.

## Regeln

- Lies zuerst `CLAUDE.md`. `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` brauchst du nicht.
- Höchstens sechs Rechenblöcke zu je höchstens 30 Minuten.
- Lieferung: `gegenlesung-fable-13-3-rest.md` und eigene Programme unter `gegenlesung-fable-13-3-rest/` mit `run.sh`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen. Keine Statuswörter außer „vermutet“.
- Eigener Zweig, Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter. Am Ende: Verbrauch (Agenten, Dauer, keine Fremdmodell-Anfragen).
