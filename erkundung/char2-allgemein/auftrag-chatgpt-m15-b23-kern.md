Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): m = 15, B23-Rand, Kernzweig bei Nr. 14 und 20

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-m15-b23-diagonal.md` (nicht gegengelesen, vom Begleitchat nachgelaufen) leert mit der Spur-Diagonal-Obstruktion den ganzen Diagonalzweig. Damit ist Nr. 23 im B23-Rand leer. Bei Nr. 14 und 20 bleiben nur die 81 Zeilen des binären Kernzweigs aus `chatgpt-m15-h-sieben-b23.md` §4: 56 positive notwendige Obermodelle und 25 gekappte, in `chatgpt-m15-h-sieben-b23/ref/core-final-rest.jsonl`.

Deine Vorschläge dort (§6) und hier (§4, vermutet):
- die Paarfarben auf dem vollen X′ mit exakter Verlustortbilanz wählen;
- für die CAP-Zeilen eine stärkere monotone duale Farbbedingung (FC′);
- zuerst auf das kleinste gemeinsame Teilmodell projizieren, wo der universelle Produktspann schon zu klein sein kann.

## Ziel

Ein Ziel: **Leere die 81 Kernzeilen bei Nr. 14 und 20**, sodass der B23-Rand ganz entschieden ist, oder liefere ein kleineres Restregister mit genauer Stelle. Prüfe zuerst, ob eine Projektionsobstruktion wie im Diagonalzweig auf die drei Kernmodelle C1–C3 übertragbar ist. Kappungen bleiben offen und zählen nicht als Ausschluss.

Eingänge: (IH₁₅) und die Berichte zu m = 15. R₂(15) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-m15-b23-kern.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten; vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
