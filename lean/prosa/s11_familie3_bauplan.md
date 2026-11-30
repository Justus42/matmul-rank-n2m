# Bauplan: untere Schranke 24k + 16 für ⟨3,2,5k+3⟩ in Lean (S11-01)

> **Hinweis vorab.** Diese Datei setzt keinen Status und enthält kein Prüfurteil. Die Prosa der Fremdmodelle unter `erkundung/astra-erweiterung/`, `erkundung/astra-erweiterung-3/` und `erkundung/gemini-frage/` und die Niederschrift `erkundung/s10-01-lemma-ungleichung.md` sind ungeprüft und gelten hier nicht als gegeben. Ich habe sie nur als Quelle des Wegs gelesen. Jeder Schritt unten ist entweder durch einen Lean-Satz auf `stufe11` gedeckt (Kennzeichen [L]) oder in diesem Auftrag Schritt für Schritt von Hand nachgerechnet (Kennzeichen [H]); Abschnitt 5 ordnet jeden Schritt zu. Nachrechnen von Hand ist keine Prüfung nach Abschnitt 5 des Protokolls. In diesem Auftrag entsteht kein Lean, keine Lean-Datei wird geändert, es wurde nichts gebaut. Den Status setzt nur der Orchestrator.

- Auftrag: S11-01, Stufe 11, Runde 1, Punkt 1 des Tors. Rolle: Formalisierer (Bauplan).
- Grundlage: `PROTOKOLL.md` Version 0.13 (Abschnitt 3, Stufe 11, dazu die Regeln der Stufen 6 und 8, Abschnitt 6), Lean-Bestand auf `stufe11` bei `c194805` (gleich `main` bei `c194805`).
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitte 3 (Stufen 6 bis 11), 6, 11; `STATUS.md`; `LOG.md` (alle Einträge vom 30.11.2026); `versuche/README.md` und die Dateiliste von `versuche/` (keine Datei zu V_0, zum Überschuss, zu ⟨3,2,5k+3⟩ oder zu den Stufen 8 bis 11); `lean/prosa/s8_familie_bauplan.md` ganz (Muster); `erkundung/s10-01-lemma-ungleichung.md` ganz; `erkundung/astra-erweiterung-3/openrouter/antwort.md` ganz. Aus `lean/`: `MatMulRank/ChallengeFamily.lean`, `MatMulRank/SolutionFamily.lean`, `MatMulRank/FamilyCheck.lean`, `comparatorFamily.json`; in `YangBounds/` ganz `FamDefs.lean`, `FamRestfall.lean`, `FamKern.lean`, `FamEndsatz.lean`, `FamSatzG.lean` (Kopf und Beweis bis Zeile 260), `FamV0.lean` ab Zeile 86, `FamGM.lean` ab Zeile 60; die Satzköpfe in `FamBasics.lean`, `FamBrent.lean`, `FamDelta.lean`, `FamFrame.lean`, `S8KppAnwendung.lean`, `S8KppDimBound.lean`, `K327Defs.lean`, `K327Fibers.lean` (`fiber_decomposition`, `interpolation`), `K327Decomp.lean` (`decomp_W_Theta_eq_zero`, `decomp_finrank_Kprime`, `decomp_Kprime_le_Kpp`), `K327Operators.lean` (`finrank_KOn`), `K327Restfall.lean` (`restfall_Ssub_add_two_le`), `YangN3Teil3.lean` (Definitionen und die Sätze `finrank_Kbar`, `rank_L_le_q`, `ineq_G`, `lemma_H`, `lemma_I`, `finrank_map_mkQ_add`), `YangN3.lean` (`yang_n3_infinite`), `YangN3Teil1.lean` (`le_tensorRank_of_infinite`); `lean/Axioms.lean` (Familienzeilen), `.github/scripts/lean_report.py` (Liste `SKELETON_FAMILY`), die Zweig-Filter der Workflows.
- Nicht gelesen: `erkundung/gemini-frage/` (nur, was das Logbuch darüber sagt), `erkundung/astra-erweiterung/` (nur über S10-01), `erkundung/s10-einschaetzung.md`, `erkundung/s10-03-pruefbericht.md`, `archiv/`, `pruefvermerke/`.
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt drei Einzeleinträge (`hk-verfahren-a10`, `lean-upper-3x2x6`, `git-regeln`). Benutzt habe ich daraus nichts.
- Keine Subagenten, kein Fremdmodell, keine Rechnung mit einem Programm, kein Lean-Bau.

**Kennzeichen:** **[L]** aus einer Lean-Datei auf `stufe11` bei `c194805` abgelesen (Wortlaut, nicht gebaut); **[H]** in diesem Auftrag von Hand nachgerechnet (ungeprüft); **[E]** Abwägung dieses Auftrags.

---

## 0. Übersicht

**Der Weg in vier Sätzen.** Jedes Verfahren der Länge 24k + 15 für ⟨3,2,5k+3⟩ gibt über einem unendlichen Erweiterungskörper eines derselben Länge mit (SC), (SN2) und (FE) (Glied 1). Yangs Ungleichungen lassen dafür genau drei Restfälle (Glied 2), und in jedem ist dim K″ = dim K′ + dim J³_0 (Glied 3, aus (★) und K′ ⊕ Θ(J³_0) ⊆ K″). Der allgemeine Satz (K) aus (K1), (K2), (K3) (Glieder 4 bis 6) gibt dann dim V_0 + 12m ≤ 4·dim K″, und das widerspricht in jedem Restfall den Zahlen aus Glied 2, sobald k ≥ 2 ist (Glied 7). Mit Yangs Schranke 24m + 2 ≤ 5r folgt 24k + 16 ≤ R_K(⟨3,2,5k+3⟩) über jedem Körper.

**Ergebnis des Bauplans in Zahlen.**

- Glieder: die sieben aus dem Protokoll, dazu der Satz (K). Von den 13 Aussagen der Glieder und des Satzes (K) (Abschnitt 7) hat nur Glied 1 (1a) ein Lean-Gegenstück, das wörtlich gilt (`Fam.frame_gen`); bei 6 überträgt sich ein vorhandener Lean-Beweis mit geänderten Zahlen oder geänderter Voraussetzung; 6 fehlen ganz: (3.1), Glied 3, (K1), (K3), (K) und der Kern (7a).
- Vorgeschlagene Aussagen des Gerüsts: **15** (D-01 bis D-15, Abschnitt 8). Davon **4** im Tor (D-01 bis D-04: (K1), (K2), (K3), (K)), **5 mit `sorry`** im Gerüst (D-05 bis D-09), **6 Zusammensetzungen**, die das Gerüst ohne `sorry` liefert (D-10 bis D-15: Kern, Endsatz über unendlichen Körpern, Endsatz, Lösung der Aussagen-Datei, Probe zu `Fam.kern_fam`, Gegenprobe k = 2). Wiederverwendet ohne neue Aussage: `Fam.frame_gen`, `S8.kpp_dim_bound_alg` und die Sätze aus Glied 0 der Stufe 8.
- Lean-Wortlaut von (K): wie im Protokoll, ohne Abweichung (Abschnitt 6.4). (K1) ist in Lean etwas stärker, (K2) ohne Subtraktion geschrieben (Abschnitt 6.5).
- Zuschnitt von Runde 2 [E]: **ein** Auftrag für D-01 bis D-04 (Abschnitt 11.2). Ein Schnitt in mehrere unabhängige Aufträge geht nicht, weil (K) alle drei Teile braucht und eine Zusammensetzung innerhalb der Runde eine Abhängigkeit wäre.
- Lücken im Sinn des Protokolls: **keine gefunden** (Abschnitt 14). Ein Hinweis ohne Lückencharakter: Für k = 1 schließt der Weg zwei der drei Restfälle nicht (Abschnitt 13.2).

---

## 1. Lage, Zahlen und Bezeichnungen

### 1.1 Zahlen der Familie

k ist eine natürliche Zahl, m := 5k + 3, r := 24k + 15. Dann ist 24m + 2 = 120k + 74 und 5r = 120k + 75, also r = ⌈(24m + 2)/5⌉ genau Yangs Schranke (Rest 1 statt Gleichheit wie bei ⟨3,2,5k+2⟩). Für k = 0, 1, 2, 3 ist (m, r) = (3, 15), (8, 39), (13, 63), (18, 87).

### 1.2 Verfahren und Bedingungen

K ist ein Körper. Ein **Verfahren der Länge r für ⟨3,2,m⟩ über K** besteht aus Linearformen α_t auf K^{3×2}, Linearformen β_t auf K^{2×m} und Matrizen C_t ∈ K^{3×m} (t = 1, …, r) mit AB = Σ_t α_t(A)·β_t(B)·C_t für alle A, B. Zeilen von A heißen i ∈ {0, 1, 2}, Spalten von A j ∈ {0, 1}, Spalten von B k ∈ {0, …, m − 1}; e_{ij} sind Matrixeinheiten, E_{ik} ∈ K^{3×m} ebenso. rk α_t ist der Rang der Koeffizientenmatrix (α_t(e_{ij}))_{ij} ∈ K^{3×2}.

- **(SC)** α_t(e_{00}) = 1 für alle t.
- **(SN1)** α_t(e_{00}) ≠ 0 für alle t (folgt aus (SC)).
- **(SN2)** Für jedes x ∈ K^{2×m}, x ≠ 0, sind f_0(x), f_1(x), f_2(x) linear unabhängig; dabei ist f_i(x)(t) := α_t(e_{i0})·β_t(x).
- **(FE)** Sind t ≠ t′ und ξ(t) = ξ(t′) (siehe 1.3), dann ist α_t = α_{t′}, oder rk α_t = rk α_{t′} = 1.

In Lean: `BilinearAlgorithm K 3 2 m r`, `K327.Scaled`, `YangN3Teil3.SN1`, `YangN3Teil3.SN2`, `K327.FiberProp`, alle für allgemeines m, r [L].

### 1.3 Bezeichnungen

Vektoren in K^r werden punktweise multipliziert. Für einen Unterraum X ⊆ K^r und x ∈ K^r ist x·X := {x·v : v ∈ X} und x^{-1}X := {v ∈ K^r : x·v ∈ X}.

