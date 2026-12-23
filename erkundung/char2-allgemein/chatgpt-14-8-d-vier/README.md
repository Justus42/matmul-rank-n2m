# Prüfer zum Bericht chatgpt-14-8-d-vier.md

Lesestand: b4c79357315765726aa53fe6898a9f2993041d0b.

Aufruf mit POSIX-sh, Python 3 und C++17-Compiler:
```sh
PYTHONSAFEPATH=1 sh run.sh
```

Der vollständige Lauf erzeugt alle Register in einem temporären Verzeichnis und vergleicht stdout mit ref.txt. Die temporären Zwischenregister werden am Ende entfernt. Kein Netzwerk nötig. Fortschrittsmeldungen der großen Erzeuger auf stderr sind nicht Teil des Referenzvergleichs.

- sat/: F4-Normalraum, vollständige Rangbeschränkungszellen (37 Variablen), gemeinsame reine Punktmasken und ihre Sättigungen; Rang-eins- und formale Quotiententabellen.
- h6lin/: DE-Erzeugung mit reinem Y und gemeinsamer Ω-Ebene.
- h6quad/: vollständige Quadriksuche mit B*≥23 sowie der zusätzliche volle 19er-Ausgabelift der 12 übrigen Tafeln.
- h7/: kanonische binäre Siebener-Tafeln, vollständiges Polynomwertregister, gemeinsamer 19er-Lift und Punktmaskentest.
- h6other/: notwendige lineare Teilfilter für u=1,2,3, zuletzt lokaler Mindestpreis nur für u=1. Kein Ausschluss dieser Tupel aus den Teilfiltern allein.

Alle Eingänge und tragenden Herleitungen stehen im Bericht; die Endregister des u=4-Ausschlusses sind leer. Es wird keine Faktorliste oder Lean-Formalisation behauptet. Die Option --make-reference ist nur zur Erzeugung einer neuen Referenz gedacht, nicht zum Prüfen der beigelegten.

register/ enthält zur Weiterarbeit die 1784 F4-Punktmasken in der Bitkodierung
von joint.cpp (7 Spalten: jeweils reduzierte 5-Label-Relationszeilen, je
10 Bits pro F4-Zeile; danach B-Dimension und Sättigungszuwachs). Die
h6-TSV-Dateien sind die zeilenweise Auswertung des Referenzlaufs: 564
lineare Tafeln und 47 Bahnvertreter. Ein Bit 1 bedeutet nur, dass der
genannte notwendige Filter bestanden wurde.
