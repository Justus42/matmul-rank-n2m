# Bauplan: R(⟨3,2,8⟩) = 40 in Lean (S12-01)

> **Hinweis vorab.** Diese Datei setzt keinen Status und enthält kein Prüfurteil. Die Antwort von GPT 6.2 Sol und die Nachrechnung von Hand unter `erkundung/astra-erweiterung-4/` sind ungeprüft und gelten hier nicht als gegeben, ebenso die Texte unter `erkundung/astra-erweiterung/`, `erkundung/astra-erweiterung-3/` und `erkundung/gemini-frage/`. Ich habe nur die beiden Dateien unter `erkundung/astra-erweiterung-4/openrouter/antwort-sol.md` und `erkundung/astra-erweiterung-4/nachrechnung.md` gelesen, als Quelle des Wegs. Jeder Schritt unten ist entweder durch einen Lean-Satz auf `stufe12` gedeckt (Kennzeichen [L]) oder in diesem Auftrag Schritt für Schritt von Hand nachgerechnet (Kennzeichen [H]); Abschnitt 8 ordnet jeden Schritt zu. Nachrechnen von Hand ist keine Prüfung nach Abschnitt 5 des Protokolls. In diesem Auftrag entsteht kein Lean, keine Lean-Datei wird geändert, es wurde nichts gebaut. Den Status setzt nur der Orchestrator.

- Auftrag: S12-01, Stufe 12, Runde 1, Punkt 1 des Tors. Rolle: Formalisierer (Bauplan).
- Grundlage: `PROTOKOLL.md` Version 0.14 (Abschnitt 3, Stufe 12, dazu die Regeln der Stufen 6, 8 und 11, Abschnitt 6), Lean-Bestand auf `stufe12` bei `47f56d7` (gleich `main` bei `47f56d7`).
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitte 2, 3 (Stufen 6, 8, 11, 12), 4, 5, 6; `STATUS.md`; `LOG.md` (Einträge vom 30.11.2026 ab der Freigabe zu B-037); `versuche/README.md` und die Dateiliste von `versuche/` (keine Datei zu ⟨3,2,8⟩, zu den Stufen 8 bis 12 oder zum Raum D); `lean/prosa/s11_familie3_bauplan.md` ganz (Muster), `lean/prosa/s11_wegpruefung_vorlage.md` Abschnitte 1 und 2 (Muster); `erkundung/astra-erweiterung-4/auftrag.md`, `openrouter/antwort-sol.md`, `nachrechnung.md` ganz. Aus `lean/`: `MatMulRank/Challenge327.lean`, `MatMulRank/Solution327.lean`, `comparator327.json`; in `YangBounds/` ganz `Fam3K3.lean`, `Fam3K2.lean`, `FamFrame.lean`, `FamDelta.lean` (Satz `delta_props`), `Fam3Endsatz.lean`; die Satzköpfe in `Fam3Frame.lean`, `Fam3Restfall.lean`, `Fam3J30.lean`, `Fam3Spaces.lean`, `Fam3Kpp.lean`, `Fam3K1.lean`, `Fam3SatzK.lean`, `Fam3Kern.lean`, `FamBasics.lean` (`scaled_basics_gen`, `spaces_gen`), `FamBrent.lean` (`brent_groups_gen`, `decomp_gen`), `FamV0.lean` (ab Zeile 20, mit den Beweisen von `V0_fam` und `KS'_fam`), `K327Defs.lean` (Zeilen 40 bis 230), `FamDefs.lean`, `S8KppAnwendung.lean`, `K327Restfall.lean` (`restfall_Ssub_add_two_le`), `K327LemmaA.lean` (`lemmaA_with_factor`), `K327APoints.lean` (`apoints_point_iff`, `apoint_change`), `K327PairForms.lean` (`pair_forms`), `K327Scale.lean` (`scale_props`), `K327Fibers.lean` (`fiber_decomposition`), `K327Decomp.lean` (`decomp_W_Theta_eq_zero`), `K327Endsatz.lean`, `YangN3Teil2.lean` (`changeBasis`, `matS`, `matT`, `rowT`, `IsNonzeroPolyFun`, `detT_isNonzeroPolyFun`), `YangN3Teil3.lean` (`lemma_B`), `YangN3.lean` (`yang_n3_infinite`), `YangN3Teil1.lean` (`le_tensorRank_of_infinite`), `Upper3x2x7.lean` (Kopf und Satznamen); `lean/Axioms.lean` (Zeilen zu Stufe 11), die Zweig-Filter der Workflows; `verfahren/` (Dateiliste).
- Nicht gelesen: `erkundung/astra-erweiterung/`, `erkundung/astra-erweiterung-3/`, `erkundung/gemini-frage/`, `lean/prosa/s5_327_kette.md`, `archiv/`, `pruefvermerke/`.
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt vier Einzeleinträge (`lean-upper-3x2x6`, `hk-verfahren-a10`, `verfahren-datenformat`, `git-regeln`). Benutzt habe ich daraus nichts; die Technik `decide +kernel` für Glied 7 steht in `Upper3x2x7.lean` selbst.
- Keine Subagenten, kein Fremdmodell, keine Rechnung mit einem Programm, kein Lean-Bau.

**Kennzeichen:** **[L]** aus einer Lean-Datei auf `stufe12` bei `47f56d7` abgelesen (Wortlaut, nicht gebaut); **[H]** in diesem Auftrag von Hand nachgerechnet (ungeprüft); **[E]** Abwägung dieses Auftrags.

---

## 0. Übersicht

**Der Weg in fünf Sätzen.** Aus Stufe 11 liegt in Lean vor: Rahmen, Restfälle, dim K″ = dim K′ + dim J³_0 und die Sätze (K1), (K2), (K3), (K); für m = 8, r = 39 bleiben danach dim V_0 = 0 mit |Y| = 30 und dim V_0 = 2 mit |Y| ∈ {28, 29} (Glied 1). Für jedes Verfahren mit (SC) gelten die Bausteine (D1) bis (D4) über den Raum D ⊆ K′ × K′ und die Abbildungen F_λ (Glied 2); aus ihnen folgen (E0) und (E1), die die beiden Nebenfälle schließen (Glieder 3 und 4). Im Hauptfall |Y| = 28 erzwingt die Gleichheit in (K2), dass D = U × U mit dim U = 1 ist, jede Faser in Ω ein Element hat und ein Erzeuger von U auf Ω nirgends verschwindet; mit (FB) wird daraus ein Büschel X·R − S vom Rang ≤ 1 für elf Werte von X, und das widerspricht dim V_0 = 2 (Glied 5). Die Eigenschaft (FB), b_0 ist auf Ω an verschiedenen a-Punkten verschieden, kommt aus einem stärkeren Rahmen (5R) statt aus einem zweiten Basiswechsel. Mit Yangs Schranke folgt 40 ≤ R_K(⟨3,2,8⟩) über jedem Körper (Glied 6), mit dem Verfahren von Hopcroft und Kerr R_K(⟨3,2,8⟩) ≤ 40 (Glied 7).

**Ergebnis des Bauplans in Zahlen.**

- Vorgeschlagene Aussagen des Gerüsts: **35** (L-01 bis L-35, Abschnitt 11), dazu eine Datei mit neuen Definitionen. Davon **8 im Tor** (L-01 bis L-08: (D1) bis (D4), (E0), Nebenfall dim V_0 = 0, (E1), Nebenfall |Y| = 29), **20 mit `sorry`** im Gerüst (L-09 bis L-27 und L-32), **7 Zusammensetzungen** ohne eigenes `sorry` (L-28 bis L-31, L-33 bis L-35).
- Lean-Gegenstück: Keine der 35 Aussagen steht als Satz auf `stufe12`. Bei 16 überträgt sich ein vorhandener Lean-Beweis oder Beweisteil (Abschnitt 10), **19 fehlen** ganz.
- Wortlaut für Punkt 3 des Tors: Abschnitt 9. Abweichungen vom Protokoll nur in der Form oder zur stärkeren Seite (9.4).
- **Basiswechsel ersetzt** durch den stärkeren Rahmen (5R) (Begründung 6.4).
- Zuschnitt von Runde 2 [E]: **drei** unabhängige Aufträge für Punkt 3 (Abschnitt 15.2): (A) Definitionen und (D1) bis (D4); (B) (E0) und Nebenfall dim V_0 = 0; (C) (E1) und Nebenfall |Y| = 29. (B) und (C) formulieren ihre Sätze nur mit vorhandenen Definitionen und bauen die Teile von D, die sie brauchen, im Beweis selbst.
- Lücken im Sinn des Protokolls: **keine gefunden** (Abschnitt 17).

---

## 1. Zahlen und Bezeichnungen

### 1.1 Zahlen

m = 8, r = 39. 24m + 2 = 194, 5r = 195, 5·38 = 190; also ist 39 = ⌈194/5⌉ Yangs Schranke, und Länge 38 ist ausgeschlossen. dim K′ = r − 3m = 15, 12m = 96, 2·dim K′ = 30. Obere Schranke nach Hopcroft und Kerr: ⌈(3·3·8 + 8)/2⌉ = 40 = 15 + 25 (⟨3,2,3⟩ mit 15 und ⟨3,2,5⟩ mit 25 nebeneinander).

Die Restfälle aus Stufe 11 mit k = 1 (`lean/prosa/s11_familie3_bauplan.md`, Abschnitt 1.4 und 13.2) [L]:

| Fall | rk L | rk H | dim D_N | dim V_0 | dim J³_0 | dim K″ |
|---|---|---|---|---|---|---|
| 1 | 6 | 4 | 4 | 2 | 10 | 25 |
| 2a | 7 | 5 | 3 | 0 | 9 | 24 |
| 2b | 7 | 5 | 3 | 1 | 9 | 24 |

### 1.2 Verfahren und Bedingungen

Wie `lean/prosa/s11_familie3_bauplan.md`, Abschnitt 1.2: Verfahren der Länge r für ⟨3,2,m⟩ über K, (SC), (SN1), (SN2), (FE). Neu:

- **(FB)** Für alle t, t′ ∈ Ω mit ξ(t) ≠ ξ(t′) ist b_0(t) ≠ b_0(t′).

### 1.3 Bezeichnungen

Alle Bezeichnungen aus `lean/prosa/s11_familie3_bauplan.md`, Abschnitt 1.3 (a_i, b_i, c_i, p_k, q_k, W, K′, J, j_y, π, κ, K″, D_N, V_0, J³_0, Θ, Y, Ω, ξ(t), T_ξ, χ_ξ, K^X, 𝒜-Modul, L, H, N, Ŝ, Q) gelten unverändert, mit denselben Lean-Gegenstücken [L]. Für eine Faser T schreibe ich χ_T statt χ_ξ. Neu:

| Zeichen | Bedeutung | Lean |
|---|---|---|
| ω_12 | a_1·b_2 − a_2·b_1 | `Fam.omega12` [L] |
| δ | (K^r)³ → (K^r)³, (h_0, h_1, h_2) ↦ (a_1h_0 + a_2h_1, −h_0 + a_2h_2, −h_1 − a_1h_2) | `Fam.delta` [L] |
| D_N³ | Tripel mit Komponenten in D_N | `cube (f0N alg)` [L] |
| λ, ℓ, c | λ = (λ_1, λ_2) ∈ K²; ℓ = ℓ_λ := λ_1a_1 + λ_2a_2; c = c_λ := λ_1c_1 + λ_2c_2. Es ist ℓ·b_0 + c = λ_1b_1 + λ_2b_2 | neu: `R328.lVec`, `R328.cLam` |
| G | G : K^r × K^r → K^r, G(u, s) := b_0·u − s | neu: `R328.Gmap` |
| D | {(u, s) ∈ K′ × K′ : G(u, s) verschwindet auf Y} | neu: `R328.Dsp`; im Beweis von `Fam3.k3` als `E ⊓ LinearMap.ker Ψg` |
| F_λ | für h ∈ D_N: F_λ(h) := (π(ℓh) − ℓ·π(h) + c·h, b_0·π(ℓh) − (ℓ·b_0 + c)·π(h)); erklärt, weil h ∈ J und ℓh ∈ J | neu: `R328.Fl`; π auf J ist `Fam3.piJ` [L] |
| U | K′ ∩ K^Ω | neu: `R328.Usp` |
| Z | Θ(J³_0) | `(J30 alg).map (Theta alg)` [L] |
| e_z | Einheitsvektor an der Stelle z | `Pi.single z 1` |

Für eine Faser T in Ω schreibe ich a_i(T), b_0(T), c_i(T), ω_12(T) für die dort konstanten Werte (Schritt 5.1).

---

## 2. Vorausgesetzte Grundtatsachen

(T1) bis (T14) wie in `lean/prosa/s11_familie3_bauplan.md`, Abschnitt 2, mit denselben Lean-Gegenstücken [L]; die Dateien sind seither unverändert (Stand `47f56d7`). Wortlaut der hier gebrauchten:

| Nr. | Wortlaut | Lean |
|---|---|---|
| (T1) | Unter (SC): a_0 = 1, c_0 = 0, (SN1); jedes rk α_t ist 1 oder 2; rk α_t = 1 genau dann, wenn c_1(t) = c_2(t) = 0 | `Fam.scaled_basics_gen`, `Fam.basics_aVec_zero` |
| (T3) | Die q_k sind linear unabhängig, dim J = m; dim K′ = r − 3m | `S8.qVec_linearIndependent`, `S8.finrank_Jspace`, `K327.decomp_finrank_Kprime` |
| (T4) | Unter (SC): J ⊆ K′, a_i·J ⊆ K′ | `Fam.brent_groups_gen` (Teile 1, 6) |
| (T5) | Unter (SC), für j ∈ J: b_i·π(j) ∈ K′, κ(j) ∈ K′, für i = 1, 2: c_i·j − a_i·κ(j) ∈ K′ | `Fam.brent_groups_gen` (Teile 7, 8, 10) |
| (T6) | K′ + span{b_i·q_k} = K^r | `Fam.brent_groups_gen` (Teil 5) |
| (T7) | Sind j_0, j_1, j_2 ∈ J und Θ(j) ∈ K′, dann j = 0 | `K327.decomp_W_Theta_eq_zero` |
| (T8) | Unter (SC): K^r = K″ + b_0·K′ | `Fam.decomp_gen` (Teil 1) |
| (T10) | Für jeden 𝒜-Modul X: χ_T·X = X ∩ K^T ⊆ X für jede Faser T, und dim X = Σ_T dim(X ∩ K^T) | `K327.fiber_decomposition` |
| (T13) | Yang über unendlichen Körpern: 24m + 2 ≤ 5r | `YangN3.yang_n3_infinite` |
| (T14) | Untere Schranken über allen unendlichen Körpern gelten über jedem Körper | `le_tensorRank_of_infinite` (`YangN3Teil1.lean`) |

Neu:

