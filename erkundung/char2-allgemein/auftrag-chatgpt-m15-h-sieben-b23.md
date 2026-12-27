Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): m = 15, h = 7, j(ℒ) = 2, m′ = 14 – der B23-Rand

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-m15-theta-drei-vier.md` (nicht gegengelesen, vom Begleitchat nachgelaufen) bringt den unbedingten Zweiverlust (4′). Bei Nr. 14, 20 und 23, h = 7, j(ℒ) = 2, m′ = 14 bleibt nur B* = 23 mit Verlust genau zwei. Dort gilt ℒ = projizierter H-only-Annullator, und es gibt zwei Zweige:
- §4.2, Diagonaltripel: 31 Kurvenmarkierungen in `diag3-rest.jsonl`;
- §4.3, nichthebbarer Fall: 196 kubische Markierungen. Der binäre Kernteil hat drei Modelle und 4212 F₄-Markierungen. Dazu kommt die nichtbinäre Tangente aus der mittleren Zeile.

Alles ist an die Verlustortbilanz aus §5 gekoppelt (61 838 Markierungen). Deine Hängestelle (§5): Es fehlt die gleichzeitige binäre H-Kurve mit allen Ω-Rohsignaturen und den wirklichen drei Paarfarben.

## Ziel

Ein Ziel: **Schließe den B23-Rand**, oder liefere ein kleineres Restregister mit genauer Stelle. Reihenfolge:
1. die 31 Diagonaltripel, gekoppelt an die globalen K₁-Koeffizienten und den u-dimensionalen Rohquotienten;
2. die drei binären Kernmodelle;
3. die nichtbinäre Tangente getrennt.

Eingänge: (IH₁₅) und die Berichte zu m = 15. R₂(15) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen. Aus einer Suchgrenze folgt kein Ausschluss.

**Abbruchregel:** Gibt es bei einem Teil nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zum nächsten.

## Lieferung

- Ein Bericht `chatgpt-m15-h-sieben-b23.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten; vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
