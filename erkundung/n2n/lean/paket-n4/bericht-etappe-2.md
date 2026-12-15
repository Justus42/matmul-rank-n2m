Außerhalb der Stufen, ungeprüft, kein Status.

# Paket „n4“, Etappe 2: Basiswahl mit festem x₀, Quotient U = Y/D, (S_t), (Zahl) und Kopplung

Gegenstand ist der Auftrag `erkundung/n2n/auftrag-opus-lean-n4-etappe-zwei.md`. Die mathematische Vorlage ist wie in Etappe 1 `erkundung/n2n/chatgpt-n4-beweisfassung.md`, im Folgenden „die Prosa“, dazu `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md`, im Folgenden „der Moonshot“.

**Lesestand.** Der erste Commit mit dem Auftrag ist `77ab1bd`. Er kam mit dem Merge `2eb76e3` auf `main`, und auf `2eb76e3` habe ich aufgesetzt. Gelesen habe ich nur `CLAUDE.md` und die Leseliste des Auftrags:
- `bericht-etappe-1.md`;
- die Lean-Dateien in `paket-n4/` und die Bauliste;
- aus `paket-quadrat` und `paket-rechteck` die Definitionen, die ich brauchte (`genAlgR`, `GField`, `aform`, `bmap`, `φ_apply_apply_R`);
- Prosa §2.1 bis §3.4 und Moonshot §1 bis §3.

Unter `lean/YangBounds/` habe ich Signaturen und Beweise aus `YangN4Haupt`, `YangN4Lemma13` und `Lemma13Prime` gelesen, soweit ich sie verwende. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. In `versuche/` liegt nichts zu ⟨4,2,m⟩ in Lean. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis

Alle vier Punkte des Auftrags sind formalisiert, ohne `sorry`, nur mit Standardaxiomen. Punkt 1, die Basiswahl, geht durch, und zwar abstrakt nach der Normalisierung. Die Abbruchregel greift nicht. Einen Fehler in der Prosa habe ich nicht gefunden.

| Datei | Zeilen | Punkt | Inhalt |
|---|---:|---|---|
| `N4Basis.lean` | 412 | 1 | Sternabbildungen F_x, Ergänzungen von x₀ zu einer Basis, Invarianz von im L, rk H, D und ρ, (1) in jeder Ergänzung, h ≤ l + 3 |
| `N4Quotient.lean` | 567 | 2, 3 | U = Y/D, f_i, N_U, I, q, M, t, Invarianz von l und h, (S_t), (S), (Zahl) |
| `N4Coupling.lean` | 386 | 4 | E_y linear in y, G_x, U_*, (C), G_1(D) ⊆ M, Fall disjunkter Bilder, (Gdim), (P5) |

Die Bauliste hat drei neue Zeilen. Der Workflow bleibt unverändert, denn seine Pfade `paket-n4/**` und `paket-n4-module.txt` decken die neuen Dateien schon ab. Die Etappe kam auf 1 365 Zeilen; geschätzt hatte ich in §1.4 von Etappe 1 900 bis 1 300.

## 1. Punkt 1: Basiswahl in X mit festem x₀

### 1.1 Warum es trägt

In Etappe 1 hatte ich befürchtet, ein Basiswechsel am generischen Punkt gehe nur über die Matrix S, also über eine neue Normalform. Das ist nicht nötig.

Der Grund: Ein Basiswechsel von X, der x₀ festhält, ändert die Zerlegung gar nicht. Er ändert nur, welche drei Sternabbildungen man aus der linearen Familie x ↦ F_x herausgreift. Das ist eine invertierbare Umkombination F′ = ξF der Familie (F_1, F_2, F_3). Für solche Umkombinationen liegen in `lean/YangBounds/YangN4Lemma13.lean` schon `mixF` und die Abschätzungen
- `range_sumMap_mixF_le`, im L′ ⊆ im L;
- `finrank_range_skewExt_mixF_le`, rk H′ ≤ rk H, über die Abbildung c ↦ ξᵀcξ auf den alternierenden Matrizen, auch in Charakteristik 2.

