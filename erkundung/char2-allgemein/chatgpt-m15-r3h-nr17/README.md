# Nachlauf: chatgpt-m15-r3h-nr17

Aus dem ausgepackten Ordner: `PYTHONSAFEPATH=1 sh run.sh`.
Für den dokumentierten Zwei-Kern-Lauf: `taskset -c 0,1 env PYTHONSAFEPATH=1 sh run.sh` (CPU-IDs bei Bedarf anpassen). C++17-Compiler (GCC/Clang, `-march=native`), Python 3, POSIX-Shell und übliche Kommandozeilenwerkzeuge; keine Zusatzpakete, kein Internet. `run.sh` startet höchstens zwei Rechnungen gleichzeitig. Temporäre Dateien werden automatisch entfernt.

- `input/`: sechs unveränderte numerische R3h-Register; Eingangs-SHA256 und Git-Blob-Prüfsummen in `ref/`.
- `cuts.cpp`: vollständige beiden vollbreiten Nr.-17-Register mit der gemeinsamen Kodimensions- und Ausnahmezahlwahl. Der Rohoutput enthält sämtliche positiven Produktbasiswahlen; die Referenz vergleicht pro Markierung die exakten Gesamtzahlen und die erste positive Wahl. Kein CAP.
- `exact.cpp`: drei gemeinsame I-Farben mit vollständiger direkter Teilraumaufzählung an bis zu drei gewöhnlichen Punkten; sämtliche vollbreiten Nr.-17-Markierungen negativ. Kein CAP.
- `rawcolors.cpp`: gesamte gemeinsame Rohrelationsliste, direkte Farben und gekoppelte Signaturprüfung, für Nr.17 r14 (höchstens zwei lokale Verlustorte) und Nr.11 B26. Bei Nr.11 zwei Status-2-Zeilen: Suchgrenze, **kein Ausschluss**. Status 1: positive Oberraumwahl; Status 0: vollständig negativer Test.
- `rawnear.cpp`: zusätzliche vorsichtige Lockerung bei drei Verlustorten. Zwei positive Modelle, **keine Faktorliste**. Die KEEP-Zeilen enthalten die vollständigen gewählten Muster, Supportmasken und Farbraummasken an den fixierten Punkten.
- `audit.py`: unabhängige lokale Koeffizientenrekonstruktion via F16, Rohkern und Erreichbarkeitsregister, separate Aufzählung der direkten Farbräume, positives Signaturmodell via F256 und absichtliche Verfälschungen, Irreduzibilität des Modulus für GF(2^64).
- `summary.py`: Prüfung der Abdeckung und der Statusauswertung. Jeder vollständige Nachlauf vergleicht die Referenzen byteweise. Die Stelle beim 14er bleibt relativ zu den übernommenen Eingängen; der Bericht grenzt den Projektionspreis ab.

Die ursprünglichen Berichte wurden nicht kopiert und das Repository nicht geändert.
