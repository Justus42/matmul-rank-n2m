Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): 13.3, π′ = 4, Fables Gleichheitsfälle leeren (Schritt S2)

**Auftragsnummer:** `opus-13-3-gleichheitsfaelle`. **An:** Claude Code, Opus 5.5, Effort medium. **Ziel:** `main`. Lies zuerst `CLAUDE.md` und `versuche/`.

## Lage

Alle Dateien unter `erkundung/moonshots/3213-fanokern/`.

Fables Werkzeuge in `fable-13-3-rest.md` sind gegengelesen (`gegenlesung-fable-13-3-rest.md`): Klassenraum, starre Farben, Satz U und der Ausschluss von β = (5,5,11) mit Breite 9 tragen, mit Präzisierungen P1 bis P5. Bis auf die Farbreihenfolge bleiben 14 Klassen (Tabelle in §5.2). Register: `fable-13-3-rest/rest-nach-farbquotient.jsonl`. Schritt S1 (Klassen 1 und 2) läuft parallel bei einer anderen Sitzung.

Schritt S2 (Fables §7): **die Gleichheitsfälle**.
- Klasse 3: β = (5, 6, 10) mit ŵ = 9 in der Zehnerfarbe.
- Klassen 8 bis 10: β = (5, 8, 8) bzw. (5, ·, 8) mit ŵ = 8 in einer Achterfarbe.

Dort gilt in Satz U Gleichheit, und das Bild einer ganzen Farbhülle zerfällt in Slots „Gerade ⊗ Vektor“ (§4.3). Fable vermutet:
- Bei (5,8,8) mit beiden Achterfarben bei ŵ = 8 gibt es je Hüllenvektor der Fünferfarbe nur zwei mögliche Rahmen.
- Zwei der 16 Ω haben dort den Wert null in der Fünferfarbe.

Opus' Teil 2, V1 (vermutet): Ist eine Farbe starr und eine rechts direkt, so ist t = 0 in der dritten. In Klasse 10 bleiben damit für (t, t) nur (2, 0), (0, 2) und t ≤ 1 in beiden.

## Ziel

**Die Gleichheitsfälle als leer nachweisen**: Klasse 3, und die Klassen 8 bis 10 mit ŵ = 8 in einer Achterfarbe, in jeder Zeile und jeder Farbreihenfolge. Ein endlicher Test in der Slot-Normalform liegt nahe. Den Weg wählst du.

**Abbruchregel:** höchstens acht Rechenblöcke. Nicht an anderen Klassen, nicht an π′ = 3, nicht an m = 14 oder 15 arbeiten. Gelingt es nicht ganz, nenne die überlebenden Konfigurationen genau. Besteht eine Konfiguration alle Tests, liefere sie vollständig.

## Lieferung

- `opus-13-3-gleichheitsfaelle.md` und Programme unter `opus-13-3-gleichheitsfaelle/` mit `run.sh`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen. Keine Statuswörter außer „vermutet“.
- Gescheiterte Ansätze nach `versuche/`.
- Jeder Rechenblock dauert höchstens 30 Minuten.
- Eigener Zweig, Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter. Am Ende: Verbrauch (Agenten, Dauer, keine Fremdmodell-Anfragen).
