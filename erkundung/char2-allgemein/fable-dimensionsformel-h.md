Außerhalb der Stufen, ungeprüft, kein Status.

# Eine Dimensionsformel auf der H-Stufe

Auftrag `fable-dimensionsformel-h` (`erkundung/char2-allgemein/auftrag-fable-dimensionsformel-h.md`). Claude Code (Fable). Lesestand: `main` bei [`161cdd6`](https://github.com/Justus42/matmul-rank-n2m/commit/161cdd64266725cf7280dcd80adc638d298475eb), dem ersten Commit mit der Auftragsdatei (gemergt in `15c731f`). Programme und Ausgaben liegen in `erkundung/char2-allgemein/fable-dimensionsformel-h/`. Der offene Teil steht in `versuche/V-DFH-dimensionsformel-h-stufe.md`. §8 ist ein Nachtrag vom selben Tag auf die Rückfrage, eine obere Schranke aus Brent für g_H − h₂* zu suchen.

Belegarten: **hergeleitet** (eigene Herleitung hier), **nachgerechnet** (Programm in diesem Ordner), **übernommen** (Quelle genannt, nicht neu geprüft).

## 1. Ergebnis

| Aussage | Belegart | Bedingung |
|---|---|---|
| **Identität der H-Stufe:** w = s − v + 2(5m − r) + d + e + h* + h₂* − g_H, mit g_H = dim J/HP₁ ≥ 0 und h₂* = ρ_H − (3s − w) ≥ 0 | hergeleitet, nachgerechnet | Rohform ohne Brent; die Form mit r, d, e, h* braucht DIM1, DIM2 (übernommen) |
| **Macaulay-Schranke:** s − w ≤ v + ⌊v/3⌋, also w ≥ s − λv mit **λ = 4/3** | hergeleitet, nachgerechnet | jeder Körper, jeder Teilraum J, keine Brent-Gleichung |
| Die Schranke ist für Teilräume ohne Brent-Gleichungen scharf (s − w = 4v/3) | nachgerechnet | synthetische Räume, keine Verfahren |
| Richtungsschranke: s − w ≤ v + D₃(λ) ≤ v + D₂(λ) ≤ v + D₁(λ), D₁(λ) = dim H_λ/H | hergeleitet, nachgerechnet | jede Richtung λ, kein Brent |
| Über jedem Körper ändert das an 1626/335 nichts | hergeleitet, nachgerechnet | – |
| R_{F₃}(⟨3,2,m⟩) ≥ 2677m/551 ≈ 4,85844 m, über 3303/680 ≈ 4,85735 (durch §8 überholt) | hergeleitet, Zertifikat exakt nachgerechnet | Opus' Moore-Lemma (nicht gegengelesen) und übernommene Lean-Zeilen |
| **Nachtrag, Punktepaar-Lemma:** über F₃ gilt 2(2s − n) + q_Y ≤ g + 2d, über F₂ gilt 2(2n − m) + q_Y ≤ g + 2d | hergeleitet; Injektivität und Moore-Identität nachgerechnet | F_q-rationale linke Faktoren; übernommen: Lean `first_budget`, `linear_form_zero`, Θ injektiv auf J³ |
| **Nachtrag: R_{F₃}(⟨3,2,m⟩) ≥ 345m/71 ≈ 4,85915 m**, ohne Opus' Lemma auf I und ohne §4 | hergeleitet, Zertifikat exakt nachgerechnet | Punktepaar-Lemma und die Lean-Zeile h11 |
| Nachtrag: über F₂ und F₃ folgt g_H − h₂* ≤ 2(5m − r) + d + e + h* − w + (g + 2d − q_Y)/2 | hergeleitet | wie das Punktepaar-Lemma |
| Mit Opus' Prosa-Zeile N2 dazu: 141/29 ≈ 4,86207 | nachgerechnet | zusätzlich N2 (Prosa, nicht gegengelesen) |
| Kein neuer exakter ternärer Rang bis m = 80 | nachgerechnet | Profilarithmetik |
| Über F₂ kommt zum Kubik-Lemma nichts hinzu | hergeleitet | – |
| Gegenprobe an 16 Verfahren: alles gilt; die Schranke für s − w ist dort leer (s = 0) | nachgerechnet | – |

Die Abbruchregel greift nicht, weil λ = 4/3 < 2 ist. Eine Identität gibt es. Ihre neuen Defektgrößen g_H und h₂* konnte ich ohne Annahme an den Körper nicht durch g, d, e, h* beschränken (§7). Über F₂ und F₃ gelingt es auf einem anderen Weg (§8): Dort gilt s − v ≤ (g + 2d − q_Y)/2, das ist λ = 1 mit Defektterm.

## 2. Eingänge

**Übernommen.**
- Definitionen von V = F^r, J, H, W, I, S = JP₁, P_j, Δ, ρ_J, n, s, w, v, x, g, d, e, h* aus `chatgpt-steigung-39-8.md` §1 und `chatgpt-restprofile-9-11.md` §0.
- DIM1 x = v + g + 2d + 2e + h* und DIM2 5s = 3m − 8x + 10g + 15d + 15e + 5h* (dort zugeordnet zu `slope_dimension_identities`, Lean, ohne Annahme an die Charakteristik).
- Opus' Moore-Lemma 3w − w′ ≤ u_S ≤ g + 2d − q_Y über F₃ (`opus-kubik-fq.md` §3.4, hergeleitet dort, nicht gegengelesen, nicht in Lean) und die dort genannten Lean-Zeilen h7, h11, h15 von `slope_1626_moving`.
- Opus' Programme `lp_steigung.py`, `ilp_laengen.py` und `gf.py` (importiert, nicht verändert).

Lean habe ich nicht gebaut.

## 3. Die Identität

Schreibe J_k für die Kette J₀ = J, J₁ = H, J₂ = W, J₃ = I, J_{k+1} = {h ∈ J_k : a₁h, a₂h ∈ J_k}. Es ist J_k = {h : P_k h ⊂ J}. Setze v₀ = m − n.

**Hergeleitet (Rohform, ohne Brent).** Die Folge

  0 → I → W³ → H³ → HP₁ → 0

mit k ↦ (a₂k, −a₁k, k), dann Δ, dann (h₀, h₁, h₂) ↦ h₀ + a₁h₁ + a₂h₂ ist bei I und W³ exakt (Kern von Δ auf W³ wie in `chatgpt-steigung-39-8.md` §2) und bei HP₁ surjektiv. In der Mitte ist H³₀ der Kern, ρ_H = 3n − dim HP₁, und Δ(W³) ⊂ H³₀ hat den Rang 3s − w. Setze

  h₂* = ρ_H − (3s − w) ≥ 0,  g_H = dim J/HP₁ = m − dim HP₁ ≥ 0 (wegen HP₁ ⊂ J).

Dann 3n − m + g_H = 3s − w + h₂*, also

  **(ID) s − w = 2v − v₀ + g_H − h₂*.**

Das ist das Gegenstück zur J-Stufe. Dort lautet dieselbe Rechnung v = 2v₀ − (r − m) + (3m + g) − h*, wobei 3m + g = dim V/S aus Brent kommt (S ⊂ K′). Auf der H-Stufe steht an der Stelle von 3m + g die Größe g_H, und für sie liefert Brent zunächst nichts: HP₁ ⊂ J gilt aus der Definition von H.

**Hergeleitet (mit DIM).** Aus DIM1 und DIM2 folgt 5n = 3m − 3x + 5g + 5d + 5e, also v₀ = (2m + 3x)/5 − g − d − e und v − v₀ = −2(m − x)/5 − d − e − h*. Mit x = 5r − 24m ist (m − x)/5 = 5m − r. Eingesetzt:

  **(DIMH) w = s − v + 2(5m − r) + d + e + h* + h₂* − g_H.**

Folgerungen (hergeleitet):
- w ≥ s − λv ist gleichwertig zu g_H ≤ (λ − 1)v + 2(5m − r) + d + e + h* + h₂*.
- Die triviale Schranke g_H ≤ v₀ gibt genau λ = 2 (Opus' N1). Gleichheit w = s − 2v verlangt HP₁ = H, also v = 0. Die Zeile N1 ist für v > 0 nie scharf.
- λ = 1 folgt, sobald g_H ≤ 2(5m − r) + d + e + h* + h₂* gilt. λ = 0 hieße w = s; das ist nur eine Rechengröße.
- g_H ist das Maß dafür, wie viel von J nicht aus H kommt. h₂* ist der Koszul-Defekt der H-Stufe.

**Nachgerechnet.** (ID) in allen 33 synthetischen Räumen (`synthetisch.py`) und (ID), (DIMH) in allen 32 Läufen der Gegenprobe (`gegenprobe.py`).

## 4. Die Schranke λ = 4/3

Setze hf(0) = r − m und hf(k) = dim J_{k−1} − dim J_k für k ≥ 1, also hf(1) = v₀, hf(2) = v, hf(3) = s − w, hf(4) = w − w′.

**Satz (hergeleitet).** Für jeden Körper F, jeden Teilraum J ⊂ F^r und beliebige a₁, a₂ ∈ F^r gilt für alle k ≥ 0

  hf(k+1) ≤ hf(k) + ⌊hf(k)/(k+1)⌋.

Für k = 2: **s − w ≤ v + ⌊v/3⌋**. Für k = 1: v ≤ v₀ + ⌊v₀/2⌋. Für k = 3: w − w′ ≤ (s − w) + ⌊(s − w)/4⌋.

*Beweis.* Mit der Paarung ⟨x, y⟩ = Σ x_t y_t ist Multiplikation mit a_i selbstadjungiert. Für N = J^⊥ und N_k = P_k N gilt J_k^⊥ = N_k, denn h ∈ J_k heißt ⟨ph, ν⟩ = ⟨h, pν⟩ = 0 für alle p ∈ P_k, ν ∈ N. Also hf(k) = dim N_k/N_{k−1} (mit N_{−1} = 0). M = ⊕ N_k/N_{k−1} ist ein graduierter Modul über R = F[x₁, x₂], x_i wirkt durch a_i, und M ist im Grad 0 erzeugt, weil N_{k+1} = N_k + a₁N_k + a₂N_k. Schreibe M = R^c/K mit K homogen. Für eine Monomordnung auf R^c ist der Initialmodul in(K) = ⊕_p I_p e_p mit Monomidealen I_p ⊂ R, und R^c/in(K) hat dieselbe Hilbertfunktion wie M. Also hf = Σ_p h_p mit h_p der Hilbertfunktion von R/I_p. Für ein Monomideal I in zwei Variablen gilt h(k) ≤ k + 1, und wenn I ein Monom x₁^i x₂^{k−i} vom Grad k enthält, ist h(k+1) ≤ h(k): Ein Standardmonom x₁^a x₂^{k+1−a} hat a ≠ i, i + 1; teile es für a < i durch x₂ und für a > i + 1 durch x₁. Das ist eine injektive Abbildung in die Standardmonome vom Grad k. Also h_p(k+1) ≤ h_p(k) + 1, und der Zuwachs 1 tritt nur bei h_p(k) = k + 1 auf. Die Zahl solcher p ist höchstens hf(k)/(k+1). ∎

Der Satz ist der Sonderfall zweier Variablen der Macaulay-Schranke für Moduln (Hulett, Pardue, Gasharov; nur als Einordnung genannt, nicht gelesen). Er benutzt gegenüber der Kernzählung, dass a₁ und a₂ vertauschen. Brent, Rahmen und Körper kommen nicht vor. Die Schranke gilt daher auch im bewegten Rahmen und für jedes Verfahren.

**Hergeleitet.** Summiert: hf(k) ≤ (k+1)v/3 für k ≥ 2, also

  dim J_q ≥ s − (q + 5)(q − 2)/6 · v.

Das ersetzt Opus' Kernzählung j_q ≥ s − (2^{q−1} − 2)v: für q = 3 steht 4/3 statt 2, für q = 4 steht 3 statt 6, für q = 5 steht 5 statt 14, für q = 7 steht 10 statt 62.

**Nachgerechnet** (`synthetisch.py`, Ausgabe `synthetisch-ausgabe.jsonl`, Primkörper mit 32003 Elementen). In allen 33 Räumen gilt die Schranke auf jeder Stufe. Scharf ist sie im Modell „frei": J ein zufälliger Teilraum der Kodimension c in einem Koordinatenraum F^T. Dort ist hf = (·, 2c, 3c, 4c, 5c, …), also v = 3c und s − w = 4c für c = 1, 2, 3, 4. **Ohne Brent ist λ = 4/3 also nicht zu verbessern.** Im Polynommodell J = u·P_D ist dagegen s − w = v − 1.

Das freie Modell selbst ist kein Brent-Rahmen (hergeleitet): Dort ist S = F^T, also b_iJ ⊂ S ⊂ K′, im Widerspruch zu Θ(J³) ∩ K′ = 0. Ob eine abgeschnittene Fassung mit Brent verträglich ist, weiß ich nicht.

## 5. Die Richtungsschranke

Für eine Richtung λ = (λ₁, λ₂) sei a_λ = λ₁a₁ + λ₂a₂ und

  D_k(λ) = dim (J_{k−1} ∩ a_λ⁻¹J_{k−1}) / J_k.

D₁(λ) = dim H_λ/H mit H_λ = J ∩ a_λ⁻¹J wie in `chatgpt-restprofile-9-11.md` §0.

**Hergeleitet.** Für jedes k ≥ 1 und jede Richtung λ:
- hf(k+1) − hf(k) ≤ D_{k+1}(λ). Denn a_λ : J_k/J_{k+1} → J_{k−1}/J_k hat den Kern (J_k ∩ a_λ⁻¹J_k)/J_{k+1}.
- D_{k+1}(λ) ≤ D_k(λ). Denn für eine zweite Richtung μ, unabhängig von λ, bildet a_μ den Raum J_k ∩ a_λ⁻¹J_k nach J_{k−1} ∩ a_λ⁻¹J_{k−1} ab, und das Urbild von J_k ist J_{k+1}.

Also **s − w ≤ v + D₃(λ) ≤ v + D₂(λ) ≤ v + D₁(λ)**. Im freien Modell ist D_k(λ) = c für alle k, die Kette ist dort scharf.

**Hergeleitet (mit DIM).** Mit γ_λ = dim S/(J + a_λJ) ist dim H_λ = 2m − dim(J + a_λJ), also

  D₁(λ) = γ_λ − 2(5m − r) − d − e.

Insbesondere γ_λ ≥ 2(5m − r) + d + e für jede Richtung: J + a_λJ füllt S nie aus, wenn r < 5m. Eine obere Schranke für γ_λ aus Brent hätte λ = 1 plus Defektterm zur Folge. Ich habe keine.

**Nachgerechnet.** Beide Ungleichungen in allen synthetischen Räumen und allen Läufen der Gegenprobe, die Formel für D₁ in allen Läufen der Gegenprobe (Spalte GAM).

## 6. Folgen

### 6.1 Über jedem Körper

**Hergeleitet.** Keine Zeile von `slope_1626_moving` enthält w, v₀, g_H oder h₂*. Die neue Schranke hat w als freie Variable und ändert das LP nicht. **Nachgerechnet** (`lp.py`): A + MAC und A + MAC + JMAC (die Schranke eine Stufe höher, 2v ≤ 3v₀) geben weiter 1626/335. Für 1626/335 und seine LP-Kette folgt nichts.

### 6.2 Über F₃

**Hergeleitet, Zertifikat exakt nachgerechnet** (`lp.py`, Ausgabe `lp-ausgabe.txt`). Normierung m = 1, Ziel x = 5r − 24m, Zeilen wie bei Opus, aber MAC (3s − 4v − 3w ≤ 0) statt N1:

| Variante | Zeilen | Steigung |
|---|---|---|
| Bq (Opus) | A, Lq, N1 (λ = 2) | 3303/680 ≈ 4,85735 |
| **M** | **A, Lq, MAC (λ = 4/3)** | **2677/551 ≈ 4,85844** |
| M2 | M und N2 (Prosa) | 141/29 ≈ 4,86207 |
| M0 | nur DIM, L, MAC | 213/44 ≈ 4,84091 |
| zum Vergleich | λ = 1 | 345/71 ≈ 4,85915 |
| zum Vergleich | λ = 0 | 39/8 |

Zertifikat für M:

  85/551·h11 + 85/3306·h15 + 85/3306·Lq + 55/3306·MAC + 161/1653·DIM2, mit DIM1 eingesetzt,

ergibt 3306x ≥ 966m + 805g + 6290e + 2340h* + 765EE + 510aS + 5w, also x ≥ 161m/551 und **551 r ≥ 2677 m**. Das hängt an:
1. Opus' Moore-Lemma (nicht gegengelesen, nicht in Lean),
2. den übernommenen Lean-Zeilen h11, h15, `first_budget`,
3. dem Satz aus §4 (hier hergeleitet, nicht gegengelesen, nicht in Lean).

Das Optimum von M liegt bei v = 111/551, s = 148/551, w = 0, d = 25/551, q_Y = 50/551. Dort ist s = 4v/3, die Kette wäre im Grad 2 nach 3 frei vom Rang v/3 und I = 0.

**Allgemeines q** (nachgerechnet, Gleitkomma-LP mit rationaler Rundung): q = 5 gibt 9405/1937 ≈ 4,85545 (Opus: 4,85440), q = 7 gibt 835/172 ≈ 4,85465 (Opus: 4,85389). In Charakteristik 2 mit den Zeilen von `slope_165_moving`: q = 4 gibt 7104/1463 ≈ 4,85578 (Opus: 4,85452), q = 8 gibt 2024/417 ≈ 4,85372 (Opus: 4,85303).

**Ganzzahlig, nachgerechnet** (`lp.py`, zweiter Teil). Mit der ganzzahligen Zeile s − w ≤ v + ⌊v/3⌋ zusätzlich zu Opus' Zeilen ändert sich für 12 ≤ m ≤ 80 keine kleinste zulässige Länge. Die obere Schranke 5m − ⌊2m/25⌋ wird nur bei m = 13, 14 erreicht, wo sie schon vorher erreicht war. Bei (17, 83) überstehen dieselben 12 Profile. **Ein exakter ternärer Rang folgt nicht.**

### 6.3 Über F₂

**Hergeleitet.** Das Kubik-Lemma lautet 3s − w ≤ g + 2d − q_Y. Stärker würde es durch eine *untere* Schranke für s − w. §4 und §5 geben nur obere. Außerdem liegt das Gleichheitsprofil von 39/8 bei s = g = d = e = h* = 0, v = 3m/8 (`chatgpt-steigung-39-8.md` §3). Dort ist W = 0, und jede Aussage über W und I ist leer. Für F₂ folgt nichts.

## 7. Woran es hängt

**Hergeleitet.** Nach (DIMH) ist die einzige Größe, die w von s − v + 2(5m − r) + d + e + h* nach unten trennt, die Differenz g_H − h₂*. Gleichwertige Fassungen dessen, was fehlt:
- eine obere Schranke für g_H = dim J/HP₁ in v, r, m und den Defekten;
- eine obere Schranke für D_k(λ) mit einem k ≤ 3 in einer generischen Richtung;
- eine obere Schranke für γ_λ = dim S/(J + a_λJ).

Rein aus der Kette ist nach §4 nicht mehr zu holen als g_H − h₂* ≤ v₀ − 2v/3. Jede Verbesserung muss Brent benutzen. Den Ansatzpunkt sehe ich so: s − w > v erzwingt D₃(λ) > 0 in jeder Richtung, also zu jedem λ ein h ∈ W ∖ I mit a_λh ∈ W. Im freien Modell kommen solche h aus einem Koordinatenraum F^T ⊂ S, und der ist durch Θ(J³) ∩ K′ = 0 verboten. Ein Lemma „D₃(λ) ≤ Budget in g, d" gäbe λ = 1 mit Defektterm. Über einem beliebigen Körper habe ich es nicht. Über F_q benutzt §8 genau diesen Ansatzpunkt, aber in den Richtungen der rationalen Punkte: Die Elemente mit a_λh ∈ W sind dort kein Hindernis, sondern liefern selbst Elemente von S ∩ F^Ω.

**Nachgerechnet, Beispiel aus echten Verfahren.** In allen 16 Verfahren ist s = w = 0, h₂* = 0, D_k(λ) = 0 und HP₁ = H ⊕ a₁H ⊕ a₂H direkt, also g_H = v₀ − 2v. Beispiele:

| Verfahren | (m, r) | n | v₀ | g_H | 2(5m − r) + d + e + h* | γ_λ |
|---|---|---|---|---|---|---|
| `3x2x13-r64-z2-q13` | (13, 64) | 3 | 10 | 4 | 7 | 2 |
| `3x2x16-r79-gf2-binaryTerms16` | (16, 79) | 5 | 11 | 1 | 6 | 4 |
| `3x2x25-r123-gf3-gf3_25` | (25, 123) | 6 | 19 | 7 | 13 | 4 |

g_H ist dort nicht klein gegen v (7 gegen 6 bei m = 25), aber die Bedingung für λ = 1 ist erfüllt. Ein echtes Verfahren mit s > 0 gibt es im Repo nicht; an einem solchen ließe sich g_H − h₂* erst wirklich messen.

## 8. Nachtrag: eine Brent-Schranke über F_q (Punktepaar-Lemma)

Rückfrage nach der Lieferung: eine obere Schranke aus Brent für g_H − h₂* finden. Über F₂ und F₃ gibt es sie, über einem beliebigen Körper habe ich sie nicht (§8.5).

### 8.1 Aufbau

**Übernommen** (`opus-kubik-fq.md` §3.2). Die Zerlegung liege über F_q. Im Rahmen ist a(t) = S′(α_t + τβ_t)/λ_t mit α_t, β_t ∈ F_q³, τ^q ≠ τ, und b(t) ist ein Stellenskalar mal S′y(t), wobei y(t) im Spann von α_t, β_t liegt. Setze x̂ = S′⁻¹a = (α + τβ)/λ und n = α × β ∈ F_q³. Auf Y ist n = 0 und α, β, y sind proportional zu einem rationalen Punkt. Linearformen in x̂ sind Linearformen in a = (1, a₁, a₂).

Für einen rationalen Punkt e ∈ P²(F_q) sei Λ_e der Raum der Linearformen durch e, mit rationaler Basis ℓ, ℓ′. Setze

  G_e = ℓ^q ℓ′ − ℓ ℓ′^q.

Das ist bis aufs Vorzeichen das Produkt der q + 1 rationalen Geraden durch e.

**Hergeleitet, nachgerechnet.** G_e(x̂) = κ_e (τ − τ^q) ⟨e, n⟩ / λ^{q+1} mit einer Konstanten κ_e ≠ 0. Für e = e₀ ist das Opus' Identität für G₁₂; die übrigen e folgen durch einen rationalen Koordinatenwechsel. Insbesondere verschwindet G_e(x̂) auf Y. `punktepaar.py` prüft die Identität an jeder Stelle für alle 13 Punkte (q = 3) und alle 7 Punkte (q = 2).

Für einen Teilraum X ⊂ J sei

  𝒦_e(X) = {(h, h′) ∈ X² : ℓ′h = ℓh′},  ψ_e(h, h′) = ℓ^{q−1}ℓ′ h − ℓ ℓ′^{q−1} h′.

Zu (h, h′) ∈ 𝒦_e(X) gehört g = h/ℓ = h′/ℓ′ außerhalb der Stellen Y_e, die auf e liegen. Dort ist ψ_e(h, h′) = G_e(x̂)·g. Auf Y_e ist ψ_e = 0, weil beide Koeffizienten in e verschwinden. Der Punkt der Konstruktion: h und h′ müssen auf Y_e nicht verschwinden.

### 8.2 Das Lemma

**Lemma P (hergeleitet).** Die Zerlegung liege über F_q, der Rahmen sei wie oben. Für zwei verschiedene rationale Punkte e, e′ gilt:
1. ψ_e(𝒦_e(J)) ⊂ F^Ω.
2. ψ_e ⊕ ψ_{e′} ist auf 𝒦_e(J) × 𝒦_{e′}(J) injektiv.
3. Für X = J_{q−1} ist ψ_e(𝒦_e(X)) ⊂ S.

Also **dim 𝒦_e(J_{q−1}) + dim 𝒦_{e′}(J_{q−1}) ≤ u_S ≤ g + 2d − q_Y**, und dim 𝒦_e(J_{q−1}) ≥ 2 dim J_{q−1} − dim J_{q−2}.

*Beweis.* (1) steht in §8.1. (3): Die Koeffizienten von ψ_e sind Formen vom Grad q, und J_{q−1}P_q ⊂ S. Die Dimensionsschranke: 𝒦_e(X) ist der Kern von (h, h′) ↦ ℓ′h − ℓh′ auf X², und für X = J_{q−1} liegt das Bild in J_{q−2}.

(2): Sei ψ_e(h, h′) + ψ_{e′}(k, k′) = 0, mit g und g′ wie oben. Für u = e·g + e′·g′ ∈ V³ ist dann ⟨u, n⟩ = 0 an jeder Stelle. Wähle rationale Koordinaten mit e = e₀, e′ = e₁. Dann Λ_e = ⟨x₁, x₂⟩, Λ_{e′} = ⟨x₀, x₂⟩, und x₂ ist die rationale Gerade durch beide Punkte. Sei L : Λ_e → J die lineare Abbildung mit L(ℓ) = h, L(ℓ′) = h′ und L′ entsprechend für e′. Setze

  j̃ = (−L′(x₂), L(x₂), −L(x₁) + L′(x₀)) ∈ J³.

Außerhalb von Y_e ∪ Y_{e′} ist j̃ = x̂ × u. Dort ist ⟨y, j̃⟩ = ⟨u, y × x̂⟩, ein Stellenskalar mal ⟨u, n⟩, also null. Auf Y_e ist y proportional zu e, der Anteil L(x̂ × e) hat Werte in e^⊥, und der Anteil (x̂ × e′)g′ steht senkrecht auf x̂, das dort proportional zu e ist. Ebenso auf Y_{e′}. Also ⟨y, j̃⟩ = 0 überall. Für j = cof(S′)·j̃ ∈ J³ ist Θ(j) = Σ b_i j_i ein Stellenskalar mal ⟨y, j̃⟩, also null. Θ ist auf J³ injektiv, also j̃ = 0.

Damit L(x₂) = 0, L′(x₂) = 0 und L(x₁) = L′(x₀) =: h*. Aus der Paarbedingung x₂L(x₁) = x₁L(x₂) folgt x₂h* = 0. h* liegt in J und wird von einer Linearform ≠ 0 getötet, also h* = 0 (K35a). Also L = L′ = 0. ∎

**Übernommen:** Θ injektiv auf J³ (`decomp_W_Theta_eq_zero`, `lean/YangBounds/K327Decomp.lean`), K35a (`linear_form_zero`, `lean/YangBounds/SlopeFifteen.lean`, unter `Moves`), `first_budget`. Das Lemma selbst ist nicht in Lean und nicht gegengelesen.

**Folgerungen (hergeleitet).**
- q = 3, X = W: **2(2s − n) + q_Y ≤ g + 2d**, gleichwertig 2(s − v) + q_Y ≤ g + 2d.
- q = 2, X = H: **2(2n − m) + q_Y ≤ g + 2d**. Mit X = W auch 2(2s − n) + q_Y ≤ g + 2d.
- Allgemeines q: 2(2 dim J_{q−1} − dim J_{q−2}) + q_Y ≤ g + 2d. Gegenüber Opus' Lemma auf J_q sitzt das eine Stufe höher.

Das Lemma braucht I nicht. Der Verlust gegenüber „2s ≤ g + 2d" ist genau der Term −2v, wie bei λ = 1.

**Variante (hergeleitet, nicht nachgerechnet).** Mit Tripeln statt Paaren, also g mit Sym²Λ_e·g ⊂ H, und dem Faktor x₂ vor u geht derselbe Beweis über F₃ eine Stufe höher: 2(3n − 2m) + q_Y ≤ g + 2d. Am Optimum unten ist diese Zeile nicht aktiv.

### 8.3 Die Schranke für g_H − h₂*

**Hergeleitet.** Über F₂ und F₃ gilt nach §8.2 s − v ≤ (g + 2d − q_Y)/2. Mit (ID) und v₀ − v = 2(5m − r) + d + e + h*:

  **g_H − h₂* = (s − w) − 2v + v₀ ≤ 2(5m − r) + d + e + h* − w + (g + 2d − q_Y)/2.**

Das ist die gesuchte obere Schranke, mit g, d, e, h* und der alten Größe q_Y. Gleichwertig: s − w ≤ v + (g + 2d − q_Y)/2 − w, also λ = 1 mit einem Defektterm aus dem vorhandenen Budget.

### 8.4 Folgen

**Über F₃, hergeleitet, Zertifikat exakt nachgerechnet** (`lp_punktepaar.py`, Ausgabe `lp_punktepaar-ausgabe.txt`). R3 bezeichne die Zeile 2(s − v) + q_Y ≤ g + 2d.

| Variante | Zeilen | Steigung |
|---|---|---|
| M (§6.2) | A, Lq, MAC | 2677/551 ≈ 4,85844 |
| **Z** | **A, R3** | **345/71 ≈ 4,85915** |
| Z+ | A, R3, Lq, MAC | 345/71 |
| Z2 | Z+ und N2 (Prosa) | 1143/235 ≈ 4,86383 |
| Z0 | nur DIM, R3 | 63/13 ≈ 4,84615 |

Zertifikat für Z:

  10/71·h11 + 15/142·R3 + 7/71·DIM2, mit DIM1 eingesetzt,

ergibt 142x ≥ 42m + 35g + 270e + 100h* + 20bE + 40EE + 15q_Y + 20aS, also x ≥ 21m/71 und **71 r ≥ 345 m**. Das hängt an Lemma P (hier hergeleitet), der Lean-Zeile h11 und DIM. Opus' Lemma auf I und der Satz aus §4 werden nicht gebraucht. Das Optimum liegt bei v = 15/71, s = 18/71, d = 3/71.

**Ganzzahlig, nachgerechnet.** Mit R3 und der Zeile aus §4 zusätzlich zu Opus' Zeilen steigt die kleinste zulässige Länge für 12 ≤ m ≤ 80 gegenüber Opus an drei Stellen um eins: m = 57 (278), m = 64 (312), m = 78 (380). Die obere Schranke 5m − ⌊2m/25⌋ wird weiter nur bei m = 13, 14 erreicht. Bei (17, 83) überstehen dieselben 12 Profile. **Ein neuer exakter ternärer Rang folgt nicht.**

**Allgemeines q** (nachgerechnet, Gleitkomma-LP). Mit §4 ist 2 dim J_{q−1} − dim J_{q−2} ≥ s − (q² + 3q − 12)/6 · v für q ≥ 3. Das gibt q = 5: 26589/5476 ≈ 4,85555; q = 7: ≈ 4,85468; in Charakteristik 2 mit den Zeilen von `slope_165_moving` q = 4: 1248/257 ≈ 4,85603; q = 8: ≈ 4,85374.

**Über F₂** (nachgerechnet). Die Zeile 2(2n − m) + q_Y ≤ g + 2d ist neu, ändert aber 39/8 nicht: Das Gleichheitsprofil v = 3m/8, sonst null, erfüllt sie mit 4n − 2m = −m/2. Allein mit DIM gibt sie 29/6.

**Über jedem Körper:** nichts, siehe §8.5.

### 8.5 Was offen bleibt

**Hergeleitet.** Lemma P braucht Formen in einem Büschel Λ_e, die auf ganz Y verschwinden. Über F_q leisten das die q + 1 rationalen Geraden durch einen rationalen Punkt. Über einem unendlichen Körper gibt es keine Form beschränkten Grades, die auf allen rationalen Punkten verschwindet. Für eine Schranke von g_H − h₂* ohne Annahme an den Körper habe ich keinen Ersatz.

Offen ist auch, ob mehr als zwei Punkte mehr geben. Für drei Punkte in allgemeiner Lage habe ich nur wieder 2(2s − n) als untere Schranke für den Rang. Das Bild liegt stets in S ∩ F^Ω.

### 8.6 Gegenprobe zum Nachtrag

**Nachgerechnet** (`punktepaar.py`, Ausgabe `punktepaar-ausgabe.jsonl`). 11 Verfahren modulo 3 über GF(3⁹) und 9 Verfahren modulo 2 über GF(2¹⁴), je zwei Startwerte, 40 Läufe. Geprüft für alle rationalen Punkte und alle Punktpaare:
- die Identität für G_e an jeder Stelle,
- ψ_e(𝒦_e(J)) ⊂ F^Ω,
- die Injektivität von ψ_e ⊕ ψ_{e′} auf 𝒦_e(J) × 𝒦_{e′}(J),
- dim((ψ_e𝒦_e(J) + ψ_{e′}𝒦_{e′}(J)) ∩ S) ≤ u_S,
- auf der Stufe X = J_{q−1}: Bild in S, Budget, untere Schranke.

**Alle Prüfungen sind in allen 40 Läufen wahr.** Die Injektivität ist nicht leer: dim 𝒦_e(J) liegt zwischen 0 und 10, die Summe über ein Paar bis 20, und der Rang ist jedes Mal voll. Der Schnitt mit S ist überall null, passend zu u_S = 0. **Leer** ist dagegen die Stufe selbst: In allen Verfahren ist 𝒦_e(J_{q−1}) = 0 und die untere Schranke nicht positiv. Geprüft sind damit Moore-Identität, Lage in F^Ω und der Injektivitätsschluss, nicht die Ungleichung an einem Fall mit s > v.

## 9. Gegenprobe

**Nachgerechnet** (`gegenprobe.py`, Ausgabe `gegenprobe-ausgabe.jsonl`). Rahmen wie bei Opus (zufällige M ∈ GL₃, G ∈ GL₂, erste Spalte auf a₀ = 1 normiert), zwei Startwerte. Körper nach Ring der Datei: Z, Z[1/2], Z[1/6] über dem Primkörper mit 65521 Elementen, GF(3) über GF(3⁹), GF(2) über GF(2¹⁴).

Verfahren: aus `katalog-export/bausteine/` die zwölf Dateien über Z, Z[1/2], Z[1/6], GF(2), GF(3) (m = 3, 4, 5, 13 bis 18, 25) und aus `verfahren/` die vier Dateien `3x2x5` bis `3x2x8` (hk71). Die fünf Dateien über F₂(t) habe ich übersprungen.

Geprüft je Lauf: Brent vor und nach dem Rahmenwechsel, DIM1, DIM2, (ID), (DIMH), die Macaulay-Schranke auf allen Stufen, die Richtungskette in zwei Zufallsrichtungen, die Formel für D₁. **Alle Prüfungen sind in allen 32 Läufen wahr**, mit gleichen Werten über beide Startwerte.

**Scharf oder leer:**
- (ID), (DIMH) und die Formel für D₁ sind Gleichungen mit von null verschiedenen Termen (g_H zwischen 1 und 7, γ_λ zwischen 0 und 4). Sie prüfen etwas.
- Die Schranke s − w ≤ v + ⌊v/3⌋ ist überall **leer**, weil s = w = 0.
- Eine Stufe höher, v ≤ v₀ + ⌊v₀/2⌋, ist sie nicht leer, aber weit von scharf (etwa 6 ≤ 28 bei m = 25).
- Scharf ist die Schranke nur in den synthetischen Räumen (§4).
- Die Gegenprobe zum Nachtrag steht in §8.6.

## 10. Reproduktion

```
cd erkundung/char2-allgemein/fable-dimensionsformel-h
python3 synthetisch.py 1 > synthetisch-ausgabe.jsonl
python3 lp.py 80 > lp-ausgabe.txt
cd ../..
for s in 1 2; do python3 char2-allgemein/fable-dimensionsformel-h/gegenprobe.py $s \
  katalog-export/bausteine/*.json ../verfahren/3x2x*.json; done \
  > char2-allgemein/fable-dimensionsformel-h/gegenprobe-ausgabe.jsonl
# Nachtrag (§8)
python3 char2-allgemein/fable-dimensionsformel-h/lp_punktepaar.py 80
python3 char2-allgemein/fable-dimensionsformel-h/punktepaar.py 3 SEED DATEIEN   # modulo 3
python3 char2-allgemein/fable-dimensionsformel-h/punktepaar.py 2 SEED DATEIEN   # modulo 2
```

Die Dateilisten zu `punktepaar.py` stehen in den Zeilen von `punktepaar-ausgabe.jsonl` (Feld `datei`): modulo 3 die acht Verfahren aus Opus' Gegenprobe und `verfahren/3x2x6` bis `3x2x8`, modulo 2 `hk3` bis `hk5`, die drei GF(2)-Bausteine und dieselben drei aus `verfahren/`.

Python 3 mit numpy und scipy. `kette.py` enthält die Kette und die drei Prüfungen; es importiert `gf.py` aus `../opus-kubik-fq/`. Laufzeit zusammen wenige Minuten, der größte Teil im ganzzahligen Teil von `lp.py`.

## 11. Was ich nicht getan habe

- Lean nicht gebaut, nichts formalisiert. Der Satz aus §4 ist reine lineare Algebra über der Kette und läge nahe bei `finrank_HP1_le`.
- Opus' Moore-Lemma und die Lean-Zeilen nicht neu geprüft. 2677/551 steht und fällt mit ihnen.
- Keine obere Schranke für g_H, D_k(λ) oder γ_λ aus Brent über einem beliebigen Körper gefunden (§7, §8.5).
- Lemma P (§8) nicht formalisiert und nicht gegenlesen lassen. Die Variante mit Tripeln ist nur hergeleitet. An einem Fall mit s > v ist die Ungleichung nicht geprüft, weil es keinen gibt.
- Die Literatur zur Macaulay-Schranke für Moduln nicht gelesen; der Beweis in §4 ist eigenständig.
- Die fünf Verfahren über F₂(t) nicht geprüft. Kein Verfahren mit s > 0 gebaut.
- Kein Status, keine Einreichung.

Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen, Rechenblöcke unter fünf Minuten.
