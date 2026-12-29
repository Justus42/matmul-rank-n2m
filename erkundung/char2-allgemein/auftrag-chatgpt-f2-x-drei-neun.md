Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): x.3-Satz, neunter Teil – die Farbwahl am Fünferkern

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

- Teil VI und VII sind gegengelesen von Antigravity (`antigravity-gegenlesung-x-drei-sechs-sieben.md`). Alle Punkte tragen, fast alle mit Präzisierung. Beachte diese Präzisierungen.
- Damit fällt im Zweig H6 (m = 14, (0, 1, 1), π′ = 2, θ = 2) der Fall h = 6, und es bleibt h = 5, n = 1.
- Teil VIII `chatgpt-f2-x-drei-acht.md` ist nicht gegengelesen und vom Begleitchat nachgelaufen. Ergebnisse dort:
  - LQ8, CQ8 und E8;
  - mit G8 + SP fallen die drei Restzeilen aus Opus' Inzidenzbericht, also der ganze Fall II mit k = 1, r = 2;
  - es bleiben 235 markierte Kern- und Ankerformen (24 + 54 + 5 + 152).
- Als nächsten Schritt nennst du selbst: in der 24er-Familie die fehlenden Punktfaserdimensionen, dann die Farbaufteilung über R_M, dann die Λ-Hebungen. Für die übrigen Familien den Defizitparameter Σ b_P.

## Ziel

Ein Ziel: **Schließe die 235 Formen über die tatsächliche Farbwahl (E8), in dieser Reihenfolge: die 24 neuen k₂ = 1-Formen, die 5 alten k₂ = 2-Formen, die 54 alten k₂ = 1-Formen, die 152 Formen mit k₂ = 0.**

Bauweise wie bisher: lineare Algebra, kleine endliche Rechnungen ohne m-Abhängigkeit, keine Profilregister. Halte allgemeine Identitäten am 79er-Positivtest fest.

Gelingt es nicht ganz, liefere eines von beiden:
- den Rest als Strukturbedingung, möglichst getrennt nach Familie;
- die genaue Bruchstelle mit einem kleinen Gegenmodell.

Eingänge: (IH_m) und die schon genannten Opus-Eingänge. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an Teil VIII hängen.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-f2-x-drei-neun.md` als Datei.
  - Am Anfang eine Tafel: Satz, Voraussetzungen, Geltungsbereich, offene Teile.
  - Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Wenn es Rechnungen gibt, ein ZIP mit:
  - POSIX-`run.sh`: Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten, vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
