# S10-04: Kurzer Weg für ⟨3,2,5k+2⟩ mit e = 0 und dem Lemma über V_0

> **Hinweis vorab.** Diese Datei setzt keinen Status und enthält kein Prüfurteil. Nichts hier hat einen Status über „behauptet“. Die Schritte unten habe ich in diesem Auftrag von Hand nachgerechnet und an den gespeicherten Verfahren mit einem Programm nachgerechnet; das ist keine Prüfung nach Abschnitt 5 des Protokolls. Es entsteht kein Lean, keine Datei unter `lean/` wird geändert, es wurde kein Lean gebaut.

- Auftrag: S10-04, Stufe 10, Frage 2. Rolle: Bauplan.
- Grundlage: `main` bei `ce0c348`. Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitte 1 bis 3 (Stufen 7 bis 10), 5 und 6; `STATUS.md`; `LOG.md` (Ende, Stufe 10); `versuche/README.md` und die Dateiliste von `versuche/` (keine Datei zu V_0, zum Überschuss e, zum Lemma oder zum Gleichheitsfall der Familie nach Stufe 8); `lean/prosa/s8_familie_bauplan.md` ganz; `erkundung/s10-01-lemma-ungleichung.md` ganz; `erkundung/s10-03-pruefbericht.md` ganz. Aus `lean/YangBounds/`: Köpfe und benutzte Beweisteile von `FamBasics.lean`, `FamBrent.lean`, `FamDefs.lean`, `FamDelta.lean`, `FamRestfall.lean`, `FamV0.lean`, `FamGM.lean`, `FamSatzG.lean`, `FamG4.lean`, `FamOperators.lean`, `FamLocal.lean`, `FamKern.lean`, `FamFrame.lean`, `FamEndsatz.lean`, `S8KppDimBound.lean`, `S8KppAnwendung.lean`, `K327Defs.lean` (Definitionen `Scaled`, `FiberProp`, `Yset`, `Om`, `jv`, `piv`, `kappa`, `Kpp`, `IsAModule`, `IsW`), `K327Restfall.lean`, `K327SatzG.lean`, `K327VectorW.lean` (Kopf von `vector_w`), `K327Decomp.lean` (`decomp_W_Theta_eq_zero`), `S4BedingterAusschluss.lean` (`mem_Jspace`, `aVec_mul_mem_Kprime`); `lean/Axioms.lean` (Zeilen zu F-01 bis F-23); `lean/MatMulRank/SolutionFamily.lean`, `FamilyCheck.lean` (Köpfe).
- Fremdmodell-Prosa: Gelesen habe ich mit `grep` einzelne Stellen aus `erkundung/astra-erweiterung/openrouter/antwort.md` (Abschnitt 1, Ende, und Abschnitt 2, Anfang), `antwort-2.md` (Stellen zu Glied 6c und zur Abbildung K′² → K^Y) und `erkundung/gemini-frage/openrouter/antwort-sol.md` (Stellen zu Schritt 3 und 4). Übernommen ist daraus nichts. Was hier steht, habe ich selbst hergeleitet und nachgerechnet. Die Stelle in `antwort.md`, die e = 0 über die Faserzählung und dann „s ≤ 3e“ anwendet, betrifft nach ihrem Wortlaut die Fälle „A“ und „B“ für ⟨3,2,m⟩ der Länge 8/39 aus einer anderen Restklasse, nicht die Familie m = 5k + 2. Ihr Satz „Für k = 1 ergibt sich keiner dieser Widersprüche“ gilt dort für dim Ŝ = 3k − 3, nicht hier (hier ist dim Ŝ = 3k − 2 ≥ 1).
- Nicht gelesen: Zweige und Dateien der Aufträge S10-05, S10-06, S10-07; `archiv/`; `pruefvermerke/`.
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt zwei Einzeleinträge (`hk-verfahren-a10`, `lean-upper-3x2x6`); benutzt habe ich daraus nichts.
- Keine Subagenten, kein Fremdmodell, kein Lean-Bau. Ein Programm: `erkundung/s10-04/gegenprobe_e0.py`, Ausgabe `erkundung/s10-04/gegenprobe_e0-ausgabe.txt` (unter 3 Sekunden).

**Kennzeichen:** **[L]** aus einer Lean-Datei auf `main` bei `ce0c348` abgelesen (nur gelesen, nicht gebaut); **[H]** in diesem Auftrag von Hand nachgerechnet; **[R]** mit dem Programm an Beispielen nachgerechnet.

---

## 0. Ergebnis in Kürze

