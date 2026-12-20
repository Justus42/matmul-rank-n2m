# 21 vorgegebene binäre 5D-Fenster

Eingaben s0/s2 aus `erkundung/moonshots/3215-binaer/pruefer/` bei Commit
`69f0751b6d9e7e929c037684f2aa7431e739b126`. Bitreihenfolge wie im Vorbericht.
`u` hat 6 Bits, `v` 30 und `w` 45 nach dem Schnitt. Python 3.10+ und C++17.
Die acht vollständigen Ausschlüsse benötigen weder SciPy noch MILP.

## Exakte Reproduktion

```sh
python3 make.py
g++ -O3 -std=c++17 exact.cpp -o exact
for x in 0.7 2.12 2.3 2.5 2.6 0.4 0.3 0.8; do
  ./exact "$x.txt" 1000000 2001 > "$x.txt.log"
  grep 'complete 1' "$x.txt.log" || exit 1
done
python3 realize.py 0.7 2.12 2.3 2.5 2.6 0.4 0.3 0.8
python3 checkcuts.py
python3 summary.py
```

Der letzte Befehl muss für genau die acht oben genannten Fenster `True` in
der vorletzten Spalte ausgeben. Die vorhandenen *.quot/*.quot2 und kill.out
enthalten die gefundenen Quotienten; checkcuts.py rechnet ihre streng
überschrittenen Matrixränge und sichtbaren Zähler nach. Ihre Suche kann
mit `python3 kill.py <Fenster-ID>` wiederholt werden. Die Auswahl des
Quotienten darf dabei anders ausfallen.

`exact.out` dokumentiert den gemeinsamen Basislauf mit 20.000 Knoten
und höchstens 501 Vektoren je Fenster. Zusätzliche *.txt.log stammen aus
dem vertieften Lauf (1.000.000 Knoten, höchstens 2.001 Vektoren;
äußerer Zeitdeckel 90 Sekunden je Fenster). Leere Logs bedeuten
Zeitdeckel, nicht Nichtexistenz. Im Bericht wird dafür der Basislauf
angegeben. `witnesses.json` enthält den Nachtest des einen ursprünglichen
5sol-Vektors pro Fenster; `witnesses.py` reproduziert diesen Test.
Die optionale Datei getbudget.out dokumentiert nur eine Suchhilfe für
Belegungsvektoren; eine nicht gefundene Belegung hat keinerlei Belegwert.
`*.txt.sample` enthält, wo vorhanden, einen Nachweis der *Zähl*-Machbarkeit
für die neuen Rangbedingungen, nicht der Faktorisierung.
