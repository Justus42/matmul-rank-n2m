# Prüfer chatgpt-m15-theta-drei

Aufruf: `PYTHONSAFEPATH=1 sh run.sh`, auch von einem anderen Verzeichnis.
Benötigt Python 3 (Standardbibliothek) und C++17-Compiler `c++`, keine Netzverbindung.
Voller Referenzlauf ~63 Sekunden; temporäre Builddateien werden entfernt.
Die Dateien unter ref/ sind die vollständigen Ausgaben der einzelnen Stufen.
Der abschließende Referenzvergleich prüft die sortierten Zeilenmengen durch SHA256
und den Modulprüfer zeichengenau. Die beiden Kontrollvarianten u=4 und u=5 sind
Teil des Laufs und lassen positive entspannte Modelle stehen.
Keine vollständige Faktorsuche; alle Ausschlüsse gelten nur über die im Bericht
hergeleiteten und übernommenen notwendigen Bedingungen.
