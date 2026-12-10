Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `claudecode-hk-inzidenzen.md` (Pull Request 821)

Bericht von Claude Code (Opus 5.5) zum Auftrag `auftrag-claudecode-hk-inzidenzen.md`, mit Skript `claudecode-hk-inzidenzen.py`. SHA-256 des Berichts beginnt mit `9393ce5c56413bd9`. Gelesen: §4, §6, §7 und die Zusammenfassung im Chat. Das Skript hat der Chat in einem Abzug des PR-Stands neu ausgeführt (`python3 -I -B …`, etwa 9 s); die Rohausgabe stimmt zeilengleich.

## Ergebnis

**übernommen (Quelle)** —
1. **Inzidenz:** Bei Δ_A = 0 gilt I_M(s) = I_A(s) ∩ I_B(s) für alle 624 Rang-eins-Terme; bei r = 5m sogar I_M = I_B ⊆ I_A mit |I_B| ∈ {1, 2}, je zur Hälfte.
2. **Keine echte Auslöschung in (L_u)** bei b₂ = 0; bei b₂ = 1 heben sich genau die beiden gemischten Terme auf (Basiswechsel rückgängig).
3. **Sechs Terme je Kernindex:** n_u = 6 an allen 126 Kernindizes; (L_u) ist dort eine kürzeste Zerlegung von T = ⟨2,2,2⟩ − tr ⊗ tr ⊗ I₂.
4. Doppeletikett, Diagonalform und Projektoren aus Fable §1, §2 gelten ausnahmslos; die (V2)-Paare tragen (i,k) und (k,i).
5. **Zählung (§7):** Σ_s |I_M(s)| ≥ 6ℓ; mit |I_M| ≤ 2 folgt ℓ ≤ 6m/5, K₀ genau dann, wenn der Mittelwert von |I_M| über die 6m − 2ℓ Rang-eins-Terme höchstens 3/2 ist. HK erreicht 3/2 genau.

## Einordnung

**hergeleitet (Prosa)** —
- **Berichtigung zu §7:** Die untere Schranke n_u ≥ 6 braucht die Annahme (I) nicht. Jeder Term von (L_u) ist ein Rang-eins-Tensor in (φ, ψ), und die rechte Seite ist T, zurückgezogen längs der surjektiven Abbildungen φ ↦ φA_u, ψ ↦ B_uψ. Zurückziehen längs surjektiver Abbildungen ändert den Rang nicht (Schnitte wählen). Also n_u ≥ R(T) ≥ 7 − 1 = 6, sobald (L_u) gilt. (I) wird nur für |I_M| ≤ |I_A ∩ I_B| gebraucht.
- **Plausibilitätsprobe:** Unter |I_M| ≤ 2 gibt die Zählung r = 6m − ℓ ≥ 24m/5, also genau die bekannte Schranke von Yang und Tsyganov et al. (`erkundung/literatur/deep-research-korang-zwei.md`), hier nur im Fall Δ_A = 0.
- **Das ist das konkrete Inzidenzlemma, das die Zweitmeinung verlangt hat:** K₀ ist bei Δ_A = 0 gleichwertig mit Σ_s |I_M(s)| ≤ (3/2)(r − ℓ), gegeben (L_u). HK liegt genau auf der Grenze, mit (V2)-Paaren aus einem Term der Inzidenz 1 und einem der Inzidenz 2. Ein Paarlemma „zu jedem Term der Inzidenz 2 gehört ein eigener Term der Inzidenz 1“ würde reichen.
- Vorbehalt: Fables (L_u) ist bisher nur an Daten bestätigt, nicht gegengelesen; (II) |I_M| ≤ 2 ist ebenfalls nur beobachtet. Die Daten stammen im Wesentlichen aus HK5 bis HK8 und s422e.

**offen** — Herleitung von (L_u); |I_M| ≤ 2; das Paarlemma für den Mittelwert 3/2; ob ein Kern mit ℓ > m (Kern 24) Rahmen mit (I) zulässt.
