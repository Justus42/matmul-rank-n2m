Außerhalb der Stufen, ungeprüft, kein Status.

# Fernschuss: ein Spaltenlemma für ⟨3,2,m⟩ (Auftrag an ChatGPT, neues Fenster)

Repo: https://github.com/Justus42/matmul-rank-n2m (Zweig `main`). Nenne den gelesenen SHA. Lies: `README.md`, `lit/QUELLEN.md`, dazu frei verfügbare Literatur (insbesondere arXiv:2609.22054 von Tsyganov, Parkina, Samsonov, Rakhuba; Hopcroft–Kerr 1971 zu ⟨2,2,n⟩; die Substitutionsmethode nach Bläser). Weitere Repo-Dateien nur, wenn du sie für eine konkrete Frage brauchst; nenne sie.

## Hintergrund

Die obere Schranke R(⟨3,2,m⟩) ≤ 5m ist bekannt (Hopcroft–Kerr); Flip-Graph-Suchen (dronperminov/FastMatrixMultiplication) finden für m ≤ 16 nichts Kürzeres. Im Repo sind exakte Werte für kleine m bewiesen (siehe README) und Steigungen unterhalb von 5 (606/125 für Charakteristik ≠ 2, 198/41 in Lean und 150/31 in Prosa für jeden Körper). Für R = 5m bei allen m fehlt nach unserer Einschätzung eine neue Idee, nicht Feinschliff: Unsere Defektbuchhaltung (x = 5r − 24m) liefert bisher etwa x ≥ 0,19m, gebraucht wäre x ≥ m.

## Fragen, in dieser Reihenfolge

1. **Literaturstand.** Was ist über Zuwächse R(⟨3,2,m+1⟩) − R(⟨3,2,m⟩) oder R(⟨3,2,m+k⟩) − R(⟨3,2,m⟩) bekannt? Wie beweisen Hopcroft und Kerr ⌈7n/2⌉ für ⟨2,2,n⟩ (Struktur des Arguments, Rolle des Körpers), und gibt es Übertragungsversuche auf ⟨3,2,m⟩?
2. **Spaltenlemma.** Ist R(⟨3,2,m+1⟩) ≥ R(⟨3,2,m⟩) + 5 plausibel? Was liefert ein direkter Substitutionsschritt (eine Spalte von B eliminieren): wie viele Summanden muss er mindestens töten, und wo verliert er gegenüber 5? Gibt es eine schwächere, aber beweisbare Blockfassung, etwa R(⟨3,2,m+5⟩) ≥ R(⟨3,2,m⟩) + 25, die zusammen mit exakten Startwerten 5m für alle m ergäbe?
3. **Brücke zum Repo.** Unsere Familiensätze für 3×2×(5k+2) und 3×2×(5k+3) und die exakten Werte bei m = 7, 8 sind Einzel- bzw. Familienargumente. Steckt darin eine induktive Struktur (Abspalten von fünf Spalten), die sich zu einem Blocklemma verallgemeinern ließe? Umgekehrt: Welche Einzelaussage (für ein bestimmtes m) wäre der kleinste prüfbare Test eines Spaltenlemmas?
4. **Ehrliche Einschätzung.** Wo genau scheitert der Ansatz nach deiner Analyse? Nenne die kleinste konkrete Hürde so, dass man sie als eigene Frage stellen oder mit einem Rechner prüfen kann.

## Form

- Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Jeder Absatz trägt eine Marke: „hergeleitet (Prosa)“, „übernommen (Quelle)“ (mit Quelle) oder „offen“. Nie „bewiesen“ oder „gelöst“.
- Kleine Kontrollrechnungen mit Python sind erlaubt; nenne Skript und Ausgabe.
- Ende mit einer Tabelle: Frage, Ergebnis, offene Stelle.
