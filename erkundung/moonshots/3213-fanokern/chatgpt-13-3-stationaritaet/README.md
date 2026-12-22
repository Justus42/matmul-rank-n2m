# Reproduktion: 13.3, Hasse-Stationarität

`PYTHONSAFEPATH=1 ./run.sh` nutzt nur die Python-Standardbibliothek und Bash. Alle erzeugten Dateien werden im temporären Verzeichnis angelegt und byteweise mit `ref/` verglichen. `input.jsonl` ist Fables Register `fable-13-3-rest/rest-nach-farbquotient.jsonl` auf main zum Zeitpunkt der Lektüre. Die Referenz `rest.jsonl` enthält nur den Registerfilter (kein Maskenausschluss; neue Trägerfilter sind innerhalb zweier Signaturen anzuwenden).

Übernommen aus den früheren Repo-Berichten: `contract.py`, `contract_filter.py`, `filter.py` aus `chatgpt-13-3-pi-vier-theta-zwei/`, `support777.py`, `support777_more.py`, `support777_exact.py`, `support678.py` aus `chatgpt-13-3-pi-vier-rest/`. Alle weiteren Prüfer sind neu. Tests innerhalb (7,7,7) oder (6,7,8) laufen nicht über Fables S1-Klassen.
