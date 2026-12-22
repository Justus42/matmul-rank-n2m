Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag: Gegenlesung der Werkzeuge für π′ = 4 in 13.3

**Auftragsnummer:** `gegenlesung-13-3-pi-vier-werkzeuge`. **An:** Claude Code, Opus 5.5, Effort high. **Ziel:** `main`.

Alle Pfade unter `erkundung/moonshots/3213-fanokern/`.

## Gegenstand

Drei Berichte Dots bauen bei π′ = 4 aufeinander auf. Auf ihnen steht auch der laufende Restauftrag. Gegenstand sind die tragenden Schlüsse:

- `chatgpt-13-3-pi-vier.md` §§1–3: Paketnormalform, Außengeradensatz (§2, auch der Widerspruch über ⟨2,2,9⟩ ≤ 30), Ausschluss von θ = 1 (Querbudget, voller und billiger Preis, Falltabelle 22 > 21). §4: nur der Anschluss an die Untergrenze 55 bei Breite elf.
- `chatgpt-13-3-pi-vier-theta-zwei.md` §§2, 3 und 6: gemeinsamer Normalenpunkt, Ausschluss des Binärzweigs bei max β_c ≤ 8, Rangpreis aus den inaktiven Endpunkten.
- `chatgpt-13-3-dambrosio-transfer.md` §§3–5: Acht-Slot-Quotient, Rang-acht-Bedingung, Schlüsselreduktion auf 174 bzw. 198.

Nicht Gegenstand: die Restregister und Filter (§5 von pi-vier, §§4–5 und 7 von theta-zwei, §6 des Transfers). Ihre Programme darfst du laufen lassen, aber nicht beurteilen.

Übernommen sind die Eingänge, die gegengelesen vorliegen: `gegenlesung-paarzahl.md`, `gegenlesung-13-3-pi-drei-kern.md` und die dort übernommenen Eingänge (Lemma S, Lemma D, normierungsfreie Auswertung). Prüfe nur ihren Anschluss.

## Teil 1: Urteil (zuerst und vollständig)

Urteil zu jedem Schritt der genannten Abschnitte: trägt, trägt mit Präzisierung, Lücke oder falsch, mit Begründung. Stichproben mit eigenem Code sind erwünscht. Am Ende ein Gesamturteil:
- Fällt θ = 1 bei π′ = 4?
- Fällt der Binärzweig bei max β_c ≤ 8?
- Fallen die zwei Zeilen des Transfers?

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Keine ausgeführten Beweise.

## Regeln

- Lies zuerst `CLAUDE.md`. `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` brauchst du nicht.
- Höchstens sechs Rechenblöcke zu je höchstens 30 Minuten.
- Lieferung: `gegenlesung-13-3-pi-vier-werkzeuge.md` und eigene Programme unter `gegenlesung-13-3-pi-vier-werkzeuge/` mit `run.sh`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen. Keine Statuswörter außer „vermutet“.
- Eigener Zweig, Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter. Am Ende: Verbrauch (Agenten, Dauer, keine Fremdmodell-Anfragen).
