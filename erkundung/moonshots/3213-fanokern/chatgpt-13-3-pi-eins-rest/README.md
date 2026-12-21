Pruefer zu chatgpt-13-3-pi-eins-rest.md.

./run.sh fuehrt die markierten Fano-Schnitte, die kleinen rechten Quotienten sowie die Block- und Querrechnungen aus. Python 3, g++ (C++17/unsigned __int128) oder ein entsprechender Clang genuegen. Kein externer Solver. JOBS steuert die parallelen Gruppen. Die grossen Fano-Gruppen benoetigen je nach Maschine mehrere Minuten. belege/ enthaelt die getrennten Originalausgaben, damit man die Resultate lesen kann ohne neu zu rechnen.

Die Dateien localblock.py, overlap_outer.py und overlap_span.py sind mitgelieferte Hilfs-/Zwischenstufen. Der Hauptlauf nutzt die schaerfere zusammengefasste Endfassung overlap_cside.py. Die kleinen Quotientenausgaben mit "voll" beziehen sich ausschliesslich auf den Quotienten; sie sind keine Brent-Zertifikate der Breite 13. Die Felder "aktiv" und "voll" in den vollen markierten Tests sind null.
