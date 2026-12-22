# Prüfer: 13.3, π′=4, Rest

`PYTHONSAFEPATH=1 ./run.sh` benötigt Python 3 und Bash.
Alle vier JSONL-Ausgaben und die zugehörigen Textausgaben werden byteweise
mit ref/ verglichen. Das vollständige Restregister ist ref/rest-general.jsonl.
Die separat regenerierbare lokale Slotmodell-Suche (`./run-search.sh`)
liefert den Eingang ref/slot7-new.out für den vollständigen rohen Lift
einer festen Achter-Schlüsselmenge. Sie ist nicht als Ausschluss aller
Schlüsselmengen zu interpretieren.

Die Input-Datei ist aus
erkundung/moonshots/3213-fanokern/chatgpt-13-3-pi-vier-theta-zwei/ref/rest.jsonl
im öffentlichen Repo Justus42/matmul-rank-n2m, main, Blob
b16a6b11728b80e70c59c5075d3dda1ac1a85d04 übernommen.
Die beiden vorab im D'Ambrosio-Transfer entfernten Zeilen werden im Programm
per Tupel abgezogen. contract.py, contract_filter.py und filter.py sind
übernommene Hilfsprogramme der angegebenen Eingangsdokumentation.

Der Hauptlauf benötigt etwa 45 Sekunden. Keinerlei Repo-Änderung.
