# Prüfer: H4 Klebung

Lesestand: b260f92e0e4faeac82b2c11fdc6b2449902f419e (main). Der Bericht steht separat als chatgpt-14-3-h4-klebung.md.

`PYTHONSAFEPATH=1 sh run.sh` (POSIX sh, Python 3, C++17, GNU/übliche sha256sum und diff). Der Lauf nutzt höchstens zwei Kerne und keine zusätzlichen Pakete oder Netzzugriffe. Eingaben aus dem eigenen Vorgängerbericht und Prüfsummen in input/ bzw. ref/. Keine fremden Berichtstexte.

- Neuner: scalarplus.cpp, slotforced.py, joint.cpp/h, rawlift.h, controls.py
- Asymmetrische Achter: smallplus.cpp, asymforced.py, asymfilter.cpp, asymjoint.h
- Weitere Achter / Siebener: symimage.cpp, rawblock.h, symfilter.cpp/h
- Zuordnung und Restregister: symshapes.py, assemble.py

Die Suchgrenzen werden als CAP im Rest behalten. Der Neuner hat keine CAP. Der asymmetrische Achter hat im Rest sowohl CAP (1) als auch Bildlösungen (2). Die normalisierte Datei ref/asym-code-rest.txt hat eine Wahl je Zeile (Graph-ID, Slotindex, γ, Kennzeichen, ν, Lc). Die ursprüngliche C++-Ausgabe verwendet einen literalen Trenner; assemble.py normalisiert und vergleicht sie.

Ref/ (klein geschrieben: ref/) enthält die Referenzen und exakten verbliebenen Auswahlzweige bzw. qregister-Zeilen. Die reduzierte Liste sym9reg.txt gibt die beiden kleinsten Koeffizientenmuster. image-models.txt enthält jede einzelne im Neuner getestete gelabelte Anordnung. Der letzte Ausgabesatz muss „Referenzvergleich: identisch“ lauten. Die Ergebnisse setzen die in der gesonderten MD genannten übernommenen Aussagen voraus.
