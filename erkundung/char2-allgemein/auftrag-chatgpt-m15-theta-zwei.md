Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): ⟨3,2,15⟩ über F₂, Klasse {15.9, 15.10}, die k_H = 14-Zeilen mit Restcode R3l

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

Dein Bericht `erkundung/char2-allgemein/chatgpt-m15-theta.md` schließt 4 der 51 Tupel aus. Für die übrigen 47 nennt er Restcodes. Er ist nicht gegengelesen, sein Prüfer lief beim Begleitchat gleich.

Die sechs Zeilen mit **R3l** (15.10, k_H = 14, d = 2, D = 2; §4) sind am engsten: Es gibt genau einen Syzygienkanal, die Linearform l muss einen Fano-Punkt enthalten, und ℒ projiziert eindimensional über HP₂ hinaus. Es fehlt der gemeinsame Normalen- und Ausgabelift mit Rang 18 und drei Restrechtskoordinaten.

## Ziel

Ein Ziel: **die sechs R3l-Zeilen ausschließen.** Für jede Zeile ein Ergebnis: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Hängestelle. Danach, falls Zeit bleibt, die R3e-Zeilen von 15.9. Eingänge: (IH_15) als Induktionsvoraussetzung und die in deinem Bericht genannten. R₂(15) ist kein Eingang.

**Abbruchregel:** Gibt es bei einer Zeile nach drei Ansätzen keinen Fortschritt, geh zur nächsten.

## Lieferung

- Einen Bericht `chatgpt-m15-theta-zwei.md` als Datei, mit Tafel am Anfang.
- Ein ZIP mit allen Programmen und POSIX-`run.sh` (Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH), mit Referenzen und mindestens zwei Gegenproben.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
