Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.8, Tupel mit (d_Ω, q_Ω) = (1,2)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

Deine vier 14.8-Berichte schließen alle Tupel mit (d_Ω, q_Ω) = (2,1) aus: `chatgpt-14-8-bueschel.md`, `chatgpt-14-8-rest.md`, `chatgpt-14-8-bloecke.md` und `chatgpt-14-8-u-zwei.md`. Die ersten drei liest Opus gerade gegen, der vierte kommt gebündelt dazu. Offen sind sieben Rang-drei-Tupel: (1,2,u) mit u = 1, 2, 3 und (2,2,u) mit u = 1 bis 4.

Du hast vorgeschlagen, für (1,2) zuerst die K₁-Eingänge aus (1) zu bestimmen. Die polynomiale Y-Teilbarkeitsbedingung gilt dort weiter, obwohl die direkte Punktzerlegung C_Y = S_Y fehlt. Die 24 reinen Potentialrichtungen dürfen nicht blind übernommen werden.

## Ziel

Ein Ziel: die drei Tupel (1,2,u), u = 1, 2, 3, ausschließen.
- Für jedes Tupel: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Stelle.
- Nimm (2,2,u) nicht auf.

**Abbruchregel:** Wenn nach drei Ansätzen kein Tupel fällt, brich ab und benenne die Hängestelle.

## Lieferung

- Einen Bericht `chatgpt-14-8-d-eins.md` als Datei, mit Tafel (Ergebnis, Belegart, Geltungsbereich) am Anfang. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- Ein ZIP mit allen Programmen und einem POSIX-`run.sh`, das auch bei gesetztem PYTHONSAFEPATH mit Rückgabecode 0 endet und gegen eine Referenzdatei vergleicht.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben; nicht „bewiesen“ oder „gelöst“.
