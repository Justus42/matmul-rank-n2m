# Prüfer H4 nichtbinär

POSIX: `PYTHONSAFEPATH=1 sh run.sh` (zwei Kerne, gemessen 73 s, Code 0).
`FULL=1 sh run.sh` prüft zusätzlich sämtliche früheren LIMIT-Fälle erneut (C++-Phase des vorbereitenden Laufs 282 s). Standardlauf rechnet alle tragenden Ausschlüsse und einen absichtlich begrenzten Vergleichsfall neu; ausgelassene LIMIT-Fälle werden konservativ offen geführt. Referenzvergleich erfolgt auf den neu erstellten Registern und den tatsächlichen neu gerechneten Rohsuchfällen. Keine externe Bibliothek.

Input: nur die 1040 nichtbinären Zeilen des H4-Registers am festgelegten Lesestand, in Originalreihenfolge. Alle Maskenindizes sind 0-basiert in dieser Teilfolge. Schlüsselliste in pilot.py: p,q=1..7, p≠q, danach t0,t1=0..3, ohne (0,0), t2=t0 XOR t1.

`ref/rest.jsonl`: [Index, Eingangszeile].
`ref/rest-branches.jsonl`: [Index, [h, Koeffiziententyp, k, Schlüssel-IDs, W_f-Basen, Orbit-ID oder null, Ergebnis, nicht ausgeschöpfte Rohmodell-IDs, omega_L] je Auswahl]. W_f-Basen: int-Bitvektoren, drei A-Koordinaten zu je dim H Bits, niederwertig zuerst. Für k>0 wurde keine volle Kernhebung behauptet.

`ref/pilot-full.out`: alle 778 begrenzten Rohsuchläufe. `ref/decisive-ids.txt`: alle 145 OUT-Fälle plus ein LIMIT-Kontrollfall. `ref/recheck.out`: exakt die Referenz für diesen Standardprüfer. `ref/equal-python.out` und `ref/equal-python-models.jsonl`: unabhängiger Python-Lauf der beiden gleichpunktigen Vertreter; optional nach dem Standardlauf mit `python3 src/orbits.py` wiederholbar. Ausgangs- und Zwischenregister werden über SHA256 identifiziert.

`independent.py --false` muss einzeln mit Rückgabecode 1 fehlschlagen. Das ist die absichtlich verfälschte Mindestzahl aktiver Produkte, kein Fehler des Gesamtprüfers.
