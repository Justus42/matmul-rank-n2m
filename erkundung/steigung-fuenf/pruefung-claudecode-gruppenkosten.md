Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `claudecode-gruppenkosten.md` (Pull Request 831)

Bericht von Claude Code (Opus 5.5) zum Auftrag `auftrag-claudecode-gruppenkosten.md`, mit Skript `claudecode-gruppenkosten.py`. SHA-256 des Berichts beginnt mit `dc3de26ae7018145`. Gelesen: Zusammenfassung im Chat. Das Skript hat der Chat in einem Abzug des PR-Stands neu ausgeführt (`python3 -I -B …`, etwa 12 s); die Rohausgabe stimmt zeilengleich.

## Ergebnis

**übernommen (Quelle)** —
1. Gruppen nach A-Faktor sind klein (höchstens drei bei Δ_A = 0 und r = 5m).
2. **Bei Δ_A = 0, b₂ = 0 ist die vorhandene Darstellung schon kleinste;** ihre Inzidenzsumme ist genau 6ℓ, also die untere Schranke. Bei r = 5m sind die I_M in jeder Gruppe paarweise disjunkt, die kleinste Basis ist eindeutig; (V2)-Partner liegen nie in derselben Gruppe.
3. ChatGPTs Kopienbeispiele und die b₂-Varianten kehren bei der kleinsten Basis zur alten Darstellung zurück. Gruppen nach gleichem B senken nichts weiter.
4. Bei Δ_A > 0 kann die Summe unter 6ℓ liegen (dort gilt (L_u) nicht).

## Einordnung

**hergeleitet (Prosa)** —
- **(N) ist an allen Daten erfüllt, aber die Route ist zirkulär:** Ist die kleinste Inzidenzsumme gleich 6ℓ, dann ist „Mittelwert höchstens 3/2“ dieselbe Aussage wie ℓ ≤ m. Die Zählung trennt K₀ nur dann von sich selbst, wenn eine obere Schranke für die Inzidenz je Term unabhängig von ℓ − m hergeleitet wird (etwa |I_M| ≤ 2 in der kleinsten Basis, was 24/5 gäbe). Mit Verfahren, die alle ℓ ≤ m haben, lässt sich das nicht testen.
- Positiv bleibt: Die untere Schranke 6ℓ ist an allen Daten scharf, und die kleinste Basis ist dort eindeutig. Ein Satz „in der kleinsten Basis hat jeder Term höchstens zwei aktive Kernindizes“ wäre die nächste, prüfbare Teilaussage; er reproduziert 24/5 bei Δ_A = 0.

**offen** — |I_M| ≤ 2 in der kleinsten Basis; ein Verfahren mit ℓ > m als Prüfstein fehlt.
