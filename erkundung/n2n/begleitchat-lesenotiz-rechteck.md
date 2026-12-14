Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Rechtecke über eine Dreierkette (ChatGPT, 14.12.2026)

Zu `chatgpt-rechteck-dreierkette.md` (Lesestand `5f6fcc3`). Explorativer Auftrag aus dem Begleitchat; von Justus in den Begleitchat gegeben, unverändert abgelegt.

## Anspruch

übernommen (ChatGPT, ungeprüft). R_K(⟨n,2,m⟩) ≥ (n+2)m + n − 2 für alle m > n ≥ 5 über jedem Körper; mit der Quadrat-Datei für alle m ≥ n ≥ 5. Die Gleichheit im Sternbudget wird wie im Quadrat erzwungen; der gemeinsame Kern N hat Dimension m − n + 1 ≥ 2. Die Verkürzung auf m − n − 1 Koordinaten gibt einen zweidimensionalen Teilkern N′ und einen engen Paarraum dim(𝒞 + M𝒞) ≤ n + 1 mit diagonalem M ohne Eigenvektoren in 𝒞. Daraus folgt eine unabhängige Kette c, Mc, M²c, also die Quadrik a(ξ₀)a(ξ₂) − a(ξ₁)² = 0 auf dem Träger, und die Rückkehridentität (R) mit nur injektivem E liefert E·ξ₂ = 0. Keine Zählung der Quadriken gegen ker W nötig.

## Was der Begleitchat nachgesehen hat

hergeleitet (Prosa, Durchsicht ohne Fehlerfund, keine vollständige Gegenlesung).

- (S_y) aus der Definition von E_y; Inklusion (7).
- Verkürzung (9): Projektion von 𝒩 auf s − 2 Koordinaten surjektiv, daher auch von ℬ; dim N′ = 2, dim ℬ′ = n + 1.
- (11), Injektivität X → 𝒞 und (12) jeweils über (SN) mit y₀ bzw. y₁ − λy₀, weil außerhalb S* beide Auswertungen verschwinden.
- Kettenlemma: dim 𝒞₁ ≥ n − 1, dim 𝒞₂ ≥ n − 2; Unabhängigkeit, weil ein invarianter Teilraum eines Diagonaloperators über F einen Eigenvektor enthält.
- (14) aus (R) bilinear; ℓ mit ℓ(ξ₀) = 1, ℓ(ξ₁) = ℓ(ξ₂) = 0 gibt E·ξ₂ = 0, auch in Charakteristik 2.
- Plausibilität: Für ⟨2,5,6⟩ führt Leaps in Bounds (Abruf 14.12.2026) untere Schranke 44 (Yang v3) und obere Schranke 47 (AlphaEvolve). Die beanspruchte 45 widerspricht dem nicht. Ein systematischer Abgleich mit allen Katalogeinträgen fehlt.

## Einschätzung

hergeleitet (Prosa). Der neue Schluss ist kurz und benutzt außer der erzwungenen Gleichheit nur lineare Algebra und die schon gegengelesene Rückkehridentität. Er ersetzt die Bereichsgrenze aus dem Hinweis des Begleitchats (m < (n² − n + 2)/2) durch alle m > n. Ein Fehler hier würde nur die Rechtecke betreffen, nicht das Quadrat.

## Nächste Schritte

offen.

1. Gegenlesung durch Claude Code (Opus, high), mit Rechenprobe an Verfahren für ⟨5,2,6⟩ und ⟨5,2,8⟩ und synthetischen Tests des Kettenlemmas.
2. Abgleich mit den Katalogen (Lille, Leaps in Bounds): Für jedes bekannte ⟨n,2,m⟩, m ≥ n ≥ 5, muss die beste Obergrenze ≥ (n+2)m + n − 2 sein. Ein einziger Gegenfall widerlegt den Vorschlag.
3. Den zweiten, parallel laufenden ChatGPT-Auftrag (Bereich nach Zählung) damit vergleichen.
