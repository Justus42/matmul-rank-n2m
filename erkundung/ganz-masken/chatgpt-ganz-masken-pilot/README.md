# Ganz-Pilot
- `factors.json`: ganzzahlige 14er-Faktorliste mit Koordinatenordnung.
- `certificate.py`: unabhängiger vollständiger Test auf allen 400 Koeffizienten und Gegenproben; keine Zusatzpakete.
- `deficient.cpp`: binäre Restmodell-Volltests, C++17.
- `verify.py`: ursprüngliche Rückhebung des binären Zeugen.
- `signs.py`: optionaler Entdeckungsweg der Vorzeichen (OR-Tools CP-SAT); nicht Bestandteil der notwendigen Reproduktion. Die explizite Ganzzahl-Faktorliste ist davon unabhängig.
- `PYTHONSAFEPATH=1 sh run.sh`: vollständige Wiederholung inklusive n=8; voraussichtlich 3–4 min.
- `sh run.sh --quick`: alles außer n=8 (wenige Sekunden). Beide Ausgaben werden gegen Referenzdateien verglichen.