| Zeichen | Bedeutung | Lean (alle für allgemeines m, r) [L] |
|---|---|---|
| a_i, b_i (i = 0, 1, 2) | a_i(t) = α_t(e_{i0}), b_i(t) = α_t(e_{i1}); unter (SC) ist a_0 = 1 | `aVec alg i`, `bVec alg i` |
| p_k, q_k | p_k(t) = β_t(e_{0k}), q_k(t) = β_t(e_{1k}) | `pVec`, `qVec` |
| c_i | b_i − a_i·b_0; unter (SC) ist c_0 = 0 | `cVec` |
| W, K′ | W : K^r → K^{3×m}, W(v) = Σ_t v(t)·C_t; K′ := ker W | `Wmap`, `Kprime` |
| J | span{q_k} | `Jspace` |
| j_y, π | für y ∈ K^m: j_y := Σ_k y_k q_k; π(j_y) := Σ_k y_k p_k (wohldefiniert nach (T3)); κ(j) := π(j) − b_0·j | `jv alg y`, `piv alg y`, `K327.kappa alg y` (auf Koordinaten y) |
| K″ | K′ + a_1·K′ + a_2·K′ | `Kpp` |
| JP_1 | J + a_1·J + a_2·J | `subP1 alg (Jspace alg)` |
| D_N | J ∩ a_1^{-1}J ∩ a_2^{-1}J (= f_0(N)) | `S8.f0N` |
| V_0 | D_N ∩ a_1^{-1}D_N ∩ a_2^{-1}D_N (= f_0(Ŝ)) | `Fam.V0` |
| D_1 | J ∩ a_1^{-1}J | – (neu, nur im Beweis von (K3)) |
| J³_0 | {(j_0, j_1, j_2) ∈ J³ : j_0 + a_1·j_1 + a_2·j_2 = 0} | `J30` |
| Θ | (j_0, j_1, j_2) ↦ b_0·j_0 + b_1·j_1 + b_2·j_2 | `Theta` |
| Y, Ω | {t : rk α_t = 1}, {t : rk α_t = 2} | `Yset`, `Om` |
| ξ(t), T_ξ, χ_ξ | ξ(t) = (a_1(t), a_2(t)) ∈ K²; Faser T_ξ = {t : ξ(t) = ξ}; χ_ξ ∈ K^r Indikator von T_ξ | `aPoint`, `fiber`, `chi` |
| K^X | Vektoren, die außerhalb X ⊆ {1, …, r} verschwinden | `KOn X` |
| 𝒜-Modul | Unterraum X mit a_1·X ⊆ X und a_2·X ⊆ X | `IsAModule alg X` |
| L, H, N, Ŝ, Q | unter (SC): L(y, y′) := [a_1·j_y + a_2·j_{y′}] ∈ K^r/J; H(y) := ([a_2·j_y], −[a_1·j_y]); N := ker H; Ŝ := {y ∈ N : a_1·j_y, a_2·j_y ∈ j(N)}; Q := Bild von K′ in K^r/J | `YangN3Teil3.L`, `H`, `N`, `Ssub`, `Kbar` (dort über f_i und J = Bild von φ_0 erklärt; gleich unter (SC) nach `Fam.scaled_basics_gen`, `Fam.spaces_gen`) |

Für j ∈ J³_0 heißt die Gleichung j_0 + a_1·j_1 + a_2·j_2 = 0 **Syzygie**.

### 1.4 Zahlentafel

Alle Werte sind Ausdrücke in k; die Herleitung steht bei Glied 2 und 3 [H]. p := dim K′.

| Größe | allgemein | k = 1 | k = 2 | k = 3 |
|---|---|---|---|---|
| m, r | 5k + 3, 24k + 15 | 8, 39 | 13, 63 | 18, 87 |
| p = dim K′ = r − 3m | 9k + 6 | 15 | 24 | 33 |
| dim Q = r − 4m | 4k + 3 | 7 | 11 | 15 |
| 12m | 60k + 36 | 96 | 156 | 216 |

| Restfall | rk L | rk H | dim N = dim D_N | dim Ŝ = dim V_0 | dim J³_0 = 2m − rk L | dim K″ | 4·dim K″ − 12m | Widerspruch zu (K) für |
|---|---|---|---|---|---|---|---|---|
| 1 | 4k + 2 | 2k + 2 | 3k + 1 | 3k − 1 | 6k + 4 | 15k + 10 | 4 | 3k − 1 > 4, also k ≥ 2 |
| 2a | 4k + 3 | 2k + 3 | 3k | 3k − 3 | 6k + 3 | 15k + 9 | 0 | 3k − 3 > 0, also k ≥ 2 |
| 2b | 4k + 3 | 2k + 3 | 3k | 3k − 2 | 6k + 3 | 15k + 9 | 0 | 3k − 2 > 0, also k ≥ 1 |

---

## 2. Vorausgesetzte Grundtatsachen (T1) bis (T14)

Diese Tatsachen benutzen die Glieder. Alle liegen in Lean für allgemeines m, r ohne `sorry` vor (Spalte rechts) [L]. Wo nichts anderes steht, ist das Verfahren eines der Länge r für ⟨3,2,m⟩ über einem Körper K mit (SC).

| Nr. | Wortlaut | Lean |
|---|---|---|
| (T1) | a_0 = 1, c_0 = 0, (SN1) gilt; jedes rk α_t ist 1 oder 2; rk α_t = 1 genau dann, wenn c_1(t) = c_2(t) = 0. Also zerlegen Y und Ω die Indizes | `Fam.scaled_basics_gen` (Teile 1, 4, 5), `Fam.basics_aVec_zero` |
| (T2) | Für jedes Verfahren (ohne (SC)): W(a_i·q_k) = 0, W(b_i·p_k) = 0, W(a_i·p_k) = W(b_i·q_k) = E_{ik} | `W_aq`, `W_ap`, `W_bq` (`S4BedingterAusschluss.lean`) |
| (T3) | Für jedes Verfahren: die q_k sind linear unabhängig, dim J = m; W ist surjektiv, dim K′ = r − 3m | `S8.qVec_linearIndependent`, `S8.finrank_Jspace`, `K327.decomp_W_surjective`, `K327.decomp_finrank_Kprime` |
| (T4) | J ⊆ K′ und a_i·J ⊆ K′ (i = 0, 1, 2) | `Fam.brent_groups_gen` (Teile 1, 6), `aVec_mul_mem_Kprime` |
| (T5) | Für j ∈ J und i = 0, 1, 2: b_i·π(j) ∈ K′, a_i·π(j) − b_i·j ∈ K′, κ(j) ∈ K′; für i = 1, 2: c_i·j − a_i·κ(j) ∈ K′ | `Fam.brent_groups_gen` (Teile 7 bis 10, in Koordinaten y) |
| (T6) | Für jedes Verfahren: K′ + span{b_i·q_k} = K^r | `Fam.brent_groups_gen` (Teil 5), `K327.decomp_Kprime_sup_span` |
| (T7) | Für jedes Verfahren: Sind j_0, j_1, j_2 ∈ J und b_0·j_0 + b_1·j_1 + b_2·j_2 ∈ K′, dann j_0 = j_1 = j_2 = 0 | `K327.decomp_W_Theta_eq_zero` |
| (T8) | K^r = K″ + b_0·K′ | `Fam.decomp_gen` (Teil 1) |
| (T9) | Für i, l ∈ {0, 1, 2} und j ∈ J: (a_l·b_i − a_i·b_l)·j ∈ K″ | `Fam.decomp_gen` (Teil 7) |
| (T10) | Für jedes Paar a_1, a_2 und jeden 𝒜-Modul X: χ_ξ·X = X ∩ K^{T_ξ} ⊆ X für jedes ξ, X = ⊕_ξ (X ∩ K^{T_ξ}), und dim X = Σ_ξ dim(X ∩ K^{T_ξ}) | `K327.fiber_decomposition` (Teile 1, 3 bis 6) |
| (T11) | (★) dim K″ + 3m ≤ 3·dim K′ + dim D_N | `S8.kpp_dim_bound_alg` |
| (T12) | j : K^m → J, y ↦ j_y, ist ein Isomorphismus; er bildet N auf D_N und Ŝ auf V_0 ab. Also dim N = dim D_N, dim Ŝ = dim V_0 | `Fam.spaces_gen` (Teile 4 bis 6) |
| (T13) | Yang: Für jeden unendlichen Körper L, m ≥ 2 und jedes Verfahren der Länge r für ⟨3,2,m⟩ über L ist 24m + 2 ≤ 5r | `YangN3.yang_n3_infinite` |
| (T14) | Ist für jeden unendlichen Körper L (im selben Universum) jedes Verfahren für ⟨3,2,m⟩ über L mindestens c lang, dann ist c ≤ R_K(⟨3,2,m⟩) für jeden Körper K | `YangN3Teil1.le_tensorRank_of_infinite` |

---

## 3. Glied 1 und Glied 2

### Glied 1 (Rahmen)

**Wortlaut.** Sei k eine natürliche Zahl, m = 5k + 3, r = 24k + 15, und K ein unendlicher Körper.
(1a) Ist V ein Verfahren der Länge r für ⟨3,2,m⟩ über K, in dem keine Form α_t null ist, dann gibt es ein Verfahren derselben Länge für ⟨3,2,m⟩ über K mit (SC), (SN2) und (FE).
(1b) In jedem Verfahren der Länge 24k + 15 für ⟨3,2,5k+3⟩ über K ist keine Form α_t null.

**Beweis.** (1a) ist `Fam.frame_gen` für allgemeines m, r. (1b) Wäre α_t = 0, dann gäbe Streichen der Nullformen ein Verfahren der Länge höchstens r − 1 = 24k + 14 über K, und (T13) mit m = 5k + 3 ≥ 2 gäbe 120k + 74 ≤ 5·(24k + 14) = 120k + 70. Widerspruch.

### Glied 2 (Restfälle)

**Wortlaut.** Sei K ein Körper, k ≥ 1, m = 5k + 3, r = 24k + 15 und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K mit (SN1) und (SN2). Dann ist dim Q = 4k + 3, und es gilt genau einer der drei Fälle

| Fall | rk L | rk H | dim N | dim Ŝ |
|---|---|---|---|---|
| 1 | 4k + 2 | 2k + 2 | 3k + 1 | 3k − 1 |
| 2a | 4k + 3 | 2k + 3 | 3k | 3k − 3 |
| 2b | 4k + 3 | 2k + 3 | 3k | 3k − 2 |

Unter (SC) ist zudem dim K′ = 9k + 6, dim D_N = dim N und dim V_0 = dim Ŝ.

