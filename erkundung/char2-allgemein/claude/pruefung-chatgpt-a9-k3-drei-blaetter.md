Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-k3-drei-blaetter.md`

ChatGPT zum Auftrag `auftrag-chatgpt-a9-k3-drei-blaetter.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `0133402429cbb8b2`), Lesestand `ae6dc52`. Gelesen ganz. Keine Rechnung.

## Ergebnis

**übernommen (Quelle)** —
1. **DB1, Wurzellage:** Drei paarweise schneidende Wurzelpaare bilden entweder ein Dreieck {u,v}, {u,w}, {v,w} oder einen Stern {u,a}, {u,b}, {u,c}. Für den Stern gibt es eine eigene Häufigkeitsformel, die TC1 ersetzt.
2. **DB2, zwei eigene Parameter:** Fällt in beiden Lagen.
   - Im Dreieck ist das eigene Paar das Wurzelpaar eines Zentrums. Dessen drei Kanten müssten an drei verschiedenen E-Punkten markieren.
   - Im Stern bleibt nur {u,s} mit neuem s. Dann müssten die drei inneren Kanten an drei verschiedenen E-Punkten markieren.
3. **DB3, ein eigener Parameter:** Nach TC4 bleibt genau ein Typ, β = a mit Signatur (5). BC ist die einzige Ausnahme, und die Parametertabelle ist festgelegt.
4. **DB4–DB6, Kopplung über k:**
   - Grad-3-Ersatz für KK2: Jede Sternrestriktion von R_Δ hat positiven Rang (KK1), daraus k_A, k_B, k_C ≠ 0.
   - Gemeinsamer Defektwert γ_H ∈ r_A ∩ r_B ∩ r_C = {u}. Daraus folgt die u-Sperre auf L_B und L_C, für alle Relationen.
   - Die Achsenwahl an B und C, zusammen mit dim R = 3 und Injektivität, gibt den Widerspruch. Das generische Muster k_X ∥ Blattrichtung fällt mit.

## Einordnung

**hergeleitet (Prosa)** —
- Damit wären alle sechs Außenformen von (6,3,1) ausgeschlossen, konditional auf die Eingänge:
  - K₄ über SE9,
  - K₄−e mit Blatt an C über BC1/BC2,
  - K₂, K₃ (2+1+0) und K₄−e mit Blatt an A über KK und ES; beide sind von Opus gegengelesen (PR #869, #871),
  - K₃ mit drei Blättern über DB.
- „Nichtskalares C“ ist nach Opus (PR #871, Punkt 6) in KK und ES erfasst.
- Vom Chat nachgelesen (nur Plausibilität, keine Gegenlesung):
  - DB1 und die Zählung in DB3.
  - Die Achsenwahl in DB6; sie trägt auch bei einem Ziel τ = 0.
  - DB4 ist die erste Stelle, an der KK1 außerhalb der Grad-4/3-Lage benutzt wird. KK1 ist formunabhängig formuliert.
- Prüfstellen für die Gegenlesung:
  - Vollständigkeit von DB1 bis DB3, besonders die Anwendung von TC4 bei drei skalaren Zentren;
  - DB4;
  - die Sperre in DB5 auch für Relationen mit c_E ≠ 0.
- **Muster über alle Fälle:** Die gemeinsame Bedingung ist immer dieselbe. Ein k erzwingt über die Defekte einen gemeinsamen Wert γ_H auf E. Dieser Wert sperrt Koordinaten in einem einzigen Relationsraum R, und KK1 verbietet den kleinen Restträger. Das ist der Kandidat für die Leitlinie.

**offen** — Gegenlesung von DB1–DB6 durch Opus (Auftrag `auftrag-opus-gegenlesung-a9-k3-drei-blaetter.md`). Danach eine Wegdatei für (6,3,1), die die Eingangskette aufzählt. Ferner (6,4,0) und die übrigen Tripel mit r ≤ 6.