Mit ξ⁻¹ in der Gegenrichtung werden daraus Gleichheiten. Yangs (1) gilt in der ursprünglichen Basis (`ineq1`) und überträgt sich damit auf jede Ergänzung. Das ist der Weg „Alternativ ist das Yang-Budget …“ aus Moonshot §3. Die koordinatenfreie Abbildung Λ²V_X ⊗ U → V_X ⊗ Q aus Moonshot §3 habe ich nicht formalisiert.

### 1.2 Die Sätze

Die Bezeichnungen sind die von Etappe 1:
- X = K^{d+1} mit x₀ = e₀;
- a_t(x) = `aform alg t x`, b_t(y) = β_t(emb y), Q = F^r/J;
- D = `commonKer alg`.

| Lean | Aussage | Prosa |
|---|---|---|
| `starMap alg x` | F_x(y) = [a(x) ⊙ b(y)] für jedes x ∈ X | §2.1 |
| `starMap_apply`, `starMap_eq_sum`, `starMap_add`, `starMap_smul`, `starMap_single_zero`, `starMap_single_succ` | F_x linear in x, F_{x₀} = 0, F_{e_{i+1}} = `Fq alg i` | §2.1 |
| `commonKer_eq_iInf_starMap` | D = ⋂_x ker F_x | Moonshot §1 |
| `isGreatest_starRank_iff` | ρ = max_x rk F_x ist das ρ von `YangN4Haupt` (`rkComb`) | §2.1 |
| `linearIndependent_cons_iff` | (x₀, w_1, …, w_d) ist genau dann eine Basis, wenn ξ = `tailMat w` invertierbar ist | §2.1 „Ergänze x₀ zu einer Basis“ |
| `starFamily_eq_mixF` | (F_{w_1}, …, F_{w_d}) = ξ · (F_1, …, F_d) | — |
| `range_sumMap_starFamily` | im L ist in jeder Ergänzung dasselbe | Moonshot §3, zweiter Schritt |
| `finrank_skewExt_starFamily` | rk H ist in jeder Ergänzung dasselbe | Moonshot §3, zweiter Schritt |
| `iInf_ker_starFamily` | D ist in jeder Ergänzung dasselbe | Moonshot §3 |
| `ineq1_starFamily` | d·m + h ≤ l + d·dim Q in jeder Ergänzung | §2.2 (1) |
| `exists_completion` | jedes x ∉ K x₀ ist erster Vektor einer Ergänzung | Moonshot §3, „neue erste Sternrichtung“ |
| `n4_h_le_l_add_three`, `n4_h_le_l_add_three_gen` | h ≤ l + 3 in jeder Ergänzung, bei r ≤ 6m + 1 | §2.2 (1) |

Die zentrale Aussage:

```lean
theorem finrank_skewExt_starFamily
    (hw : LinearIndependent K (Fin.cons (Pi.single 0 1) w : Fin (d + 1) → Fin (d + 1) → K)) :
    finrank K (LinearMap.range (skewExt (sumMap fun j => starMap alg (w j)))) =
      finrank K (LinearMap.range (Hq alg))
```

Sie gilt für jede normalisierte Zerlegung über jedem Körper, ohne (N1) und (N2), also auch am generischen Punkt `genAlgR alg`.

### 1.3 Zwei gleichnamige Definitionen

`YangN4Lemma13` hat eigene Kopien von `skewSpace`, `skewExt` und `sumMap` mit demselben Rumpf wie `YangN4Haupt`. `sumMap_l13` und `range_skewExt_l13` verbinden beide Fassungen. Die erste Brücke ist `rfl`. Die zweite ist eine Gleichheit der Bilder, denn die Definitionsbereiche sind verschiedene, aber definitionsgleiche Untermoduln. Die Sätze dieses Pakets sind in der Notation von `YangN4Haupt` formuliert.

