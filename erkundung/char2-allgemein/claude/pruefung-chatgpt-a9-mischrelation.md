Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-mischrelation.md`

Bericht von ChatGPT zum Auftrag `auftrag-chatgpt-a9-mischrelation.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `e048a9ba4aab0786`), Lesestand `fb79d8b`. Gelesen ganz. Keine Rechnungen.

## Ergebnis

**übernommen (Quelle)** —
1. **Beide Teilfragen schließen, konditional:** Bei ρ ≤ 2 ist dim R = 3 unverträglich mit den Blockdaten. Unter den übernommenen Eingängen (SC/FE-Rahmen, DQ §3 bis §6, FP9 mit Opus' Korrekturen) fällt damit ρ ≤ 2 bei A₉ mit u_Ω = 7 profilunabhängig weg.
2. **Werkzeuge an einer gemeinsamen Defektwurzel α:**
   - (MR1): Den festen Operator M_P(α) auf die Liftidentität (FP18) anwenden.
   - (MR2): Ist α auf einer Ausnahmegeraden nicht markierend, hat Φ_E(α) mindestens fünf Trägerpunkte. Weg über binäre Quartiken.
   - (MR3): Büschelgleichung für die bei α markierenden Geraden.
   - Büscheltest: Keine Paarrelation liegt in einem einzigen Büschel durch einen Y-Punkt. Weg über binäre Kubiken.
   - Vereinigungen von ein, zwei, drei Büscheln enthalten höchstens 4, 7, 9 Ω-Geraden (Unisolvenz).
3. **r = 7 (§2):** Die Einheitsrelation einer regulären defekten äußeren Geraden erzwingt genau zwei Zielpunkte mit mindestens fünf Λ-Geraden (MR4). Die beiden anderen äußeren Geraden müssen α ebenfalls markieren; Ausnahmegeraden über (MR2). Dann liegen acht Ω-Geraden in zwei Büscheln oder zehn in drei. Widerspruch.
4. **r ≤ 6 (§3):** dim R ≤ dim R₊ + max(0, u − 5) mit dim R₊ ≤ 2 und R₊ = 0 bei |Ω₊| ≤ 5 (MR5, MR6). Es bleibt u ≥ 8. Dort erzwingen die Blockkosten aus DQ höchstens zwei Ausnahmegeraden (MR7), also r = 6, a = 2, e = 2, u = 8 und dim R ≤ 2.
5. **Gegenlesepunkte nach ChatGPT:** (i) MR1, (ii) MR2, (iii) der q-Büscheltest über beliebigem Körper der Charakteristik 2, (iv) die Deckungsrechnung in §2, (v) die Gleichheitsfälle in MR7, vor allem zwei defekte und eine nichtdefekte Ausnahmegerade bei ρ = 1.

## Einordnung

**hergeleitet (Prosa)** —
- **Wenn das trägt, ist ρ ≤ 2 bei A₉ (u_Ω = 7) erledigt, und es bleibt nur ρ = 3.** Das wäre der erste Ausschluss eines ganzen ρ-Zweigs bei A₉. Umso nötiger ist eine sorgfältige Gegenlesung außerhalb von ChatGPT, bevor darauf aufgebaut wird.
- **Beobachtung des Chats, nicht von ChatGPT:** §3 scheint r = 7 schon selbst zu decken. Bei u ≥ 8 liefert MR7 r + a ≥ 8, mit r = 7 also (a, e) = (1, 2) oder (2, 1). Dann sind die sieben Λ-Restvektoren unabhängig (FP9), und dim R ≤ 2 folgt wie in §3.4. Bei u ≤ 7 benutzt §3 r überhaupt nicht. Trägt das, ist §2 ein zweiter, unabhängiger Weg für r = 7, und die Last liegt allein auf MR1, MR2, MR3 mit Büscheltest, MR5 und MR7. Das soll die Gegenlesung bestätigen oder verwerfen.
- **Stichprobe des Chats ohne Befund:**
  - MR1 folgt aus h_L(α) = M(α)z_L, der Blocktreue und K₂(α) = 0.
  - Auf K verschwinden die defekten Beiträge, weil M_P(α)k_P = 0.
  - Die Zählung in MR5 setzt R₊ ⊆ ⊕ lokale Kerne voraus. Das gilt, weil h_L(α) bei markierenden Geraden ganz im Zielblock liegt.
  - Die Kosten 6, 7 und 8 in MR7 stehen so in DQ §3 und §4.
- **Schwächste Stellen nach Einschätzung des Chats:**
  - MR2: welche Richtung genau projiziert wird und warum das Bild eindimensional ist;
  - die Fallunterscheidung in MR7 (DQ §4 bis §6 ist nur teilweise außerhalb von ChatGPT gegengelesen, PR #544: §3, §3.1, §3.2, §5.1 und Kapazitätsschranken);
  - die Annahme in §3.2, dass jede kurze Relation mit Ausnahmegerade E deren mindestens fünf Trägerpunkte decken muss, auch wenn mehrere Ausnahmegeraden beteiligt sind.

**offen** — Gegenlesung der Punkte (i) bis (v) und der Beobachtung zu §3; ρ = 3.
