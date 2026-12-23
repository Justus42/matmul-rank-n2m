# Prüfer 14.8 / (d_Ω,q_Ω)=(1,2)

Reproduktion (Linux, Python 3, g++ mit C++17):

    PYTHONSAFEPATH=1 sh run.sh

Der Lauf erzeugt das lineare Relationsregister (B*≥23), den universellen
Produkt- und Y-Kerntest, die volle 18er-Ausgaberetraktion, die vier Bahnen,
die vollständige gemeinsame Punktmaskenrechnung und die quadratischen
Register (B*≥24 für u=3, getrennt hergeleitet). Die numerische Referenz ist
`ref.txt`. Zwei leere Restregister werden zusätzlich geprüft.

Alles wird in einem temporären Verzeichnis gerechnet. Der Lauf braucht
mehr Zeit und Speicher als die Paarbasis-Tests, insbesondere beim Schnitt
von bis zu 966802 unterschiedlichen Maskenzuständen. Keine Repo-Änderung.

Übernommene Programme: UZ/linear/check.cpp, UZ/quad/*, BL/orbits.py.
Erweiterte Programme: linear/search.py, linear/full-output.cpp,
linear/simcost.cpp. Der zweite quadratische Prüfer benutzt eine unabhängige
Kodierung wie in UZ. Alle Inputs sind im Bundle, die Modelle werden erzeugt.

Lesestand: d9f8dd9507a987b5a36df866e392a33cd77e7de7 (Merge #2015).
