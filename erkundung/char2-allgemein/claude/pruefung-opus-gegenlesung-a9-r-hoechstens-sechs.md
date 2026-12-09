Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `opus-gegenlesung-a9-r-hoechstens-sechs.md` (Pull Request 842)

Gegenlesung von `chatgpt-a9-r-hoechstens-sechs.md` durch Opus 5.5 in Claude Code zum Auftrag `auftrag-opus-gegenlesung-a9-r-hoechstens-sechs.md`. SHA-256 beginnt mit `cceb98eb75264ba4`. Gelesen: Zusammenfassung im Chat. Das Skript `rs6.py` aus dem Anhang hat der Chat neu ausgeführt (`python3 -I rs6.py 1`); die Rohausgabe stimmt zeilengleich.

## Ergebnis

**übernommen (Quelle)** —
1. **Alle fünf Kontrollpunkte tragen;** RS2, RS3 stützen sich auf LR10, nicht nachgeprüft.
2. RS1 von Hand nachgerechnet (Charakteristik 2 zweimal: a₀ = 1 und Wegheben von a_i·b). RS6 trägt auch ohne FE und ohne [a_L] ≠ Q, Q darf Fernpunkt sein; Minimalität unnötig: je höchstens vier konkurrente Paarzeilen sind unabhängig.
3. **Verschärfung zu RS7:** Bei dim C_Δ ≥ 3 gibt es zu jedem Punktpaar P, Q eine Relation mit gleichen Kompensationspolynomen. Fehlender Satz für (6,3,1) schärfer: der Fall mit allen drei g_H ≠ 0, Unterfall g_E = 0 getrennt.
4. Rechenblock: 10 000 Proben mit vier konkurrenten Geraden über GF(4), GF(8) alle mit Rang 4; Gegenproben wie erwartet.

## Einordnung

**hergeleitet (Prosa)** — Die lineare Grundlage für r ≤ 6 ist gegengelesen. Punkt 3 bestätigt, dass ohne Einheitsrelation ein neues Werkzeug nötig ist; ChatGPTs Folgearbeit (`chatgpt-a9-sechs-drei-eins.md`) trennt Einheits- und Nichteinheitsfälle genau so.

**offen** — wie dort.
