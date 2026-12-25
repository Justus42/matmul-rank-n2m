# m15 u=3: Prüfer

Aufruf von beliebigem Ort: `sh run.sh`, C++17 und Python 3 (Standardbibliothek, kein Netzwerk, kein Solver, kein Zufall). Zwei Prozesse pro Hauptrechenphase. `PYTHONSAFEPATH=1` wird gesetzt; Python zusätzlich mit `-I`. Die zwei absichtlich verfälschten Bedingungen müssen jeweils Code 7 liefern. Der gesamte Lauf endet bei allen übereinstimmenden Referenzen mit Code 0.

`src/u3.cpp`: Volltest der zwölf σ=0-Modelle. `src/p2.cpp`: vollständige Formpaar-Normalform und Ranghistogramme. `src/rank1.cpp`: straffe gemeinsame Rohreferenzwahl; die Sicherheitsgrenze von 2 Mio. Knoten wird in keinem Referenzmodell erreicht. `check/`: unabhängige Rohrechnungen, direkter Symmetrieabgleich aller 30 B*=28-Modelle, kombinatorische Kontrollzählung und Gegenproben. `ref/`: unveränderte Eingangsregister und eigene Referenzen, genaue Einzelentscheidungen, SHA256 der gelesenen Repo-Dateien. Die C++-Grundgeneratoren stammen aus den früheren qmerk/qpf-Prüfern; die neuen Algorithmen sind im Bericht ausgeschrieben. Keine Fremdberichte im ZIP.

Geltung: unter den übernommenen Eingängen, ausschließlich u=3, ε=0, dim K₀=1. Keine Aussage über andere Profile, keine Lean-Übertragung.