- **Der kurze Weg trägt, nach meiner Nachrechnung, und er bricht an keiner Stelle.** Er schließt so: Der Restfall gibt dim V_0 = 3k − 2 ≥ 1. Satz G gibt |Y| = 18k + 8 = 2·dim K′, also e = 0. Das Lemma in der Fassung für e = 0 gibt V_0 = 0. Das ist ein Widerspruch.
- **e = 0 kommt nicht aus dem Restfall.** Der Restfall (F-09, F-10) sagt nichts über die Ränge der α_t. e = 0 kommt aus der Faserzählung von Satz G (F-16). Diese braucht dim K″ = 3m (★) und dass K″ ein 𝒜-Modul ist (F-15), und dafür (KS′) (F-12) und (FE). Die ganze Strecke bis K″ bleibt also, nur der lokale Teil fällt weg.
- **Glieder aus `lean/prosa/s8_familie_bauplan.md`:** gebraucht **20** (F-01 bis F-10, F-12 bis F-16, F-21 bis F-25), entfallen **4** (F-11, F-17, F-18, F-19), ersetzt **1** (F-20: gleicher Wortlaut, neuer Beweis). Von F-16 wird nur |Y| = 18k + 8 gebraucht.
- **Neu, in Lean fehlt:** **10** Aussagen (N-1 bis N-10, Abschnitt 3). Acht davon (N-1 bis N-8) sind das Lemma bei e = 0 für beliebige m, r, nur unter (SC). N-9 ist ein Einzeiler (e = 0 in der Familie), N-10 ist der neue Beweis von F-20. Das Lemma braucht in der Fassung für e = 0 weder die Zahl e noch Σ_t rk α_t, nur |Y| = 2·dim K′. Abschnitt 2.4 zeigt das.
- **Was der kurze Weg spart:** Wegfallen die zwei großen Glieder F-18 (Operatoren τ, ν) und F-19 (lokaler Widerspruch) und die kleinen Glieder F-11 und F-17. Dazu kommen acht kleine Schritte linearer Algebra. Die meisten davon sind Rechnungen mit `ring` über Sätzen, die schon vorliegen. Nur N-1 (Surjektivität von Ψ) braucht einen eigenen Gedanken.
- **Gegenprobe k = 1:** Mit den Lean-Werten des Wegs zu 3×2×7 (dim K′ = 13, |Y| = 26, dim Ŝ = 1) ergibt sich e = 0 und dim V_0 = 1. Der Vektor w aus `K327.vector_w` liegt in V_0 ⊆ V_1 und ist ≠ 0. Genau diesen Vektor verbietet das Lemma bei e = 0. Beide Wege stoßen also beim selben Gegenstand auf den Widerspruch (Abschnitt 5.1). Eine Rechnung an den drei gespeicherten Verfahren für ⟨3,2,5⟩, ⟨3,2,6⟩ und ⟨3,2,7⟩ (48 Zeilen) fand keinen Verstoß gegen einen der Schritte (Abschnitt 5.2).

---

## 1. Lage, Zahlen, Bezeichnungen

Wie `lean/prosa/s8_familie_bauplan.md` Abschnitt 1.1 und `erkundung/s10-01-lemma-ungleichung.md` Abschnitt 1.3. k ≥ 1, m = 5k + 2, r = 24k + 10, 5r = 24m + 2. Ein Verfahren `alg : BilinearAlgorithm K 3 2 m r` mit (SC) `Scaled alg`, (SN2) `YangN3Teil3.SN2 alg`, (FE) `FiberProp alg` [L, `K327Defs.lean`].

Zusätzlich zu den Zeichen dort:

| Zeichen | Bedeutung | Lean |
|---|---|---|
| D_N = f_0(N) | J ∩ a_1^{-1}J ∩ a_2^{-1}J | `S8.f0N alg` |
| V_0 | D_N ∩ a_1^{-1}D_N ∩ a_2^{-1}D_N | `Fam.V0 alg` |
| D_1 | J ∩ a_1^{-1}J = {h ∈ J : a_1·h ∈ J} | fehlt (nicht nötig, siehe N-3) |
| V_1 | {v ∈ J : a_1·v ∈ J, a_1²·v ∈ J} ⊇ V_0 | fehlt (nicht nötig) |
| π, κ | π(Σ y_k q_k) = Σ y_k p_k, κ = π − b_0·(·) | `K327.piv alg y`, `K327.kappa alg y`, `K327.jv alg y` (in Koordinaten y) |
| Ψ | Ψ : K′ × K′ → K^Y, (u, s) ↦ (b_0·u − s)\|_Y | fehlt (N-1) |
| u(h), s(h) | für h = jv y, a_1·h = jv y′: u = π(a_1h) − a_1·π(h) + c_1·h, s = b_0·π(a_1h) − b_1·π(h) | fehlt (N-3) |
| e | Σ_t rk α_t − 6m = 2·dim K′ − \|Y\| (G6 in S10-01) | fehlt; **im kurzen Weg nicht gebraucht**, nur \|Y\| = 2·dim K′ |

---

## 2. Der kurze Weg als Bauplan

Die Glieder W-0 bis W-11 bilden den Weg. Zu jedem stehen der Wortlaut, woraus er folgt, und das Lean-Gegenstück (Datei unter `lean/`, Deklarationsname) oder „fehlt“. „F-xx“ verweist auf die Nummer in `lean/prosa/s8_familie_bauplan.md`, „N-x“ auf die neuen Aussagen in Abschnitt 3.

### 2.1 Rahmen und Grundlagen (unverändert aus Stufe 8)

**W-0 (Rahmen).** (a) Sei K unendlich und k ≥ 1. In jedem Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩ über K ist keine Form α_t null. (b) Sei K unendlich und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K, in dem keine Form α_t null ist. Dann gibt es ein Verfahren derselben Länge über K mit (SC), (SN2), (FE).
*Folgt aus:* Yangs Schranke und dem Satz über allgemeine Lage, wie in Stufe 8.
*Lean:* (a) `YangBounds/FamFrame.lean`, `YangBounds.Fam.no_zero_forms_fam` (F-21); (b) `YangBounds/FamFrame.lean`, `YangBounds.Fam.frame_gen` (F-08).

