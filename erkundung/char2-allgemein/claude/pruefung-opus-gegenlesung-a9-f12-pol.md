Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `opus-gegenlesung-a9-f12-pol.md` (Pull Request 771)

Gegenlesung von Opus in Claude Code zum Auftrag `auftrag-opus-gegenlesung-a9-f12-pol.md`, Gegenstand `chatgpt-a9-f12-pol.md` (FP). Datei auf dem Zweig `claude/gegenlesung-a9-f12-pol-etq5la` bei `8e20288`, SHA-256 beginnt mit `28f58e96d7b48cf9`. Gelesen: Übersicht, §3 bis §5 und Anhang ganz, §0 bis §2 in Teilen. Der Rechenblock im Anhang ist vom Chat neu ausgeführt (`python3 -I -B`, nur Standardbibliothek); die Ausgabe ist gleich der Rohausgabe im Bericht.

## Ergebnis

**übernommen (Quelle)** —
1. **Alle fünf Kontrollpunkte tragen** unter den übernommenen Eingängen. Kein Rechen- oder Schlussfehler. Bei ρ ≤ 2 gibt es keine Paarrelation, deren Träger ganz in Λ liegt und höchstens acht Geraden hat. Daraus folgen r ≤ 7 und die Unabhängigkeit der Paare aus Λ (FP9).
2. **Nicht erneut geprüfte Eingänge:** (FL) und (EI) aus Fables Text und ChatGPTs Gegenlesung, die Unabhängigkeit von höchstens sechs Fernvektoren (G §2), DQ §3 (drei markierte Linien auf jeder nichtdefekten regulären Geraden) und der FE-Eingang „[a_L] ist kein Y-Punkt“. (FP13), (FP14) tragen nur konditional auf DQ §3.1, §4, §5.
3. **Korrekturen und Ergänzungen:**
   - (FP7) geht kürzer: (FP2) bei x = β₀ ausgewertet gibt K₂(β₀) ≠ 0 direkt aus der Unabhängigkeit der w_L.
   - (FP6) braucht ausdrücklich: Ein Knoten des Graphen ist auf keiner Geraden aus S Zielpunkt (Folge von „keine drei Knoten kollinear“).
   - Die Gradschranke 4 in (FP4) kommt aus der kubischen Unisolvenz und ist so zu zitieren.
   - Die Markierung „Charakteristik 2“ bei (FP3) gilt nur dem Vorzeichen.
   - (FP9) braucht den Übergang zu einer minimalen Teilrelation; er ist auszuschreiben.
   - (FP18) folgt direkt aus den Liftidentitäten, ohne Kürzen durch M_P. (F12-pol) und die Paarrelation sind in beiden Richtungen gleichwertig, weil M(x) über F(x) injektiv ist.
4. **Reichweite von ρ ≤ 2:** Die Bedingung geht nur über dim 𝒞 ≤ 2 ein. (FP3) bis (FP6) und (FP8) sind ρ-frei. Bei ρ = 3 ist die Lage mit dim 𝒞 = 3 verträglich; das ist ausdrücklich kein Angriff auf ρ = 3.
5. **Rechenblock:** Graphenliste zu (FP4) (nur K₄ und K₅ ohne zwei disjunkte Kanten), Inzidenzzählung zu (FP8) und die Identitäten zu (FP3) und (FP11) über GF(16).
6. **Offenlegung:** bei KV §0 und bei OKV Übersicht und §0 über die Vorgabe hinaus gelesen; Namen mehrerer `pruefung-*`-Dateien und die Betreffe der letzten drei Commits sichtbar, nichts davon geöffnet oder benutzt. Das Mischrelations-Ranglemma nicht bearbeitet.

## Einordnung

**hergeleitet (Prosa)** —
- **Damit ist (FP1) bis (FP18) außerhalb von ChatGPT gegengelesen,** und (FP9) kann Eingang des nächsten Schritts sein: Bei ρ ≤ 2 gilt r ≤ 7, und jede der drei Paarrelationen verlässt Λ.
- **Die Last liegt jetzt auf den Eingängen.** Der Ausschluss reicht nur so weit wie (FL), (EI), G §2 und DQ §3. (FL) ist von ChatGPT gegengelesen. DQ ist von Claude Code gegengelesen (PR #544, Lesenotiz `../pruefung-gegenlesung-b10-a9.md`, Teil 2: (C13), (C16) bis (C19) und die Kapazitätsschranken tragen, (C14) mit Korrektur). Ob dort die Tabelle aus DQ §3 mit den drei markierten Linien ausdrücklich erfasst war, hat der Chat nicht nachgesehen; vor einem Ranglemma, das auf (FP13) aufbaut, ist das kurz zu klären.
- **Punkt 4 ist nützlich für später:** Die Graphenschritte und (FP8) wären bei ρ = 3 wiederverwendbar; fehlen würde dort nur der Ersatz für dim 𝒞 ≤ 2.
- **Punkt 3, letzter Spiegelstrich, bestätigt FP §3:** Der Gewinn kommt aus den lokalen Eigenrichtungen und Markierungen, nicht aus einem zusätzlichen Rang von (F12-pol).

**offen** — Mischrelations-Ranglemma zu (FP18) bei ρ ≤ 2; ρ = 3.
