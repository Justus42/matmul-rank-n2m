Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `opus-gegenlesung-a9-teilkollisionen.md` (PR #861)

Gegenlesung von `chatgpt-a9-teilkollisionen.md` durch Opus in Claude Code zum Auftrag `auftrag-opus-gegenlesung-a9-teilkollisionen.md`. Gelesen am PR-Kopf `cf30ec2`: Tabelle, Bilanz, Anhänge.

## Nachrechnung

**gerechnet (Programm)** — `tccheck.py 5 1 2` und `witness.py` aus Anhang A unverändert neu ausgeführt: Ausgaben gleich Anhang B (bis auf eine Leerzeile und Zeitangaben).

## Ergebnis

**übernommen (Quelle)** —
1. TC1 trägt (alle acht Zeugenzeilen nachgezählt); TC2 trägt mit Präzisierung (nichtnullig auf jeder an diesem Zentrum sichtbaren Kante); bei K₄−e mit Blatt an A nur (5), (6).
2. TC3 trägt mit Ergänzung: Zwei Varianten der Viererkomponente führen auf die Vollkollision (drei häufige Werte); die vier Signaturen kommen nur aus AD oder BD beidseitig unsichtbar oder der Teilkomponente ABC.
3. TC4 trägt, Bezeichnung σ, σ′ statt v, w im ersten Absatz. Neu: Lagefilter, bei K₂ und K₃ bleibt von der Signatur (4) nur β = v mit (a,b,c,f) = (2,1,1,0); die Ausnahmekanten teilen keinen Knoten.
4. Rechnung: alle Parameterverteilungen der vier Formen über GF(2^16) und vollständig über GF(2^5)/GF(2^6) geben genau die Signaturlisten von TC. Grenzen: Zufallsrichtungen, ohne Skalenkopplung und globale Bedingungen an k.
5. Offengelegt: `PROTOKOLL.md` nicht geöffnet (Auftrag mit Positivliste).

## Einordnung

**hergeleitet (Prosa)** — TC1 bis TC4 sind von zwei Familien gelesen. Damit trägt auch der Ausschluss von K₄−e mit Blatt an C in `chatgpt-a9-k4e-blatt-c.md`, soweit BC1/BC2 tragen (Gegenlesung beauftragt).
