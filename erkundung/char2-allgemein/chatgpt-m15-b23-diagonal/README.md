# B23-Diagonalzweig

Aufruf: `PYTHONSAFEPATH=1 sh run.sh`. Ein Prozess zur Zeit; benötigt Python 3 (Standardbibliothek) und C++17.
Die Eingabe `data/diag-rest.jsonl` ist das geerbte numerische Register. Es dient nur zum Anschlusscheck.
Kein Netzwerk nötig; keine Repoänderung. Der eigentliche Test erzeugt alle binären D-Koeffizientenpaare neu.
`allpairs.py` erzeugt 5768 D-Paare und deren Zieldefizite. `audit.cpp D` prüft alle unabhängig durch
Kernrechnung. `verify.py` regeneriert die Eingabemenge unabhängig und wählt die 135 D-positiven Paare.
`audit.cpp raw` prüft alle 2.405.376 Spur-Erweiterungen ohne äußere/innere Symmetriereduktion und ohne Scherungsquotient.
`audit.cpp cert` erzeugt zusätzlich 19.264 Annullatorzertifikate im kleinen Symmetrieregister, welche
`projected.py` auf unabhängig erzeugten Produktgeneratoren einzeln kontrolliert.
Zertifikatformat: `cert ID h P0 Q0 ... Pj Qj w0 w1 w2`, dezimal, mit dem binären Funktional
`w = w0 + 2^64*w1 + 2^128*w2`. Das Funktional verschwindet auf jedem zugelassenen Produkt,
aber nicht auf dem projizierten Brent-Ziel. `ref/raw-full.log` enthält für jede Zeile das
Histogramm der fehlenden Zieldimensionen; `ref/rest.jsonl` ist leer.
Gegenproben: bewusst gestrichene H-Bedingungen machen ein Modell positiv; ein falsches D-Summenlabel
wird erkannt. Die 17 Referenzen werden am Ende verglichen.
