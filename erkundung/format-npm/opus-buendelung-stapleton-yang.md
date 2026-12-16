Außerhalb der Stufen, ungeprüft, kein Status.

# Bündelung von Stapleton + 1 mit Yang + 1, auch in Lean (Claude Code, Opus 5.5)

Auftrag: `erkundung/format-npm/auftrag-opus-buendelung-stapleton-yang.md`.

## 0. Lesestand, Gelesenes, Abgrenzung

- **Lesestand:** `77f3190459ee8840b8ca064f5f4d1fb88ef78cef`, der erste Commit, der die Auftragsdatei enthält. Auf `main` kam er mit dem Merge `74aed8e` (Pull Request #1361) an. Mein Zweig geht von `74aed8e` ab. Zwischen beiden Commits unterscheidet sich nur `erkundung/n2n/antigravity-gegenlesung-4m-m6-m7.md`; diese Datei habe ich nicht gelesen.
- **Gelesen:**
  - `CLAUDE.md` (in der Sitzung eingeblendet) und die Auftragsdatei.
  - `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` ganz (im Folgenden S1; Nummern (1)–(14) beziehen sich darauf) und `chatgpt-stapleton-plus-zwei.md` ganz (im Folgenden S2).
  - `opus-gegenlesung-stapleton-plus-eins.md` ganz. Von `opus-gegenlesung-stapleton-plus-zwei.md` §§0–2, von `antigravity-lesung-stapleton-plus-eins.md` den Vorlauf und die Teile A und B, von `chatgpt-literaturwache-stapleton-plus-eins.md` §§0–1.
  - `erkundung/literatur/begleitchat-pruefung-stapleton-24732045.md` (zum Aufbau von Stapletons Lean-Dateien).
  - Lean, Paket Bündel: `erkundung/n2n/lean/paket-buendel/BundleStatements.lean`, `BundleSolution.lean`, `bericht.md`, `paket-buendel-astra/BundleSymmetric.lean`.
  - Lean, sonst nur Kopfkommentare, Satznamen und Signaturen: `paket-quadrat/*`, `paket-rechteck/*`, `paket-n4/*` und die Baulisten `erkundung/n2n/lean/paket-*-module.txt`. Aus `paket-425` habe ich `Bilinear425.lean` und den Kopf von `T425Dual.lean` gelesen, aus `lean/YangBounds/` `YangN4Haupt.lean` (Kopf, Lemma 10 mit `ineq1`, `lemma8`, `lemma14`), `Lemma13Prime.lean` (Kopf), `Transponiert444.lean` (`transp`), aus `lean/MatMulRank/` `Definitions.lean`, `Solution.lean` (Brücke), `YangPlusOneBundle.lean` (Kopf) und `ChallengeBundle.lean` (Satzköpfe).
- **Nicht gelesen:** `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `versuche/`, `pruefvermerke/`, `archiv/` und `begleitchat-lesenotiz-stapleton-plus-eins.md`. Der Auftrag nennt nur die Regeln 3, 5, 6, 9, 11 und 15. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
- **Rechnen:** eine ganzzahlige Profilzählung in Python (unter einer Minute) und ein Lean-Prüflauf eines Aussagenentwurfs, lokal im Scratchpad (§7). Beides zusammen dauerte unter 30 Minuten. Nichts davon liegt im Repo. Keine Fremdmodelle, keine Subagenten.

## 1. Kurzantworten

1. **Gemeinsame Aussage.** Eine einzige glatte Formel gibt es nicht, wohl aber eine natürliche gemeinsame Gestalt. Bei p = 2 ist Stapletons Formel (n+p)m + n − 2 genau Yang + 1. Bei p ≥ 3 sagt (S+1) eins mehr. Beide Sätze lassen sich mit **denselben Voraussetzungen 4 ≤ n ≤ m** formulieren. Die Fassung von (S+1) mit n ≤ m liefert mit einer kurzen Transpositionsbrücke die Prosa-Fassung und eine symmetrische Fassung. Den Entwurf habe ich in Lean kompiliert (§2, §7).
2. **Beweisvergleich.** Das Gerüst ist dasselbe: Normalform, Sternabbildungen, Sternbudget, Rückkehrabbildungen, Zweikernbarriere, Büschel. Der Fall n = 4, p = 3 aus S1 §7 deckt sich fast vollständig mit abstrakten Lemmata aus `paket-n4`. Neu sind das Multiplikationsbudget (3), der Dualraum (4) und die Mehrschnitt-Dualinklusion (5), dazu der mehrzeilige Rahmen. Die Segre-Geometrie (7) wäre in Lean die größte Hürde. Für 4 ≤ n ≤ m lässt sie sich nach meiner Rechnung durch Lemma 8 (schon in Lean) und die Kopplungsschranke (schon in Lean) ersetzen (§3.3). Das ist eine eigene, ungeprüfte Herleitung.
3. **Aufwand.** Auf diesem Weg etwa 4 000 bis 6 500 Lean-Zeilen, also ungefähr der Umfang von `paket-n4`. Die abstrakten Lemmata lassen sich übernehmen. Der konkrete Rahmen ist überall auf `Fin 2` festgelegt und braucht eine Fassung mit p Zeilen. Am heikelsten ist die Dualinklusion (5).
4. **Stapleton + 2.** Fügt sich nicht ein. S2 braucht das determinantielle Lemma (DG) mit Rangabfallorten und dem projektiven Dimensionssatz. Die Abkürzung aus §3.3 reicht dort nicht. S2 bliebe vorerst Prosa.
5. **Empfehlung.** Bündeln, als zwei Sätze gleicher Gestalt mit einer gemeinsamen Folgerung, ohne Stapleton + 2. Die Reihenfolge steht in §6: erst eine Gegenlesung der Abkürzung, dann Lean für (S+1) in Etappen, mit dem Tor bei (3)–(5), dann die gemeinsame Aussagen-Datei, dann die Einreichung. Baut die Etappe (3)–(5) nicht, kann Yang + 1 allein gehen.

## 2. Frage 1: Gemeinsame Aussage

### 2.1 Die beiden Sätze und ihre Voraussetzungen

| | Yang + 1 (`yang_plus_one_all`) | (S+1), Prosa |
|---|---|---|
| Format | ⟨n,2,m⟩ | ⟨n,p,m⟩, p ≥ 3 |
| Schranke | (n+2)m + n − 2 | (n+p)m + n − 1 |
| klassische Vorlage | Yang: (n+2)m + n − 3 | Stapleton: (n+p)m + n − 2 |
| Voraussetzungen | 4 ≤ n ≤ m | n ≥ 4, m ≥ 4, (p−1)m ≥ n−1 |
| symmetrische Fassung | `yang_plus_one_symmetric`: n, m ≥ 4 beliebig geordnet | im Entwurf §7: n, m ≥ 4 beliebig geordnet |
| Körper | jeder | jeder |

Zwei Beobachtungen:

- **Stapletons Formel bei p = 2 ist Yang + 1.** (n+2)m + n − 2 = (n+p)m + n − 2 bei p = 2. Die Lesenotiz zu Stapleton hält fest, dass sein letzter Schritt p − 1 ≥ 2 braucht. Bei p = 2 gibt seine Rechnung nur Yangs Wert. Dasselbe gilt für die S1-Kette: Mit a = p − 1 = 1 liefert (12) aus ρ ≥ d nur e ≥ d − 2, also Yangs (n+2)m + n − 3. Die Gewinne liegen also verschieden: Bei p = 2 holt man das +1 aus dem Gleichheitsfall von Yangs Ungleichung, bei p ≥ 3 aus dem Gleichheitsfall von Stapletons Ungleichung.
- **Die Bedingung (p−1)m ≥ n−1 ist entbehrlich, wenn man transponiert.** R(⟨n,p,m⟩) = R(⟨m,p,n⟩) gilt für jedes p. Für m < n gibt (S+1) an der transponierten Stelle (m+p)n + m − 1. Das ist um (p−1)(n−m) größer als (n+p)m + n − 1. Die Fassung mit n ≤ m impliziert daher die Prosa-Fassung und sogar die symmetrische Fassung für alle n, m ≥ 4. Die Literaturwache (§1 dort) zeigt außerdem: Die günstigste Orientierung eines Formats a ≤ b ≤ c ist (n,p,m) = (b,a,c), also mit n ≤ m. Die Fassung mit n ≤ m verliert nichts.

### 2.2 Vorschlag

Zwei Sätze mit gleicher Gestalt, dazu eine gemeinsame Folgerung:

- `yang_plus_one_all`: 4 ≤ n ≤ m ⟹ (n+2)m + n − 2 ≤ R(⟨n,2,m⟩) (vorhanden).
- `stapleton_plus_one_all`: 4 ≤ n ≤ m, p ≥ 3 ⟹ (n+p)m + n − 1 ≤ R(⟨n,p,m⟩) (neu).
- Gemeinsam: für 4 ≤ n ≤ m und p ≥ 2 gilt (n+p)m + n − 2 + [p ≥ 3] ≤ R(⟨n,p,m⟩). In symmetrischer Form, mit n, m ≥ 4: nm + p·max(n,m) + min(n,m) − 2 + [p ≥ 3] ≤ R(⟨n,p,m⟩).

In Worten: „Stapletons Formel gilt schon bei p = 2, und bei p ≥ 3 gilt eins mehr.“ Gegenüber der jeweiligen klassischen Schranke ist das in beiden Fällen ein Gewinn von eins. Eine Formel ohne die Fallunterscheidung [p ≥ 3] hätte ich nur künstlich, etwa mit min(p − 1, 2). Die Fassung „zwei Sätze nebeneinander und eine Folgerung“ halte ich für sauberer.

Die Lean-Aussagen stehen in §7. Ich habe sie mit Lean v4.36.0 und demselben Mathlib-Stand wie `lean/lakefile.toml` kompiliert.

## 3. Frage 2: Beweisvergleich

### 3.1 Gemeinsamer Bauplan

Bei p = 2 verläuft der Lean-Beweis für n ≥ 5 (`paket-rechteck`) als Fall a = 1 derselben Kette. Yangs (1) (`ineq1`) spielt die Rolle von (6) bei a = 1. Daraus folgt δ = 0 und dann ein gemeinsamer Kern der Dimension s ≥ m − d (`exists_common_kernel_rect`). Diesen Kern schließt das Rechteck-Paket mit der Kettenlemma-Route aus, das Paket n = 4 mit der Zweikernbarriere. Der Ausnahmefall ist in beiden Welten d = 3: für Yang + 1 ⟨4,2,m⟩ (`paket-n4`), für (S+1) ⟨4,3,m⟩ (S1 §7). Beide Ausnahmefälle laufen über dieselben Objekte ρ, δ, q, t, das Büschel f₁ + λg, die Gerade T, den Raum M und die Kopplung f_iG_j = f_jG_i.

### 3.2 Tabelle

„dieselbe“ heißt: dieselbe Aussage, und das Lean-Lemma ist abstrakt genug, um es unverändert zu benutzen. „sinngemäß“ heißt: derselbe Schritt, aber das Lean-Lemma hängt an `BilinearAlgorithm K (d+1) 2 m r` und muss für p Zeilen neu geschrieben werden. Der Beweis wird dabei im Wesentlichen abgeschrieben. Abkürzungen der Pfade: Q = `erkundung/n2n/lean/paket-quadrat/`, R = `…/paket-rechteck/`, N = `…/paket-n4/`, Z = `…/paket-425/`, Y = `lean/YangBounds/`.

| Schritt in S1 | Lean-Gegenstück (Datei, Name) | Einordnung |
|---|---|---|
| §3 Normalform: F, P₀, v_i, A_x, B_η, W surjektiv, B injektiv | Y `YangN4Haupt.lean`: `avec`, `bvec`, `fv`, `W`, `emb`, `φ`, `G1`, `G2`, `G3`; generischer Punkt R `RectGeneric.lean` `genAlgR`, Q `SquareGeneric.lean` `GField`, `Sg`, `Tg`, `prow`, `vT`, `Dg` | sinngemäß: `Fin 2` → `Fin p`, a Ableitungen ∂/∂T₀ᵢ statt einer |
| (SN) | Y `SN1`, `SN2`; R `genSN1R`, `genSN2R`, `genInjR` | sinngemäß (der Minor bleibt n×n). Die Erweiterungsinvarianz braucht man auf dem Weg aus §3.3 nicht. |
| x₀ mit voll getragenem u, q_x | Q `avecsSq_zero_ne` (x₀ = e₀); N `N4Barrier.lean` `psiU` | dieselbe |
| B ⊂ P ⊂ 𝒦, dim 𝒦 = b + m + e | Y `J_le_ker`, `finrank_J`, `finrank_Kbar` | sinngemäß (b = am statt m) |
| F_x, ρ, Basis x₀,…,x_d, D_R, U', f_i, N, I, δ, q, t | N `N4Basis.lean`: `starFamily_eq_mixF`, `isGreatest_starRank_iff`, `exists_completion`; N `N4Defect.lean` `exists_maxRank_completion`; N `N4Quotient.lean`: `kerD`, `qF`, `quotF`, `mSpace`, `tRank`, `qRank`; Y `Lemma13Prime.lean` `sCore` | abstrakte Teile dieselbe, konkrete sinngemäß |
| Alternierende Augmentation H | Y `skewSpace`, `skewExt`, `sumMap`, `Hq`; N `N4Short.lean` `Hmap` | dieselbe |
| (1) ρ ≥ d | Y `lemma14` | sinngemäß (dieselbe Koordinatenwahl, mit b ≥ d) |
| (1) k ≤ ρ + (d−1)δ | N `N4Quotient.lean` `finrank_ker_le` | dieselbe |
| §4.1 Sternbudget (2) | Y `Lemma13Prime.lean` `lemma13Prime` in verdoppelter Form (e+2)ρ + 2δ + e·l ≤ 2h. Mit l = ρ + q ist das genau (2). Für d = 3: N `star_bound`, `qRank_le_two_mul_tRank` | dieselbe Aussage, anderer Beweis (dort Basiswechsel und Quotient, in S1 Ordnungen und Mittelung) |
| §4.2 (3) Multiplikationsbudget | keins. Am nächsten kommt Yangs Lemma 10: Y `lemma10_core`, `ker_Φ`, `ineq1` | neu |
| §4.3 (4) Dualraum D^∨, G, j | keins | neu |
| §4.3 (5) Mehrschnitt-Dualinklusion R^{⊕a} ⊂ row M | keins (den Fall a = 1 gibt es nur in Prosa) | neu |
| (6) Hauptungleichung ade ≥ ah − l | Bei a = 1 ist Y `ineq1` (dm + h ≤ l + d·dim Q) genau de ≥ h − l. Bei a ≥ 2 nichts im Repo. | bei a = 1 sinngemäß, bei a ≥ 2 neu |
| §4.4 (7) Segre-Restbudget | Z `Bilinear425.lean` `exists_ne_zero_bilin_eq_zero` deckt nur den bilinearen Fall (eine Scheibe) ab. Die dreifache Segre-Fassung fehlt. | neu; für n ≤ m ersetzbar (§3.3) |
| (8) | Arithmetik | neu, klein |
| §5 Rückkehrabbildungen E_η | R `RectFamily.lean` `exists_family`, `family_injective`; N `IsFamily`, `N4Coupling.lean` `retMap`, `Gmap` | sinngemäß (Ziel U = Y^a statt Y) |
| (9) Ableitungsidentität | R `RectKern.lean` `polar_return`, `identD_rect`; Y `SatzC444Kern.lean` `IsDeriv` | sinngemäß, je innere Richtung eine Ableitung |
| §5.1 gewichtete Quadrikeninjektivität | N `N4Quadric.lean` `polar_zero`, `quad_vanish`, `quadric_injective`, `quadPolar_genAlgR` | sinngemäß. Neu ist nur, die a Gleichungen (9) über i zu verketten (bei p = 2 reicht E injektiv). |
| §5.2 Zweikernbarriere, (10) | N `N4Barrier.lean` `two_kernel_barrier`, `finrank_prodSpan_ge_of_pair`, `multi_kernel_bound`, `kernel_bound` (schon für allgemeines n) | sinngemäß (Kern in U statt Y) |
| Gleichheitsfall 𝒜B(D_R) = B, die G_i spannen U' | N `N4Coupling.lean` `finrank_Ustar`, `Ustar`, `iSup_range_Gmap_completion` | dieselbe Aussage, konkret sinngemäß |
| (11) f_iG_j = f_jG_i | N `coupling` | sinngemäß (konkret), die Folgerungen abstrakt |
| §6 ganzzahlige Reduktion, (12), (13) | Muster: Q `arith_square`, R `arith_rect`, N `n4_small_arith` (`omega`) | neu, klein |
| §7 (14) | Muster: N `n4_delta_le_one` | neu, klein |
| §7.1 Büschel: D_f = 0, C_fB_f = 0, C_fA_fB_f = 0 | N `N4Pencil.lean` `pencil_chain`, `mp_Z`, `mp_CB`, `mp_CAB`, `mp_mix`; N `N4Defect.lean` `n4_mp` | dieselbe |
| §7.1 Gerade T, C_i(T) = 0, t ≤ 2 | N `N4Branch.lean` `common_line`; N `N4Relation.lean` `comap_le_mSpace_of_sCore_eq_one` | dieselbe |
| §7.2 Ausschluss q ≤ 2 | Prosa über (7). Ersatz: schwache Fassung von (7) und N `coupling_bound` (§3.3) | Ersatz mit vorhandenem Lemma |
| §7.3 q = 4 | N `coupling_bound` gibt sofort 2q ≤ 3t, also kein q = 4 bei t = 2. Wörtlich nach S1: N `coupling_bound_disjoint`, `disjoint_of_qRank_eq_two_mul`, `n4_range_Gmap_le_mSpace_of_disjoint` | dieselbe |
| §7.4 q = 3: A_f(T) ⊂ T, G_i(D_R) ⊂ M₀ | N `N4Relation.lean` `map_mSpace_le`, `range_G_zero_le_mSpace`; N `N4Branch.lean` `star_line_inv`; N `N4Pencil.lean` `finite_finrank_range_lt` | dieselbe. Neu ist allenfalls ein kleines Lemma: Ein Büschel mit t = 2, q = 3 hat ein Glied vom Rang 2 modulo I (S1 §7.4, Rang-eins-Räume). |
| Endsatz | Y `YangN3Teil2.lean` `removeZeroAlpha` (für jedes Format); Muster R `rect_bound_of_alpha_ne_zero`; Brücke `MatMulRank.tensorRank_eq_yangBounds` | dieselbe |

### 3.3 Eine Abkürzung um die Segre-Geometrie (eigene Herleitung, ungeprüft)

Die Opus-Gegenlesung nennt (7) die größte Hürde für Lean (dort §8). Für 4 ≤ n ≤ m geht es nach meiner Rechnung ohne den projektiven Dimensionssatz. Das ist das wichtigste Ergebnis dieses Berichts für die Aufwandsfrage. Es ist nicht gegengelesen.

**Schwache Fassung von (7).** Es gilt stets

  j + B_* ≥ m + d.   (7w)

*Herleitung.* Sei ι₁: X⊗Y → X⊗U die Einbettung in die erste Scheibe, η = (y, 0, …, 0). Dann gelten:

- Das Bild ι₁*(row M) ist row(M∘ι₁). Seine Dimension ist dim Σ_{i=0}^{d} q_{x_i}B(S₁) mit S₁ = {B_{(y,0,…,0)}}.
- Nach (5) gilt row M = R^{⊕a} ⊕ C mit dim C = B_*. Außerdem ist ι₁*(R^{⊕a}) = R. Also ist dim ι₁*(row M) ≤ j + B_*.
- Lemma 8 (Yang; Y `lemma8`; nach der Lesenotiz zu Stapleton steht es dort für jedes p) gibt dim Σ_i q_{x_i}B(S) ≥ dim S + d für jeden Unterraum S ≠ 0. Es braucht nur (SN) über F, keinen algebraischen Abschluss. Mit dim S₁ = m folgt (7w).

Der Beweis von `lemma8` benutzt nichts Besonderes an p = 2 (SN1, SN2 und ein Fahnenargument). Er überträgt sich wörtlich auf `Matrix (Fin p) (Fin m) K`. Gegenüber (7) fehlt (7w) der Summand a − 1. Bei a = 1 ist (7w) gerade Lemma 8′ (l ≥ d).

**Allgemeiner Fall, (d,a) ≠ (3,2), 4 ≤ n ≤ m.** Wie in S1 §6 folgen e = d − 1, ρ = d und (13). (8) gilt ohne Zweigbedingung:

  j + B_* ≤ m + d + [1 − (a−1)(d−2)/2]q − (a−1)δ.

Mit (7w) folgt [1 − (a−1)(d−2)/2]q ≥ (a−1)δ. Außerhalb von (3,2) ist (a−1)(d−2) ≥ 2. Die linke Seite ist also ≤ 0, und es folgt δ = 0. Dann gibt (1) k ≤ ρ = d. Wegen am ≥ 2m ≥ 2n = 2d + 2 gilt s = am − k ≥ d + 2 ≥ 2. Nach (10) ist dann k ≥ 2d − 1 > d, ein Widerspruch. Weder (7) noch die Fallunterscheidung nach j noch die Liste mit C(a−1) ≤ 1 werden gebraucht.

**Fall n = 4, p = 3.** (14) folgt wie in S1. (8) und (7w) geben m + 3 ≤ j + B_* ≤ m + 2 + q − t, also q ≥ t + 1. Mit t = ⌈q/2⌉ aus §7.1 bleiben q ∈ {2, 3, 4}. Im Gleichheitsfall von (10) ist dim U_* = k = 5 = dim U'. Die Kopplungsschranke `coupling_bound` (N4Relation, Lemma 1 dort), dim U_* + 2q ≤ 3t + dim U', gibt dann 2q ≤ 3t. Das schließt q = 2 (t = 1) und q = 4 (t = 2) aus. Es bleibt q = 3, t = 2, und das schließt S1 §7.4 aus, mit den Lemmata der Tabelle.

**Ganzzahlige Gegenprobe.** Ich habe alle Profile (e, ρ, δ, q, k, t) abgezählt, die (1), (2), (4), (5) als B_* ≥ 0, (6), (8), (7w), (10) und l ≤ m + e erfüllen. Für d = 3 kommen (S_t), q ≤ 2t, t ≤ ρ − 1 bei δ ≥ 1 und die Kopplungsschranke hinzu. Bereich: n = 4…12, p = 3…5, m = 4…8, (p−1)m ≥ n−1. Ergebnis:

- Für n ≤ m bleibt nur (e, ρ, δ, q, k, t) = (2, 3, 1, 3, 5, 2) bei n = 4, p = 3. Das ist der Fall, den S1 §7.4 strukturell ausschließt.
- Mit (7) statt (7w) und ohne Kopplungsschranke kommt bei n = 4, p = 3 für m ≥ 5 das Profil mit q = 4 hinzu, wie in der Opus-Gegenlesung §6. Mit (7w) allein, ohne Kopplungsschranke, kommen q = 2 und (für m ≥ 5) q = 4 hinzu.
- Für n > m bleiben mit (7w) Profile übrig, genau bei (p−1)m ∈ {n−1, n}, zum Beispiel ⟨8,3,4⟩ und ⟨9,3,4⟩ mit δ = 0, k = ρ = d, s ≤ 1. Dort braucht die Prosa die volle Fassung von (7). Diese Formate deckt aber die Transposition ab (§2.1), mit dem größeren Wert.

Die Zählung prüft nur die Arithmetik, nicht die Herleitung von (7w).

**Was zu prüfen wäre:** die Gleichung ι₁*(row M) = row(M∘ι₁), die Schranke dim ι₁*(row M) ≤ j + B_* aus (5) und die Übertragung von Lemma 8 auf p Zeilen. Außerdem die Anwendung von `coupling_bound` mit U' = U/D_R, D = D_R und G_i aus (11).

**Eine offene Nebenfrage:** Gebraucht wird letztlich nur die Kombination von (4), (5), (7w) und (8), also (a−1)h ≤ l − d + (a−1)de. Ob sich diese Ungleichung direkt durch eine Zählung wie in Yangs Lemma 10 erhalten lässt, ohne den Dualraum aus (3)–(5), habe ich nicht untersucht. Wenn ja, fiele das heikelste neue Stück weg.

## 4. Frage 3: Aufwand

### 4.1 Rahmen

Die vorhandene Infrastruktur trägt, aber nur ihr abstrakter Teil unverändert. Alles, was an `alg : BilinearAlgorithm K (d+1) 2 m r` hängt, ist auf `Fin 2` und auf Y = `Fin m → K` festgelegt: `YangN4Haupt` (Objekte, Lemma 10, Lemma 8, Lemma 14), `RectGeneric`/`SquareGeneric` (generischer Punkt mit `Tg : Matrix (Fin 2) (Fin 2)`), `RectFamily`, `RectKern`, `N4Quadric`, `N4Barrier`, `N4Basis`, `N4Coupling` und die n4-Anwendungen in `N4Quotient`, `N4Defect`, `N4Branch`. Für p ≥ 3 braucht es also einen eigenen konkreten Rahmen mit p Zeilen und U = `Matrix (Fin a) (Fin m) K`. Die Beweise lassen sich dabei weitgehend abschreiben. Abstrakt und direkt verwendbar sind `Lemma13Prime`, `YangN4Lemma13`, die abstrakten Teile von `N4Quotient`, `N4Pencil`, `N4Defect`, `N4Relation` und `N4Branch`, außerdem `removeZeroAlpha`. Der generische Punkt braucht a Ableitungen. An einer Stelle ändert sich die Bedingung: (Dp)·v ≠ 0 wird zur Invertierbarkeit der a×a-Matrix ((∂ᵢP₀)·v_j). Alternativ nimmt man die Prosa-Normalform P₀ = (1, z), v_i = e_i − z_i e₀.

### 4.2 Schätzung auf dem Weg aus §3.3

Zur Eichung: `paket-quadrat` 1 531 Zeilen, `paket-rechteck` 1 462, `paket-n4` 5 490, `YangN4Haupt.lean` 1 416, `Lemma13Prime.lean` 378.

| Etappe | Inhalt | neu oder angepasst | Zeilen (Schätzung) |
|---|---|---|---|
| E1 | mehrzeilige Normalform, generischer Punkt mit a Ableitungen, SN1/SN2, Objekte W, J = B, Kbar, Fq, Lq, Hq; Lemma 8, Lemma 14, Basisinvarianz | angepasst | 1 200–1 800 |
| E2 | (3), (4), (5): Hadamard-Spanne 𝒜, 𝒦, 𝒜𝒦, D^∨, G, R, row M, gemischte Brent-Identitäten, Orthogonalität im Koordinatenraum, Spann der voll getragenen q_v | neu | 700–1 200 |
| E3 | Rückkehrabbildungen nach U, (9) mit a Ableitungen, gewichtete Quadriken, Zweikernbarriere, (P_s), (Gdim), Kopplung (11) | angepasst | 1 000–1 500 |
| E4 | Arithmetik (6), (8), (7w), (12), (13) und der allgemeine Ausschluss (d,a) ≠ (3,2) | neu, klein | 200–400 |
| E5 | Fall ⟨4,3,m⟩: Anbindung an die abstrakten n4-Lemmata, Glied vom Rang 2 | Anbindung | 500–800 |
| E6 | Endsatz, Brücke, Transposition (§7, schon ohne `sorry`), Aussagen-Datei, Bauliste | neu, klein | 200–300 |
| | **zusammen** | | **etwa 4 000–6 500** |

Mit der vollen Segre-Fassung (7) statt (7w) kämen 500 bis 1 000 Zeilen hinzu. Man müsste `Bilinear425` von zwei auf drei Faktoren mit gemischten Graden erweitern. Das brauchte man nur für die Prosa-Fassung mit n > m. Die Transposition macht es überflüssig.

### 4.3 Heikelste Stelle

Die Dualinklusion (5) in E2. Dort kommen zusammen:

- Hadamard-Produkte von Unterräumen,
- die Identifikation Ŵ*: (X⊗Y)* ≅ 𝒦^⊥,
- Orthogonalräume bezüglich des Standardskalarprodukts in F^r mit ihren Dimensionsformeln,
- und das Argument, dass die v mit voll getragenem q_v ganz X erzeugen (ein Vektorraum über einem unendlichen Körper ist keine endliche Vereinigung echter Hyperebenen).

Mathematisch ist (5) zweimal gelesen worden. In Lean gibt es dafür kein Vorbild im Repo. An zweiter Stelle steht E5. Dort muss die Anbindung an `paket-n4` die Rollen genau treffen: U' = U/D_R, `kerD f = ⊥`, `mSpace f = (sSpace f).comap (f 0)` und die maximale Rangrichtung.

Stapletons eigene Lean-Dateien (`MasterBound.lean` u. a.) liegen nicht im Repo und sind nach der Lesenotiz unvollständig. Sie beweisen (6) über eine Zählung wie in Lemma 10. Für (7w) braucht man aber (5) trotzdem. Ob man sie überhaupt verwenden darf, ist eine Lizenzfrage nach Abschnitt 11.3 des Protokolls, die ich nicht entscheide.

## 5. Frage 4: Stapleton + 2

Die Teilfamilie fügt sich nicht in dieselbe Formalisierung. Sie bliebe vorerst Prosa. Gründe:

- S2 baut auf S1 auf (kürzere Längen sind durch S1 ausgeschlossen; Normalform, (1)–(10) werden übernommen). Eine Lean-Fassung käme also frühestens nach der von (S+1).
- Der tragende neue Schritt ist (DG): ein Rangabfallort einer linearen Matrixfamilie, eine Inzidenz als Vektorbündel darüber und der projektive Dimensionssatz. Bei n = p = 5 wird (DG) mit v = 2 gebraucht. Schon (DG) mit v = 1 ist die volle Fassung von (7). Im Repo deckt `Bilinear425` nur den bilinearen Fall ab.
- Die Abkürzung aus §3.3 hilft hier nicht. (G+) wird für w ≤ 0 gebraucht. Dort gibt (7w) nur l ≥ d + (a−1)w ≤ d, also nichts Neues.
- Gut übertragbar wäre (Q-out): Die Quadrikenzählung gibt es in Lean (N `N4Short.lean` `quad_linearIndependent`, Q `two_mul_card_UTIdx`).

Grobe Schätzung für S2 zusätzlich zu (S+1): 1 500 bis 3 000 Zeilen. Der größte Teil ginge in eine determinantielle Erweiterung von `Bilinear425`. Wie weit Mathlib dabei trägt, ist unsicher.

## 6. Frage 5: Empfehlung

**Bündeln, ja.** Ich würde beide als eine Geschichte einreichen: „die klassische Schranke plus eins für jede innere Dimension p ≥ 2“. Die Form sind zwei Sätze mit derselben Gestalt 4 ≤ n ≤ m, eine gemeinsame Folgerung und symmetrische Fassungen (§2.2). Die Beweise bleiben getrennt. Gemeinsam sind die Aussagen-Datei und das Gerüst, nicht der Beweis. Stapleton + 2 gehört nicht ins Bündel.

**Reihenfolge:**

1. **Gegenlesung der Abkürzung** aus §3.3 (schwache Fassung (7w) über Lemma 8; `coupling_bound` statt (7) in §7.2/7.3). Das geht schnell. Sie entscheidet, ob Lean ohne algebraische Geometrie auskommt.
2. **Lean für (S+1)** in den Etappen E1 bis E6. Das **Tor** liegt nach E2, also bei (3)–(5): Baut E2 nicht in vertretbarer Zeit, wird Yang + 1 allein eingereicht und (S+1) bleibt Prosa.
3. **Gemeinsame Aussagen-Datei** mit `yang_plus_one_all`, `stapleton_plus_one_all` und der Folgerung (Entwurf §7). Der Name „Bundle“ ist im Hauptbaum schon für ⟨3,2,m⟩ vergeben (`MatMulRank/ChallengeBundle.lean`, `YangPlusOneBundle.lean`). Ich würde einen anderen Namen wählen, etwa `PlusOne`.
4. **Literaturwache** für (S+1) erneuern. Nazarov (2023) ist dort noch offen.
5. **Einreichung** des Bündels nach der Regel „erst Lean, dann die Einreichung“.

Ist der Zeitpunkt für Yang + 1 wichtiger als das Bündel, geht auch umgekehrt: Yang + 1 jetzt allein, (S+1) später als eigener Satz. Die Aussagen sind unabhängig.

## 7. Lean-Entwurf (kompiliert, nicht im Repo)

Geprüft mit `lake env lean` in einem eigenen Projekt im Scratchpad: Toolchain `leanprover/lean4:v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (wie `lean/lakefile.toml`), Mathlib-Cache über `lake exe cache get`. Kopf und gemeinsamer Definitionsblock sind zeichengleich mit `lean/MatMulRank/Definitions.lean` (mit `diff` geprüft). Nur für `Matrix.transpose_sum` in der Transpositionsbrücke kommt der Import `Mathlib.Data.Matrix.Basic` hinzu. Die beiden Satzköpfe allein kompilieren auch mit genau den vier Importen von `Definitions.lean`.

Ausgabe des Laufs:

```
Draft/Statements.lean:54:8: warning: declaration uses `sorry`
Draft/Statements.lean:60:8: warning: declaration uses `sorry`
'MatMulRank.tensorRank_transpose' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.stapleton_plus_one_symmetric' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'MatMulRank.stapleton_plus_one_prose' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'MatMulRank.plus_one_bundle' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
```

Die beiden `sorry` sind die beiden Satzköpfe. `yang_plus_one_all` ist hier nur als Kopf kopiert; sein Beweis liegt in `BundleSolution.lean`. Die Transpositionsbrücke für beliebiges p ist ohne `sorry`. Die drei Folgerungen benutzen nur die beiden Satzköpfe. sha256 der geprüften Datei: `f08433e3aca9f807a5f3f91ed37023d356a8fde2a00515299e96a36bbf00d7c8`.

```lean
module
-- Draft, outside the repository. Außerhalb der Stufen, ungeprüft, kein Status.

public import Mathlib.Algebra.Field.Defs
public import Mathlib.Algebra.Module.LinearMap.Defs
public import Mathlib.Data.Matrix.Mul
public import Mathlib.Order.Lattice.Nat
-- only for `Matrix.transpose_sum` in the transposition lemma:
public import Mathlib.Data.Matrix.Basic

@[expose] public section

-- BEGIN SHARED DEFINITIONS (identical in MatMulRank/Challenge.lean and MatMulRank/Definitions.lean)
-- (block of `lean/MatMulRank/Definitions.lean`, character for character; omitted here)
-- END SHARED DEFINITIONS

namespace MatMulRank

universe u

/-! ## Statements (draft): the two "+1" theorems with the same hypothesis shape -/

/-- Yang plus one (statement of `paket-buendel/BundleStatements.lean`, copied; proved there). -/
theorem yang_plus_one_all (K : Type u) [Field K] (n m : ℕ) (hn : 4 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + n - 2 ≤ tensorRank K n 2 m := by
  sorry

/-- **Stapleton plus one, optimally oriented** (draft): over every field `K`, for all
`4 ≤ n ≤ m` and `p ≥ 3`: `(n + p) m + n − 1 ≤ R_K(⟨n, p, m⟩)`. -/
theorem stapleton_plus_one_all (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 3 ≤ p)
    (hm : n ≤ m) :
    (n + p) * m + n - 1 ≤ tensorRank K n p m := by
  sorry

/-! ## Consequences (no further `sorry`) -/

/-- Transposition of matrices as a linear map. -/
def trL (K : Type u) [Field K] (a b : ℕ) : Matrix (Fin a) (Fin b) K →ₗ[K] Matrix (Fin b) (Fin a) K where
  toFun X := X.transpose
  map_add' X Y := Matrix.transpose_add X Y
  map_smul' c X := Matrix.transpose_smul c X

/-- The transposed algorithm `(β_t(Xᵀ), α_t(Yᵀ), C_tᵀ)` for any inner dimension. -/
def BilinearAlgorithm.transp {K : Type u} [Field K] {n p m r : ℕ}
    (alg : BilinearAlgorithm K n p m r) : BilinearAlgorithm K m p n r where
  alpha t := (alg.beta t).comp (trL K m p)
  beta t := (alg.alpha t).comp (trL K p n)
  coeff t := (alg.coeff t).transpose
  correct X Y := by
    have h := alg.correct Y.transpose X.transpose
    rw [← Matrix.transpose_mul] at h
    have h2 := congrArg Matrix.transpose h
    rw [Matrix.transpose_transpose] at h2
    rw [h2, Matrix.transpose_sum]
    refine Finset.sum_congr rfl fun t _ => ?_
    rw [Matrix.transpose_smul]
    exact congrArg (· • (alg.coeff t).transpose) (mul_comm _ _)

/-- Transposition: `R_K(⟨n, p, m⟩) = R_K(⟨m, p, n⟩)` for every inner dimension `p`. -/
theorem tensorRank_transpose (K : Type u) [Field K] (n p m : ℕ) :
    tensorRank K n p m = tensorRank K m p n := by
  unfold tensorRank
  congr 1
  ext r
  exact ⟨fun ⟨a⟩ => ⟨a.transp⟩, fun ⟨a⟩ => ⟨a.transp⟩⟩

/-- Stapleton plus one with unordered outer dimensions: `n, m ≥ 4`, `p ≥ 3`. -/
theorem stapleton_plus_one_symmetric (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n)
    (hm : 4 ≤ m) (hp : 3 ≤ p) :
    n * m + p * max n m + min n m ≤ tensorRank K n p m + 1 := by
  rcases Nat.le_total n m with h | h
  · have hb := stapleton_plus_one_all K n p m hn hp h
    rw [Nat.add_mul] at hb
    rw [max_eq_right h, min_eq_left h]
    omega
  · have hb := stapleton_plus_one_all K m p n hm hp h
    rw [Nat.add_mul, Nat.mul_comm m n] at hb
    rw [tensorRank_transpose K n p m, max_eq_left h, min_eq_right h]
    omega

/-- The statement (S+1) of the prose, with its hypotheses `n ≥ 4, p ≥ 3, m ≥ 4,
(p − 1) m ≥ n − 1`; the last one is not used. -/
theorem stapleton_plus_one_prose (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 3 ≤ p)
    (hm : 4 ≤ m) (_h : n - 1 ≤ (p - 1) * m) :
    (n + p) * m + n - 1 ≤ tensorRank K n p m := by
  rcases Nat.le_total n m with h | h
  · exact stapleton_plus_one_all K n p m hn hp h
  · have hb := stapleton_plus_one_symmetric K n p m hn hm hp
    rw [max_eq_left h, min_eq_right h] at hb
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le h
    have hk : k ≤ p * k := Nat.le_mul_of_pos_left k (by omega)
    have e1 : (m + k + p) * m = (m + k) * m + p * m := Nat.add_mul _ _ _
    have e2 : p * (m + k) = p * m + p * k := Nat.mul_add _ _ _
    omega

/-- **Bundle**: one statement for inner dimension `p ≥ 2` and `4 ≤ n ≤ m`:
`(n + p) m + n − 2` for `p = 2` (Yang plus one) and one more for `p ≥ 3`
(Stapleton plus one). -/
theorem plus_one_bundle (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 2 ≤ p)
    (hm : n ≤ m) :
    (n + p) * m + n - 2 + (if 3 ≤ p then 1 else 0) ≤ tensorRank K n p m := by
  split_ifs with h3
  · have := stapleton_plus_one_all K n p m hn h3 hm
    omega
  · obtain rfl : p = 2 := by omega
    simpa using yang_plus_one_all K n m hn hm

end MatMulRank
```

Anmerkungen zum Entwurf:

- `-` ist die natürliche Subtraktion. Für n ≥ 4 schneidet sie in keinem der Sätze ab.
- `stapleton_plus_one_prose` zeigt, dass die Prosa-Fassung aus der Fassung mit n ≤ m folgt. Ihre Bedingung (p−1)m ≥ n−1 wird dabei nicht benutzt.
- Andere Permutationen des Formats (innere Dimension nicht die kleinste) brauchen eine zyklische Symmetrie. Die ist mehr Arbeit als die Transposition und für das Bündel nicht nötig, solange man die Formate in günstiger Orientierung angibt.
- In einer echten Aussagen-Datei stünden die beiden Satzköpfe allein, wie in `BundleStatements.lean`. Die Folgerungen gehörten in die Lösungsdatei.

## 8. Offenlegung

- Ich habe keine Datei außer diesem Bericht angelegt oder geändert. Keine Lean-Datei liegt im Repo. Das Lean-Projekt, die Toolchain (von Hand aus den GitHub-Releases installiert) und das Zählskript liegen nur im Scratchpad der Sitzung.
- §3.3 ist eine eigene Herleitung ohne Gegenlesung. Die Tabelle in §3.2 stützt sich auf Kopfkommentare und Signaturen der Lean-Dateien, nicht auf eine Zeile-für-Zeile-Lesung der Beweise. Die Zeilenzahlen in §4.2 sind Schätzungen nach dem Umfang der vergleichbaren Pakete.
- Keine Fremdmodelle, keine Subagenten. Die Arbeit dauerte deutlich unter einer Sitzungsstunde.