**Beweis.** Benutzt werden Yangs Aussagen für allgemeines m, r: (2.1) dim Q + 4m = r; (2.2) rk L ≤ dim Q; (2.3) (G) 2m + rk H ≤ rk L + 2·dim Q; (2.4) (I) rk L + min(2, dim N) ≤ 2·rk H (braucht (SN2)); (2.5) (H) dim N + rk L ≤ dim Ŝ + 2·rk H; (2.6) ist Ŝ ≠ 0, dann dim Ŝ + 2 ≤ dim N (braucht (SN2)); (2.7) dim N + rk H = m (Rangsatz für H).
Rechnung: (2.1) gibt dim Q = 24k + 15 − 20k − 12 = 4k + 3. (2.3) gibt 10k + 6 + rk H ≤ rk L + 8k + 6, also rk H ≤ rk L − 2k; mit (2.2) rk H ≤ 2k + 3, mit (2.7) dim N ≥ 3k ≥ 3, also min(2, dim N) = 2. (2.4) gibt rk L + 2 ≤ 2·rk H ≤ 2·rk L − 4k, also rk L ≥ 4k + 2. Zusammen mit (2.2): rk L ∈ {4k + 2, 4k + 3}.
– rk L = 4k + 2: rk H ≤ 2k + 2 und 2·rk H ≥ 4k + 4, also rk H = 2k + 2, dim N = 3k + 1. (2.5) gibt dim Ŝ ≥ (3k + 1) + (4k + 2) − (4k + 4) = 3k − 1 ≥ 2, also Ŝ ≠ 0, und (2.6) gibt dim Ŝ ≤ 3k − 1. Fall 1.
– rk L = 4k + 3: rk H ≤ 2k + 3 und 2·rk H ≥ 4k + 5, also rk H = 2k + 3, dim N = 3k. (2.5) gibt dim Ŝ ≥ 3k + (4k + 3) − (4k + 6) = 3k − 3. Ist Ŝ ≠ 0, dann dim Ŝ ≤ 3k − 2 nach (2.6); ist Ŝ = 0, dann 3k − 3 ≤ 0, also k = 1 und dim Ŝ = 0 = 3k − 3. Fälle 2a und 2b.
Unter (SC) gilt (SN1) (T1); dim K′ = r − 3m = 9k + 6 (T3); dim D_N = dim N und dim V_0 = dim Ŝ (T12).

---

## 4. Glieder 3 bis 7 und Satz (K)

Die Abschnitte 4.1 bis 4.6 sind die Fassung der Glieder 3 bis 7, die `lean/prosa/s11_wegpruefung_vorlage.md` wortgleich übernimmt. Sie benutzen nur die Bezeichnungen aus 1.2 und 1.3, die Tatsachen (T1) bis (T14) und die Wortlaute von Glied 1 und Glied 2. Die Zuordnung der Schritte zu Lean oder Handrechnung steht in Abschnitt 5.

### 4.1 Glied 3 (dim K″ in jedem Restfall)

**Wortlaut.** Sei K ein Körper, k ≥ 1, m = 5k + 3, r = 24k + 15 und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K mit (SC) und (SN2). Dann ist dim K″ = dim K′ + dim J³_0. Genauer: Im Fall 1 von Glied 2 ist dim J³_0 = 6k + 4 und dim K″ = 15k + 10, in den Fällen 2a und 2b ist dim J³_0 = 6k + 3 und dim K″ = 15k + 9.

**Beweis.**
(3.1) *dim J³_0 = 2m − rk L, für jedes Verfahren mit (SC).* Die lineare Abbildung σ : J³ → K^r, (j_0, j_1, j_2) ↦ j_0 + a_1·j_1 + a_2·j_2, hat den Kern J³_0 und das Bild JP_1. Nach (T3) ist dim J³ = 3m, also dim J³_0 = 3m − dim JP_1. Nach Definition ist L(y, y′) die Klasse von a_1·j_y + a_2·j_{y′} in K^r/J; weil j : K^m → J surjektiv ist und J in K^r/J verschwindet, ist das Bild von L gleich JP_1/J. Also dim JP_1 = dim J + rk L = m + rk L und dim J³_0 = 2m − rk L.
(3.2) *Untere Schranke.* Nach Glied 4 (ii) ist dim K′ + dim J³_0 ≤ dim K″. (Glied 4 setzt Glied 3 nicht voraus.)
(3.3) *Obere Schranke.* Nach (★) (T11) und Glied 2 ist dim K″ ≤ 3·dim K′ + dim D_N − 3m = 3(9k + 6) + dim N − (15k + 9) = 12k + 9 + dim N.
(3.4) *Fall 1.* dim N = 3k + 1 und rk L = 4k + 2, also nach (3.3) dim K″ ≤ 15k + 10, nach (3.1) dim J³_0 = 10k + 6 − 4k − 2 = 6k + 4, nach (3.2) dim K″ ≥ 9k + 6 + 6k + 4 = 15k + 10.
(3.5) *Fälle 2a, 2b.* dim N = 3k und rk L = 4k + 3, also dim K″ ≤ 15k + 9, dim J³_0 = 10k + 6 − 4k − 3 = 6k + 3, dim K″ ≥ 9k + 6 + 6k + 3 = 15k + 9.
In jedem Fall stimmen untere und obere Schranke überein; das ist die Behauptung.

### 4.2 Glied 4, Aussage (K1)

**Wortlaut (K1).** Sei K ein Körper, m, r beliebig und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K mit (SC).
(i) Für jedes j ∈ J³_0 und l ∈ {0, 1, 2} liegt a_l·Θ(j) in K″; insbesondere (l = 0) liegt Θ(j) in K″.
(ii) Θ ist auf J³_0 injektiv und Θ(J³_0) ∩ K′ = 0. Also ist K′ ⊕ Θ(J³_0) ⊆ K″ und dim K′ + dim J³_0 ≤ dim K″.
(iii) Ist dim K″ = dim K′ + dim J³_0, dann ist K″ = K′ ⊕ Θ(J³_0), und K″ ist unter a_1 und a_2 abgeschlossen: a_1·K″ ⊆ K″, a_2·K″ ⊆ K″.

**Beweis.**
(4.1) Sei j = (j_0, j_1, j_2) ∈ J³_0 und l ∈ {0, 1, 2}. Wegen a_0 = 1 (T1) lautet die Syzygie Σ_i a_i·j_i = 0. Also
 a_l·Θ(j) = Σ_i a_l·b_i·j_i − b_l·Σ_i a_i·j_i = Σ_i (a_l·b_i − a_i·b_l)·j_i.
(4.2) Jeder Summand (a_l·b_i − a_i·b_l)·j_i liegt nach (T9) in K″, weil j_i ∈ J. Das ist (i).
(4.3) Ist j ∈ J³ und Θ(j) = b_0·j_0 + b_1·j_1 + b_2·j_2 ∈ K′, dann ist j = 0 nach (T7). Mit j ∈ J³_0 und Θ(j) = 0 folgt daraus die Injektivität von Θ auf J³_0, mit Θ(j) ∈ K′ die Gleichung Θ(J³_0) ∩ K′ = 0.
(4.4) K′ ⊆ K″ nach Definition, Θ(J³_0) ⊆ K″ nach (i) mit l = 0. Zusammen mit (4.3): K′ ⊕ Θ(J³_0) ⊆ K″, und dim(K′ ⊕ Θ(J³_0)) = dim K′ + dim J³_0. Das ist (ii).
(4.5) Gilt dim K″ = dim K′ + dim J³_0, dann ist der Unterraum K′ ⊕ Θ(J³_0) von K″ nach (ii) ganz K″. Für l = 1, 2 ist a_l·K′ ⊆ K″ nach Definition von K″ und a_l·Θ(J³_0) ⊆ K″ nach (i). Also a_l·K″ ⊆ K″. Das ist (iii).

### 4.3 Glied 5, Aussage (K2)

**Wortlaut (K2).** Sei K ein Körper, m, r beliebig und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K mit (SC) und (FE), dessen K″ unter a_1 und a_2 abgeschlossen ist. Dann gilt 2·(r − dim K″) ≤ |Y|.

**Beweis.**
(5.1) *Fasern liegen in Y oder in Ω; auf Fasern in Ω ist α_t konstant.* Seien t ≠ t′ in derselben Faser und t ∈ Ω. Nach (FE) ist α_{t′} = α_t oder rk α_t = rk α_{t′} = 1; das Zweite ist wegen rk α_t = 2 ausgeschlossen. Also α_{t′} = α_t, damit t′ ∈ Ω und b_0(t′) = b_0(t). Enthält eine Faser also einen Index aus Ω, dann liegt sie ganz in Ω, und b_0 ist auf ihr konstant; sonst liegt sie nach (T1) ganz in Y.
(5.2) *Zerlegung.* K″ ist ein 𝒜-Modul. Für jedes ξ sei M_ξ := K″ ∩ K^{T_ξ} und d_ξ := dim M_ξ. Nach (T10) ist χ_ξ·K″ = M_ξ ⊆ K″ und dim K″ = Σ_ξ d_ξ (Summe über die verschiedenen Punkte ξ(t)). Ferner ist d_ξ ≤ |T_ξ| und Σ_ξ |T_ξ| = r.
(5.3) *|T_ξ| ≤ 2·d_ξ.* Sei v ∈ K^{T_ξ}. Nach (T8) ist v = x + b_0·y mit x ∈ K″, y ∈ K′ ⊆ K″. Weil v außerhalb T_ξ verschwindet, ist v = χ_ξ·v = χ_ξ·x + b_0·(χ_ξ·y), und χ_ξ·x, χ_ξ·y liegen in M_ξ. Also K^{T_ξ} = M_ξ + b_0·M_ξ und |T_ξ| ≤ 2·d_ξ.
(5.4) *Fasern in Ω: |T_ξ| = d_ξ.* Liegt T_ξ in Ω, dann ist b_0 auf T_ξ gleich einer Zahl β (5.1). Für x ∈ M_ξ ist dann b_0·x = β·x ∈ M_ξ, also K^{T_ξ} = M_ξ nach (5.3) und |T_ξ| = d_ξ.
(5.5) *Summe.* r − dim K″ = Σ_ξ (|T_ξ| − d_ξ). Für Fasern in Ω ist der Summand 0 (5.4), für Fasern in Y ist er höchstens |T_ξ| − |T_ξ|/2 = |T_ξ|/2 (5.3). Die Fasern in Y zerlegen Y (5.1). Also 2·(r − dim K″) ≤ Σ_{T_ξ ⊆ Y} |T_ξ| = |Y|.

### 4.4 Glied 6, Aussage (K3)

**Wortlaut (K3).** Sei K ein Körper, m, r beliebig und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K mit (SC). Dann gilt dim V_0 + 2·|Y| ≤ 4·dim K′.

