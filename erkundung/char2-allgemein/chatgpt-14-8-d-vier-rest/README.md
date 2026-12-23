# Dot – 14.8, (2,2,3)

Lesestand 38531432c8c7bd04158cecd5fb3e0ea9f5bc780b (#2024).

```
PYTHONSAFEPATH=1 sh run.sh
```

Benötigt Python 3 (Standardbibliothek) und einen C++17-Compiler (`c++`). Alle neuen Register werden in einem temporären Verzeichnis erzeugt; am Ende werden alle Läufe gegen `ref/` verglichen. Kein Zugriff auf das Repo während des Laufs. Die zwei Eingaberegister `h6/h6-filter.tsv`, `h7/f4-high.txt` stammen unverändert aus `erkundung/char2-allgemein/chatgpt-14-8-d-vier/register/` am oben genannten Lesestand. Sie werden als notwendige Eingänge übernommen, nicht hier neu erzeugt. SHA-256 siehe `INPUTS.sha256` und Bericht.

Reihenfolge: h6 (echter Zusatzblock, Punktpreis, gemeinsame Farbauswahl auch mit verborgenem dritten U-Schlüssel); h7 (D3-Relation, projektive Diagnosen, Rank-two-Y-Pencil und 19er-Lift, Rank-one-Y-Pencil mit L·T+P·k und endgültige lokale Farbtests). `rank1-color-check.cpp` wiederholt den letzten Test ohne Reduktion der Schlüsselbasis auf zwingende Gruppen. Die kompakten Register und vollständigen Texte der Referenzausgaben liegen in `ref/`. Die Programme sind deterministisch, keine Zufallsfilter, kein externer Solver.
