Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Volllauf `FULL=1` für `opus-14-3-h6-u-null-rest`

Auftragsnummer: `opus-volllauf-u-null-rest`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`. Ändere nur deine Zieldatei.

## Gegenstand

`erkundung/weg-siebzig.md` §3, Rang 7 (E51), trägt das Blatt B40. Antigravity hat §3 von `erkundung/char2-allgemein/opus-14-3-h6-u-null-rest.md` gegengelesen (`antigravity-gegenlesung-weg-siebzig-b.md`). Dabei lief nur eine Stichprobe von 1 %. Der Volllauf `FULL=1 sh run.sh` im Ordner `opus-14-3-h6-u-null-rest/` fehlt. Er rechnet 62 Teile zu je 1000 Modellzeilen, jeder Teil unter zehn Minuten. Insgesamt sind das etwa fünf Kernstunden.

## Aufgabe

- Lass alle Teile laufen. Teile sie in Blöcke von höchstens 30 Minuten und nutze alle Kerne.
- Halte je Block fest: Rückgabecode, Wandzeit, Fundzeilen.
- Gleiche das Gesamtergebnis mit `ref/e1.summary.txt` ab: Summen, SHA-256 der Modellliste, Zahl der ausgeschlossenen Fälle.
- Bricht ein Teil ab oder weicht etwas ab, benenne die Stelle und rechne nur diesen Teil einmal nach.
- Keine Gegenlesung des Texts; die liegt vor.

## Lieferung

- Datei `erkundung/char2-allgemein/opus-volllauf-u-null-rest.md` mit Tafel (Block, Teile, Rückgabecode, Wandzeit, Fundzeilen) und Abgleich. Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Kennzeichnung [N], [Ü]. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