**Beweis.** Abkürzungen: a := a_1, b := b_0, c := c_1; dann ist b_1 = a·b + c. D_1 := J ∩ a^{-1}J. Für einen Vektor x ∈ K^r sei x|_Y ∈ K^Y die Einschränkung auf die Koordinaten in Y.
(6.1) *Ψ : K′ × K′ → K^Y, Ψ(u, s) := (b·u − s)|_Y, ist surjektiv.* Das Bild enthält Ψ(0, −s) = s|_Y für alle s ∈ K′. Für i ∈ {0, 1, 2} und jedes k ist a_i·q_k ∈ K′ (T4), also enthält das Bild Ψ(a_i·q_k, 0) = (b·a_i·q_k)|_Y. Auf Y ist c_1 = c_2 = 0 (T1), also b_i = a_i·b dort (für i = 0 wegen a_0 = 1), also (b·a_i·q_k)|_Y = (b_i·q_k)|_Y. Das Bild enthält damit (K′ + span{b_i·q_k})|_Y = (K^r)|_Y = K^Y nach (T6).
(6.2) *D := ker Ψ hat dim D = 2·dim K′ − |Y|.* Rangsatz mit (6.1) und dim K^Y = |Y|.
(6.3) *Die Abbildung F.* Für h ∈ D_1 sind h und a·h in J, also π(h) und π(a·h) erklärt. Setze
 u(h) := π(a·h) − a·π(h) + c·h,  s(h) := b·π(a·h) − b_1·π(h).
Beide sind linear in h. Es ist u(h) ∈ K′: Mit π(j) = κ(j) + b·j ist u(h) = κ(a·h) + b·a·h − a·κ(h) − a·b·h + c·h = κ(a·h) + (c·h − a·κ(h)); κ(a·h) ∈ K′ nach (T5), weil a·h ∈ J, und c·h − a·κ(h) ∈ K′ nach (T5) mit i = 1. Es ist s(h) ∈ K′, weil b_0·π(j) und b_1·π(j) für j ∈ J in K′ liegen (T5).
(6.4) *G(F(h)) = c·(π(h) + b·h).* Mit G(u, s) := b·u − s ist
 b·u(h) − s(h) = b·π(a·h) − a·b·π(h) + b·c·h − b·π(a·h) + b_1·π(h) = (b_1 − a·b)·π(h) + b·c·h = c·π(h) + c·b·h.
Auf Y ist c = 0 (T1), also ist F(h) := (u(h), s(h)) ein Element von D. F : D_1 → D ist linear.
(6.5) *Die Gleichung für c²·v.* Sei v ∈ V_0. Dann v ∈ D_N ⊆ J und a·v ∈ J, also v ∈ D_1; ferner a·v ∈ D_N ⊆ J und a·(a·v) ∈ J, weil a·v ∈ D_N ⊆ a^{-1}J; also a·v ∈ D_1. Es gilt
 c·u(v) = c·π(a·v) − a·c·π(v) + c²·v,
 a·G(F(v)) = a·c·π(v) + a·b·c·v,
 G(F(a·v)) = c·π(a·v) + b·c·a·v,
also c²·v = c·u(v) + a·G(F(v)) − G(F(a·v)).
(6.6) *Ist h ∈ D_1 und c·h = 0, dann h = 0.* Es ist b_0·(a·h) + b_1·(−h) + b_2·0 = (a·b − b_1)·h = −c·h = 0 ∈ K′ mit a·h, −h, 0 ∈ J. Nach (T7) ist −h = 0.
(6.7) *Φ : V_0 → D × D, v ↦ (F(v), F(a·v)), ist linear und injektiv.* Ist Φ(v) = 0, dann ist u(v) = 0, G(F(v)) = 0 und G(F(a·v)) = 0, also c²·v = 0 nach (6.5). Punktweise heißt das c(t)²·v(t) = 0, in einem Körper also c(t)·v(t) = 0 für alle t, also c·v = 0, also v = 0 nach (6.6), weil v ∈ D_1.
(6.8) Aus (6.7) und (6.2): dim V_0 ≤ 2·dim D = 4·dim K′ − 2·|Y|.

### 4.5 Satz (K)

**Wortlaut (K).** Für jeden Körper K, alle m, r und jedes Verfahren der Länge r für ⟨3,2,m⟩ mit (SC) und (FE) gilt: Ist dim K″ = dim K′ + dim J³_0, so ist dim V_0 + 12m ≤ 4·dim K″.

**Beweis.**
(K.1) Nach (K1) (iii) ist K″ unter a_1 und a_2 abgeschlossen.
(K.2) Nach (K2) ist 2r − 2·dim K″ ≤ |Y|, also 4r ≤ 4·dim K″ + 2·|Y|.
(K.3) Nach (K3) ist dim V_0 + 2·|Y| ≤ 4·dim K′.
(K.4) Nach (T3) ist dim K′ = r − 3m. Aus (K.2) und (K.3): dim V_0 ≤ 4·dim K′ − 2·|Y| ≤ 4(r − 3m) − 4r + 4·dim K″ = 4·dim K″ − 12m.

### 4.6 Glied 7 (Kern und Endsatz)

**Wortlaut.**
(7a) Sei k ≥ 2. Über keinem Körper K gibt es ein Verfahren der Länge 24k + 15 für ⟨3,2,5k+3⟩ mit (SC), (SN2) und (FE).
(7b) Sei k ≥ 2 und K ein unendlicher Körper. Dann gibt es kein Verfahren der Länge 24k + 15 für ⟨3,2,5k+3⟩ über K.
(7c) Für jeden Körper K und jedes k ≥ 2 ist 24k + 16 ≤ R_K(⟨3,2,5k+3⟩).

**Beweis.**
(7.1) Sei ein Verfahren wie in (7a) gegeben, m = 5k + 3. Nach (T1) gilt (SN1). Glied 2 gibt einen der Fälle 1, 2a, 2b mit dim V_0 = dim Ŝ. Glied 3 gibt dim K″ = dim K′ + dim J³_0, also die Voraussetzung von (K). (K) gibt dim V_0 + 12m ≤ 4·dim K″, mit 12m = 60k + 36.
(7.2) Fall 1: dim K″ = 15k + 10, dim V_0 = 3k − 1. Dann 3k − 1 + 60k + 36 ≤ 60k + 40, also 3k ≤ 5, also k ≤ 1.
(7.3) Fall 2a: dim K″ = 15k + 9, dim V_0 = 3k − 3. Dann 3k − 3 + 60k + 36 ≤ 60k + 36, also 3k ≤ 3, also k ≤ 1.
(7.4) Fall 2b: dim K″ = 15k + 9, dim V_0 = 3k − 2. Dann 3k − 2 ≤ 0, also k = 0, im Widerspruch zu k ≥ 1.
(7.5) Jeder Fall widerspricht k ≥ 2. Das ist (7a).
(7.6) (7b): Gäbe es ein solches Verfahren über dem unendlichen Körper K, dann wäre nach Glied 1 (1b) keine Form α_t null, nach Glied 1 (1a) gäbe es eines derselben Länge mit (SC), (SN2) und (FE), im Widerspruch zu (7a).
(7.7) (7c): Nach (T14) genügt: Für jeden unendlichen Körper L ist jedes Verfahren der Länge r′ für ⟨3,2,5k+3⟩ über L mindestens 24k + 16 lang. Nach (T13) ist 120k + 74 ≤ 5r′, also r′ ≥ 24k + 15, weil 5·(24k + 14) = 120k + 70 < 120k + 74. Den Fall r′ = 24k + 15 schließt (7b) aus. Also r′ ≥ 24k + 16.

---

## 5. Deckung der Schritte: Lean oder Handrechnung

Pfade relativ zu `lean/YangBounds/`. „[L]“ heißt: Der Schritt ist der Wortlaut eines Lean-Satzes auf `stufe11` (oder dessen unmittelbare Anwendung). „[H]“ heißt: in diesem Auftrag von Hand nachgerechnet; kein Lean-Satz trägt den Schritt.

| Schritt | Deckung |
|---|---|
| Glied 1 (1a) | [L] `FamFrame.lean`, `Fam.frame_gen` (wörtlich für allgemeines m, r) |
| Glied 1 (1b) | [H] Rechnung 120k + 74 > 120k + 70; Bausteine [L] `noZero_card_filter_lt`, `YangN3Teil2.removeZeroAlpha`, `YangN3.yang_n3_infinite` (wie im Beweis von `Fam.no_zero_forms_fam`) |
| Glied 2, (2.1) bis (2.7) | [L] `YangN3Teil3.finrank_Kbar`, `rank_L_le_q`, `ineq_G`, `lemma_I`, `lemma_H`, `K327.restfall_Ssub_add_two_le`, `LinearMap.finrank_range_add_finrank_ker` (H) |
| Glied 2, Fallunterscheidung | [H] (lineare Rechnung, `omega`-fähig mit der Variablen k und einer Fallunterscheidung nach rk L und nach Ŝ = 0) |
| Glied 2, Folgerungen unter (SC) | [L] (T1), (T3), (T12) |
| (3.1) | [H] neu; Bausteine [L] `YangN3Teil3.finrank_map_mkQ_add`, `Fam.basics_J_eq`, `Fam.basics_phi_eq'`, `Fam.famV0_finrank_cube_ge` (dim J³ ≥ 3m), Definitionen `J30`, `syzMap`, `YangN3Teil3.L` |
| (3.2) | durch Glied 4 (ii) |
| (3.3) | [L] `S8.kpp_dim_bound_alg`; Zahlen [H] |
| (3.4), (3.5) | [H] (Zahlen) |
| (4.1) | [H] (Rechnung, `ring`) |
| (4.2) | [L] `Fam.decomp_gen`, Teil 7 |
| (4.3) | [L] `K327.decomp_W_Theta_eq_zero`; die beiden Folgerungen stehen als [L] `Fam.decomp_gen`, Teile 4 und 5 (`Set.InjOn (Theta alg) (J30 alg)`, `Disjoint ((J30 alg).map (Theta alg)) (Kprime alg)`) |
| (4.4) | [L] `K327.decomp_Kprime_le_Kpp`; Dimension [H] (`Submodule.finrank_sup_add_finrank_inf_eq` wie im Beweis von `Fam.satzG_GM_fam`) |
| (4.5) | [H]; der Gang ist der von `Fam.satzG_GM_fam` (dort mit `Fam.KS'_fam` an Stelle von (4.1)) |
| (5.1) | [H]; in Lean für die Familie ⟨3,2,5k+2⟩ als Teil des Beweises von `Fam.satzG_G0_G3_fam` (`hG0a`, `hG0b`, `hfibYO`), dort ohne Gebrauch der Zahlen |
| (5.2) | [L] `K327.fiber_decomposition` (Teile 3, 6 mit X = alle Indizes) |
| (5.3) | [H]; in Lean im Beweis von `Fam.satzG_G0_G3_fam` (`hcover`, `hle2`), dort ohne Gebrauch der Zahlen außer im Typ `Fin (24 * k + 10)` |
| (5.4) | [H]; ebenda `hOmF` |
| (5.5) | [H]; ebenda `hloc`, `hsumE`, `hYge` mit r − dim K″ an Stelle von 9k + 4 |
| (6.1) | [H] neu; Bausteine [L] (T1), (T4), (T6), `K327.onSet` |
| (6.2) | [H]; Bausteine `LinearMap.finrank_range_add_finrank_ker`, `Module.finrank_prod`, `K327.finrank_KOn` |
| (6.3) | [H] neu; Bausteine [L] (T5) |
| (6.4), (6.5) | [H] (Rechnung, `ring`) |
| (6.6) | [H]; Baustein [L] `K327.decomp_W_Theta_eq_zero` |
| (6.7), (6.8) | [H]; Baustein `LinearMap.finrank_le_finrank_of_injective` |
| (K.1) bis (K.4) | [H] (Zusammensetzung, `omega` mit `K327.decomp_finrank_Kprime`) |
| (7.1) | [L] (T1); Rest Zusammensetzung |
| (7.2) bis (7.5) | [H] (Zahlen, `omega`) |
| (7.6) | Zusammensetzung wie `Fam.no_algorithm_family` [L] |
| (7.7) | [H] Zahlen; Gang wie `Fam.lower_bound_family` [L] |