| Nr. | Wortlaut | Lean |
|---|---|---|
| (T15) | Unter (SC) und (SN2): Für v ∈ J, v ≠ 0, sind v, a_1·v, a_2·v linear unabhängig. Allgemeiner: Für einen Unterraum X ⊆ J, X ≠ 0, ist dim X + 2 ≤ dim(X + a_1·X + a_2·X) | [L] `YangN3Teil3.lemma_B` mit `Fam.spaces_gen` (wie im Beweis von `Fam.V0_fam`); die erste Fassung [H]: v = f_0(x) für die Matrix x mit erster Zeile 0 und zweiter Zeile y (v = j_y), und f_i(x) = a_i·v nach (T1) |
| (T16) | Für h ∈ (K^r)³: δ(h)_0 + a_1δ(h)_1 + a_2δ(h)_2 = 0; Θ(δ(h)) = −(c_1h_0 + c_2h_1 + ω_12h_2); δ(h) = 0 genau dann, wenn h_0 = a_2h_2 und h_1 = −a_1h_2; δ(D_N³) ⊆ J³ | `Fam.delta_props` |
| (T17) | Unter (SC): Θ(j) = c_1·j_1 + c_2·j_2 für j ∈ J³_0 | `Fam.decomp_gen` (Teil 3) |

---

## 3. Glied 1 (aus Stufe 11)

**Wortlaut.** Sei K ein Körper, m = 8, r = 39.

(1a) Rahmen: Ist K unendlich und V ein Verfahren der Länge r für ⟨3,2,m⟩ (beliebige m, r) ohne Nullform, dann gibt es eines derselben Länge mit (SC), (SN2), (FE).
(1b) Ist K unendlich, dann hat kein Verfahren der Länge 39 für ⟨3,2,8⟩ über K eine Nullform.
(1c) = (V1) (Abschnitt 6.0): Für V der Länge 39 für ⟨3,2,8⟩ mit (SC) und (SN2) ist dim K′ = 15 und dim K″ = dim K′ + dim J³_0, und es gilt Fall 1 (dim D_N = 4, dim V_0 = 2, dim J³_0 = 10) oder Fall 2 (dim D_N = 3, dim V_0 ≤ 1, dim J³_0 = 9).
(1d) (K1), (K2), (K3) und (K) für alle m, r in der Fassung von `lean/prosa/s11_familie3_bauplan.md`, Abschnitt 6.2; (K1) und (K2) sind (V2) und (V3).
(1e) Für V wie in (1c) mit (FE): K″ ist ein 𝒜-Modul, 78 ≤ 2·dim K″ + |Y| und dim V_0 + 2·|Y| ≤ 60.
(1f) Für V wie in (1e) gilt genau eines: (i) dim V_0 = 0, |Y| = 30 (Fall 2a); (ii) dim V_0 = 2, |Y| ∈ {28, 29} (Fall 1). Der Fall dim V_0 = 1 ist durch (K) ausgeschlossen.

**Beweis.** (1a) `Fam.frame_gen` [L]. (1b) `Fam3.no_zero_forms_fam3` mit k = 1 [L] (dort ohne Bedingung an k; 5·1 + 3 = 8, 24·1 + 15 = 39). (1c) `Fam3.spaces_fam3` und `Fam3.kpp_fam3` mit k = 1 [L]: dim K′ = 9 + 6 = 15; Fall 1: dim f_0(N) = 4, dim V_0 + 1 = 3, dim J³_0 = 10; Fall 2: dim f_0(N) = 3, dim V_0 + 3 = 3 oder dim V_0 + 2 = 3, dim J³_0 = 9. (1d) `Fam3.k1`, `Fam3.k2`, `Fam3.k3`, `Fam3.satzK` [L]. (1e) (K1) Teil 4 mit (1c), dann (K2) und (K3) mit dim K′ = 15 [L]. (1f) [H]: Fall 2 (dim K″ = 24): (K2) gibt |Y| ≥ 30, (K3) gibt dim V_0 + 2|Y| ≤ 60, also dim V_0 = 0 und |Y| = 30; dim V_0 = 1 gäbe 1 + 60 ≤ 60. (Ebenso (K): 1 + 96 ≤ 96 ist falsch.) Fall 1 (dim K″ = 25, dim V_0 = 2): (K2) gibt |Y| ≥ 28, (K3) gibt 2 + 2|Y| ≤ 60, also |Y| ≤ 29.

---

## 4. Glied 2: die Bausteine (D1) bis (D4)

**Wortlaut.** Sei K ein Körper, m, r beliebig und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K mit (SC). Bezeichnungen ℓ, c, G, D, F_λ aus Abschnitt 1.3.

- (D1) dim D = 2·dim K′ − |Y|.
- (D2) Für h ∈ D_N und λ ∈ K² liegt F_λ(h) in D, und für F_λ(h) = (u, s) ist b_0·u − s = c·(π(h) + b_0·h).
- (D3) Für λ ∈ K² und h ∈ D_N mit ℓ·h ∈ D_N (insbesondere für h ∈ V_0) ist c²·h = c·u + ℓ·g − g′, mit (u, s) = F_λ(h), g = b_0·u − s und g′ = G(F_λ(ℓ·h)).
- (D4) Für λ ≠ 0 ist die Multiplikation mit c auf D_N injektiv, ebenso die Multiplikation mit c².

Das Protokoll verlangt (D3) für v ∈ V_0 und (D4) für c. Die Fassung hier ist an beiden Stellen stärker; Grund in 9.4.

**Beweis.**

(D1.1) [H, Beweis in Lean vorhanden] Ψ : K′ × K′ → K^Y, Ψ(u, s) := G(u, s)|_Y, ist surjektiv: Das Bild enthält Ψ(0, −s) = s|_Y für s ∈ K′, und für i ∈ {0, 1, 2} und jedes k ist a_i·q_k ∈ K′ (T4), also enthält es (b_0·a_i·q_k)|_Y = (b_i·q_k)|_Y, weil auf Y c_1 = c_2 = 0 (T1) und damit b_i = a_i·b_0 ist (für i = 0 wegen a_0 = 1). Also enthält das Bild (K′ + span{b_i·q_k})|_Y = K^Y (T6). D ist der Kern von Ψ; der Rangsatz gibt dim D = 2·dim K′ − |Y|. Das ist Schritt (6.1), (6.2) im Beweis von (K3) und steht in Lean im Beweis von `Fam3.k3` (`hrange`, `hrangeg`, `hsup`, `hD`).

(D2.1) [H] Für h ∈ D_N ist h ∈ J und a_i·h ∈ J, also ℓ·h ∈ J; F_λ(h) ist erklärt und linear in h.
(D2.2) [H] Mit π(j) = κ(j) + b_0·j: u = π(ℓh) − ℓπ(h) + ch = κ(ℓh) + b_0ℓh − ℓκ(h) − ℓb_0h + ch = κ(ℓh) + λ_1(c_1h − a_1κ(h)) + λ_2(c_2h − a_2κ(h)) ∈ K′ nach (T5).
(D2.3) [H] Wegen ℓ·b_0 + c = λ_1b_1 + λ_2b_2 ist s = b_0·π(ℓh) − λ_1·b_1·π(h) − λ_2·b_2·π(h) ∈ K′ nach (T5).
(D2.4) [H] b_0u − s = b_0π(ℓh) − b_0ℓπ(h) + b_0ch − b_0π(ℓh) + (ℓb_0 + c)π(h) = c·π(h) + c·b_0·h. Auf Y ist c = 0 (T1), also verschwindet b_0u − s auf Y, und F_λ(h) ∈ D.

(D3.1) [H] Sei w := ℓ·h ∈ D_N. Dann ist π(ℓh) = π(w), und nach (D2.4) g = c·π(h) + c·b_0·h, g′ = c·π(w) + c·b_0·w. Es folgt
 c·u + ℓ·g − g′ = c·π(w) − cℓπ(h) + c²h + cℓπ(h) + cℓb_0h − cπ(w) − cb_0ℓh = c²·h.
Gebraucht wird nur w ∈ D_N (damit F_λ(w) erklärt ist), weder (SC) noch h ∈ V_0. Für h ∈ V_0 ist a_1h, a_2h ∈ D_N, also w ∈ D_N.

(D4.1) [H] Sei λ ≠ 0, h ∈ D_N, c·h = 0. Das Tripel (ℓh, −λ_1h, −λ_2h) liegt in J³, und Θ davon ist b_0ℓh − λ_1b_1h − λ_2b_2h = −(λ_1(b_1 − a_1b_0) + λ_2(b_2 − a_2b_0))·h = −c·h = 0 ∈ K′. Nach (T7) ist λ_1h = λ_2h = 0, also h = 0.
(D4.2) [H] Ist c²·h = 0, dann ist für jedes t (c(t)h(t))² = h(t)·c(t)²h(t) = 0, also c(t)h(t) = 0 (K ist nullteilerfrei), also c·h = 0 und h = 0 nach (D4.1).

In Lean steht (D2) bis (D4) für λ = (1, 0) schon im Beweis von `Fam3.k3` (`piJ_u_mem`, `piJ_s_mem`, `hF1Ψ`, `hc2`, `hcv`, Schritt (6.6)); die Fassung für allgemeines λ ist dieselbe Rechnung mit c_λ und ℓ_λ statt c_1 und a_1.

---

## 5. Glied 3 (E0), Glied 4 (E1) und die beiden Nebenfälle

### 5.1 (E0)

**Wortlaut.** Sei K ein Körper, m, r beliebig und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K mit (SC). Ist |Y| = 2·dim K′, dann ist 3·dim D_N ≤ m.

**Beweis.** [H]
(E0.1) Nach (D1) ist dim D = 0, also D = 0, und nach (D2) ist F_λ(h) = 0 für alle h ∈ D_N und λ ∈ K².
(E0.2) Für h ∈ D_N und i = 1, 2 gibt (D2) mit λ = e_i: c_i·(π(h) + b_0·h) = G(F_{e_i}(h)) = 0. Für t ∈ Ω ist (c_1(t), c_2(t)) ≠ (0, 0) (T1), also π(h)(t) = −b_0(t)·h(t) für alle t ∈ Ω.
(E0.3) Sei (h_0, h_1, h_2) ∈ D_N³ mit h_0 + a_1h_1 + a_2h_2 = 0. Die erste Komponente von F_{e_1}(h_1) und von F_{e_2}(h_2) ist null: π(a_1h_1) − a_1π(h_1) + c_1h_1 = 0 und π(a_2h_2) − a_2π(h_2) + c_2h_2 = 0. Addition und π(a_1h_1 + a_2h_2) = π(−h_0) = −π(h_0) (π ist linear auf J, a_ih_i ∈ J) geben c_1h_1 + c_2h_2 = π(h_0) + a_1π(h_1) + a_2π(h_2). Auf Ω ist die rechte Seite nach (E0.2) gleich −b_0·(h_0 + a_1h_1 + a_2h_2) = 0; auf Y ist die linke Seite null (T1). Also c_1h_1 + c_2h_2 = 0. Nach (T17) ist das Θ(h_0, h_1, h_2), und (T7) gibt h_0 = h_1 = h_2 = 0.
(E0.4) Die Abbildung σ : D_N³ → K^r, (h_0, h_1, h_2) ↦ h_0 + a_1h_1 + a_2h_2, hat Bild in J (D_N ⊆ J, a_i·D_N ⊆ J) und ist nach (E0.3) injektiv. Also 3·dim D_N ≤ dim J = m (T3).

### 5.2 (E1)

**Wortlaut.** Sei K ein Körper, m, r beliebig und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K mit (SC). Ist |Y| + 1 = 2·dim K′, dann ist dim V_0 ≤ 1.

**Beweis.** [H] Nach (D1) ist dim D = 1.
(E1.1) *Fall A: G verschwindet auf D.* Sei λ = (1, 0), also c = c_1, ℓ = a_1. Die Abbildung V_0 → D, v ↦ F_λ(v), ist linear (D2). Ist F_λ(v) = 0, dann ist u = 0 und g = 0, und g′ = G(F_λ(a_1v)) = 0, weil G auf D verschwindet; (D3) gibt c_1²·v = 0, (D4) v = 0. Die Abbildung ist also injektiv, und dim V_0 ≤ dim D = 1.
(E1.2) *Fall B: Es gibt d ∈ D und einen Index z mit G(d)(z) ≠ 0.* Dann ist d ≠ 0, also D = K·d, und z ∉ Y (G(d) verschwindet auf Y), also z ∈ Ω und (c_1(z), c_2(z)) ≠ (0, 0) (T1). Setze λ := (c_2(z), −c_1(z)) ≠ 0; dann ist c(z) = c_2(z)c_1(z) − c_1(z)c_2(z) = 0. Für h ∈ D_N ist F_λ(h) = μ·d mit μ ∈ K (D2), und an der Stelle z gibt (D2) μ·G(d)(z) = c(z)·(π(h) + b_0h)(z) = 0, also μ = 0 und F_λ(h) = 0.
(E1.3) Im Fall B ist für v ∈ V_0 (v, a_1v, a_2v ∈ D_N, also ℓv ∈ D_N) F_λ(v) = F_λ(ℓv) = 0; (D3) gibt c²·v = 0, (D4) v = 0. Also V_0 = 0. In beiden Fällen ist dim V_0 ≤ 1.

### 5.3 Ausschluss der beiden Nebenfälle für m = 8, r = 39

**Wortlaut.** Sei K ein Körper und V ein Verfahren der Länge 39 für ⟨3,2,8⟩ über K mit (SC), (SN2) und (FE).
(N0) Es ist dim V_0 ≠ 0.
(N1) Es ist |Y| ≠ 29.

**Beweis.** [H]
(N0.1) Sei dim V_0 = 0. Nach (1c) gilt dann Fall 2 (im Fall 1 ist dim V_0 = 2): dim K′ = 15, dim D_N = 3, dim K″ = 24. Nach (1e) ist 78 ≤ 48 + |Y| und 2|Y| ≤ 60, also |Y| = 30 = 2·dim K′. (E0) gibt 9 = 3·dim D_N ≤ 8. Widerspruch.
(N1.1) Sei |Y| = 29. Im Fall 2 (dim K″ = 24) gibt (1e) 78 ≤ 48 + 29 = 77. Widerspruch. Im Fall 1 ist dim V_0 = 2 und |Y| + 1 = 30 = 2·dim K′; (E1) gibt dim V_0 ≤ 1. Widerspruch.

---

## 6. Glied 5: Hauptfall |Y| = 28

Die Abschnitte 6.1 bis 6.3 übernimmt `lean/prosa/s12_wegpruefung_vorlage.md` wortgleich. Sie enthalten keine Lean-Namen und keine Kennzeichen; die Zuordnung der Schritte zu Lean oder Handrechnung steht in Abschnitt 8.

### 6.0 Was Glied 5 aus den Gliedern 1 und 2 benutzt

Diese Liste steht in der Vorlage als vorausgesetzt. (V1) ist (1c), (V2) ist (K1) aus (1d), (V3) ist (K2) aus (1d), (R) ist der Beweisgang von (1a) mit einem zusätzlichen Faktor (Abschnitt 8), (D1) bis (D4) sind Glied 2.

- **(V1)** Sei K ein Körper und V ein Verfahren der Länge 39 für ⟨3,2,8⟩ über K mit (SC) und (SN2). Dann ist dim K′ = 15 und dim K″ = dim K′ + dim J³_0, und es gilt einer der beiden Fälle
 Fall 1: dim D_N = 4, dim V_0 = 2, dim J³_0 = 10;
 Fall 2: dim D_N = 3, dim V_0 ≤ 1, dim J³_0 = 9.
