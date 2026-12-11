Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Codex „Schnittgraph und Hypothese (U) an Blockkernen“ (PR #965)

Lesenotiz des Begleitchats, 12.12.2026, keine Prüfung nach Abschnitt 5. Gelesen: `codex-schnittgraph.md` (Zweig `codex/schnittgraph-blockkerne`, Kopf `e66ba45`), die Tabellen und Auszüge aus der Rohausgabe.

## 1. Befund

**übernommen (Quelle), Codex:**

- HK3–HK8 und das ⟨4,2,5⟩-Verfahren verletzen (U) nirgends. Die HK-Schnittgraphen sind Kreise, bei HK6 zwei Dreiecke, jeweils mit Blockfüllung.
- Alle 30 F₂-Sechserkerne (ℓ = m = 6) und der Blockkern m = 24, ℓ = 25 verletzen (U), und zwar ausschließlich durch **Fächer aus drei Termen**. Die drei Terme haben einen gemeinsamen linken Punkt x, und ihre rechten Punkte sind linear abhängig (über F₂: die drei Punkte einer Geraden).
- **Sechserkern:** drei disjunkte Kanten, dim W₀ = 11 < 12 = dim X, θ = 4. Die Relation Σ A_tB_t = 0 zerfällt in drei Paarrelationen und vier Fächerrelationen.
- **Kern m = 24:**
  - Er besteht aus vier gedrehten Sechserkopien und einem isolierten Zusatzterm.
  - Es gilt s = 12 Kanten, θ = 16, dim W₀ = 47 = dim X.
  - Alle Verletzungen stammen aus den Kopien. Der Zusatzterm trägt keine bei.

## 2. Bilanz

**hergeleitet (Prosa)** — Für jeden exakten A-Split mit n = 3 gilt als Definition von θ:

$$\dim W_0=3\ell-s-\theta,$$

wobei s die Zahl der geteilten Konikelemente (Kanten) ist und θ die Zahl der übrigen unabhängigen Relationen. Zusammen mit (I), dim W₀ + ℓ ≤ 3m, folgt

$$\boxed{\ell\le m+\tfrac13\,(s+\theta-\ell).}$$

**nachgerechnet** an Codex' Zahlen:

| Objekt | ℓ | s | θ | s + θ − ℓ | Folgerung |
|---|---:|---:|---:|---:|---|
| HK | m | ℓ | 0 | 0 | ℓ ≤ m |
| Sechserkern | 6 | 3 | 4 | 1 | ℓ ≤ 6 + 1/3, ganzzahlig 6 |
| Kern 24 | 25 | 12 | 16 | 3 | ℓ ≤ 25, scharf |

dim W₀ = 75 − 12 − 16 = 47 stimmt mit der Messung überein.

**hergeleitet (Prosa)** — Lesart:

- Satz T (unter (U), also θ = 0) liefert s ≤ ℓ.
- Ein Fächer erhöht θ, ohne eine Kante zu liefern.
- Jeder Sechserkern hat einen Drittelüberschuss, den die Ganzzahligkeit noch auffängt. Erst das Stapeln von vier Kopien macht daraus eine ganze Einheit, also ℓ = m + 1.
- Das erklärt, warum die kleinsten Kerne harmlos sind und erst der zusammengesetzte Kern 24 die Kappe bricht.

**übernommen (Quelle)** — Der Kern m = 24 ist kein Verfahren. Nach dem M2-Bericht §2.4 erzwingt die B-Seite dort schon Δ_B ≥ 6.

## 3. Folgerung für den Kandidaten

**hergeleitet (Prosa)** — Damit ist die Lücke in Satz T genau benannt:

- Gesucht ist eine Schranke θ ≤ (ℓ − s) + c·Δ_B (oder Ähnliches), also: Fächerrelationen kosten B-Defekt oder werden durch Baumkomponenten aufgewogen.
- Mit Δ_B = 0 und c beliebig folgt im beidseitig exakten Split ℓ ≤ m.
- Aus den Blockgleichungen allein folgt das nicht (Kern 24). Gebraucht wird die B-Seite oder der Y-Teil der Brent-Identität.

**offen:**

- Ob Fächer bei Δ_B = 0 überhaupt vorkommen können. Daten mit Δ_B gibt es bisher nur für den Kern 24.
- Ob die Sechserkerne zu vollen Verfahren mit Δ_B = 0 fortsetzbar sind.
- Neuheit der Bilanz.