Die Prosa des Fremdmodells zu (K1) (Gleichung a_l·Θ(j) = Σ_i (a_l·b_i − a_i·b_l)·j_i) und zu (K3) (Schritte A1 bis A9 der Niederschrift S10-01) habe ich nicht übernommen, sondern jeden Schritt oben selbst nachgerechnet. Gegenüber S10-01 habe ich (K3) in der Form dim V_0 + 2|Y| ≤ 4·dim K′ ohne die Zahl e geschrieben und (6.7) als Injektivität von Φ auf D × D statt über c²·V_0 ⊆ Λ(D) + G(D) gefasst; beides ist gleichwertig und kommt ohne die Rangsumme Σ_t rk α_t aus.

---

## 6. Lean-Wortlaut von (K1), (K2), (K3) und (K)

### 6.1 Kontext

Neue Dateien im Namensraum `YangBounds.Fam3`, Kopf wie die `Fam*`-Dateien (`module`, nur `public import`, `@[expose] public section`; Anforderungen aus `palomar/ANFORDERUNGEN.md`). Öffnungen: `open S4BedingterAusschluss K327 Fam Module` und `open S8 (f0N)`. `variable {K : Type u} [Field K]`. Kein eigenes Axiom, kein `native_decide`.

### 6.2 Die vier Sätze des Tors

```lean
/-- (K1), Glied 4. -/
theorem k1 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    (∀ j ∈ J30 alg, ∀ l : Fin 3, aVec alg l * Theta alg j ∈ Kpp alg) ∧
      Disjoint (Kprime alg) ((J30 alg).map (Theta alg)) ∧
      finrank K (Kprime alg) + finrank K (J30 alg) ≤ finrank K (Kpp alg) ∧
      (finrank K (Kpp alg) = finrank K (Kprime alg) + finrank K (J30 alg) →
        IsAModule alg (Kpp alg))

/-- (K2), Glied 5. -/
theorem k2 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) (hmod : IsAModule alg (Kpp alg)) :
    2 * r ≤ 2 * finrank K (Kpp alg) + (Yset alg).card

/-- (K3), Glied 6. -/
theorem k3 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    finrank K (V0 alg) + 2 * (Yset alg).card ≤ 4 * finrank K (Kprime alg)

/-- Satz (K). -/
theorem satzK {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg)
    (hK : finrank K (Kpp alg) = finrank K (Kprime alg) + finrank K (J30 alg)) :
    finrank K (V0 alg) + 12 * m ≤ 4 * finrank K (Kpp alg)
```

### 6.3 Zuordnung der Lean-Begriffe [L]

`Kpp` = K″, `Kprime` = K′, `J30` = J³_0, `Theta` = Θ (`K327Defs.lean`); `V0` = V_0 in der J-Form (`FamDefs.lean`), unter (SC) gleich f_0(Ŝ) nach `Fam.spaces_gen` Teil 5; `Yset` = Y; `IsAModule alg M` heißt `∀ x ∈ M, aVec alg 1 * x ∈ M ∧ aVec alg 2 * x ∈ M`; `FiberProp` = (FE); `Scaled` = (SC). Die Dimension eines Unterraums ist `finrank K`.

### 6.4 Abweichung von (K) gegenüber dem Protokoll

**Keine.** `satzK` sagt wörtlich: für jeden Körper K (Variable `K : Type u`), alle m, r, jedes Verfahren der Länge r für ⟨3,2,m⟩ mit (SC) (`hs`) und (FE) (`hf`): aus dim K″ = dim K′ + dim J³_0 (`hK`) folgt dim V_0 + 12m ≤ 4·dim K″. Einzige Lesart: V_0 ist in Lean die J-Form `Fam.V0`; das Protokoll schreibt V_0 ohne Fassung, und unter (SC) sind beide Fassungen gleich (`Fam.spaces_gen` Teil 5). Ich nehme die J-Form, weil sie ohne N und Ŝ auskommt und (K3) sie unmittelbar benutzt.

### 6.5 Abweichungen von (K1) und (K2) gegenüber dem Protokoll (nur Form)

- **(K1)** enthält über das Protokoll hinaus l = 0 (also Θ(J³_0) ⊆ K″), die Disjunktheit und die Ungleichung dim K′ + dim J³_0 ≤ dim K″. Grund: Glied 3 braucht diese Ungleichung, und sie steht im selben Beweis. Der Inhalt aus dem Protokoll (a_l·Θ(j) ∈ K″ für l = 1, 2; Abschluss bei Gleichheit) ist enthalten, nicht abgeschwächt.
- **(K2)** steht als `2 * r ≤ 2 * finrank K (Kpp alg) + (Yset alg).card` statt 2·(r − dim K″) ≤ |Y|. Grund: keine abgeschnittene Subtraktion in ℕ. Gleichwertig, weil dim K″ ≤ r (`Submodule.finrank_le`, `Module.finrank_fin_fun`).
- **(K3)** wie im Protokoll.

---

## 7. Lean-Gegenstücke der Aussagen (Stand `stufe11` bei `c194805`)

„wörtlich“: Ein Lean-Satz trägt den Wortlaut. „überträgt sich“: Ein Lean-Satz steht für andere Zahlen oder mit anderer Voraussetzung da, sein Beweis geht mit geänderten Zahlen oder Voraussetzungen durch; ein neuer Satz ist nötig. „fehlt“: kein Gegenstück.

| Aussage | Gegenstück (Datei unter `lean/YangBounds/`, Name) | Stand |
|---|---|---|
| (T1) bis (T14) | Tabelle in Abschnitt 2 | wörtlich |
| Glied 1 (1a) | `FamFrame.lean`, `Fam.frame_gen` | wörtlich |
| Glied 1 (1b) | `FamFrame.lean`, `Fam.no_zero_forms_fam` (nur 5k + 2, 24k + 10) | überträgt sich (andere Zahlen, 120k + 74 > 120k + 70) |
| Glied 2 | `FamRestfall.lean`, `Fam.restfall_fam` (nur 5k + 2, ein Restfall) | überträgt sich (gleiche Zutaten, drei Fälle statt einem) |
| Glied 2, Folgerungen | `FamRestfall.lean`, `Fam.spaces_fam` (nur 5k + 2, mit K′ = JP_1) | überträgt sich teilweise; dim J³_0 braucht (3.1) |
| (3.1) dim J³_0 + rk L = 2m | `FamBrent.lean`, `Fam.decomp_gen` Teil 6 nur unter K′ = JP_1 (also rk L = dim Q) | fehlt in allgemeiner Form |
| Glied 3 | `FamGM.lean`, `Fam.kpp_fam` (nur 5k + 2, dort dim K″ = 3m) | fehlt (neue Zusammensetzung aus (★), (3.1), Glied 2, (K1) (ii)) |
| Glied 4 (K1) | `FamGM.lean`, `Fam.theta_le_fam`, `Fam.satzG_GM_fam` (nur 5k + 2, über `Fam.KS'_fam`); Bausteine `Fam.decomp_gen` Teile 4, 5, 7 allgemein | fehlt (neuer, kürzerer Beweis über (4.1)) |
| Glied 5 (K2) | `FamSatzG.lean`, Beweis von `Fam.satzG_G0_G3_fam` (Abschnitte `hcover` bis `hYge`) | überträgt sich (Zahl 9k + 4 wird r − dim K″; die Voraussetzung „𝒜-Modul“ tritt an Stelle von `Fam.satzG_GM_fam`) |
| Glied 6 (K3) | – (Bausteine (T1), (T4) bis (T7)) | fehlt |
| Satz (K) | – | fehlt (Zusammensetzung, wenige Zeilen) |
| Glied 7 (7a) | `FamKern.lean`, `Fam.kern_fam` (anderer Weg) | fehlt (neue Zusammensetzung) |
| Glied 7 (7b) | `FamEndsatz.lean`, `Fam.no_algorithm_family` | überträgt sich |
| Glied 7 (7c) | `FamEndsatz.lean`, `Fam.lower_bound_family`; `MatMulRank/SolutionFamily.lean` | überträgt sich |

**Zählung.** 13 Aussagen der Glieder und des Satzes (K), ohne die Tatsachen (T): wörtlich **1** (1a); überträgt sich **6** (1b, Glied 2, Folgerungen von Glied 2, (K2), 7b, 7c); fehlt **6** ((3.1), Glied 3, (K1), (K3), (K), 7a). In der Zählung der Gerüst-Aussagen (Abschnitt 8) haben 8 keine Vorlage in Lean und 7 einen Lean-Beweis als Vorlage.

**Hinweise zum Bestand (keine Lücken).**

1. Alle gebrauchten Definitionen gibt es schon für allgemeines m, r (`K327Defs.lean`, `FamDefs.lean`, `S8KppAnwendung.lean`). Neu ist keine Definition im Kopf eines Satzes. Im Beweis von (K3) braucht man π auf J als lineare Abbildung. Lean hat `piv alg y` nur auf Koordinaten. Vorschlag für den Beweisauftrag: `piJ : Jspace alg →ₗ[K] (Fin r → K)` aus der Basis `Basis.span (S8.qVec_linearIndependent alg)` mit `piJ ⟨jv alg y, _⟩ = piv alg y`; D_1, Ψ, D, F und Φ als lokale Definitionen im Beweis oder als `private` Hilfssätze in `Fam3K3.lean`.
2. Die Dateien zu B-036 (`Fam*.lean`, `MatMulRank/ChallengeFamily.lean`, `SolutionFamily.lean`, `FamilyCheck.lean`, `comparatorFamily.json`, `palomarFamily/`) und zu den anderen Einträgen bleiben unverändert. Was dort nur für ⟨3,2,5k+2⟩ steht, bekommt einen neuen Satz in einer neuen Datei; allgemeine Hilfssätze werden importiert, nicht kopiert.
3. `Fam.satzG_G0_G3_fam` ist für (K2) die Vorlage. Der Beweis benutzt die Familienzahlen nur in `hsumE` (9k + 4), im Typ `Fin (24 * k + 10)` und im Schluss auf |Y| = 18k + 8; der Rest geht wörtlich mit `Fin r`.