- **(V2)** Für jedes Verfahren mit (SC), alle m, r: Θ(J³_0) ⊆ K″, Θ ist auf J³_0 injektiv, und Θ(J³_0) ∩ K′ = 0. Ist dim K″ = dim K′ + dim J³_0, dann ist K″ ein 𝒜-Modul.
- **(V3)** Für jedes Verfahren mit (SC) und (FE), dessen K″ ein 𝒜-Modul ist, alle m, r: 2r ≤ 2·dim K″ + |Y|.
- **(R)** Sei K ein unendlicher Körper, m, r beliebig, und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K, in dem keine Form α_t null ist. Für S ∈ GL_3(K) und T ∈ GL_2(K) sei V_{S,T} das Verfahren mit den Formen α′_t(A) := α_t(S·A·T) (die β_t und C_t passend umgerechnet). Ist g eine Polynomfunktion in den 13 Einträgen von (S, T), die nicht überall verschwindet, dann gibt es S, T mit det S ≠ 0, det T ≠ 0 und g(S, T) ≠ 0, für die gilt: α′_t(e_{00}) ≠ 0 für alle t, und das auf (SC) skalierte Verfahren (Formen α′_t/α′_t(e_{00}), Ausgaben α′_t(e_{00})·C′_t) hat (SC), (SN2) und (FE). Die Ränge der Formen sind dabei die von V.
- **(D1)** bis **(D4)**, für jedes Verfahren mit (SC) und alle m, r (Bezeichnungen ℓ, c, G, D, F_λ aus Abschnitt 1):
 (D1) dim D = 2·dim K′ − |Y|.
 (D2) Für h ∈ D_N und λ ∈ K² liegt F_λ(h) in D, und G(F_λ(h)) = c·(π(h) + b_0·h).
 (D3) Für λ ∈ K² und h ∈ D_N mit ℓ·h ∈ D_N (insbesondere für h ∈ V_0) ist c²·h = c·u + ℓ·G(F_λ(h)) − G(F_λ(ℓ·h)), wobei (u, s) = F_λ(h).
 (D4) Ist λ ≠ 0, h ∈ D_N und c·h = 0 oder c²·h = 0, dann ist h = 0.

### 6.1 Wortlaut von Glied 5

**(FB)** Ein Verfahren hat die Eigenschaft (FB), wenn für alle t, t′ ∈ Ω mit ξ(t) ≠ ξ(t′) gilt: b_0(t) ≠ b_0(t′).

**(5R) Rahmen mit getrennten Werten von b_0.** Sei K ein unendlicher Körper, m, r beliebig, und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K, in dem keine Form α_t null ist. Dann gibt es ein Verfahren derselben Länge für ⟨3,2,m⟩ über K mit (SC), (SN2), (FE) und (FB).

**(5H) Hauptfall.** Sei K ein Körper und V ein Verfahren der Länge 39 für ⟨3,2,8⟩ über K mit (SC), (SN2), (FE) und (FB). Dann ist |Y| ≠ 28.

### 6.2 Beweis von (5R)

(5R.1) *Hilfssatz.* Seien M, M′ ∈ K^{3×2} vom Rang 2, und es gebe kein μ ∈ K mit M′ = μ·M. Dann gibt es s ∈ K³, für das die Zeilen s^⊤M und s^⊤M′ ∈ K^{1×2} linear unabhängig sind.
Beweis. Setze φ(s) := s^⊤M und ψ(s) := s^⊤M′. Beide Abbildungen K³ → K^{1×2} sind linear und haben Rang 2, also ist ker φ eine Gerade K·k_0. Angenommen, φ(s) und ψ(s) sind für jedes s linear abhängig. Für s ∉ ker φ gibt es dann genau ein λ(s) ∈ K mit ψ(s) = λ(s)·φ(s). Wähle s_1, s_2 mit φ(s_1), φ(s_2) linear unabhängig. Dann ist φ(s_1 + s_2) ≠ 0, und λ(s_1 + s_2)·(φ(s_1) + φ(s_2)) = ψ(s_1 + s_2) = λ(s_1)·φ(s_1) + λ(s_2)·φ(s_2); Koeffizientenvergleich gibt λ(s_1) = λ(s_2) =: λ. Dasselbe für das Paar (s_1 + k_0, s_2), dessen φ-Bilder φ(s_1), φ(s_2) sind, gibt λ(s_1 + k_0) = λ(s_2) = λ, also ψ(s_1 + k_0) = λ·φ(s_1) = ψ(s_1) und damit ψ(k_0) = 0 = λ·φ(k_0). Also ψ = λ·φ auf s_1, s_2, k_0. Diese drei Vektoren spannen K³ auf (φ ist auf span{s_1, s_2} injektiv, also k_0 ∉ span{s_1, s_2}). Damit ψ = λ·φ, also M′ = λ·M, entgegen der Annahme.

(5R.2) *b_0 nach einem Basiswechsel.* Für S ∈ GL_3(K), T ∈ GL_2(K) sei V_{S,T} das Verfahren mit den Formen A ↦ α_t(S·A·T) (mit β_t und C_t wie in (R) geändert). Sei M_t die Koeffizientenmatrix von α_t, s die erste Spalte von S und τ_0, τ_1 ∈ K² die beiden Zeilen von T. Dann ist der Wert der neuen Form an e_{0j} gleich s^⊤·M_t·τ_j^⊤. Nach dem Skalieren auf (SC) ist der neue Wert b_0(t) gleich (s^⊤M_tτ_1^⊤)/(s^⊤M_tτ_0^⊤); der Nenner ist der Wert an e_{00} und nach (R) ungleich null.

> **Nachtrag S12-10 (Stufe 12, Runde 3, Gerüst) zu (5R.2): Quantor berichtigt.** Gemeldet in der Wegprüfung (Anmerkung von GPT 6.2 Astra, `erkundung/s12-wegpruefung/openrouter/antwort-astra.md` auf `main`): Der Satz „der Nenner ist … nach (R) ungleich null“ gilt nicht für beliebige invertierbare S, T. Gegenbeispiel: Für einen festen Index t gibt es s ≠ 0 mit s^⊤M_t = 0 (M_t^⊤ hat zwei Zeilen und drei Spalten); ergänzt man s zur ersten Spalte einer invertierbaren Matrix S, ist der Nenner für t null, auch für T = I. Die Formel wird nur für die in (5R.4) nach (R) gewählten S, T gebraucht, und dort sind alle Nenner ungleich null. Der übrige Text von (5R.2) bis (5R.4) bleibt unverändert; der alte Wortlaut steht oben unverändert.
>
> | | Wortlaut |
> |---|---|
> | alt | „Für S ∈ GL_3(K), T ∈ GL_2(K) sei V_{S,T} das Verfahren mit den Formen A ↦ α_t(S·A·T) (mit β_t und C_t wie in (R) geändert). Sei M_t die Koeffizientenmatrix von α_t, s die erste Spalte von S und τ_0, τ_1 ∈ K² die beiden Zeilen von T. Dann ist der Wert der neuen Form an e_{0j} gleich s^⊤·M_t·τ_j^⊤. Nach dem Skalieren auf (SC) ist der neue Wert b_0(t) gleich (s^⊤M_tτ_1^⊤)/(s^⊤M_tτ_0^⊤); der Nenner ist der Wert an e_{00} und nach (R) ungleich null.“ |
> | neu | „Für S ∈ GL_3(K), T ∈ GL_2(K) sei V_{S,T} das Verfahren mit den Formen A ↦ α_t(S·A·T) (mit β_t und C_t wie in (R) geändert). Sei M_t die Koeffizientenmatrix von α_t, s die erste Spalte von S und τ_0, τ_1 ∈ K² die beiden Zeilen von T. Dann ist der Wert der neuen Form an e_{0j} gleich s^⊤·M_t·τ_j^⊤. Der Nenner s^⊤M_tτ_0^⊤ ist der Wert an e_{00}; er ist nicht für jede Wahl von S, T ungleich null. **Erfüllt V_{S,T} die Bedingung (SN1)**, d. h. ist s^⊤M_tτ_0^⊤ ≠ 0 für alle t (nur dann ist das Skalieren auf (SC) erklärt), dann ist nach dem Skalieren auf (SC) der neue Wert b_0(t) gleich (s^⊤M_tτ_1^⊤)/(s^⊤M_tτ_0^⊤). Für die in (5R.4) nach (R) gewählten S, T gilt (SN1), denn (R) gibt α′_t(e_{00}) ≠ 0 für alle t; nur für diese Wahl wird die Formel in (5R.4) benutzt.“ |
>
> Lean: L-36 `YangBounds.R328.b0_change` in `lean/YangBounds/R328Frame.lean`, mit der Voraussetzung `h1 : YangN3Teil3.SN1 (YangN3Teil2.changeBasis alg S T hS hT)` ausdrücklich; die Aussage nennt zusätzlich den Nenner ≠ 0. Bericht: `lean/prosa/s12_10_bericht.md`.

(5R.3) *Das Polynom.* Für zwei Indizes t, t′, deren Formen α_t, α_{t′} beide Rang 2 haben und nicht proportional sind, sei
 g_{t,t′}(S, T) := (s^⊤M_tτ_1^⊤)·(s^⊤M_{t′}τ_0^⊤) − (s^⊤M_{t′}τ_1^⊤)·(s^⊤M_tτ_0^⊤).
Mit μ := s^⊤M_t und μ′ := s^⊤M_{t′} ist g_{t,t′} = −det(μ; μ′)·det T, wobei (μ; μ′) die 2×2-Matrix mit den Zeilen μ, μ′ ist. det T ist als Polynom in den Einträgen von T nicht null; det(μ; μ′) ist als Polynom in s nicht null, weil es nach (5R.1) ein s mit det(μ; μ′) ≠ 0 gibt. Also ist g_{t,t′} eine Polynomfunktion in den Einträgen von (S, T), die nicht überall verschwindet (K ist unendlich).

(5R.4) *Wahl von (S, T).* Sei g das Produkt aller g_{t,t′} über die Paare aus (5R.3); auch g verschwindet nicht überall. Nach (R) gibt es (S, T) mit g(S, T) ≠ 0, für das das skalierte Verfahren zu V_{S,T} (SC), (SN2) und (FE) hat; die Ränge der Formen bleiben dabei gleich. Seien t, t′ ∈ Ω (im neuen Verfahren) mit ξ(t) ≠ ξ(t′). Dann haben α_t und α_{t′} Rang 2. Wären sie proportional, α_{t′} = μ·α_t, dann wären die skalierten neuen Formen an t und t′ gleich, also auch ξ(t) = ξ(t′). Also ist (t, t′) ein Paar aus (5R.3), g_{t,t′}(S, T) ≠ 0, und nach (5R.2) ist b_0(t) − b_0(t′) = g_{t,t′}(S, T) geteilt durch das Produkt der beiden Nenner, also ungleich null. Das ist (FB).

### 6.3 Beweis von (5H)

Sei V wie in (5H) und |Y| = 28. Wir leiten einen Widerspruch her.

(5.0) *Zahlen.* Nach (V1) ist dim K′ = 15 und dim K″ = dim K′ + dim J³_0, und es gilt Fall 1 oder Fall 2. Nach (V2) ist K″ ein 𝒜-Modul, nach (V3) also 78 ≤ 2·dim K″ + 28. Im Fall 2 ist dim K″ = 15 + 9 = 24 und 78 ≤ 76 falsch. Also gilt Fall 1: dim D_N = 4, dim V_0 = 2, dim J³_0 = 10, dim K″ = 25, und in (V3) gilt Gleichheit: 2r = 78 = 2·dim K″ + |Y|. Nach (T1) ist |Ω| = 39 − 28 = 11. Setze Z := Θ(J³_0). Nach (V2) ist dim Z = 10, Z ⊆ K″ und Z ∩ K′ = 0; wegen 15 + 10 = 25 ist K″ = K′ ⊕ Z.

(5.1) *Fasern.* Seien t ≠ t′ in derselben Faser und t ∈ Ω. Nach (FE) ist α_{t′} = α_t oder rk α_t = rk α_{t′} = 1; das Zweite ist wegen rk α_t = 2 ausgeschlossen. Also ist α_{t′} = α_t und t′ ∈ Ω. Jede Faser liegt daher ganz in Ω oder ganz in Y (T1), und auf einer Faser in Ω sind α_t und damit a_i, b_i, c_i und ω_12 konstant. Y ist die Vereinigung der Fasern in Y, Ω die Vereinigung der Fasern in Ω. Für eine Faser T in Ω schreiben wir a_i(T), b_0(T), c_i(T), ω_12(T) für die konstanten Werte; nach (T1) ist (c_1(T), c_2(T)) ≠ (0, 0).

(5.2) *Gleichheit auf den Fasern in Y.* Für eine Faser T sei M_T := K″ ∩ K^T und d_T := dim M_T.
(a) Nach (T10) ist χ_T·K″ = M_T ⊆ K″, dim K″ = Σ_T d_T (Summe über die Fasern), und Σ_T |T| = r.
(b) K^T = M_T + b_0·M_T. Denn für v ∈ K^T ist nach (T8) v = x + b_0·y mit x ∈ K″, y ∈ K′ ⊆ K″, also v = χ_T·v = χ_T·x + b_0·(χ_T·y) mit χ_T·x, χ_T·y ∈ M_T. Insbesondere |T| ≤ 2·d_T.
(c) Liegt T in Ω, dann ist b_0 = b_0(T) auf T, also b_0·M_T = b_0(T)·M_T ⊆ M_T und K^T = M_T nach (b), d. h. |T| = d_T.
(d) Aus (a) und (c): r − dim K″ = Σ_T (|T| − d_T) = Σ_{T ⊆ Y} (|T| − d_T), und |Y| = Σ_{T ⊆ Y} |T| nach (5.1). Also
 |Y| − 2·(r − dim K″) = Σ_{T ⊆ Y} (2·d_T − |T|).
Die linke Seite ist 28 − 2·14 = 0 nach (5.0), jeder Summand rechts ist ≥ 0 nach (b). Also ist |T| = 2·d_T für jede Faser T in Y.
(e) Sei T eine Faser in Y. Nach (b) und (d) hat M_T + b_0·M_T die Dimension 2·d_T. Wegen dim(b_0·M_T) ≤ d_T folgt dim(b_0·M_T) = d_T und M_T ∩ b_0·M_T = 0. Also: Sind x, y ∈ M_T mit b_0·x = y, dann ist b_0·x ∈ M_T ∩ b_0·M_T = 0, und weil die Multiplikation mit b_0 auf M_T injektiv ist (dim b_0·M_T = d_T), ist x = 0 und y = 0.

(5.3) *D = U × U* mit U := K′ ∩ K^Ω. „⊇“: Für u, s ∈ U verschwindet b_0·u − s auf Y. „⊆“: Sei (u, s) ∈ D und T eine Faser in Y. Wegen u, s ∈ K′ ⊆ K″ liegen χ_T·u und χ_T·s in M_T (5.2 (a)), und b_0·(χ_T·u) − χ_T·s = χ_T·(b_0·u − s) = 0, weil b_0·u − s auf Y ⊇ T verschwindet. Nach (5.2 (e)) ist χ_T·u = χ_T·s = 0. Weil Y die Vereinigung der Fasern in Y ist, verschwinden u und s auf Y, liegen also in K^Ω und damit in U.

(5.4) *dim U = 1.* Nach (D1) ist dim D = 2·15 − 28 = 2, nach (5.3) ist dim D = 2·dim U. Also dim U = 1. Wir wählen x ∈ U mit U = K·x; es ist x ≠ 0 und x ∈ K^Ω.