## 2. Punkt 2: der Quotient U = Y/D

### 2.1 Abstrakter Teil

Der abstrakte Teil gilt für eine beliebige Familie F : Fin d → V → Q und einen Teilraum D ⊆ ⋂ ker F_i.

| Lean | Aussage | Prosa §2.2 |
|---|---|---|
| `kerD F` | D = ⋂ ker F_i | D |
| `qF F D hD i` | f_i : V/D → Q mit F_i = f_i ∘ π | f_i |
| `kerD_qF` | für D = ⋂ ker F_i gilt ⋂ ker f_i = 0 | „⋂ ker f_i = 0“ |
| `range_qF`, `range_comb_qF`, `rkComb_qF` | Einzel- und Kombinationsränge bleiben erhalten | „Einzel- und Kombinationsränge bleiben erhalten“ |
| `range_sumMap_qF` | im L bleibt erhalten | l |
| `range_skewExt_qF` | im H bleibt erhalten | „H̃ … hat Rang h“ |
| `ker_qF`, `finrank_ker_qF` | N_U = N/D, dim N_U + dim D = dim N | N_U = N/D |
| `finrank_quot_add` | dim U + dim D = dim V | — |
| `sCore_qF` | δ bleibt erhalten, f_j(N_U) = F_j(N) | — |

Der einzige nicht ganz kurze Beweis ist `range_skewExt_qF`. Eine alternierende Matrix über V/D lässt sich zu einer alternierenden Matrix über V heben: Man hebt die Einträge oberhalb der Diagonalen, setzt c_ji = −c_ij und die Diagonale null. Das geht in jeder Charakteristik.

### 2.2 U, I, M, t, q

U = Y/D ist basisfrei: `fX alg x : U → Q` ist für jedes x ∈ X erklärt. `fX_eq_qF` zeigt, dass für eine Ergänzung w die f_{w_j} die `qF` der Familie F_{w_j} sind.

Für eine Familie F : Fin (e+2) → V → Q mit F 0 in der Rolle von F_1 gilt:
- I = range (F 0), und f̄_j = `quotF F j` ist F_{j+1} modulo I;
- `mSpace F` = ⋂_j ker f̄_j ist M;
- `stackMap F` = (f̄_j)_j, und `tRank F` ist sein Rang, also t;
- `qRank F` = dim ∑_j im f̄_j ist q.

| Lean | Aussage |
|---|---|
| `tRank_add_finrank_mSpace` | t = dim U − dim M |
| `finrank_range_sumMap_eq` | l = ρ + q |
| `qRank_le_two_mul_tRank` | q ≤ 2t (bei e = 1) |
| `n4_quotient_ranks` | für ⟨4,2,m⟩ und jede Ergänzung: im L_U = im Lq, rk H_U = rk Hq, ρ und δ auf U gleich denen auf Y, ⋂ ker f_j = 0, dim U + s = m, dim N_U + s = dim N |

## 3. Punkt 3: (S_t) und (Zahl)

| Lean | Aussage | Prosa §2.2 |
|---|---|---|
| `star_bound` | 2ρ + δ + t ≤ h | (S_t) |
| `star_bound_doubled` | 3ρ + 2δ + l ≤ 2h | (S) |
| `finrank_ker_le` | dim N ≤ s + (e+1)·δ | Zählung für (Zahl) |
| `n4_star` | (S_t), t = dim U − dim M, q ≤ 2t, l = ρ + q, (S) für jede Familie f_1, f_2, f_3 auf U | (S_t), (S) |
| `n4_count`, `n4_count_gen` | 3ρ + 2δ ≤ l + 6, l ≤ m + 1, s + ρ ≤ m ≤ s + ρ + 2δ, dim N_U ≤ 2δ | (Zahl) |

