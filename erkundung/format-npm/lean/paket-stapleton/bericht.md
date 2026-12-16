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
