Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.8, Tupel (2,1,1) bei β ≤ 23

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

- Opus hat deine beiden Büschelberichte zu 14.7 gegengelesen: trägt, mit zwei Textergänzungen (`opus-gegenlesung-bueschel-14-7.md`, #2010). Lies dort K1 und K2 und Teil 2.
- Dein Bericht `chatgpt-14-8-rest.md` schließt (2,1,1) bei β = 24 in maximaler Paarbasis aus. Für β ≤ 23 nennst du die Hängestelle genau: die gleichzeitige Auswahl der farbmarkierten Paar- und Dreierblöcke im 24-dimensionalen Raum B*, mit dem 2477er-Register und den ρ-Identitäten des geraden Dreiers.
- Die 14.8-Berichte sind nicht gegengelesen.

## Ziel

Ein Ziel: (2,1,1) auch bei β = 23 und β = 22 ausschließen, mit deinem vorgeschlagenen endlichen Test (gemeinsame Farbauswahl, Rekonstruktion des Dreiers, tatsächliche Y-Kosets und 46/44 Paarprodukte gleichzeitig im Lift (3)).
- Für β = 23 und β = 22 je: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Stelle.

**Abbruchregel:** Wenn nach drei Ansätzen keiner der beiden Fälle fällt, brich ab und benenne die Hängestelle.

## Lieferung

- Einen Bericht `chatgpt-14-8-bloecke.md` als Datei, mit Tafel (Ergebnis, Belegart, Geltungsbereich) am Anfang. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- Ein ZIP mit allen Programmen und einem POSIX-`run.sh`, das auch bei gesetztem PYTHONSAFEPATH mit Rückgabecode 0 endet und gegen eine Referenzdatei vergleicht.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben; nicht „bewiesen“ oder „gelöst“.
