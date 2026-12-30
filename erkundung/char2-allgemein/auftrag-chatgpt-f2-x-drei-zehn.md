Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): x.3-Satz, zehnter Teil – die 211 älteren Fünferkernformen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

- Teil IX (`chatgpt-f2-x-drei-neun.md`, Prüferordner `chatgpt-f2-nachtsitzung/`) ist nicht gegengelesen und vom Begleitchat nachgelaufen. Ergebnis dort: Die neue 24er-Familie fällt ganz (FC9, FS9). Im Zweig H6, h = 5, n = 1 bleiben **211 markierte Formen**:
  - 5 ältere Formen mit k₂ = 2, mit den Strata aus Teil IX §4;
  - 54 ältere Formen mit k₂ = 1;
  - 152 injektive Formen mit k₂ = 0.
- Du nennst als nächsten Schritt eine strukturelle Reduktion des gemeinsamen Koeffizientenschnitts J_* vor der eigentlichen Farbwahl. Für 38 Formen hast du schon die Bitmasken aus `jquot.py` (§4.1).
- Dein Verdrehungspreis-Bericht (`chatgpt-f2-verdrehungspreis.md`) wird parallel gegengelesen. Er gehört nicht zu diesem Auftrag.

## Ziel

Ein Ziel: **Schließe die 211 Formen.** Reihenfolge: zuerst die 5 Formen mit k₂ = 2, dann die 54 mit k₂ = 1, dann die 152 mit k₂ = 0.

- Nutze die J_*-Reduktion und die Quotienten-Bitmasken als frühe gemeinsame Eingangsbedingung.
- Führe danach die Farbwahl (FC9, FS9) wie in Teil IX.
- Wo die Suche groß wird, suche zuerst ein kürzeres Zertifikat. Du selbst nennst eines für den letzten Split als wünschenswert.

Bauweise wie bisher: lineare Algebra, kleine endliche Rechnungen ohne m-Abhängigkeit, keine Profilregister. Halte allgemeine Identitäten am 79er-Positivtest fest.

Gelingt es nicht ganz, liefere eines von beiden:
- den Rest als Strukturbedingung, getrennt nach Familie;
- die genaue Bruchstelle mit einem kleinen Gegenmodell.

Eingänge: (IH_m) und die schon genannten Opus-Eingänge. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an Teil VIII oder IX hängen (beide nicht gegengelesen).

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-f2-x-drei-zehn.md` als Datei.
  - Am Anfang eine Tafel: Satz, Voraussetzungen, Geltungsbereich, offene Teile.
  - Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Wenn es Rechnungen gibt, ein ZIP mit:
  - POSIX-`run.sh`: Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten, vor der Abgabe einmal am Stück ausgeführt. Nenne die gemessene Laufzeit im Bericht.
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
