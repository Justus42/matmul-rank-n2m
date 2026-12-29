# Gemeinsame Normalenquotienten

Nur die vorab fixierten Referenzen vergleichen, nicht neue Referenzen erzeugen.

    PYTHONSAFEPATH=1 sh run.sh

POSIX sh, Python 3 (Standardbibliothek, isolierter Start mit explizitem lokalem Modulpfad), g++/C++17. Keine Netzverbindung. Temporäre Laufdateien werden entfernt. Keine CAP oder Zufallsauswahl in den universellen endlichen Tests.

- normal.py: Eingangsstichproben aus OFZ, tatsächliche lokale Quotienten.
- glue.py: Grunddaten, direkter Ein-Slot-Test; closure.py: exakter allgemeiner Relationsabschluss und Oberraumtest. absolut.py: unabhängige obere Rangschranke ohne Kopplungsfilter; small_tests.py: Hauptinstanzen.
- pureglue.py / pure_ref.py: zwei getrennte Umsetzungen des reinen Tests N0, 1512 Signaturen.
- external.py / allslots.py: zweite Darstellung über einen äußeren Rechtsraum der Dimension zwei, beliebig viele reine Slots. Kontrollrechnung für die hohen Signaturen unter dieser geometrischen Voraussetzung.
- m15code.cpp / m15lift.py: notwendige abstrakte dreidimensionale Kernsignaturen, danach derselbe Ebenentest; keine vollständige 74er-Hebung.
- probes.py, random_low.py: drei Gegenproben, explizite gemeinsame Normalenmodell-Rekonstruktion, Inaktivmodell mit tiefer Normalensumme, dünne Minorenzeugen. random_low.py enthält auch den gezielten Suchlauf, der ein altes Inaktivmodell für die Gegenprobe fand. Die optionalen Keil-/Kapazitätstests in glue.py und pureglue.py (keil.py, universe.py) sind bei allen Kernaussagen **abgeschaltet**.
- Die Dateien in input/ sind Opus' unveränderte Stichproben aus main 7357a995: erkundung/char2-allgemein/opus-14-3-h6-fall-zwei/ref/models_*.txt. Sie werden nicht für die vier universellen Ausschlüsse benutzt.
- Referenzen sind echte Ausgaben der ausgeführten Programme; m15code.txt enthält alle d-Signaturen und ihre Vielheiten. Keine Aussage über die Zahl tatsächlicher Faktorlisten.

Das ZIP enthält keine Lean-Beweise. Die vier H6-Schlüsse verwenden die oben im Bericht ausdrücklich übernommenen Rahmeneingänge; insbesondere OGL Lemma K ist nicht fremd gegengelesen.


Voller Wiederholungslauf: 143 s Wandzeit, CPU-Affinität 0,1; PYTHONSAFEPATH=1; rc=0, 11 Vergleiche identisch.
