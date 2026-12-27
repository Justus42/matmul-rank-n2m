# Nachlauf: gemeinsamer Rohrelationssatz

`PYTHONSAFEPATH=1 sh run.sh` aus dem ausgepackten Verzeichnis. Dokumentierter Vollnachlauf: `taskset -c 0,1 env PYTHONSAFEPATH=1 sh run.sh` (CPU-IDs bei Bedarf anpassen), 83 s, Code 0, alle Referenzen gleich. C++17-Compiler (GCC/Clang, `-march=native`), Python 3, POSIX-Shell und übliche Kommandozeilenwerkzeuge; keine Zusatzpakete und keine Netzverbindung. Höchstens zwei aktive Rechnungen.

## Programme

- `defect.h`, `affine.h`: die beiden neuen exakten, stark verkleinerten Zielkerntests. `price.cpp` überprüft sie zusätzlich im direkten vollen Produktraum und via D-Koeffizientenschnitt.
- `rmax.cpp`, `oldrestrict.cpp`, `tiny.cpp`: R3h-Kurzweg ab den früheren theta-drei-Registern, maximaler Y-Raum, gemeinsame Fehlerräume, schließlich nur 15 echte Signaturprüfungen.
- `qm_register.cpp`: übernommener Tafelgenerator aus `antigravity-m15-qm/src/qm_linear6.cpp`, ausschließlich um Ausgaben erweitert. Quellenhash: `ref/sources.txt` bzw. `source-checksums.txt`. Keine Eingriff in den Filter. `maximal.cpp`, `lineprice.cpp`, `planeprice.cpp`, `qm_price.cpp`: Kontrolle der analytischen Preisbedingungen und Transfer auf die Qm-Zeilen. Die Herleitungen stehen im Bericht; die fehlende generische Injektivität oder ein zu niedriger Kapazitätspreis werden nicht ignoriert.
- `cut11.cpp`, `lift11.cpp`: zwei zusätzliche Reste Nr.11 B*=26. Die volle gemeinsame Schnittwahl bleibt erhalten, auch bei gleicher vergrößerter Y-Basis. `ref/lift11.txt` enthält die vollständigen 29976 verbleibenden **Oberraummodelle** mit numerischen Schnitt-, Ausnahmeort- und Polynomvertreterdaten, nicht Faktoren eines 74ers.
- `controls.cpp`, `independent.py`: drei ausdrückliche Gegenbeispiele gegen falsche Verstärkungen, unabhängiger GF(16)-Koeffizienten- und binärer Spannprüfer, unabhängige Brute-Force-Aufzählung aller 4096 affinen Modelle, GF(2^64)-Irreduzibilität.
- `summary.py`: kontrolliert die genannten Registerabdeckungen und Ergebnisse. Das Skript vergleicht sämtliche Referenzausgaben. Der temporäre vollständige Cut-Output wird zur Prüfung des Lifttests benutzt; in der Cut-Referenz stehen die exakten Zählungen und die erste positive Wahl pro Eingangsmarkierung. Der ganze überlebende Liftdatensatz wird byteweise verglichen.

Zahlenregister sind aus dem gepinnten Repo, keine fremden Berichte oder `CLAUDE.md` sind enthalten. Die Aussage für R3h bei m'=14 mit altem Projektionspreis bleibt als Eingang getrennt; der neue Preis allein schließt dort keinen weiteren Zweig aus. Keine Repo-Änderung, kein Lean-Lauf.