---

## 8. Vorgeschlagene Aussagen des Gerüsts

### 8.1 Allgemeines

- Namensraum `YangBounds.Fam3`, Kontext wie 6.1. Für die Familie: `(k : ℕ) (alg : BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15))`, je nach Aussage mit `(hk : 1 ≤ k)` oder `(hk : 2 ≤ k)`. Größen mit Subtraktion stehen ohne Subtraktion (`finrank … + 1 = 3 * k`).
- Eine Datei je späterem Beweisauftrag (3.4 des Bauplans der Stufe 8). Jeder Beweisauftrag darf alle Aussagen des Gerüsts benutzen, auch mit `sorry`.
- „Lean-nah“ wie in den Bauplänen der Stufen 6 und 8: Der Gerüstauftrag legt die genauen Typen fest und darf den Wortlaut ändern, wenn das Gerüst sonst nicht baut, mit altem und neuem Wortlaut im Bericht. Der Wortlaut von D-01 bis D-04 kommt aus dem Tor und wird danach nur nach der Regel „Aussagen ändern“ geändert.

### 8.2 Aussagen

**Im Tor (Runde 2, ohne `sorry`):**

| Nr. | Name | Aussage | Glied | Datei | hängt ab von |
|---|---|---|---|---|---|
| D-01 | `Fam3.k1` | Abschnitt 6.2 | 4 | `Fam3K1.lean` | `Fam.decomp_gen`, `K327.decomp_W_Theta_eq_zero`, `K327.decomp_Kprime_le_Kpp`, `Fam.basics_aVec_zero` |
| D-02 | `Fam3.k2` | Abschnitt 6.2 | 5 | `Fam3K2.lean` | `Fam.scaled_basics_gen`, `Fam.decomp_gen` (Teil 1), `K327.fiber_decomposition`, Hilfssätze aus `K327SatzG.lean` (`satzG_finrank_kOn` u. a.); Vorlage `Fam.satzG_G0_G3_fam` |
| D-03 | `Fam3.k3` | Abschnitt 6.2 | 6 | `Fam3K3.lean` | `Fam.scaled_basics_gen`, `Fam.brent_groups_gen`, `K327.decomp_W_Theta_eq_zero`, `K327.decomp_finrank_Kprime`, `K327.finrank_KOn`, `S8.qVec_linearIndependent` |
| D-04 | `Fam3.satzK` | Abschnitt 6.2 | (K) | `Fam3SatzK.lean` | D-01, D-02, D-03, `K327.decomp_finrank_Kprime` |

**Mit `sorry` im Gerüst (5):**

| Nr. | Name | Aussage (Lean-nah) | Glied | Datei | hängt ab von |
|---|---|---|---|---|---|
| D-05 | `Fam3.no_zero_forms_fam3` | `[Infinite K] (k) (alg : BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15)) : ∀ t, alg.alpha t ≠ 0` | 1 (1b) | `Fam3Frame.lean` | Vorlage `Fam.no_zero_forms_fam` |
| D-06 | `Fam3.restfall_fam3` | `(k) (hk : 1 ≤ k) (alg) (h1 : YangN3Teil3.SN1 alg) (h2 : YangN3Teil3.SN2 alg) : finrank K (YangN3Teil3.Kbar alg) = 4 * k + 3 ∧ ((finrank K (range (YangN3Teil3.L alg)) = 4 * k + 2 ∧ finrank K (range (YangN3Teil3.H alg)) = 2 * k + 2 ∧ finrank K (YangN3Teil3.N alg) = 3 * k + 1 ∧ finrank K (YangN3Teil3.Ssub alg) + 1 = 3 * k) ∨ (finrank K (range (YangN3Teil3.L alg)) = 4 * k + 3 ∧ finrank K (range (YangN3Teil3.H alg)) = 2 * k + 3 ∧ finrank K (YangN3Teil3.N alg) = 3 * k ∧ (finrank K (YangN3Teil3.Ssub alg) + 3 = 3 * k ∨ finrank K (YangN3Teil3.Ssub alg) + 2 = 3 * k)))` | 2 | `Fam3Restfall.lean` | Vorlage `Fam.restfall_fam` |
| D-07 | `Fam3.finrank_J30_add_rank_L` | `{m r} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) : finrank K (J30 alg) + finrank K (range (YangN3Teil3.L alg)) = 2 * m` | 3, (3.1) | `Fam3J30.lean` | `YangN3Teil3.finrank_map_mkQ_add`, `Fam.basics_J_eq`, `Fam.basics_phi_eq'`, `S8.finrank_Jspace` |
| D-08 | `Fam3.spaces_fam3` | `(k) (hk : 1 ≤ k) (alg) (hs : Scaled alg) (h2) : finrank K (Kprime alg) = 9 * k + 6 ∧ ((finrank K (f0N alg) = 3 * k + 1 ∧ finrank K (V0 alg) + 1 = 3 * k ∧ finrank K (J30 alg) = 6 * k + 4) ∨ (finrank K (f0N alg) = 3 * k ∧ (finrank K (V0 alg) + 3 = 3 * k ∨ finrank K (V0 alg) + 2 = 3 * k) ∧ finrank K (J30 alg) = 6 * k + 3))` | 2 (Folgerungen), (3.1) | `Fam3Spaces.lean` | D-06, D-07, `Fam.scaled_basics_gen`, `Fam.spaces_gen`, `K327.decomp_finrank_Kprime` |
| D-09 | `Fam3.kpp_fam3` | `(k) (hk : 1 ≤ k) (alg) (hs) (h2) : finrank K (Kpp alg) = finrank K (Kprime alg) + finrank K (J30 alg)` | 3 | `Fam3Kpp.lean` | D-01 (Teil 3), D-08, `S8.kpp_dim_bound_alg` |

**Zusammensetzungen, die das Gerüst ohne eigenes `sorry` liefert (6):**

| Nr. | Name | Aussage (Lean-nah) | Glied | Datei | folgt aus |
|---|---|---|---|---|---|
| D-10 | `Fam3.kern_fam3` | `(k) (hk : 2 ≤ k) (alg) (hs) (h2) (hf : FiberProp alg) : False` | 7 (7a) | `Fam3Kern.lean` | D-04, D-08, D-09, `S8.kpp_dim_bound_alg`; `omega` mit Fallunterscheidung (Abschnitt 9) |
| D-11 | `Fam3.no_algorithm_family3` | `[Infinite K] (k) (hk : 2 ≤ k) : IsEmpty (BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15))` | 7 (7b) | `Fam3Endsatz.lean` | D-05, `Fam.frame_gen`, D-10 |
| D-12 | `Fam3.lower_bound_family3` | `(K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) : 24 * k + 16 ≤ YangBounds.tensorRank K 3 2 (5 * k + 3)` | 7 (7c) | `Fam3Endsatz.lean` | `le_tensorRank_of_infinite`, `yang_n3_infinite`, D-11 |
| D-13 | `MatMulRank.lower_bound_family3` | Satz der Aussagen-Datei (Abschnitt 10) | 7 (7c) | `MatMulRank/SolutionFamily3.lean` | D-12, `MatMulRank.tensorRank_eq_yangBounds` |
| D-14 | `Fam3.kern_fam_via_K` | Aussage von `Fam.kern_fam`: `(k) (hk : 1 ≤ k) (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs) (h2) (hf) : False` | Probe | `Fam3Probe.lean` | D-04, `Fam.kpp_fam`, `Fam.spaces_fam` (Abschnitt 12) |
| D-15 | `MatMulRank.lower_bound_family3_check_k_two` | `(K : Type u) [Field K] : 64 ≤ MatMulRank.tensorRank K 3 2 13` | Gegenprobe | `MatMulRank/Family3Check.lean` | D-13 mit k = 2 (`norm_num`) |

Zählung: 4 im Tor + 5 mit `sorry` + 6 Zusammensetzungen = **15**. Ohne Vorlage in Lean (fehlen ganz): D-01, D-03, D-04, D-07, D-08 (in der Form mit drei Fällen; `Fam.spaces_fam` deckt nur einen Fall mit K′ = JP_1), D-09, D-10, D-14 (**8**); mit Vorlage (überträgt sich): D-02, D-05, D-06, D-11, D-12, D-13, D-15 (**7**).

### 8.3 Dateien

| Datei | Inhalt | ändert |
|---|---|---|
| `YangBounds/Fam3K1.lean` | D-01 | Runde 2 |
| `YangBounds/Fam3K2.lean` | D-02 | Runde 2 |
| `YangBounds/Fam3K3.lean` | D-03 | Runde 2 |
| `YangBounds/Fam3SatzK.lean` | D-04 | Runde 2 |
| `YangBounds/Fam3Frame.lean` | D-05 | ein Beweisauftrag |
| `YangBounds/Fam3Restfall.lean` | D-06 | ein Beweisauftrag |
| `YangBounds/Fam3J30.lean` | D-07 | ein Beweisauftrag |
| `YangBounds/Fam3Spaces.lean` | D-08 | ein Beweisauftrag |
| `YangBounds/Fam3Kpp.lean` | D-09 | ein Beweisauftrag |
| `YangBounds/Fam3Kern.lean` | D-10 | Gerüst |
| `YangBounds/Fam3Endsatz.lean` | D-11, D-12 | Gerüst |
| `YangBounds/Fam3Probe.lean` | D-14 | Probe (Abschnitt 12) |
| `MatMulRank/ChallengeFamily3.lean` | Aussagen-Datei (Abschnitt 10) | Tor, Punkt 5 |
| `MatMulRank/SolutionFamily3.lean` | D-13 | Gerüst |
| `MatMulRank/Family3Check.lean` | D-15 | Gerüst |
| `lean/comparatorFamily3.json` | `challenge_module` `MatMulRank.ChallengeFamily3`, `solution_module` `MatMulRank.SolutionFamily3`, `theorem_names` `["MatMulRank.lower_bound_family3"]`, `permitted_axioms` wie `comparatorFamily.json` | Gerüst |

`lakefile.toml` muss nicht geändert werden (Globs `YangBounds.+`, `MatMulRank.+`, wie im Bauplan der Stufe 8 nachgesehen). Für den Axiom-Bericht braucht jede der 15 Aussagen eine Zeile; die bestehenden Zeilen in `lean/Axioms.lean` und `SKELETON_FAMILY` in `.github/scripts/lean_report.py` bleiben, neue kommen dazu (etwa eine Liste `SKELETON_FAMILY3` mit Summenzeile). Hinweis an den Orchestrator: Die Zweig-Filter in `lean-project.yml`, `comparator.yml`, `zweitlauf.yml` und `zweitlauf-b016.yml` nennen `stufe11` bei `c194805` noch nicht, und der Vergleich des Definitionsblocks prüft `ChallengeFamily3.lean` noch nicht.

