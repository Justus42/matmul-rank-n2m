Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.8, die vier Tupel (2,2,u)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

- Deine fünf 14.8-Berichte schließen alle Tupel mit D = 3 aus.
- Die ersten drei Berichte hat Opus gegengelesen: trägt (`opus-gegenlesung-14-8-teil.md`, #2016). Die Berichte `chatgpt-14-8-u-zwei.md` und `chatgpt-14-8-d-eins.md` gehen jetzt gebündelt an Opus.
- Offen sind die vier Tupel (d_Ω, q_Ω, u) = (2,2,1), (2,2,2), (2,2,3), (2,2,4) mit D = 4. Dort ist der Ausgaberang 19, c kann bis 0 sinken, und Opus erwartet, dass der Fano-Label-Lift nicht direkt trägt (#2016, Teil 2).
- Du hast vorgeschlagen, zuerst die Dimension von K₁ und des gemeinsamen Koeffizientenspanns für diese Tupel neu zu bestimmen.

## Ziel

Ein Ziel: die vier Tupel (2,2,u), u = 1 bis 4, ausschließen. Beginne mit K₁ und dem Koeffizientenspann.
- Für jedes Tupel: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Stelle.

**Abbruchregel:** Wenn nach drei Ansätzen kein Tupel fällt, brich ab und benenne die Hängestelle.

## Lieferung

- Einen Bericht `chatgpt-14-8-d-vier.md` als Datei, mit Tafel (Ergebnis, Belegart, Geltungsbereich) am Anfang. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- Ein ZIP mit allen Programmen und einem POSIX-`run.sh`, das auch bei gesetztem PYTHONSAFEPATH mit Rückgabecode 0 endet und gegen eine Referenzdatei vergleicht.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben; nicht „bewiesen“ oder „gelöst“.
