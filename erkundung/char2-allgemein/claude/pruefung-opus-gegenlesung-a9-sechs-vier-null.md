Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `opus-gegenlesung-a9-sechs-vier-null.md` (PR #876)

Gegenlesung von `chatgpt-a9-sechs-vier-null.md` durch Opus in Claude Code zum Auftrag `auftrag-opus-gegenlesung-a9-sechs-vier-null.md`. Gelesen am PR-Kopf `2e535b1`: Tabelle, Kontrollpunkte, Anhänge.

## Nachrechnung

**gerechnet (Programm)** — Das Skript aus Anhang B wurde unverändert neu ausgeführt (`-I`). Die Ausgabe ist zeichengleich mit Anhang C, bis auf die Zeile mit der Laufzeit.

## Ergebnis

**übernommen (Quelle)** — VN1–VN5 tragen; keiner der Schritte braucht E oder eine Defekt-Einheitsrelation.
- **VN1:** Die Surjektivität gilt für jede Gerade, auch bei Fernschnitt und für die Ferngerade. 1 ≤ j ≤ 2.
- **VN2:** Das Argument gilt allgemeiner: Außerhalb K gibt es höchstens einen Block ohne Λ-Markierung.
- **VN3:** Der Isomorphismus trägt. Ohne die Ergänzung um Q_* bricht die Surjektivität; das zeigt die Gegenprobe. Die Typtabelle ist vollständig. Nebenbei folgt: ε_H = 1 ⇒ j = 2.
- **VN4:** Trägt. In der Ergebniszeile muss es heißen „zwei Spalten des erweiterten Transfers“.
  - Auf der Geraden mit dem Doppelpaar sind die H-Blockanteile bestimmt: null oder auf genau einem Block.
  - Für die anderen Defektgeraden folgt aus VN1–VN4 nichts.
- **VN5:** Trägt, auch die Quadrik durch acht Normalen. Nicht genannt: Jede H trägt dann nur den Block Q_*.
- **VN6:** Die Restbeschreibung ist vollständig. Opus schlägt für den fehlenden Satz eine knappere Fassung vor: Im Typ j = 1, ε_H = 0, p_H = 6 gibt es eine endliche Stelle α mit 0 ≠ K₂(α) im Spann von höchstens zwei w_L, oder der Typ hat keine Realisierung.
- **Rechnung:** Ein Modell mit einer Defektgeraden über GF(2⁴), GF(2⁸), GF(2¹⁶), ohne Abweichung; alle vier Gegenproben greifen. Es prüft nur die linearen Schritte von VN3 und VN4, nicht VN2 als Ganzes und nichts über die übrigen Defektgeraden.

## Einordnung

**hergeleitet (Prosa)** —
- VN1–VN5 sind damit von zwei Familien gelesen. In (6,4,0) ist eine gemeinsame Auswertung ohne E für alle Lagen mit Doppelpunkt vorhanden, und der doppelpunktfreie Typ mit j = 2 entfällt.
- Für die spätere Kopplung (Teilfrage 2 des Einstiegs) ist der Befund zu VN4 wichtig. Die u-Sperre (ES2) verlangt, dass die Fremdpfade außerhalb des Trägers verschwinden. Auf den übrigen Defektgeraden ist das nicht gesichert und muss eigens gezeigt oder umgangen werden.
- Opus' Fassung des fehlenden Satzes zu VN6 entspricht dem Ziel des laufenden Auftrags `auftrag-chatgpt-a9-vn6.md`.

**offen** — VN6 (Auftrag an ChatGPT läuft); danach die Kopplung mit KK1 für vier aktive Defekte und mit Kontrolle der H-Blockanteile.
