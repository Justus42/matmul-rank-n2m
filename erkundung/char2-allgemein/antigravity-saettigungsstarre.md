Außerhalb der Stufen, ungeprüft, kein Status.

# Sättigungsstarre ohne Aufzählung (über Zweifarbenrelationen)

Antigravity (Auftrag `antigravity-saettigungsstarre`), 26.12.2026. Lesestand: `main` bei `8671d9b`. Keine Subagenten, keine Fremdmodelle.

**Kennzeichnung.** *hergeleitet*: in diesem Bericht vollständig von Hand hergeleitet. *nachgerechnet*: durch `erkundung/char2-allgemein/antigravity-saettigungsstarre/run.sh` reproduzierbar überprüft. *übernommen*: aus den genannten Quellen der H5-Kette. *vermutet*: nicht abschließend belegt.

**Kurzname der Quellen.** Pfade mit Präfix `CA/` meinen `erkundung/char2-allgemein/`. `SAT` = `CA/chatgpt-14-3-h5-saettigung.md`, `UNG` = `CA/chatgpt-14-3-h5-ungesaettigt.md`, `GL` = `CA/opus-gegenlesung-h5-kette.md`, `KD` = `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md`.

## 0. Ergebnis in Kürze

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| **Hauptsatz (Sättigungsstarre ohne Aufzählung):** `b_c = v_c` in allen drei Farben, damit `β_c = w_c` nach S* (1) | hergeleitet | (i) `d_J = β − m ≤ 9`, beliebiges `k`, ohne `ℰ`; (ii) `k = 0`, `d_J ≤ 11` (sowie `d_J = 12` bei `m_rel ≥ 11`); (iii) **`d_J = 10`, `k ≤ 1`** (H5: `κ₀ = 11`, ersetzt die 3 505-Modelle-Aufzählung aus `SAT` §2.3) |
| Zwei-Farben-Mindestgröße `|U| ≥ 6` (ohne `ℰ`) bzw. `|U| ≥ 8` (bei `k = 0`) | hergeleitet | jede nichtnullige Zweifarbenrelation `U` unter K4, `f₁ ≤ 1`, Satz D und (für `|U| ≥ 7`) Ausrichtung + Lemma S |
| Abgleich an Dots 3 505 Inaktivmodellen (`SAT/ref/inactive.jsonl`) | nachgerechnet | alle Voraussetzungen und die Folgerung `b_c = v_c` (Zweifarben-Nullität exakt eins in jeder Farbe) bestätigt |
| **Grenze `g = 10` (`UNG` §5, `GL` Teil 2 Punkt 3):** reine Dimensionsbilanz `D̃: X → F₂² ⊗ N` gegen `h = 5` führt ohne aktive `KV`/Schlüsselmaske **nicht** auf einen Widerspruch | hergeleitet, nachgerechnet | zwei explizite Modelle `c789` (`β = w = (7, 8, 9)`) und `c888` (`β = w = (8, 8, 8)`) mit `g = 10`, `b = 24`, `j = 14`, `h = 5`, `k = 0`, K4, `f₁ ≤ 1`, direktem `B^E` und exakter `D̃`-Faktorisierung |

**Bemerkung zum Geltungsbereich (hergeleitet).** Die Herleitung der Sättigungsstarre für H5 (`d_J = 10`, `κ₀ = 11`, `k ≤ 1`) kommt **ohne** `pattern9.txt`–`pattern11.txt`, **ohne** Orientierungsaufzählung, **ohne** Koeffizientenkern-Aufzählung und **ohne** Rohkernel-Hebung aus. Sie benutzt außerdem **weder** `h = 5` **noch** `j ≤ 14` **noch** die Registervoraussetzung `Σ(β_c − w_c) ≤ 1` direkt — letztere geht nur mittelbar über Punktdirektheit (P1) und Ausrichtung (P2) aus `GL` ein.

## 1. Rahmen und Eingänge