In `n4_count` sind ρ = rk F_{w_1} und δ = dim(F_{w_2}(N) + F_{w_3}(N)) mit N = ker F_{w_1}, jeweils für eine beliebige Ergänzung (x₀, w_1, w_2, w_3).

**(S_t):** `core_count_prime` aus `lean/YangBounds/Lemma13Prime.lean` mit e = 1 gibt
2ρ + δ + rk H̄ ≤ h.
Dabei ist H̄ die alternierende Augmentation der beiden Abbildungen f̄_2, f̄_3. Für zwei Abbildungen ist H̄(c) = (f̄_3 c₀₁, −f̄_2 c₀₁). `finrank_range_skewExt_two` zeigt deshalb rk H̄ = rk(f̄_2, f̄_3) = t. In `core_count_prime` steckt der Beweisgang der Prosa: das Sternbild H(Γ), seine Dimension mindestens 2ρ + δ und die Projektion auf die hinteren Komponenten modulo I.

**(S)** folgt direkt aus `lemma13Prime_core` mit e = 1. Der Weg der Prosa über (S_t) und q ≤ 2t steht daneben, denn `qRank_le_two_mul_tRank` und `finrank_range_sumMap_eq` sind bewiesen.

**(Zahl)** braucht neben (S) noch drei Eingänge:
- h ≤ l + 3 aus Punkt 1;
- l ≤ dim Q ≤ m + 1, über `range_Lq_le_Kbar` und `finrank_Kbar` mit r ≤ 6m + 1;
- `finrank_ker_le` mit e = 1.

Für `finrank_ker_le` wird D als Kern von n ↦ (F_2 n, F_3 n) auf N gelesen, mit Werten in (F_2(N) + F_3(N))², wie in der Prosa.

## 4. Punkt 4: Kopplung

| Lean | Aussage | Prosa |
|---|---|---|
| `retMap alg h1 x` | y ↦ E_y x als lineare Abbildung D → Y, durch b(E_y x) = a(x) ⊘ u ⊙ b(y) | §3.1 „Die Familie hängt linear von y ab“ |
| `bmap_retMap`, `retMap_eq_of_isFamily` | dieselbe Abbildung wie jedes E_y mit (S_y) aus Etappe 1 | (S_y) |
| `retMap_single_zero`, `retMap_add`, `retMap_smul` | E_y x₀ = y, linear in x | (S_y) |
| `Gmap alg h1 x` | G_x : D → U, G_x(y) = π(E_y x) | §3.3 G_i, Moonshot §2 G_x |
| `Gmap_single_zero`, `Gmap_add`, `Gmap_smul` | G_{x₀} = 0, linear in x | Moonshot §2 |
| `coupling` | f_x G_{x′} = f_{x′} G_x für alle x, x′ | (C) |
| `Ystar`, `Ustar` | ∑_{y∈D} E_y(X) ⊆ Y und U_* = ∑_x G_x(D) ⊆ U | §3.3 |
| `map_bmap_Ystar` | b(∑_{y∈D} E_y(X)) = 𝒜 ⊙ b(D) | §3.3 |
| `commonKer_le_Ystar`, `map_mkQ_Ystar` | die Summe enthält D, ihr Bild in U ist U_* | §3.3 |
| `finrank_Ustar` | dim U_* + s = dim(𝒜 ⊙ b(D)) | (Gdim) |
| `iSup_range_Gmap_completion` | U_* = G_{w_1}(D) + … + G_{w_d}(D) für jede Ergänzung | §3.3, Moonshot §2 „hängt … nicht von der Ergänzungsbasis ab“ |
| `range_Gmap_le_mSpace` | G_1(D) ⊆ M | §3.3 „Aus (C) modulo I folgt stets G_1(D) ⊆ M“ |
| `range_le_mSpace_of_disjoint`, `n4_range_Gmap_le_mSpace_of_disjoint` | aus im f̄_2 ∩ im f̄_3 = 0 und ker f̄_2 = ker f̄_3 folgt G_2(D), G_3(D) ⊆ M | §3.3, letzter Satz |
| `Ustar_bound` | mit (QS) und s ≥ 2 gilt dim U_* ≥ 2n − 3 | — |
| `n4_P5` | dim U_* ≥ 5 bei s ≥ 2, für ⟨4,2,m⟩ am generischen Punkt | (P5) |

