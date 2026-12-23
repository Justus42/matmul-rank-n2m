Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): Büschel der H-Räume an den Restzeilen von 14.7

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

Dein eigener Vorschlag (Weg 1): die ganze Familie der H-Räume als polynomiales Matrixbüschel über F₂ untersuchen. Welche Richtungen sind konstant, welche müssen sich bewegen, und welchen Mindestpreis kostet die Bewegung? Die Minimalindizes des Büschels könnten viele Fallunterscheidungen auf einmal ersetzen.

Prüfstein sind die offenen Restzeilen R1a, R1b, R1c und R2 aus `erkundung/char2-allgemein/chatgpt-14-7-ziel-b.md`. Grundlage ist deine Architektur `erkundung/char2-allgemein/chatgpt-f2-architektur.md`, gegengelesen von Opus (#1994: trägt mit Präzisierung).

## Ziel

Ein Ziel: mit dem Büschelansatz (Minimalindizes, Gradpreis der Bewegung) mindestens eine der vier Restzeilen R1a, R1b, R1c, R2 ausschließen. Am besten gelingt es für alle vier.
- Für jede Zeile: ausgeschlossen, mit Herleitung, oder offen, mit der genauen Stelle, an der der Gradpreis nicht reicht.
- Nimm keine neuen Profile außerhalb von 14.7 auf.

**Abbruchregel:** Wenn nach drei Ansätzen keine Zeile fällt, brich ab. Benenne dann genau, warum der Gradpreis an diesen Zeilen nicht greift.

**Zusatzfrage am Ende, ohne eigene Ausarbeitung:** Welche bekannten Fallanalysen bei m = 12, 13 und 14.8 würde die Methode ersetzen, falls sie trägt? Für jede: wo sie steht und was sie bisher kostet. Das soll zeigen, ob sie den Lean-Weg zu 60 und 65 abkürzt.

## Lieferung

- Einen Bericht `chatgpt-bueschel-14-7.md` als Datei, mit Tafel (Ergebnis, Belegart, Geltungsbereich) am Anfang. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- Ein ZIP mit allen Programmen und einem `run.sh`, das auch bei gesetztem PYTHONSAFEPATH mit Rückgabecode 0 endet und gegen eine Referenzdatei vergleicht. Ohne Programme genügt der Bericht.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben; nicht „bewiesen“ oder „gelöst“.
