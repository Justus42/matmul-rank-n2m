# Bauplan: untere Schranke 24k + 11 für ⟨3,2,5k+2⟩ in Lean (S8-02)

> **Hinweis vorab.** Diese Datei setzt keinen Status und enthält kein Prüfurteil. Grundlage ist die Einschätzung `erkundung/s7-einschaetzung.md` aus Stufe 7; alles dort ist ungeprüft und ohne Status. Dieser Bauplan übernimmt nichts davon blind: Jedes Glied ist unten mit Wortlaut und Beweisgang so ausgeschrieben, dass es ohne die Berichte der Stufe 7 bewiesen werden kann, und jeder Schritt ist in diesem Auftrag von Hand nachgerechnet. Das ist keine Prüfung nach Abschnitt 5. In diesem Auftrag entsteht kein Lean und kein Beweis; keine Lean-Datei wird geändert. Den Status setzt nur der Orchestrator.

- Auftrag: S8-02, Stufe 8, Runde 1, Punkt 4 des Tors. Rolle: Formalisierer (Bauplan).
- Grundlage: `PROTOKOLL.md` Version 0.10 (Abschnitt 3, Stufe 8 und zum Vergleich Stufe 6), `STATUS.md`, `LOG.md`, Lean-Bestand auf `stufe8` bei `678d592`.
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitte 3 (Stufen 6, 7, 8) und 11; `STATUS.md`; `LOG.md` (Stufe 8 bis zur Literaturwache); `versuche/README.md` und die Dateiliste von `versuche/` (keine Datei zu Stufe 7 oder 8; die eine Datei zum Gleichheitsfall, `versuche/s4-blind-r4.md`, behandelt diesen Weg nach S7-02 und S7-08 nicht, ich habe sie nicht neu gelesen); `erkundung/s7-einschaetzung.md` ganz; `erkundung/s7-02-restfall-m12.md` ganz; `erkundung/s7-08-kern-nach-k2.md` ganz; `erkundung/s7-06-zaehlung-k2.md` Abschnitte 0 bis 3; `lean/prosa/s6_327_bauplan.md` ganz (Muster). Aus `lean/YangBounds/`: alle Satzköpfe von `K327*.lean`, `K327Defs.lean` ganz, die Beweise von `restfall`, `decomposition`, `condition_D'` (Schluss), `spaces_range_L`, `satzG_G0_G3` (Zählteil), `operators` (Kopf und Gebrauch), `local_contradiction` (Gerüst des Beweises), `kern`, `no_zero_forms`, `frame`, `K327Endsatz.lean`; die Sätze `lemma_B`, `ineq_G`, `lemma_H`, `lemma_I`, `finrank_Kbar`, `rank_L_le_q`, `G3_finrank_ker_W`, `finrank_J`, `Ssub`, `SN1`, `SN2` in `YangN3Teil3.lean`; `yang_n3_infinite` (`YangN3.lean`), `le_tensorRank_of_infinite` (`YangN3Teil1.lean`); Satzköpfe in `S4BedingterAusschluss.lean`; `MatMulRank/Challenge327.lean`, `MatMulRank/Solution327.lean`, `lean/comparator327.json`, `lean/lakefile.toml`. `erkundung/s7-01-uebertragbarkeit.md` nicht eigens gelesen: Die Übertragbarkeit der Lean-Sätze habe ich unmittelbar an den Lean-Dateien abgelesen (Abschnitt 2).
- Nicht gelesen: Zweige, Pull Requests und Dateien der Aufträge S8-01, S8-03, S8-04 (Auftrag). `archiv/`. `pruefvermerke/`.
- Beginn und Ende stehen in den Git-Zeitstempeln des Zweigs `claude/project-thread-hxr7dh` (Basis `stufe8` bei `678d592`).
- Keine Subagenten, kein Fremdmodell, keine Rechnung mit einem Programm, kein Lean-Bau. Eingeblendet waren der Index des Projektgedächtnisses und ungefragt vier Einzeleinträge (`hk-verfahren-a10`, `lean-upper-3x2x6`, `git-regeln`, `verfahren-datenformat`); benutzt habe ich daraus nichts.

**Kennzeichen:** **[L]** aus einer Lean-Datei auf `stufe8` abgelesen; **[H]** in diesem Auftrag von Hand nachgerechnet (ungeprüft); **[E]** Abwägung dieses Auftrags.

---

## 0. Übersicht

**Der Weg in drei Sätzen.** Jedes Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩ über einem Körper F gibt über einem unendlichen Erweiterungskörper ein Verfahren derselben Länge mit (SC), (SN2) und (FE) (Rahmen, Glied 1). Ein solches Verfahren gibt es über keinem Körper (Kern): Der Restfall und die Dimensionsschranke (★) legen dim K″ = 3m fest, daraus folgt Satz G mit |Ω| = 6k + 2 > 0, und für ein z ∈ Ω gibt es nach (G4′) ein v ∈ V_0 mit v(z) ≠ 0, während nach (G21′) jedes v ∈ V_0 bei z verschwindet. Mit Yangs Schranke 24m + 2 ≤ 5r (`yang_n3_infinite`) folgt 24k + 11 ≤ R_F(⟨3,2,5k+2⟩).

**Ergebnis des Bauplans in Zahlen.**

- Glieder des Wegs: die elf aus Abschnitt 5 der Einschätzung (Abschnitt 1.4), dazu ein Glied 0 „Grundlagen“ (Übertragungen von G-02, G-03, G-04, G-06, G-07, G-08 auf allgemeines m, r), das die Einschätzung stillschweigend voraussetzt, und der Endsatz mit Gegenprobe. Von den elf hat keines ein Lean-Gegenstück, das wörtlich für allgemeines k gilt. Bei 5 überträgt sich der Lean-Beweis für m = 7, r = 34 mit geänderten Zahlen, bei 2 nur der Wortlaut, 4 fehlen ganz ((★) entsteht im Tor, V_0, (KS′) und (G4′) sind neu) (Abschnitt 2).
- Vorgeschlagene Aussagen des Gerüsts: **25** (F-01 bis F-25, Abschnitt 3). Davon 2 aus dem Tor (F-01 (★), F-02 Anwendung von (★), beide vor dem Gerüst ohne `sorry`), **17 mit `sorry`**, 6 Zusammensetzungen, die das Gerüst schon ohne `sorry` beweist (darunter Endsatz und Gegenprobe k = 1).
- Empfehlung zu k = 2 als Zwischenziel: **nicht vorziehen** (Abschnitt 6).
- Lücken im Sinn des Protokolls: **keine gefunden** (Abschnitt 7). Zwei Hinweise ohne Lückencharakter betreffen die Lesart „Dateien der Einreichung bleiben unverändert“ und den Wortlaut von (★).

---

## 1. Die Glieder mit Wortlaut für allgemeines k

### 1.1 Lage, Zahlen und Bezeichnungen

**Zahlen der Familie.** k ≥ 1 ist eine natürliche Zahl, m := 5k + 2, r := 24k + 10. Dann ist 5r = 24m + 2, also r = ⌈(24m + 2)/5⌉ genau Yangs Schranke (Gleichheitsfall). Für k = 1 ist (m, r) = (7, 34), für k = 2 ist (m, r) = (12, 58).

**Lage (L_k) des Kerns.** K ist ein beliebiger Körper. V̂ = (α̂_t, β̂_t, Ĉ_t)_{t=1..r} ist ein Verfahren der Länge r für ⟨3,2,m⟩ über K mit

- (SC) α̂_t(e_00) = 1 für alle t,
- (SN2) für jedes x ∈ K^{2×m}, x ≠ 0, sind f_0(x), f_1(x), f_2(x) linear unabhängig,
- (FE) sind t ≠ t′ und ξ(t) = ξ(t′), dann ist α̂_t = α̂_{t′}, oder α̂_t und α̂_{t′} haben beide Rang 1.

Das ist Lage (L) aus `lean/prosa/s6_327_bauplan.md` 1.2 mit m, r an Stelle von 7, 34. In Lean: `Scaled alg`, `YangN3Teil3.SN2 alg`, `FiberProp alg` für `alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)` [L, `K327Defs.lean`, alle drei Definitionen schon für allgemeines m, r].

**Bezeichnungen** (wie Kette `lean/prosa/s5_327_kette.md` 1.2 bis 1.4, mit 7 → m, 34 → r; in Klammern der Lean-Name aus `K327Defs.lean` oder `S4BedingterAusschluss.lean`, alle für allgemeines m, r erklärt [L]). Produkte von Vektoren in K^r sind punktweise.

| Zeichen | Bedeutung | Lean |
|---|---|---|
| a_i, b_i (i = 0, 1, 2) | (α̂_t(e_{i0}))_t, (α̂_t(e_{i1}))_t; unter (SC) ist a_0 = 1 | `aVec alg i`, `bVec alg i` |
| p_k, q_k (k < m) | (β̂_t(e_{0k}))_t, (β̂_t(e_{1k}))_t | `pVec`, `qVec` |
| c_i | b_i − a_i·b_0 (c_0 = 0) | `cVec` |
| ω_12 | a_1·b_2 − a_2·b_1 = a_1·c_2 − a_2·c_1 | – (neu, Abschnitt 3.2) |
| ξ(t) | (a_1(t), a_2(t)) ∈ K², Faser T_ξ, Indikator χ_ξ | `aPoint`, `fiber`, `chi` |
| W, K′ | W : K^r → K^{3×m} (Brent-Abbildung), K′ = ker W, dim K′ = r − 3m | `Wmap`, `Kprime` |
| J | span{q_k} = f_0(U) | `Jspace` (= `YangN3Teil3.J` unter (SC)) |
| K″ | K′ + a_1·K′ + a_2·K′ | `Kpp` |
| Q, L, H, N, Ŝ | wie Kette 1.2; Q als Bild von K′ in K^r/J | `Kbar`, `L`, `H`, `N`, `Ssub` |
| f_0(N) | φ_0(N) = {g ∈ J : a_1g ∈ J, a_2g ∈ J} (G-b) | `(N alg).map (φ alg 0)` |
| **V_0** | **f_0(Ŝ) = {g ∈ f_0(N) : a_1g, a_2g ∈ f_0(N)}** (G-b) | – (neu: `V0 alg`) |
| X·P_1 | X + a_1·X + a_2·X für einen Unterraum X | – (neu: `subP1`) |
| v·P_d | {v·G(a_1, a_2) : deg G ≤ d} | `wP alg v d` |
| J³_0 | {(j_0, j_1, j_2) ∈ J³ : j_0 + a_1j_1 + a_2j_2 = 0} | `J30` |
| Θ | (j_0, j_1, j_2) ↦ b_0j_0 + b_1j_1 + b_2j_2 | `Theta` |
| **δ** | **(h_0, h_1, h_2) ↦ (a_1h_0 + a_2h_1, −h_0 + a_2h_2, −h_1 − a_1h_2)** (h_0, h_1, h_2 entsprechen h_01, h_02, h_12 der Berichte) | – (neu: `delta`) |
| Y, Ω | {t : rk α̂_t = 1}, {t : rk α̂_t = 2} | `Yset`, `Om` |
| K^X | Vektoren, die außerhalb X verschwinden | `KOn X` |

