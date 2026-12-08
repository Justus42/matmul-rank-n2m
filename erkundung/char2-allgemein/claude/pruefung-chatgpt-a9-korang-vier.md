Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-korang-vier.md`

Bericht von ChatGPT zum Auftrag `auftrag-chatgpt-a9-korang-vier.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `9a4384098ad4f750`), Lesestand `f998f6e`. Gelesen ganz. Keine Rechnungen außer den kleinen Zählungen unten.

## Ergebnis

**übernommen (Quelle)** —
1. **Behauptung:** Eine gesättigte Klasse (4,12) ist bei A₉ in Charakteristik 2 ausgeschlossen, für ρ = 2 und ρ = 1. Damit entfielen 31 der 83 Profile; 52 blieben.
2. **Kern (KV7)/(KV8):** Weil der ganze Lift K_β im Eigenraum E_β liegt, liegt h = M(β)z_L für jede Ω-Gerade L in genau einem Block, am Punkt P_L = (βa_L + b_L)/(β + b_{L,0}) auf L. Dazu (KV6): β + b_{L,0} ≠ 0.
3. **(KV9):** ν_L = n_L^[2] liegt im Bild von M_{P_L}(β), nicht nur in G_{P_L}.
4. **Kapazität (KV1), (KV10):** Das Bild von M(β) hat Rang 17 − 12 = 5. Ein Block mit lokalem Bildrang 1 nimmt höchstens eine Gerade auf (Frobenius injektiv), einer mit Bildrang 2 höchstens vier (kubische Unisolvenz). Also höchstens 5 + 2b₂ ≤ 9 Geraden statt zehn.
5. **ρ = 1:** (KV5) bis (KV10) benutzen die Eindeutigkeit der Nullstelle nicht und gelten unverändert.

## Nachgeprüft

**hergeleitet (Prosa)** —
- (KV1) und (KV10) als Zählung: b₁ + 2b₂ = 5 gibt b₂ ≤ 2 und b₁ + 4b₂ ∈ {5, 7, 9}.
- Die beiden Kapazitäten: Bei Bildrang 1 müssen alle zugewiesenen ν_L proportional sein, und n ↦ n^[2] ist in Charakteristik 2 auf projektiven Richtungen injektiv. Geraden durch einen Punkt haben Normalen auf einer dualen Geraden, und binäre Kubiken bilden einen vierdimensionalen Raum; fünf solche Normalen wären nicht unisolvent.
- Plausibilität: (KV9) verträgt sich mit G_P ⊆ (P^[2])^⊥, denn ν_L · P_L^[2] = (n_L · P_L)² = 0 für P_L auf L.
- Nicht nachgeprüft: (KV2) bis (KV8), also die Rohpfadidentitäten, die Vorzeichen in Charakteristik 2 und der Lokalisierungsschritt.

## Einordnung

**hergeleitet (Prosa)** —
- **Wenn es trägt, ist das der größte Schritt bei A₉ seit Langem:** ein Drittel der Profile auf einmal, mit einem kurzen, elementaren Argument.
- **Der Schritt hängt an K_β ⊆ E_β,** und das gilt nur, weil e_β = 1 bei δ = 4 erzwungen ist (m_β − δ_β = 8 > 7). Für Klassen (3,9) oder (2,6) gilt das nicht, dort ist m_β − δ_β ≤ 7. Das Argument überträgt sich also nicht direkt auf δ = 2 und 3.
- **Gegenlesung durch ein Nicht-ChatGPT-Modell ist nötig,** bevor die 31 Profile als erledigt gelten. Beauftragt: `auftrag-opus-gegenlesung-a9-korang-vier.md`, mit den vier Punkten aus §3 des Berichts.

**offen** — (KV2) bis (KV8).