**W-1 (Grundlagen, beliebige m, r, (SC)).** (i) (SN1); f_i = a_i·ℬ; φ_0(y) = jv y; rk α_t ∈ {1, 2}, und rk α_t = 1 genau dann, wenn c_1(t) = c_2(t) = 0. (ii) J = span{q_k}, die q_k sind linear unabhängig, dim J = m, φ_0(N) = D_N, φ_0(Ŝ) = V_0, φ_0 erhält Dimensionen, und aus rk L = dim Q folgt K′ = J + a_1J + a_2J. (iii) Brent-Gruppen (A) bis (D), J ⊆ K′, κ(j) ∈ K′, b_i·π(j) ∈ K′, a_i·π(j) − b_i·j ∈ K′, (C′) c_i·j − a_i·κ(j) ∈ K′. (iv) K^r = K″ + b_0·K′; Θ = c_1j_1 + c_2j_2 auf J³_0; Θ injektiv auf J³_0; Θ(J³_0) ∩ K′ = 0; aus K′ = J + a_1J + a_2J folgt dim J³_0 + dim K′ = 3m; (a_ib_k − a_kb_i)·j ∈ K″. (v) die Rechnungen zu δ.
*Lean:* (i) `YangBounds/FamBasics.lean`, `YangBounds.Fam.scaled_basics_gen` (F-03); (ii) `YangBounds.Fam.spaces_gen` (F-04), ebenda; (iii) `YangBounds/FamBrent.lean`, `YangBounds.Fam.brent_groups_gen` (F-05); (iv) `YangBounds.Fam.decomp_gen` (F-06), ebenda; (v) `YangBounds/FamDelta.lean`, `YangBounds.Fam.delta_props` (F-07).

### 2.2 Restfall und die Strecke bis K″ (unverändert aus Stufe 8)

**W-2 (Restfall).** Für ein Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩ mit (SN1), (SN2): dim Q = 4k + 2, rk L = 4k + 2, rk H = 2k + 2, dim N = 3k, dim Ŝ + 2 = 3k. Mit (SC) zusätzlich: **dim K′ = 9k + 4**, K′ = J + a_1J + a_2J, dim D_N = 3k, **dim V_0 + 2 = 3k**, dim J³_0 = 6k + 2, dim Θ(J³_0) = 6k + 2.
*Folgt aus:* Yangs Ungleichungen (`finrank_Kbar`, `rank_L_le_q`, `ineq_G`, `lemma_H`, `lemma_I`), W-1.
*Lean:* `YangBounds/FamRestfall.lean`, `YangBounds.Fam.restfall_fam` (F-09) und `YangBounds.Fam.spaces_fam` (F-10).

**W-3 (Dimensionsschranke (★)).** (a) Für a_1, a_2 ∈ K^r und Unterräume J ⊆ K′ mit a_iJ ⊆ K′: dim(K′ + a_1K′ + a_2K′) + 3·dim J ≤ 3·dim K′ + dim(J ∩ a_1^{-1}J ∩ a_2^{-1}J). (b) Für jedes Verfahren mit (SC): dim K″ + 3m ≤ 3·dim K′ + dim D_N. (c) In der Familie mit (SC), (SN2): **dim K″ = 15k + 6 = 3m**.
*Folgt aus:* (a) Rangsatz für σ ∘ δ = 0; (b) aus (a) und W-1; (c) aus (b), W-2 und K^r = K″ + b_0K′.
*Lean:* (a) `YangBounds/S8KppDimBound.lean`, `YangBounds.S8.kpp_dim_bound` (F-01); (b) `YangBounds/S8KppAnwendung.lean`, `YangBounds.S8.kpp_dim_bound_alg` (F-02); (c) `YangBounds/FamGM.lean`, `YangBounds.Fam.kpp_fam` (F-14).

**W-4 ((KS′)).** In der Familie mit (SC), (SN2): J³_0 = δ(D_N³).
*Folgt aus:* W-1 (v), W-2 (dim J³_0 = 6k + 2, dim V_0 = 3k − 2, dim D_N = 3k), Kern von δ auf D_N³ bettet in V_0 ein.
*Lean:* `YangBounds/FamV0.lean`, `YangBounds.Fam.KS'_fam` (F-12). Der Beweis benutzt die Hilfssätze `famV0_finrank_cube_ge` und `famV0_finrank_ker_le` derselben Datei, **nicht** `V0_fam` (F-11) [L, `FamV0.lean` Zeilen 179 bis 197].

**W-5 ((GM)).** In der Familie mit (SC), (SN2): Θ(J³_0) ⊆ K″; dim K″ = 15k + 6; **K″ ist ein 𝒜-Modul**; K″ = K′ ⊕ Θ(J³_0); K^r = K″ + b_0·K′.
*Folgt aus:* W-4, W-1 (iv), (v), W-3 (c).
*Lean:* `YangBounds/FamGM.lean`, `YangBounds.Fam.theta_le_fam` (F-13) und `YangBounds.Fam.satzG_GM_fam` (F-15). `FamGM.lean` importiert `FamV0.lean`, benutzt daraus aber nur `KS'_fam` [L, Zeile 99; `grep` nach `V0_fam` in `FamGM.lean`, `FamSatzG.lean`, `FamRestfall.lean`, `FamBasics.lean`, `FamBrent.lean`, `FamDelta.lean`, `FamFrame.lean`, `S8*.lean` ohne Treffer].

**W-6 (Satz G, Zählteil).** In der Familie mit (SC), (SN2), (FE): **|Y| = 18k + 8**, |Ω| = 6k + 2 (dazu (G0), (G1), (G3), die der kurze Weg nicht braucht).
*Folgt aus:* W-5, W-1 (i), (iv), W-2, Faserzerlegung eines 𝒜-Moduls, (FE).
*Lean:* `YangBounds/FamSatzG.lean`, `YangBounds.Fam.satzG_G0_G3_fam` (F-16), Teil `(Yset alg).card = 18 * k + 8`.

