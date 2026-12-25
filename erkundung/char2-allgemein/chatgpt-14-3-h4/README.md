# chatgpt-14-3-h4 – Prüfer

Aufruf: `PYTHONSAFEPATH=1 sh run.sh`, aus beliebigem Arbeitsverzeichnis.
Python 3 und C++17 (c++/g++), keine externen Pakete. CXX kann gesetzt werden.
Nur temporäre Dateien werden beschrieben, Referenzen sind unveränderlich.
Laufzeit auf dem Arbeitssystem 22,6 s; einzelner CPU-Kern.

- structural.py: Innenargumente, Fano-Relation, Griesmer-Preis, Keiltypen, Gegenproben.
- cheap.cpp / cheap_filter.py: gemeinsame billige K-Punkt- und Labelmasken.
- trans.py: Breitenarithmetik und Kreuzkanalfilter.
- dp.py / dp_more.py / dp_filter.py: lokale Punktlabelmasken bei null oder einer zusätzlichen reinen Rechtsrelation; höhere Rechtslücken permissiv.
- explore.py / keil.py: Kontrahierte Paketwerte und labelkorrigierter Keiltest.
- final_filter.py: gemeinsame Restmasken, All-billig-Kontrolllauf.
- ref/repo-blobs.txt: Git-Blob-Prüfsummen der gelesenen Quellen am main-Commit f594c4b4dafe0310d9830a933b9a2e7a2d3ee6f1, kein Quelltext des Repos im Archiv.
- ref/rest.jsonl und ref/rest-allcheap.jsonl: exakte Referenzregister dieser Filter. Jede Maske ist eine notwendige Bedingung, kein vollständiger Datensatz.

Ein JSONL-Eintrag hat die Form
`[P,Q,"bin",beta,w,typ,t,"hexmaske"]`
bzw.
`[P,Q,"nonbin",beta,w,typ,t,gamma_name,delta1,delta2,hmin,hmax,"hexmaske"]`.
beta, w, typ, t sind je drei ordnungstreue Farbwerte. Transversaltypen
0=(0,0), 1=(1,0), 2=(0,1), 3=(1,1), 4=(1,2), 1/2 als unabhängige Basisrichtungen.
P=1 und Q=1 oder 2 sind die normierten Paketpunkte. Farbtabellen kanonisch sortiert.
`gamma_name` bzw. die δ-Bitmasken entsprechen keil.py. Ein Bit i der Maske bezeichnet
den i-ten Schlüssel in keil.allkeys(): geordnete unterschiedliche p,q=1…7,
dann t0,t1=0…3 in lexikographischer Reihenfolge, ohne (0,0), die dritte Farbe XOR.
Jede Maske zählt höchstens die Summe der Labelränge der 42 linken Matrizen.

Die drei Gegenproben liegen in structural.py. Der absichtliche Falschtest
`structural.py --falsified` soll einen AssertionError auslösen.
Der Gesamtlauf kontrolliert dies, vergleicht sämtliche Referenztexte und Register
und endet mit Code 0.