Die Aussage von (P5):

```lean
theorem n4_P5 (alg : BilinearAlgorithm K 4 2 m r) (hα : ∀ t, alg.alpha t ≠ 0)
    (hs : 2 ≤ finrank (GField K 3) (commonKer (genAlgR alg))) :
    5 ≤ finrank (GField K 3) (Ustar (genAlgR alg) (genSN1R alg hα))
```

Der Beweis kombiniert (P_s) aus Etappe 1 (`n4_multi_kernel_bound`, s + 5 ≤ dim 𝒜 ⊙ b(D)) mit (Gdim).

## 5. Sind (I1), (P7), (P_s) und (K5) am generischen Punkt dieselben Aussagen wie in der Prosa?

**Kurz: dieselbe Form, aber eine andere Normalform.** Die Lean-Sätze sagen über die Normalform `genAlgR alg` dasselbe, was die Prosa über ihre Normalform über K(z) sagt. Sie sagen nichts über die Normalform der Prosa selbst. Im Einzelnen:

1. **Körper und Normalform.** In der Prosa gilt:
   - F = K(z), X = F⁴;
   - a(x)_j = α_j(x p) mit p = (1, z), b(y)_j = β_j(v yᵀ) mit v = (−z, 1)ᵀ;
   - x₀ ist ein über F generisch gewählter Vektor mit invertierbarem u = a(x₀).

   In Lean gilt:
   - der Körper ist `GField K 3`, der Funktionenkörper in den 20 Einträgen von S (4 × 4) und T (2 × 2);
   - a_t(x) = α_t((S x) pᵀ) mit p = (T₀₀, T₀₁), b_t(y) = β_t(v yᵀ) mit v = T⁻¹e₁ (`genAlgR_avecs`, `genAlgR_beta_emb`);
   - x₀ ist e₀, also in den Koordinaten der Prosa die erste Spalte von S, ein generischer Vektor.

   Ein Lean-Vektor x entspricht dem Prosa-Vektor S x. Y wird nicht transformiert.
2. **Was gleich bleibt.** In beiden Normalformen gilt p·v = 0, also (Br) mit dem Ausgabekern. D, E_y, 𝒜 ⊙ b(D) sind in beiden Fällen dieselben Konstruktionen der jeweiligen Normalform:
   - D = ⋂_x ker F_x (`commonKer_eq_iInf_starMap`);
   - (S_y) ist `IsFamily`, mit u_t = a_t(x₀) = `avecsR alg t 0`;
   - 𝒜 ⊙ b(D) ist `prodSpan`.

   Die Aussagen sind invariant unter dem Koordinatenwechsel x ↦ S x, denn es geht um Dimensionen von Bildern von E_y und um Teilräume von Y und F^r. Die Ableitung (∂/∂T₀₁ statt d/dz) kommt nur im Beweis von (QS) vor (`quadPolar_genAlgR`), nicht in den Aussagen von (I1), (P7), (P_s) und (K5).
3. **Was sich unterscheidet: die Zahlen.** Die Größen s, ρ, l, h, δ der beiden Normalformen müssen nicht übereinstimmen. Ränge von Matrizen mit Einträgen in den Parametern sind am generischen Punkt maximal. Eine Spezialisierung auf K(z) mit p = (1, z) kann kleinere Ränge haben, und damit auch einen größeren Kern D.

   Das schadet nicht, solange der ganze Widerspruchsbeweis in einer einzigen Normalform geführt wird. Genau das ist der Plan: Alle Etappen arbeiten an `genAlgR alg`, und die Endaussage R(⟨4,2,m⟩) ≥ 6m + 2 spricht über keine Normalform. Ein Satz der Prosa über die K(z)-Normalform folgt aus den Lean-Sätzen aber nicht unmittelbar. Er bräuchte eine Spezialisierung, die das Paket nicht enthält und nicht braucht.
