Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): die zehn Rang-drei-Reste von 14.8

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

Dein Bericht `erkundung/char2-allgemein/chatgpt-14-8-bueschel.md` schließt bei 14.8 Rang zwei für alle 16 Hilfstupel aus und die sechs Tupel mit D = 2 ganz. Offen sind zehn Tupel mit Rang drei: D = 3 mit (d_Ω, q_Ω) = (1,2), (2,1) und D = 4 mit (2,2), Tafel in §5. Eine maximale Paarbasis mit β = 24 erzwingt (2,1,u). Für β ≤ 23 und D = 4 hast du gesagt, dass ein größeres Werkzeug nötig ist.

Weder dieser Bericht noch die beiden zu 14.7 sind gegengelesen; die Gegenlesung zu 14.7 läuft bei Opus.

## Ziel

Ein Ziel: möglichst viele der zehn Rang-drei-Tupel ausschließen. Beginne, wie du vorgeschlagen hast, mit (2,1,1) bei β = 24: Reicht der eindeutige erste Fehlerkanal im straffen Kubikquotienten RP₂, um den Normalenrang von 18 auf 17 zu drücken oder einen Basiswechsel zu d = 1 zu erzwingen?
- Für jedes Tupel: ausgeschlossen, mit Herleitung, oder offen, mit der genauen Stelle.

**Abbruchregel:** Wenn nach drei Ansätzen kein weiteres Tupel fällt, brich ab und benenne die Hängestelle.

## Lieferung

- Einen Bericht `chatgpt-14-8-rest.md` als Datei, mit Tafel (Ergebnis, Belegart, Geltungsbereich) am Anfang. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- Ein ZIP mit allen Programmen und einem `run.sh`, das auch bei gesetztem PYTHONSAFEPATH mit Rückgabecode 0 endet und gegen eine Referenzdatei vergleicht. Das Skript soll auch mit `sh run.sh` laufen, also ohne bash-Optionen wie `pipefail`, oder eine bash-Kopfzeile haben und so aufgerufen werden.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben; nicht „bewiesen“ oder „gelöst“.
