# Dualer Defektkern – Reproduktion

Start: `sh run.sh` (POSIX, Python3, g++ −std=c++17). Temporäre Arbeitskopie, keine Netzverbindung, keine Repo-Änderung. PYTHONSAFEPATH/PYTHONPATH werden für lokale Importe im Skript entfernt. Referenzen werden mit cmp bytegenau verglichen.

* `catalogue.py`, `core.py`, `ledger.py`: Brent, sämtliche 63 linken Fasern, Schnitte und Rangbilanz; Gegenprobe 79er.
* `price.py`: kompletter kleiner Unterraumtest und scharfer 19er; `shapes.py`: Blockgrößenbilanz, Gegenprobe ohne χ.
* `duals.py`, `prepare.py`, `lift.cpp`: gemeinsame DK-Kernwahl in normierten Zwei-Y-Lagen; vollständige Unterraumaufzählung bis q=3, Mindestkapazität 5.
* `verify.py`, `quotprice.py`: unabhängige Python-Nachrechnung der sechs kleinen Kernmodelle, mit allen lokalen Produktlösungen.
* `joint_core.py`, `pointjoin.py`, `closure.py`, `glue.py`, `normal.py`: gemeinsamer Normalenabschluss inklusive neuem Punktfunktional; closure aus dem vorigen x.3-V-Paket übernommen und um Startrelationen ergänzt.

Alle Bitmasken sind niederwertig zuerst; in den Fano-Kernprogrammen 1,2,4 sind die drei Basisrichtungen. Soweit im Faserprogramm x,y gegenüber den Originaldaten vertauscht sind, dient dies der τ-Konvention; catalogue.brent prüft das ursprüngliche Format separat.

Daten aus Justus42/matmul-rank-n2m, Commit ecd8f453e0fe3c0d22ad4b6adddc90cfa220a0ab: `erkundung/char2-allgemein/chatgpt-guan-transfer/pappus79.json`; `erkundung/katalog-export/bausteine/3x2x17-r84-gf2-terms17.json`, `.../3x2x18-r89-gf2-binaryTerms18.json`; `verfahren/3x2x7-r35-hk71.json`, `verfahren/3x2x8-r40-hk71.json`. Eingaben sind echte Faktordaten, keine externen Profilregister. Die Kernzeuge sind dagegen abstrahierte Bildraummodelle, keine konkreten Faktorfamilien.