### 2.3 Neu: e = 0 und das Lemma

**W-7 (e = 0 in der Familie).** In der Familie mit (SC), (SN2), (FE): **|Y| = 2·dim K′**. Gleichwertig (mit G6 aus S10-01): e = Σ_t rk α_t − 6m = 0.
*Folgt aus:* W-2 (dim K′ = 9k + 4) und W-6 (|Y| = 18k + 8): 18k + 8 = 2·(9k + 4).
*Lean:* **fehlt** (N-9, ein Einzeiler mit `omega`). Die Fassung mit e braucht zusätzlich G6 (Σ_t rk α_t = 2r − |Y|); das **fehlt** ebenfalls, wird aber nicht gebraucht.

*Woher e = 0 kommt.* Nicht aus dem Restfall: W-2 legt nur Dimensionen von Q, L, H, N, Ŝ, K′, D_N, V_0 fest und sagt nichts über die Ränge der α_t. Die eine Richtung |Y| ≤ 2·dim K′ (e ≥ 0) gilt für jedes Verfahren mit (SC), weil Ψ surjektiv ist (N-1). Die andere Richtung ist die Faserzählung in Satz G. Jede Faser T_ξ hat |T_ξ| ≤ 2·dim(χ_ξK″), auf Ω-Fasern sogar |T_ξ| = dim(χ_ξK″). Daraus folgt r − dim K″ ≤ |Y|/2, also |Y| ≥ 2(24k + 10 − 15k − 6) = 18k + 8. Diese Zählung braucht, dass K″ ein 𝒜-Modul ist (W-5), dim K″ = 3m (W-3) und (FE). Ohne die Strecke bis K″ gibt es e = 0 nicht.

**W-8 (Lemma bei e = 0; beliebige m, r; nur (SC)).** Sei K ein Körper und `alg : BilinearAlgorithm K 3 2 m r` mit (SC). Ist |Y| = 2·dim K′, dann ist V_0 = 0. Stärker: V_1 = 0.
*Folgt aus:* N-1 bis N-8 (Abschnitt 3). Das ist Lemma (A) aus `erkundung/s10-01-lemma-ungleichung.md` (dim V_0 ≤ 2e) im Fall e = 0, mit einem Beweis, der e nicht braucht (Abschnitt 2.4).
*Lean:* **fehlt** (N-8). Zutaten liegen vor: `Fam.brent_groups_gen` Teile 1, 5, 6, 7, 8, 10; `Fam.scaled_basics_gen` Teil 5; `K327.satzG_mem_Yset`; `K327.decomp_W_Theta_eq_zero`; `S4BedingterAusschluss.mem_Jspace`; `Fam.famV0_V0_le_f0N`, `Fam.famV0_f0N_le_J`, `Fam.famV0_subP1_le`.

### 2.4 Das Lemma bei e = 0 Schritt für Schritt [H]

Abkürzungen: a := a_1, b := b_0, c := c_1, also b_1 = a·b + c. Für h ∈ D_1 seien y, y′ ∈ K^m mit h = jv y und a·h = jv y′. Es gibt sie, weil h, a·h ∈ J sind (`mem_Jspace`). Eindeutig sind sie wegen der linearen Unabhängigkeit der q_k, das wird aber nicht gebraucht.

1. **(N-1) Ψ ist surjektiv.** Sei g ∈ K^Y, und sei x ∈ K^r gleich g auf Y und sonst 0. Nach (D) ist x = κ_0 + Σ_{i,k} λ_{ik}·b_i·q_k mit κ_0 ∈ K′. Auf Y ist c_1 = c_2 = 0 (W-1 (i)), also b_i = a_i·b dort, auch für i = 0 wegen a_0 = 1. Setze u := Σ λ_{ik}·a_i·q_k ∈ K′ (Brent (A)) und s := −κ_0 ∈ K′. Dann ist (b·u − s)|_Y = (Σ λ_{ik} b·a_i·q_k + κ_0)|_Y = x|_Y = g. Nur (SC).
2. **(N-2) Ist |Y| = 2·dim K′, dann ist Ψ injektiv.** Quelle und Ziel haben dieselbe Dimension 2·dim K′ = |Y|, und eine surjektive lineare Abbildung zwischen gleich großen endlichdimensionalen Räumen ist injektiv.
3. **(N-3) u(h), s(h) ∈ K′.** π(a·h) = κ(y′) + b·a·h und a·π(h) = a·κ(y) + a·b·h, also u(h) = κ(y′) + (c·h − a·κ(y)). Der erste Summand liegt in K′ (κ ∈ K′), der zweite nach (C′). s(h) = b_0·π(y′) − b_1·π(y) ∈ K′, weil b_i·π(·) ∈ K′ ist.
4. **(N-4) b·u(h) − s(h) = c·(π(h) + b·h)**, also verschwindet es auf Y. Rechnung: b·π(ah) − a·b·π(h) + b·c·h − b·π(ah) + b_1·π(h) = (b_1 − a·b)·π(h) + b·c·h = c·π(h) + c·b·h. Auf Y ist c = 0.
5. **(N-5) Ist |Y| = 2·dim K′, dann ist u(h) = s(h) = 0 für jedes h ∈ D_1.** (u(h), s(h)) liegt nach N-3 in K′ × K′ und nach N-4 im Kern von Ψ, und der ist nach N-2 null. Mit N-4 folgt dann auch c·(π(h) + b·h) = b·u(h) − s(h) = 0.
6. **(N-6) Ist |Y| = 2·dim K′ und v ∈ V_1, dann ist c²·v = 0.** v und a·v liegen in D_1. N-5 für h = v gibt π(a·v) = a·π(v) − c·v und c·(π(v) + b·v) = 0. N-5 für h = a·v gibt c·(π(a·v) + b·a·v) = 0. Einsetzen: 0 = c·(a·π(v) − c·v + a·b·v) = a·c·(π(v) + b·v) − c²·v = −c²·v.
7. **(N-7) Ist h ∈ D_1 und c·h = 0, dann ist h = 0.** (a·h, −h, 0) ∈ J³ und b_0·(a·h) + b_1·(−h) + b_2·0 = (a·b − b_1)·h = −c·h = 0, also W(Σ_i b_i·j_i) = 0. Nach G3 (v) (`K327.decomp_W_Theta_eq_zero`) ist (a·h, −h, 0) = 0, also h = 0. Nur (SC).
8. **(N-8) V_0 = 0.** V_0 ⊆ V_1: für v ∈ V_0 ist v ∈ D_N ⊆ J, a·v ∈ D_N ⊆ J und a²·v = a·(a·v) ∈ a·D_N ⊆ J. Nach N-6 ist c²·v = 0. Punktweise heißt das c(t)²·v(t) = 0, im Körper also c(t)·v(t) = 0, also c·v = 0. Nach N-7 (v ∈ D_1) ist v = 0.

