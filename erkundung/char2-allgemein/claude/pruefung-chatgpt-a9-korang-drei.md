Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-korang-drei.md`

Bericht von ChatGPT zum Auftrag `auftrag-chatgpt-a9-korang-drei.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `26118f946b647949`), Lesestand `19ee1c6`. Gelesen ganz. Keine Rechnungen außer den kleinen Zählungen unten.

## Ergebnis

**übernommen (Quelle)** —
1. **Kein Ausschluss** von Klassen mit Korang drei. Keine Profile gestrichen.
2. **Der Vorschlag des Begleitchats trägt, aber schwächer als gedacht.** Die Identität (KD3) gilt. Sie lokalisiert aber nicht „bis auf einen Fehler am Zielblock“: Die Blockskalare sind verschieden, und Q_β ist nicht blocktreu. Genau gilt (KD4): A_l h_L ∈ Q_β für jedes l ∈ R_L^⊥. Am Fernpunkt (β + b_{L,0} = 0) liegt h_L ganz in Q_β.
3. **Neue Werkzeuge, alle ungeprüft:**
   - (KD1): Q_β = im M(β) ∩ V_∞ exakt, Dimension 2 bei (3,9), 1 bei (3,10).
   - (KD6): Trägerlemma. Jeder Fehlervektor hat mindestens drei Trägerpunkte; bei genau drei sind sie kollinear.
   - (KD8): Wie viele Geraden lokalisiert sind, entscheidet (C21). Ist β eine Defektwurzel (e_β = 1), sind es mindestens 8 bei (3,9) und 9 bei (3,10).
   - (KD9): Der Fehler entsteht modulo F·g_β aus einem einzigen linearen Abbild f_β auf dem Ω-Paarraum.
   - (KD11): Drei volle Bildblöcke einer Klasse müssen kollinear liegen, sonst widerspricht das (P1). Es gibt höchstens drei.
   - (KD14): H_β ∩ H_γ = 0 für verschiedene Werte. Zwei Klassen mit Korang drei teilen höchstens einen vollen Bildblock.
4. **Die Kapazitätsrechnung (KD12), (KD13), (KD16) reicht nicht.** Es gibt Zahlenbelegungen, die alle Schranken erfüllen.
5. **Fehlender Satz (§4):** ein Widerspruch zwischen den konkreten Fehlerträgern, dem einen Abbild f_β und den drei Ω-Paarrelationen unter (KD10). Am konkretesten im Teilfall (3,10) mit e_β = 0: Dort ist f_β = 0 und der Fehlerraum F·g_β mit festem kollinearem Träger.

## Nachgeprüft

**hergeleitet (Prosa)** —
- (KD12): Mit b₁ + 2b₂ = 8 − ε und den Kubikschranken c(0..3) = 0, 4, 7, 9 stimmen die Tabellenwerte; c(2) = 7 und c(3) = 9 folgen aus 10 − dim der Kubiken durch zwei bzw. drei Geraden (3 bzw. 1).
- Der Schlupfträger (3,10) kommt in 10 der 52 übrigen Profile vor: genau die mit a = 3, also die Partitionen von 8 in Teile ≤ 3 (eigene Zählung).
- Nicht nachgeprüft: (KD1) bis (KD11), (KD14) bis (KD16).

## Einordnung

**hergeleitet (Prosa)** —
- **Der klare Hebel von Korang vier fehlt bei Korang drei.** Ohne K_β ⊆ E_β bleibt ein Fehlerraum, und die Kapazität reicht nicht. Der Fortschritt ist eine Sammlung brauchbarer, aber ungeprüfter Bedingungen, kein Ausschluss.
- **Brauchbarster Einzelbefund ist (KD11),** weil er kurz ist und nur Frobenius und (P1) braucht. Er gilt für jede Klasse mit dim H_β = 3.
- **Kleinster nächster Schritt:** der Teilfall (3,10) mit e_β = 0, in dem f_β = 0 ist. Er ist klein genug, um nach einer Prosa-Reduktion auch als Gröbner-Teilsystem zu taugen.
- **Vor einem Aufbau** auf (KD6), (KD9), (KD10)/(KD11) und (KD14) ist eine Gegenlesung außerhalb von ChatGPT nötig.

**offen** — Klassen mit Korang drei; der Kopplungssatz aus §4.
