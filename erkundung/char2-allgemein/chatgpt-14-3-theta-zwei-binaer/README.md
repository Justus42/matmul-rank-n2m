# Prüfer 14.3, binäre Theta-zwei/drei-Register

Lesestand 7b3f1fbd4155b21fd5a2b7051f1941373e18584e. Start: sh run.sh.
Benötigt Python3 (Standardbibliothek), C++17-Compiler und sha256sum,
POSIX-Werkzeuge sort/cmp. Kein Netzwerk. Voller Lauf mit gesetztem
PYTHONSAFEPATH auf zwei Kernen: 73 Sekunden, Code 0.

input/: unveränderte maschinenlesbare Register aus den vorigen eigenen
Berichten, byteweise mit dem genannten Repo-Stand verglichen.
ref/: SHA-256, Git-Blob-SHA, Ausgaben, sortierte terminale Graphzertifikate,
leere Restregister, Referenzen der absichtlichen Verfälschungen, voller Lauf.
src/: Vorbereitung, Hauptenumerator, zweite lokale Enumeration,
expliziter Graphprodukttest, Leereprüfung. work/ wird allein vom Lauf erzeugt.

Die Zertifikate sind notwendige untere K-Räume, keine Brent-Faktorlisten.
Jede cert-Zeile: theta, Anzahl Ω, drei Farbdimensionen, Anzahl der
Klassentupel, deren gepackte Werte (zwei Bits je Farbe), drei Graphen
(je vier 64-Bit-Anwesenheitsmasken von Tensoren nach Label), B'-Obergrenze,
Anzahl kompatibler K-Ω. Graphdaten können mehrfach vorkommen.
Der Hauptlauf (0) und unbeschnittene Lauf (3) vergleichen sämtliche
sortierte Zertifikate. Modi 1 bzw. 2 lassen den Punktpreis bzw.
die gemeinsame K-Kopplung fort. Die Leereprüfung muss dort Code 7 liefern.