(5.5) *Z ⊆ K^Ω.* Für j ∈ J³_0 ist wegen a_0 = 1 und der Syzygie Θ(j) = Θ(j) − b_0·(j_0 + a_1·j_1 + a_2·j_2) = c_1·j_1 + c_2·j_2, und c_1 = c_2 = 0 auf Y (T1).

(5.6) *K^Ω ⊆ K″.* Für eine Faser T in Ω ist K^T = M_T ⊆ K″ (5.2 (c)). Ω ist die Vereinigung dieser Fasern (5.1), also K^Ω = Σ_T K^T ⊆ K″.

(5.7) *K^Ω ⊆ U + Z.* Sei w ∈ K^Ω. Nach (5.6) und (5.0) ist w = k + ζ mit k ∈ K′, ζ ∈ Z. Nach (5.5) ist ζ ∈ K^Ω, also k = w − ζ ∈ K′ ∩ K^Ω = U.

(5.8) *J³_0 = δ(D_N³).* Sei δ : (K^r)³ → (K^r)³, δ(h_0, h_1, h_2) := (a_1·h_0 + a_2·h_1, −h_0 + a_2·h_2, −h_1 − a_1·h_2). Ausmultiplizieren gibt
 δ(h)_0 + a_1·δ(h)_1 + a_2·δ(h)_2 = 0 und Θ(δ(h)) = −(c_1·h_0 + c_2·h_1 + ω_12·h_2).
Für h ∈ D_N³ liegen die drei Komponenten von δ(h) in J, weil D_N ⊆ J und a_i·D_N ⊆ J; also δ(D_N³) ⊆ J³_0. Ist δ(h) = 0, dann h_0 = a_2·h_2 und h_1 = −a_1·h_2; für h ∈ D_N³ liegen dann h_2, a_1·h_2, a_2·h_2 in D_N, also h_2 ∈ V_0. Die Abbildung h ↦ h_2 bildet also den Kern von δ auf D_N³ injektiv nach V_0 ab, und dim δ(D_N³) ≥ 3·dim D_N − dim V_0 = 12 − 2 = 10 = dim J³_0. Also J³_0 = δ(D_N³).

(5.9) *D_N = V_0 + a_1·V_0 + a_2·V_0.* „⊇“ gilt nach Definition von V_0. Für „⊆“: Wähle unter allen v ∈ V_0, v ≠ 0, eines, dessen größter Index t* mit v(t*) ≠ 0 möglichst klein ist (die Indizes sind 1, …, r). Der Raum W der w ∈ V_0, die außerhalb {1, …, t*} verschwinden, ist K·v: Wären v, w ∈ W linear unabhängig, so gäbe eine Linearkombination, deren Wert an t* verschwindet, ein Element von V_0 ungleich null mit kleinerem größten Index. Nach (T15) sind v, a_1·v, a_2·v linear unabhängig; sie liegen in D_N (Definition von V_0) und verschwinden außerhalb {1, …, t*}. Also P := span{v, a_1·v, a_2·v} hat Dimension 3, und P ∩ V_0 ⊆ W = K·v, also dim(P ∩ V_0) = 1. Damit dim(V_0 + P) = 2 + 3 − 1 = 4 = dim D_N, also D_N = V_0 + P ⊆ V_0 + a_1·V_0 + a_2·V_0.

(5.10) *Für jede Faser T in Ω ist χ_T·Z ⊆ χ_T·V_0.* Erstens ist χ_T·D_N ⊆ χ_T·V_0: Nach (5.9) ist jedes Element von D_N gleich v_0 + a_1·v_1 + a_2·v_2 mit v_i ∈ V_0, und χ_T·(a_i·v_i) = a_i(T)·χ_T·v_i. Zweitens ist nach (5.8) jedes ζ ∈ Z gleich Θ(δ(h)) mit h ∈ D_N³, also χ_T·ζ = −(c_1(T)·χ_T·h_0 + c_2(T)·χ_T·h_1 + ω_12(T)·χ_T·h_2) ∈ χ_T·D_N.

(5.11) *Für jede Faser T in Ω ist χ_T·V_0 ⊆ χ_T·U.* Ist T leer, ist nichts zu zeigen. Sonst wähle λ ∈ {(1, 0), (0, 1)} mit c(T) := λ_1c_1(T) + λ_2c_2(T) ≠ 0 (5.1). Sei v ∈ V_0; dann liegen v und ℓ·v in D_N. Seien (u, s) := F_λ(v) und (u′, s′) := F_λ(ℓ·v). Nach (D2) und (5.3) liegen u, s, u′, s′ in U. Mit g = b_0·u − s und g′ = b_0·u′ − s′ gibt (D3)
 c²·v = c·u + ℓ·g − g′.
Multiplikation mit χ_T, auf T sind c, ℓ und b_0 konstant:
 c(T)²·χ_T·v = c(T)·χ_T·u + ℓ(T)·(b_0(T)·χ_T·u − χ_T·s) − (b_0(T)·χ_T·u′ − χ_T·s′) ∈ χ_T·U.
Wegen c(T) ≠ 0 folgt χ_T·v ∈ χ_T·U.

(5.12) *Jede Faser in Ω hat genau ein Element, und x(z) ≠ 0 für jedes z ∈ Ω.* Sei z ∈ Ω und T die Faser von z; T liegt in Ω (5.1). Sei w ∈ K^T. Nach (5.7) ist w = u + ζ mit u ∈ U, ζ ∈ Z, also w = χ_T·w = χ_T·u + χ_T·ζ, und χ_T·ζ ∈ χ_T·V_0 ⊆ χ_T·U nach (5.10) und (5.11). Also K^T ⊆ χ_T·U = K·(χ_T·x). Damit |T| = dim K^T ≤ 1, also T = {z}, und e_z ∈ K·(χ_T·x) erzwingt x(z) ≠ 0.

(5.13) *b_0 ist auf Ω injektiv.* Seien z ≠ z′ in Ω. Nach (5.12) liegen sie in verschiedenen Fasern, also ξ(z) ≠ ξ(z′), und (FB) gibt b_0(z) ≠ b_0(z′). Insbesondere nimmt b_0 auf Ω elf verschiedene Werte an.

(5.14) *F_λ ist linear in λ.* Für h ∈ D_N und λ ∈ K² ist F_λ(h) = λ_1·F_{(1,0)}(h) + λ_2·F_{(0,1)}(h), weil ℓ, c und h ↦ π(ℓ·h) linear in λ sind und beide Komponenten von F_λ(h) in (ℓ, c, π(ℓ·h)) linear sind.

(5.15) *Das Büschel.* Für i = 1, 2 sei e_1 = (1, 0), e_2 = (0, 1). Nach (D2), (5.3) und (5.4) liegt F_{e_i}(h) für jedes h ∈ D_N in K·x × K·x; es gibt also eindeutige Zahlen R_i(h), S_i(h) mit F_{e_i}(h) = (R_i(h)·x, S_i(h)·x), und R_i, S_i : D_N → K sind linear (F_{e_i} ist linear, x ≠ 0). Setze R := (R_1, R_2), S := (S_1, S_2) : D_N → K². Nach (D2) ist
 (b_0·R_i(h) − S_i(h))·x = b_0·u − s = c_i·(π(h) + b_0·h)  für (u, s) = F_{e_i}(h).
Werten wir an z ∈ Ω aus und teilen durch x(z) ≠ 0 (5.12), so folgt mit w_h := π(h) + b_0·h
 b_0(z)·R(h) − S(h) = (w_h(z)/x(z))·(c_1(z), c_2(z))  für alle h ∈ D_N.
Für X := b_0(z) liegen also alle Vektoren (X·R − S)(h) auf einer Geraden durch 0, d. h. det((X·R − S)(h), (X·R − S)(h′)) = 0 für alle h, h′ ∈ D_N. Nach (5.13) gilt das für elf verschiedene Werte X.

(5.16) *Büschel-Lemma.* Sei E ein K-Vektorraum, R, S : E → K² linear, und es gebe drei verschiedene X_1, X_2, X_3 ∈ K mit det((X_i·R − S)(h), (X_i·R − S)(h′)) = 0 für alle i und alle h, h′ ∈ E. Dann gilt (A1) oder (A2):
 (A1) Es gibt λ ∈ K², λ ≠ 0, mit λ_1·R_1 + λ_2·R_2 = 0 und λ_1·S_1 + λ_2·S_2 = 0 auf E.
 (A2) Es gibt eine Linearform f ≠ 0 auf E mit R(h) = S(h) = 0 für alle h ∈ ker f.
Beweis. Für feste h, h′ ist p(X) := det((X·R − S)(h), (X·R − S)(h′)) = X²·det(R(h), R(h′)) − X·(det(R(h), S(h′)) + det(S(h), R(h′))) + det(S(h), S(h′)) ein Polynom vom Grad ≤ 2 mit drei Nullstellen, also null. Daher gilt für alle h, h′ ∈ E: (i) det(R(h), R(h′)) = 0, (ii) det(S(h), S(h′)) = 0, (iii) det(R(h), S(h′)) + det(S(h), R(h′)) = 0. Nach (i) hat R Rang ≤ 1, nach (ii) auch S. Ist R = 0 oder S = 0, liegt das Bild der anderen Abbildung in einer Geraden L ⊆ K², und jedes λ ≠ 0 mit λ_1y_1 + λ_2y_2 = 0 für y ∈ L gibt (A1). Seien R ≠ 0 und S ≠ 0, also R(h) = f(h)·p, S(h) = g(h)·q mit p, q ∈ K² ∖ {0} und Linearformen f, g ≠ 0. Sind p, q linear abhängig, liegen beide Bilder auf K·p, und wie eben folgt (A1). Sind f, g linear abhängig, ist ker g = ker f, und es folgt (A2). Andernfalls sind p, q linear unabhängig und f, g linear unabhängig; dann gibt es h, h′ ∈ E mit f(h) = 1, g(h) = 0, f(h′) = 0, g(h′) = 1, und (iii) gibt det(p, q) + det(0, 0) = 0, also det(p, q) = 0, ein Widerspruch.

(5.17) *Schlüssel.* Sei λ ≠ 0, h ∈ D_N mit ℓ·h ∈ D_N, und F_λ(h) = 0, F_λ(ℓ·h) = 0. Dann ist h = 0. Denn mit (u, s) = F_λ(h) = 0 ist u = 0 und g = b_0·u − s = 0, ebenso g′ = 0, und (D3) gibt c²·h = 0; nach (D4) ist h = 0.

(5.18) *Schluss.* Wende (5.16) mit E = D_N auf R, S aus (5.15) an; drei der elf Werte aus (5.15) genügen.
Im Fall (A1) ist nach (5.14) F_λ(h) = ((λ_1R_1(h) + λ_2R_2(h))·x, (λ_1S_1(h) + λ_2S_2(h))·x) = 0 für alle h ∈ D_N. Für v ∈ V_0 liegen v und ℓ·v in D_N, also F_λ(v) = F_λ(ℓ·v) = 0 und v = 0 nach (5.17). Dann ist V_0 = 0, im Widerspruch zu dim V_0 = 2.
Im Fall (A2) ist dim(V_0 ∩ ker f) ≥ dim V_0 − 1 = 1, weil ker f in D_N die Kodimension 1 hat. Wähle v ∈ V_0 ∩ ker f, v ≠ 0. Die Abbildung λ ↦ λ_1·f(a_1·v) + λ_2·f(a_2·v) ist eine Linearform auf K², hat also ein λ ≠ 0 im Kern; für dieses ist f(ℓ·v) = 0. Wegen v, ℓ·v ∈ ker f ist R(v) = S(v) = R(ℓ·v) = S(ℓ·v) = 0, nach (5.14) also F_λ(v) = F_λ(ℓ·v) = 0, und (5.17) gibt v = 0, ein Widerspruch.
In beiden Fällen ist die Annahme |Y| = 28 unhaltbar. Das ist (5H).


### 6.4 Warum ein stärkerer Rahmen statt eines zweiten Basiswechsels [E]

Das Protokoll erlaubt, den Basiswechsel in Glied 5 durch eine stärkere Fassung des Rahmens zu ersetzen. Ich tue das. Gründe:

1. Ein zweiter Basiswechsel nach dem Rahmen müsste in Lean zeigen, dass (SC), (SN2), (FE), die Ränge, die Fasern und alle Dimensionen des Restfalls (K′, K″, D_N, V_0, J³_0, |Y|) erhalten bleiben. Dafür gibt es auf `stufe12` keinen Satz; die Vorlage, aus der der Weg stammt, behauptet dazu eine Reihe von Umrechnungen (K′ ↦ γ^{-1}K′, D_N ↦ γ·D_N, V_0 ↦ γ²·V_0 usw.), die ich nicht nachgerechnet habe, weil ich sie nicht brauche.
2. Der vorhandene Rahmen `Fam.frame_gen` wählt den Basiswechsel schon generisch: `K327.lemmaA_with_factor` nimmt eine beliebige nicht überall verschwindende Polynomfunktion als zusätzlichen Faktor. (5R) braucht nur einen weiteren Faktor, das Produkt der g_{t,t′} aus (5R.3), und den Hilfssatz (5R.1). Der Rest des Beweises von `Fam.frame_gen` geht wörtlich durch.
3. Glied 5 wird dadurch eine Aussage über ein festes Verfahren mit vier Eigenschaften und ohne Umrechnung, über jedem Körper.

Folge: Der Kern (Glied 6) setzt (FB) voraus. Die Fassung des Protokolls („Über keinem unendlichen Körper gibt es ein Verfahren der Länge 39 mit (SC), (SN2), (FE)“) folgt trotzdem, siehe (6b).

---

## 7. Glied 6, Glied 7, Endsatz und Zusatz

### 7.1 Glied 6 (Kern und untere Schranke)

**Wortlaut.**
(6a) Über keinem Körper K gibt es ein Verfahren der Länge 39 für ⟨3,2,8⟩ mit (SC), (SN2), (FE) und (FB).
(6b) (Fassung des Protokolls) Über keinem unendlichen Körper K gibt es ein Verfahren der Länge 39 für ⟨3,2,8⟩ mit (SC), (SN2), (FE).
(6c) Über keinem unendlichen Körper K gibt es ein Verfahren der Länge 39 für ⟨3,2,8⟩.
(6d) Für jeden Körper K ist 40 ≤ R_K(⟨3,2,8⟩).

**Beweis.** [H, Zusammensetzung]
(6.1) (6a): Nach (1f) gilt dim V_0 = 0 oder dim V_0 = 2 mit |Y| ∈ {28, 29}. dim V_0 = 0 schließt (N0) aus, |Y| = 29 schließt (N1) aus, |Y| = 28 schließt (5H) aus.
(6.2) (6b): Unter (SC) ist keine Form null (α_t(e_{00}) = 1). (5R) gibt ein Verfahren derselben Länge mit (SC), (SN2), (FE), (FB), im Widerspruch zu (6a).
(6.3) (6c): Nach (1b) hat ein solches Verfahren keine Nullform; weiter wie (6.2).
(6.4) (6d): Nach (T14) genügt: Über jedem unendlichen Körper L hat jedes Verfahren für ⟨3,2,8⟩ eine Länge r′ ≥ 40. Nach (T13) ist 194 ≤ 5r′, also r′ ≥ 39; r′ = 39 schließt (6c) aus.

### 7.2 Glied 7 (obere Schranke)