---

## 9. Wie der Endsatz aus den Aussagen folgt

1. **Kern (D-10).** Gegeben `alg` der Familie mit (SC), (SN2), (FE), `hk : 2 ≤ k`. D-08 (mit `1 ≤ k` aus `hk`) gibt dim K′ = 9k + 6 und Fall 1 oder 2 mit dim f0N, dim V0, dim J30. `S8.kpp_dim_bound_alg` gibt dim K″ + 3(5k + 3) ≤ 3(9k + 6) + dim f0N. D-09 gibt hK, D-04 dann dim V0 + 12(5k + 3) ≤ 4·dim K″. Fall 1: dim K″ ≤ 15k + 10 und dim V0 = 3k − 1, also 63k + 35 ≤ 60k + 40, `omega` mit k ≥ 2. Fall 2: dim K″ ≤ 15k + 9 und dim V0 ≥ 3k − 3, also 63k + 33 ≤ 60k + 36, `omega`. (Die Gleichheit aus D-09 wird nur als Voraussetzung von D-04 gebraucht; die obere Schranke kommt aus (★).)
2. **Rahmen (D-05, `Fam.frame_gen`).** Über unendlichem K gibt D-05 „keine Nullform“, `Fam.frame_gen` ein `alg'` derselben Länge mit (SC), (SN2), (FE).
3. **D-11.** Ein Verfahren der Länge 24k + 15 gäbe nach 2. eines wie im Kern; D-10 schließt es aus.
4. **D-12.** `le_tensorRank_of_infinite (fun L _ _ r' alg => …) K`; `yang_n3_infinite L (m := 5 * k + 3) (by omega) r' alg` gibt `24 * (5 * k + 3) + 2 ≤ 5 * r'`, also `24 * k + 15 ≤ r'` (`omega`); ist `r' < 24 * k + 16`, dann `r' = 24 * k + 15`, `subst`, D-11; sonst fertig.
5. **D-13.** `rw [MatMulRank.tensorRank_eq_yangBounds]` und D-12, wie `MatMulRank/SolutionFamily.lean`.
6. **D-15.** `have h := lower_bound_family3 K 2 le_rfl; norm_num at h; exact h` (24·2 + 16 = 64, 5·2 + 3 = 13), wie `MatMulRank/FamilyCheck.lean`.

Damit ist der Endsatz im Gerüst ohne eigenes `sorry` aus D-01 bis D-09 zusammengesetzt.

---

## 10. Aussagen-Datei

`lean/MatMulRank/ChallengeFamily3.lean`, nach dem Muster von `MatMulRank/ChallengeFamily.lean`: dieselben vier `public import`-Zeilen aus Mathlib, derselbe Block der gemeinsamen Definitionen zeichengleich (von `-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS`, einschließlich der Kommentarzeile mit „identical in MatMulRank/Challenge.lean and MatMulRank/Definitions.lean“), dann der Satz. Vorschlag für den Teil außerhalb des Blocks (den Block schreibe ich hier nicht ab, er wird aus `ChallengeFamily.lean` kopiert):

```lean
module

public import Mathlib.Algebra.Field.Defs
public import Mathlib.Algebra.Module.LinearMap.Defs
public import Mathlib.Data.Matrix.Mul
public import Mathlib.Order.Lattice.Nat

@[expose] public section

/-!
# Statement: a lower bound for the tensor rank of `⟨3, 2, 5k + 3⟩` matrix multiplication

This is a statement file in the format of `MatMulRank/ChallengeFamily.lean`. It imports only
Mathlib. Its block of shared definitions is character for character the block of
`MatMulRank/Challenge.lean`, `MatMulRank/Challenge327.lean` and `MatMulRank/ChallengeFamily.lean`.

## The notion

(as in `MatMulRank/ChallengeFamily.lean`, section "The notion", unchanged)

## The claim

`MatMulRank.lower_bound_family3`: for every field `K` (no assumption on the characteristic,
finiteness or algebraic closedness) and every natural number `k ≥ 2`,
`24 * k + 16 ≤ R_K(⟨3, 2, 5 * k + 3⟩)`.

In words: for `k ≥ 2`, a `3 × 2` and a `2 × (5k + 3)` matrix cannot be multiplied by a
bilinear algorithm with `24 * k + 15` or fewer multiplications, over any field.

For `k = 2` the claim reads `64 ≤ R_K(⟨3, 2, 13⟩)`.

## Limitations of the statement

* The statement concerns bilinear algorithms (tensor rank), not border rank, not symmetric
  rank and not commutative algorithms.
* The statement is a lower bound only; it makes no claim about an upper bound.
* The statement says nothing about `k = 0` or `k = 1` (`⟨3, 2, 3⟩`, `⟨3, 2, 8⟩`).
* `tensorRank` is written as `sInf` of the set of lengths of bilinear algorithms. With Mathlib's
  convention `sInf ∅ = 0`, an empty set would make `24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3)`
  false, not true, so the convention cannot make the claim vacuous. The set is not empty
  (schoolbook algorithm).
-/

-- BEGIN SHARED DEFINITIONS (identical in MatMulRank/Challenge.lean and MatMulRank/Definitions.lean)
-- (block copied character for character from MatMulRank/ChallengeFamily.lean)
-- END SHARED DEFINITIONS

namespace MatMulRank

universe u

/-- **A lower bound for the tensor rank of `⟨3, 2, 5k + 3⟩`.** For every field `K` and every
natural number `k ≥ 2`, every bilinear algorithm for the product of a `3 × 2` matrix and a
`2 × (5k + 3)` matrix over `K` needs at least `24 * k + 16` multiplications:
`24 * k + 16 ≤ R_K(⟨3, 2, 5k + 3⟩)`. -/
theorem lower_bound_family3 (K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) :
    24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3) := by
  sorry

end MatMulRank
```

Der Satz ist wörtlich der Zielsatz des Protokolls (`theorem lower_bound_family3 (K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) : 24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3)`), mit `tensorRank` aus dem Block. Der Abschnitt „The notion“ wird aus `ChallengeFamily.lean` wörtlich übernommen; ich kürze ihn hier nur ab. Das gewollte `sorry` der Aussagen-Datei folgt dem Muster der drei vorhandenen Aussagen-Dateien. `SolutionFamily3.lean` importiert `MatMulRank.Definitions`, `MatMulRank.Solution` und `YangBounds.Fam3Endsatz`, nicht die Aussagen-Datei (gleicher Satzname).

---

## 11. Verteilung auf Aufträge

Grundsätze: höchstens 6 Aufträge je Runde; keine Abhängigkeit innerhalb einer Runde (Protokoll Abschnitt 6); jeder Auftrag ändert nur seine Dateien aus 8.3 und seinen Bericht; Pull Requests unter `lean/` und an Workflows gehen an `stufe11`. Die Runden 1 und 2 enthalten nur die sechs Punkte des Tors.

### 11.1 Übersicht

| Runde | Aufträge | Aussagen |
|---|---|---|
| 1 | Bauplan (dieser Auftrag), Nachrechnung von Glied 2 und 3 mit Gegenproben k = 0 und k = 1, Karte der Restklassen; Wegprüfung durch Sol auf `lean/prosa/s11_wegpruefung_vorlage.md` (Anfrage des Orchestrators, kein Subagent; sie setzt diese Datei voraus) | – |
| 2 | (1) **Satz (K)**: D-01 bis D-04 in vier Dateien, ohne `sorry`, Zeilen im Axiom-Bericht. (2) Aussagen-Datei `ChallengeFamily3.lean` mit Definitionsvergleich im Workflow. Daneben, falls nicht in Runde 1: Karte der Restklassen | D-01 bis D-04 |
| 3 | (1) Gerüst: D-05 bis D-09 mit `sorry`, D-10 bis D-13 und D-15 ohne eigenes `sorry`, `comparatorFamily3.json`, Zeilen im Axiom-Bericht, Bau grün auf `stufe11`. (2) Probe D-14 (hängt nur an D-04 und an `Fam.*`, beide nach dem Tor fertig). (3) Prüfer für den Aussagen-Abgleich der Aussagen-Datei; dazu die Anfrage an Sol (Orchestrator) | Gerüst, Probe |
| 4 | Beweise: (1) `Fam3Frame` D-05; (2) `Fam3Restfall` D-06; (3) `Fam3J30` D-07; (4) `Fam3Spaces` D-08; (5) `Fam3Kpp` D-09 | 5 Aufträge, 5 Aussagen |
| 5 bis 9 | Reserve: gemeldete Lücken, gescheiterte Beweise, Wortlautänderungen, zweite Abgleich-Anfrage | – |
| 10 | Schlusslauf auf `stufe11` (Bau, Axiom-Bericht, Zweitlauf, Comparator), Bericht | – |

### 11.2 Zuschnitt von Runde 2 [E]

**Empfehlung: ein Auftrag für D-01 bis D-04.** Begründung:

1. Punkt 3 des Tors verlangt (K) ohne `sorry`. Der Beweis von (K) ist eine Zusammensetzung aus (K1), (K2), (K3) (Abschnitt 4.5). Wer (K) schreibt, braucht die drei Sätze als Lean-Sätze, sonst baut die Datei nicht.
2. Ein Schnitt in Aufträge „(K1)“, „(K2)“, „(K3)“, „(K)“ hätte den vierten vom Ergebnis der ersten drei abhängig. Das verbietet Abschnitt 6 innerhalb einer Runde. Ein Schnitt, in dem (K) nur mit (K1), (K2), (K3) als Voraussetzungen (`satzK_of` mit drei Aussagen als Hypothesen) entsteht, ist unabhängig, liefert aber nicht (K) selbst; die eine Zeile, die daraus (K) macht, bliebe für Runde 3, und Punkt 3 des Tors wäre am Ende von Runde 2 nicht erfüllt.
3. Ein Schnitt ohne Abhängigkeit, der (K) in Runde 2 vollständig liefert, existiert deshalb nur in der Form „ein Auftrag für alle vier“. Ich habe keinen anderen gefunden.
4. Größe nach Einschätzung (nicht gemessen): D-01 klein (etwa 50 Zeilen), D-02 mittel (etwa 150 Zeilen, Abschrift aus `FamSatzG.lean`), D-03 groß (etwa 200 bis 250 Zeilen, neu), D-04 sehr klein. Zusammen in der Größe eines großen Auftrags der Stufe 8 (`FamSatzG.lean` hat 277 Zeilen).
5. Damit der Auftrag nicht an einem Teil hängen bleibt: Reihenfolge D-01, D-02, D-03, D-04 mit Zwischen-Commits; der Auftrag bekommt die Schrittfolge aus 4.2 bis 4.5 und die Spalte „hängt ab von“ aus 8.2, für D-02 ausdrücklich den Beweis von `Fam.satzG_G0_G3_fam` als Vorlage, für D-03 Hinweis 1 aus Abschnitt 7.