Gegenüber Lemma (A) in S10-01 entfallen G6 (Σ rk α_t), A2 (dim D = e) und A7 (dim(Λ(D) + G(D)) ≤ 2e). A1 (N-1), A3 bis A5 (N-3, N-4), A8 (N-7) und A9 (N-8) bleiben. A6 wird durch N-6 ersetzt. N-6 ist dieselbe Gleichung, nur gelesen mit F(v) = F(a·v) = 0. (SN2) und (FE) kommen in N-1 bis N-8 nicht vor.

### 2.5 Schluss

**W-9 (Kern, neuer Beweis von F-20).** Über keinem Körper gibt es für k ≥ 1 ein Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩ mit (SC), (SN2), (FE).
*Folgt aus:* W-7 und W-8 geben V_0 = 0, also dim V_0 = 0. W-2 gibt dim V_0 + 2 = 3k ≥ 3. Das ist ein Widerspruch.
*Lean:* Der Wortlaut ist `YangBounds/FamKern.lean`, `YangBounds.Fam.kern_fam` (F-20). Der neue Beweis **fehlt** (N-10). Der vorhandene Beweis geht über `G4'_fam` und `local_fam`.

**W-10 (Endsatz).** (a) Über unendlichem K gibt es für k ≥ 1 kein Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩. (b) Für jeden Körper K und k ≥ 1 gilt 24k + 11 ≤ R_K(⟨3,2,5k+2⟩). (c) Für k = 1 folgt 35 ≤ R_K(⟨3,2,7⟩).
*Folgt aus:* W-0, W-9; `le_tensorRank_of_infinite`, `yang_n3_infinite`.
*Lean:* `YangBounds/FamEndsatz.lean`, `YangBounds.Fam.no_algorithm_family` (F-22) und `YangBounds.Fam.lower_bound_family` (F-23); `MatMulRank/SolutionFamily.lean`, `MatMulRank.lower_bound_family` (F-24); `MatMulRank/FamilyCheck.lean`, `MatMulRank.lower_bound_family_check_k_one` (F-25). Unverändert, wenn F-20 seinen Wortlaut behält.

### 2.6 Abhängigkeiten in einem Blick

```
W-0 (F-08, F-21) ─────────────────────────────────────────────┐
W-1 (F-03..F-07) → W-2 (F-09, F-10) → W-3 (F-01, F-02, F-14)   │
                                    → W-4 (F-12) → W-5 (F-13, F-15) → W-6 (F-16, nur |Y|)
W-2, W-6 → W-7 (N-9)                                           │
W-1 → W-8 (N-1..N-8, allgemein in m, r, nur (SC))              │
W-2, W-7, W-8 → W-9 (N-10 = neuer Beweis von F-20) → W-10 (F-22..F-25)
```

---

## 3. Die Glieder F-01 bis F-25 im kurzen Weg