**Wortlaut.**
(7a) Es gibt ein Verfahren der Länge 40 für ⟨3,2,8⟩ mit ganzzahligen Koeffizienten; es liegt als `verfahren/3x2x8-r40-<kurzname>.json` vor und ist von beiden Prüfprogrammen unter `pruefer/` nach 5.2 bestätigt (Punkt 6 des Tors, eigener Auftrag).
(7b) Für jeden Körper K ist R_K(⟨3,2,8⟩) ≤ 40.

**Weg.** [H] Hopcroft und Kerr: ⌈(3·3·8 + 8)/2⌉ = 40. Ein Verfahren dieser Länge entsteht zum Beispiel, indem man B = (B_1 | B_2) mit B_1 ∈ K^{2×3}, B_2 ∈ K^{2×5} teilt und Verfahren für ⟨3,2,3⟩ (Länge 15) und ⟨3,2,5⟩ (Länge 25, `verfahren/3x2x5-r25-hk71.json`) nebeneinander anwendet; AB = (AB_1 | AB_2), die Formen β_t lesen nur den eigenen Block, die Ausgaben C_t liegen im eigenen Block. Wie das Verfahren für Punkt 6 tatsächlich gebaut wird, entscheidet jener Auftrag. (7b) nach dem Muster von `Upper3x2x7.lean` [L]: Tensoridentität über ℤ mit `decide +kernel` (3·2·2·8·3·8 = 2304 Indextupel, 40 Produkte), dann Übertrag in jeden Körper mit `Int.cast`.

### 7.3 Endsatz

R_K(⟨3,2,8⟩) = 40 für jeden Körper K: `le_antisymm` aus (7b) und (6d), wie `K327.rank_eq_35` [L]; in den Definitionen der Aussagen-Datei über `MatMulRank.tensorRank_eq_yangBounds` [L], wie `MatMulRank/Solution327.lean`.

### 7.4 Zusatz ohne Status

**Wortlaut.** Für jeden Körper K und jedes k ≥ 1 ist 24k + 16 ≤ R_K(⟨3,2,5k+3⟩).
**Beweis.** [H] k = 1: 24 + 16 = 40 und 5 + 3 = 8, also (6d). k ≥ 2: `Fam3.lower_bound_family3` [L]. Eigene Datei, die Dateien zu B-037 bleiben unverändert.

---

## 8. Deckung der Schritte: Lean oder Handrechnung

Pfade relativ zu `lean/YangBounds/`. „[L]“: Der Schritt ist der Wortlaut eines Lean-Satzes auf `stufe12` oder dessen unmittelbare Anwendung. „[H]“: in diesem Auftrag von Hand nachgerechnet; kein Lean-Satz trägt den Schritt. „Vorlage“ nennt einen Lean-Beweis, der denselben Schritt für einen Sonderfall oder innerhalb eines anderen Beweises enthält.

| Schritt | Deckung |
|---|---|
| (1a) | [L] `FamFrame.lean`, `Fam.frame_gen` |
| (1b) | [L] `Fam3Frame.lean`, `Fam3.no_zero_forms_fam3` mit k = 1 |
| (1c) | [L] `Fam3Spaces.lean`, `Fam3.spaces_fam3`; `Fam3Kpp.lean`, `Fam3.kpp_fam3` (k = 1); Zahlen [H] |
| (1d) | [L] `Fam3K1.lean`, `Fam3K2.lean`, `Fam3K3.lean`, `Fam3SatzK.lean` |
| (1e), (1f) | [H] Zusammensetzung, `omega`; Bausteine [L] (1c), (1d) |
| (D1.1) | [H]; Beweis in Lean vorhanden im Beweis von `Fam3.k3` (Teile `hrange` bis `hD`), dort nicht als eigener Satz |
| (D2.1) bis (D2.4) | [H]; Vorlage für λ = (1, 0): `Fam3.piJ_u_mem`, `Fam3.piJ_s_mem`, im Beweis von `Fam3.k3` `hF1Ψ`; Bausteine [L] (T1), (T5) |
| (D3.1) | [H] (Rechnung, `ring`); Vorlage für λ = (1, 0): `Fam3.k3`, `hc2` |
| (D4.1), (D4.2) | [H]; Vorlage für λ = (1, 0): `Fam3.k3`, `hcv` und Schritt (6.6); Baustein [L] (T7) |
| (E0.1) bis (E0.4) | [H] neu; Bausteine [L] (T1), (T3), (T7), (T17), `Fam3.j30_finrank_cube` |
| (E1.1) bis (E1.3) | [H] neu |
| (N0.1), (N1.1) | [H] Zahlen, `omega`; Bausteine [L] (1c), (1e) |
| (5R.1) | [H] neu |
| (5R.2) | [L] `K327APoints.lean`, Formel `hW` im Beweis von `apoints_point_iff` (`apoints_change_unit`: Wert an e_{i0} ist ((M_t·τ_0^⊤)^⊤·S)_i); für e_{01} dieselbe Rechnung mit der zweiten Zeile von T [H] |
| (5R.3) | [H]; Bausteine [L] `YangN3Teil2.detT_isNonzeroPolyFun`, `YangN3Teil2.IsNonzeroPolyFun.mul`; Vorlage `K327.pair_forms` (gleiche Bauart: Polynomfunktion aus einem Punkt, an dem sie nicht verschwindet) |
| (5R.4) | [L] Beweis von `Fam.frame_gen` mit zusätzlichem Faktor in `K327.lemmaA_with_factor`; `K327.apoint_change` (gleiche Punkte genau bei Abhängigkeit; proportionale Formen werden gleich; Ränge bleiben); Schluss [H] |
| (5.0) | [H] Zahlen; Bausteine [L] (1c), (1e), `Fam.decomp_gen` (Teil 4: Θ injektiv auf J³_0), `Fam3.k1` |
| (5.1) | [L] im Beweis von `Fam3.k2` (`hG0a`, `hG0b`, `hfibYO`), nicht als eigener Satz |
| (5.2) (a) bis (c) | [L] im Beweis von `Fam3.k2` (`hchi'`, `hcover`, `hle2`, `hOmF`, `hsumD`, `hsumT`) |
| (5.2) (d), (e) | [H] neu (Gleichheitsfall der Summe in `hYge`; Dimensionsrechnung) |
| (5.3), (5.4) | [H] neu; Baustein (D1) |
| (5.5) | [H]; Bausteine [L] (T17), (T1) |
| (5.6) | [L] `hOmF` im Beweis von `Fam3.k2`; Summe über Fasern [H] (`K327.fiber_decomposition`, Teil 6 mit X = Ω) |
| (5.7) | [H] |
| (5.8) | [L] Vorlage `Fam.KS'_fam` (`FamV0.lean`): derselbe Beweis mit der Zahlenvoraussetzung dim J³_0 + dim V_0 ≤ 3·dim D_N statt `Fam.spaces_fam`; Bausteine `Fam.delta_props`, `Fam.famV0_finrank_ker_le`, `Fam.famV0_finrank_cube_ge` |
| (5.9) | [L] Vorlage `Fam.V0_fam` (`FamV0.lean`) über `YangN3Teil3.lemma_B`: derselbe Beweis mit dim D_N ≤ dim V_0 + 2 statt `Fam.spaces_fam`. Der Beweis über den kleinsten größten Index in 6.3 ist eine zweite Herleitung [H] |
| (5.10) | [H]; Baustein [L] `Fam.delta_props` (Θ(δ(h))) |
| (5.11) | [H]; Bausteine (D2), (D3), (5.3) |
| (5.12), (5.13) | [H] |
| (5.14) | [H] (Rechnung aus den Definitionen) |
| (5.15) | [H] |
| (5.16) | [H] (reine lineare Algebra) |
| (5.17) | [H]; Bausteine (D3), (D4); Vorlage `Fam3.k3`, `hzero` |
| (5.18) | [H] |
| (6.1) bis (6.4) | [H] Zusammensetzung; Vorlagen [L] `Fam3.no_algorithm_family3`, `Fam3.lower_bound_family3` |
| (7b) | Vorlage [L] `Upper3x2x7.lean` |
| Endsatz | Vorlage [L] `K327.rank_eq_35`, `MatMulRank/Solution327.lean` |
| Zusatz | [L] `Fam3.lower_bound_family3`; Rest [H] |

Die Antwort von Sol habe ich nicht übernommen, sondern jeden Schritt selbst nachgerechnet. Gegenüber dieser Antwort: (5R) statt eines zweiten Basiswechsels (6.4); (5.3) direkt aus der Gleichheit in den Fasern statt über K^Ω = U ⊕ Z (dim U = 1 kommt aus (D1)); (5.8) als Gleichung J³_0 = δ(D_N³) nach dem Muster von `Fam.KS'_fam`; (5.10) mit der Formel für Θ(δ(h)); im Büschel-Lemma (5.16) die Gleichung (iii) statt des Werts X = 1; (5.17) für jedes h ∈ D_N mit ℓh ∈ D_N statt nur für V_0; (E1) Fall A über die Injektivität von v ↦ F_λ(v) statt über eine Koordinate.

---

## 9. Lean-Wortlaut für Punkt 3 des Tors

### 9.1 Kontext

Neue Dateien im Namensraum `YangBounds.R328`, Kopf wie die `Fam3*`-Dateien (`module`, nur `public import`, `@[expose] public section`). Öffnungen: `open S4BedingterAusschluss K327 Fam Fam3 Module` und `open S8 (f0N)`. `variable {K : Type u} [Field K]`. Kein eigenes Axiom, kein `native_decide`. Lean-nah wie in den Bauplänen der Stufen 6, 8 und 11: Der Auftrag legt die genauen Typen fest und darf den Wortlaut ändern, wenn die Datei sonst nicht baut, mit altem und neuem Wortlaut im Bericht; der Inhalt darf nicht schwächer werden.

### 9.2 Definitionen (`YangBounds/R328Defs.lean`, Auftrag A)

```lean
section Defs

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

/-- `ℓ_λ = λ_1·a_1 + λ_2·a_2`. -/
def lVec (l : Fin 2 → K) : Fin r → K := l 0 • aVec alg 1 + l 1 • aVec alg 2

/-- `c_λ = λ_1·c_1 + λ_2·c_2`. -/
def cLam (l : Fin 2 → K) : Fin r → K := l 0 • cVec alg 1 + l 1 • cVec alg 2

/-- `G(u, s) = b_0·u − s`. -/
def Gmap : ((Fin r → K) × (Fin r → K)) →ₗ[K] (Fin r → K) :=
  (LinearMap.mulLeft K (bVec alg 0)).comp (LinearMap.fst K _ _) - LinearMap.snd K _ _

/-- `D = {(u, s) ∈ K′ × K′ : G(u, s)|_Y = 0}`. -/
def Dsp : Submodule K ((Fin r → K) × (Fin r → K)) :=
  (Kprime alg).prod (Kprime alg) ⊓ LinearMap.ker ((onSet (Yset alg)).comp (Gmap alg))

/-- `U = K′ ∩ K^Ω`. -/
def Usp : Submodule K (Fin r → K) := Kprime alg ⊓ KOn (Om alg)

/-- `ℓ_λ·h ∈ J` for `h ∈ D_N`. -/
theorem lVec_mul_mem_J (l : Fin 2 → K) {h : Fin r → K} (hh : h ∈ f0N alg) :
    lVec alg l * h ∈ Jspace alg

/-- `π` on `D_N`. -/
noncomputable def piN : ↥(f0N alg) →ₗ[K] (Fin r → K) :=
  (piJ alg).comp (Submodule.inclusion (famV0_f0N_le_J alg))

/-- `h ↦ π(ℓ_λ·h)` on `D_N`. -/
noncomputable def piNl (l : Fin 2 → K) : ↥(f0N alg) →ₗ[K] (Fin r → K) :=
  (piJ alg).comp (LinearMap.codRestrict (Jspace alg)
    ((LinearMap.mulLeft K (lVec alg l)).comp (f0N alg).subtype)
    (fun h => lVec_mul_mem_J alg l h.2))

/-- `F_λ(h) = (π(ℓh) − ℓ·π(h) + c·h, b_0·π(ℓh) − (ℓ·b_0 + c)·π(h))`. -/
noncomputable def Fl (l : Fin 2 → K) : ↥(f0N alg) →ₗ[K] (Fin r → K) × (Fin r → K) :=
  LinearMap.prod
    (piNl alg l - (LinearMap.mulLeft K (lVec alg l)).comp (piN alg) +
      (LinearMap.mulLeft K (cLam alg l)).comp (f0N alg).subtype)
    ((LinearMap.mulLeft K (bVec alg 0)).comp (piNl alg l) -
      (LinearMap.mulLeft K (lVec alg l * bVec alg 0 + cLam alg l)).comp (piN alg))

/-- (FB): on `Ω`, different `a`-points have different values of `b_0`. -/
def B0Sep : Prop :=
  ∀ t ∈ Om alg, ∀ t' ∈ Om alg, aPoint alg t ≠ aPoint alg t' → bVec alg 0 t ≠ bVec alg 0 t'

end Defs
```

`lVec_mul_mem_J` hat einen kurzen Beweis (h ∈ f_0(N) gibt a_1·h, a_2·h ∈ J) und steht ohne `sorry` in der Datei; er ist kein Satz des Gerüsts. `Usp` und `B0Sep` braucht das Tor nicht; sie stehen hier, damit die Definitionen in einer Datei bleiben.

### 9.3 Die acht Sätze des Tors

```lean
/-- L-01, (D1). -/
theorem d1 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    finrank K (Dsp alg) + (Yset alg).card = 2 * finrank K (Kprime alg)

/-- L-02, (D2). -/
theorem d2 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (l : Fin 2 → K) (h : ↥(f0N alg)) :
    Fl alg l h ∈ Dsp alg ∧
      Gmap alg (Fl alg l h) = cLam alg l * (piN alg h + bVec alg 0 * (h : Fin r → K))

/-- L-03, (D3). -/
theorem d3 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (l : Fin 2 → K)
    (h w : ↥(f0N alg)) (hw : (w : Fin r → K) = lVec alg l * h) :
    cLam alg l * cLam alg l * (h : Fin r → K) =
      cLam alg l * (Fl alg l h).1 + lVec alg l * Gmap alg (Fl alg l h) - Gmap alg (Fl alg l w)

/-- L-04, (D4). -/
theorem d4 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (l : Fin 2 → K) (hl : l ≠ 0)
    (h : ↥(f0N alg)) :
    (cLam alg l * (h : Fin r → K) = 0 → h = 0) ∧
      (cLam alg l * cLam alg l * (h : Fin r → K) = 0 → h = 0)

/-- L-05, (E0). -/
theorem e0 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hY : (Yset alg).card = 2 * finrank K (Kprime alg)) :
    3 * finrank K (f0N alg) ≤ m

/-- L-06, Nebenfall dim V_0 = 0 (Glied 3). -/
theorem nebenfall_V0 (alg : BilinearAlgorithm K 3 2 8 39) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) (hV : finrank K (V0 alg) = 0) : False

/-- L-07, (E1). -/
theorem e1 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hY : (Yset alg).card + 1 = 2 * finrank K (Kprime alg)) :
    finrank K (V0 alg) ≤ 1

/-- L-08, Nebenfall |Y| = 29 (Glied 4). -/
theorem nebenfall_Y29 (alg : BilinearAlgorithm K 3 2 8 39) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) (hY : (Yset alg).card = 29) : False
```