Daneben in Runde 2 unabhängig: die Aussagen-Datei (Punkt 5 des Tors; sie hängt von keinem Lean-Satz ab) und gegebenenfalls die Karte der Restklassen. Der Aussagen-Abgleich hängt an der Aussagen-Datei und gehört deshalb in Runde 3.

### 11.3 Anmerkungen [E]

- D-14 (Probe) und das Gerüst sind unabhängig: Die Probe braucht nur D-04 und Sätze der Stufe 8, beide liegen nach dem Tor vor. Sie kann deshalb schon in Runde 3 neben dem Gerüst laufen.
- In Runde 4 hängt keiner der fünf Aufträge von einem anderen ab: Jeder darf die Aussagen der anderen mit `sorry` benutzen (D-08 benutzt D-06 und D-07, D-09 benutzt D-08 und D-01).
- Größe nach Einschätzung: D-05, D-07, D-09 klein; D-06, D-08 mittel (Fallunterscheidung mit `omega`).
- Wird in Runde 2 eine Lücke in (K1) bis (K3) gefunden, ist sie eine Lücke im Sinn der Stufe, und nach Punkt 3 des Tors endet die Stufe, wenn sie am Ende von Runde 2 nicht geschlossen ist.

---

## 12. Probe nach dem Tor: zweiter Beweis der Aussage von `Fam.kern_fam` aus (K)

**Aussage (D-14).** Wortgleich mit `Fam.kern_fam` (`FamKern.lean`): für jeden Körper K, k ≥ 1 und jedes Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩ mit (SC), (SN2), (FE) gilt `False`. Eigene Datei `Fam3Probe.lean`, Name `Fam3.kern_fam_via_K`. Die Dateien zu B-036 bleiben unverändert.

**Beweis [H], nur aus (K) und Sätzen der Stufe 8, die `Fam.G4'_fam`, `Fam.local_fam` und `Fam.satzG_G0_G3_fam` nicht benutzen:**
1. `Fam.kpp_fam`: dim K″ = 15k + 6. `Fam.spaces_fam`: dim K′ = 9k + 4, dim V_0 + 2 = 3k, dim J³_0 = 6k + 2.
2. Also dim K″ = dim K′ + dim J³_0 (15k + 6 = 9k + 4 + 6k + 2), die Voraussetzung von (K).
3. (K) gibt dim V_0 + 12(5k + 2) ≤ 4(15k + 6), also dim V_0 ≤ 0. Mit dim V_0 = 3k − 2 ≥ 1 ist das ein Widerspruch (`omega`).

Was die Probe zeigt: (K) ist mit dem Satz zu B-036 verträglich und ersetzt dort die Glieder 8 bis 10 (G4′, Operatoren, G21′) des Wegs der Stufe 8. Sie kann (K) nicht widerlegen, weil sie dieselbe Aussage auf einem zweiten Weg herleitet; sie fängt aber einen falschen Wortlaut von (K) (etwa 12m statt einer anderen Zahl oder vertauschte Seiten) ab. Die Probe ändert keinen Status.

---

## 13. Eigene Rechnung zu den Gegenproben k = 0 und k = 1 [H]

Diese Rechnung ersetzt nicht die unabhängige Nachrechnung (Punkt 2 des Tors), die diesen Bauplan nicht sieht. Sie steht hier, damit Abweichungen später auffallen.

### 13.1 k = 0 (m = 3, r = 15; Verfahren dieser Länge gibt es)

dim Q = 3, dim K′ = 6. (G) gibt rk H ≤ rk L ≤ 3. Ist rk H ≤ 1, dann dim N ≥ 2 und (I) gibt rk L + 2 ≤ 2·rk H ≤ 2, also rk L = 0 und rk H = 0 im Widerspruch zu rk L + 2 ≤ 0. Also rk H ∈ {2, 3}.
- rk H = 3: dim N = 0, rk L = 3, dim Ŝ = 0. (★): dim K″ ≤ 18 + 0 − 9 = 9; dim J³_0 = 6 − 3 = 3; untere Schranke 9. Also dim K″ = 9 = dim K′ + dim J³_0, und (K) sagt 0 + 36 ≤ 36. Kein Widerspruch.
- rk H = 2: dim N = 1, rk L ∈ {2, 3}, dim Ŝ = 0 (Ŝ ≠ 0 gäbe dim Ŝ ≤ −1). rk L = 2: dim K″ ≤ 10, dim J³_0 = 4, untere Schranke 10, (K): 36 ≤ 40. rk L = 3: dim K″ ∈ {9, 10}; nur bei 9 ist (K) anwendbar und sagt 36 ≤ 36.
Der Weg liefert bei k = 0 in keinem Fall einen Widerspruch. Glied 2 setzt k ≥ 1 voraus, Glied 7 k ≥ 2; beides ist nötig.

### 13.2 k = 1 (m = 8, r = 39)

Die drei Fälle aus Glied 2 mit k = 1: Fall 1 (rk L = 6, rk H = 4, dim N = 4, dim Ŝ = 2, dim K″ = 25), Fall 2a (rk L = 7, rk H = 5, dim N = 3, dim Ŝ = 0, dim K″ = 24), Fall 2b (dim Ŝ = 1, dim K″ = 24). (K) sagt dim V_0 + 96 ≤ 4·dim K″: Fall 1: 98 ≤ 100, kein Widerspruch; Fall 2a: 96 ≤ 96, kein Widerspruch; Fall 2b: 97 ≤ 96, Widerspruch. **Bei k = 1 schließt der Weg die Fälle 1 und 2a nicht.** Das ist kein Widerspruch zum Ziel, das k ≥ 2 verlangt; es erklärt die Schranke k ≥ 2 im Zielsatz.

---

## 14. Lücken

**Keine gefunden.** Ich habe jeden Schritt in Abschnitt 3 und 4 gegen seine Voraussetzungen nachgerechnet [H] oder einem Lean-Satz zugeordnet [L] (Abschnitt 5). Besonders nachgesehen:

- **(K1), Gleichung (4.1).** Die Syzygie lautet mit a_0 = 1 genau Σ_i a_i·j_i = 0; das Abziehen von b_l·Σ_i a_i·j_i ist erlaubt; die Summanden (a_l·b_i − a_i·b_l)·j_i haben die Form von (T9) (`Fam.decomp_gen` Teil 7 mit (i, k) := (l, i), dort für alle `i k : Fin 3` und `j ∈ Jspace alg`). Für l = 0 und i = 0 ist der Summand 0.
- **(K1) (ii).** (T7) gilt ohne (SC) und für ganz J³, also insbesondere auf J³_0; daraus Injektivität und Disjunktheit (`Fam.decomp_gen` Teile 4, 5 sagen dasselbe).
- **(K2).** Der Gang von `Fam.satzG_G0_G3_fam` benutzt die Zahl 9k + 4 = r − dim K″ und die Modul-Eigenschaft; die Ungleichung |T_ξ| ≤ 2·d_ξ braucht K′ ⊆ K″ und χ_ξ·K″ ⊆ K″, die Gleichheit auf Ω-Fasern braucht (FE). Die Zerlegung dim K″ = Σ d_ξ braucht die Interpolation in (T10); sie gilt über jedem Körper, weil nur endlich viele Punkte ξ(t) vorkommen.
- **(K3).** (6.1): Auf Y ist b_i = a_i·b_0 für i = 1, 2 genau wegen c_i = 0 (T1), für i = 0 wegen a_0 = 1. (6.3): u(h) und s(h) brauchen π(a·h), also a·h ∈ J; das ist die Bedingung h ∈ D_1. (6.5): Für v ∈ V_0 sind v und a·v in D_1; das folgt aus V_0 = D_N ∩ a_1^{-1}D_N ∩ a_2^{-1}D_N und D_N ⊆ J ∩ a_1^{-1}J. Die drei Gleichungen in (6.5) habe ich Term für Term addiert. (6.7): Aus c(t)²·v(t) = 0 folgt c(t)·v(t) = 0, weil K nullteilerfrei ist; Charakteristik spielt keine Rolle. Gebraucht wird nur (SC), weder (SN2) noch (FE).
- **(3.1).** Das Bild von L ist (a_1·J + a_2·J + J)/J; dafür braucht man unter (SC), dass φ_i(y) = a_i·j_y (`Fam.basics_phi_eq'`) und dass das J aus Yangs Definition `Jspace` ist (`Fam.basics_J_eq`).
- **Zahlen.** Glied 2: Die Kette braucht dim N ≥ 2 für (I); das gilt wegen dim N ≥ 3k ≥ 3 (k ≥ 1). In Fall 1 ist Ŝ ≠ 0 wegen 3k − 1 ≥ 2. Glied 3 und 7 nachgerechnet wie in 1.4. Glied 1: 120k + 74 > 120k + 70 für jedes k. Endsatz: 5(24k + 14) < 24(5k + 3) + 2 ≤ 5(24k + 15).

**Hinweise ohne Lückencharakter:**

1. **k = 1.** Der Weg lässt die Fälle 1 und 2a offen (13.2). Das Protokoll verlangt k ≥ 2; nichts ist zu tun.
2. **(K2) ohne Subtraktion, (K1) mit Zusätzen** (6.5): nur Form, nicht schwächer.
3. **Die Gleichheit dim K″ = dim K′ + dim J³_0 in Glied 3** kommt in allen drei Fällen daher, dass Yangs Ungleichung (G) dort mit Gleichheit gilt (rk H = rk L − 2k). Im Kern (D-10) wird sie nur als Voraussetzung von (K) gebraucht.
4. **Zweig.** `stufe11` liegt bei `c194805` und ist noch in keinem Workflow-Filter (Abschnitt 8.3, letzter Absatz).

Wird beim Gerüst oder in einem Beweis doch ein Schritt gefunden, der nicht folgt, gilt die Regel des Protokolls: Meldung mit Begründung in einer Datei, Schließen oder Bestätigen in der nächsten Runde.

---

## 15. Dateien und Verbrauch

- Diese Datei: `lean/prosa/s11_familie3_bauplan.md`. Zweite Datei des Auftrags: `lean/prosa/s11_wegpruefung_vorlage.md` (Abschnitte 4.1 bis 4.6 wortgleich, davor Definitionen und vorausgesetzte Aussagen). Keine andere Datei geändert.
- Subagenten: keine. Fremdmodell-Anfragen: keine. Keine Rechnung mit einem Programm, kein Lean-Bau.
- Dauer: aus den Git-Zeitstempeln des Zweigs `claude/project-thread-ugtvcz` (Basis `stufe11` bei `c194805`).
