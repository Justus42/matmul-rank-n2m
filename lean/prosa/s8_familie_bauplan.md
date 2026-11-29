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
