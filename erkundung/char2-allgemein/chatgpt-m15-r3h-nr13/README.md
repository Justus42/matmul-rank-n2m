# Prüfer: chatgpt-m15-r3h-nr13

`PYTHONSAFEPATH=1 taskset -c 0,1 sh run.sh` (oder verfügbare zwei CPU-IDs). C++17 und Python 3, keine Zusatzpakete und keine Netzverbindung. Der Lauf erzeugt temporäre Dateien und löscht sie am Ende. `run.sh` vergleicht Eingangshashes und jede Ergebnisdatei mit `ref/`.

Hauptlauf `symcut.cpp`: 552 Eingabeschnitte, 108 Vertreter, alle ausgeschlossen relativ zu den übernommenen Eingängen. CAP=0. Für die optionalen B*=26-Register Nr. 11/17 benutzt `pilot.cpp` eine Vergrößerung des tatsächlichen reinen Raums und eine Suchgrenze von 3001 Tests pro Markierung; status 0 bedeutet vollständiger negativer Test aller erlaubten Supports, 1 bedeutet positive gelockerte Wahl, 2 Suchgrenze (offen). Keine dieser zusätzlichen Markierungen wird im Paket ausgeschlossen.

`coverage.py`, `orbitcheck.py`, `independent.py` sind getrennte Kontrollen. Die absichtlich falsche rohe Quotientenbedingung liefert eine positive Wahl, das absichtlich falsche Scherungszertifikat wird erkannt. `summary.py` prüft die Registerabdeckung und die CAP-Behandlung. Quellen (Git-Blob-Hash) in `ref/source-checksums.txt`.