4. **Wo die Lean-Fassungen allgemeiner sind:**
   - (I1) verlangt nur zwei unabhängige y′, y″ mit Rückkehrabbildungen E′, E″. Dass y′, y″ dann in D liegen, folgt aus (S_y), und umgekehrt hat jedes y ∈ D ein E_y (`n4_exists_family`). Das ist dieselbe Voraussetzung wie „y′, y″ ∈ D unabhängig“.
   - (P7) gilt für jeden Teilraum D′ ⊆ D, der zwei unabhängige Vektoren enthält, als Ungleichung. Die Gleichheit für den zweidimensionalen Teilraum steht in `prodSpan_pair_eq`.
   - (P_s) gilt für jeden Teilraum des gemeinsamen Kerns mit Dimension ≥ 2, nicht nur für D.
   - Keiner der vier Sätze braucht r = 6m + 1. Die Prosa setzt das durchgehend voraus.
5. **Wo die Lean-Fassungen eine Voraussetzung explizit machen:** `hα : ∀ t, alg.alpha t ≠ 0`. Die Prosa setzt alle Faktoren als von null verschieden voraus (mit Yangs Satz 2). Im Endschluss stellt `removeZeroAlpha` das her (Etappe 1, Abweichung 8).

Ergebnis des Abgleichs: Die Lean-Aussagen von (I1), (P7), (P_s) und (K5) sind die Aussagen der Prosa, übertragen auf die generische Normalform, an einzelnen Stellen allgemeiner. Abweichend ist nur die Normalform, an der sie gelten. Für das Gesamtziel ist das unschädlich, solange auch die übrigen Etappen an `genAlgR alg` geführt werden.

## 6. Abweichungen von der Prosa in dieser Etappe

1. **Basiswahl ohne neue Normalform.** Die Prosa identifiziert H in der Basis (x₀, x₁, x₂, x₃) über die Basiswechsel S_X, S_2 mit Yangs Normalform und wendet Yangs (1) dort an (§2.2). Lean wendet (1) in der ursprünglichen Basis an und überträgt h und l über die Invarianz unter ξ (Abschnitt 1.1). Das ist der alternative Weg des Moonshots. Eine erneute Normalisierung mit (N1) und (N2) für die neue Basis ist dafür nicht nötig.
2. **Ergänzung als Familie w** mit linear unabhängigem (x₀, w), nicht als vier gewählte Vektoren. Das Kriterium ist `linearIndependent_cons_iff`: Die Matrix der hinteren Koordinaten ist invertierbar.
3. **Keine Maximalität und keine Generizität von x₁.** (S_t), (S) und (Zahl) gelten für jede Ergänzung, mit ρ = rk F_{w_1} und δ zu dieser Ergänzung. Die Prosa wählt x₁ generisch maximalrangig. Ihre Aussagen sind der Spezialfall. Dass eine maximalrangige erste Richtung existiert, geben `isGreatest_starRank_iff` und `exists_completion`.
4. **t als Rang von (f̄_2, f̄_3)** statt von (f̄_3, −f̄_2). Beide haben den Kern M, also denselben Rang; t = dim U − dim M ist bewiesen.
5. **(S) aus `lemma13Prime_core`**, nicht aus (S_t) und q ≤ 2t. Beide Bausteine des Prosa-Wegs sind trotzdem bewiesen.
6. **(Zahl) mit r ≤ 6m + 1** statt r = 6m + 1.
7. **U basisfrei**, als Y / `commonKer alg`, mit f_x für jedes x. Die abstrakten Sätze sind für jeden Teilraum D ⊆ ⋂ ker F_i formuliert. Die Prosa nimmt U = Y/D zu ihrer gewählten Basis, was dasselbe U ist.
8. **E_y als lineare Abbildung in y** (`retMap`), definiert über die Injektivität von b. Die Prosa spricht von einer Familie von Abbildungen E_y und stellt die lineare Abhängigkeit von y fest. `retMap_eq_of_isFamily` verbindet beide Lesarten.
9. **U_* basisfrei** als ∑_x G_x(D). Die Gleichheit mit ∑_j G_{w_j}(D) für jede Ergänzung ist bewiesen.
10. **G_1(D) ⊆ M für jede Familie w** und allgemeines n, nicht nur für eine Basis. Der Fall disjunkter Bilder steht abstrakt für beliebige f_i, G_i mit (C), dann für n = 4.
11. **(P5) zusätzlich allgemein:** dim U_* ≥ 2n − 3 bei s ≥ 2 und (QS) (`Ustar_bound`).