Die Abbildung δ heißt in S7-02 κ; κ ist hier wie in der Kette durch κ(j) = π(j) − b_0·j belegt (`kappa`).

**Zahlentafel** (alle Werte sind lineare Ausdrücke in k; ihre Herleitung steht bei den Gliedern) [H]:

| Größe | allgemein | k = 1 | k = 2 | k = 3 |
|---|---|---|---|---|
| m, r | 5k + 2, 24k + 10 | 7, 34 | 12, 58 | 17, 82 |
| dim Q = rk L | 4k + 2 | 6 | 10 | 14 |
| rk H | 2k + 2 | 4 | 6 | 8 |
| dim N = dim f_0(N) | 3k | 3 | 6 | 9 |
| dim Ŝ = dim V_0 | 3k − 2 | 1 | 4 | 7 |
| dim K′ = r − 3m | 9k + 4 | 13 | 22 | 31 |
| dim J³_0 = 3m − dim K′ = 3·dim N − dim Ŝ | 6k + 2 | 8 | 14 | 20 |
| dim K″ = 3m | 15k + 6 | 21 | 36 | 51 |
| \|Y\| = 2·dim K′ | 18k + 8 | 26 | 44 | 62 |
| \|Ω\| = 6m − r | 6k + 2 | 8 | 14 | 20 |
| dim K″\|_Y = dim K′ | 9k + 4 | 13 | 22 | 31 |

### 1.2 Welche Glieder dazugehören

Nach Protokoll 0.10, Abschnitt 3, Stufe 8, „Weg“: die elf Glieder aus Abschnitt 5 der Einschätzung. Nicht gebraucht werden G-05 in der Form „∃ w“ (K-23), G-09 (K-27), G-10 bis G-13 (Gestaltsätze K-28 bis K-31), G-14 (Koszul K-3), G-19 im Wortlaut (K-35 (G4)), G-31 und G-32 (obere Schranke). Ich habe nachgesehen, dass keines der Glieder unten sie benutzt: Ihre Lean-Gegenstücke werden in der Kette von 3×2×7 nur über `satzG_GM` (G-17), `kern` (G-22) und `local_contradiction` (G-21, nur `vector_w`) erreicht [L, Importe und `obtain`-Zeilen der Dateien], und diese drei Stellen ersetzt der Weg unten durch Glied 6, 11 und 10.

**Abweichung 1 (Glied 0).** Die elf Glieder setzen die Grundlagen G-02, G-03, G-04, G-06, G-07, G-08 voraus (Einschätzung, Abschnitt 3, Tabelle: „hängt an“). Die Einschätzung zählt sie nicht als eigenes Glied, weil ihre Prosa nicht an m, r hängt. Ihre Lean-Sätze stehen aber nur für 7/34 da [L]. Ich führe sie deshalb als **Glied 0** mit eigenem Wortlaut. Inhaltlich ist das nichts Neues.

**Abweichung 2 (Glied 6).** Die Einschätzung nennt (E3) und (GM) in einem Glied. (GM) braucht hier den Teil J³_0 ⊆ (V_0·P_2)³ (in den Berichten (E4)) nicht: Im Lean-Bestand wird dieser Teil von (GM) nur in `satzG_G4` (G-19) benutzt [L, `K327SatzG4.lean` Zeile 102], und G-19 fällt weg. (E4) entfällt deshalb.

### 1.3 Glied 0: Grundlagen für allgemeines m, r

In 0-a bis 0-e ist K ein beliebiger Körper, m, r beliebig und V̂ ein Verfahren der Länge r für ⟨3,2,m⟩ mit (SC); (SN2) nur wo genannt.

**0-a (Skalierte Verfahren; G-02 allgemein, K-12 Kernteil, K-33 (i)).** (SN1) gilt; f_i(x) = a_i·ℬ(x) für i = 0, 1, 2 und x ∈ K^{2×m}; φ_0(y) = Σ_k y_k·q_k; jede Koeffizientenmatrix von α̂_t hat Rang 1 oder 2; Rang 1 genau dann, wenn c_1(t) = c_2(t) = 0. — Beweis: wie `scaled_basics` [L]; der Beweis benutzt m = 7 nur im Typ.

**0-b (Räume; G-03 allgemein, K-21).** (i) J (als Bild von φ_0) = span{q_k}, die q_k sind linear unabhängig, dim J = m. (ii) dim K′ + 3m = r. (iii) f_0(N) = J ∩ a_1^{-1}J ∩ a_2^{-1}J (als Bild von N unter φ_0, a_i^{-1}J := {g : a_ig ∈ J}). (iv) f_0(Ŝ) = f_0(N) ∩ a_1^{-1}f_0(N) ∩ a_2^{-1}f_0(N). (v) φ_0 ist injektiv, dim φ_0(X) = dim X für jeden Unterraum X ⊆ K^m. (vi) Ist rk L = dim Q, dann ist K′ = J + a_1J + a_2J. — Beweis: wie `spaces_J_eq`, `spaces_linearIndependent`, `decomp_finrank_Kprime` (schon allgemein), `spaces_f0N_eq`, `spaces_f0S_eq`, `spaces_finrank_map`, und für (vi) `spaces_range_L` mit der Voraussetzung rk L = dim Q an Stelle von `restfall`, dann `spaces_Kprime_eq` [L]. Nur `spaces_range_L` und `spaces_finrank_Kprime` benutzen 7/34 inhaltlich (über `restfall` und die Zahl 13).

**0-c (Brent-Gruppen; G-04 allgemein, K-22).** (A) a_i·q_k ∈ K′; (B) b_i·p_k ∈ K′; (C) a_i·p_k − b_i·q_k ∈ K′; (D) die Klassen der b_i·q_k in K^r/K′ sind linear unabhängig und spannen mit K′ ganz K^r auf; J ⊆ K′; für j = Σ y_k q_k: κ(j) ∈ K′, b_i·π(j) ∈ K′, a_i·π(j) − b_i·j ∈ K′, und (C′) c_i·j − a_i·κ(j) ∈ K′ für i = 1, 2. — Beweis: wie `brent_groups` [L]; dort ist nur `brent_W_sum_bq` auf `Fin 7` geschrieben, die allgemeine Fassung `decomp_W_bq_sum` liegt schon vor [L, `K327Decomp.lean`].

**0-d (Zerlegung, (D′), ω·J; G-06, G-07, G-08 allgemein, K-24 bis K-26).** (i) K^r = K″ + b_0·K′, also dim K″ + dim K′ ≥ r. (ii) Für j ∈ J³_0 ist Θ(j) = c_1j_1 + c_2j_2; Θ ist auf J³_0 injektiv, und Θ(J³_0) ∩ K′ = 0. (iii) Ist K′ = J + a_1J + a_2J, dann ist dim J³_0 + dim K′ = 3m. (iv) (a_ib_k − a_kb_i)·j ∈ K″ für alle i, k und j ∈ J. — Beweis: wie `decomposition`, `condition_D'`, `omega_mul_J` [L]; die Zahlen 21, 8 kommen dort nur aus `decomp_finrank_Kprime` und `hdim : finrank (Fin 3 → Fin 7 → K) = 21` und werden zu r − dim K′ und 3m − dim K′.

**0-e (Die Abbildung δ; neu, reine Rechnung).** Für h = (h_0, h_1, h_2) ∈ (K^r)³ gilt: (i) δ(h)_0 + a_1·δ(h)_1 + a_2·δ(h)_2 = 0; (ii) Θ(δ(h)) = −(c_1·h_0 + c_2·h_1 + ω_12·h_2). — Beweis [H]: (i) a_1h_0 + a_2h_1 − a_1h_0 + a_1a_2h_2 − a_2h_1 − a_2a_1h_2 = 0. (ii) Θ(δ(h)) = b_0(a_1h_0 + a_2h_1) + b_1(−h_0 + a_2h_2) + b_2(−h_1 − a_1h_2) = h_0(a_1b_0 − b_1) + h_1(a_2b_0 − b_2) + h_2(a_2b_1 − a_1b_2), und a_ib_0 − b_i = −c_i, a_2b_1 − a_1b_2 = −ω_12. Gebraucht wird (SC) nicht; die Gleichung ω_12 = a_1c_2 − a_2c_1 folgt aus c_i = b_i − a_ib_0.

### 1.4 Die elf Glieder

**Glied 1 (Rahmen; G-23 bis G-28 für allgemeines m, r).**
(1a) Sei K unendlich und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K, in dem keine Form α_t null ist. Dann gibt es ein Verfahren V̂ der Länge r für ⟨3,2,m⟩ über K mit (SC), (SN2), (FE).
(1b) Sei K unendlich und k ≥ 1. In jedem Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩ über K ist keine Form α_t null.
— Beweis (1a): wörtlich `frame` [L] ohne `no_zero_forms`, mit der Voraussetzung „keine Nullform“ an deren Stelle: Für jedes geordnete Paar (t, t′), das weder α_{t′} = c·α_t (c ≠ 0) noch „beide Rang 1 mit gleichem Spaltenraum“ erfüllt, gibt `pair_forms` eine nicht überall verschwindende Polynomfunktion g_{tt′}; ihr Produkt g verschwindet nicht überall (`IsNonzeroPolyFun.prod`); `lemmaA_with_factor` gibt x mit g(x) ≠ 0 und (SN1), (SN2) für V^{(S,T)}; die Skalierung (`scale_props`) gibt (SC), (SN2) und gleiche Ränge; (FE) folgt mit `apoint_change` wie in `frame`. Alle benutzten Sätze sind schon für allgemeines m, r formuliert [L]. (1b): Wäre α_t = 0, gäbe Streichen der Nullformen (`removeZeroAlpha`) ein Verfahren der Länge höchstens r − 1, und Yang (`yang_n3_infinite`, m ≥ 2) gäbe 24m + 2 ≤ 5(r − 1), also 120k + 50 ≤ 120k + 45. Widerspruch [H].