L-05 bis L-08 benutzen **keine** neue Definition. Das ist Absicht: Sie können in Runde 2 neben L-01 bis L-04 entstehen, ohne `R328Defs.lean` zu importieren (Abschnitt 15.2).

### 9.4 Abweichungen vom Protokoll

| Aussage | Protokoll | Lean hier | Art und Grund |
|---|---|---|---|
| (D1) | dim D = 2·dim K′ − |Y| | `finrank D + |Y| = 2 * finrank K′` | nur Form: keine abgeschnittene Subtraktion in ℕ; gleichwertig, weil dim D ≤ 2·dim K′ |
| (D2) | F_λ(h) ∈ D und b_0u − s = c·(π(h) + b_0h) | wörtlich, mit F_λ als lineare Abbildung `Fl` auf dem Unterraum D_N | nur Form |
| (D3) | für v ∈ V_0 | für jedes h ∈ D_N und jedes w ∈ D_N mit w = ℓ·h | stärker: V_0 wird nur gebraucht, damit ℓ·v ∈ D_N ist; (5.17) braucht die allgemeine Fassung nicht, sie ist aber nicht schwerer |
| (D4) | Multiplikation mit c injektiv | dazu Multiplikation mit c² injektiv | stärker: (E1), (5.17) brauchen c²; der Zusatz ist eine Zeile (wie `hcv` in `Fam3.k3`) |
| (D3), (D4) | „jedes Verfahren mit (SC)“ | ohne (SC) | stärker: beide Rechnungen brauchen (SC) nicht ((T7) gilt für jedes Verfahren). Braucht der Beweis doch `hs`, darf der Auftrag es ergänzen; das schwächt nichts, was später gebraucht wird |
| (E0), (E1) | | wörtlich | keine |
| Nebenfälle | „Ausschluss der beiden Nebenfälle aus Glied 3 und 4 für m = 8, r = 39“ | (N0) dim V_0 = 0 → False; (N1) |Y| = 29 → False, je unter (SC), (SN2), (FE) | Lesart: „Nebenfall aus Glied 3“ = der Fall dim V_0 = 0, „aus Glied 4“ = der Fall |Y| = 29 (Glied 1 des Protokolls). (N1) setzt dim V_0 = 2 nicht voraus, sondern schließt |Y| = 29 ganz aus; das ist stärker |
| Glied 6 | ohne (FB) | (6a) mit (FB), (6b) ohne (FB) | (6b) ist die Fassung des Protokolls und folgt aus (6a) und (5R) |

Die Wortlaute von L-01 bis L-08 sind nach dem Tor nur nach der Regel „Aussagen ändern“ zu ändern.

---

## 10. Lean-Gegenstücke der Aussagen (Stand `stufe12` bei `47f56d7`)

„wörtlich“: Ein Lean-Satz trägt den Wortlaut. „überträgt sich“: Ein Lean-Satz oder ein Teil eines Lean-Beweises steht für einen Sonderfall oder innerhalb eines anderen Beweises; derselbe Beweis geht mit geänderten Zahlen, Voraussetzungen oder λ durch; ein neuer Satz ist nötig. „fehlt“: kein Gegenstück.

| Aussage | Gegenstück (Datei unter `lean/YangBounds/`, Name) | Stand |
|---|---|---|
| (T1) bis (T17) | Abschnitt 2 | wörtlich |
| (1a) bis (1d) | `Fam.frame_gen`, `Fam3.no_zero_forms_fam3`, `Fam3.spaces_fam3`, `Fam3.kpp_fam3`, `Fam3.k1`, `Fam3.k2`, `Fam3.k3`, `Fam3.satzK` | wörtlich (mit k = 1) |
| (1e), (1f) | – | fehlt als Satz (Zusammensetzung, im Beweis von L-06, L-08, L-24, L-28) |
| L-01 (D1) | Beweis von `Fam3.k3` (`Fam3K3.lean`, `hD`) | überträgt sich |
| L-02 (D2) | `Fam3.piJ_u_mem`, `Fam3.piJ_s_mem`, Beweis von `Fam3.k3` (`hF1Ψ`), nur λ = (1, 0) | überträgt sich |
| L-03 (D3) | Beweis von `Fam3.k3` (`hc2`), nur λ = (1, 0) | überträgt sich |
| L-04 (D4) | Beweis von `Fam3.k3` (`hcv`, `hzero`), nur λ = (1, 0) | überträgt sich |
| L-05 (E0) | – | fehlt |
| L-06 (N0) | – | fehlt |
| L-07 (E1) | – | fehlt |
| L-08 (N1) | – | fehlt |
| L-09 Hilfssatz (5R.1), (5R.3) | `K327.pair_forms` (andere Aussage, gleiche Bauart) | fehlt |
| L-10 (5R) | `Fam.frame_gen` (ohne (FB)), `K327.lemmaA_with_factor` | überträgt sich (ein Faktor mehr) |
| L-11 (5.1) | Beweis von `Fam3.k2` (`hG0a`, `hG0b`, `hfibYO`) | überträgt sich |
| L-12 (5.2) | Beweis von `Fam3.k2` (`hcover`, `hle2`, `hOmF`, `hsumD`, `hsumT`, `hYge`); Gleichheitsfall neu | fehlt (Teile übertragen sich) |
| L-13 (5.3) | – | fehlt |
| L-14 (5.5) | `Fam.decomp_gen` (Teil 3) mit `Fam.scaled_basics_gen` (Teil 5) | überträgt sich (zwei Zeilen) |
| L-15 (5.6) | Beweis von `Fam3.k2` (`hOmF`) | überträgt sich |
| L-16 (5.7) | – | fehlt |
| L-17 (5.8) | `Fam.KS'_fam` (nur ⟨3,2,5k+2⟩) | überträgt sich |
| L-18 (5.9) | `Fam.V0_fam` (nur ⟨3,2,5k+2⟩) | überträgt sich |
| L-19 (5.10) | – (Baustein `Fam.delta_props`) | fehlt |
| L-20 (5.11) | – | fehlt |
| L-21 (5.16) | – | fehlt |
| L-22 (5.14) | – | fehlt |
| L-23 (5.17) | Beweis von `Fam3.k3` (`hzero`), nur λ = (1, 0) und nur v ∈ V_0 | überträgt sich |
| L-24 (5.0) | – | fehlt |
| L-25 (5.4), (5.12) | – | fehlt |
| L-26 (5.13), (5.15) | – | fehlt |
| L-27 (5.18), (5H) | – | fehlt |
| L-28 (6a) | `Fam3.kern_fam3` (anderer Weg, k ≥ 2) | fehlt |
| L-29 (6b) | – | fehlt (Zusammensetzung) |
| L-30 (6c) | `Fam3.no_algorithm_family3` | überträgt sich |
| L-31 (6d) | `Fam3.lower_bound_family3`, `K327.lower_bound_35` | überträgt sich |
| L-32 (7b) | `Upper3x2x7.rank_three_two_seven_le_35` | überträgt sich (anderes Verfahren) |
| L-33 Endsatz | `K327.rank_eq_35` | überträgt sich |
| L-34 Endsatz (Aussagen-Datei) | `MatMulRank.rank_three_two_seven_eq_35` (`Solution327.lean`) | überträgt sich |
| L-35 Zusatz | – | fehlt (Zusammensetzung) |

**Zählung** der 35 Aussagen des Gerüsts: wörtlich **0**; überträgt sich: L-01 bis L-04, L-10, L-11, L-14, L-15, L-17, L-18, L-23, L-30 bis L-34 (**16**); fehlt: L-05 bis L-09, L-12, L-13, L-16, L-19 bis L-22, L-24 bis L-29, L-35 (**19**). Zusammen 35.

**Hinweise zum Bestand (keine Lücken).**

1. `Fam3.piJ` (π auf J als lineare Abbildung) liegt vor und ist öffentlich; die neuen Definitionen bauen darauf.
2. Die Beweisteile von `Fam3.k2` und `Fam3.k3`, aus denen L-01 bis L-04, L-11, L-12 und L-15 entstehen, sind `have`-Schritte im Beweis, keine eigenen Sätze. Die Aufträge schreiben sie ab und verallgemeinern; die Dateien zu B-037 bleiben unverändert.
3. Die Dateien zu B-034 bis B-037 und ihre Comparator-Konfigurationen bleiben unverändert. Neue Aussagen stehen in neuen Dateien.

---

## 11. Vorgeschlagene Aussagen des Gerüsts

### 11.1 Allgemeines

- Namensraum `YangBounds.R328`, Kontext wie 9.1. Glied 7 im Namensraum `YangBounds.Upper3x2x8`, die Aussagen-Datei in `MatMulRank`.
- Eine Datei je späterem Beweisauftrag. Jeder Beweisauftrag darf alle Aussagen des Gerüsts benutzen, auch mit `sorry`.
- „Lean-nah“ wie 9.1. `det2 p q` steht für `p 0 * q 1 - p 1 * q 0` (für `p q : Fin 2 → K`), als lokale Abkürzung oder ausgeschrieben.
- Die Zahl 39 steht im Typ `Fin 39 → K`; Sätze aus `Fam3` mit k = 1 erwarten `BilinearAlgorithm K 3 2 (5 * 1 + 3) (24 * 1 + 15)`. Das ist definitorisch gleich; falls die Elaboration es nicht von selbst annimmt, hilft eine Typangabe `(alg : BilinearAlgorithm K 3 2 (5 * 1 + 3) (24 * 1 + 15))`.

### 11.2 Aussagen

**Im Tor (Runde 2, ohne `sorry`):** L-01 bis L-08 im Wortlaut von 9.3.

| Nr. | Name | Glied | Datei | hängt ab von |
|---|---|---|---|---|
| L-01 | `R328.d1` | 2 (D1) | `R328D.lean` | `R328Defs.lean`; Vorlage `Fam3.k3` |
| L-02 | `R328.d2` | 2 (D2) | `R328D.lean` | `Fam.brent_groups_gen`, `Fam.scaled_basics_gen`, `Fam3.piJ_eq` |
| L-03 | `R328.d3` | 2 (D3) | `R328D.lean` | Definitionen, `ring` |
| L-04 | `R328.d4` | 2 (D4) | `R328D.lean` | `K327.decomp_W_Theta_eq_zero` |
| L-05 | `R328.e0` | 3 (E0) | `R328E0.lean` | vorhandene Sätze; D, F_λ nur im Beweis |
| L-06 | `R328.nebenfall_V0` | 3 | `R328E0.lean` | L-05, `Fam3.spaces_fam3`, `Fam3.kpp_fam3`, `Fam3.k1`, `Fam3.k2`, `Fam3.k3` |
| L-07 | `R328.e1` | 4 (E1) | `R328E1.lean` | vorhandene Sätze; D, F_λ nur im Beweis |
| L-08 | `R328.nebenfall_Y29` | 4 | `R328E1.lean` | L-07, wie L-06 |

**Mit `sorry` im Gerüst (20):**

| Nr. | Name | Aussage (Lean-nah) | Schritt | Datei |
|---|---|---|---|---|
| L-09 | `R328.pair_b0` | `[Infinite K] (α α' : Matrix (Fin 3) (Fin 2) K →ₗ[K] K) (hr : (coeffMat α).rank = 2) (hr' : (coeffMat α').rank = 2) (hI : ¬ ∃ c : K, c ≠ 0 ∧ α' = c • α) : ∃ g : (YangN3Teil2.Var → K) → K, YangN3Teil2.IsNonzeroPolyFun g ∧ ∀ x, g x ≠ 0 → b0num α α' x ≠ 0`, mit `b0num α α' x := ((coeffMat α *ᵥ τ 1) ᵥ* S) 0 * ((coeffMat α' *ᵥ τ 0) ᵥ* S) 0 - ((coeffMat α' *ᵥ τ 1) ᵥ* S) 0 * ((coeffMat α *ᵥ τ 0) ᵥ* S) 0`, `S = matS x`, `τ j = fun y => matT x j y` | (5R.1), (5R.3) | `R328Frame.lean` |
| L-10 | `R328.frame_b0` | `[Infinite K] {m r} (alg) (h0 : ∀ t, alg.alpha t ≠ 0) : ∃ alg' : BilinearAlgorithm K 3 2 m r, Scaled alg' ∧ YangN3Teil3.SN2 alg' ∧ FiberProp alg' ∧ B0Sep alg'` | (5R) | `R328Frame.lean` |
| L-11 | `R328.fibers_YO` | `{m r} (alg) (hs) (hf : FiberProp alg) : (∀ ξ, fiber alg ξ ⊆ Yset alg ∨ fiber alg ξ ⊆ Om alg) ∧ ∀ t ∈ Om alg, ∀ t', aPoint alg t = aPoint alg t' → alg.alpha t' = alg.alpha t` | (5.1) | `R328Fasern.lean` |
| L-12 | `R328.k2_eq_fiber` | `{m r} (alg) (hs) (hf) (hmod : IsAModule alg (Kpp alg)) (heq : 2 * r = 2 * finrank K (Kpp alg) + (Yset alg).card) (ξ) (hT : fiber alg ξ ⊆ Yset alg) {x y : Fin r → K} (hx : x ∈ Kpp alg ⊓ KOn (fiber alg ξ)) (hy : y ∈ Kpp alg ⊓ KOn (fiber alg ξ)) (hxy : bVec alg 0 * x = y) : x = 0` | (5.2) | `R328Fasern.lean` |
| L-13 | `R328.dsp_eq_prod` | `{m r} (alg) (hs) (hf) (hmod) (heq) : Dsp alg = (Usp alg).prod (Usp alg)` | (5.3) | `R328Fasern.lean` |
| L-14 | `R328.Z_le_KOn_Om` | `{m r} (alg) (hs) : (J30 alg).map (Theta alg) ≤ KOn (Om alg)` | (5.5) | `R328Raeume.lean` |
| L-15 | `R328.KOn_Om_le_Kpp` | `{m r} (alg) (hs) (hf) (hmod) : KOn (Om alg) ≤ Kpp alg` | (5.6) | `R328Fasern.lean` |
| L-16 | `R328.KOn_Om_le_U_sup_Z` | `{m r} (alg) (hs) (hf) (hmod) (hK : Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg)) : KOn (Om alg) ≤ Usp alg ⊔ (J30 alg).map (Theta alg)` | (5.7) | `R328Raeume.lean` |
| L-17 | `R328.J30_eq_delta` | `{m r} (alg) (hs) (hd : finrank K (J30 alg) + finrank K (V0 alg) ≤ 3 * finrank K (f0N alg)) : J30 alg = (cube (f0N alg)).map (delta alg)` | (5.8) | `R328Raeume.lean` |
| L-18 | `R328.f0N_eq_subP1` | `{m r} (alg) (hs) (h2 : YangN3Teil3.SN2 alg) (hV : V0 alg ≠ ⊥) (hd : finrank K (f0N alg) ≤ finrank K (V0 alg) + 2) : f0N alg = subP1 alg (V0 alg)` | (5.9) | `R328Raeume.lean` |
| L-19 | `R328.chi_Z_le` | `{m r} (alg) (hs) (hf) (ξ) (hT : fiber alg ξ ⊆ Om alg) (hJ : J30 alg = (cube (f0N alg)).map (delta alg)) (hN : f0N alg = subP1 alg (V0 alg)) : ((J30 alg).map (Theta alg)).map (LinearMap.mulLeft K (chi alg ξ)) ≤ (V0 alg).map (LinearMap.mulLeft K (chi alg ξ))` | (5.10) | `R328Einschr.lean` |
| L-20 | `R328.chi_V0_le` | `{m r} (alg) (hs) (hf) (hD : Dsp alg ≤ (Usp alg).prod (Usp alg)) (ξ) (hT : fiber alg ξ ⊆ Om alg) : (V0 alg).map (LinearMap.mulLeft K (chi alg ξ)) ≤ (Usp alg).map (LinearMap.mulLeft K (chi alg ξ))` | (5.11) | `R328Einschr.lean` |
| L-21 | `R328.pencil` | `{E : Type*} [AddCommGroup E] [Module K E] (R S : E →ₗ[K] (Fin 2 → K)) (X : Fin 3 → K) (hX : Function.Injective X) (h : ∀ i v w, det2 (X i • R v - S v) (X i • R w - S w) = 0) : (∃ l : Fin 2 → K, l ≠ 0 ∧ ∀ v, l 0 * R v 0 + l 1 * R v 1 = 0 ∧ l 0 * S v 0 + l 1 * S v 1 = 0) ∨ (∃ f : E →ₗ[K] K, f ≠ 0 ∧ ∀ v, f v = 0 → R v = 0 ∧ S v = 0)` | (5.16) | `R328Buendel.lean` |
| L-22 | `R328.fl_linear` | `{m r} (alg) (l : Fin 2 → K) (h : ↥(f0N alg)) : Fl alg l h = l 0 • Fl alg (Pi.single 0 1) h + l 1 • Fl alg (Pi.single 1 1) h` | (5.14) | `R328Einschr.lean` |
| L-23 | `R328.key_zero` | `{m r} (alg) (l) (hl : l ≠ 0) (h w : ↥(f0N alg)) (hw : (w : Fin r → K) = lVec alg l * h) (h1 : Fl alg l h = 0) (h2 : Fl alg l w = 0) : h = 0` | (5.17) | `R328Einschr.lean` |
| L-24 | `R328.haupt_data` | `(alg : BilinearAlgorithm K 3 2 8 39) (hs) (h2) (hf) (hY : (Yset alg).card = 28) : finrank K (Kprime alg) = 15 ∧ finrank K (f0N alg) = 4 ∧ finrank K (V0 alg) = 2 ∧ finrank K (J30 alg) = 10 ∧ finrank K (Kpp alg) = 25 ∧ IsAModule alg (Kpp alg) ∧ Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg) ∧ (Om alg).card = 11` | (5.0) | `R328HauptDaten.lean` |
| L-25 | `R328.haupt_support` | `(alg : BilinearAlgorithm K 3 2 8 39) (hs) (h2) (hf) (hY : (Yset alg).card = 28) : ∃ x : Fin 39 → K, Usp alg = K ∙ x ∧ ∀ z ∈ Om alg, x z ≠ 0 ∧ fiber alg (aPoint alg z) = {z}` | (5.4), (5.12) | `R328HauptDaten.lean` |
| L-26 | `R328.haupt_pencil` | `(alg : BilinearAlgorithm K 3 2 8 39) (hs) (h2) (hf) (hb : B0Sep alg) (hY : (Yset alg).card = 28) : ∃ (R S : ↥(f0N alg) →ₗ[K] (Fin 2 → K)) (x : Fin 39 → K), x ≠ 0 ∧ (∀ (i : Fin 2) h, Fl alg (Pi.single i 1) h = (R h i • x, S h i • x)) ∧ ∃ X : Fin 3 → K, Function.Injective X ∧ ∀ i v w, det2 (X i • R v - S v) (X i • R w - S w) = 0` | (5.13), (5.15) | `R328HauptBuendel.lean` |
| L-27 | `R328.haupt` | `(alg : BilinearAlgorithm K 3 2 8 39) (hs) (h2) (hf) (hb : B0Sep alg) (hY : (Yset alg).card = 28) : False` | (5.18), (5H) | `R328Haupt.lean` |
| L-32 | `Upper3x2x8.rank_three_two_eight_le_40` | `(K : Type u) [Field K] : tensorRank K 3 2 8 ≤ 40` | (7b) | `Upper3x2x8.lean` |