| Nr. | Lean-Name | im kurzen Weg | wofür / wodurch |
|---|---|---|---|
| F-01 | `S8.kpp_dim_bound` | gebraucht | W-3 (a), für F-02 |
| F-02 | `S8.kpp_dim_bound_alg` | gebraucht | W-3 (b), für F-14 |
| F-03 | `Fam.scaled_basics_gen` | gebraucht | Ränge 1 oder 2, c = 0 auf Y (F-16, N-1, N-4), (SN1) |
| F-04 | `Fam.spaces_gen` | gebraucht | φ_0(Ŝ) = V_0 und Dimensionen (F-10), K′ = J + a_1J + a_2J |
| F-05 | `Fam.brent_groups_gen` | gebraucht | (D), (A), J ⊆ K′ (N-1); κ, b_iπ, (C′) (N-3) |
| F-06 | `Fam.decomp_gen` | gebraucht | K^r = K″ + b_0K′, Θ auf J³_0 (F-10, F-14, F-15, F-16) |
| F-07 | `Fam.delta_props` | gebraucht | F-12, F-13, F-15 |
| F-08 | `Fam.frame_gen` | gebraucht | W-0 (b) |
| F-09 | `Fam.restfall_fam` | gebraucht | W-2 |
| F-10 | `Fam.spaces_fam` | gebraucht | dim K′ = 9k + 4 (W-7), dim V_0 + 2 = 3k (W-9) |
| F-11 | `Fam.V0_fam` | **entfällt** | f_0(N) = V_0·P_1 und v·P_2 ⊆ J brauchten nur F-17 und F-19 |
| F-12 | `Fam.KS'_fam` | gebraucht | F-13, F-15 |
| F-13 | `Fam.theta_le_fam` | gebraucht | F-15 |
| F-14 | `Fam.kpp_fam` | gebraucht | dim K″ = 3m (F-15, F-16) |
| F-15 | `Fam.satzG_GM_fam` | gebraucht | K″ ist 𝒜-Modul, für die Faserzählung in F-16 |
| F-16 | `Fam.satzG_G0_G3_fam` | gebraucht (nur \|Y\| = 18k + 8) | W-6, W-7 |
| F-17 | `Fam.G4'_fam` | **entfällt** | v(z) ≠ 0 für ein v ∈ V_0 wird nicht gebraucht |
| F-18 | `Fam.operators_fam` | **entfällt** | τ, ν nur für F-19 |
| F-19 | `Fam.local_fam` | **entfällt** | v(z) = 0 auf Ω wird nicht gebraucht |
| F-20 | `Fam.kern_fam` | **ersetzt** | Wortlaut bleibt, Beweis durch N-10 aus F-10, N-8, N-9 (statt F-16, F-17, F-19) |
| F-21 | `Fam.no_zero_forms_fam` | gebraucht | W-0 (a) |
| F-22 | `Fam.no_algorithm_family` | gebraucht | W-10 (a), unverändert |
| F-23 | `Fam.lower_bound_family` | gebraucht | W-10 (b), unverändert |
| F-24 | `MatMulRank.lower_bound_family` | gebraucht | W-10 (b) in den Definitionen der Aussagen-Datei, unverändert |
| F-25 | `MatMulRank.lower_bound_family_check_k_one` | gebraucht | W-10 (c), unverändert |

Zählung: gebraucht 20, entfallen 4, ersetzt 1. Summe 25.

Die Datei `FamV0.lean` bleibt trotzdem nötig. Sie enthält F-12 und die Hilfssätze für F-12 und N-8. Weg fällt nur der Satz `V0_fam`. Die Dateien `FamG4.lean`, `FamOperators.lean` und `FamLocal.lean` fallen ganz weg. `FamKern.lean` bekommt einen neuen Beweis (Abschnitt 4).

---

## 4. Was neu zu beweisen wäre

### 4.1 Liste in der Reihenfolge, in der ich sie angehen würde

Die Reihenfolge folgt dem Risiko: zuerst der eine Schritt mit eigenem Gedanken, dann die Rechnungen, zuletzt die Zusammensetzungen. N-1 bis N-8 gelten für beliebige m, r und brauchen nur (SC). Man kann sie deshalb ohne die Familie in eine eigene Datei legen, etwa `YangBounds/LemmaV0.lean` im Namensraum `YangBounds.Fam`.

| Nr. | Aussage (Lean-nah) | hängt ab von | Größe (Einschätzung) |
|---|---|---|---|
| N-1 | `psi_surjective`: Ψ ist surjektiv (Wortlaut in 4.2) | F-03, F-05, `satzG_mem_Yset` | mittel |
| N-2 | `psi_injective_of_card (hY : (Yset alg).card = 2 * finrank K (Kprime alg)) : Function.Injective (psi alg)` | N-1, `LinearMap.injective_iff_surjective_of_finrank_eq_finrank`, `Module.finrank_prod`, `Module.finrank_fintype_fun_eq_card` | klein |
| N-3 | `uv_mem_Kprime (hs) (y y' : Fin m → K) (hy : jv alg y' = aVec alg 1 * jv alg y) : piv alg y' - aVec alg 1 * piv alg y + cVec alg 1 * jv alg y ∈ Kprime alg ∧ bVec alg 0 * piv alg y' - bVec alg 1 * piv alg y ∈ Kprime alg` | F-05 Teile 7, 8, 10 | klein |
| N-4 | `psi_rel (hs) (y y') (hy) : bVec alg 0 * u - s = cVec alg 1 * (piv alg y + bVec alg 0 * jv alg y)` mit u, s aus N-3; Folgerung `∀ t ∈ Yset alg, (bVec alg 0 * u - s) t = 0` | `cVec`-Definition, F-03 Teil 5, `ring` | klein |
| N-5 | `uv_eq_zero (hs) (hY) (y y') (hy) : u = 0 ∧ s = 0` | N-2, N-3, N-4 | klein |
| N-6 | `c1_sq_mul_eq_zero (hs) (hY) (y y' y'' : Fin m → K) (hy : jv alg y' = aVec alg 1 * jv alg y) (hy' : jv alg y'' = aVec alg 1 * jv alg y') : cVec alg 1 * cVec alg 1 * jv alg y = 0` | N-4, N-5, `ring` | klein |
| N-7 | `c1_mul_injOn (hs) (y y') (hy) (hc : cVec alg 1 * jv alg y = 0) : jv alg y = 0` | `K327.decomp_W_Theta_eq_zero`, `aVec_mul_mem_Kprime` | klein |
| N-8 | `V0_eq_bot_of_card (hs) (hY) : V0 alg = ⊥` | N-6, N-7, `mem_Jspace`, `famV0_V0_le_f0N`, `famV0_f0N_le_J`, Definition `f0N` | klein |
| N-9 | `e_zero_fam (k) (hk) (alg) (hs) (h2) (hf) : (Yset alg).card = 2 * finrank K (Kprime alg)` | F-10, F-16, `omega` | klein |
| N-10 | neuer Beweis von `kern_fam` (F-20): `V0_eq_bot_of_card alg hs (e_zero_fam …)` gegen `(spaces_fam …).2.2.2.1` und `hk`, `finrank_bot`, `omega` | F-10, N-8, N-9 | klein |

