# QP-Rest: Prüfer

Aus jedem Verzeichnis mit `sh run.sh`, C++17 und Python 3 (Standardbibliothek). Keine Netzverbindung, keine Solver, kein Zufall. Zwei Hintergrundprozesse, Python isoliert mit `-I`. Das Skript vergleicht den alten Opus-Registerchecksum und die vollständige neue Liste aller Entscheidungen mit den Referenzen; die unabhängige Python-Nachrechnung benutzt die rohen Typformeln.

`src/qp.cpp`: Modell-/Formgenerator und Rangvorfilter adaptiert aus Opus' qpf.cpp (Lesestand im Bericht, ursprünglicher Code-Hash in ref/repo-sha256.txt); neu sind Coord, Force, CS, Search und die Ausgabe. Die Modelle sowie rank.sum/rest.cksum sind Eingangsreferenzen, keine fremden Prosa-Berichte. ref/new.txt ist die eigene volle Entscheidungsliste, ref/new.sum ihre Tafel. Weitere ref-Dateien enthalten die sechs unabhängigen Stichproben und die zwei Gegenproben. Der Code 7 der absichtlich verfälschten Probe ist erwünscht; das Gesamtskript endet bei bestandenem Vergleich mit Code 0.

Beleggrenze: Die Aufzählung der Formklassen modulo Symmetrie ist übernommen; der genaue Opus-Restregisterchecksum wird reproduziert. Das neue χ=1-Vertreterproblem wird vollständig geprüft. Keine Aussage über andere Profile oder über die Gültigkeit ungegengelesener Eingänge.