## 7. Lesung der Prosa an den formalisierten Stellen

Ich habe die Schritte der Prosa in §2.2 (letzte drei Absätze) und §3.3 sowie Moonshot §2 und §3, zweiter Schritt, mit den Lean-Beweisen verglichen. Einen Fehler habe ich nicht gefunden. Im Einzelnen:
- **(S_t).** Die Prosa sagt, Π habe „auf dem ganzen Bild von H̃ exakt Rang t“. Für die Ungleichung braucht man nur, dass das Bild von Π die Dimension t hat. Lean benutzt im H̄ ⊆ Π(im H̃) und rk H̄ = t.
- **(Zahl).** Die Zählung stimmt. Gezeigt ist auch dim N_U ≤ 2δ. Die Gleichung dim N_U = dim U − ρ ist die Dimensionsformel für f_1, mit rk f_1 = ρ (`range_qF`).
- **(Gdim).** Die Gleichung stimmt: b ist injektiv, die Summe der E_y(X) enthält D, und ihr Bild in U ist U_*.
- **Moonshot §3, zweiter Schritt.** Die Invarianz von l und h unter Basiswechseln mit festem x₀ stimmt, in jeder Charakteristik.

## 8. Was fehlt und wie ich weiter zuschneiden würde

Aus den Punkten 1 bis 4 fehlt nichts.

Den Etappenplan aus §1.4 von Etappe 1 würde ich wie folgt anpassen:
- **Etappe 3** (Matrixbüschel §4.1, δ ≤ 2, §5.4 δ ≤ 1) kann direkt auf `starMap`, `fX`, `qF` und den Ergänzungen aufbauen. Das Büschel f₁ + λg ist `fX alg (w 0 + λ • x)`, linear in λ über `starMap_add` und `starMap_smul`. Das Polynomargument in λ braucht einen unendlichen Körper; `GField K 3` ist unendlich.
- **Etappe 4** (Moonshot §3, dritter Schritt) braucht noch drei maximalrangige Richtungen, die mit x₀ eine Basis bilden. Das ist ein Polynomargument über dem unendlichen Körper, wie die Wahl von S in `lemma6`. Danach ist der Schritt δ = 0 kurz: (SSk) für jede maximalrangige Richtung, `range_Gmap_le_mSpace`, `iSup_range_Gmap_completion` und `n4_P5`.
- Die Größenschätzungen der Etappen 3 bis 6 bleiben. Der Zuschnitt ändert sich nicht.

## 9. Workflow, Bauliste und Bau

**Bauliste.** Die drei neuen Dateien stehen in `erkundung/n2n/lean/paket-n4-module.txt` nach `N4Barrier`, in der Reihenfolge `N4Basis`, `N4Quotient`, `N4Coupling`. `N4Basis` importiert `N4Barrier` und `Lemma13Prime` aus `lean/`. Keine übernommene Datei ist geändert, auch nicht `N4Quadric` oder `N4Barrier`.

