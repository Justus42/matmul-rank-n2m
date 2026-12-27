# Prüfer: Transporterbündel und Polpreis

Zu chatgpt-f2-transporterbuedel-pole.md, Lesestand c1fa6e2d502e9808d236f6b54e8c0b2e9a81f53f.

- `PYTHONSAFEPATH=1 sh run.sh`: Hauptregister, Einpunkt-Sonderregister und Zusatzkontrollen, je mit Referenzvergleich. Python 3 (Standardbibliothek) und C++17 benötigt. Höchstens zwei parallel laufende Prozesse.
- `sh run-main.sh`: nur Hauptregister (Bündel, Pol, Fano, Zweiermatrixebenen, Diagonal- und Qm-Lift).
- `sh run-exceptional.sh`: nur bedingtes Einpunktregister (§5).
- `sh run-audits.sh`: kleine Zusatzkontrollen, einschließlich Polarpreis und kanonischer Einpunktform.
- `ref/diag-y{1,2,3}.jsonl`: vollständige restliche Markierungen im Diagonalzweig; keine Faktorliste.
- `ref/qm-rest.jsonl`: 34 Modelle vor dem gesonderten Polarrangschluss, davon zwei Rang-eins-Modelle danach.
- `ref/exceptional*-rest.jsonl`: alle Ausnahmezeilen samt Testergebnis, nicht etwa überlebende Modelllisten.
- `ref/sources.txt`: gepinnte Git-Blob-Referenzen.

Alle Prüfungen sind exakt über F₂ bzw. als beschränktgradige GF256-Polynomauswertung; die JSONL-Register werden als kanonische Multimengen verglichen. Sicherheitskappen sind im Code vorhanden und bei der Referenzrechnung nicht erreicht. Die optionalen Überlappungspreis-Erkundungen (diag_price.py, zwei ref-Logs) werden nicht als Ausschluss benutzt und gehören nicht zum Hauptlauf.

Die Programme prüfen notwendige lokale Modelle nach den im Bericht angegebenen Prosa-Reduktionen. Sie sind keine vollständige Brentsuche über die Originalfaktoren. Kein Lean.
