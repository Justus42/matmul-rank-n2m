Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Lean-Paket 23 (Pull Request 720)

Bericht `paket-23/bericht-23.md` von Claude Code (Opus 5.5), Auftrag `auftrag-lean-paket-23-rueckkehr.md`. Gelesen: die Zusammenfassung im Chat und der Kopf von `ret0_v`. Lean nicht gebaut; in `SlopeQuadraticReturn.lean` kein `sorry`, kein `axiom`.

## Ergebnis

**übernommen (Quelle)** —
1. **Ziel 0 schließt ohne Lücke.** `v M` ist dim H − dim V0, und V0 ist W. `qY M` ist der Rang von u_B auf Y über J³₀, wie q_Y in RET §1.1. Die Kosten sind für jeden Unterraum von W bewiesen (`cost_v`, `cost_qY`).
2. **(15) bis (19) und RET0:** `ret15` bis `ret19`, `ret0`. Dazu `alphaE_le_v` und `ret0_v`: dim 𝒟₀ ≤ dim E₀ + 4·`v M` + `qY M`, unter `Moves alg M` und 2 = 0.
3. **Abweichungen:** nur Index i = 1, wie RET §3.1 erlaubt; E₀³ über `E0V`; u_B auf Ω über `brentU_jDiag_eq_zero` aus Paket 20.
4. Der Commit-Betreff enthält eine Ziffer. Beim Mergen per Squash ersetzbar.

## Einordnung

**hergeleitet (Prosa)** — Paket D ist erledigt. Für 63/13 bei 2 = 0 fehlt nur Paket E. Die Rechnung dazu ist kurz: Mit (20) für 𝒟′, N₀ = N − a_*, N = n − B, (21) und r_i ≤ R ergibt sich aus `ret0_v` genau die RET-v-Annahme von `weighted_Z63`, sogar ohne den Summanden 2ν:

dim 𝒟′ ≤ k + 3a_* − r₁ − r₂ ≤ (n − B) + 4v + q_Y + 2a_* − r₁ − r₂ ≤ (n − B) + 4v + q_Y + 2R + r₁ + r₂ − 2·dim EE ≤ (n − B) + 4v + q_Y + 4R − 2·dim EE.

**hergeleitet (Prosa)** — Zum Hinweis des Berichts auf (21): Zwei von null verschiedene Koeffizienten liefert `exists_good_direction'` aus Paket 20 (l = ![1, t] mit t ≠ 0). r_i ≤ R steht in `GoodDirection` selbst (`rE M (direction i) ≤ rE M l`).

**offen** — Die Sätze sind ungeprüft. Den lokalen Bau hat der Begleitchat nicht nachvollzogen.