**Glied 2 (Restfall; G-01 für die Familie, K-19).** Sei K ein beliebiger Körper, k ≥ 1 und V ein Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩ mit (SN1), (SN2). Dann ist dim Q = 4k + 2, rk L = 4k + 2, rk H = 2k + 2, dim N = 3k, dim Ŝ = 3k − 2.
— Beweis [H], nur mit Lean-Sätzen für allgemeines m, r [L]: `finrank_Kbar` gibt dim Q = r − 4m = 4k + 2. `ineq_G` gibt 2m + rk H ≤ rk L + 2·dim Q, also rk H ≤ rk L − 2k. Mit `rank_L_le_q` (rk L ≤ 4k + 2) folgt rk H ≤ 2k + 2, mit dem Rangsatz für H (dim N + rk H = m) also dim N ≥ 3k ≥ 2. Damit ist min(2, dim N) = 2, und `lemma_I` gibt rk L + 2 ≤ 2·rk H ≤ 2·rk L − 4k, also rk L ≥ 4k + 2, zusammen rk L = 4k + 2, rk H = 2k + 2 (aus rk H ≤ 2k + 2 und 2 rk H ≥ 4k + 4), dim N = 3k. `lemma_H` gibt 3k + 4k + 2 ≤ dim Ŝ + 4k + 4, also dim Ŝ ≥ 3k − 2 ≥ 1, also Ŝ ≠ 0, und `restfall_Ssub_add_two_le` (schon allgemein) gibt dim Ŝ + 2 ≤ dim N = 3k. Also dim Ŝ = 3k − 2. Der Lean-Beweis von `restfall` ist genau diese Kette mit `omega`; `omega` beherrscht sie mit der Variablen k, weil jede Beziehung linear ist.
**Folgerungen** (mit (SC) und Glied 0) [H]: dim K′ = r − 3m = 9k + 4; rk L = dim Q, also K′ = J + a_1J + a_2J (0-b (vi)); dim f_0(N) = 3k, dim V_0 = 3k − 2 (0-b (v)); dim J³_0 = 3m − dim K′ = 6k + 2 und dim Θ(J³_0) = 6k + 2 (0-d (ii), (iii)).

**Glied 3 (Dimensionsschranke (★); neu).**
(3a) Sei K ein Körper, r ∈ ℕ, a_1, a_2 ∈ K^r, J ⊆ K′ Unterräume von K^r mit a_1·J ⊆ K′ und a_2·J ⊆ K′. Dann gilt
  dim(K′ + a_1K′ + a_2K′) + 3·dim J ≤ 3·dim K′ + dim(J ∩ a_1^{-1}J ∩ a_2^{-1}J).
Lean-Wortlaut `kpp_dim_bound` aus Abschnitt 6 der Einschätzung (Tor, Punkt 1; ein eigener Auftrag beweist ihn).
(3b) Für jedes Verfahren der Länge r für ⟨3,2,m⟩ mit (SC) gilt dim K″ + 3m ≤ 3·dim K′ + dim f_0(N) (Tor, Punkt 2).
(3c) In Lage (L_k), allein mit (SC) und (SN2): dim K″ = 15k + 6 = 3m.
— Beweis (3a) [H]: σ : K′³ → K^r, (x_0, x_1, x_2) ↦ x_0 + a_1x_1 + a_2x_2, hat das Bild K′ + a_1K′ + a_2K′. δ aus 0-e bildet J³ in K′³ ab (J ⊆ K′, a_iJ ⊆ K′), und σ ∘ δ = 0 nach 0-e (i). Also δ(J³) ⊆ ker σ und dim Bild σ = 3·dim K′ − dim ker σ ≤ 3·dim K′ − dim δ(J³). Kern von δ auf J³: δ(h) = 0 heißt h_0 = a_2h_2, h_1 = −a_1h_2 (zweite und dritte Komponente), die erste Komponente ist dann a_1a_2h_2 − a_2a_1h_2 = 0; die Bedingung h_0, h_1 ∈ J heißt a_2h_2, a_1h_2 ∈ J. Also ker δ = {(a_2g, −a_1g, g) : g ∈ J ∩ a_1^{-1}J ∩ a_2^{-1}J}, und g ↦ (a_2g, −a_1g, g) ist injektiv. Rangsatz: dim δ(J³) = 3·dim J − dim(J ∩ a_1^{-1}J ∩ a_2^{-1}J). Einsetzen gibt (3a). Das ist die Rechnung aus der Einschätzung, Abschnitt 6, die ich Schritt für Schritt nachgerechnet habe. (3b): (3a) mit J := `Jspace`, K′ := `Kprime`, Voraussetzungen aus 0-c (J ⊆ K′, (A)), dim J = m aus 0-b (i), J ∩ a_1^{-1}J ∩ a_2^{-1}J = f_0(N) aus 0-b (iii); K′ + a_1K′ + a_2K′ ist `Kpp` (Definition). (3c): (3b) mit Glied 2 gibt dim K″ ≤ 3(9k + 4) + 3k − 3(5k + 2) = 15k + 6; 0-d (i) gibt dim K″ ≥ r − dim K′ = 15k + 6.

**Glied 4 (Der Raum V_0; Ersatz für G-05, K-23).** In Lage (L_k) (nur (SC), (SN2)): (4a) f_0(N) = V_0 + a_1V_0 + a_2V_0. (4b) Für jedes v ∈ V_0 ist v·P_2 ⊆ J, insbesondere v ∈ J.
— Beweis [H]: (4a) „⊇“: V_0 ⊆ f_0(N) und a_iV_0 ⊆ f_0(N) nach 0-b (iv). „⊆“ durch Dimension: `lemma_B` für S := emb(Ŝ) ≠ 0 (dim Ŝ = 3k − 2 ≥ 1) gibt dim(f_0(S) + f_1(S) + f_2(S)) ≥ dim Ŝ + 2 = 3k; mit f_i = a_i·f_0 auf U (0-a) ist f_0(S) + f_1(S) + f_2(S) = V_0 + a_1V_0 + a_2V_0; das ist ein Unterraum von f_0(N), und dim f_0(N) = 3k (Glied 2). (4b): v·P_2 wird von v, a_1v, a_2v, a_1²v, a_1a_2v, a_2²v aufgespannt (`vectorW_mulP_succ`, `vectorW_mulP_zero` [L, allgemein]). v ∈ V_0 ⊆ f_0(N) ⊆ J; a_iv ∈ f_0(N) ⊆ J (0-b (iv)); a_la_iv ∈ a_l·f_0(N) ⊆ J (0-b (iii)).

**Glied 5 ((KS′); ersetzt G-09 mit G-11, G-13, G-14).** In Lage (L_k) (nur (SC), (SN2)): J³_0 = δ(f_0(N)³).
— Beweis [H]: „⊇“: Für h ∈ f_0(N)³ liegen die Komponenten von δ(h) in J, weil f_0(N) ⊆ J und a_i·f_0(N) ⊆ J (0-b (iii)), und 0-e (i) gibt die Syzygie. Kern von δ auf f_0(N)³: wie in (3a) h_0 = a_2h_2, h_1 = −a_1h_2 mit h_2 ∈ f_0(N) und a_1h_2, a_2h_2 ∈ f_0(N), also h_2 ∈ V_0 (0-b (iv)); g ↦ (a_2g, −a_1g, g) ist injektiv. Also dim δ(f_0(N)³) = 3·3k − (3k − 2) = 6k + 2 = dim J³_0 (Glied 2, Folgerungen). Gleichheit aus Inklusion und Dimension.

**Glied 6 ((E3) und (GM); geändertes G-17, K-35 (GM)).** In Lage (L_k) (nur (SC), (SN2)): (6a) Θ(J³_0) ⊆ K″. (6b) K″ = K′ ⊕ Θ(J³_0) (direkt), dim K″ = 15k + 6. (6c) K″ ist ein 𝒜-Modul: a_1·K″ ⊆ K″, a_2·K″ ⊆ K″. (6d) K^r = K″ + b_0·K′.
— Beweis [H]: (6a) Nach Glied 5 ist jedes Element von J³_0 von der Form δ(h), h ∈ f_0(N)³, und Θ(δ(h)) = −(c_1h_0 + c_2h_1 + ω_12h_2) (0-e (ii)). Mit a_0 = 1 ist c_1 = a_0b_1 − a_1b_0, c_2 = a_0b_2 − a_2b_0, ω_12 = a_1b_2 − a_2b_1; nach 0-d (iv) liegt jeder Summand in K″ (h_i ∈ J). (6b) K′ ⊆ K″ (Definition), Θ(J³_0) ∩ K′ = 0 (0-d (ii)), dim K′ + dim Θ(J³_0) = (9k + 4) + (6k + 2) = 15k + 6 = dim K″ (Glied 3 (3c)). (6c) a_l·K′ ⊆ K″ nach Definition. Für Θ(δ(h)): a_l·Θ(δ(h)) = −(c_1·(a_lh_0) + c_2·(a_lh_1) + ω_12·(a_lh_2)), und a_lh_i ∈ a_l·f_0(N) ⊆ J, also liegt es nach 0-d (iv) in K″. Mit (6b) folgt a_l·K″ ⊆ K″. (6d) ist 0-d (i).

