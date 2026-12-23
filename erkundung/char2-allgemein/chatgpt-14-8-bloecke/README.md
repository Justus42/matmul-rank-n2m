# Prüfer zum gemeinsamen Paar-/Dreierlift (14.8)

Lesestand: 8423b7812389cdb972f0831ce868e80937c53e70, Justus42/matmul-rank-n2m, main.

Reproduktion: PYTHONSAFEPATH=1 sh run.sh (POSIX-sh, Python 3, C++17 mit unsigned __int128). Der Prüfer erzeugt das Register in einem temporären Verzeichnis neu und vergleicht seine Ausgabe mit ref.txt. search.py und check.cpp sind aus dem vorherigen Repo-Bericht chatgpt-14-8-rest/ übernommen. Alle übrigen Programme sind neu. Die Kontrolle global --control setzt nur die punktübergreifende Gleichheit der gemeinsamen Labelverschiebung aus; sie lässt den dritten Vertreter wieder durch. Diese Kontrolle ist keine Tensorzerlegung.

Optionale Prüfung ohne die letzte Bahnreduktion (wesentlich langsamer): In einem eigenen leeren Arbeitsverzeichnis die Programme kopieren und nacheinander python3 search.py, c++ -O3 -std=c++17 check.cpp -o check, ./check, python3 reduce.py, c++ -O3 -std=c++17 global.cpp -o global, ./global --full ausführen. Die Standardprüfung verwendet dagegen alle 61 Schlüssel für die lokale Auswahl und die drei exakten Bahnvertreter für die globale Hebung.
