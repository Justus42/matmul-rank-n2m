Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-sechs-drei-eins.md`

Bericht von ChatGPT zum Auftrag `auftrag-chatgpt-a9-sechs-drei-eins.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `23e410631632f052`), Lesestand `1c66485`. Gelesen ganz. Keine Rechnung; SE1 (Graphliste) und SE3 nachvollzogen.

## Ergebnis

**übernommen (Quelle)** —
1. **Außenbudget (SE1):** sechs mögliche Außengraphen (K₂ mit Blättern, K₃ in zwei Formen, K₄ mit isoliertem Einerblock, K₄ minus Kante in zwei Formen); d_H ≤ min(5, 10 − 2b).
2. **Restkoordinate lokal (SE2, SE3):** Der äußere Quotient ist Q^E/Fκ mit dim Q^E = 2. Drei Typen: fehlende Richtungen auf einem Block (alle g_H = 0, also Einheitsrelationen), auf zwei Blöcken mit nur einem κ ≠ 0 (g_H ≠ 0 genau für H durch den Einerblock Q), auf zwei Blöcken mit beiden κ ≠ 0 (alle g_H ≠ 0, keine Einheit). Nebenbei [a_H] ∉ E für jedes H.
3. **Gemeinsamer Parameter (SE4, SE5):** In beiden Nichteinheitsfällen schneiden alle drei H die Gerade E beim selben Parameter β, und 0 ≠ K₂(β) ∈ D⁺ ∩ X_E. Keine gemeinsame Nullstelle von K₂.
4. **Spezialisierungsfilter (SE6, SE7):** ZA8-Ersatz unter SE5; W ∩ X_E = 0 außer in der K₄-Form, dort höchstens eindimensional. In der K₄-Form mit K₂(β) ∉ W folgt β = α.
5. **Übertrag (SE8):** sechs Spalten auf jedem H, p_H ≥ 4, genaue Fassung von ZA3 mit X_H. Bei drei leeren H bleibt nur dim J = 1, p_H = 6.
6. **Kein Ausschluss.** Kleinster offener Teilfall: alle d_H = 0, K₄-Form, alle g_H ≠ 0, dim J = 1. Fehlend ist ein Konsistenzsatz für die vollen linearen Polynome aus RS7; ein endliches System SE9 ist beschrieben, nicht ausgewertet. Die Einheitsfälle aus SE2 sind ebenfalls offen.

## Einordnung

**hergeleitet (Prosa)** —
- Starke Reduktion, aber der Fall verzweigt: Einheitsfälle und Nichteinheitsfälle, sechs Außengraphen, Kostenfälle. Bei zwanzig Tripeln mit r ≤ 6 trägt Fallarbeit dieser Art nicht bis zum Ende.
- Wie bei SD6 könnte ein endliches System für den kleinsten Teilfall (SE9) durch Claude Code entschieden werden und dabei ein kurzes Argument zeigen. Vorher sollten SE2 bis SE5 gegengelesen sein.

**offen** — Einheitsfälle; Konsistenzsatz für den Nichteinheitszweig; (6,4,0).
