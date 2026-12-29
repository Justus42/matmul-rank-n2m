# opus-omega-normalenquotient: Prüferordner

    sh run.sh

POSIX sh, Python 3 (nur Standardbibliothek, Start mit `-I -B` und explizitem lokalem Modulpfad). Keine Netzverbindung, kein Zufall. Zehn Ausgaben werden byteweise mit `ref/` verglichen; Rückgabecode 0 genau bei Gleichheit. Laufzeit seriell etwa 13 Minuten.

- `oq.py`: eigene Umsetzung des Normalen-Abschlusses (NR §2) für eine beliebige Liste von Referenzprodukten, gegeben durch ihre linken Paare (Y: (0,P), (P,0), (P,P); Ω: (p,q)). Der Schalter `FALSIFY` ist nur für `falsify.py` da und sonst aus.
- `omega111.py`: Tupel (1,1,1), π′ = 2, eine Y- und eine Ω-Referenz; Ω-Rahmen (1,2), Y-Punkt 1, 2, 3 (auf der Geraden) oder 4, alle Nullfarben.
- `absolute.py`: kopplungsfreie Rangprobe (ohne Relationsraum T).
- `plane.py`: Ebenenfall, Schlüssel nur in der Ebene der Ω-Referenz.
- `witness.py`: unabhängige Brute-Force-Rekonstruktion von Zeugen bei D_N = 6 (benutzt den Abschluss nur, um Kandidaten zu finden; die Prüfung probiert alle rechten Paare im gemeinsamen Raum F₂⁶).
- `yy_check.py`: Positivprobe; mit zwei Y-Referenzen muss die Tafel N6 des Normalen-Berichts herauskommen.
- `falsify.py`: absichtlich verfälschte Varianten (`free`: Ω-Rechten nicht gekoppelt; `yfix`: Ω durch Y ersetzt; `noblock`: Blockinjektivität weggelassen).

Die Referenzen sind echte Ausgaben der Programme. Keine Aussage über Faktorlisten oder Inaktivmodelle.