**Glied 7 (Satz G (G0) bis (G3); G-18 mit den Zahlen der Familie, K-35).** In Lage (L_k):
(G0) Liegen t, t′ in einer Faser, dann t ∈ Y ⇔ t′ ∈ Y; für t, t′ ∈ Ω in einer Faser ist α̂_t = α̂_{t′}.
(G1) c_1 = c_2 = 0 auf Y; (c_1(z), c_2(z)) ≠ (0, 0) für z ∈ Ω.
(G2) |Y| = 18k + 8, |Ω| = 6k + 2, und |T_ξ| = 2·dim(χ_ξ·K″) für jede Faser T_ξ ⊆ Y.
(G3) K′ ∩ K^Ω = 0, K″ = K′ + K^Ω, Θ(J³_0) = K^Ω.
— Beweis: wörtlich der Lean-Beweis von `satzG_G0_G3` [L] mit den Zahlen der Familie; er benutzt von `satzG_GM` nur dim K″, 𝒜-Modul, K″ = K′ + Θ(J³_0), die Disjunktheit und K^r = K″ + b_0K′ (Glied 6), von `condition_D'` nur Θ = c_1j_1 + c_2j_2 auf J³_0 und dim Θ(J³_0) (0-d (ii), Glied 2), dazu `scaled_basics` (0-a) und `fiber_decomposition` (allgemein [L]). Die Zählung mit den neuen Zahlen [H]: K″ ist ein 𝒜-Modul, also K″ = ⊕_ξ M_ξ mit M_ξ := χ_ξK″ = K″ ∩ K^{T_ξ} und Σ_ξ d_ξ = 15k + 6 (d_ξ := dim M_ξ). Aus K^r = K″ + b_0K′ und K′ ⊆ K″: K^{T_ξ} ⊆ M_ξ + b_0M_ξ, also |T_ξ| ≤ 2d_ξ; auf einer Faser in Ω ist α̂ konstant (FE), also b_0 konstant, also K^{T_ξ} = M_ξ. Summe: Σ_ξ (|T_ξ| − d_ξ) = r − (15k + 6) = 9k + 4, jeder Summand ist ≤ |T_ξ ∩ Y|/2 und auf Ω-Fasern 0, also |Y| ≥ 18k + 8. Θ(J³_0) = {c_1j_1 + c_2j_2} ⊆ K^Ω (G1) und dim Θ(J³_0) = 6k + 2, also |Ω| ≥ 6k + 2. Wegen |Y| + |Ω| = r = 24k + 10 gilt überall Gleichheit; daraus (G2) und (G3) wie im Lean-Beweis.

**Glied 8 ((G4′); ersetzt G-19, K-35 (G4)).** In Lage (L_k): Für jedes z ∈ Ω gibt es v ∈ V_0 mit v(z) ≠ 0.
— Beweis [H]: Der Einheitsvektor e_z liegt in K^Ω = Θ(J³_0) (G3), nach Glied 5 also e_z = Θ(δ(h)) mit h ∈ f_0(N)³, nach 0-e (ii) e_z = −(c_1h_0 + c_2h_1 + ω_12h_2). An der Stelle z: 1 = −(c_1(z)h_0(z) + c_2(z)h_1(z) + ω_12(z)h_2(z)), also h_i(z) ≠ 0 für ein i. Nach Glied 4 (4a) ist h_i = v + a_1v′ + a_2v″ mit v, v′, v″ ∈ V_0, also h_i(z) = v(z) + a_1(z)v′(z) + a_2(z)v″(z) ≠ 0, also ist einer der Werte v(z), v′(z), v″(z) nicht 0. Die Einelementigkeit der Fasern in Ω (Wortlaut von G-19) wird nicht gebraucht.

**Glied 9 (Operatoren τ, ν; G-20 mit den Zahlen der Familie, K-36).** In Lage (L_k), mit K_Y := K″|_Y (eingebettet als `(Kpp alg).map (onSet (Yset alg))`): dim K_Y = 9k + 4; K_Y ist ein 𝒜-Modul; es gibt lineare τ, ν auf K^r, die K_Y in sich abbilden, auf K_Y mit a_1·, a_2· vertauschen, b_0²·m = b_0·τ(m) − ν(m) für m ∈ K_Y erfüllen, und für j = Σ y_kq_k: κ(j)|_Y = −τ(j|_Y), (b_0π(j))|_Y = −ν(j|_Y).
— Beweis: wörtlich `operators` [L] mit den Zahlen der Familie. Gebraucht werden Glied 6 (dim K″, 𝒜-Modul, K^r = K″ + b_0K′), Glied 7 (|Y|, |Ω|, K′ ∩ K^Ω = 0, K″ = K′ + K^Ω), 0-c, und `split_operators` (allgemein [L]). Die Zahlen [H]: Der Kern der Einschränkung K″ → K_Y ist K″ ∩ K^Ω = K^Ω (G3), also dim K_Y = (15k + 6) − (6k + 2) = 9k + 4 = dim K′, und |Y| = 18k + 8 = 2·dim K_Y ist die Voraussetzung `hdim` von `split_operators`; K^Y ⊆ K_Y + b_0K_Y folgt aus K^r = K″ + b_0K′ durch Einschränken auf Y.

**Glied 10 ((G21′); G-21 für jedes v ∈ V_0, K-37).** In Lage (L_k): Für jedes v ∈ V_0 und jedes z ∈ Ω ist v(z) = 0.
— Beweis: wörtlich `local_contradiction` [L] mit w := v. Der Lean-Beweis entnimmt `vector_w` nur w ∈ J und w·P_2 ⊆ J (Zeilen 90, 91; dort `hwJ`, `hw2`), und `IsW` geht sonst nur in `satzG_G0_G3` und `operators` ein, die hier Glied 7 und 9 ersetzen. Für v ∈ V_0 liefert Glied 4 (4b) beides. Gang des Beweises (zur Orientierung, wie Lean): η mit x(z) = η(x|_Y) für x ∈ K′ (aus K′ ∩ K^Ω = 0 und Y ∪ Ω = alle Indizes, `local_exists_eta`); ε_1, ε_2 mit ε_1c_1(z) + ε_2c_2(z) = 1 (G1); ℓ* := ε_1(a_1 − a_1(z)) + ε_2(a_2 − a_2(z)), Grad 1, ℓ*(z) = 0; für j = Σ y_kq_k die Gleichungen (P_i) aus (C′), (Q_0) aus b_0π(j) ∈ K′, (Q_i) aus b_iπ(j) ∈ K′, mit τ, ν aus Glied 9; einsetzen von j = v·G für G ∈ {1, ℓ*, ℓ*²} (v·G ∈ J nach (4b)) gibt vier Werte, aus denen v(z) = 0 folgt. Nichts davon hängt an m, r [L: der Beweis benutzt die Zahlen nur in `Fin 34`, `Fin 7` und in `hcover` über |Y| + |Ω| = 34].

**Glied 11 (Kern mit vertauschten Quantoren; G-22).** Über keinem Körper gibt es für k ≥ 1 ein Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩ mit (SC), (SN2), (FE).
— Beweis [H]: Glied 7 gibt |Ω| = 6k + 2 ≥ 8, also ein z ∈ Ω. Glied 8 gibt v ∈ V_0 mit v(z) ≠ 0. Glied 10 für dieses v gibt v(z) = 0. Widerspruch. Gegenüber 3×2×7 (`kern`: erst w nach G-05, dann z) wird hier erst z, dann v gewählt.

**Endsatz.** (E-a) Für unendliches K und k ≥ 1 gibt es kein Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩ (Glied 1 (1b), (1a), dann Glied 11). (E-b) Für jeden Körper K und k ≥ 1: 24k + 11 ≤ R_K(⟨3,2,5k+2⟩). — Beweis wie `lower_bound_35` [L]: `le_tensorRank_of_infinite` verlangt für jedes unendliche L im selben Universum und jedes Verfahren der Länge r′ über L, dass 24k + 11 ≤ r′; `yang_n3_infinite` (m = 5k + 2 ≥ 2) gibt 24m + 2 ≤ 5r′, also r′ ≥ 24k + 10; r′ = 24k + 10 schließt (E-a) aus. (E-c) Gegenprobe k = 1: 35 ≤ R_K(⟨3,2,7⟩), aus (E-b) durch Einsetzen.

---

## 2. Lean-Gegenstücke der Glieder

Gelesen ist der Stand von `stufe8` bei `678d592`. „wörtlich“ heißt: Ein Lean-Satz trägt den Wortlaut für allgemeines m, r bzw. k. „überträgt sich“ heißt: Der Lean-Satz steht für m = 7, r = 34 da, sein Beweis benutzt die Zahlen nur im Typ oder in `omega`-Schritten, die mit den Ausdrücken in k gleich gehen; ein neuer Satz mit geändertem Wortlaut ist nötig. „fehlt“ heißt: kein Gegenstück. Pfade relativ zu `lean/YangBounds/`.