**Workflow.** Unverändert.

**Lokaler Ablauf.** Die Schritte des Workflows habe ich mit `.github/scripts/erkundung_pakete.py` und der neuen Liste nachgespielt:
- `stage` hat alle 14 Dateien kopiert;
- `lake build` der 14 Module endete mit Exit 0;
- in den N4-Dateien gibt es keine Warnung;
- `sorry-check` meldet `SORRY-COUNT|0`;
- `gen-axioms` und `axiom-report` melden `AXIOM-SUMMARY|theorems=352|nonstandard=0`.

Danach habe ich die Kopien unter `lean/YangBounds/` wieder entfernt; `git status` zeigt unter `lean/` nichts. In Actions läuft das Paket mit dem Pull Request.

**Axiome.** `#print axioms` am Ende der drei neuen Dateien, lokal:

| Satz | Axiome |
|---|---|
| `YangBounds.N4.range_sumMap_mixF_eq` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.finrank_range_skewExt_mixF_eq` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.iInf_ker_mixF_eq` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.range_rkComb_mixF` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.starMap_apply` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.commonKer_eq_iInf_starMap` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.isGreatest_starRank_iff` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.linearIndependent_cons_iff` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.range_sumMap_starFamily` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.finrank_skewExt_starFamily` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.iInf_ker_starFamily` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.ineq1_starFamily` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.exists_completion` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_h_le_l_add_three` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_h_le_l_add_three_gen` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.kerD_qF` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.rkComb_qF` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.range_sumMap_qF` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.range_skewExt_qF` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.finrank_ker_qF` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.sCore_qF` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.tRank_add_finrank_mSpace` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.finrank_range_sumMap_eq` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.finrank_range_skewExt_two` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.star_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.qRank_le_two_mul_tRank` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.star_bound_doubled` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.finrank_ker_le` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_quotient_ranks` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_star` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_count` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_count_gen` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.bmap_retMap` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.retMap_eq_of_isFamily` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.retMap_single_zero` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.retMap_add` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.retMap_smul` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.Gmap_single_zero` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.coupling` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.map_bmap_Ystar` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.commonKer_le_Ystar` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.map_mkQ_Ystar` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.finrank_Ustar` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.iSup_range_Gmap_completion` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.range_Gmap_le_mSpace` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_range_Gmap_le_mSpace_of_disjoint` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.Ustar_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_P5` | `propext`, `Classical.choice`, `Quot.sound` |

Der Axiom-Schritt des Workflows prüft jeden Satz der 14 Module, auch die Hilfssätze. Er meldet keinen Satz mit anderen Axiomen als diesen dreien; einige Sätze brauchen weniger. Das Paket benutzt weder `sorryAx` noch eigene Axiome oder `native_decide`.

## 10. Offene Punkte

- **Nicht geschafft, nicht im Paket:** nichts aus diesem Auftrag.
- **Prüfung.** Prüfen müsste man vor allem die Definitionen und die Aussagen der `n4_*`-Sätze, also ob sie die Prosa-Objekte richtig wiedergeben:
  - `starMap`, `tailMat` und die Ergänzungsbedingung;
  - `kerD`, `qF`, `fX`;
  - `stackMap`, `mSpace`, `tRank`, `qRank`;
  - `retMap`, `Gmap`, `Ystar`, `Ustar`.

  Die Beweise hat Lean geprüft.
- **Abschnitt 5** ersetzt keine unabhängige Lesung von (I1); das sagt auch der Auftrag.

## Verbrauch

| Posten | Wert |
|---|---|
| Subagenten | 0 |
| Fremdmodell-Anfragen | 0 |
| längster Rechenblock | Neubau der Abhängigkeiten aus `lean/YangBounds/` nach dem Wechsel auf den neuen `main`, etwa vier Minuten |
| Paketbau | unter einer Minute pro neue Datei |