**Zusammensetzungen ohne eigenes `sorry` (7):**

| Nr. | Name | Aussage (Lean-nah) | Glied | Datei | folgt aus |
|---|---|---|---|---|---|
| L-28 | `R328.kern_328` | `(alg : BilinearAlgorithm K 3 2 8 39) (hs) (h2) (hf) (hb : B0Sep alg) : False` | (6a) | `R328Kern.lean` | `Fam3.spaces_fam3`, `Fam3.kpp_fam3`, `Fam3.k1`, `Fam3.k2`, `Fam3.k3` (k = 1), L-06, L-08, L-27; `omega` |
| L-29 | `R328.kern_328_infinite` | `[Infinite K] (alg : BilinearAlgorithm K 3 2 8 39) (hs) (h2) (hf) : False` | (6b) | `R328Endsatz.lean` | L-10 (keine Nullform aus `hs`), L-28 |
| L-30 | `R328.no_algorithm_328` | `[Infinite K] : IsEmpty (BilinearAlgorithm K 3 2 8 39)` | (6c) | `R328Endsatz.lean` | `Fam3.no_zero_forms_fam3` (k = 1), L-10, L-28 |
| L-31 | `R328.lower_bound_328` | `(K : Type u) [Field K] : 40 ≤ tensorRank K 3 2 8` | (6d) | `R328Endsatz.lean` | `le_tensorRank_of_infinite`, `YangN3.yang_n3_infinite`, L-30 |
| L-33 | `R328.rank_eq_40` | `(K : Type u) [Field K] : tensorRank K 3 2 8 = 40` | Endsatz | `R328Endsatz.lean` | `le_antisymm` L-32 L-31 |
| L-34 | `MatMulRank.rank_three_two_eight_eq_40` | Satz der Aussagen-Datei (Abschnitt 13) | Endsatz | `MatMulRank/Solution328.lean` | L-33, `MatMulRank.tensorRank_eq_yangBounds` |
| L-35 | `R328.lower_bound_family3_ge_one` | `(K : Type u) [Field K] (k : ℕ) (hk : 1 ≤ k) : 24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3)` | Zusatz | `R328Zusatz.lean` | L-31 (k = 1), `Fam3.lower_bound_family3` (k ≥ 2) |

Zählung: 8 im Tor + 20 mit `sorry` + 7 Zusammensetzungen = **35**.

### 11.3 Dateien

| Datei | Inhalt | entsteht |
|---|---|---|
| `YangBounds/R328Defs.lean` | Definitionen 9.2 | Runde 2, Auftrag A |
| `YangBounds/R328D.lean` | L-01 bis L-04 | Runde 2, Auftrag A |
| `YangBounds/R328E0.lean` | L-05, L-06 | Runde 2, Auftrag B |
| `YangBounds/R328E1.lean` | L-07, L-08 | Runde 2, Auftrag C |
| `YangBounds/R328Frame.lean` | L-09, L-10 | Gerüst, dann ein Beweisauftrag |
| `YangBounds/R328Fasern.lean` | L-11, L-12, L-13, L-15 | Gerüst, dann ein Beweisauftrag |
| `YangBounds/R328Raeume.lean` | L-14, L-16, L-17, L-18 | Gerüst, dann ein Beweisauftrag |
| `YangBounds/R328Einschr.lean` | L-19, L-20, L-22, L-23 | Gerüst, dann ein Beweisauftrag |
| `YangBounds/R328Buendel.lean` | L-21 | Gerüst, dann ein Beweisauftrag |
| `YangBounds/R328HauptDaten.lean` | L-24, L-25 | Gerüst, dann ein Beweisauftrag |
| `YangBounds/R328HauptBuendel.lean` | L-26 | Gerüst, dann ein Beweisauftrag |
| `YangBounds/R328Haupt.lean` | L-27 | Gerüst, dann ein Beweisauftrag |
| `YangBounds/R328Kern.lean` | L-28 | Gerüst |
| `YangBounds/R328Endsatz.lean` | L-29, L-30, L-31, L-33 | Gerüst |
| `YangBounds/Upper3x2x8.lean` | L-32 | Gerüst, dann ein Beweisauftrag |
| `YangBounds/R328Zusatz.lean` | L-35 | Gerüst |
| `MatMulRank/Challenge328.lean` | Aussagen-Datei (Abschnitt 13) | Tor, Punkt 5 |
| `MatMulRank/Solution328.lean` | L-34 | Gerüst |
| `lean/comparator328.json` | `challenge_module` `MatMulRank.Challenge328`, `solution_module` `MatMulRank.Solution328`, `theorem_names` `["MatMulRank.rank_three_two_eight_eq_40"]`, `permitted_axioms` wie `comparator327.json` | Gerüst |

`lakefile.toml` muss nicht geändert werden (Globs `YangBounds.+`, `MatMulRank.+`, wie in den Bauplänen der Stufen 8 und 11). Für den Axiom-Bericht braucht jede der 35 Aussagen eine Zeile in `lean/Axioms.lean` und eine Liste `SKELETON_328` mit Summenzeile in `.github/scripts/lean_report.py`; die bestehenden Zeilen bleiben.

---

## 12. Wie der Endsatz aus den Aussagen folgt

1. **Kern (L-28).** Gegeben `alg` der Länge 39 für ⟨3,2,8⟩ mit `hs`, `h2`, `hf`, `hb`. `Fam3.spaces_fam3 1 le_rfl alg hs h2` gibt dim K′ = 15 und Fall 1 oder 2; `Fam3.kpp_fam3` gibt hK; `Fam3.k1` Teil 4 gibt das 𝒜-Modul; `Fam3.k2` gibt 78 ≤ 2·dim K″ + |Y|; `Fam3.k3` gibt dim V_0 + 2|Y| ≤ 60. Fall 2: dim K″ = 24, |Y| ≥ 30, dim V_0 ≤ 0 nach `omega`, also dim V_0 = 0: L-06. Fall 1: dim K″ = 25, dim V_0 = 2, |Y| ∈ {28, 29} nach `omega`: |Y| = 28 gibt L-27, |Y| = 29 gibt L-08.
2. **L-29.** Aus `hs` folgt `∀ t, alg.alpha t ≠ 0` (der Wert an e_{00} ist 1); L-10 gibt `alg'` mit `B0Sep`; L-28.
3. **L-30.** Wie `Fam3.no_algorithm_family3`: `Fam3.no_zero_forms_fam3 1 alg`, L-10, L-28.
4. **L-31.** Wie `Fam3.lower_bound_family3`: `le_tensorRank_of_infinite (fun L _ _ r' alg => …) K`; `yang_n3_infinite L (m := 8) (by norm_num) r' alg` gibt 194 ≤ 5r′; ist r′ < 40, dann r′ = 39 (`omega`), `subst`, L-30.
5. **L-33.** `le_antisymm (Upper3x2x8.rank_three_two_eight_le_40 K) (lower_bound_328 K)`.
6. **L-34.** `rw [MatMulRank.tensorRank_eq_yangBounds]; exact YangBounds.R328.rank_eq_40 K`, wie `Solution327.lean`.
7. **L-35.** Fallunterscheidung k = 1 (dann `show 40 ≤ tensorRank K 3 2 8`, L-31) und k ≥ 2 (`Fam3.lower_bound_family3 K k`).

Damit ist der Endsatz im Gerüst ohne eigenes `sorry` aus L-01 bis L-27 und L-32 zusammengesetzt.

---

## 13. Aussagen-Datei

`lean/MatMulRank/Challenge328.lean`, nach dem Muster von `MatMulRank/Challenge327.lean`: dieselben vier `public import`-Zeilen aus Mathlib, derselbe Block der gemeinsamen Definitionen zeichengleich (von `-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS`), dann der Satz. Vorschlag für den Teil außerhalb des Blocks (den Block schreibe ich nicht ab, er wird aus `Challenge327.lean` kopiert):

```lean
module

public import Mathlib.Algebra.Field.Defs
public import Mathlib.Algebra.Module.LinearMap.Defs
public import Mathlib.Data.Matrix.Mul
public import Mathlib.Order.Lattice.Nat

@[expose] public section

/-!
# Challenge: the tensor rank of `⟨3, 2, 8⟩` matrix multiplication is 40

This is a statement file in the format of `MatMulRank/Challenge327.lean`. It imports only
Mathlib. Its block of shared definitions is character for character the block of
`MatMulRank/Challenge.lean` and `MatMulRank/Challenge327.lean`.

## The notion

(as in `MatMulRank/Challenge327.lean`, section "The notion", unchanged)

## The claim

`MatMulRank.rank_three_two_eight_eq_40`: for every field `K` (no assumption on the
characteristic, finiteness or algebraic closedness), `R_K(⟨3, 2, 8⟩) = 40`.

In words: a `3 × 2` and a `2 × 8` matrix can be multiplied by a bilinear algorithm with
40 multiplications, but not by one with 39 or fewer, over any field.

The upper bound `R(⟨3, 2, 8⟩) ≤ 40` is the bound of Hopcroft and Kerr (1971),
`⌈(3 * 3 * 8 + max 3 8) / 2⌉ = 40`. The lower bound `40 ≤ R_K(⟨3, 2, 8⟩)` is the
substantial part.

## Limitations of the statement

* The statement concerns bilinear algorithms (tensor rank), not border rank, not symmetric
  rank and not commutative algorithms.
* `tensorRank` is written as `sInf` of the set of lengths of bilinear algorithms. With Mathlib's
  convention `sInf ∅ = 0`, an empty set would make `tensorRank K 3 2 8 = 40` false, not true,
  so the convention cannot make the claim vacuous. The set is not empty (schoolbook algorithm).
-/

-- BEGIN SHARED DEFINITIONS (identical in MatMulRank/Challenge.lean and MatMulRank/Definitions.lean)
-- (block copied character for character from MatMulRank/Challenge327.lean)
-- END SHARED DEFINITIONS

namespace MatMulRank

universe u

/-- **The tensor rank of `⟨3, 2, 8⟩`.** For every field `K`, the least number of
multiplications of a bilinear algorithm for the product of a `3 × 2` matrix and a `2 × 8`
matrix over `K` is 40: `R_K(⟨3, 2, 8⟩) = 40`. -/
theorem rank_three_two_eight_eq_40 (K : Type u) [Field K] : tensorRank K 3 2 8 = 40 := by
  sorry

end MatMulRank
```

Der Satz ist wörtlich der Zielsatz des Protokolls (`theorem rank_three_two_eight_eq_40 (K : Type u) [Field K] : tensorRank K 3 2 8 = 40`), mit `tensorRank` aus dem Block. Das gewollte `sorry` der Aussagen-Datei folgt dem Muster der vorhandenen Aussagen-Dateien. `Solution328.lean` importiert `MatMulRank.Definitions`, `MatMulRank.Solution` und `YangBounds.R328Endsatz`, nicht die Aussagen-Datei (gleicher Satzname). Der Schritt im Workflow, der den Block der gemeinsamen Definitionen vergleicht, muss `Challenge328.lean` mitprüfen.

---

## 14. Zusatz ohne Status

`lean/YangBounds/R328Zusatz.lean`, Satz L-35 (Abschnitt 11.2), Beweis wie 12.7. Er steht in der Projektbibliothek, nicht in einer Aussagen-Datei, hat keine Comparator-Konfiguration und erhält keinen Status. Die Dateien zu B-037 (`Fam3*.lean`, `MatMulRank/ChallengeFamily3.lean`, `SolutionFamily3.lean`, `Family3Check.lean`, `comparatorFamily3.json`) bleiben unverändert.