| Glied | Gegenstück (Datei, Name) | Stand |
|---|---|---|
| 0-a | `K327Basics.lean`: `scaled_basics` (7/34); Hilfssätze `rank_eq_one_of_col`, `rank_eq_two_of_col`, `cVec_apply`, `emb_eq_sum` allgemein | überträgt sich |
| 0-b | `K327Spaces.lean`: `spaces` und alle Hilfssätze (Abschnitt mit `variable (alg : BilinearAlgorithm K 3 2 7 34)`); `K327Decomp.lean`: `decomp_finrank_Kprime` (allgemein); `YangN3Teil3.lean`: `finrank_J`, `G4_f0_injective`, `φ0_injective` (allgemein) | (ii) wörtlich, sonst überträgt sich; (vi) braucht die Voraussetzung rk L = dim Q statt `restfall` |
| 0-c | `K327Brent.lean`: `brent_groups` (7/34), `brent_mem_Kprime`, `brent_W_bp` (allgemein); `K327Decomp.lean`: `decomp_W_bq_sum`, `decomp_C`, `decomp_J_le_Kprime` (allgemein); `S4BedingterAusschluss.lean`: `W_aq`, `W_ap`, `W_bq`, `aVec_mul_mem_Kprime`, `C_mem_Kprime` (allgemein) | überträgt sich |
| 0-d | `K327Decomp.lean`: `decomposition`, `condition_D'`, `omega_mul_J` (7/34); `decomp_Kprime_sup_span`, `decomp_mul_mem_Kpp`, `decomp_W_Theta_eq_zero` (allgemein) | überträgt sich; (iii) mit Voraussetzung K′ = J + a_1J + a_2J |
| 0-e | – (verwandt: `closing_Theta_eq` in `K327Closing.lean`, allgemein, aber für die (KS)-Form mit w und ψ) | fehlt (klein) |
| 1 (1a) | `K327Frame.lean`: `frame` (7/34); benutzt `pair_forms`, `lemmaA_with_factor`, `scale_props`, `apoint_change`, `IsNonzeroPolyFun.prod`, `YangN3.sn2_of_stronglyNormalized`, alle allgemein | überträgt sich (Beweis wörtlich mit `Fin r`) |
| 1 (1b) | `K327Frame.lean`: `no_zero_forms` (7/34); `noZero_card_filter_lt`, `removeZeroAlpha`, `yang_n3_infinite` allgemein | überträgt sich |
| 2 | `K327Restfall.lean`: `restfall` (7/34), `restfall_Ssub_add_two_le` (allgemein); `YangN3Teil3.lean`: `finrank_Kbar`, `rank_L_le_q`, `ineq_G`, `lemma_H`, `lemma_I` (allgemein) | überträgt sich (gleicher `omega`-Beweis mit k) |
| 3 | – (Tor, Punkte 1 und 2: eigene Aufträge in Runde 1 und 2) | fehlt auf `stufe8` bei `678d592` |
| 4 | `K327VectorW.lean`: `vector_w` (7/34, für ein w); `vectorW_mulP_succ`, `vectorW_mulP_zero` (allgemein); `YangN3Teil3.lemma_B` (allgemein) | fehlt (Raumfassung neu) |
| 5 | – (an Stelle von `KS`, `satzR_e3`, `satzR_e2`, `koszul_deg2`) | fehlt |
| 6 | `K327SatzGM.lean`: `satzG_GM` (7/34, Voraussetzung `IsW alg w`, Beweis über G-05, G-11, G-13, G-09) | fehlt in dieser Form (neuer Beweis aus Glied 3, 5, 0-d); der Wortlaut ohne J³_0 ⊆ (w·P_2)³ überträgt sich |
| 7 | `K327SatzG.lean`: `satzG_G0_G3` (7/34, Voraussetzung `IsW alg w`, nur an `satzG_GM` weitergereicht) | überträgt sich (Voraussetzung `IsW` entfällt, (GM) aus Glied 6) |
| 8 | `K327SatzG4.lean`: `satzG_G4` (7/34, stärkere Aussage für ein festes w) | fehlt (neu, kurz) |
| 9 | `K327Operators.lean`: `operators` (7/34, `IsW` nur an `satzG_GM`, `satzG_G0_G3`); `split_operators`, `finrank_KOn`, `onSet_mul` u. a. allgemein | überträgt sich |
| 10 | `K327Local.lean`: `local_contradiction` (7/34, für das w aus `IsW`); `local_exists_eta`, `local_onSet_mul`, `local_ev_C` allgemein | überträgt sich (mit v ∈ V_0 an Stelle von w) |
| 11 | `K327Kern.lean`: `kern` (7/34, andere Reihenfolge der Quantoren) | überträgt sich nicht wörtlich; neue Zusammensetzung (4 Zeilen) |
| Endsatz | `K327Endsatz.lean`: `no_algorithm_34`, `lower_bound_35`; `YangN3Teil1.le_tensorRank_of_infinite`; Brücke `MatMulRank.tensorRank_eq_yangBounds` (`MatMulRank/Solution.lean`, allgemein in n, l, m) | überträgt sich |

**Zählung der elf Glieder.**

- wörtlich für allgemeines k: **0**.
- Beweis überträgt sich mit geänderten Zahlen (Lean-Satz für 7/34 liegt vor): Glieder 1, 2, 7, 9, 10 (**5**).
- Wortlaut überträgt sich, Beweis oder Zusammensetzung ist neu: Glieder 6 und 11 (**2**).
- fehlt: Glieder 3, 4, 5, 8 (**4**; für Glied 4 gibt `vector_w` nur ein Teilstück für ein einzelnes w, für Glied 3 entstehen die Sätze im Tor).

Summe 0 + 5 + 2 + 4 = 11. Dazu Glied 0: alle fünf Teile übertragen sich (0-a bis 0-d) oder fehlen (0-e, klein).

**Hinweise zum Bestand (keine Lücken).**

1. **Alle Definitionen sind schon allgemein.** `K327Defs.lean` erklärt `Scaled`, `aPoint`, `FiberProp`, `Yset`, `Om`, `Kpp`, `J30`, `Theta`, `wP`, `IsAModule`, `scaleAlg` für `BilinearAlgorithm K 3 2 m r` [L]. Neu sind nur `V0`, `subP1`, `delta`, `omega12`, `cube` (Abschnitt 3.2).
2. **Die 7/34-Sätze stehen nicht in `variable {m r}`-Abschnitten.** Die Übertragungen (0-a bis 0-d, Glied 2, 7, 9, 10, 1) brauchen deshalb neue Sätze. Der einfachste Weg ist eine Kopie des Beweises mit geändertem Kopf; die Hilfssätze aus `K327*.lean`, die schon allgemein sind, werden importiert und nicht kopiert.
3. **Die Dateien `K327*.lean` bleiben unverändert.** Sie gehören zur Lösung des Eintrags zu 3×2×7 (`MatMulRank/Solution327.lean` importiert `YangBounds.K327Endsatz`, und `lean/comparator327.json` nennt `MatMulRank.Solution327`); das Protokoll verlangt, dass die Dateien der beiden Einreichungen unverändert bleiben und neue Aussagen in neuen Dateien stehen. Ich lese das streng: Auch eine Verallgemeinerung von `restfall` auf `{m r}` in `K327Restfall.lean` ändert diese Dateien und unterbleibt (Abschnitt 7, Hinweis 1).
4. **Zwei Fassungen von f_0(N).** Im Bestand ist f_0(N) `(N alg).map (φ alg 0)`, in (★) `J ⊓ J.comap (mulLeft a₁) ⊓ J.comap (mulLeft a₂)`. 0-b (iii) verbindet beide; das Gerüst benutzt im Familienteil durchweg die zweite Fassung über die Definition `f0N` (Abschnitt 3.2).

---

## 3. Vorgeschlagene Aussagen des Gerüsts

### 3.1 Allgemeines

- Namensraum `YangBounds.Fam`, Programmcode englisch (`CLAUDE.md` Regel 11). Jede neue Datei hat den Kopf `module`, nur `public import` und `@[expose] public section` wie die `K327*`-Dateien (Anforderungen aus `palomar/ANFORDERUNGEN.md`). Kein eigenes Axiom, kein `native_decide`.
- **Neue Dateien, keine Änderung an `K327*.lean`** (Abschnitt 2, Hinweis 3). Allgemeine Hilfssätze aus `K327*.lean` werden importiert; Sätze, die dort nur für 7/34 stehen, bekommen hier einen neuen Satz für allgemeines m, r oder für die Familie.
- **Eine Datei je späterem Beweisauftrag**, wie im Bauplan zu Stufe 6: Jede Aussage mit `sorry` liegt in der Datei, die ihr Beweisauftrag ändert (3.5). Jeder Beweisauftrag darf alle Aussagen des Gerüsts benutzen, auch solange sie `sorry` zeigen.
- **Parametrisierung durch k.** Kontext der Familienaussagen, wenn nichts anderes steht:
  `variable {K : Type u} [Field K] (k : ℕ) (hk : 1 ≤ k) (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg) (h2 : YangN3Teil3.SN2 alg)`. Kein `[Infinite K]` im Kern. Alle Zahlen sind lineare Ausdrücke in k; `omega` schließt jede Zählung. Größen mit Subtraktion (dim Ŝ = 3k − 2) werden ohne Subtraktion geschrieben (`finrank … + 2 = 3 * k`). Ersatz, falls der Bau mit `Fin (5 * k + 2)` Schwierigkeiten macht: allgemeine `{m r}` mit `(hmr : 5 * r = 24 * m + 2) (hm : 7 ≤ m)`; das ist eine Wortlautänderung nach „Aussagen ändern“, kein Wechsel zu k = 2 (Abschnitt 6).
- „Lean-nah“ heißt wie im Bauplan zu Stufe 6: so nah an Lean, wie es ohne Bau geht. Genaue Typen legt der Gerüstauftrag fest; er darf Wortlaute ändern, wenn das Gerüst sonst nicht baut, mit altem und neuem Wortlaut im Bericht.

### 3.2 Definitionen (Datei `YangBounds/FamDefs.lean`, ohne `sorry`)

Wiederverwendet: alles aus `K327Defs.lean` (Abschnitt 2, Hinweis 1), `S4BedingterAusschluss.{aVec, bVec, pVec, qVec, Wmap, Kprime, Jspace, cVec, ev, mulP}`, `YangN3Teil3.{SN1, SN2, f, φ, J, Kbar, L, H, N, Ssub}`. Neu, alle für `alg : BilinearAlgorithm K 3 2 m r` mit beliebigen m, r:

| Name | Bedeutung | Lean-nah |
|---|---|---|
| `f0N alg` | f_0(N) in der J-Fassung | `Jspace alg ⊓ (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 1)) ⊓ (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 2))` |
| `V0 alg` | V_0 = f_0(Ŝ) in der J-Fassung | `f0N alg ⊓ (f0N alg).comap (mulLeft (aVec alg 1)) ⊓ (f0N alg).comap (mulLeft (aVec alg 2))` |
| `subP1 alg X` | X·P_1 = X + a_1X + a_2X | `X ⊔ X.map (mulLeft (aVec alg 1)) ⊔ X.map (mulLeft (aVec alg 2))` |
| `cube M` | M³ ⊆ (K^r)³ | `⨅ i : Fin 3, M.comap (pr i)` |
| `delta alg` | δ | lineare Abbildung `(Fin 3 → Fin r → K) →ₗ[K] (Fin 3 → Fin r → K)`, `h ↦ ![aVec 1 * h 0 + aVec 2 * h 1, -h 0 + aVec 2 * h 2, -h 1 - aVec 1 * h 2]` |
| `omega12 alg` | ω_12 | `aVec alg 1 * bVec alg 2 - aVec alg 2 * bVec alg 1` |

`V0` und `f0N` sind bewusst ohne N und Ŝ erklärt: (★) spricht in der J-Fassung, und die Glieder 4 bis 10 brauchen N und Ŝ nur über ihre Dimensionen; die Verbindung gibt F-04.

