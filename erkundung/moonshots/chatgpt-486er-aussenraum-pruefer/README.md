# Reproduktion der exakten linearen Tests
Die .dat-Dateien sind Text und enthalten als erste 486 Zeilen je eine linke (6 Koeffizienten) und rechte Form (198 Koeffizienten) über F3. Die Formulare sind aus der Satz-A-Vervollständigung im Vorbericht #1626 erzeugt. Die nachfolgenden Daten geben Löschmuster und Relationen an. Die Vollständigkeit der Musterlisten separat nach §2 des Berichts prüfen.

Mit GNU C++ auf Linux, z.B.:
```sh
for x in sieben acht neun neun-fein aussen-ebenen aussen-gruppen aussen-lifte aussen-liftpruefung; do
  g++ -O3 -std=c++17 "$x.cc" -o "$x" || exit 1
done
./sieben < sieben.dat
./acht < acht.dat
./neun < neun.dat
./neun-fein < neun-fein.dat
./aussen-ebenen < aussen.dat > ebenen-output.dat
./aussen-gruppen < ebenen-output.dat
./aussen-lifte < aussen.dat > lifte-output.dat
./aussen-liftpruefung < lifte-output.dat
```
Erwartet: sieben je eine Sechserclique, aber kein gemeinsames Label; acht null Überlebende; neun zwölf im Paartest (neun eigentliche Zweirelationsfälle und drei schwächere Schnitte des einzigen Dreirelationsfalls), neun-fein verwirft alle zwölf; aussen-ebenen 97 nichtleere Bilder und Gesamtrang 6; aussen-gruppen 163 Vierer-Differenzräume, kein komplementäres Paar; aussen-liftpruefung sechs Dreier, null Vierer. Die folgende Zusatzprüfung nimmt die Ausgabezeilen des letzten Prüfers und testet auch Wiederholungen eines Tripels. Die isolierten Überschriftzahlen oben sind keine eigenständige globale Ranguntergrenze.

Zusatzaudit: `./aussen-liftpruefung < lifte-output.dat | python3 tripelpaare.py`.
