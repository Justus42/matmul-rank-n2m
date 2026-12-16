Außerhalb der Stufen, ungeprüft, kein Status.

# Stapleton + 1 in Lean, Etappen E1 und E2 (Claude Code, Opus 5.5)

Auftrag: `erkundung/format-npm/auftrag-opus-lean-stapleton-plus-eins-e1-e2.md`.

## 0. Lesestand, Gelesenes, Abgrenzung

- **Lesestand:** `d28d5e6929d2821b989fd96916e2a6502c68bb0f`, der erste Commit auf `main`, der die Auftragsdatei enthält. Auf `main` kam er mit dem Merge `a247424` (Pull Request #1372). Mein Zweig geht von `a247424` ab. Zwischen beiden Commits gibt es keinen Unterschied im Dateibaum.
- **Gelesen:**
  - `CLAUDE.md` (in der Sitzung eingeblendet) und die Auftragsdatei.
  - `erkundung/format-npm/opus-buendelung-stapleton-yang.md` ganz (im Folgenden „Plan“) und `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` ganz (im Folgenden S1; Nummern (1)–(14) beziehen sich darauf).
  - Lean im Hauptbaum, nur lesend: `lean/YangBounds/YangN4Haupt.lean` (Abschnitte `Skew`, `Objects`, `Basics`, `Lemma8`, `Lemma15` mit `lemma14`, `Lemma6`, dazu `skew_sum_eq_zero`), `lean/YangBounds/Basic.lean` (Kopf), aus `YangN3Teil2.lean` und `YangN3Teil3.lean` die Signaturen der benutzten Hilfssätze, aus `lean/MatMulRank/Definitions.lean` den gemeinsamen Definitionsblock (mit `diff` verglichen).
  - Erkundung: `erkundung/n2n/lean/paket-n4/N4Basis.lean` (Abschnitte `Invariance`, `Star`, `Completion`, `StarFamily`, `Exists`), `paket-rechteck/RectGeneric.lean` (Kopf), `paket-buendel/BundleStatements.lean`, die Baulisten `erkundung/n2n/lean/paket-*-module.txt`, `.github/workflows/erkundung-n2n.yml` und `.github/scripts/erkundung_pakete.py`.
  - `versuche/`: nur die Dateinamen durchsucht; einschlägig wäre allein `V-NPM-kneser-rest-gross-j.md` (Stapleton + 2, nicht Gegenstand hier), davon den Kopf.
- **Nicht gelesen:** `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`, die Gegenlesungen #1298 und #1303 sowie `erkundung/n2n/antigravity-gegenlesung-astra-s0.md`. Der Auftrag nennt nur die Regeln 3, 5, 6, 9, 11 und 15 von `CLAUDE.md`. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
- **Keine Fremdmodelle, keine Subagenten.** Rechenblöcke (lokale `lake build`-Läufe) jeweils unter 30 Minuten.

## 1. Dateien

Alle neu, alle unter `erkundung/format-npm/lean/`. Unter `lean/` habe ich nichts geändert.

| Datei | Zeilen | Inhalt | sha256 |
|---|---:|---|---|
| `paket-stapleton/PlusOneStatements.lean` | 102 | Aussagen-Datei: `MatMulRank.stapleton_plus_one_all` mit `sorry` | `a9606e78…644f` |
| `paket-stapleton/PlusOneFrame.lean` | 409 | E1: Objekte mit p = a + 1 Zeilen, SN1/SN2, G1–G5, `finrank_J`, `finrank_Kbar`, Lemma 8, Lemma 14 | `99c499a5…6056` |
| `paket-stapleton/PlusOneNormal.lean` | 324 | E1: starke Normalisierung (Yangs Lemma 6) mit p Zeilen, `exists_normalized` | `c33d8f18…336f` |
| `paket-stapleton/PlusOneBasis.lean` | 164 | E1: Sternabbildungen F_x, Basisinvarianz von l, h, D_R, ρ | `6fdcf9ca…efa6` |
| `paket-stapleton/PlusOneBudget.lean` | 236 | E2: Multiplikationsbudget (3), abstrakt in einer kommutativen K-Algebra | `83aab9f5…c8e8` |
| `paket-stapleton/PlusOneDual.lean` | 485 | E2: (3) konkret, Dualraum (4), Dualinklusion (5), B_* ≥ 0, Hauptungleichung (6) | `3c81016e…aa8b` |
| `paket-stapleton-module.txt` | 33 | Bauliste | `17c3c5e8…e817` |
| `paket-stapleton/bericht.md` | | dieser Bericht | |

Die vollen Prüfsummen gibt `sha256sum` auf dem Zweig; die Tabelle kürzt sie.

Außerdem habe ich `.github/workflows/erkundung-n2n.yml` knapp geändert (§4).

## 2. Aussagen-Datei

`PlusOneStatements.lean` folgt dem Muster von `paket-buendel/BundleStatements.lean`: dieselben vier Mathlib-Importe wie `MatMulRank/Definitions.lean`, der gemeinsame Definitionsblock zeichengleich (mit `diff` gegen `lean/MatMulRank/Definitions.lean` geprüft), dann allein der Endsatz nach Plan §7:

```lean
theorem stapleton_plus_one_all (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 3 ≤ p)
    (hm : n ≤ m) :
    (n + p) * m + n - 1 ≤ tensorRank K n p m := by
  sorry
```

Den Namen `PlusOne…` habe ich gewählt, weil `Bundle` im Hauptbaum vergeben ist. Die Datei kompiliert lokal mit genau einer Warnung („declaration uses `sorry`“, Zeile 97). Wie `BundleStatements.lean` steht sie nicht in der Bauliste, denn sie enthält `sorry`. Die Folgerungen des Plans (Transposition, symmetrische Fassung, Bündelsatz) gehören in die spätere Lösungsdatei (E6) und stehen nicht hier.

## 3. Was formalisiert ist

### 3.1 Rahmen und Übersetzung

Das Algorithmusobjekt ist `alg : BilinearAlgorithm K (d + 1) (a + 1) m r` aus `YangBounds.Basic`, also n = d + 1, p = a + 1. Ich folge Yangs Rahmen aus `YangN4Haupt.lean`, nicht dem generischen Punkt von S1:

- Die innere Zeile ist P₀ = e₀, die inneren Spalten sind v_i = e_i. Dann gilt A_x = `avec alg (x e₀ᵀ)` und B_η = `bvec alg (emb η)`. Dabei ist `emb η` die (a+1)×m-Matrix mit Zeile 0 gleich null und Zeile i+1 gleich η_i.
- S1 teilt durch u = A_{e₀} (q_x = A_x/u). Hier wird wie bei Yang stattdessen mit u multipliziert: J = u·B = `range (φ alg 0)`, ker W = u·𝒦, `φ alg i η` = A_{e_i} B_η. Unter SN1 ist die Multiplikation mit u invertierbar; alle Dimensionen stimmen überein. Nur 𝒜 wird wie in S1 aus `qv k = A_{e_k}/u` gebildet (`Asp`).
- (SN) aus S1 §3 steht hier als SN1 (u ohne Nulleintrag) und SN2 (für v ≠ 0 sind f_0(v), …, f_d(v) linear unabhängig). Erreicht wird beides wie bei Yang durch eine generische Basiswahl über einem unendlichen Körper (`exists_normalized`). Der Übergang zu einem unendlichen Körper gehört in den Endsatz (E6), wie im Hauptbaum.

### 3.2 E1

| S1 bzw. Plan | Lean | Herkunft |
|---|---|---|
| Normalform, (SN) | `PlusOneFrame`: `SN1`, `SN2`; `PlusOneNormal`: `lemma6`, `exists_normalized` | Kopie von `YangN4Haupt` (Abschnitt `Lemma6`), `Fin 2` → `Fin (a+1)`; `exists_vecMul_ne_zero'` kopiert aus `YangN3Teil2` |
| Objekte A_x, B_η, W, J = u·B, ker W/J, F_i, L, H | `avec`, `bvec`, `prodMap`, `fv`, `W`, `top`, `emb`, `φ`, `J`, `π`, `Kbar`, `Fq`, `Lq`, `Hq` | Kopie von `YangN4Haupt` (`Objects`); `emb` neu für U = Y^a |
| W surjektiv, B injektiv, dim 𝒦 = b + m + e | `G1`, `G2`, `G3`, `G5`, `finrank_J` (dim J = a·m), `finrank_Kbar`; `finrank_ker_W` in `PlusOneDual` | Kopie von `YangN4Haupt` (`Basics`) |
| P₀ v_i = 0, f_i(U) ⊆ ker W | `eA_mul_emb`, `φ_mem_ker`, `J_le_ker` | Kopie |
| Lemma 8 | `lemma8` | Kopie von `YangN4Haupt.lemma8`; der Beweis ist unverändert, nur der Typ von S |
| Lemma 14, ρ ≥ d (S1 (1), erster Teil) | `lemma14` (Voraussetzung d ≤ a·m) | Kopie von `YangN4Haupt.lemma14`, m → a·m |
| F_x, ρ = max_x rk F_x | `starMap`, `starMap_eq_sum`, `finrank_starMap`, `isGreatest_starRank_iff` | Kopie aus `paket-n4/N4Basis.lean` (`Star`) |
| Basiswahl mit festem x₀, Invarianz von l, h, D_R, ρ | `range_sumMap_starFamily`, `finrank_skewExt_starFamily`, `iInf_ker_starFamily`, `range_rkComb_starFamily`, `commonKer_eq_iInf_starMap` | Kopie aus `N4Basis.lean` (`StarFamily`); die abstrakten Sätze `N4.range_sumMap_mixF_eq`, `N4.finrank_range_skewExt_mixF_eq`, `N4.iInf_ker_mixF_eq`, `N4.range_rkComb_mixF`, `N4.tailMat`, `N4.linearIndependent_cons_iff`, `N4.exists_completion` per Import, unverändert |

Unverändert per Import aus dem Hauptbaum benutzt: `skewSpace`, `skewExt`, `sumMap`, `skew_sum_eq_zero`, `rkComb`, `coordZero`, `exists_coords`, `unitMatrix_mul_apply` (alle `YangN4Haupt`); `flag`, `cancel_left`, `finrank_map_add_finrank_inf_ker`, `finrank_map_mkQ_add` (`YangN3Teil3`); `changeBasis`, `removeZeroAlpha` und die Polynomfunktionen (`YangN3Teil2`). Diese sind schon für jede innere Dimension formuliert.

### 3.3 E2 (das Tor)

**(3) Multiplikationsbudget.** Abstrakt in `PlusOneBudget.lean`, für eine endlichdimensionale kommutative K-Algebra V (später Hadamard-Produkte in `Fin r → K`). Produkte von Unterräumen sind die `Submodule`-Produkte von Mathlib. Gegeben q : Fin (d+1) → V mit q 0 = 1, β : U → V, B = range β, P = 𝒜B und 𝒦 ⊇ P:

- `mulP_budget`: dim 𝒜P + h + d·dim B ≤ (d+1)·dim P. Das ist S1 §4.2, erster Schritt: (P/B)^d → 𝒜P/P ist surjektiv, und sein Kern enthält das Bild von H.
- `finrank_mul_le_of_le`: dim 𝒜𝒦 + n·dim P ≤ dim 𝒜P + n·dim 𝒦. Das ist der zweite Schritt: 𝒜 ⊗ 𝒦/P erzeugt 𝒜𝒦/𝒜P.
- `mul_budget`: dim 𝒜𝒦 + h + d·dim B ≤ (d+1)·dim 𝒦.

Konkret in `PlusOneDual.lean`: `mul_budget_alg` (mit `Fmap_eq`: die abstrakten F_i sind Yangs `Fq`) und `mul_budget_num`, also dim 𝒜𝒦 + h ≤ b + n(m+e) für r = (n+p)m + e. Das ist S1 (3) wörtlich.

**(4) Dualraum.** `orth` ist das Orthogonal bezüglich des Standardskalarprodukts. `finrank_orth` gibt dim S^⊥ + dim S = r (über `Module.Dual` und `dualAnnihilator`). Dazu `Dv` = (𝒜𝒦)^⊥ und `Gsp` = 𝒜·D^∨. Bewiesen sind:

- `Dv_le_Gsp` (wegen 1 ∈ 𝒜);
- `Gsp_le_orth_ker` (G ⊆ 𝒦^⊥);
- `dual_budget`;
- `dual_budget_num`: m + h ≤ j + d·e, also S1 (4): j ≥ m − de + h.

**(5) Mehrschnitt-Dualinklusion.** X ⊗ Y steht als (d+1)×m-Matrizen, (X ⊗ U) als `Fin a → Matrix`, der Ausgabedual über die Frobenius-Paarung `frob`, W* als `Wdual`/`WdualL`. Die Produktabbildung ist `Mmap` (S1: M, mal u). Ergebnisse:

- `dual_inclusion`: Für jedes Z ∈ ker M, jeden Schnitt i und jedes Φ mit W*Φ ∈ G gilt ⟨Φ, Z_i⟩ = 0. Das ist R^{⊕a} ⊆ row M.
- `qv_mul_cvec_mem`, der Kern davon: q_v · c(Z_i) ∈ 𝒜𝒦 mit dem Lift c(Y) = Σ_k A_{e_k} D_{Y_k}, aus den gemischten Brent-Gleichungen (`kappa_mem_ker`).
- Quantitativ: `WdualL_injective`, `range_WdualL` (range W* = 𝒦^⊥), `finrank_Rsp` (dim R = j), `range_Mmap` (range M = 𝒜B) und `dual_rest_nonneg`: a·j ≤ dim P = b + l, also B_* ≥ 0.
- `master_inequality`: a·h + a·m ≤ dim P + a·d·e, also S1 (6), a d e ≥ a h − l. Das ist eine kurze Folgerung aus (4) und B_* ≥ 0. Nach dem Plan gehört sie zu E4; sie steht hier, weil sie nur zehn Zeilen braucht.

**Abweichung von S1 bei (5).** S1 teilt durch q_v und benutzt nur die v mit voll getragenem q_v. Danach braucht S1, dass diese v ganz X erzeugen. Der Lean-Beweis zeigt q_v · c ∈ 𝒜𝒦 direkt für jedes v, ohne Division. Damit entfallen das Trägerargument und die Voraussetzung eines unendlichen Körpers an dieser Stelle. `dual_inclusion` braucht nicht einmal SN1; erst `dual_rest_nonneg` braucht SN1, und zwar für range M = 𝒜B.

## 4. Bauweg

**Lokal.** Toolchain `leanprover/lean4:v4.36.0` aus dem GitHub-Release, von Hand entpackt und mit `elan toolchain link` eingebunden (der elan-Installer kam nicht durch den Proxy). Mathlib `fc4f59e…` wie `lean/lake-manifest.json`, Cache über `lake exe cache get`. Dann habe ich die Schritte des Workflows auf einem sauberen Arbeitsbaum nachgestellt, mit dem Skript des Repos:

```
python3 ../.github/scripts/erkundung_pakete.py stage ../erkundung/format-npm/lean/paket-stapleton-module.txt .. modules.txt
lake build $(cat modules.txt)                       # Build completed successfully (4275 jobs)
python3 ../.github/scripts/erkundung_pakete.py sorry-check modules.txt build.txt   # SORRY-COUNT|0
python3 ../.github/scripts/erkundung_pakete.py gen-axioms modules.txt PaketAxioms.lean
lake env lean PaketAxioms.lean > axioms.txt
python3 ../.github/scripts/erkundung_pakete.py axiom-report modules.txt axioms.txt  # AXIOM-SUMMARY|theorems=442|nonstandard=0
```

Die kopierten Dateien unter `lean/YangBounds/` habe ich danach wieder entfernt. Kein `sorry` außer im Endsatz der Aussagen-Datei, kein `native_decide`, keine eigenen Axiome. Jede `.lean`-Datei beginnt mit `module`.

**Bauliste** `erkundung/format-npm/lean/paket-stapleton-module.txt`: zuerst die Abhängigkeiten aus `paket-quadrat`, `paket-rechteck` und `paket-n4` bis `N4Basis.lean`, unverändert und in der Bauordnung von `paket-n4-module.txt`. Nötig sind sie, weil `PlusOneBasis` `N4Basis` importiert. Danach `PlusOneFrame`, `PlusOneNormal`, `PlusOneBasis` (E1), `PlusOneBudget` und `PlusOneDual` (E2).

**Workflow-Änderung** (`.github/workflows/erkundung-n2n.yml`, nötig, weil die Bauliste bisher fest unter `erkundung/n2n/lean/` gesucht wurde):

- neuer Matrixeintrag `paket-stapleton` mit `include: listdir: format-npm/lean`;
- `MODULE_LIST: erkundung/${{ matrix.listdir || 'n2n/lean' }}/${{ matrix.package }}-module.txt`; für die vier bisherigen Pakete ändert sich dadurch nichts;
- zwei Pfade je Auslöser (`pull_request`, `push`): die Bauliste und `erkundung/format-npm/lean/paket-stapleton/**`;
- der Kopfkommentar nennt das neue Verzeichnis.

Das Skript `erkundung_pakete.py` bleibt unverändert.

**Actions:** Workflow `Lean build (erkundung n2n)` auf Pull Request #1373, Lauf 49811447927, Job `Build paket-stapleton and report axioms` (153469283849): alle Schritte `success`. Gebaut wurde der Merge-Commit `ab6cb9785489bfb33dbc49f99f05976f5c63e851` (Commit `b73300e` auf `main` `a247424`). Das Protokoll zeigt `SORRY-COUNT|0` und `AXIOM-SUMMARY|theorems=442|nonstandard=0`, wie lokal. Spätere Commits auf dem Zweig ändern nur diesen Bericht.

## 5. `#print axioms`

Ausgabe von `gen-axioms`/`axiom-report` (lokal, wie im Workflow): 442 Sätze in 17 Modulen, davon 195 in den fünf `PlusOne…`-Modulen. Keiner hängt von einem Axiom außer `propext`, `Classical.choice`, `Quot.sound` ab. Die tragenden Sätze:

| Modul | Satz | Axiome |
|---|---|---|
| PlusOneFrame | `G1`, `G2`, `G3`, `G5`, `finrank_J`, `finrank_Kbar`, `lemma8`, `lemma14` | propext, Classical.choice, Quot.sound |
| PlusOneNormal | `lemma6`, `exists_normalized`, `exists_vecMul_ne_zero'` | propext, Classical.choice, Quot.sound |
| PlusOneBasis | `isGreatest_starRank_iff`, `commonKer_eq_iInf_starMap`, `range_sumMap_starFamily`, `finrank_skewExt_starFamily`, `iInf_ker_starFamily`, `range_rkComb_starFamily` | propext, Classical.choice, Quot.sound |
| PlusOneBudget | `mulP_budget`, `finrank_mul_le_of_le`, `mul_budget` | propext, Classical.choice, Quot.sound |
| PlusOneDual | `mul_budget_alg`, `mul_budget_num`, `finrank_orth`, `Dv_le_Gsp`, `Gsp_le_orth_ker`, `dual_budget`, `dual_budget_num`, `qv_mul_cvec_mem`, `dual_inclusion`, `finrank_Rsp`, `range_Mmap`, `dual_rest_nonneg`, `master_inequality` | propext, Classical.choice, Quot.sound |

## 6. Stand am Tor

**E1 ist vollständig** im Umfang des Auftrags: mehrzeilige Normalform (Existenz über `exists_normalized`), SN1/SN2, die Objekte, Lemma 8 und Lemma 14 mit p Zeilen, die Basisinvarianz. Eine Lücke gegenüber der Etappenliste im Plan §4.2 bleibt: Der generische Punkt mit a Ableitungen (S1 (9)) steht dort unter E1, nicht aber im Auftrag. Er fehlt. Gebraucht wird er erst für die Rückkehrabbildungen in E3. Ich ordne ihn daher E3 zu.

**E2 baut, lokal und in Actions, ohne `sorry`.** Das sind (3), (4) und (5), dazu B_* ≥ 0 und die Hauptungleichung (6). Damit ist das Tor im Sinne des Auftrags erreicht: E2 baut (Lauf 49811447927, §4). Das ist eine Aussage über den Bau. Den Status setzt nach CLAUDE.md nicht dieser Bericht.

**Aufwand E3 bis E6 nach meiner Erfahrung in dieser Sitzung.** E1 und E2 zusammen waren rund 1 700 Zeilen in gut einer Sitzungsstunde. Davon waren etwa 900 Zeilen Kopien mit `Fin 2` → `Fin (a+1)`; sie liefen fast ohne Nacharbeit. Die etwa 700 neuen Zeilen für (3)–(5) kosteten einige Bauschleifen, keine grundsätzliche Hürde. Die Dualinklusion (5), im Plan die heikelste Stelle, ging ohne Division und ohne Trägerargument und war damit kürzer als erwartet.

| Etappe | Inhalt | Schätzung |
|---|---|---|
| E3 | generischer Punkt mit (a+1)×(a+1)-Matrix T und a Ableitungen ∂/∂T₀ᵢ (Anpassung von `SquareGeneric`/`RectGeneric`, dort `Fin 2` und eine Ableitung; die Injektivitätsbedingung wird eine a×a-Determinante), Rückkehrabbildungen nach U, (9) je Ableitung, gewichtete Quadriken, Zweikernbarriere, (10), (11) | 1 500–2 200 Zeilen, 2–3 Sitzungen zu zwei Stunden. Teuerste Etappe, weil der generische Punkt im Repo nur für eine innere Ableitung vorliegt. |
| E4 | (7w) über ι₁*(row M) und Lemma 8 (die Dimensionsschranke dim ι₁*(row M) ≤ j + B_* braucht eine Zerlegung row M = R^{⊕a} ⊕ C), (8), (12), (13), allgemeiner Ausschluss (d,a) ≠ (3,2) | 400–700 Zeilen, eine Sitzung |
| E5 | ⟨4,3,m⟩: Anbindung an die abstrakten Lemmata von `paket-n4` (Büschel, `coupling_bound`, Gerade T, `star_line_inv`); deren konkrete Teile hängen an `Fin 2` und sind wie hier zu kopieren | 800–1 500 Zeilen, 2 Sitzungen |
| E6 | Endsatz mit Körpererweiterung und `removeZeroAlpha`, Brücke zu `MatMulRank`, Transposition, Lösungsdatei, Comparator-Konfiguration | 200–400 Zeilen, unter einer Sitzung |

Zusammen also noch etwa 3 000–4 800 Zeilen in 5–8 Sitzungen. Die Unsicherheit liegt fast ganz in E3 (generischer Punkt mit mehreren Ableitungen) und E5 (Rollen genau treffen, siehe Plan §4.3). Gegenüber dem Plan rechne ich E2 jetzt als erledigt und E1/E2 als billiger als geschätzt. Dafür ist E3 durch den generischen Punkt etwas teurer.

## 7. Offenlegung

- Die Lean-Dateien sind ungeprüft. Ihre Aussagen sind Hilfssätze im Rahmen von S1, nicht der Endsatz. Die Docstrings nennen die Vorlage jedes kopierten Satzes.
- `PlusOneBasis` importiert `YangBounds.N4Basis` aus `paket-n4` (Erkundung, ungeprüft). Damit hängt das Paket an diesem Paket und an `paket-quadrat`/`paket-rechteck`.
- Im Scratchpad der Sitzung liegen nur die Toolchain und die Bauprotokolle, nichts davon im Repo.

## Etappe E3

Auftrag: `erkundung/format-npm/auftrag-opus-lean-stapleton-plus-eins-e3.md`. Claude Code, Opus 5.5. Außerhalb der Stufen, ungeprüft, kein Status.

### E3.0 Lesestand, Gelesenes, Abgrenzung

- **Lesestand:** `7f753fc3dff08e5c1c35b285628926dff9573024`, der erste Commit auf `main`, der die Auftragsdatei enthält. Auf `main` kam er mit dem Merge `e9fa6c6` (Pull Request #1374). Mein Zweig geht vom späteren `main`-Stand `969e374` ab. Die Commits dazwischen ändern nur Dateien unter `erkundung/radar/` und `erkundung/stand.yml`, nichts, was dieses Paket berührt.
- **Gelesen:**
  - `CLAUDE.md` (in der Sitzung eingeblendet) und die Auftragsdatei.
  - Dieser Bericht (E1/E2).
  - S1 ganz (`erkundung/format-npm/chatgpt-stapleton-plus-eins.md`).
  - Aus dem Plan `opus-buendelung-stapleton-yang.md` die Abschnitte §3.3, §4 und §5. Der Auftrag verweist auf „§5“. Die Etappenliste steht dort in §4.2, §5 behandelt Stapleton + 2. Ich habe mich nach §4.2 gerichtet.
  - Die Vorlagen `paket-quadrat/SquareGeneric.lean`, `paket-rechteck/RectGeneric.lean`, `RectKern.lean` (`identD_rect`, `polar_return`), `RectFamily.lean`, `paket-n4/N4Quadric.lean` und `N4Barrier.lean`.
  - Die eigenen Dateien aus E1/E2.
  - Aus dem Hauptbaum, nur lesend, die Signaturen von `IsDeriv` (`SatzC444Kern.lean`), `changeBasis` (`YangN3Teil2.lean`) und `BilinearAlgorithm.baseChange` (`YangN3Teil1.lean`).
- **Nicht gelesen:** `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/`. `versuche/` habe ich nicht erneut durchsucht; der E1/E2-Lauf hatte dort nichts Einschlägiges gefunden. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
- **Keine Fremdmodelle, keine Subagenten.** Jeder lokale `lake build` lief unter 30 Minuten.
- **Zeit:** Nach der Uhr des Containers lief die Sitzung von 14:01 bis etwa 14:20 UTC. Die Zeitstempel des Actions-Laufs passen dazu (Checkout 14:15 UTC). Die Arbeit blieb also deutlich unter den zwei Sitzungsstunden des Auftrags.

### E3.1 Neue Dateien

Alle neu unter `erkundung/format-npm/lean/paket-stapleton/`. Jede beginnt mit `module`. Unter `lean/` habe ich nichts geändert. Von den E1/E2-Dateien ist nur die Bauliste ergänzt (drei Zeilen und ein Kommentar), keine `.lean`-Datei.

| Datei | Zeilen | Inhalt |
|---|---:|---|
| `PlusOneQuadric.lean` | 429 | (9) je Ableitung (`polar_return_gen`), Polaridentität mit mehreren Ableitungen (`polar_zero_gen`), `QuadPolar` mit p = a + 1 Zeilen, `quad_vanish`, `quadric_injective` (gewichtete Quadriken) |
| `PlusOneGeneric.lean` | 590 | generischer Punkt: Funktionenkörper `GField K d a` in den Einträgen von S ((d+1)×(d+1)) und T ((a+1)×(a+1)), `genAlg`, Ableitungen `Dg` = ∂/∂T₀ⱼ, `quadPolar_genAlg`, `genSN1`, `genSN2` |
| `PlusOneBarrier.lean` | 581 | Rückkehrabbildungen nach U (`exists_family`, `family_injective`, `IsFamily`), Zweikernbarriere, (P_s), (10), Kopplung (11), dazu dieselben Sätze am generischen Punkt |
| `../paket-stapleton-module.txt` | +6 | Bauliste: Etappe E3 |

### E3.2 Was formalisiert ist

| S1 | Lean | Herkunft |
|---|---|---|
| generischer Punkt mit a Ableitungen ∂/∂T₀ᵢ | `PlusOneGeneric`: `GPoly`, `GField`, `xg`, `Sg`, `Tg`, `prow`, `φ0`, `ψ`, `Dg`, `isDeriv_Dg`, `Dg_xg`, `genAlg`, `genAlg_aform`, `genAlg_beta` | Kopie von `SquareGeneric` (Abschnitte `Generic`, `Derivation`) mit `Var d` → `PlusOne.Var d a` (aus E1) und `Fin 2` → `Fin (a+1)`; `genAlg` wie `Rect.genAlgR` |
| (SN) am generischen Punkt | `genSN1`, `genInj`, `genSN2` | Kopie von `Rect.genSN1R`, `genInjR`, `genSN2R`; `lmap`, `lmap_injective`, `exists_vecMul_ne_zero'` aus `PlusOneNormal` (E1) |
| (9) je Ableitung | `polar_return_gen`: ∑_t D(μ_t) α_t(x pᵀ) α_t(x' pᵀ) C_t = −(x' ⊗ (Dp)·R(x) + x ⊗ (Dp)·R(x')) | neu, Verallgemeinerung von `Rect.polar_return` auf eine beliebige rechte Eingabe R(x) mit p·R(x) = 0; Hilfssätze `form_deriv`, `vecMul_deriv`, `identD_gen` |
| (T + Tᵀ)(π_i E_η)ᵀ = 0 für alle i ⇒ T + Tᵀ = 0 | `polar_zero_gen` | neu; Muster `N4.polar_zero` |
| gewichtete Quadrikeninjektivität (auch Char 2) | `QuadPolar`, `span_active_eq_top`, `quad_vanish`, `quadric_injective` | Kopie aus `N4Quadric`, Y → U |
| QuadPolar am generischen Punkt | `quadPolar_genAlg`, mit `eq_zero_of_rows` | neu; Muster `N4.quadPolar_genAlgR` |
| Rückkehrabbildung E_η für η ∈ D_R, injektiv, E_η x₀ = η | `IsFamily`, `kerR`, `exists_family`, `family_injective`, `isFamily_mu`, `family_zero` | Kopie aus `RectFamily`/`N4Barrier`, Y → U; `family_zero` neu |
| Rückkehrbilder zweier Kernvektoren: Schnitt ≤ 1 | `two_kernel_barrier` | Kopie von `N4.two_kernel_barrier`; `N4.proportional_of_polar` und `N4.exists_dual_one_zero` per Import unverändert |
| dim 𝒜B(D') ≥ s + 2n − 3 | `finrank_prodSpan_ge_of_pair`, `multi_kernel_bound` | Kopie aus `N4Barrier` |
| (10): s ≥ 2 ⇒ k ≥ 2d − 1 | `kernel_bound`: s + 2d ≤ a·m + 1 | Kopie von `N4.kernel_bound`, m → a·m |
| (11): f_i G_j = f_j G_i | `family_comm` (vor dem Quotienten: f_i(E_η e_j) = f_j(E_η e_i)), `Fq_family_comm` (mit F_i = π ∘ f_i) | neu |
| am generischen Punkt jeder Zerlegung | `gen_two_kernel_barrier`, `gen_multi_kernel_bound`, `gen_kernel_bound` (Voraussetzung: alle α_t ≠ 0) | neu, nur Zusammensetzung |

**Abweichungen von S1.**

1. **Generischer Punkt statt K(z₁, …, z_a).** S1 setzt P₀ = (1, z), v_i = e_i − z_i e₀, also (∂_i P₀)·v_j = δ_ij. Hier ist p die Zeile 0 der generischen Matrix T, und die inneren Spalten sind die Spalten 1, …, a von T⁻¹. Die Ableitungen sind D_i = ∂/∂T_{0,i+1}. So machen es auch die Pakete `paket-quadrat`, `paket-rechteck` und `paket-n4` mit einer Ableitung.
2. **Keine a×a-Determinante.** E1/E2 erwartete, dass die Injektivitätsbedingung eine a×a-Determinante wird (dort §6). Gebraucht wird nur dies: Verschwinden die Zeilen 1, …, a von T⁻¹M und die Zeile 0 von M, so ist M = 0, weil T₀₀ ≠ 0 (`eq_zero_of_rows`). Das ist kürzer als eine Jacobi-Identität für Minoren von T⁻¹.
3. **(9) für eine beliebige rechte Eingabe.** S1 differenziert B_{E_η x} mit ∂_i v_j = −δ_ij v₀. `polar_return_gen` braucht nur p·R(x) = 0 für alle x und die Ableitung davon. Der Term mit der Ableitung von x fällt wie bei `Rect.polar_return` heraus. Damit gilt (9) gleich für beliebige x, x' und nicht erst für eine konstante Basis.
4. **Spann statt surjektiver Verkettung.** Die Linearformen x ↦ ((D_i p)·R(x))_l für alle i und l spannen X*, weil ihr gemeinsamer Kern null ist. Die Polarvektorabbildung ist linear in der Form, also verschwindet sie überall.
5. **(11) ohne eigenen Quotienten U'.** `Fq_family_comm` steht mit den F_i aus E1, die nach J abbilden. Da jedes F_i auf D_R verschwindet, ist das die Gleichung f_i G_j = f_j G_i auf U' = U/D_R. Ein eigener Typ U' ist nicht eingeführt.
6. **Name `kerR`.** Der gemeinsame Kern D_R heißt hier `kerR`. Er ist definitorisch gleich `PlusOneBasis.commonKer` aus E1. Der alte Name hätte beim gemeinsamen Import im Axiom-Check zu einem Namenskonflikt geführt; `PlusOneBarrier` importiert `PlusOneBasis` nicht.

### E3.3 `#print axioms`

Ausgabe von `gen-axioms`/`axiom-report` (lokal, wie im Workflow): 574 Sätze in 20 Modulen. Davon sind 132 in den drei neuen Modulen: `PlusOneQuadric` 20, `PlusOneGeneric` 47, `PlusOneBarrier` 65. `AXIOM-SUMMARY|theorems=574|nonstandard=0`: Kein Satz hängt von einem Axiom außer `propext`, `Classical.choice` und `Quot.sound` ab. Die tragenden Sätze:

| Modul | Satz | Axiome |
|---|---|---|
| PlusOneQuadric | `form_deriv`, `polar_return_gen`, `polar_zero_gen`, `span_active_eq_top`, `quad_vanish`, `quadric_injective` | propext, Classical.choice, Quot.sound |
| PlusOneGeneric | `det_Tg_ne_zero`, `isDeriv_Dg`, `Dg_xg`, `genAlg_aform`, `eq_zero_of_rows`, `quadPolar_genAlg`, `genSN1`, `genSN2` | propext, Classical.choice, Quot.sound |
| PlusOneBarrier | `psi_nonsing`, `exists_family`, `family_injective`, `two_kernel_barrier`, `finrank_prodSpan_ge_of_pair`, `multi_kernel_bound`, `kernel_bound`, `family_comm`, `Fq_family_comm`, `family_zero`, `gen_two_kernel_barrier`, `gen_multi_kernel_bound`, `gen_kernel_bound` | propext, Classical.choice, Quot.sound |

### E3.4 Bauweg

**Lokal.** Toolchain `leanprover/lean4:v4.36.0` aus dem GitHub-Release. Ich habe den elan-Installer aus dem elan-Release benutzt und die Toolchain mit `elan toolchain link` eingebunden. Entpackt habe ich `.tar.zst` mit dem Python-Paket `zstandard`, weil `unzstd` fehlte. Mathlib kam über `lake exe cache get`. Danach liefen die Schritte des Workflows mit dem Skript des Repos auf einem sauberen `lean/YangBounds/`:

```
python3 ../.github/scripts/erkundung_pakete.py stage ../erkundung/format-npm/lean/paket-stapleton-module.txt .. modules.txt
lake build $(cat modules.txt)                       # Build completed successfully (4281 jobs)
python3 ../.github/scripts/erkundung_pakete.py sorry-check modules.txt build.txt   # SORRY-COUNT|0
python3 ../.github/scripts/erkundung_pakete.py gen-axioms modules.txt PaketAxioms.lean
lake env lean PaketAxioms.lean > axioms.txt
python3 ../.github/scripts/erkundung_pakete.py axiom-report modules.txt axioms.txt  # AXIOM-SUMMARY|theorems=574|nonstandard=0
```

Die kopierten Dateien unter `lean/YangBounds/` habe ich danach wieder entfernt. Es gibt kein `sorry`, kein `native_decide` und keine eigenen Axiome.

**Bauliste:** Die drei neuen Dateien stehen in der Reihenfolge `PlusOneQuadric`, `PlusOneGeneric`, `PlusOneBarrier` hinter E2. Der Workflow und `erkundung_pakete.py` bleiben unverändert: Der Matrixeintrag `paket-stapleton` und die Auslöserpfade aus E1/E2 decken neue Dateien unter `paket-stapleton/` schon ab.

**Actions:** siehe §E3.7.

### E3.5 Stand

**Gebaut, ohne `sorry`:** alle Punkte der E3-Liste des Auftrags.

- Der generische Punkt mit (a+1)×(a+1)-Matrix T und a Ableitungen. Dazu kommt (SN) dort, also `genSN1` und `genSN2`; damit ist die E1-Lücke aus §6 geschlossen.
- Die Rückkehrabbildungen nach U.
- (9) je Ableitung.
- Die gewichteten Quadriken.
- Die Zweikernbarriere.
- (10) und (11).

Alles gilt am generischen Punkt jeder Zerlegung mit lauter von null verschiedenen linken Formen, über jedem Körper K (`gen_kernel_bound` u. a.).

**Was zu E3 noch fehlt:**

1. **Der Gleichheitsfall von (10).** Bei k = 2d − 1 und s ≥ 2 gilt 𝒜B(D_R) = B, und die G_i spannen U'. S1 braucht das nur in §7 (⟨4,3,m⟩), also in E5. Ich schätze 100–200 Zeilen. Dazu gehören Lemma (P_s) mit Gleichheit und die Aussage „die Rückkehrbilder aller x, η erzeugen B“.
2. **Zusammenspiel mit der Basiswahl aus E1.** S1 wählt x₁ mit maximalem Rang von F_x und ergänzt zu einer Basis. In E1 ist das die Invarianz von l, h, D_R, ρ unter `starFamily` (`PlusOneBasis`), ohne den Algorithmus zu ändern. Ob die Sätze dieses Laufs für die dort gewählte Basis gebraucht werden oder ob die Invarianzsätze genügen, entscheidet sich in E4. Möglicherweise braucht es noch, dass `QuadPolar` unter einem Basiswechsel in X erhalten bleibt. Das ist nicht formalisiert.

**Was mit E2 schon zusammenpasst:** Die E2-Sätze (`mul_budget_num`, `dual_budget_num`, `dual_rest_nonneg`, `master_inequality`) setzen nur SN1 voraus und gelten damit über `genSN1` auch für `genAlg alg`. Der ganze Beweis kann also an einem einzigen Algorithmus über `GField K d a` laufen. Das ist ein unendlicher Körper, der Übergang für E6 ist damit vorgezeichnet. E4 habe ich nicht begonnen.

### E3.6 Aktualisierte Schätzung

E3 umfasste in diesem Lauf 1 600 Zeilen in drei Dateien. Etwa 1 100 Zeilen davon sind Kopien mit Y → U, `Fin 2` → `Fin (a+1)` und `Var d` → `Var d a`; sie liefen mit wenigen Namens- und Bindungskorrekturen durch. Neu sind rund 500 Zeilen: (9) für beliebige rechte Eingaben, die Polaridentität mit mehreren Ableitungen, `quadPolar_genAlg` mit `eq_zero_of_rows` und (11). Die in E1/E2 erwartete a×a-Determinante entfiel. E3 war damit billiger als geschätzt: ein Lauf statt zwei bis drei.

| Etappe | Inhalt | Schätzung |
|---|---|---|
| E3 (Rest) | Gleichheitsfall von (10): 𝒜B(D_R) = B, G_i spannen U' | 100–200 Zeilen, Teil des nächsten Laufs |
| E4 | (7w) über Lemma 8 (Zerlegung row M = R^{⊕a} ⊕ C, ι₁*), (8), (12), (13), Ausschluss (d,a) ≠ (3,2); dazu die Verbindung der E1-Basiswahl mit `genAlg` | 500–800 Zeilen, ein Lauf |
| E5 | ⟨4,3,m⟩: Büschelnormalform, q ∈ {2,3,4}, Anbindung an `paket-n4` (`coupling_bound`, Gerade T, `star_line_inv`) | 800–1 500 Zeilen, 2 Läufe |
| E6 | Endsatz (über `genAlg`, `removeZeroAlpha`), Brücke zu `MatMulRank`, Transposition, Lösungsdatei, Comparator-Konfiguration | 200–400 Zeilen, unter einem Lauf |

Zusammen bleiben etwa 1 600–2 900 Zeilen in 4–5 Läufen. Die Unsicherheit liegt jetzt vor allem in E5 und in der Frage aus §E3.5 Punkt 2.

### E3.7 Actions

Workflow `Lean build (erkundung n2n)` auf Pull Request #1376, Lauf 49817076167, Job `Build paket-stapleton and report axioms` (153489122708): `success`. Gebaut wurde der Merge-Commit `a6a46a6e847c41e133bf105ca36c2b7792cefe30`, also Commit `fc325f8` auf `main` `969e374`. Das Protokoll zeigt `Build completed successfully (4281 jobs)`, `SORRY-COUNT|0` und `AXIOM-SUMMARY|theorems=574|nonstandard=0`, wie lokal. Die vier anderen Pakete des Workflows bauten im selben Lauf ebenfalls (`success`). Spätere Commits auf dem Zweig ändern nur diesen Bericht.

## Etappe E4

Auftrag: `erkundung/format-npm/auftrag-opus-lean-stapleton-plus-eins-e4.md`. Claude Code, Opus 5.5. Außerhalb der Stufen, ungeprüft, kein Status.

### E4.0 Lesestand, Gelesenes, Abgrenzung

- **Lesestand:** `85ea29581e8faac6f8f76b480835a43cb64539cb`, der erste Commit auf `main`, der die Auftragsdatei enthält. Auf `main` kam er mit dem Merge `055002d` (Pull Request #1378). Mein Zweig geht von diesem `main`-Stand `055002d` ab. Die Commits zwischen `85ea295` und `055002d` bringen E3 (#1376) und `erkundung/n2n/antigravity-rest-525.md`; an diesem Paket ändern sie nur `bericht.md` (Abschnitt E3).
- **Gelesen:**
  - `CLAUDE.md` (in der Sitzung eingeblendet) und die Auftragsdatei.
  - Dieser Bericht, besonders §E3.5 und §E3.6.
  - S1 ganz (`erkundung/format-npm/chatgpt-stapleton-plus-eins.md`).
  - Aus dem Plan `opus-buendelung-stapleton-yang.md` die Abschnitte §3.3 und §4.
  - Die eigenen Dateien aus E1 bis E3.
  - Aus dem Hauptbaum, nur lesend: `YangN4Haupt.lean` (`skewExt`, `sumMap`, Lemma 15), `YangN4Lemma13.lean` (`lemma13`, `lemma11`) und `Lemma13Prime.lean` (`lemma13Prime`, `sDim`).
  - `paket-rechteck/RectEquality.lean` als Vorlage für den Aufruf von `lemma13Prime` und für den Schluss von δ = 0 auf den gemeinsamen Kern.
- **Nicht gelesen:** `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/`. `versuche/` habe ich nicht erneut durchsucht; der E1/E2-Lauf hatte dort nichts Einschlägiges gefunden. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
- **Keine Fremdmodelle, keine Subagenten.** Jeder lokale `lake build` lief unter 30 Minuten.
- **Zeit:** Nach der Uhr des Containers lief die Sitzung von etwa 15:45 bis etwa 16:05 UTC. Die Zeitstempel des Actions-Laufs passen dazu (Checkout 15:57 UTC). Sie blieb damit deutlich unter den zwei Sitzungsstunden des Auftrags.
- E5 (⟨4,3,m⟩) habe ich nicht begonnen.

### E4.1 Neue Dateien

Beide neu unter `erkundung/format-npm/lean/paket-stapleton/`. Jede beginnt mit `module`. Unter `lean/` habe ich nichts geändert. Von den Dateien aus E1 bis E3 ist nur die Bauliste ergänzt, um zwei Zeilen und einen Kommentar.

| Datei | Zeilen | Inhalt |
|---|---:|---|
| `PlusOneSlice.lean` | 374 | `dim P = b + l` (`finrank_P`), (7w) (`slice_count`, `slice_bound`, `weak_seven`), (8) (`eight`, `seven_eight`), Gleichheitsfall von (10) (`kernel_equality`, `returns_span`), (11) für beliebige Richtungen (`family_comm_star`), `kerR = commonKer` |
| `PlusOneExclusion.lean` | 295 | ρ ≤ l, Sternbudget (2) (`star_budget`), (12) (`twelve`), e = d − 1 und (13) (`arith_twelve`, `arith_thirteen`, `e_eq_rho_eq`), δ = 0 ⇒ ker G ⊆ D_R, Ausschluss für (d,a) ≠ (3,2) (`arith_general`, `general_exclusion`, `gen_general_exclusion`) |
| `../paket-stapleton-module.txt` | +6 | Bauliste: Etappe E4 |

### E4.2 Was formalisiert ist

Bezeichnungen wie in den Dateien: n = d + 1, p = a + 1, r = (n+p)m + e, b = a·m. Dazu h = rk H (`Hq`), l = rk L (`Lq`), j = dim G (`Gsp`), dim P = dim(Asp · J). ρ ist das Maximum von `rkComb (Fq alg)`, G = ∑ γ_i F_i hat Rang ρ, δ = `Lemma13Prime.sDim G (Fq alg)` und s = dim D_R.

| S1 / Plan | Lean | Herkunft |
|---|---|---|
| dim P = b + l | `finrank_P`, mit `J_le_AJ`, `map_π_AJ` (π(P) = im L) | neu |
| (7w): j + B_* ≥ m + d (Plan §3.3) | `weak_seven`: m + d + (a − 1)·j ≤ dim P, für a ≥ 1, m ≥ 1 | neu, siehe unten |
| Lemma 8 auf der ersten Scheibe | `iSup_map_le_range_slice`: ∑_k f_k(S₁) ⊆ M(ι₁(X⊗Y)), S₁ = {(y,0,…,0)}; dann `PlusOneFrame.lemma8` | neu |
| row M ⊇ R^{⊕a}, Kodimension | `slice_count`: dim M(ι₁(X⊗Y)) + (a − 1)·j ≤ dim im M | neu, Muster `dual_rest_nonneg` (E2) |
| (8) | `eight`: (a−1)(m + h) ≤ (a−1)(j + de); `seven_eight`: d + (a−1)h ≤ l + (a−1)de | aus (4) (`dual_budget_num`) |
| (2) Sternbudget, verdoppelt | `star_budget`: dρ + 2δ + (d−2)l ≤ 2h | `Lemma13Prime.lemma13Prime` mit e = d − 2, unverändert per Import |
| q = l − ρ ≥ 0 | `rkComb_le_rkL` | neu |
| (12) | `twelve`: a·d·ρ + 2a·δ + a(d−2)·l ≤ 2l + 2a·d·e | aus (2) und (6) (`master_inequality`) |
| e = d − 1 | `arith_twelve` (d ≥ 3, a ≥ 2, e ≤ d − 1) | neu, reine Arithmetik |
| ρ = d und (13), verdoppelt | `arith_thirteen`: 2aδ + (a(d−2) − 2)·q ≤ 2d für (a−1)(d−2) ≥ 2; zusammen in `e_eq_rho_eq` | neu |
| (d,a) ≠ (3,2) ⇔ (a−1)(d−2) ≥ 2 | `two_le_of_ne` | neu |
| (1) im Fall δ = 0: k ≤ ρ | `kerG_le_kerR`, `kerR_ge_of_sDim_eq_zero` | Muster `Rect.exists_common_kernel_rect` |
| Ausschluss (d,a) ≠ (3,2) | `arith_general`, `general_exclusion` (SN1, SN2, `QuadPolar`) | neu, Weg des Plans §3.3 |
| dasselbe am generischen Punkt | `gen_general_exclusion` (alle α_t ≠ 0, jeder Körper K) | Zusammensetzung mit `genSN1`, `genSN2`, `quadPolar_genAlg` (E3) |
| Gleichheitsfall von (10): 𝒜B(D_R) = B | `kernel_equality` (s ≥ 2, s + 2d = am + 1) | neu, aus `multi_kernel_bound` |
| … und die G_i spannen U′ | `returns_span`: span{E_η e_i : η ∈ D_R, i = 1…d} ⊔ D_R = U, mit `returnSet`, `family_mem_span` | neu |
| (11) in jeder Basis | `family_comm_star`: F_x(E_η x′) = F_{x′}(E_η x) | neu, Verallgemeinerung von `family_comm` (E3) |

**Der Ausschluss im Wortlaut.** `general_exclusion`: Sei d ≥ 3, a ≥ 2, (d, a) ≠ (3, 2) und m ≥ d + 1. Dann hat kein Algorithmus für ⟨d+1, a+1, m⟩ mit SN1, SN2 und `QuadPolar` die Länge r = (d+1 + a+1)·m + e mit e + 1 ≤ d. In der Sprache von S1 heißt das: 4 ≤ n ≤ m, p ≥ 3, (n, p) ≠ (4, 3) und r ≤ (n+p)m + n − 2. `gen_general_exclusion` überträgt das auf `genAlg alg` für jede Zerlegung mit lauter von null verschiedenen linken Formen, über jedem Körper.

**Abweichungen von S1 und vom Plan.**

1. **Weg über (7w), nicht über (7).** Ich bin dem Plan §3.3 gefolgt, nicht S1 §6. Die Kette ist (7w) + (8) + (2) ⇒ ρ = d und δ = 0. Danach folgt s ≥ am − d ≥ 2, und (10) gibt k ≥ 2d − 1 > d ≥ k. Weder (7) noch die Fallunterscheidung nach j noch die Liste mit C(a − 1) ≤ 1 wird gebraucht. (6) und (12) gehen in diese Kette nicht ein. (12) und (13) stehen trotzdem als eigene Sätze in der Datei, weil der Auftrag sie nennt.
2. **(7w) ohne Zerlegung row M = R^{⊕a} ⊕ C.** Der Plan zerlegt row M und schränkt mit ι₁* ein. `slice_count` zählt stattdessen direkt. Die Funktionale Z ↦ ∑_{i ≥ 2} ⟨Φ_i, Z_i⟩ mit Φ_i ∈ R verschwinden auf ker M (nach (5), `dual_inclusion`) und auf der ersten Scheibe ι₁(X⊗Y). Sie sind (a − 1)·j unabhängige Elemente des Annihilators von ker M + ι₁(X⊗Y). Mit der Modularität der Dimension folgt dim im M ≥ dim M(ι₁(X⊗Y)) + (a − 1)·j. Das ist die Ungleichung dim ι₁*(row M) ≤ j + B_* des Plans, ohne dass ι₁*(row M) = row(M ∘ ι₁) eigens gezeigt werden muss.
3. **Lemma 8 auf S₁.** `PlusOneFrame.lemma8` gilt für jeden Unterraum S ≠ 0 der rechten Matrizen. Ich wende es auf S₁ = {emb(y, 0, …, 0)} an, dim S₁ = m. Die Inklusion ∑_k f_k(S₁) ⊆ M(ι₁(X⊗Y)) ist `iSup_map_le_range_slice`: f_k(emb(y,0,…,0)) = M(ι₁(e_k yᵀ)).
4. **(1) nur im Fall δ = 0.** S1 (1) sagt k ≤ ρ + (d − 1)δ. Gebraucht wird hier nur δ = 0 ⇒ k ≤ ρ. Dafür genügt, dass alle F_i auf ker G verschwinden; dann liegt ker G in D_R. Eine Basis, in der G die erste Abbildung ist, braucht es dafür nicht.
5. **Ganzzahlige Form.** (2), (12) und (13) stehen verdoppelt und mit l statt q = l − ρ, damit keine Brüche und keine abgeschnittenen Differenzen auftreten. Nur (13) enthält q als `l - ρ` (natürliche Subtraktion, mit ρ ≤ l).
6. **Länge in der Form r = (n+p)m + e mit e ∈ ℕ.** Die Ausschlusssätze setzen r ≥ (n+p)m voraus, weil (4) und (6) aus E2 so formuliert sind. Für den Endsatz (E6) muss noch gezeigt werden, dass r < (n+p)m nicht vorkommt, oder der Fall muss anders abgefangen werden, etwa durch Auffüllen mit Summanden β_t = 0. Das ist nicht formalisiert.

### E4.3 Die Frage aus §E3.5 Punkt 2: Basiswahl und `genAlg`

**Antwort für E4: Es braucht weder einen Basiswechsel in X noch die Erhaltung von `QuadPolar` darunter. Auch die Invarianzsätze aus E1 werden in E4 nicht benutzt.** Alles läuft am Algorithmus `genAlg alg` in seiner Standardbasis e₀, …, e_d:

- ρ ist das Maximum über **alle** Kombinationen ∑ γ_i F_i (`rkComb`), nicht der Rang eines Basisvektors x₁. Die Wahl „x₁ maximalrangig“ von S1 geht nur über ein maximierendes γ ein.
- δ ist `Lemma13Prime.sDim G F` mit G = ∑ γ_i F_i. `lemma13Prime` macht den Basiswechsel, der G zur ersten Abbildung macht, intern (über `mixF` und `rowMatrix`) und liefert (2) für die ursprünglichen F_i.
- l, h, D_R, j und dim P sind in der Standardbasis definiert. j und dim P sind ohnehin basisfrei (`Asp` ist der Spann aller q_x).
- Die Zweikernbarriere, (10) und sein Gleichheitsfall brauchen `QuadPolar` nur für `genAlg alg` selbst (`quadPolar_genAlg`, E3). Rückkehrabbildungen gibt es dort für alle x ∈ X, nicht nur für Basisvektoren. `prodSpan` benutzt alle x.

**Für E5** braucht die Büschelnormalform von S1 §7.1 die Abbildungen f₁, f₂, f₃ einer Basis, in der f₁ maximalen Rang hat. Dort helfen die E1-Sätze (`starFamily_eq_mixF`, `range_sumMap_starFamily`, `finrank_skewExt_starFamily`, `iInf_ker_starFamily`, `range_rkComb_starFamily`): Sie übertragen l, h, D_R und ρ auf die Sternabbildungen F_{w_j} einer Ergänzung w. Für die Kopplung (11) in dieser Basis gibt es jetzt `family_comm_star`: F_x(E_η x′) = F_{x′}(E_η x) für beliebige x, x′. Mit G_{w_j}(η) = E_η w_j gilt (11) also in jeder Basis. `kerR_eq_commonKer` verbindet D_R aus E3 mit D_R aus E1. Auch in E5 muss `QuadPolar` also nicht unter einem Basiswechsel erhalten bleiben. Die Barriere wird nur für `genAlg alg` gebraucht, und D_R hängt nicht von der Basis ab.

### E4.4 `#print axioms`

Ausgabe von `gen-axioms`/`axiom-report` (lokal, wie im Workflow): 647 Sätze in 22 Modulen. Davon sind 73 in den zwei neuen Modulen: `PlusOneSlice` 24, `PlusOneExclusion` 49 (mitgezählt sind die vom Elaborator erzeugten Hilfssätze). `AXIOM-SUMMARY|theorems=647|nonstandard=0`: Kein Satz hängt von einem Axiom außer `propext`, `Classical.choice` und `Quot.sound` ab. Die tragenden Sätze nach den `#print axioms`-Zeilen der Dateien:

| Modul | Satz | Axiome |
|---|---|---|
| PlusOneSlice | `finrank_P`, `slice_count`, `slice_bound`, `weak_seven`, `eight`, `seven_eight`, `kernel_equality`, `returns_span`, `family_comm_star` | propext, Classical.choice, Quot.sound |
| PlusOneExclusion | `arith_twelve`, `arith_thirteen`, `arith_general`, `rkComb_le_rkL`, `star_budget`, `twelve`, `e_eq_rho_eq`, `kerG_le_kerR`, `kerR_ge_of_sDim_eq_zero`, `general_exclusion`, `gen_general_exclusion` | propext, Classical.choice, Quot.sound |
| PlusOneExclusion | `two_le_of_ne` | propext, Quot.sound |

### E4.5 Bauweg und Actions-Lauf

**Lokal.** Toolchain wie in §E3.4: `leanprover/lean4:v4.36.0` aus dem GitHub-Release, eingebunden mit `elan toolchain link`, Mathlib über `lake exe cache get`. Dann die Schritte des Workflows auf einem sauberen `lean/YangBounds/`:

```
python3 ../.github/scripts/erkundung_pakete.py stage ../erkundung/format-npm/lean/paket-stapleton-module.txt .. modules.txt
lake build $(cat modules.txt)                       # Build completed successfully (4285 jobs)
python3 ../.github/scripts/erkundung_pakete.py sorry-check modules.txt build.txt   # no warning in the listed modules
python3 ../.github/scripts/erkundung_pakete.py gen-axioms modules.txt PaketAxioms.lean
lake env lean PaketAxioms.lean > axioms.txt
python3 ../.github/scripts/erkundung_pakete.py axiom-report modules.txt axioms.txt  # AXIOM-SUMMARY|theorems=647|nonstandard=0
```

Die kopierten Dateien unter `lean/YangBounds/` habe ich danach wieder entfernt. Es gibt kein `sorry`, kein `native_decide` und keine eigenen Axiome.

**Bauliste:** Die zwei neuen Dateien stehen in der Reihenfolge `PlusOneSlice`, `PlusOneExclusion` hinter E3. Der Workflow und `erkundung_pakete.py` bleiben unverändert.

**Actions:** siehe §E4.7.

### E4.6 Stand und Schätzung

**Gebaut, ohne `sorry`:** alle Punkte des Auftrags.

- Rest von E3: der Gleichheitsfall von (10), also `kernel_equality` und `returns_span`.
- (7w) über Lemma 8 (`weak_seven`).
- (8), (12) und (13): `eight`, `seven_eight`, `twelve`, `e_eq_rho_eq`.
- Der Ausschluss für (d,a) ≠ (3,2): `general_exclusion`, am generischen Punkt `gen_general_exclusion`.
- Die Basisfrage aus §E3.5 Punkt 2, siehe §E4.3. Dazu `family_comm_star`.

**Was fehlt bis zum Endsatz:**

1. **E5, ⟨4,3,m⟩** (d = 3, a = 2). Aus den E4-Sätzen fallen dort ab: e = d − 1 = 2 (`e_eq_rho_eq`), (7w) und (8) als `seven_eight`, das Sternbudget (2) und (10) mit Gleichheitsfall. Neu nötig sind das verstärkte Sternbudget für d = 3 (h ≥ 2ρ + δ + t mit t = rk(f̄₂, f̄₃)), (14) samt k = 5, die Büschelnormalform mit dem dritten Schur-Koeffizienten und die Anbindung an `coupling_bound` oder an S1 §7.3/§7.4.
2. **E6.** Der Endsatz braucht: Weglassen der Nullprodukte (`removeZeroAlpha`); den Übergang von r ≤ (n+p)m + n − 2 zu r = (n+p)m + e mit e ≤ d − 1, also r ≥ (n+p)m oder ein Auffüllen (Abweichung 6 in §E4.2); die Brücke zu `MatMulRank` und die Lösungsdatei.

| Etappe | Inhalt | Schätzung |
|---|---|---|
| E5 | ⟨4,3,m⟩: Sternbudget mit t, (14), Büschelnormalform (D_f = 0, C_f B_f = 0, C_f A_f B_f = 0), q ∈ {2,3,4} aus (7w) und (8), q = 4 und q = 3 über (11) und `returns_span` (oder `coupling_bound` aus `paket-n4`), Glied vom Rang 2 | 700–1 300 Zeilen, 1–2 Läufe |
| E6 | Endsatz: `removeZeroAlpha`, r ≥ (n+p)m oder Auffüllen, Brücke zu `MatMulRank`, Transposition (nur falls gewünscht), Lösungsdatei, Comparator-Konfiguration | 200–450 Zeilen, unter einem Lauf |

E4 umfasste in diesem Lauf 669 Zeilen in zwei Dateien. Die Schätzung aus §E3.6 lag bei 500–800 Zeilen und einem Lauf. Die Ausschlussarithmetik ging mit `nlinarith` nach Einsetzen von a = a′ + 2 und d = d′ + 3 fast ohne Nacharbeit durch. Zusammen bleiben etwa 900–1 750 Zeilen in 2–3 Läufen. Die Unsicherheit liegt jetzt fast ganz in E5.

### E4.7 Actions

Workflow `Lean build (erkundung n2n)` auf Pull Request #1380, Lauf 49839509470, Job `Build paket-stapleton and report axioms` (153568993091): `success`. Gebaut wurde der Merge-Commit `9ddeffcabc9181a2e428c52cfff46a178eb39e51`, also Commit `b4046f3` auf `main` `055002d`. Das Protokoll zeigt `Build completed successfully (4285 jobs)`, `SORRY-COUNT|0` und `AXIOM-SUMMARY|theorems=647|nonstandard=0`, wie lokal. Die vier anderen Pakete des Workflows bauten im selben Lauf ebenfalls (`success`). Spätere Commits auf dem Zweig ändern nur diesen Bericht.

## Etappe E5

Auftrag: `erkundung/format-npm/auftrag-opus-lean-stapleton-plus-eins-e5.md`. Claude Code, Opus 5.5. Außerhalb der Stufen, ungeprüft, kein Status.

### E5.0 Lesestand, Gelesenes, Abgrenzung

- **Lesestand:** `8825dff384279d4f440a76f966a7b32c09841bb8`, der erste Commit auf `main`, der die Auftragsdatei enthält. Auf `main` kam er mit dem Merge `20c30ef` (Pull Request #1382). Mein Zweig geht von `20c30ef` ab. `8825dff` enthält die E4-Dateien noch nicht. Sie kamen mit #1380 auf `main` und liegen in `20c30ef` vor. Sonst ändern die Commits zwischen beiden Ständen an diesem Paket nur `bericht.md` (Abschnitt E4) und die Bauliste (E4-Zeilen).
- **Gelesen:**
  - `CLAUDE.md` (in der Sitzung eingeblendet) und die Auftragsdatei.
  - Dieser Bericht, besonders §E4.3 und §E4.6.
  - Aus S1 (`erkundung/format-npm/chatgpt-stapleton-plus-eins.md`) die Abschnitte §3 bis §7.
  - Die eigene Datei `PlusOneExclusion.lean`. Aus `PlusOneBasis.lean`, `PlusOneSlice.lean` und `PlusOneBarrier.lean` die Signaturen.
  - Aus `erkundung/n2n/lean/paket-n4/` die Dateiköpfe und Signaturen von `N4Quotient.lean`, `N4Pencil.lean`, `N4Defect.lean`, `N4Relation.lean` und `N4Branch.lean` (Abschnitte `Facts`, `Coupling`, `Line`). Ganz gelesen habe ich den Abschnitt `DeltaOne` von `N4Relation.lean` mit `delta_one_false`. Aus `N4Coupling.lean` habe ich den Abschnitt `Return` gelesen, aus `N4Large.lean` `n4_delta_one_false` und aus `N4Defect.lean` die Abschnitte `Star`, `Exists` und `Generic`.
- **Nicht gelesen:** `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/`. Aus dem Projektgedächtnis wurde mir nichts eingeblendet. `versuche/` habe ich nicht erneut durchsucht.
- **Keine Fremdmodelle, keine Subagenten.** Jeder lokale `lake build` lief unter 30 Minuten (der längste rund 80 Sekunden).
- **Zeit:** Nach der Uhr des Containers lief die Arbeit von 16:33 bis etwa 16:50 UTC. Die Zeitstempel des Actions-Laufs passen dazu (Checkout 16:42 UTC). Die Arbeit blieb damit deutlich unter den zwei Sitzungsstunden des Auftrags.
- E6 habe ich nicht begonnen.

### E5.1 Neue Dateien

| Datei | Zeilen | Inhalt |
|---|---:|---|
| `PlusOneLast.lean` | 555 | U′ = U/D_R mit `fX`, Rangübertrag (`quotient_ranks`), Ergänzung mit maximalem erstem Sternrang, Rückkehrabbildungen als lineare Abbildungen (`retMap`, `Gmap`), (11) auf U′ (`coupling`), die G_{w_j} spannen U′ (`iSup_range_Gmap_eq_top`), (14) (`fourteen`), Ausschluss ⟨4,3,m⟩ (`last_exclusion`, `gen_last_exclusion`), Ausschluss für alle (d,a) (`gen_exclusion`) |
| `../paket-stapleton-module.txt` | +11 | Bauliste: vier Abhängigkeiten aus `paket-n4` und Etappe E5 |

Die Datei beginnt mit `module`. Unter `lean/` habe ich nichts geändert. Von den Dateien aus E1 bis E4 ist nur die Bauliste ergänzt, keine `.lean`-Datei. Neu in der Bauliste stehen `N4Quotient.lean`, `N4Pencil.lean`, `N4Defect.lean` und `N4Relation.lean` aus `paket-n4`. Sie sind unverändert und stehen in der Bauordnung von `paket-n4-module.txt`. Gebraucht werden sie, weil `PlusOneLast` `N4Relation` importiert.

### E5.2 Was formalisiert ist

Bezeichnungen wie in E4. Hier ist d = 3 und a = 2, also n = 4, p = 3, r = 7m + e und b = 2m. `w` ist eine Ergänzung (x₀ = e₀, w₁, w₂, w₃) mit maximalem Rang von F_{w₁}. Es gilt f_j = f_{w_j} : U′ = U/D_R → Q, ρ = rk f₁, δ = `sCore f` = dim(f₂(N) + f₃(N)) mit N = ker f₁, und k = dim U′.

**Der Weg.** S1 §7 hat vier Teile: die Büschelnormalform, das verstärkte Sternbudget, die Fallunterscheidung q ∈ {2,3,4} und die Fälle q = 4 und q = 3 über (11). Diese vier Teile stehen abstrakt und vollständig schon in `paket-n4`, und zwar in `N4.delta_one_false` (`N4Relation.lean`, dort für ⟨4,2,m⟩ und Moonshot §4). Der Satz ist für drei Abbildungen f : Fin 3 → (U →ₗ Q) und Abbildungen G : Fin 3 → (D →ₗ U) mit der Kopplung f_i G_j = f_j G_i formuliert, über einem unendlichen Körper. Er braucht nur:

- maximalen Rang von f₁ unter allen Kombinationen,
- gemeinsamen Kern 0,
- δ = 1,
- h ≤ l + 3,
- dim ∑_j G_j(D) ≥ 5.

Er schließt daraus ∑_j G_j(D) ⊆ M mit dim M = 3, also einen Widerspruch. E5 übernimmt den Satz unverändert per Import und liefert die fünf Voraussetzungen für ⟨4,3,m⟩.

| Auftrag / S1 | Lean | Herkunft |
|---|---|---|
| verstärktes Sternbudget h ≥ 2ρ + δ + t, q ≤ 2t | in `N4.delta_one_false` über `N4.coupling_bound_star`, `N4.star_bound`, `N4.qRank_le_two_mul_tRank` | `paket-n4`, unverändert per Import |
| Büschelnormalform: D_f = 0, C_f B_f = 0, C_f A_f B_f = 0 (dritter Schur-Koeffizient) | `N4.mp_Z`, `N4.mp_CB`, `N4.mp_CAB`, `N4.mp_mix` aus `N4.pencil_chain`; in `delta_one_false` über `mp_hZ`, `mp_hCB`, `map_mSpace_le` | `paket-n4`, unverändert per Import |
| Gerade T, M = T ⊕ N = f₁⁻¹(T) | `N4.comap_le_mSpace_of_sCore_eq_one`, in `delta_one_false` | `paket-n4`, unverändert per Import |
| Glied vom Rang 2 (Kombination maximalen Rangs modulo I), A_f(T) ⊆ T | `N4.exists_smul_rank_ge`, `N4.map_mSpace_le`, in `delta_one_false` | `paket-n4`, unverändert per Import |
| q = 4 und q = 3 über (11): alle G_i(D_R) ⊆ M | Schluss von `N4.delta_one_false` (`U_* ⊆ M`) | `paket-n4`, unverändert per Import |
| U′ = U/D_R, Ränge bleiben | `fX`, `fX_eq_qF`, `quotient_ranks` (für jedes d ≥ 2) | Kopie von `N4Quotient` (`Objects`, `n4_quotient_ranks`), Y → U; die abstrakten `N4.qF`, `N4.range_sumMap_qF`, `N4.range_skewExt_qF`, `N4.sCore_qF`, `N4.kerD_qF` per Import |
| x₁ maximalrangig, Ergänzung zur Basis | `exists_maxRank_completion`, `rkComb_fXFamily_le` | Kopie von `N4Defect` (`Star`, `Exists`), Schranke m → a·m |
| Rückkehrabbildungen G_x : D_R → U′, linear in η und x | `psiLin`, `retMap`, `retMap_eq_of_isFamily`, `Gmap`, `Gmap_add`, `Gmap_smul`, `Gmap_single_zero` | Kopie von `N4Coupling` (`Return`), Y → U |
| (11) auf U′ | `coupling`: f_x G_{x′} = f_{x′} G_x | neu, aus `family_comm_star` (E4) |
| G_{w₁}, G_{w₂}, G_{w₃} spannen U′ | `iSup_range_Gmap_eq_top` | neu, aus `returns_span` (E4) und dem Argument von `N4.iSup_range_Gmap_completion` |
| (14): ρ = 3, δ = 1, k = 5, 𝒜B(D_R) = B; dazu e = 2 und h ≤ l + 3 | `fourteen` | neu, siehe unten |
| Ausschluss (d,a) = (3,2) | `last_exclusion` (unendlicher Körper, SN1, SN2, `QuadPolar`) | neu, `fourteen` + `N4.delta_one_false` |
| dasselbe am generischen Punkt | `gen_last_exclusion` (alle α_t ≠ 0, jeder Körper K) | Zusammensetzung mit `genSN1`, `genSN2`, `quadPolar_genAlg`; Instanz `Infinite (GField K d a)` wie `N4.infinite_GField` |
| Ausschluss für alle d ≥ 3, a ≥ 2 | `gen_exclusion` | `gen_last_exclusion` und `gen_general_exclusion` (E4) |

**(14) im Einzelnen** (`fourteen`). Die Zahlen sind ρ = rk f₁, δ, l, h, k = dim U′, s = dim D_R und dim N_{U′} = dim ker f₁.

1. ρ ≥ 3: `lemma14` (E1), über `isGreatest_starRank_iff`.
2. 3ρ + 2δ + l ≤ 2h: (2) auf U′ (`N4.star_bound_doubled`). Mit `quotient_ranks` sind l und h die Werte von `Lq` und `Hq`.
3. 2h ≤ l + 6e: (6) (`master_inequality`) mit dim P = 2m + l (`finrank_P`).
4. 3 + h ≤ l + 3e: (7w) + (8) (`seven_eight`, E4).
5. dim N_{U′} ≤ 2δ: S1 (1) auf U′ (`N4.finrank_ker_le`, gemeinsamer Kern 0).
6. k + s = 2m, k = ρ + dim N_{U′}.

Aus 2. und 3. folgt 3ρ + 2δ ≤ 6e ≤ 12. Mit 1. bleibt ρ = 3, δ ≤ 1 oder ρ = 4, δ = 0, also k ≤ ρ + 2δ ≤ 5. Wegen m ≥ 4 gilt s ≥ 3, und (10) (`kernel_bound`) gibt k ≥ 5. Also ist k = 5, δ = 1, ρ = 3 und s + 6 = 2m + 1. Daraus folgt 𝒜B(D_R) = B (`kernel_equality`), und die G_i spannen U′ (`returns_span`). Ebenso folgt e = 2, denn e ≤ 1 gäbe 3ρ ≤ 6. Aus 4. folgt h ≤ l + 3e − 3 ≤ l + 3.

**Abweichungen von S1 §7.**

1. **Keine Fallunterscheidung nach q.** h ≤ l + 3 folgt hier aus (7w) + (8), ohne (7). Damit sind die Voraussetzungen von `N4.delta_one_false` erfüllt, und der Satz schließt alle q zugleich aus. S1 §7.2 braucht (7), um q ≤ 2 auszuschließen. Hier wird q nirgends bestimmt.
2. **Keine Wahl von Komplementen.** Die Blockschreibweise [A_f B_f; C_f D_f] von S1 steht in `paket-n4` koordinatenfrei (siehe den Kopf von `N4Pencil.lean` und `N4Relation.lean`). Die Schur-Koeffizienten kommen aus der Polynomeigenschaft in λ über endlich viele Eigenwerte (`N4.finite_not_injective_add_smul`). Dafür braucht es einen unendlichen Körper. `last_exclusion` setzt deshalb `[Infinite K]` voraus. Am generischen Punkt ist das erfüllt (`infinite_GField`), sodass `gen_last_exclusion` über jedem Körper K gilt.
3. **Lineare Rückkehrabbildungen.** E3 liefert E_η nur als Existenzaussage (`IsFamily`). `delta_one_false` braucht G_j als lineare Abbildungen auf D_R. `retMap` definiert sie über die Injektivität von b, wie `N4Coupling`. Der Satz `retMap_eq_of_isFamily` verbindet beide Fassungen.
4. **(1) auf U′ statt in U.** E4 hat (1) nur für δ = 0 (`kerR_ge_of_sDim_eq_zero`). Hier wird die volle Form k ≤ ρ + (d − 1)δ auf U′ gebraucht. Sie kommt unverändert aus `N4.finrank_ker_le`, angewandt auf die Ergänzungsbasis mit f₁ maximalen Rangs.
5. **Name `coupling`.** Es gibt auch `N4.coupling`. Da `PlusOneLast` den Namensraum `N4` nicht öffnet und alle Namen unter `YangBounds.PlusOne` liegen, gibt es im Axiom-Check keinen Konflikt.

### E5.3 `#print axioms`

Ausgabe von `gen-axioms`/`axiom-report` (lokal, wie im Workflow): 877 Sätze in 27 Modulen, darunter die vier neu in die Bauliste aufgenommenen Module aus `paket-n4`. 58 Einträge stammen aus `PlusOneLast`, mitgezählt die vom Elaborator erzeugten Hilfssätze. Das Ergebnis ist `AXIOM-SUMMARY|theorems=877|nonstandard=0`: Kein Satz hängt von einem Axiom außer `propext`, `Classical.choice` und `Quot.sound` ab. Die tragenden Sätze nach den `#print axioms`-Zeilen der Datei:

| Modul | Satz | Axiome |
|---|---|---|
| PlusOneLast | `quotient_ranks`, `rkComb_fXFamily_le`, `exists_maxRank_completion`, `coupling`, `iSup_range_Gmap_eq_top`, `fourteen`, `last_exclusion`, `gen_last_exclusion`, `gen_exclusion` | propext, Classical.choice, Quot.sound |
| N4Relation (unverändert) | `delta_one_false` | propext, Classical.choice, Quot.sound |

### E5.4 Bauweg und Actions-Lauf

**Lokal.** Toolchain wie in §E3.4: `leanprover/lean4:v4.36.0` aus dem GitHub-Release, eingebunden mit `elan toolchain link`, Mathlib über `lake exe cache get`. Dann die Schritte des Workflows auf einem sauberen `lean/YangBounds/`:

```
python3 ../.github/scripts/erkundung_pakete.py stage ../erkundung/format-npm/lean/paket-stapleton-module.txt .. modules.txt
lake build $(cat modules.txt)                       # Build completed successfully (4297 jobs)
python3 ../.github/scripts/erkundung_pakete.py sorry-check modules.txt build.txt   # SORRY-COUNT|0
python3 ../.github/scripts/erkundung_pakete.py gen-axioms modules.txt PaketAxioms.lean
lake env lean PaketAxioms.lean > axioms.txt
python3 ../.github/scripts/erkundung_pakete.py axiom-report modules.txt axioms.txt  # AXIOM-SUMMARY|theorems=877|nonstandard=0
```

Die kopierten Dateien unter `lean/YangBounds/` habe ich danach wieder entfernt. Es gibt kein `sorry`, kein `native_decide` und keine eigenen Axiome. Der Workflow und `erkundung_pakete.py` bleiben unverändert.

**Actions:** siehe §E5.6.

### E5.5 Stand und Schätzung für E6

**Gebaut, ohne `sorry`:** alle Punkte des Auftrags, dazu der Ausschluss (d,a) = (3,2) als eigener Satz (`last_exclusion`, `gen_last_exclusion`). Mit `gen_exclusion` gilt der Ausschluss jetzt für alle Formate. Für jede Zerlegung von ⟨d+1, a+1, m⟩ mit d ≥ 3, a ≥ 2, m ≥ d + 1 und lauter von null verschiedenen linken Formen, über jedem Körper K, ist die Länge nicht (n + p)·m + e mit e ≤ d − 1.

E5 umfasste in diesem Lauf 555 Zeilen in einer Datei. Davon sind etwa 250 Zeilen Kopien aus `paket-n4` mit Y → U. Die Schätzung aus §E4.6 lag bei 700–1 300 Zeilen in 1–2 Läufen. Der Rest ist kleiner geworden, weil die Fallarbeit von S1 §7 abstrakt schon in `N4.delta_one_false` vorlag und h ≤ l + 3 direkt aus `seven_eight` folgt.

**Was bis zum Endsatz fehlt (E6):**

1. **Weglassen der Nullprodukte.** `gen_exclusion` setzt voraus, dass alle α_t ≠ 0 sind. Für den Endsatz müssen Summanden mit α_t = 0 entfernt werden (`removeZeroAlpha` aus `YangN3Teil2`). Danach ist die Länge kleiner, also gilt r′ ≤ r.
2. **Länge unter (n+p)m.** Die Ausschlusssätze setzen r = (n+p)m + e mit e ∈ ℕ voraus (§E4.2, Abweichung 6). Eine Zerlegung kürzer als (n+p)m muss gesondert abgefangen werden. Eine Möglichkeit ist, mit Summanden α_t ≠ 0, β_t = 0 aufzufüllen. Ob das mit `removeZeroAlpha` und den Voraussetzungen von `genSN1` verträglich ist, habe ich nicht geprüft. `genSN1` braucht nur α_t ≠ 0. Ein Summand mit β_t = 0 stört die Brent-Gleichungen nicht, also ist das wohl der kürzeste Weg. Alternativ reicht eine Folgerung r ≥ (n+p)m aus einer bekannten Schranke.
3. **Brücke zu `MatMulRank`.** `YangBounds.Basic` hat `le_tensorRank_iff` schon für jede innere Dimension, `n4_rank_ge` (`paket-n4`, `N4Large.lean`) zeigt den Aufruf. Es fehlen der Endsatz `stapleton_plus_one_all` mit (n, p, m) = (d+1, a+1, m), die Übersetzung zwischen `YangBounds.tensorRank` und `MatMulRank.tensorRank` (wie in den Endsätzen des Hauptbaums) und die Lösungsdatei gegen `PlusOneStatements.lean`.
4. **Comparator-Konfiguration** für die Lösungsdatei.

| Etappe | Inhalt | Schätzung |
|---|---|---|
| E6 | `removeZeroAlpha` und Auffüllen bis (n+p)m, Brücke zu `MatMulRank` (Muster: Endsätze des Hauptbaums und `paket-n4`, `n4_rank_ge`), Endsatz, Lösungsdatei, Comparator-Konfiguration | 200–400 Zeilen, ein Lauf |

Die Unsicherheit liegt jetzt vor allem in Punkt 2. Die Brücke zu `MatMulRank` habe ich nur in den Signaturen von `YangBounds.Basic` angesehen, nicht im Einzelnen.

### E5.6 Actions

Workflow `Lean build (erkundung n2n)` auf Pull Request #1384, Lauf 49849472239, Job `Build paket-stapleton and report axioms` (153604455168): `success`. Gebaut wurde der Merge-Commit `fe4be60e7e621ab1c35e060ec4cdd15326586fbb`, also Commit `065b148` auf `main` `75dfb49`. `main` war inzwischen von `20c30ef` auf `75dfb49` (#1383) vorgerückt; die Commits dazwischen berühren weder `erkundung/format-npm/lean/` noch `.github/`. Das Protokoll zeigt `Build completed successfully (4297 jobs)`, `SORRY-COUNT|0` und `AXIOM-SUMMARY|theorems=877|nonstandard=0`, wie lokal. Die vier anderen Pakete des Workflows bauten im selben Lauf ebenfalls (`success`). Spätere Commits auf dem Zweig ändern nur diesen Bericht.

## Etappe E6

Auftrag: `erkundung/format-npm/auftrag-opus-lean-stapleton-plus-eins-e6.md`. Claude Code, Opus 5.5. Außerhalb der Stufen, ungeprüft, kein Status.

### E6.0 Lesestand, Gelesenes, Abgrenzung

- **Lesestand:** `ac600737c1fc2c4756787cdd11320d3b5673e521`, der erste Commit auf `main`, der die Auftragsdatei enthält. Mein Zweig `claude/loving-faraday-eqkrz6` geht von `003a9a3` ab (Merge von #1388), dem Stand von `main` bei Beginn. Die Commits zwischen beiden Ständen ändern unter `erkundung/format-npm/lean/` nichts.
- **Gelesen:**
  - `CLAUDE.md` (in der Sitzung eingeblendet) und die Auftragsdatei.
  - Dieser Bericht, zuerst §E5.5, dazu §0–§4 und §E3.4.
  - `PlusOneStatements.lean` ganz, aus `PlusOneLast.lean` und `PlusOneExclusion.lean` die Signaturen von `gen_exclusion`, `gen_last_exclusion` und `gen_general_exclusion`.
  - Aus dem Hauptbaum nur lesend: `lean/YangBounds/Basic.lean` (Definitionen, `entryForm`, `le_tensorRank_iff`), aus `lean/YangBounds/YangN3Teil2.lean` `removeZeroAlpha` mit seinen zwei Sätzen, aus `lean/MatMulRank/Solution.lean` `tensorRank_eq_yangBounds`, `lean/comparatorBundle.json` und den Kopf von `.github/workflows/comparator.yml`.
  - Erkundung: `paket-buendel/BundleSolution.lean` ganz, `paket-buendel-astra/BundleSymmetric.lean`, aus `paket-n4/N4Large.lean` `n4_rank_ge`, `paket-19/comparatorBundle.json` mit dem Abschnitt dazu in `bericht-19.md`, die Baulisten `paket-425-module.txt` und `paket-n4-module.txt`, den Kopf von `.github/scripts/erkundung_pakete.py`.
  - Aus `erkundung/format-npm/opus-buendelung-stapleton-yang.md` den §7 (Lean-Entwurf).
- **Nicht gelesen:** `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/`. Aus dem Projektgedächtnis wurde mir nichts eingeblendet. `versuche/` habe ich nicht erneut durchsucht.
- **Keine Fremdmodelle, keine Subagenten.** Jeder lokale `lake build` lief unter 30 Minuten (der längste rund zwei Minuten).
- **Zeit:** Nach der Uhr des Containers lief die Arbeit von 17:08 bis etwa 17:30 UTC, also deutlich unter den zwei Sitzungsstunden des Auftrags.

### E6.1 Neue Dateien

| Datei | Zeilen | Inhalt | sha256 |
|---|---:|---|---|
| `PlusOneEnd.lean` | 137 | Nullprodukte weglassen, Auffüllen (`padOne`, `pad`, `pad_alpha_ne_zero`), Schranke für jede Zerlegung (`bound_algorithm`), für `YangBounds.tensorRank` (`plus_one_rank_ge`, `stapleton_rank_ge`) | `33ede88a…1440` |
| `PlusOneSolution.lean` | 47 | Lösungsdatei: `MatMulRank.stapleton_plus_one_all` ohne `sorry`, über die Brücke `MatMulRank.tensorRank_eq_yangBounds` | `3099fae1…fbf4` |
| `PlusOneConsequences.lean` | 98 | Folgerungen aus Plan §7: `BilinearAlgorithm.transp`, `tensorRank_transpose`, `stapleton_plus_one_symmetric`, `stapleton_plus_one_prose` | `0f8f32a8…8176` |
| `PlusOneBundle.lean` | 37 | `plus_one_bundle` (Plan §7), mit `yang_plus_one_all` aus `paket-buendel/BundleSolution.lean` | `decd53af…a7a0` |
| `comparatorStapleton.json` | 6 | Comparator-Konfiguration für das Paar Aussagen-Datei/Lösungsdatei | `c7f5bb30…79d` |
| `../paket-stapleton-module.txt` | +36 | Bauliste: E6-Dateien und die Abhängigkeiten von `BundleSolution.lean` | `f254c759…c6e7` |

Jede `.lean`-Datei beginnt mit `module`. Unter `lean/` habe ich nichts geändert. Von den Dateien aus E1 bis E5 ist nur die Bauliste ergänzt, keine `.lean`-Datei, auch nicht `PlusOneStatements.lean`. Workflow und `erkundung_pakete.py` bleiben unverändert.

### E6.2 Was formalisiert ist

**Punkt 1: Nullprodukte.** `bound_algorithm` wendet `YangN3Teil2.removeZeroAlpha` an. Die Sätze `removeZeroAlpha_alpha_ne_zero` und `removeZeroAlpha_length_le` liefern eine Zerlegung der Länge r′ ≤ r mit lauter α_t ≠ 0. Damit die Instanzen der Filtermenge nicht aufeinandertreffen, läuft der Schluss über eine Hilfsaussage `key`, die für jede Länge r′ ≤ r gilt. Die Kardinalität wird dabei nicht ausgeschrieben.

**Punkt 2: Längen unter (n+p)m.** Ich fülle auf, wie in §E5.5 vorgeschlagen. `padOne` hängt einen Summanden (α, β, C) = (`entryForm 0 0`, 0, 0) vorn an (`Fin.cons`). Sein Beitrag zur Brent-Summe ist α(A)·0·0 = 0, und `correct` folgt aus `Fin.sum_univ_succ` und `simp`. `pad alg k` wiederholt das k-mal. `pad_alpha_ne_zero` zeigt: Hat die Ausgangszerlegung lauter α_t ≠ 0, so auch die aufgefüllte, denn `entryForm 0 0 ≠ 0` (`entryForm_zero_ne_zero`, ausgewertet an der Einsmatrix).

**Verträglichkeit mit `genSN1`.** `gen_exclusion` braucht über `genSN1` nur α_t ≠ 0 für jedes t. Die aufgefüllte Zerlegung erfüllt das, ganz gleich, wie β_t aussieht. Die übrigen Voraussetzungen von `gen_exclusion` (`genSN2`, `quadPolar_genAlg`) stellt der Satz selbst am generischen Punkt her, für jede Zerlegung. Die Reihenfolge ist daher: erst `removeZeroAlpha`, dann `pad`. Bei umgekehrter Reihenfolge würde `removeZeroAlpha` die aufgefüllten Summanden behalten, denn ihr α ist nicht null. Auch das ginge, wäre aber umständlicher.

**Schluss** (`bound_algorithm`). Sei N = (d+1+(a+1))·m, und angenommen r < N + d. Nach Punkt 1 gibt es r′ ≤ r. Fülle mit N − r′ Summanden auf (natürliche Subtraktion). Die neue Länge ist r′ + (N − r′) = N + e mit e = r′ + (N − r′) − N. Ist r′ ≤ N, so ist e = 0. Sonst ist e = r′ − N ≤ r − N < d. In beiden Fällen gilt e + 1 ≤ d, denn d ≥ 3. `gen_exclusion` gibt den Widerspruch. Beide Ungleichungen schließt `omega`.

**Schranke für den Rang.** `plus_one_rank_ge` folgt aus `le_tensorRank_iff`, wie `N4.n4_rank_ge`. `stapleton_rank_ge` setzt n = d + 1 und p = a + 1 und ist die Aussage des Endsatzes für `YangBounds.tensorRank`.

**Punkt 3: Brücke und Endsatz.** Die Brücke gibt es schon: `MatMulRank.tensorRank_eq_yangBounds` (`lean/MatMulRank/Solution.lean`) gilt für jede innere Dimension. `BundleSolution.lean` und `RectSolution.lean` benutzen sie ebenso. `PlusOneSolution.lean` folgt dem Muster von `BundleSolution.lean`: Es importiert `MatMulRank.Definitions`, `MatMulRank.Solution` und `YangBounds.PlusOneEnd`, nicht aber die Aussagen-Datei, denn es erklärt denselben Namen. Der Beweis ist `rw [tensorRank_eq_yangBounds]` und dann `stapleton_rank_ge`. Eine neue Brücke war nicht nötig.

**Abgleich der Aussage.** Die Kopfzeilen des Satzes stimmen in beiden Dateien zeichengleich überein (`diff`). Außerdem habe ich lokal zwei Prüfdateien im Scratchpad übersetzt, eine mit `import YangBounds.PlusOneStatements`, eine mit `import YangBounds.PlusOneSolution`. Beide enthielten `set_option pp.all true`, `#check @MatMulRank.stapleton_plus_one_all`, `#print MatMulRank.BilinearAlgorithm` und `#print MatMulRank.tensorRank`. Die beiden Ausgaben (je 388 Zeilen) sind gleich (`diff` leer). Die Aussagen-Datei habe ich dafür als `YangBounds.PlusOneStatements` gebaut. Sie warnt wie erwartet nur in Zeile 97 vor `sorry`. Den Comparator selbst habe ich nicht ausgeführt.

**Punkt 4: Comparator-Konfiguration** `comparatorStapleton.json`. Felder und Reihenfolge folgen `lean/comparatorBundle.json` und `paket-19/comparatorBundle.json`:

```json
{
  "challenge_module": "YangBounds.PlusOneStatements",
  "solution_module": "YangBounds.PlusOneSolution",
  "theorem_names": ["MatMulRank.stapleton_plus_one_all"],
  "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"]
}
```

Die Modulnamen sind die, unter denen der Erkundungsbau die Dateien übersetzt (`lean/YangBounds/<Name>`). Für den Hauptbaum sind sie umzustellen, siehe §E6.6. Die Konfiguration steht in keinem Workflow. `comparator.yml` liest nur Dateien unter `lean/`.

**Folgerungen aus Plan §7** (eigene Dateien, nicht in der Aussagen-Datei). `PlusOneConsequences.lean` übernimmt den Entwurf aus §7 mit denselben Namen und Beweisen. Neu ist nur, dass `stapleton_plus_one_all` jetzt der bewiesene Satz aus `PlusOneSolution.lean` ist statt eines Kopfes mit `sorry`. Der Entwurf lief ohne Änderung durch. Den Import `Mathlib.Data.Matrix.Basic` für `Matrix.transpose_sum` liefert `MatMulRank.Solution` mit.

- `tensorRank_transpose`: R(⟨n,p,m⟩) = R(⟨m,p,n⟩) für jedes p.
- `stapleton_plus_one_symmetric`: nm + p·max(n,m) + min(n,m) ≤ R(⟨n,p,m⟩) + 1 für n, m ≥ 4 und p ≥ 3.
- `stapleton_plus_one_prose`: die Prosa-Fassung (S+1). Ihre Bedingung (p−1)m ≥ n−1 wird nicht benutzt.

`plus_one_bundle` braucht `yang_plus_one_all` und steht deshalb in `PlusOneBundle.lean`. Diese Datei importiert `YangBounds.BundleSolution` unverändert. Dafür nimmt die Bauliste 22 weitere Dateien aus `paket-n4`, `paket-425`, `paket-quadrat`, `paket-rechteck` und `paket-buendel` auf. Sie sind unverändert und stehen in der Bauordnung von `paket-425-module.txt`. Es ist genau die Importhülle von `BundleSolution.lean`, ohne die Dateien, die schon in der Liste stehen. Ermittelt habe ich sie mit einem kurzen Skript über die `import`-Zeilen.

### E6.3 `#print axioms`

Der Endsatz, aus dem Bauprotokoll (`#print axioms` am Ende von `PlusOneSolution.lean`):

```
'MatMulRank.stapleton_plus_one_all' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Ausgabe von `gen-axioms`/`axiom-report`, lokal wie im Workflow: `AXIOM-SUMMARY|theorems=1646|nonstandard=0`. Das sind 53 Module, darunter die 22 neu aufgenommenen Abhängigkeiten. Kein Satz hängt von einem anderen Axiom als `propext`, `Classical.choice` und `Quot.sound` ab. Die tragenden Sätze:

| Modul | Satz | Axiome |
|---|---|---|
| PlusOneEnd | `entryForm_zero_ne_zero`, `padOne_alpha_ne_zero`, `pad_alpha_ne_zero`, `bound_algorithm`, `plus_one_rank_ge`, `stapleton_rank_ge` | propext, Classical.choice, Quot.sound |
| PlusOneSolution | `MatMulRank.stapleton_plus_one_all` | propext, Classical.choice, Quot.sound |
| PlusOneConsequences | `MatMulRank.tensorRank_transpose`, `MatMulRank.stapleton_plus_one_symmetric`, `MatMulRank.stapleton_plus_one_prose` | propext, Classical.choice, Quot.sound |
| PlusOneBundle | `MatMulRank.plus_one_bundle` | propext, Classical.choice, Quot.sound |

### E6.4 Bauweg und Actions-Lauf

**Lokal.** Die Toolchain wie in §E3.4: `leanprover/lean4:v4.36.0` aus dem GitHub-Release, entpackt mit dem Python-Paket `zstandard`, eingebunden mit `elan toolchain link`. Mathlib kam über `lake exe cache get`. Dann liefen die Schritte des Workflows auf einem sauberen `lean/YangBounds/`:

```
python3 ../.github/scripts/erkundung_pakete.py stage ../erkundung/format-npm/lean/paket-stapleton-module.txt .. modules.txt
lake build $(cat modules.txt)                       # Build completed successfully (4691 jobs)
python3 ../.github/scripts/erkundung_pakete.py sorry-check modules.txt build.txt   # SORRY-COUNT|0
python3 ../.github/scripts/erkundung_pakete.py gen-axioms modules.txt PaketAxioms.lean
lake env lean PaketAxioms.lean > axioms.txt
python3 ../.github/scripts/erkundung_pakete.py axiom-report modules.txt axioms.txt  # AXIOM-SUMMARY|theorems=1646|nonstandard=0
```

Zuerst lief der Bau nur mit `PlusOneEnd` und `PlusOneSolution` (4327 Jobs, `SORRY-COUNT|0`, `AXIOM-SUMMARY|theorems=893|nonstandard=0`), danach mit den Folgerungen. Die kopierten Dateien unter `lean/YangBounds/` habe ich danach wieder entfernt. Es gibt kein `sorry` außer im Endsatz der Aussagen-Datei, kein `native_decide` und keine eigenen Axiome.

**Actions:** siehe §E6.7.

### E6.5 Stand

**Gebaut, ohne `sorry`:** alle vier Punkte des Auftrags und die Folgerungen aus Plan §7. Das sind `removeZeroAlpha` im Schluss, das Auffüllen bis (n+p)m, der Endsatz `MatMulRank.stapleton_plus_one_all` in der Lösungsdatei mit der vorhandenen Brücke und die Comparator-Konfiguration. Dazu kommen `tensorRank_transpose`, `stapleton_plus_one_symmetric`, `stapleton_plus_one_prose` und `plus_one_bundle`. Die Etappen E1 bis E6 sind damit gebaut. Das ist eine Aussage über den Bau. Den Status setzt nach CLAUDE.md nicht dieser Bericht.

E6 umfasste 319 Zeilen Lean in vier Dateien, davon 137 Zeilen für den eigentlichen Schluss. Die Schätzung aus §E5.5 lag bei 200–400 Zeilen in einem Lauf. Punkt 2, den §E5.5 als unsicher nannte, ging ohne Hürde: Das Auffüllen braucht nur α_t ≠ 0, und genau das verlangt `genSN1`.

**Offen:**
- Der Comparator ist nicht ausgeführt. Geprüft sind die Gültigkeit der Konfiguration als JSON, die Gleichheit der Kopfzeilen und der `pp.all`-Ausgaben (§E6.2) und die Axiomzeilen.
- Die Abhängigkeiten aus E1 bis E5 sind ungeprüft. Das gilt besonders für die Pakete `paket-n4`, `paket-quadrat` und `paket-rechteck`, die per Import eingehen, und für die 22 neuen Dateien aus `paket-425`/`paket-buendel`, die nur `plus_one_bundle` braucht. Der Endsatz selbst hängt nicht von `PlusOneConsequences` und `PlusOneBundle` ab.

### E6.6 Für eine Überführung in den Hauptbaum

1. **Modulnamen der Comparator-Konfiguration.** Im Hauptbaum heißen die Paare `MatMulRank.Challenge…`/`MatMulRank.Solution…`. Werden die Dateien etwa zu `MatMulRank/ChallengeStapleton.lean` und `MatMulRank/SolutionStapleton.lean`, sind `challenge_module` und `solution_module` umzustellen. Dazu kommen ein Eintrag in `comparator.yml` (Auslöserpfade und Matrix) und der Import in der Lösungsdatei.
2. **Gleicher Satzname in zwei Dateien.** `PlusOneStatements.lean` und `PlusOneSolution.lean` erklären beide `MatMulRank.stapleton_plus_one_all`. Sie dürfen nie zusammen importiert werden, wie bei `BundleStatements`/`BundleSolution`. Der Erkundungsbau hält die Aussagen-Datei deshalb aus der Bauliste heraus.
3. **Namen in `MatMulRank`.** `PlusOneConsequences.lean` erklärt `MatMulRank.trL`, `MatMulRank.BilinearAlgorithm.transp` und `MatMulRank.tensorRank_transpose`. Unter `lean/` und `erkundung/` gibt es diese Namen heute nicht (`grep`). Es gibt aber `YangBounds.Transponiert444.transp` für p = 2 (anderer Namensraum, kein Konflikt) und `MatMulRank.tensorRank_swap_two` in `paket-buendel-astra`. `trL` ist sehr kurz. Bei einer Überführung empfiehlt sich ein sprechenderer Name, oder `trL` wandert in einen eigenen Namensraum.
4. **Namen in `YangBounds.PlusOne`.** Alle Hilfssätze von E1 bis E6 liegen unter `YangBounds.PlusOne`. Kurze Namen wie `pad`, `padOne`, `bound_algorithm`, `coupling` und `fourteen` sind nur dort eindeutig. In diesem Namensraum gibt es im Hauptbaum noch nichts.
5. **Dateinamen.** Der Erkundungsbau kopiert alle Dateien flach nach `lean/YangBounds/<Name>.lean`. `PlusOne…` ist unter `lean/YangBounds/` frei. Gleiches gilt für die mitgebauten Abhängigkeiten aus `erkundung/n2n/lean/`, die selbst noch nicht im Hauptbaum liegen.
6. **Dateigrößen.** `PlusOneGeneric.lean` (590 Zeilen), `PlusOneBarrier.lean` (581) und `PlusOneLast.lean` (555) sind die größten Dateien. Keine Datei des Pakets ist länger als 600 Zeilen. Das ganze Paket umfasst 16 `.lean`-Dateien mit zusammen 4 863 Zeilen, die Aussagen-Datei eingeschlossen. Der lokale Bau aller E6-Dateien dauerte rund zwei Minuten. Die Zeiten einzelner Dateien habe ich nicht gemessen.
7. **Abhängigkeitskette.** Der Endsatz braucht `paket-quadrat`, `paket-rechteck` und `paket-n4` bis `N4Relation`, nicht aber `paket-425`. Nur `plus_one_bundle` zieht `paket-425` und `paket-buendel` nach. Eine Überführung des Endsatzes allein kann `PlusOneBundle.lean` und die zugehörigen 22 Zeilen der Bauliste weglassen.
8. **Universen.** Die Lösungsdatei hat wie `BundleSolution.lean` den Universumsparameter `u`. Die `pp.all`-Ausgabe zeigt in beiden Dateien `stapleton_plus_one_all.{u_1}`.

### E6.7 Actions

Der Workflow `Lean build (erkundung n2n)` lief auf Pull Request #1390, Lauf 49858245611. Der Job `Build paket-stapleton and report axioms` (153635686320) endete mit `success`. Gebaut wurde der Merge-Commit `f4d92053f09bc59f0c13c7ae0300c855c212705a`, also Commit `a812cb6` des Zweigs auf `main`. Das Protokoll zeigt `Build completed successfully (4691 jobs)`, `SORRY-COUNT|0` und `AXIOM-SUMMARY|theorems=1646|nonstandard=0`, wie lokal. Dazu kommt die Zeile `'MatMulRank.stapleton_plus_one_all' depends on axioms: [propext, Classical.choice, Quot.sound]`. Die vier anderen Pakete des Workflows bauten im selben Lauf ebenfalls (`success`). Spätere Commits auf dem Zweig ändern nur diesen Bericht.