---

## 15. Verteilung auf Aufträge

Grundsätze: höchstens 6 Aufträge je Runde; keine Abhängigkeit innerhalb einer Runde (Protokoll Abschnitt 6); jeder Auftrag ändert nur seine Dateien aus 11.3, seine Zeilen im Axiom-Bericht und seinen Bericht; Pull Requests unter `lean/`, `verfahren/` und an Workflows gehen an `stufe12`. Die Runden 1 und 2 enthalten nur die sechs Punkte des Tors.

### 15.1 Übersicht

| Runde | Aufträge | Punkte des Tors / Aussagen |
|---|---|---|
| 1 | Bauplan (dieser Auftrag); Gegenprobe mit dem Rechner (sieht nur Definitionen und die Wortlaute von (D1) bis (D4), (E0), (E1); er braucht diesen Bauplan nicht, die Wortlaute stehen im Protokoll); Aussagen-Datei `Challenge328.lean` (hängt an keinem Lean-Satz und nicht am Bauplan; ihr Wortlaut steht im Protokoll); Verfahren mit 40 Produkten als Datei mit beiden Prüfprogrammen | Punkte 1, 2, 5 (Datei), 6 |
| 2 | (A) Definitionen und L-01 bis L-04; (B) L-05, L-06; (C) L-07, L-08; Prüfer für die Wegprüfung auf `lean/prosa/s12_wegpruefung_vorlage.md` (dazu die Anfrage an Astra, Orchestrator); Prüfer für den Aussagen-Abgleich von `Challenge328.lean` (dazu die erste Anfrage an Sol, Orchestrator) | Punkte 3, 4, 5 (Abgleich) |
| 3 | Gerüst: alle Dateien aus 11.3 außer denen der Runde 2, L-09 bis L-27 und L-32 mit `sorry`, L-28 bis L-31 und L-33 bis L-35 ohne eigenes `sorry`, `Solution328.lean`, `comparator328.json`, Zeilen im Axiom-Bericht, Liste `SKELETON_328`, Bau grün auf `stufe12` | Gerüst |
| 4 | Beweise: (1) `R328Frame` L-09, L-10; (2) `R328Fasern` L-11, L-12, L-13, L-15; (3) `R328Raeume` L-14, L-16, L-17, L-18; (4) `R328Einschr` L-19, L-20, L-22, L-23; (5) `R328Buendel` L-21; (6) `Upper3x2x8` L-32 | 6 Aufträge, 15 Aussagen |
| 5 | Beweise: (1) `R328HauptDaten` L-24, L-25; (2) `R328HauptBuendel` L-26; (3) `R328Haupt` L-27 | 3 Aufträge, 4 Aussagen |
| 6 bis 9 | Reserve: gemeldete Lücken, gescheiterte Beweise, Wortlautänderungen, zweite Abgleich-Anfrage | – |
| 10 | Schlusslauf auf `stufe12` (Bau, Axiom-Bericht, Zweitlauf, Comparator), Bericht | – |

Runde 5 hängt nicht an Runde 4: Jeder Beweisauftrag darf alle Aussagen des Gerüsts mit `sorry` benutzen. Die drei Aufträge der Runde 5 könnten deshalb schon in Runde 4 laufen, wenn dort Plätze frei wären; die Aufteilung oben hält nur die Grenze von sechs.

### 15.2 Zuschnitt von Runde 2 für Punkt 3 des Tors [E]

**Empfehlung: drei Aufträge, keiner hängt am Ergebnis eines anderen.**

| Auftrag | Dateien | Sätze | darf importieren | Größe nach Einschätzung |
|---|---|---|---|---|
| A | `R328Defs.lean`, `R328D.lean` | L-01 bis L-04 | nur Dateien, die auf `stufe12` bei Beginn der Runde liegen | etwa 250 Zeilen; Abschrift aus `Fam3K3.lean` mit allgemeinem λ |
| B | `R328E0.lean` | L-05, L-06 | ebenso; **nicht** `R328Defs.lean` oder `R328D.lean` | etwa 200 Zeilen |
| C | `R328E1.lean` | L-07, L-08 | ebenso; **nicht** `R328Defs.lean` oder `R328D.lean` | etwa 250 Zeilen |

Begründung:

1. Die Sätze von B und C (9.3) nennen nur vorhandene Definitionen (`Yset`, `Kprime`, `f0N`, `V0`, `FiberProp` usw.). Ihre Beweise brauchen D, G und F_λ, aber nur im Innern. Das ist genau die Bauart von `Fam3.k3`, das D, Ψ, F und Φ als lokale Objekte (`obtain ⟨Ψ, hΨ⟩ : ∃ …`) im Beweis führt. B und C bauen sich die Teile von (D1), (D2), (D3), (D4), die sie brauchen, im Beweis selbst (B braucht (D1) und (D2) nur für λ = (1, 0) und (0, 1); C braucht (D1) bis (D4) für allgemeines λ). Hilfssätze dürfen sie als `private` in ihrer Datei führen, damit später keine Namen zusammenstoßen.
2. Die Nebenfälle stehen jeweils bei dem Satz, den sie brauchen: (N0) braucht nur (E0), (N1) nur (E1), dazu die Sätze der Stufe 11. Ein vierter Auftrag nur für die Nebenfälle wäre vom Ergebnis von B und C abhängig.
3. Ein Schnitt, in dem (E0) oder (E1) die Sätze L-01 bis L-04 als Lean-Sätze benutzt, hätte eine Abhängigkeit in der Runde. Der Preis des empfohlenen Schnitts ist doppelte Arbeit: Die Rechnungen von (D1) bis (D4) stehen danach zweimal oder dreimal im Lean-Bestand (in A als Sätze, in B und C im Beweis). Das stört den Endsatz nicht.
4. Eine Alternative mit zwei Aufträgen: A und C zusammen (C benutzt dann L-01 bis L-04 aus derselben Datei-Reihe), B allein. Weniger doppelte Arbeit, aber der größere Auftrag hätte etwa 450 Zeilen. Ich empfehle die drei Aufträge, weil am Ende von Runde 2 alle drei Teile vorliegen müssen und ein einzelner großer Auftrag das größere Risiko für das Tor ist.
5. **Gemeinsame Dateien.** Jeder der drei Aufträge trägt seine Sätze in `lean/Axioms.lean` ein (eine `public import`-Zeile und je eine `#print axioms`-Zeile, in einem eigenen Block). Die Pull Requests berühren dort benachbarte Zeilen. Wer als Zweiter oder Dritter mergt, holt vorher `stufe12` in seinen Zweig (gewöhnlicher Merge, kein Force-Push) und behält beide Blöcke. Die Liste `SKELETON_328` in `lean_report.py` kommt erst mit dem Gerüst in Runde 3.
6. **Workflows.** Die Zweig-Filter in `lean-project.yml`, `comparator.yml`, `zweitlauf.yml` und `zweitlauf-b016.yml` nennen bei `47f56d7` noch nicht `stufe12`. Ohne diesen Eintrag gibt es in Runde 2 keinen Lauf in Actions auf `stufe12` und damit keinen Beleg „ohne `sorry`“ für Punkt 3. Das ist Sache des Orchestrators vor Runde 2 (wie in den Stufen 8 und 11).

Für jeden der drei Aufträge gehören in den Auftragstext: der Wortlaut aus 9.2 und 9.3 (für B und C nur 9.3), die Schritte aus Abschnitt 4 und 5, für A, B und C ausdrücklich `Fam3K3.lean` als Vorlage, für B und C dazu `Fam3K2.lean` nicht (sie brauchen (K2) nur als Satz `Fam3.k2`).

### 15.3 Anmerkungen [E]

- Größe der Beweisaufträge nach Einschätzung: L-09/L-10 mittel bis groß (Polynomfunktion aus (5R.1); Rest Abschrift aus `FamFrame.lean`), `R328Fasern` mittel (Abschrift aus `Fam3K2.lean`), `R328Raeume` mittel (Abschrift aus `FamV0.lean`), `R328Einschr` mittel, `R328Buendel` mittel (reine lineare Algebra, Fallunterscheidung), `Upper3x2x8` groß, aber mechanisch (Tabellen aus der Verfahrensdatei), Runde 5 je klein bis mittel.
- Wird in Runde 2 eine Lücke in (D1) bis (D4), (E0) oder (E1) gefunden, ist sie eine Lücke im Sinn der Stufe, und nach Punkt 3 des Tors endet die Stufe, wenn sie am Ende von Runde 2 nicht geschlossen ist.
- Upper3x2x8 braucht die Verfahrensdatei aus Punkt 6 des Tors. Die Tabellen werden aus der Datei maschinell erzeugt, wie in `Upper3x2x7.lean` (SHA-256 der Datei im Kopf).

---

## 16. Eigene Proben [H]

Diese Rechnungen ersetzen nicht die Gegenprobe mit dem Rechner (Punkt 2 des Tors), die diesen Bauplan nicht sieht.

1. **(E0) und (E1) an Grenzfällen.** (E0) verlangt |Y| = 2·dim K′, also dim D = 0. Für m = 3, r = 15 (dim K′ = 6) sagt (E0) bei |Y| = 12, dass dim D_N ≤ 1 ist. Die Restfallrechnung der Stufe 11 für k = 0 (`lean/prosa/s11_familie3_bauplan.md`, 13.1) lässt dort nur dim N ∈ {0, 1} zu. Kein Widerspruch zu vorhandenen Verfahren dieser Länge.
2. **Der Hauptfall bei Länge 40.** Für m = 8, r = 40 ist dim K′ = 16; Schritt (5.0) beruht auf den Zahlen von Glied 1 für r = 39 (Fall 1 mit dim K″ = 25 und Gleichheit 78 = 50 + 28) und greift dort nicht. Ich habe nicht nachgerechnet, welche Fälle bei r = 40 auftreten.
3. **Wo die Annahme dim V_0 = 2 eingeht.** Nur in (5.8) (12 − 2 = 10), (5.9) (2 + 2 = 4) und am Schluss (5.18) (V_0 ≠ 0 im Fall (A1), dim V_0 ≥ 2 im Fall (A2)). Mit dim V_0 = 1 versagt (A2): V_0 ∩ ker f kann null sein.

---

## 17. Lücken

**Keine gefunden.** Ich habe jeden Schritt in den Abschnitten 3 bis 7 gegen seine Voraussetzungen nachgerechnet [H] oder einem Lean-Satz zugeordnet [L] (Abschnitt 8). Besonders nachgesehen:

- **(D2).** ℓ·b_0 + c = λ_1b_1 + λ_2b_2 (aus c_i = b_i − a_ib_0); damit liegt s in K′ nach (T5) für i = 1, 2. Für u wird π = κ + b_0·id auf J benutzt; die Glieder c_i·h − a_i·κ(h) stehen genau in (T5).
- **(D3).** Gilt für jedes h ∈ D_N mit ℓh ∈ D_N, ohne (SC); π(ℓ·w) fällt heraus. Term für Term addiert.
- **(D4).** (T7) gilt für jedes Verfahren und ganz J³; die Syzygie-Eigenschaft wird nicht gebraucht. c² über Nullteilerfreiheit, ohne Bedingung an die Charakteristik.
- **(E0).** Die Gleichung c_1h_1 + c_2h_2 = π(h_0) + a_1π(h_1) + a_2π(h_2) braucht, dass π auf J linear ist und a_1h_1, a_2h_2 ∈ J; auf Ω wird (c_1, c_2) ≠ 0 benutzt, auf Y c_1 = c_2 = 0.
- **(E1).** Fall B: z liegt in Ω, weil G(d) auf Y verschwindet; λ = (c_2(z), −c_1(z)) ist dann ≠ 0. dim D = 1 gibt D = K·d für jedes d ≠ 0 in D.
- **(5R).** Hilfssatz (5R.1) mit Fallunterscheidung über ker φ; die Formel für b_0 nach dem Wechsel aus `apoints_change_unit`; proportionale Formen werden nach dem Skalieren gleich (`apoint_change`, Teil 2), deshalb haben Paare mit verschiedenen a-Punkten nicht proportionale Formen.
- **(5.2) (d), (e).** Die Summe über die Fasern in Y ist eine Summe nichtnegativer ganzer Zahlen mit Wert 0. Aus dim(M_T + b_0M_T) = 2d_T folgen dim b_0M_T = d_T und M_T ∩ b_0M_T = 0.
- **(5.3).** χ_T·u ∈ M_T braucht K′ ⊆ K″ und den 𝒜-Modul K″ (T10).
- **(5.8), (5.9).** Die Zahlen 12 − 2 = 10 = dim J³_0 und 2 + 2 = 4 = dim D_N kommen aus Fall 1; beide Gleichungen sind Gleichheiten von Unterräumen über Dimensionsvergleich bei Inklusion.
- **(5.10) bis (5.12).** Auf einer Faser in Ω sind a_i, b_0, c_i, ω_12 konstant (5.1); χ_T·(f·v) = f(T)·χ_T·v für solche f. In (5.11) wird für leere T nichts gebraucht; jede Faser eines Index ist nicht leer.
- **(5.15), (5.16).** Ein Polynom vom Grad ≤ 2 mit drei Nullstellen ist null (Vandermonde, über jedem Körper). In (5.16) deckt die Fallunterscheidung alle Lagen von R, S ab, auch R = 0 oder S = 0.
- **(5.18).** In (A2) ist ker f in D_N von Kodimension 1 und V_0 ⊆ D_N; also dim(V_0 ∩ ker f) ≥ 1.

**Hinweise ohne Lückencharakter:**

1. **Zweiter Basiswechsel nicht übernommen.** Die Invarianzaussagen der Vorlage zu einem Basiswechsel nach dem Rahmen habe ich nicht nachgerechnet; (5R) macht sie überflüssig (6.4).
2. **Stärkere Wortlaute** bei (D3), (D4), (N1) und Glied 6 (9.4); nur zur stärkeren Seite.
3. **Zahlen im Typ.** Sätze aus `Fam3` mit k = 1 und `BilinearAlgorithm K 3 2 8 39` (11.1).
4. **Zweig und Workflows** (15.2, Punkt 6).
5. **Glied 7** hängt an der Verfahrensdatei aus Punkt 6 des Tors; der Bauplan legt deren Bauart nicht fest.

Wird beim Gerüst oder in einem Beweis doch ein Schritt gefunden, der nicht folgt, gilt die Regel des Protokolls: Meldung mit Begründung in einer Datei, Schließen oder Bestätigen in der nächsten Runde.

---

## 18. Dateien und Verbrauch

- Diese Datei: `lean/prosa/s12_328_bauplan.md`. Zweite Datei des Auftrags: `lean/prosa/s12_wegpruefung_vorlage.md` (Abschnitte 6.1 bis 6.3 wortgleich, davor Definitionen, vorausgesetzte Tatsachen und die Liste aus 6.0). Keine andere Datei geändert.
- Subagenten: keine. Fremdmodell-Anfragen: keine. Keine Rechnung mit einem Programm, kein Lean-Bau.
- Dauer: aus den Git-Zeitstempeln des Zweigs `claude/project-thread-l1t56s` (Basis `stufe12` bei `47f56d7`).