### 3.3 Aussagen

**Aus dem Tor (vor dem Gerüst ohne `sorry`, Wortlaut und Dateien wie auf `stufe8`):**

| Nr. | Name | Aussage (Lean-nah) | Glied |
|---|---|---|---|
| F-01 | `kpp_dim_bound` | Wortlaut aus Abschnitt 6 der Einschätzung (in Glied 3 (3a) wiedergegeben) | 3 (3a) |
| F-02 | `kpp_dim_bound_alg` (Name nach Tor) | `{m r} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) : finrank K (Kpp alg) + 3 * m ≤ 3 * finrank K (Kprime alg) + finrank K (f0N alg)` | 3 (3b) |

Die Probe `finrank K (Kpp alg) = 21` für 7/34 (Tor, Punkt 2) gehört nicht zum Weg der Familie und wird vom Gerüst nicht benutzt.

**Mit `sorry` (17).** Spalte „hängt ab von“: Aussagen des Gerüsts und vorhandene Sätze, die der Beweis nach Abschnitt 1 benutzt.

*Allgemein in m, r (Glied 0):*

| Nr. | Name | Aussage (Lean-nah) | Glied | hängt ab von |
|---|---|---|---|---|
| F-03 | `scaled_basics_gen` | `{m r} (alg) (hs)`: wie `K327.scaled_basics` mit `Fin m` statt `Fin 7` | 0-a | – (Beweis von `scaled_basics`) |
| F-04 | `spaces_gen` | `{m r} (alg) (hs)`: `YangN3Teil3.J alg = Jspace alg ∧ LinearIndependent K (qVec alg) ∧ finrank K (Jspace alg) = m ∧ (N alg).map (φ alg 0) = f0N alg ∧ (Ssub alg).map (φ alg 0) = V0 alg ∧ (∀ p, finrank K (p.map (φ alg 0)) = finrank K p) ∧ (finrank K (range (L alg)) = finrank K (Kbar alg) → Kprime alg = subP1 alg (Jspace alg))` | 0-b | F-03, `finrank_J`, `φ0_injective`, Beweise aus `K327Spaces.lean` |
| F-05 | `brent_groups_gen` | `{m r} (alg) (hs)`: wie `K327.brent_groups` mit `Fin m` | 0-c | F-03, `decomp_W_bq_sum`, `W_aq`, `W_ap`, `W_bq`, `brent` |
| F-06 | `decomp_gen` | `{m r} (alg) (hs)`: `Kpp alg ⊔ (Kprime alg).map (mulLeft (bVec alg 0)) = ⊤ ∧ r ≤ finrank K (Kpp alg) + finrank K (Kprime alg) ∧ (∀ j ∈ J30 alg, Theta alg j = cVec alg 1 * j 1 + cVec alg 2 * j 2) ∧ Set.InjOn (Theta alg) (J30 alg) ∧ Disjoint ((J30 alg).map (Theta alg)) (Kprime alg) ∧ (Kprime alg = subP1 alg (Jspace alg) → finrank K (J30 alg) + finrank K (Kprime alg) = 3 * m) ∧ ∀ i k, ∀ j ∈ Jspace alg, (aVec alg i * bVec alg k - aVec alg k * bVec alg i) * j ∈ Kpp alg` | 0-d | F-04, F-05, `decomp_*` (allgemein) |
| F-07 | `delta_props` | `{m r} (alg) (h : Fin 3 → Fin r → K)`: `syzMap alg (delta alg h) = 0 ∧ Theta alg (delta alg h) = -(cVec alg 1 * h 0 + cVec alg 2 * h 1 + omega12 alg * h 2) ∧ (delta alg h = 0 ↔ h 0 = aVec alg 2 * h 2 ∧ h 1 = -(aVec alg 1 * h 2)) ∧ (h ∈ cube (f0N alg) → delta alg h ∈ cube (Jspace alg))` | 0-e | – (Rechnung, `ring`) |

*Familie, Restfall und V_0 (Glieder 2, 4, 5):*

| Nr. | Name | Aussage (Lean-nah) | Glied | hängt ab von |
|---|---|---|---|---|
| F-09 | `restfall_fam` | `(k) (hk) (alg) (h1 : SN1 alg) (h2)`: `finrank K (Kbar alg) = 4 * k + 2 ∧ finrank K (range (L alg)) = 4 * k + 2 ∧ finrank K (range (H alg)) = 2 * k + 2 ∧ finrank K (N alg) = 3 * k ∧ finrank K (Ssub alg) + 2 = 3 * k` | 2 | `finrank_Kbar`, `rank_L_le_q`, `ineq_G`, `lemma_H`, `lemma_I`, `restfall_Ssub_add_two_le` |
| F-10 | `spaces_fam` | `(k) (hk) (alg) (hs) (h2)`: `finrank K (Kprime alg) = 9 * k + 4 ∧ Kprime alg = subP1 alg (Jspace alg) ∧ finrank K (f0N alg) = 3 * k ∧ finrank K (V0 alg) + 2 = 3 * k ∧ finrank K (J30 alg) = 6 * k + 2 ∧ finrank K ((J30 alg).map (Theta alg)) = 6 * k + 2` | 2 (Folgerungen) | F-03, F-04, F-06, F-09, `decomp_finrank_Kprime` |
| F-11 | `V0_fam` | `(k) (hk) (alg) (hs) (h2)`: `f0N alg = subP1 alg (V0 alg) ∧ ∀ v ∈ V0 alg, wP alg v 2 ≤ Jspace alg` | 4 | F-03, F-04, F-10, `lemma_B`, `vectorW_mulP_succ`, `vectorW_mulP_zero` |
| F-12 | `KS'_fam` | `(k) (hk) (alg) (hs) (h2)`: `J30 alg = (cube (f0N alg)).map (delta alg)` | 5 | F-07, F-10 |

*Familie, Strecke nach K″ (Glieder 3c, 6 bis 10):*

| Nr. | Name | Aussage (Lean-nah) | Glied | hängt ab von |
|---|---|---|---|---|
| F-13 | `theta_le_fam` | `(k) (hk) (alg) (hs) (h2)`: `(J30 alg).map (Theta alg) ≤ Kpp alg` | 6 (6a) | F-06 (ω·J), F-07, F-12 |
| F-14 | `kpp_fam` | `(k) (hk) (alg) (hs) (h2)`: `finrank K (Kpp alg) = 15 * k + 6` | 3 (3c) | F-02, F-04, F-06, F-10 |
| F-15 | `satzG_GM_fam` | `(k) (hk) (alg) (hs) (h2)`: `finrank K (Kpp alg) = 15 * k + 6 ∧ IsAModule alg (Kpp alg) ∧ Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg) ∧ Disjoint (Kprime alg) ((J30 alg).map (Theta alg)) ∧ Kpp alg ⊔ (Kprime alg).map (mulLeft (bVec alg 0)) = ⊤` | 6 | F-06, F-07, F-10, F-12, F-13, F-14 |
| F-16 | `satzG_G0_G3_fam` | `(k) (hk) (alg) (hs) (h2) (hf : FiberProp alg)`: wie `K327.satzG_G0_G3` ohne `IsW`, mit `(Yset alg).card = 18 * k + 8 ∧ (Om alg).card = 6 * k + 2` | 7 | F-03, F-06, F-10, F-15, `fiber_decomposition` |
| F-17 | `G4'_fam` | `(k) (hk) (alg) (hs) (h2) (hf)`: `∀ z ∈ Om alg, ∃ v ∈ V0 alg, v z ≠ 0` | 8 | F-07, F-11, F-12, F-16 |
| F-18 | `operators_fam` | `(k) (hk) (alg) (hs) (h2) (hf)`: wie `K327.operators` ohne `IsW`, mit `finrank K ((Kpp alg).map (onSet (Yset alg))) = 9 * k + 4` und `y : Fin (5 * k + 2) → K` | 9 | F-05, F-10, F-15, F-16, `split_operators` |
| F-19 | `local_fam` | `(k) (hk) (alg) (hs) (h2) (hf)`: `∀ v ∈ V0 alg, ∀ z ∈ Om alg, v z = 0` | 10 | F-05, F-11, F-16, F-18, `local_exists_eta` |

*Rahmen (Glied 1 (1b)):*

| Nr. | Name | Aussage (Lean-nah) | Glied | hängt ab von |
|---|---|---|---|---|
| F-21 | `no_zero_forms_fam` | `[Infinite K] (k) (hk) (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10))`: `∀ t, alg.alpha t ≠ 0` | 1 (1b) | `removeZeroAlpha`, `noZero_card_filter_lt`, `yang_n3_infinite` |

**Zusammensetzungen, die das Gerüst ohne `sorry` beweist (6):**

| Nr. | Name | Aussage (Lean-nah) | Glied | folgt aus |
|---|---|---|---|---|
| F-08 | `frame_gen` | `[Infinite K] {m r} (alg : BilinearAlgorithm K 3 2 m r) (h0 : ∀ t, alg.alpha t ≠ 0) : ∃ alg' : BilinearAlgorithm K 3 2 m r, Scaled alg' ∧ SN2 alg' ∧ FiberProp alg'` | 1 (1a) | Beweis von `K327.frame` mit `Fin r` und `h0` an Stelle von `no_zero_forms`: `pair_forms`, `IsNonzeroPolyFun.prod`, `lemmaA_with_factor`, `sn2_of_stronglyNormalized`, `scale_props`, `apoint_change` |
| F-20 | `kern_fam` | `(k) (hk) (alg) : Scaled alg → SN2 alg → FiberProp alg → False`, für jeden Körper | 11 | F-16 (`card Om = 6k + 2`, also ∃ z), F-17, F-19 |
| F-22 | `no_algorithm_family` | `[Infinite K] (k : ℕ) (hk : 1 ≤ k) : IsEmpty (BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10))` | Endsatz (E-a) | F-21, F-08, F-20 |
| F-23 | `lower_bound_family` | `(K : Type u) [Field K] (k : ℕ) (hk : 1 ≤ k) : 24 * k + 11 ≤ YangBounds.tensorRank K 3 2 (5 * k + 2)` | Endsatz (E-b) | `le_tensorRank_of_infinite`, `yang_n3_infinite` (m ≥ 2), F-22 |
| F-24 | Lösung der Aussagen-Datei | der Satz der Aussagen-Datei, `24 * k + 11 ≤ MatMulRank.tensorRank K 3 2 (5 * k + 2)`, in `MatMulRank/SolutionFamily.lean` | Endsatz | F-23, `MatMulRank.tensorRank_eq_yangBounds` |
| F-25 | Gegenprobe k = 1 | `(K : Type u) [Field K] : 35 ≤ MatMulRank.tensorRank K 3 2 7`, in `MatMulRank/FamilyCheck.lean` | Endsatz (E-c) | F-24 mit k = 1 (Abschnitt 4) |

