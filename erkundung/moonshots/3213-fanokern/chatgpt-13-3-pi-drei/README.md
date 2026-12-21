# Prüfer: Profil 13.3, π′ = 3, 4, 5

`PYTHONSAFEPATH=1 ./run.sh` (Bash, Python 3, GNU-kompatibler C++17-Compiler).
Optional `CXX=g++`, wenn das Standard-`c++` nicht passt. Alle Programme
laufen lokal ohne Netzwerk, externe Python-Pakete oder Solver.
`run.sh` kompiliert und legt die Ergebnisse in einem temporären Verzeichnis
ab; am Ende werden exakt die acht Dateien gegen `refs/` verglichen.
Eine abweichende Datei oder ein abgebrochenes Programm bedeutet Fehlercode
ungleich null. Die verbleibenden Zahlen inklusive Seiten- und Breitenbudget
stehen in `refs/rest.jsonl`; jede Zeile lässt sich einzeln parsen.
Das ist eine notwendige numerische Liste, keine Liste von Rank-64-Zerlegungen.

* `one.py`, `two.cpp`: saturierte reine Schnitte mit Restbreite 1 und 2.
* `onewide.cpp`: Einerbilder mit Rang 7 im Neunerrand π′=3, j=12.
* `pi3marked.cpp`, `pi4marked.cpp`: voller Produktrang in Restbreite vier.
* `pi4thin.cpp`: Achterrand bei defekterhaltender Projektion.
* `budget.py`: Paketarithmetik, Seitenfälle und Restregister aus den Resultaten.