Danach importiert `FamKern.lean` `LemmaV0` statt `FamG4` und `FamLocal`. F-22 bis F-25 ändern sich nicht. Wer den Bestand nicht anfassen will, legt `kern_fam'` und `no_algorithm_family'` in neue Dateien. Eine Änderung unter `lean/` ist in Stufe 10 ohnehin ausgeschlossen. Hier steht nur der Plan.

Ein Hinweis zu den Koordinaten: Lean erklärt π und κ auf Koordinaten y ∈ K^m (`piv`, `kappa`, `jv`; Abweichung 4 in S10-01). N-3 bis N-7 nehmen deshalb y und y′ mit `jv alg y' = aVec alg 1 * jv alg y` als Voraussetzung. Erst N-8 holt sie mit `mem_Jspace` aus v ∈ J und a·v ∈ J. Eine Eindeutigkeit der Koordinaten braucht man nicht.

### 4.2 Das erste neue Glied genau

```lean
/-- `Ψ : K′ × K′ → K^Y, (u, s) ↦ (b_0·u − s)|_Y`. -/
def psi {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) :
    (Kprime alg × Kprime alg) →ₗ[K] (↥(Yset alg) → K) where
  toFun x := fun t => bVec alg 0 t * (x.1 : Fin r → K) t - (x.2 : Fin r → K) t
  map_add' := by intro x y; funext t; simp; ring
  map_smul' := by intro c x; funext t; simp; ring

/-- **N-1** (A1 of `erkundung/s10-01-lemma-ungleichung.md`). For a scaled algorithm, `Ψ` is
surjective. -/
theorem psi_surjective {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    Function.Surjective (psi alg)
```

Beweisgang (wie 2.4, Schritt 1): Zu g sei x := fun t => if h : t ∈ Yset alg then g ⟨t, h⟩ else 0. Aus `(brent_groups_gen alg hs).2.2.2.2.1` (Teil 5, `Kprime alg ⊔ span {b_i·q_k} = ⊤`) folgt x = κ_0 + z mit κ_0 ∈ K′ und z = Σ λ_{ik}•(b_i·q_k) (`Submodule.mem_sup`, `Submodule.mem_span_range_iff_exists_fun`). Setze u := Σ λ_{ik}•(a_i·q_k). u liegt in K′ nach Teil 1. Setze s := −κ_0. Für t ∈ Y ist c_1 t = c_2 t = 0 (`scaled_basics_gen` Teil 5 mit `satzG_mem_Yset`), also bVec alg i t = aVec alg i t * bVec alg 0 t (`cVec`-Definition, für i = 0 mit `aVec alg 0 = 1`). Daraus folgt b_0 t·u t − s t = z t + κ_0 t = x t = g ⟨t, _⟩.

Eine Gegenprobe, die N-1 widerlegen könnte: ein Verfahren mit (SC), bei dem der Kern von Ψ eine andere Dimension als 2·dim K′ − |Y| hat. In den 48 Zeilen der Rechnung (5.2) ist dim ker Ψ = 2·dim K′ − |Y| = e in jeder Zeile, gleichwertig mit „Ψ surjektiv“.

---

## 5. Trägt der kurze Weg?

### 5.1 Antwort

**Ja, nach meiner Nachrechnung.** Jeder Schritt W-0 bis W-10 und N-1 bis N-10 folgt aus dem, was er nennt. Ich habe keine Stelle gefunden, an der er bricht. Ich habe auch kein Glied gefunden, das entfallen sollte und doch gebraucht wird. Drei Einschränkungen gehören dazu:

1. **Die Ersparnis ist kleiner, als „e = 0 und das Lemma“ klingt.** e = 0 ist kein Geschenk des Restfalls. Es braucht die ganze Strecke bis K″ und den Zählteil von Satz G: (★), (KS′), (GM) samt 𝒜-Modul, dazu (FE). Von den elf Gliedern der Einschätzung aus Stufe 7 fallen nur (G4′), die Operatoren und (G21′) weg, dazu das Teilstück f_0(N) = V_0·P_1, v·P_2 ⊆ J aus Glied 4.
2. **Ersatz für (B).** Statt e = 0 aus F-16 zu nehmen, kann man Ungleichung (B) aus S10-01 benutzen: e ≤ 2δ + 2η. Dabei ist δ = dim K″ − 3m = 0 nach F-14 und η = dim 𝒜K′ − dim K″ = 0, weil K″ nach F-15 ein 𝒜-Modul ist. Das braucht dieselben Glieder bis F-15, ersetzt F-16 durch (B) und braucht G6. In Lean fehlen (B) und G6 ganz (S10-01, Tabelle 3.3). F-16 liegt vor. Für einen Bau auf dem Bestand ist der Weg über F-16 deshalb der kürzere. (B) gilt allgemein in m und r, F-16 nur in der Familie.
3. **Was der kurze Weg nicht leistet.** Er braucht dim V_0 > 2e, also bei e = 0 nur V_0 ≠ 0. Für die Familie liefert der Restfall das (dim V_0 = 3k − 2 ≥ 1). Für andere Restklassen oder Längen sagt dieser Bericht nichts.

### 5.2 Gegenproben