**Übernommen** (`SAT` §1, `GL` P1–P2, `KD` §§2–3).
- `A = F₂³`, `X = F₂^m`, `E = A ⊗ X`.
- `G = ⊕_{c,p} W_{c,p}` (äußerlich direkt, `dim G = β`), `s: G → X` surjektiv (`W = X`), `J = ker s` mit `d_J := dim J = β − m`. In H5: `m = 14`, `β = 24`, `d_J = 10`.
- `B^E = ⊕_c B_c ⊆ E` mit `B_c = ⊕_p p ⊗ W_{c,p}` ist direkt (Punktdirektheit, in H5 nach `GL` P1 aus `β_c − w_c ≤ 1` und `k ≤ 3`).
- `f_j ≤ 2j − 1` für `1 ≤ j ≤ 11` (Lemma S). Insbesondere gilt `f₁ ≤ 1`: Kein nichtnulliger Rechtsvektor `w ∈ X` liegt in zwei verschiedenen Gruppen `W_{c,p}` und `W_{c',p'}`.
- Auswertung `ℰ: X → A ⊗ N` mit `k = dim_{F₂} ker ℰ` (in H5: `k ≤ 1`) und **Ausrichtung**: Für jedes `w ∈ W_{c,p}` liegt `ℰ(w)` in `p ⊗ N` (`GL` P2). Für ein inaktives `Ω_i` mit linker Fano-Gerade `(ℓ_{i,0}, ℓ_{i,1}, ℓ_{i,2})` (`ℓ_{i,0} + ℓ_{i,1} = ℓ_{i,2}`, paarweise verschieden und nicht null) und Rechten `(ρ_{i,0}, ρ_{i,1}, ρ_{i,2})` gilt `ρ_{i,c} ∈ W_{c, ℓ_{i,c}}`, `ρ_{i,0} + ρ_{i,1} + ρ_{i,2} = 0` sowie `ℰ(ρ_{i,c}) = ℓ_{i,c} ⊗ ν_i` mit gemeinsamem `ν_i ∈ N`.
- `g_i ∈ J` ist das Gruppentupel von `Ω_i` (Eintrag `ρ_{i,c}` an `(c, ℓ_{i,c})`, sonst null); `T: F₂^{κ₀} → J`, `e_i ↦ g_i`.
- Die Kreuzklasse `β_i = [ℓ_{i,0} ⊗ ρ_{i,1}] = [ℓ_{i,1} ⊗ ρ_{i,0}] ∈ E/B^E` ist gegen alle sechs Farbpermutationen invariant.
- **(K4):** `β₁, …, β_{κ₀}` sind in `E/B^E` linear unabhängig. Insbesondere gilt `ρ_{i,c} ≠ 0` für alle `i, c` (`KD` §3.3 Schritt 0). Bei `k ≤ 1` folgt daraus auch `ν_i ≠ 0` (sonst lägen die beiden verschiedenen nichtnulligen Vektoren `ρ_{i,0}, ρ_{i,1}` in `ker ℰ`, gegen `dim ker ℰ ≤ 1`).
- **Satz D (`KD` §3.2–3.3):** Jedes nichtnullige Codewort von `ker T` hat Gewicht `≥ 9` und trifft (Schritt 2) mindestens sechs verschiedene Fano-Geraden.
- `R₂(14)` ist kein Eingang.

## 2. Zweifarbenrelationen: allgemeine Lemmata

### Lemma 1 (Sättigung und kurze Zweifarbenrepräsentation)

**Hergeleitet.** Sei `κ₀ = d_J + 1` mit `d_J ≤ 12` (also `κ₀ ≤ 13`).
1. Nach Satz D und der Griesmer-Schranke (`9 + ⌈9/2⌉ = 14 > κ₀`) gilt `dim ker T ≤ 1`. Wegen `dim J = d_J = κ₀ − 1` folgt `dim ker T = 1` und `T` ist surjektiv. Sei `M ⊆ {1, …, κ₀}` der Träger des einzigen nichtnulligen Codeworts von `ker T`, mit Gewicht `m_rel := |M| ∈ {9, …, κ₀}`.
2. Nach `SAT` S* (1) gilt `J ⊂ G_in` und `b_c − v_c = β_c − w_c` für alle Farben `c`.
3. Angenommen, `ker(s|_{G_c}) ≠ 0` für eine Farbe `c`; nach Umnummerierung der Farben sei `c = 2`. Wähle `0 ≠ h ∈ ker(s|_{G_2}) ⊆ J`. Weil `T` surjektiv ist, existiert `S ⊆ {1, …, κ₀}` mit `Σ_{i∈S} g_i = h`. Setze `S' := S Δ M`. Dann gilt auch `Σ_{i∈S'} g_i = h`, und wegen `h ≠ 0` sind `S` und `S'` beide nicht leer.
4. Für jedes `U ∈ {S, S'}` und jeden Fano-Punkt `p ∈ A \ {0}` gilt
   $$ \sum_{i \in U,\, \ell_{i,0} = p} \rho_{i,0} = 0, \qquad \sum_{i \in U,\, \ell_{i,1} = p} \rho_{i,1} = 0, \qquad \sum_{i \in U,\, \ell_{i,2} = p} \rho_{i,2} = h_{2,p}, $$
   und wegen `ℰ(ρ_{i,c}) = ℓ_{i,c} ⊗ ν_i` (mit `ℓ_{i,c} ≠ 0`) ebenso
   $$ \sum_{i \in U,\, \ell_{i,0} = p} \nu_i = 0, \qquad \sum_{i \in U,\, \ell_{i,1} = p} \nu_i = 0. $$