Zählung: 2 aus dem Tor + 17 mit `sorry` + 6 Zusammensetzungen = **25**.

### 3.4 Dateien des Gerüsts

| Datei | Inhalt | späterer Auftrag ändert |
|---|---|---|
| `YangBounds/FamDefs.lean` | 3.2 | – |
| Datei(en) des Tors | F-01, F-02 | – (vor dem Gerüst fertig) |
| `YangBounds/FamBasics.lean` | F-03, F-04 | ein Auftrag |
| `YangBounds/FamBrent.lean` | F-05, F-06 | ein Auftrag |
| `YangBounds/FamDelta.lean` | F-07 | ein Auftrag |
| `YangBounds/FamRestfall.lean` | F-09, F-10 | ein Auftrag |
| `YangBounds/FamV0.lean` | F-11, F-12 | ein Auftrag |
| `YangBounds/FamGM.lean` | F-13, F-14, F-15 | ein Auftrag |
| `YangBounds/FamSatzG.lean` | F-16 | ein Auftrag |
| `YangBounds/FamG4.lean` | F-17 | ein Auftrag |
| `YangBounds/FamOperators.lean` | F-18 | ein Auftrag |
| `YangBounds/FamLocal.lean` | F-19 | ein Auftrag |
| `YangBounds/FamKern.lean` | F-20 | – |
| `YangBounds/FamFrame.lean` | F-08, F-21 | ein Auftrag (F-21) |
| `YangBounds/FamEndsatz.lean` | F-22, F-23 | – |
| `MatMulRank/SolutionFamily.lean` | F-24 | – |
| `MatMulRank/FamilyCheck.lean` | F-25 | – |

`lakefile.toml` muss nicht geändert werden (`globs = ["YangBounds.+"]`, `["MatMulRank.+"]` [L]). Für den Axiom-Bericht braucht jede der 25 Aussagen eine Zeile, damit „kein `sorryAx`“ je Aussage ablesbar ist; ob die Zeilen in `lean/Axioms.lean` angehängt oder in einer eigenen Datei stehen, entscheidet der Gerüstauftrag nach dem Workflow auf `stufe8` (bestehende Zeilen werden nicht geändert). Für den Schlusslauf (Comparator) braucht es eine eigene Konfiguration neben `lean/comparator327.json`, etwa `lean/comparatorFamily.json` mit der Aussagen-Datei als `challenge_module`, `MatMulRank.SolutionFamily` als `solution_module` und dem Satznamen der Aussagen-Datei.

### 3.5 Wie der Endsatz folgt

1. **Kern (F-20).** Gegeben `alg` der Familie mit (SC), (SN2), (FE) über einem Körper K. F-16 gibt `(Om alg).card = 6 * k + 2`, also ein z ∈ Ω (`Finset.card_pos`, `omega` mit hk). F-17 gibt v ∈ V_0 mit v z ≠ 0. F-19 gibt v z = 0. Widerspruch.
2. **Rahmen (F-08, F-21).** Über unendlichem K: F-21 gibt „keine Nullform“, F-08 ein `alg'` derselben Länge mit (SC), (SN2), (FE).
3. **F-22.** Ein Verfahren der Länge 24k + 10 gäbe nach 2. eines wie im Kern, F-20 schließt es aus.
4. **F-23.** `le_tensorRank_of_infinite (fun L _ _ r' alg => …) K`: `yang_n3_infinite L (m := 5 * k + 2) (by omega) r' alg` gibt `24 * (5 * k + 2) + 2 ≤ 5 * r'`, also `24 * k + 10 ≤ r'` (`omega`); ist `r' = 24 * k + 10`, dann `subst` und F-22; sonst `24 * k + 11 ≤ r'`.
5. **F-24.** `rw [MatMulRank.tensorRank_eq_yangBounds]` und F-23.
6. **F-25.** Abschnitt 4.

Damit ist der Endsatz im Gerüst ohne eigenes `sorry` aus F-01 bis F-21 zusammengesetzt.

---

## 4. Aussagen-Datei und Gegenprobe k = 1

**Was das Gerüst von der Aussagen-Datei braucht** (sie schreibt ein eigener Auftrag derselben Runde; dieser Bauplan hängt nicht von ihr ab und kennt sie nicht):

1. Namen und Wortlaut des Satzes, `(K : Type u) [Field K] (k : ℕ) (hk : 1 ≤ k) : 24 * k + 11 ≤ tensorRank K 3 2 (5 * k + 2)` mit `MatMulRank.tensorRank` aus dem Block der gemeinsamen Definitionen (Protokoll, Ziel). F-24 beweist genau diesen Satz.
2. Zeichengleichheit des Blocks mit `MatMulRank/Challenge327.lean` (und damit mit `Challenge.lean`). Dann importiert `SolutionFamily.lean` `MatMulRank.Definitions` und `MatMulRank.Solution` (Brücke `tensorRank_eq_yangBounds`, allgemein in n, l, m [L]) und `YangBounds.FamEndsatz`, nicht die Aussagen-Datei selbst (gleicher Satzname), wie `Solution327.lean` [L].
3. Kein Inhalt, der von `YangBounds` abhängt.

**Gegenprobe k = 1 (F-25)**, als Lean-Satz in `MatMulRank/FamilyCheck.lean`:

```lean
theorem lower_bound_family_check_k_one (K : Type u) [Field K] :
    35 ≤ MatMulRank.tensorRank K 3 2 7 := by
  have h := lower_bound_family K 1 le_rfl   -- der Satz aus F-24
  norm_num at h                              -- 24 * 1 + 11 = 35, 5 * 1 + 2 = 7
  exact h
```

`lower_bound_family` steht hier für den Namen aus der Aussagen-Datei. Der Satz folgt nur aus dem Endsatz, nicht aus `K327`; er prüft, dass der Endsatz bei k = 1 die bekannte Schranke ergibt (Protokoll, Ziel). Er ist mit `MatMulRank.rank_three_two_seven_eq_35` verträglich, kann ihm also nicht widersprechen; als Gegenprobe gegen einen falschen Wortlaut (etwa vertauschte Faktoren 24/5 oder ein Versatz in k) taugt er trotzdem: Mit einem solchen Fehler würde `norm_num` nicht auf `35 ≤ tensorRank K 3 2 7` führen. `FamilyCheck.lean` importiert `MatMulRank.SolutionFamily`. Ob die Gegenprobe auch in den Axiom-Bericht kommt, entscheidet der Gerüstauftrag; empfohlen: ja, eine Zeile.

Eine zweite, unabhängige Gegenprobe an k = 1 liefert das Tor (Punkt 2): `finrank K (Kpp alg) = 21` für 7/34 aus F-02, `spaces` und `decomposition`, gegen den auf anderem Weg (`shape_e3`, `shape_e2`) bewiesenen Wert. Sie prüft Glied 3 an der einzigen Stelle, an der ein unabhängiger Lean-Wert vorliegt.

---

## 5. Reihenfolge nach dem Tor und Verteilung auf Aufträge

Grundsätze: höchstens 6 Aufträge je Runde, keine Abhängigkeit innerhalb einer Runde (Protokoll Abschnitt 6), jeder Auftrag ändert nur seine Datei aus 3.4 und seinen Bericht; jeder Beweisauftrag darf alle Aussagen des Gerüsts benutzen, auch mit `sorry`. Reihenfolge nach Protokoll (Stufe 8, „Nach dem Tor“): zuerst die Strecke nach K″ (Satz G, (G4′), (G21′), Kern), dann Restfall und V_0, zuletzt der Rahmen. Budget der Stufe: 10 Runden, davon sind 1 und 2 das Tor.

| Runde | Aufträge | Aussagen |
|---|---|---|
| 1, 2 | Tor: (★) F-01, Anwendung F-02 mit Probe, Wegprüfung, dieser Bauplan, Nachrechnung k = 2, Aussagen-Datei und ihr Abgleich | F-01, F-02 |
| 3 | **ein** Gerüstauftrag: alle Dateien aus 3.4, F-03 bis F-21 ohne F-08, F-20 mit `sorry`, F-08, F-20, F-22 bis F-25 bewiesen, `FamDefs.lean` ohne `sorry`, Zeilen im Axiom-Bericht, Bau grün in Actions auf `stufe8`. Daneben unabhängig möglich: was vom Aussagen-Abgleich aus dem Tor noch offen ist | Gerüst |
| 4 | Strecke nach K″: (1) `FamGM` F-13, F-14, F-15; (2) `FamSatzG` F-16; (3) `FamG4` F-17; (4) `FamOperators` F-18; (5) `FamLocal` F-19 | 5 Aufträge, 7 Aussagen |
| 5 | Restfall und V_0 mit ihren Grundlagen: (1) `FamRestfall` F-09, F-10; (2) `FamV0` F-11, F-12; (3) `FamBasics` F-03, F-04; (4) `FamBrent` F-05, F-06; (5) `FamDelta` F-07 | 5 Aufträge, 9 Aussagen |
| 6 | Rahmen: (1) `FamFrame` F-21 | 1 Auftrag |
| 7 bis 9 | Reserve: gemeldete Lücken (Schließen oder Bestätigen in der Folgerunde), gescheiterte Beweise, Wortlautänderungen | – |
| 10 | Schlusslauf auf `stufe8` (Bau, Axiom-Bericht, Zweitlauf, Comparator), danach Bericht | – |

Anmerkungen [E]:

