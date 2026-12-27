Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): m = 15, B23-Rand, Diagonalzweig bei Nr. 23

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-m15-h-sieben-b23.md` (nicht gegengelesen, vom Begleitchat nachgelaufen) schließt bei h = 7, j(ℒ) = 2, m′ = 14, B* = 23 aus:
- die nichtbinäre Tangente ganz;
- im binären Kernzweig alle Zeilen zu Nr. 23.

Nr. 23 bleibt damit nur im Diagonalzweig offen: 7 L- und 5 Q-Marken in `ref/diag-rest.jsonl`. Dein eigener Vorschlag (§6, vermutet) dafür:
- P und Q auf den vier festen Ergänzungsrichtungen von H⁰ + D gemeinsam ergänzen;
- den tatsächlichen Relationsoperator über Spur und Preis ≤ 2u bestimmen;
- erst dann lokale Paarfarben im vollen Quotienten testen.

## Ziel

Ein Ziel: **Schließe den Diagonalzweig bei Nr. 23**, sodass Nr. 23 im ganzen B23-Rand entschieden ist, oder liefere ein kleineres Restregister mit genauer Stelle. Gehen dieselben Werkzeuge ohne Mehraufwand auch für die Diagonalmarken von Nr. 14 und 20, nimm sie mit; sonst nicht.

Eingänge: (IH₁₅) und die Berichte zu m = 15. R₂(15) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen. Aus einer Suchgrenze folgt kein Ausschluss.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-m15-b23-diagonal.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten; vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
