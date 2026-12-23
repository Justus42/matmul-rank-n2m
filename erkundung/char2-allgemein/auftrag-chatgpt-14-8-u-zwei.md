Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.8, Tupel (2,1,2) und (2,1,3)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

Deine drei 14.8-Berichte schließen das Tupel (2,1,1) ganz aus: `chatgpt-14-8-bueschel.md`, `chatgpt-14-8-rest.md`, `chatgpt-14-8-bloecke.md`. Sie gehen jetzt gebündelt zur Gegenlesung an Opus. Offen sind neun Rang-drei-Tupel. Mit d_Ω = 2, q_Ω = 1 bleiben (2,1,2) und (2,1,3). Du hast bemerkt, dass bei u > 1 die konstante einzelne ξ-Referenz fehlt und die globale Bedingung ein System gekoppelter Referenzpfade wird.

## Ziel

Ein Ziel: (2,1,2) und (2,1,3) ausschließen, mit dem Sechserraum, dem Normalen- und Brent-Lift und dem Fano-Label-Lift, angepasst an u = 2 und u = 3.
- Für jedes Tupel und jede Blockzahl: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Stelle.

**Abbruchregel:** Wenn nach drei Ansätzen keiner der beiden Fälle fällt, brich ab und benenne die Hängestelle.

## Lieferung

- Einen Bericht `chatgpt-14-8-u-zwei.md` als Datei, mit Tafel (Ergebnis, Belegart, Geltungsbereich) am Anfang. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- Ein ZIP mit allen Programmen und einem POSIX-`run.sh`, das auch bei gesetztem PYTHONSAFEPATH mit Rückgabecode 0 endet und gegen eine Referenzdatei vergleicht.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben; nicht „bewiesen“ oder „gelöst“.
