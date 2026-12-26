# 14.3 H5 θ=2 — gesättigter Inaktivraum

`PYTHONSAFEPATH=1 sh run.sh` (POSIX sh, Python 3, C++17, cmp, sha256sum). Kein Netz und kein Lean nötig. Der Lauf benutzt höchstens einen Rechenprozess gleichzeitig; er vergleicht sämtliche erzeugten Ausgaben und Register byteweise. Die Eingaben/Referenzen bleiben unverändert.

- `input/pilot-u*.jsonl`: exakt die drei Auftragsregister (Git-Blob-Hashes in `ref/repo-blobs.txt`).
- `src/relations.cpp`: Orientierung der einzigen Gruppenrelation (9,10,11), rohe Kreuzrangprüfung im formalen Rechtsquotienten.
- `src/saturation.py`: alle ergänzten Orientierungen, sämtliche binären Koeffizientenquotienten und Rohkernel-Lifts (auch k=1), exakte Zählung und Farbdirektheit.
- `src/quotient.py`: gleichzeitiger Brent-Test auf der rohen Breite eins bzw. zwei nach dem gesamten Inaktivrechtsspann. `ref/rest-u*.jsonl` ist nur das Zwischenregister nach diesem Test.
- `src/outer.py`: alle Breite-eins-Zeugen, Koeffizientenschnitt d=4.
- `src/five.py`: d=5, alle 24 Eingabezweige einzeln, die tatsächlichen Gruppenbilder, sieben KM-Bedingungen und gemeinsame Keilkoeffizienten.
- `src/final.py`: Abgleich der Endregister ohne Überspringen ungesättigter Zweige. `ref/final-u*.jsonl` ist das Endregister (Originalzeilen, Original-Zweigformat; alle verbleibenden Zweige ungesättigt).
- `src/independent.py`: getrennte Niederbit-Elimination, explizite Gruppenrelationen der Modelle, eigener Tensorproduktcode für die 24 Quotientenzeugen, direkter KM-Kontrollzeuge, unabhängige vollständige Orientierungsauswertung; absichtlich falsche Rangbehauptung muss Rückgabecode 1 liefern.
- `check.py`, `common.py`, `uone.py`, `plane.py`, `rest.py`: übernommene eigene Hilfsprogramme der Vorgängerberichte, Blob-identisch. Kein fremder Bericht und kein CLAUDE.md enthalten.

Alle logischen Ausschlüsse sind notwendige Bedingungen unter den im Bericht genannten Eingängen. PASS in einem Zwischenregister bedeutet keine Faktorliste einer Matrixmultiplikation. Kein Suchlimit oder Zufallsfilter.

Vollständiger Referenzlauf: 128.90 Sekunden, Rückgabecode 0.