5. Weil `S Δ S' = M` und `S ∩ S' ⊆ {1, …, κ₀} \ M`, gilt
   $$ |S| + |S'| = m_{\text{rel}} + 2|S \cap S'| \le 2\kappa_0 - m_{\text{rel}} = 2 d_J + 2 - m_{\text{rel}}, $$
   also insbesondere
   $$ \min(|S|, |S'|) \le d_J + 1 - \lceil m_{\text{rel}}/2 \rceil \le d_J - 4. $$
   Für `d_J = 10` (`κ₀ = 11`) ergibt sich durch Parität:
   - `m_rel = 11`: `min(|S|, |S'|) ≤ 5`;
   - `m_rel = 10`: `min(|S|, |S'|) ≤ 5`, oder `|S| = |S'| = 6` mit `|S ∩ S'| = 1` (also `S ∪ S' = {1, …, 11}`);
   - `m_rel = 9`: `min(|S|, |S'|) ≤ 5`, oder (nach Tausch `S ↔ S'`) `|S| = 6`, `|S'| = 7` mit `|S ∩ S'| = 2` (also `S ∪ S' = {1, …, 11}`).

### Lemma 2 (bipartiter Graph, Koeffizientenrang und Lemma-S-Schranke)

**Hergeleitet.** Sei `U ⊆ {1, …, κ₀}` eine nichtleere Zweifarbenrelation mit `Σ_{i∈U} g_i = h ≠ 0` (Träger nur in Farbe 2). Setze `P₀ := {ℓ_{i,0} : i ∈ U}`, `P₁ := {ℓ_{i,1} : i ∈ U}`, `k₀ := |P₀|`, `k₁ := |P₁|`. Bilde den bipartiten Multigraphen `Γ(U)` auf der disjunkten Vereinigung `P₀ ⊔ P₁` mit je einer Kante `e_i` zwischen `ℓ_{i,0} ∈ P₀` und `ℓ_{i,1} ∈ P₁` für jedes `i ∈ U`.

1. **Mindestgrad ≥ 2.** Wäre eine Ecke `p ∈ P₀` nur mit einer einzigen Kante `i ∈ U` inzident, so wäre `ρ_{i,0} = 0`, gegen (K4). Ebenso für `q ∈ P₁`.
2. **Jede Zusammenhangskomponente `C` hat `k₀(C) ≥ 2`, `k₁(C) ≥ 2` und `|C| ≥ 4`.** Ist `C` eine nichtleere Vereinigung von Zusammenhangskomponenten, so erfüllt `C` selbst die Gruppengleichungen in den Farben 0 und 1. Wäre `P₀(C) = {p}`, so folgte
   $$ \sum_{i \in C} \beta_i = \sum_{i \in C} [p \otimes \rho_{i,1}] = \left[ p \otimes \sum_{q \in P_1(C)} \sum_{i \in C,\, \ell_{i,1}=q} \rho_{i,1} \right] = [p \otimes 0] = 0 \pmod{B^E}, $$
   gegen (K4). Symmetrisch `k₁(C) ≥ 2`. Mit (1) folgt `|C| ≥ 2 max(k₀(C), k₁(C)) ≥ 4`.
   Insbesondere gilt `|U| ≥ 4`, und für **`|U| ≤ 7` ist `Γ(U)` zusammenhängend**.
3. **Koeffizientenrang.** Die Gleichungen `Σ_{e_i ∋ v} ν_i = 0` sind die Knoten-Inzidenzgleichungen von `Γ(U)` über `F₂`. Eine lineare Kombination der Zeilen verschwindet genau dann, wenn ihr Koeffizientenvektor auf jeder Zusammenhangskomponente konstant ist. Die Inzidenzmatrix hat daher Rang `k₀ + k₁ − c(Γ(U))`. Für `N_U := span{ν_i : i ∈ U}` und `d_U := dim N_U` folgt
   $$ d_U \le |U| - k_0 - k_1 + c(\Gamma(U)), $$
   also für `|U| ≤ 7` (`c = 1`): `d_U ≤ |U| − k₀ − k₁ + 1`.
4. **Untere Schranke für `j_U`.** Sei `G_U ⊆ G` der von `{g_i : i ∈ U}` erzeugte Gruppenraum, `X_U = s(G_U)`, `b_U = dim G_U`, `j_U = dim X_U`. Für `|U| ≤ 8` sind die `g_i` (`i ∈ U`) nach Satz D linear unabhängig in `J ∩ G_U`, also `b_U − j_U ≥ |U|`. Andererseits gilt `ℰ(X_U) ⊆ A ⊗ N_U`, also `j_U ≤ 3 d_U + k` (und `j_U ≥ 1` wegen `ρ_{i,0} ≠ 0`). Sofern `j_U ≤ 11` (etwa `3 d_U + k ≤ 11`), liefert Lemma S (`b_U ≤ f_{j_U} ≤ 2 j_U − 1`):
   $$ j_U + |U| \le b_U \le 2 j_U - 1 \implies |U| + 1 \le j_U \le 3 d_U + k. $$

### Lemma 3 (Struktur bei `k₀ = 2` und Ausschluss von `k₀ = k₁ = 2`)

**Hergeleitet.** Sei `U` eine Zweifarbenrelation mit `h ≠ 0` und `k₀ = 2`, `P₀ = {p₁, p₂}`, `k₁ ≥ 2`. Für `a ∈ {1, 2}` und `q ∈ P₁` setze `T_{aq} := {i ∈ U : ℓ_{i,0} = p_a, ℓ_{i,1} = q}` und `Y_{aq} := Σ_{i∈T_{aq}} ρ_{i,1} ∈ W_{1,q}`. Die Farbgleichung an `q` gibt `Y_{1q} = Y_{2q} =: y_q ∈ W_{1,q}`.

1. **`P₁ ⊆ H := A \ span(p₁, p₂)`.**
   - Wäre `q = p_a`, so `T_{aq} = ∅`, also `y_q = 0`. Wegen `q ∈ P₁` ist `T_{(3−a)q} ≠ ∅`, und `Σ_{i∈T_{(3−a)q}} β_i = [p_{3−a} ⊗ 0] = 0 mod B^E`, gegen (K4).
   - Wäre `q = p₁ + p₂`, so `T_{1q} ∪ T_{2q} ≠ ∅` und `Σ_{i∈T_{1q}∪T_{2q}} β_i = [(p₁ + p₂) ⊗ y_q] = [q ⊗ y_q] ∈ B₁ ⊆ B^E`, gegen (K4).
2. **`T_{aq} ≠ ∅` für alle `a ∈ {1, 2}` und `q ∈ P₁`.** Wäre `T_{aq} = ∅`, so `y_q = 0` und `T_{(3−a)q} ≠ ∅`, also `Σ_{i∈T_{(3−a)q}} β_i = [p_{3−a} ⊗ 0] = 0 mod B^E`, gegen (K4).

(Symmetrisch bei `k₁ = 2`, `k₀ ≥ 2`.)

**Folgerung 3a (`k₀ = k₁ = 2` ist für jedes `h ≠ 0` unmöglich).** Setze `P₁ = {q₁, q₂} ⊆ H`. Da `H` eine affine Ebene mit Richtung `span(p₁, p₂)` ist, liegt `q₁ + q₂` in `{p₁, p₂, p₁ + p₂}`. Nach (1) (mit getauschten Farben 0, 1) gilt `q₁ + q₂ ∉ {p₁, p₂}`, also **`q₁ + q₂ = p₁ + p₂`**. Damit sind `r₁ := p₁ + q₁ = p₂ + q₂` und `r₂ := p₁ + q₂ = p₂ + q₁` zwei verschiedene Punkte. Mit `X_{ab} := Σ_{i∈T_{a,q_b}} ρ_{i,0}` gilt `X_{11} = X_{12} =: x₁`, `X_{21} = X_{22} =: x₂`, `Y_{11} = Y_{21} =: y₁`, `Y_{12} = Y_{22} =: y₂`. Folglich liegt der Träger von `h` in `{r₁, r₂}`, und
$$ h_{2, r_1} = (X_{11} + Y_{11}) + (X_{22} + Y_{22}) = x_1 + x_2 + y_1 + y_2 = (X_{12} + Y_{12}) + (X_{21} + Y_{21}) = h_{2, r_2}. $$
Wegen `h_{2,r₁} ∈ W_{2,r₁}`, `h_{2,r₂} ∈ W_{2,r₂}` und `r₁ ≠ r₂` erzwingt `f₁ ≤ 1` nun `h_{2,r₁} = h_{2,r₂} = 0`, also `h = 0`, Widerspruch. *(Ohne `ℰ`, ohne Satz D, für jede Größe `|U|`. Nachgerechnet auf allen 42 affinen Ebenenpaaren.)*

**Folgerung 3b (`|U| ≤ 5` ist unmöglich).** Nach Lemma 2(1) gilt `2 k_c ≤ |U| ≤ 5`, also `k₀, k₁ ≤ 2`. Nach Lemma 2(2) folgt `k₀ = k₁ = 2`, gegen Folgerung 3a. *(Ohne `ℰ` und ohne Lemma S.)*

### Lemma 4 (Eckenpunkt-Lemma: `(k₀, k₁) = (2, 3)` bei `k = 0`)

**Hergeleitet.** Sei `k = 0` (`ℰ` injektiv) und `U` eine Zweifarbenrelation mit `h ≠ 0` und `(k₀, k₁) = (2, 3)` (oder symmetrisch `(3, 2)`). Nach Lemma 3(1) ist `P₁ = {q₁, q₂, q₃} ⊆ H = A \ span(p₁, p₂)`. Die drei paarweisen Summen `q₁ + q₂`, `q₁ + q₃`, `q₂ + q₃` sind drei verschiedene nichtnullige Vektoren in `span(p₁, p₂) \ {0} = {p₁, p₂, p₁ + p₂}`, bilden also eine Bijektion auf diese Menge. Es gibt daher eine eindeutige „Ecke“ `q_b ∈ P₁` und eine Nummerierung `{q_a, q_c} = P₁ \ {q_b}` mit
$$ q_b + q_a = p_1, \qquad q_b + q_c = p_2 \quad (\text{also } p_1 + q_a = p_2 + q_c = q_b). $$
Setze `ν_t := Σ_{i∈T_{1,q_t}} ν_i = Σ_{i∈T_{2,q_t}} ν_i` für `t ∈ {a, b, c}`. Die Gleichung an `p₁` liefert `ν_a + ν_b + ν_c = 0`, also `ν_a + ν_c = ν_b`.
- Es gilt `ν_b ≠ 0`: Sonst wäre `ℰ(Y_{1,q_b}) = q_b ⊗ 0 = 0`, wegen `k = 0` also `Y_{1,q_b} = 0`, und nach Lemma 3(2) ist `T_{1,q_b} ≠ ∅`, sodass `Σ_{i∈T_{1,q_b}} β_i = [p₁ ⊗ 0] = 0 mod B^E` (K4) widerspräche.
- In Farbe 2 am Punkt `q_b` liegen sowohl `Σ_{i∈T_{1,q_a}} ρ_{i,2}` (mit Bild `q_b ⊗ ν_a`) als auch `Σ_{i∈T_{2,q_c}} ρ_{i,2}` (mit Bild `q_b ⊗ ν_c`). Ihre Summe `w₂ ∈ W_{2,q_b}` hat Bild `q_b ⊗ (ν_a + ν_c) = q_b ⊗ ν_b = ℰ(Y_{1,q_b})`.
- Wegen `k = 0` folgt `w₂ = Y_{1,q_b} ≠ 0` in `W_{1,q_b} ∩ W_{2,q_b}`, gegen `f₁ ≤ 1`. ∎

*(Nachgerechnet auf allen 84 Tripeln `P₁ ⊂ H`.)*

**Folgerung 4a (bei `k = 0` gilt `|U| ≥ 8`).** Nach Lemma 2(2), Folgerung 3a und Lemma 4 (samt Farbsymmetrie) gilt `k₀, k₁ ≥ 3` für jede Zweifarbenrelation `U` mit `h ≠ 0`. Für `|U| ∈ {6, 7}` ergibt Lemma 2(3) dann `d_U ≤ |U| − 5 ≤ 2`, also `j_U ≤ 3 d_U ≤ 6`, im Widerspruch zu Lemma 2(4) (`j_U ≥ |U| + 1 ≥ 7`). ∎

## 3. Hauptsatz: die Sättigungsstarre

**Satz (Sättigungsstarre, hergeleitet).** Unter den Eingängen von §1 sei `κ₀ = d_J + 1` mit `d_J = β − m ≤ 12`. Dann gilt **`b_c = v_c` für alle `c ∈ {0, 1, 2}`** (und damit `β_c = w_c` nach S* (1)) in jedem der drei Fälle:
- **(A)** `d_J ≤ 9`, für beliebiges `k` (ohne Auswertungsabbildung `ℰ`, ohne Lemma S);
- **(B)** `k = 0` und `d_J ≤ 11` (sowie `d_J = 12`, falls `m_rel ≥ 11`);
- **(C)** **`d_J = 10` (`κ₀ = 11`) und `k ≤ 1`** (der H5-Fall).

### Beweis

Nach Lemma 1 gibt es (bei Annahme `ker(s|_{G_2}) ≠ 0`) zwei nichtleere Zweifarbenrelationen `S` und `S' = S Δ M` mit demselben `h ≠ 0` und `|S| + |S'| ≤ 2 d_J + 2 − m_rel`.

- **Fall (A):** Aus `d_J ≤ 9` folgt `min(|S|, |S'|) ≤ d_J − 4 ≤ 5`, gegen Folgerung 3b.
- **Fall (B):** Aus `d_J ≤ 11` folgt `min(|S|, |S'|) ≤ 7` (ebenso für `d_J = 12, m_rel ≥ 11`, da `13 − ⌈11/2⌉ = 7`), gegen Folgerung 4a.
- **Fall (C) (`d_J = 10`, `κ₀ = 11`, `k = 1`):** Fall `k = 0` ist bereits durch (B) abgedeckt. Sei nun `k = 1`.
  Nach Lemma 1(5) haben wir `min(|S|, |S'|) ≤ 6`. Nach Folgerung 3b ist `min(|S|, |S'|) = 6`, womit **`m_rel = 11` sofort entfällt**.
  Setze o. B. d. A. `|S| = 6`. Nach Lemma 2(2) und Folgerung 3a gilt `(k₀, k₁) ∈ {(3, 3), (2, 3), (3, 2)}`:
  - Wäre `(k₀, k₁) = (3, 3)`, so liefert Lemma 2(3) `d_S ≤ 6 − 6 + 1 = 1`, also `j_S ≤ 3 + 1 = 4 < 7`, gegen Lemma 2(4).
  - Nach Tausch der Farben 0 und 1 ist daher **`(k₀, k₁) = (2, 3)`**. Nach Lemma 3(1)–(2) ist `P₀ = {p₁, p₂}`, `P₁ = {q₁, q₂, q₃} ⊆ H := A \ span(p₁, p₂)`, und `|T_{aq}| = 1` für alle sechs Paare `(a, q) ∈ P₀ × P₁` (`Γ(S) ≅ K_{2,3}`).
  - Nach Lemma 2(3)–(4) gilt `d_S = 2` und `j_S = 7`. Die Koeffizienten der Kanten `(p₁, q_t)` und `(p₂, q_t)` sind je gleich `ν_t` (`t = 1, 2, 3`) mit `ν₁ + ν₂ + ν₃ = 0` und `ν_t ≠ 0` (da `k = 1`); also sind `ν₁, ν₂, ν₃` die drei verschiedenen nichtnulligen Elemente von `N_S`.

  *(Hinweis: Dass `K_{2,3}` bei `k = 1` für sich genommen zulässig bleibt, zeigt das explizite Modell in §5: `b_S = 13`, `j_S = 7`, `f₁ ≤ 1`, direkt, K4, `dc = (0, 0, 1)`. Erst die Kopplung mit `S' = S Δ M` schließt `k = 1` aus.)*

  Beachte für die Gesamtbreite: `b = j + 10` und `j ≤ 3 dim(N_in) + 1`. Wäre `dim(N_in) ≤ 3`, so `j ≤ 10`, und Lemma S ergäbe `j + 10 = b ≤ 2j − 1`, also `j ≥ 11`, Widerspruch. Daher gilt **`dim(N_in) ≥ 4`**.
  In beiden verbleibenden Fällen (`m_rel ∈ {10, 9}`) gilt `S ∪ S' = {1, …, 11}`, also **`N_in = N_S + N_{S'}`**.

  **Unterfall `m_rel = 10`.** Nach Lemma 1(5) ist `|S'| = 6` und `|S ∩ S'| = 1`, sagen wir `S ∩ S' = {e}`. Nach demselben Argument wie für `S` gilt `d_{S'} = 2`. Wegen `0 ≠ ν(e) ∈ N_S ∩ N_{S'}` folgt
  $$ \dim(N_{\text{in}}) = \dim(N_S + N_{S'}) \le 2 + 2 - 1 = 3, $$
  im Widerspruch zu `dim(N_in) ≥ 4`.

  **Unterfall `m_rel = 9`.** Nach Lemma 1(5) ist `|S'| = 7` und `|S ∩ S'| = 2`, sagen wir `S ∩ S' = {e₁, e₂}` (`e₁ ≠ e₂`). Für `S'` gilt nach Lemma 2(2) und Folgerung 3a `(k₀', k₁') ∈ {(3, 3), (2, 3), (3, 2)}`:
  - Wäre `(k₀', k₁') = (3, 3)`, so liefert Lemma 2(3) `d_{S'} ≤ 7 − 6 + 1 = 2`, und wie oben `dim(N_in) ≤ 2 + 2 − 1 = 3`, Widerspruch.
  - Also `(k₀', k₁') ∈ {(2, 3), (3, 2)}` und nach Lemma 2(3) `d_{S'} ≤ 3`. Wegen `dim(N_S + N_{S'}) ≥ 4` folgt `dim(N_S ∩ N_{S'}) = 1`.
  - Insbesondere liegen `ν(e₁), ν(e₂) ≠ 0` im eindimensionalen Raum `N_S ∩ N_{S'}`, also **`ν(e₁) = ν(e₂)`**.
  - In `S` (`K_{2,3}`) sind die drei Werte `ν₁, ν₂, ν₃` paarweise verschieden; die einzigen zwei verschiedenen Kanten mit gleichem `ν` sind `(p₁, q_b)` und `(p₂, q_b)` für ein `b ∈ {1, 2, 3}`. Nach Umnummerierung von `P₁` sei `b = 1`:
    $$ e_1 = (p_1, q_1, p_1 + q_1), \qquad e_2 = (p_2, q_1, p_2 + q_1). $$
  - Setze `A := S \ {e₁, e₂}` (die vier Kanten `{p₁, p₂} × {q₂, q₃}`) und `B₀ := S' \ {e₁, e₂}` (fünf Kanten). Als Multimenge ist `M = A ⊔ B₀`.
  - Nach Lemma 3(1)–(2) besteht `S'` (in seiner Farbordnung `(2, 3)` bzw. `(3, 2)`) aus den sechs verschiedenen Kanten eines vollständigen `K_{2,3}` plus **einer** verdoppelten Kante.

  Nun zwei letzte Teilfälle *(beide zusätzlich in `verify.py` erschöpfend nachgerechnet: 54 + 36 + 36 = 126 Fälle)*:
  - **(i) `S'` hat `(k₀', k₁') = (2, 3)`.** Wegen `e₁, e₂ ∈ S'` gilt `{p₁, p₂} ⊆ P₀'`, also `P₀' = {p₁, p₂}`. Jedes Tripel von `M = A ⊔ B₀` hat seinen Farbe-0-Punkt in `{p₁, p₂}`. Eine Fano-Gerade durch `{p₁, p₂}` ist entweder `{p₁, p₂, p₁+p₂}` oder eine der je zwei weiteren Geraden durch `p₁` bzw. `p₂` — höchstens **fünf** verschiedene Geraden, gegen Satz D Schritt 2 (≥ 6 Geraden).
  - **(ii) `S'` hat `(k₀', k₁') = (3, 2)`.** Wegen `e₁, e₂ ∈ S'` gilt `q₁ ∈ P₁'` und `{p₁, p₂} ⊂ P₀'`. Schreibe `P₁' = {q₁, q_*}` und `P₀' = {p₁, p₂, p₃}`. Nach Lemma 3(1) liegt `P₀' ⊂ A \ span(q₁, q_*)`, insbesondere `p₁, p₂ ∉ span(q₁, q_*)`. Damit ist `q_* ∉ {q₁, p₁, p₂, q₁ + p₁, q₁ + p₂}`, es bleiben nur zwei Werte:
    - **(ii-a) `q_* = q₁ + p₁ + p₂`.** Dann `q₁ + q_* = p₁ + p₂`. Keine Gerade aus `A` enthält `p₁ + p₂` (da `q₂, q₃ ∉ span(p₁, p₂)`), und keine Gerade aus `S'` enthält `q₁ + q_* = p₁ + p₂` (da `P₀' ∩ span(q₁, q_*) = ∅`). Also meidet `M` alle drei Fano-Geraden durch `p₁ + p₂` und trifft höchstens **vier** Geraden, gegen Satz D Schritt 2.
    - **(ii-b) `q_* = p₁ + p₂`.** Setze `L := span(p₁, p₂) \ {0} = {p₁, p₂, p₁ + p₂}` und `H := A \ (L ∪ {0})`. Dann `p₃ ∈ H \ {q₁, q₁ + p₁ + p₂}`. Betrachte die achtelementige Multimenge `A ⊔ B₀'`, wobei `B₀'` die vier verschiedenen Kanten `(p₁, p₁+p₂), (p₂, p₁+p₂), (p₃, q₁), (p₃, p₁+p₂)` von `S' \ {e₁, e₂}` bezeichnet (also `M` vor Hinzunahme der einen verdoppelten Kante):
      1. *In `L`:* `A` trägt keine Farbe-2-Punkte in `L` bei. Die drei ersten Kanten von `B₀'` haben die Farbe-2-Punkte `p₂`, `p₁` und `p₃ + q₁ ∈ {p₁, p₂}` (da `p₃ ≠ q₁, q₁ + p₁ + p₂`), die vierte liegt in `H`. In `L` hat `A ⊔ B₀'` also die Vielfachheiten `(2, 1, 0)` — exakt **einen** Einzelpunkt in `L`.
      2. *In `H`:* Partitioniere `H` in die beiden Paare `Π₁ := {q₁, q₁ + p₁ + p₂}` und `Π₂ := H \ Π₁` (je Differenz `p₁ + p₂`). Für jedes `q ∈ {q₂, q₃}` bildet `{p₁ + q, p₂ + q}` das jeweils andere Paar `Π_{3−r}` zu `q ∈ Π_r`. Der vierte Farbe-2-Punkt von `B₀'` ist `r := p₃ + p₁ + p₂ ∈ H`.
         - Liegt `{q₂, q₃} = Π₂`, so trägt `A` zweimal `Π₁` (Vielfachheiten `2, 2` auf `Π₁`, `0` auf `Π₂`) bei, und wegen `p₃ ∈ H \ Π₁ = Π₂` liegt `r` in `Π₂` — ein Einzelpunkt in `H`.
         - Sonst liegt genau eines von `q₂, q₃` in `Π₁` und das andere in `Π₂`, sodass `A` alle vier Punkte von `H` je einmal trifft (vier Einzelpunkte); nach Hinzufügen von `r` verbleiben **drei** Einzelpunkte in `H`.
      3. Damit hat `A ⊔ B₀'` in Farbe 2 mindestens **zwei** verschiedene Einzelpunkte (einen in `L` und mindestens einen in `H`). Die eine verdoppelte Kante von `S'` erhöht die Vielfachheit nur **eines** Farbe-2-Punkts; folglich besitzt `M` in Farbe 2 mindestens einen Einzelpunkt, gegen (K4). ∎

### Warum `k = 2` nicht direkt derselbe Schluss ist

**Hergeleitet.** Bei `d_J = 10`, `m_rel = 10` und `k = 2` gibt `dim(N_in) ≤ 3` nur `j ≤ 3·3 + 2 = 11`, wo `b = j + 10 = 21 = f₁₁` Gleichheit erreicht. Unser Dimensionsschluss bricht daher exakt bei `k = 1` ab — genau dem Bereich, den H5 braucht.

## 4. Zum Fall `g = 10` (`UNG` §5, `GL` Teil 2 Punkt 3)

**Hergeleitet.** Im Fall `κ₀ = 10`, `g = 10` (`G_in = G`, `X_in = X`, `b = 24`, `j = 14`, `h = 5`) faktorisiert `D` über die lineare Abbildung
$$ \tilde{D}: X \longrightarrow \mathbb{F}_2^2 \otimes N, \qquad \tilde{D}(x) = d_c \otimes \nu \quad (x \in W_{c,p},\; \mathcal{E}(x) = p \otimes \nu). $$

**Was sich direkt ergibt:**
1. *Dimensionsbilanz von `D̃`.* Es gilt `dim im(D̃) = 2 dim(N_in) ≤ 10`, also `dim ker(D̃) = 14 − 2 dim(N_in) ≥ 4`. Ferner gilt `W_c ∩ ker(D̃) = ker(ν_c)` mit `dim(W_c ∩ ker(D̃)) ≥ w_c − 5` sowie `W_a ∩ W_b ⊆ ker(D̃)` für `a ≠ b`.
2. *Zweifarben-Untergrenze für `β_c − w_c = 1`.* Da `ker T = 0`, besitzt ein `0 ≠ h ∈ ker(s|_{G_2})` eine eindeutige Darstellung `h = Σ_{i∈S} g_i` (`S ⊆ {1, …, 10}`, kein `S' = S Δ M`). Nach Folgerung 3b gilt `|S| ≥ 6` allgemein, und nach Folgerung 4a gilt **`|S| ≥ 8` bei `k = 0`**; Größen `|S| ∈ {8, 9, 10}` (bzw. `{7, …, 10}` bei `k = 1`) werden dadurch aber nicht ausgeschlossen.

**Warum `D̃` gegen `h = 5` allein (ohne aktive `KV` / Schlüsselmaske) nicht widersprüchlich ist (nachgerechnet).** Es existieren explizite Zehn-Tripel-Konfigurationen mit `g = 10`, `b = 24`, `j = 14`, `h = 5`, `k = 0`, `f₁ ≤ 1`, direktem `B^E`, vollem (K4)-Kreuzrang `24 + 10 = 34` und wohldefinierter Abbildung `D̃` mit `dim im(D̃) = 10`, `dim ker(D̃) = 4`:
- **`c789`** (`β = w = (7, 8, 9)`, genau ein Profiltyp des `g = 10`-Registers in `SAT/ref/final-u0-*.jsonl`):
  `((1,4,5),1), ((1,4,5),2), ((1,5,4),4), ((1,5,4),8), ((2,4,6),16), ((2,5,7),16), ((3,4,7),16), ((3,5,6),28), ((1,7,6),1), ((1,7,6),7)`.
- **`c888`** (`β = w = (8, 8, 8)`):
  `((1,4,5),1), ((1,4,5),2), ((1,5,4),4), ((1,5,4),8), ((2,4,6),16), ((2,5,7),16), ((3,4,7),16), ((3,5,6),24), ((1,6,7),13), ((2,7,5),1)`.

In beiden Modellen wurden zudem alle Lemma-S-Schranken (`f_j ≤ 2j − 1` für `j ≤ 11`, `f₁₂ ≤ 22`, `f₁₃ ≤ 24`) auf sämtlichen Teilmengen der nichtleeren Gruppen überprüft (jeweils null Verletzungen). Nicht überprüft wurden beliebige nicht-gruppenausgerichtete Unterräume von `X` sowie die Verträglichkeit mit aktiven `KV`-Schlüsseln. Damit ist die Hängestelle für `g = 10` klar benannt: Eine reine Dimensionsbilanz zwischen `D̃` und `h = 5` trägt ohne die aktiven `KV`-Bedingungen (oder den Ausschluss der Restfälle `|S| ≥ 8`) nicht; in `UNG` §5 greift tatsächlich erst die Kopplung mit den aktiven Labels (`defect_direct`: 308 Verwerfungen, `rank10`: 628 Verwerfungen).

## 5. Nachrechnung und Gegenproben

**Nachgerechnet.** Ordner `erkundung/char2-allgemein/antigravity-saettigungsstarre/`:
- `verify.py` (Python 3, nur Standardbibliothek) und POSIX-`run.sh` (`PYTHONSAFEPATH=1 python3 -I`), Referenzen `ref/verify.out` und `ref/false.out`.
- Laufzeit: wenige Sekunden auf einem Kern, Rückgabecode 0, byteweiser Vergleich mit den Referenzen.

Kontrolliert werden:
1. **Alle 3 505 Inaktivmodelle** in `SAT/ref/inactive.jsonl`: Ausrichtung `ℰ(ρ_{i,c}) = ℓ_{i,c} ⊗ ν_i`, `ν_i ≠ 0`, `ρ_{i,c} ≠ 0`, `dim ker T = 1` mit Träger `{1, …, m_rel}` (`m_rel ∈ {9, 10, 11}`), `b − j = 10`, `11 ≤ j ≤ 14`, `f₁ ≤ 1`, direkter Spann `B^E`, (K4) mit Rang `b + 11`, sowie `b_c = v_c` und Zweifarben-Nullität exakt eins (jeweils nur `M`) in allen drei Farben. Verteilung nach `(k, m_rel, d, j)`:
   - `k = 0` (432 Modelle): `m_rel = 9`: `103` (`d=4, j=12`) + `170` (`d=5, j=13`); `m_rel = 10`: `64` + `66`; `m_rel = 11`: `19` + `10`.
   - `k = 1` (3 073 Modelle): `m_rel = 9`: `719` (`d=4, j=12`) + `1 056` (`d=4, j=13`) + `170` (`d=5, j=13`); `m_rel = 10`: `459` + `432` + `66`; `m_rel = 11`: `105` + `56` + `10`.
   - Summe nach `m_rel`: `2 218` (`9`), `1 087` (`10`), `200` (`11`), übereinstimmend mit `GL` Teil 1(c).
2. **Endliche Strukturchecks:** Folgerung 3a auf allen `42` affinen Ebenenpaaren; Lemma 4 auf allen `84` Tripeln `P₁ ⊂ H`; der `K_{2,3}`-Zeuge bei `k = 1` (`b = 13`, `j = 7`, `b_c = (4, 3, 6)`, `v_c = (4, 3, 5)`, besteht `f₁`, Direktheit, K4 und Gruppen-Lemma-S); sowie alle `54 + 36 + 36 = 126` Fälle der Teilfälle (i), (ii-a), (ii-b) bei `m_rel = 9, k = 1`.
3. **Die beiden `g = 10`-Modelle `c789` und `c888`** (vollständiger Check von `rg = 10`, `b = 24`, `j = 14`, `f₁ ≤ 1`, Direktheit, K4, exakter `D̃`-Faktorisierung mit `dim im D̃ = 10`, `dim ker D̃ = 4` und Gruppen-Lemma-S).
4. **Absichtlich verfälschte Gegenprobe (`verify.py --false`):** Lässt man in Folgerung 3a die Voraussetzung `f₁ ≤ 1` weg, erreicht die Vier-Tripel-Konfiguration `[(1,4,5), (1,7,6), (2,4,6), (2,7,5)]` vollen Kreuzrang `4` mit `h_{2,5} = h_{2,6} ≠ 0` (Bitmaske `15`). Das Programm gibt `FALSE_COUNTERTEST_DETECTED cross_rank=4 h5_eq_h6=True h5_mask=15` aus und endet mit Rückgabecode `1`; `run.sh` verlangt genau diesen Code und die bytegleiche Ausgabe.

## 6. Bedeutung für Lean und Offenlegung

**Vermutet (Formalisierung).** Der gesamte Beweis des Hauptsatzes in §§2–3 ist kurz, rein kombinatorisch-linear-algebraisch und vermeidet jede große Aufzählung (`122 430` Orientierungen, `3 505` Inaktivmodelle). Insbesondere ersetzen Lemma 1–4 und der kurze Abschluss in §3 den gesamten Schritt `SAT` §2 (einschließlich `relations.cpp` und `saturation.py`) für die Sättigungsstarre `b_c = v_c` und den Ausschluss von `u = 1` bei `κ₀ = 11`. Für `g = 10` bleibt der lineare Abschluss über `D̃` allein ohne die aktiven `KV`-Bedingungen offen (daher kein Versuchseintrag in `versuche/`, da das Hauptziel erreicht ist; die Grenze für `g = 10` ist hier explizit dokumentiert).

**Offenlegung und Verbrauch.** Gelesen wurden `CLAUDE.md`, der Auftrag, `SAT`, `UNG`, `GL`, `KD` sowie ausgewählte Quelldateien (`saturation.py`, `defect.py`, `defect_direct.py`, `rank10.py`, `map_control.py`, `pattern9.txt`–`pattern11.txt`, `ref/inactive.jsonl`, `ref/final-u0-*.jsonl`, `ref/map-control.json`, `ref/sat.out`, `ref/replay.out`). Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit deutlich unter einer Minute.