**k = 1 gegen den vorhandenen Lean-Weg zu 3×2×7** [L, H]. Für ein Verfahren der Länge 34 mit (SC), (SN2), (FE) gibt der vorhandene Weg diese Werte: `K327.spaces` gibt dim K′ = 13, `K327.restfall` gibt `finrank K (YangN3Teil3.Ssub alg) = 1`, und `K327.satzG_G0_G3` gibt `(Yset alg).card = 26` (mit einem w aus `IsW`, das `K327.vector_w` liefert). Im kurzen Weg bei k = 1 ergibt sich dasselbe: F-10 gibt 9·1 + 4 = 13 und dim V_0 = 1, F-16 gibt 18·1 + 8 = 26 = 2·13, also e = 0. Der vorhandene Weg arbeitet mit einem w ≠ 0 mit `IsW alg w`, also w = φ_0(v) für ein v ∈ Ŝ, v ≠ 0. Damit ist w ∈ V_0. Nach `vector_w` gilt außerdem w ∈ J und w·P_2 ⊆ J, also w ∈ V_1. Das Lemma bei e = 0 (N-8) sagt V_0 = V_1 = 0. Der kurze Weg widerspricht also genau dem Vektor, den der vorhandene Weg bis zum lokalen Widerspruch (`K327.local_contradiction`) trägt. Die Zahlen stimmen überein. Weil es nach dem Lean-Satz zu B-035 kein solches Verfahren gibt, kann diese Gegenprobe nur Zahlen und Wortlaute vergleichen. Sie kann nicht zeigen, dass ein Schritt an einem echten Verfahren gilt.

**Rechnung an den gespeicherten Verfahren** [R]. Das Programm `erkundung/s10-04/gegenprobe_e0.py` rechnet exakt über ℚ, nur mit der Standardbibliothek. Aufruf: `python3 -I erkundung/s10-04/gegenprobe_e0.py . 4 20261130`. Es nimmt `verfahren/3x2x5-r25-hk71.json`, `3x2x6-r30-hk71.json` und `3x2x7-r35-hk71.json`, formt jedes mit zufälligen S ∈ GL_3(ℚ), T ∈ GL_2(ℚ) um und skaliert auf (SC). Die Brent-Gleichungen rechnet es vor und nach der Umformung nach. Es gibt vier Varianten mit je vier Umformungen, zusammen 48 Zeilen: gespeichert, einmal aufgespalten, dreimal aufgespalten, und „pad“ (ein sich aufhebendes Paar angehängt). Je Zeile berechnet es dim K′, |Y|, e, dim ker Ψ, dim D_1, dim D_N, dim V_0 und dim V_1. Für jede Basis von D_1 prüft es N-3 (u, s ∈ K′), N-4 (b·u − s = c·(π(h) + b·h), null auf Y) und N-5 (u = s = 0). Außerdem prüft es N-7 (c injektiv auf D_1) und die Gleichung von A6 auf einer Basis von V_1.

| Variante | Zeilen | e | dim D_1 | dim ker Ψ = 2·dim K′ − \|Y\| | V_0 = V_1 = 0 | N-3, N-4, N-7, A6 | u = s = 0 auf D_1 |
|---|---|---|---|---|---|---|---|
| gespeichert (r = 5m) | 12 | 0 | 1 (m = 5, 7), 0 oder 2 (m = 6) | ja, 0 | ja | erfüllt | **erfüllt, nicht leer** (D_1 ≠ 0 in 9 Zeilen) |
| aufgespalten, 1 oder 3 Mal | 24 | 2 bis 9 | 0 | ja | ja | erfüllt | leer (D_1 = 0) |
| pad | 12 | 2 oder 4 | 0, einmal 1 | ja | ja | erfüllt | in der Zeile mit D_1 = 1 und e = 4 **verletzt** |

Die letzte Spalte hat Biss: Bei e = 0 sind u(h) und s(h) für h ≠ 0 in D_1 null, wie N-5 sagt. In der Zeile `3x2x6-r30-hk71/pad/3` mit e = 4 sind sie es nicht. Die Folgerung hängt also wirklich an e = 0. Die Grenze der Rechnung: Kein gespeichertes Verfahren hat V_0 ≠ 0. Bei allen ist r = 5m und nicht der Gleichheitsfall der Familie. Ein Verfahren der Länge 24k + 10 gibt es nicht zum Rechnen.

---

## 6. Was ich nicht nachsehen konnte

- Den Lean-Bau: nicht ausgeführt, nicht verlangt. Die Lean-Namen in 4.1 und 4.2 sind Vorschläge. Ob `simp; ring` in `psi` reicht und ob die Mathlib-Namen in N-2 in der Fassung auf `main` genau so heißen, habe ich nicht nachgesehen.
- Ob `gm_mem_f0N` in `FamGM.lean` mittelbar über einen Hilfssatz an `V0_fam` hängt: Eine Textsuche nach `V0_fam` in den gebrauchten Dateien findet nichts (2.2, W-5). Den Beweis von `gm_mem_f0N` habe ich nicht Zeile für Zeile gelesen.
- Die Dateien der Aufträge S10-05 bis S10-07 (nach Auftrag gesperrt).

## 7. Verbrauch

Ein Thread, keine Subagenten, kein Fremdmodell, kein Lean-Bau. Ein Rechenblock von unter 3 Sekunden (`gegenprobe_e0.py`), dazu ein kurzer Probelauf. Beginn und Ende stehen in den Git-Zeitstempeln des Zweigs `claude/project-thread-9l0qb7`.
