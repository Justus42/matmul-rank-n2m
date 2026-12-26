# H4 asymmetrisch – Reproduktion

Aus einem entpackten Verzeichnis:

    PYTHONSAFEPATH=1 sh run.sh

Erforderlich: POSIX-sh, Python 3 (Standardbibliothek), C++17, GNU/Clang-kompatibler Compiler mit unsigned __int128, sha256sum. Kein Netz. Maximal zwei rechnende Prozesse gleichzeitig; die alte Präfixtabellenvariante läuft als Gegenlauf. Alle Eingänge stammen aus dem in ref/repo-sha256.txt bezeichneten Repo-Lesestand cce849c7dd1052e539ecc0015459abd58a7d4d24. Die Prosa-Eingänge stehen im separaten Bericht, nicht im Archiv.

- orbits.py: vollständige Index-/Koeffizientenbahnen innerhalb der gelesenen Wahlen; Zertifikate.
- src/standalone.cpp: vollständiger 830er-Baum ohne alte partielle Schnitttabelle.
- src/full.cpp: Vergleich mit alter partieller Schnitttabelle.
- src/scalar.h: gemeinsamer Sechsbit-Quotient.
- finish.py: direkte Zertifikatsprüfung und Registeranschluss.
- independent.py: unabhängige Spaltenrechnung einer geschichteten Stichprobe, absichtlich falsche Transporterbedingung.
- controls.py: generische Quotienten- und GL3-Kontrollen, absichtlich falsche Kerngrenze.
- ref/: Sollausgaben, einschließlich leerem asym-Rest und unveränderten symmetrischen Restzeilen.
- work/: wird bei jedem Replay neu angelegt, nicht im Archiv.

Eine lokal positive Skalarlösung, ein positiver Oberraum, oder CAP ist kein Ausschluss. Der Hauptlauf und der Vergleichslauf sind vollständig negativ und haben keine CAP. Der rohe Blattlift aus dem früheren Bericht bleibt im Quellcode, wird aber nicht erreicht.