- Die Kernaussagen der Strecke nach K″ sind zum größten Teil Abschriften vorhandener Lean-Beweise mit anderen Zahlen (F-16, F-18, F-19 aus `satzG_G0_G3`, `operators`, `local_contradiction`). Neu zu denken sind nur F-13, F-15 (über δ) und F-17 (kurz).
- Glied 0 (F-03 bis F-07) steht in Runde 5, weil es die Grundlage von Restfall und V_0 ist und nicht zur Strecke nach K″ gehört. Liest der Orchestrator die Reihenfolge nur als Vorrang, passt ein Auftrag aus Runde 5 auf den sechsten Platz von Runde 4 (am besten `FamDelta` F-07, weil F-13, F-15 und F-17 es benutzen); der Plan folgt der strengeren Lesung.
- Liest er „zuletzt der Rahmen“ nur als Vorrang, kann F-21 (klein) schon in Runde 5 auf den sechsten Platz. Nach der strengeren Lesung erst in Runde 6; dann bleiben drei Runden Reserve vor dem Schlusslauf.
- Größe nach Einschätzung (nicht gemessen): groß F-16, F-18, F-19, F-06; mittel F-04, F-05, F-12, F-15; klein F-03, F-07, F-09, F-10, F-11, F-13, F-14, F-17, F-21.
- Jeder Beweisauftrag sollte die Lean-Datei, aus der er abschreibt, ausdrücklich genannt bekommen (Spalte „hängt ab von“), damit er nicht neu herleitet, was schon bewiesen ist.

---

## 6. Empfehlung zu k = 2 als Zwischenziel

**Empfehlung: k = 2 nicht vorziehen.** Das Gerüst wird sofort für allgemeines k gebaut.

Begründung [E]:

1. **Die Familie bringt keinen neuen Schritt gegenüber k = 2.** Jeder Schritt in Abschnitt 1 ist entweder lineare Algebra ohne Zahlen (Glied 0, 3a, 4, 5, 6, 8, 10) oder eine Zählung, deren Zahlen lineare Ausdrücke in k sind (Zahlentafel 1.1). Die Lean-Beweise für 7/34 schließen diese Zählungen mit `omega` (`restfall`, `decomposition`, `condition_D'`, `satzG_G0_G3`, `operators` [L]); `omega` schließt dieselben Ungleichungen mit der Variablen k, solange sie linear bleiben, und das tun sie überall. Ein Zwischenziel mit festen Zahlen spart also keine Mathematik, nur das Wort `k` in den Köpfen.
2. **Es kostet Runden.** Ein Zwischenziel k = 2 hieße ein zweites Gerüst oder ein Umschreiben aller Köpfe danach, mit erneutem Bau und erneuter Prüfung des Endsatzes. Bei 10 Runden, von denen 2 das Tor und 1 das Gerüst brauchen, bleiben nach Abschnitt 5 nur drei Runden Reserve; ein Umweg über k = 2 verbraucht etwa zwei davon.
3. **k = 2 erfüllt das Ziel der Stufe nicht.** Das Ziel ist `lower_bound_family`. Ein Satz `59 ≤ tensorRank K 3 2 12` ist nach Protokoll nur als Zwischenziel zugelassen und beendet die Stufe nicht; was für ihn gebaut wird, müsste danach für k noch einmal gebaut werden.
4. **Das Risiko, gegen das k = 2 schützen würde, ist klein und anders abzufangen.** Denkbar sind Schwierigkeiten mit Typen der Form `Fin (5 * k + 2)` (etwa wenn ein Beweis eine Summe über `Fin 7` ausrechnet). Im Bestand wird an keiner der zu übertragenden Stellen über die Indizes ausgerechnet, nur über Dimensionen (Abschnitt 2). Falls doch: Wortlautänderung auf `{m r}` mit `5 * r = 24 * m + 2` und `7 ≤ m` (3.1), nicht Wechsel zu festen Zahlen.
5. **Eine unabhängige Nachrechnung von k = 2 läuft im Tor schon** (Protokoll, Tor Punkt 4, zweiter Satz). Sie prüft die Zahlen für k = 2 ohne Lean; einen weiteren Gewinn an Sicherheit brächte ein Lean-Zwischenziel nur, wenn die Familie an einer Stelle anders liefe als k = 2, und das schließt die Zahlentafel aus.

Wer eine feste Zahl sehen will, bekommt sie nach dem Endsatz ohne Mehraufwand als Folgerung; das ist nicht Teil des Gerüsts und wird hier nicht vorgeschlagen.

---

## 7. Lücken

**Keine gefunden.** Ich habe jedes Glied aus Abschnitt 1 Schritt für Schritt gegen seine Voraussetzungen nachgerechnet [H], besonders die Stellen, die neu sind oder an denen die Einschätzung selbst um Nachlesen bittet (Einschätzung Abschnitt 9):

- **(★) (Glied 3).** σ, δ, σ ∘ δ = 0, Kern von δ auf J³ und beide Rangsätze; die Voraussetzungen J ⊆ K′ und a_iJ ⊆ K′ sind für jedes skalierte Verfahren Lean-Sätze für allgemeines m, r (`decomp_J_le_Kprime`, `aVec_mul_mem_Kprime` [L]); dim J = m aus `finrank_J` mit (SN1). Die Familienzahl 3(9k + 4) + 3k − 3(5k + 2) = 15k + 6 = 3m und die untere Schranke r − dim K′ = 15k + 6 stimmen.
- **Restfall (Glied 2).** Die Kette der Ungleichungen geht für jedes k ≥ 1 auf; sie braucht dim N ≥ 2 (für `lemma_I`), das gilt wegen dim N = 3k ≥ 3, und Ŝ ≠ 0 (für `lemma_B`), das gilt wegen 3k − 2 ≥ 1. Für k = 0 (m = 2, r = 10) bräche sie (dim N = 0); deshalb ist k ≥ 1 im Wortlaut nötig, und das Ziel verlangt es.
- **V_0 und (KS′) (Glieder 4, 5).** Die Gleichheit f_0(N) = V_0·P_1 braucht `lemma_B` mit der Gleichheit dim Ŝ + 2 = dim N, die der Restfall liefert; (KS′) braucht dim J³_0 = 3m − dim K′, also K′ = J + a_1J + a_2J, also rk L = dim Q aus dem Restfall. Beide Zählungen gehen genau auf (6k + 2 = 9k − (3k − 2)).
- **Θ(δ(h)) und (6a), (6c).** Vorzeichen und ω_12 = a_1c_2 − a_2c_1 nachgerechnet (0-e); 0-d (iv) mit a_0 = 1 deckt c_1, c_2 und ω_12 als (a_ib_k − a_kb_i) ab.
- **(G4′) (Glied 8).** Braucht nur e_z ∈ K^Ω = Θ(J³_0) (G3), (KS′) und f_0(N) = V_0·P_1; die Einelementigkeit der Fasern in Ω wird nirgends gebraucht (weder in Glied 9 noch in Glied 10 [L: `operators` und `local_contradiction` benutzen `satzG_G4` nicht]).
- **(G21′) (Glied 10).** Der Lean-Beweis von `local_contradiction` entnimmt dem Vektor w nur w ∈ J und w·P_2 ⊆ J [L, Zeilen 90, 91, 247 bis 282]; für jedes v ∈ V_0 gilt beides (Glied 4 (4b)). `IsW` geht sonst nur über `satzG_G0_G3` und `operators` ein, deren Beweise `IsW` nur an `satzG_GM` weiterreichen [L, `K327SatzG.lean` Zeile 114, `K327Operators.lean` Zeile 216]; an diese Stelle tritt Glied 6.
- **Satz G und Operatoren (Glieder 7, 9).** Die Zählungen mit 15k + 6, 9k + 4, 18k + 8, 6k + 2 gehen auf, und |Y| = 2·dim K″|_Y gilt (Voraussetzung von `split_operators`).
- **Rahmen (Glied 1).** Keine Nullform für jedes k (120k + 50 > 120k + 45); `frame` benutzt sonst nur allgemeine Sätze.
- **Endsatz.** `yang_n3_infinite` braucht m ≥ 2; 24m + 2 ≤ 5r′ gibt r′ ≥ 24k + 10 genau, weil 24m + 2 = 5(24k + 10).

**Hinweise ohne Lückencharakter** (Lesarten und Formulierung, keine mathematischen Befunde):

1. **Strenge Lesart „Dateien der Einreichungen bleiben unverändert“.** Ich zähle die `K327*.lean`-Dateien dazu, weil `MatMulRank/Solution327.lean` von ihnen abhängt (Abschnitt 2, Hinweis 3). Folge: Die Übertragungen sind neue Sätze in neuen Dateien, teils als Abschrift. Liest der Orchestrator die Regel nur für die in `comparator327.json` genannten Module, könnten die 7/34-Sätze in `K327*.lean` auf `{m r}` verallgemeinert werden; das spart Abschriften, ändert aber die Grundlage des Eintrags zu 3×2×7. Ich empfehle die strenge Lesart (nach der Regel zu Auslegungsfragen).
2. **Wortlaut von (★).** F-01 und F-02 nehmen den Wortlaut, der nach dem Tor auf `stufe8` liegt. Ändert der Tor-Auftrag die Form (etwa `Submodule.map` statt einer anderen Schreibweise), muss F-02 die Form aus Glied 3 (3b) mit `f0N` liefern oder der Gerüstauftrag eine Brücke schreiben. Der Inhalt darf nicht schwächer werden.
3. **V_0 in der J-Fassung.** `V0 alg` ist ohne Ŝ erklärt (3.2). Dass es f_0(Ŝ) ist (F-04), braucht nur Glied 2 (dim V_0) und Glied 4; der Kern benutzt Ŝ sonst nicht.
4. **Subtraktion in ℕ.** dim Ŝ = 3k − 2 wird als `finrank … + 2 = 3 * k` geschrieben, damit `omega` und `simp` nicht an der abgeschnittenen Subtraktion hängen.

Wird beim Gerüst oder in einem Beweis doch ein Schritt gefunden, der nicht folgt, gilt die Regel des Protokolls: Meldung mit Begründung in einer Datei, Schließen oder Bestätigen in der nächsten Runde.

---

## 8. Dateien und Verbrauch

- Diese Datei: `lean/prosa/s8_familie_bauplan.md`. Keine andere Datei geändert.
- Subagenten: keine. Fremdmodell-Anfragen: keine. Keine Rechnung mit einem Programm, kein Lean-Bau.
- Dauer: aus den Git-Zeitstempeln des Zweigs `claude/project-thread-hxr7dh`.
