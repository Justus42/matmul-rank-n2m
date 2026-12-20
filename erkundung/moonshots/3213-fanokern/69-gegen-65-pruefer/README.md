# Reproduktion (Python 3.10+, C++17, keine externen Pakete)

Von hier aus ausführen:

```sh
python3 mix.py | tee whole.out
python3 choose.py
g++ -O3 -std=c++17 whole-input.cpp -o whole-input
./whole-input < whole-input.txt | tee whole-input.out

python3 pool.py | tee pool.out
python3 makecases.py
g++ -O3 -std=c++17 test.cpp -o test
./test < cases.txt > tested.out
python3 make2.py
g++ -O3 -std=c++17 test2.cpp -o test2
./test2 < cases2.txt > tested2.out
python3 recover.py
```

Die C++-Tests verwenden unsigned __int128 (GCC oder Clang). Die beiden
genannten Fallgeneratoren erzeugen die temporären Eingabedateien und
die Indizes für eine mögliche Rekonstruktion. Wenn keiner der Tests
HIT meldet, erzeugt recover.py kein Zertifikat.

whole.out: exakte Beitragsumschaltung; whole-input.out: exakte Wahl ganzer
Produktfaser-Räume. Die neun Zeilen der exakten Suche müssen 'complete'
melden. pool.out: exakte Kataloge der +1-Cosets. tested.out und tested2.out:
Fall-ID, Zahl getesteter Annullator-Einschränkungen, kleinste fehlende
Zieldimension. +2 und die Annullatorauswahl bei +1/+2 sind absichtlich
begrenzt; kein Ausschluss des ganzen gemeinsamen Produktraums.

in69.json und in65.txt sind die unveränderten Repo-Eingaben. In Python
werden Koordinaten vom niederwertigsten Bit an zeilenweise gepackt.
