# Bericht S12-10: Gerüst für R(⟨3,2,8⟩) = 40 in Lean

> Dieser Bericht setzt keinen Status und enthält kein Prüfurteil. Den Status setzt nur der Orchestrator. Maßgeblich ist der Lauf in GitHub Actions auf `stufe12` mit dem Axiom-Bericht.

- Auftrag: S12-10, Stufe 12, Runde 3, Rolle Formalisierer (Gerüst nach dem Tor). Grundlage: `lean/prosa/s12_328_bauplan.md` (Abschnitte 4, 6, 7, 9, 11 bis 13) auf `stufe12` bei `1d5f51a`.
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitt 3 (Stufe 12, mit „Nach dem Tor“, „Aussagen ändern“ über den Verweis, „Prüfung“); `STATUS.md`; `LOG.md` auf `main` (Einträge zu Stufe 12); der Bauplan ganz; `pruefer/berichte/s12-08-wegpruefung.md` und `erkundung/s12-wegpruefung/openrouter/antwort-astra.md` auf `main` (Quellen der Hinweise). Aus `lean/`: `R328Defs.lean` ganz, die Satzköpfe von `R328D.lean`, `R328E0.lean`, `R328E1.lean` und die Beweise von `nebenfall_V0`, `nebenfall_Y29` (Muster für L-28); `MatMulRank/Challenge328.lean` (Satzkopf), `Solution327.lean`, `SolutionFamily3.lean`, `Family3Check.lean`, `comparator327.json`, `comparatorFamily3.json`; `Fam3Frame.lean`, `Fam3Endsatz.lean`, `FamFrame.lean`, die Köpfe von `Upper3x2x7.lean`, `K327Endsatz.lean`, `K327Defs.lean` (Definitionen), `K327APoints.lean` (`apoints_change_unit`, `apoints_scale_alpha_apply`, `apoints_point_iff`, `apoint_change`), `K327LemmaA.lean` (`lemmaA_with_factor`), `YangN3Teil2.lean` (`changeBasis`, `matS`, `matT`, `Var`, `IsNonzeroPolyFun`), `FamDefs.lean`; `lean/Axioms.lean`; `.github/scripts/lean_report.py`; `.github/workflows/comparator.yml` und `lean-project.yml` (Ausschnitte); `lean/prosa/s11_06_geruest.md` (Muster dieses Berichts), `lean/prosa/s12_05_bericht.md`.
- Nicht gelesen: `erkundung/astra-erweiterung*/`, `erkundung/gemini-frage/`, `pruefvermerke/`, `archiv/`. Das Verfahren unter `verfahren/` und den Bericht `s12_03_*` habe ich nur nach Dateinamen und Kopf benutzt (L-32 trägt `sorry`; der Beweis ist ein eigener Auftrag).
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt die Einzeleinträge `lean-upper-3x2x6`, `git-regeln`, `lean-build-cloud`, `lean-yang-bounds`, `lean-project-ci`. Benutzt habe ich daraus nur den Hinweis, die Toolchain aus den GitHub-Releases zu laden.
- Keine Subagenten, keine Fremdmodell-Anfrage. Kein eigenes Axiom, kein `native_decide`. Nichts ins Projektgedächtnis geschrieben.

## 1. Ergebnis

Auf dem Zweig liegt das Gerüst aller noch fehlenden Aussagen des Bauplans (Abschnitt 11.2) als Lean-Sätze, dazu eine neue Aussage L-36 für den berichtigten Schritt (5R.2). Der Endsatz `MatMulRank.rank_three_two_eight_eq_40 (K : Type u) [Field K] : tensorRank K 3 2 8 = 40` in `lean/MatMulRank/Solution328.lean` ist ohne eigenes `sorry` aus diesen Aussagen zusammengesetzt; der Lean-Bau bestätigt das. `sorry` steht genau an den 20 Aussagen, die der Bauplan dafür vorsieht (L-09 bis L-27 und L-32).

**Lokaler Bau** (Lean 4.36.0 aus dem GitHub-Release von `leanprover/lean4`, Mathlib-Cache über `lake exe cache get`, beides ohne Sperre): `lake build` „Build completed successfully (4451 jobs)“. Mit dem Skript des Workflows auf diesem Bau-Log:

- `SORRY: 20 declaration(s) with 'declaration uses sorry' in the build log`
- `SORRY: 20 'sorry' token(s) in the sources outside comments`
- `TOTAL: SORRY=27, STANDARD=148`
- `SKELETON <3,2,8> (L-01 to L-36): 27 with sorryAx, 9 without sorryAx (STANDARD), 0 OTHER or MISSING, of 36`
- die übrigen Summenzeilen unverändert: `<3,2,7>` 32 STANDARD, `<3,2,5k+2>` 25 STANDARD, `<3,2,5k+3>` 14 STANDARD.

Ohne `sorryAx`: L-01 bis L-08 (Tor) und L-36. Mit `sorryAx`: L-09 bis L-35 (die 20 offenen Aussagen und die 7 Zusammensetzungen, die von ihnen abhängen). Maßgeblich ist der Lauf in Actions (Abschnitt 7).

## 2. Dateien

Neu (alle im Namensraum `YangBounds.R328`, außer L-32 in `YangBounds.Upper3x2x8` und L-34 in `MatMulRank`):

| Datei | Aussagen | SHA-256 |
|---|---|---|
| `lean/YangBounds/R328Frame.lean` | L-09 `pair_b0` (mit Definition `b0num`), L-36 `b0_change` (bewiesen), L-10 `frame_b0` | `80a261d84b016f732b911287dbfaa86b16e0615d9bc87a361095ac0e1bfc6ee4` |
| `lean/YangBounds/R328Fasern.lean` | L-11 `fibers_YO`, L-12 `k2_eq_fiber`, L-13 `dsp_eq_prod`, L-15 `KOn_Om_le_Kpp` | `fd24994f52a21fa11124cd01a07f9d83f69e59b4215788d48791929cf4c0835a` |
| `lean/YangBounds/R328Raeume.lean` | L-14 `Z_le_KOn_Om`, L-16 `KOn_Om_le_U_sup_Z`, L-17 `J30_eq_delta`, L-18 `f0N_eq_subP1` | `1587a4bf3bef56b62c4b6f7fb8da3f8ed8bebd5d923aca9b431d317e075f2a7b` |
| `lean/YangBounds/R328Einschr.lean` | L-19 `chi_Z_le`, L-20 `chi_V0_le`, L-22 `fl_linear`, L-23 `key_zero` | `30e88c80b5a2e4f988703204fd94245412bc7c7a450ff05d2c020cae8e4f5bc1` |
| `lean/YangBounds/R328Buendel.lean` | Definition `det2`, L-21 `pencil` | `406ab3f50482e8c7ab2b60cf8494b1b82f8dc1387b02495a461bb34b4f1d1ef7` |
| `lean/YangBounds/R328HauptDaten.lean` | L-24 `haupt_data`, L-25 `haupt_support` | `b3c919953043c9d06d1debbc13048ed42dad2f0ed4d6a6f7b76f14d9457b7ce8` |
| `lean/YangBounds/R328HauptBuendel.lean` | L-26 `haupt_pencil` | `e70b08ad7710f9dcb94b038beae6972546af78856c17893d831b1857a08349d9` |
| `lean/YangBounds/R328Haupt.lean` | L-27 `haupt` | `ef798412f79c3badb30ef0145136d8fd885c556cfbda88db511a0745c2ce9e32` |
| `lean/YangBounds/R328Kern.lean` | L-28 `kern_328` (Zusammensetzung) | `d93f059125e271ed9b6d7cc55844e7390b389f8e72954ed545af25c35600ffff` |
| `lean/YangBounds/R328Endsatz.lean` | L-29 `kern_328_infinite`, L-30 `no_algorithm_328`, L-31 `lower_bound_328`, L-33 `rank_eq_40` (Zusammensetzungen) | `bd449217965a12da60f9dfde5c09f90b33dc6fb0286c71ad0166371deb9ba1a7` |
| `lean/YangBounds/Upper3x2x8.lean` | L-32 `rank_three_two_eight_le_40` | `65aad69e3eb580c9579e369d8de0530a171713b8d8c6f8f6ae58b9d5cf41c195` |
| `lean/YangBounds/R328Zusatz.lean` | L-35 `lower_bound_family3_ge_one` (Zusammensetzung) | `738a130579df35a82b7f2ebfeb4d68ccc727e197f044571c483d350cd7a13785` |
| `lean/MatMulRank/Solution328.lean` | L-34 `MatMulRank.rank_three_two_eight_eq_40` (Zusammensetzung) | `c62bd912b126fa256b64781763079cebe1f3666f80fc3db325b2feb4b1de634c` |
| `lean/comparator328.json` | Paar `MatMulRank.Challenge328` / `MatMulRank.Solution328`, Satz `MatMulRank.rank_three_two_eight_eq_40`, `permitted_axioms` wie `comparator327.json` | `b9419b2d26015c23bd8dc4223524dea89d1f76d19e289ac85058c6d799381a66` |

Geändert:

- `lean/Axioms.lean`: zwei `public import`-Zeilen (`YangBounds.R328Zusatz`, `MatMulRank.Solution328`) und ein eigener Block mit je einer `#print axioms`-Zeile für L-09 bis L-36.
- `.github/scripts/lean_report.py`: Liste `SKELETON_328` (L-01 bis L-36) mit Summenzeile `SKELETON <3,2,8> (L-01 to L-36)` und Tabelle in der Job-Zusammenfassung; `MatMulRank.Solution328` in `SOLUTION_MODULES`. Die Zeilen zu L-01 bis L-08 standen schon in `MAIN_THEOREMS` und werden nicht doppelt eingetragen.
- `lean/prosa/s12_328_bauplan.md`: gekennzeichneter Nachtrag zu (5R.2) direkt unter dem Schritt (Abschnitt 4 dieses Berichts), alter und neuer Wortlaut nebeneinander. Sonst nichts am Bauplan geändert.

Nicht geändert: `lakefile.toml` (Globs `YangBounds.+`, `MatMulRank.+`), alle Workflows, `MatMulRank/Challenge328.lean`, die Dateien der vier vorhandenen Aussagen, die Dateien zu B-037, `R328Defs.lean`, `R328D.lean`, `R328E0.lean`, `R328E1.lean`, README, `ergebnisse/`, `lean/prosa/s12_wegpruefung_vorlage.md`.

**`comparator328.json` kommt nicht in die Schleife von `comparator.yml`.** Solange L-09 bis L-27 und L-32 `sorry` tragen, hängt die Lösung an `sorryAx`; der Comparator würde das Paar ablehnen und den Lauf auf `stufe12` rot machen. So war es in Stufe 8 (S8-19) und Stufe 11 (S11-06, PR 308): Das Paar kommt mit dem Schlusslauf in den Workflow. Der Vergleich des Definitionsblocks für `Challenge328.lean` steht schon in `lean-project.yml` (S12-04).

## 3. Wie der Endsatz zusammengesetzt ist

Wie Abschnitt 12 des Bauplans, ohne Abweichung:

1. L-28 `kern_328`: `Fam3.spaces_fam3 1`, `Fam3.kpp_fam3 1`, `Fam3.k1` (Teil 4), `Fam3.k2`, `Fam3.k3`; Fall 1 mit `omega` zu |Y| ∈ {28, 29}, dann L-27 bzw. L-08; Fall 2 mit `omega` zu dim V_0 = 0, dann L-06.
2. L-29: aus (SC) ist keine Form null (Wert 1 an e_{00}); L-10 gibt ein Verfahren mit (FB); L-28.
3. L-30: `Fam3.no_zero_forms_fam3 1`, L-10, L-28.
4. L-31: `le_tensorRank_of_infinite`, `YangN3.yang_n3_infinite` mit m = 8, Länge 39 nach `omega`, L-30.
5. L-33: `le_antisymm` aus L-32 und L-31.
6. L-34: `rw [tensorRank_eq_yangBounds]`, L-33 (wie `Solution327.lean`).
7. L-35: k = 1 über L-31, k ≥ 2 über `Fam3.lower_bound_family3`.

## 4. Gemeldete Lücke (5R.2) und berichtigte Fassung

Die Wegprüfung (Anmerkung von GPT 6.2 Astra) nennt in (5R.2) den Satz „der Nenner ist der Wert an e_{00} und nach (R) ungleich null“: Er gilt nicht für beliebige invertierbare S, T (Gegenbeispiel: s ≠ 0 mit s^⊤M_t = 0 als erste Spalte von S), sondern nur für die in (5R.4) getroffene Wahl. Ich habe das Gegenbeispiel nachvollzogen: M_t^⊤ ist 2 × 3, hat also einen Kern ≠ 0, und jeder Vektor ≠ 0 lässt sich zu einer invertierbaren Matrix ergänzen. Die Stelle ist damit eine Lücke im Wortlaut, nicht im Weg: (5R.4) benutzt die Formel nur für das (S, T) aus (R), und dort ist α′_t(e_{00}) ≠ 0 für alle t.

**Berichtigung im Bauplan:** Nachtrag direkt unter (5R.2), mit altem und neuem Wortlaut nebeneinander. Kern des neuen Wortlauts: „Der Nenner s^⊤M_tτ_0^⊤ ist der Wert an e_{00}; er ist nicht für jede Wahl von S, T ungleich null. Erfüllt V_{S,T} die Bedingung (SN1), d. h. ist s^⊤M_tτ_0^⊤ ≠ 0 für alle t (nur dann ist das Skalieren auf (SC) erklärt), dann ist nach dem Skalieren auf (SC) der neue Wert b_0(t) gleich (s^⊤M_tτ_1^⊤)/(s^⊤M_tτ_0^⊤). Für die in (5R.4) nach (R) gewählten S, T gilt (SN1) …“

**Lean (neu, L-36), mit der Voraussetzung ausdrücklich:**

```lean
theorem b0_change {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (S : Matrix (Fin 3) (Fin 3) K) (T : Matrix (Fin 2) (Fin 2) K)
    (hS : IsUnit S.det) (hT : IsUnit T.det)
    (h1 : YangN3Teil3.SN1 (YangN3Teil2.changeBasis alg S T hS hT)) (t : Fin r) :
    ((coeffMat (alg.alpha t) *ᵥ fun y => T 0 y) ᵥ* S) 0 ≠ 0 ∧
      bVec (scaleAlg (YangN3Teil2.changeBasis alg S T hS hT) h1) 0 t =
        ((coeffMat (alg.alpha t) *ᵥ fun y => T 1 y) ᵥ* S) 0 /
          ((coeffMat (alg.alpha t) *ᵥ fun y => T 0 y) ᵥ* S) 0
```

Der Quantor ist damit richtig: Die Formel gilt für alle invertierbaren S, T, **für die das geänderte Verfahren (SN1) erfüllt**; ohne diese Voraussetzung ist `scaleAlg` nicht einmal erklärt. Die Wahl aus (5R.4) erfüllt sie, weil `K327.lemmaA_with_factor` ein stark normiertes Verfahren liefert (Teil (SN1) wird in `Fam.frame_gen` als `h1` benutzt). Der Satz ist in diesem Auftrag bewiesen (fünf Zeilen aus `K327.apoints_change_unit` und `K327.apoints_scale_alpha_apply`), ohne `sorry`, lokal STANDARD. Der Beweisauftrag für L-10 kann ihn benutzen.

Der Wortlaut von L-10 (`frame_b0`) ist ein Existenzsatz und war von der Lücke nicht betroffen; L-09 (`pair_b0`) spricht nur über den Zähler `b0num` (ohne Division) und war ebenfalls nicht betroffen.

## 5. Die übrigen Hinweise des Prüfers: Quantifizierung in Lean

| Stelle | Hinweis (`pruefer/berichte/s12-08-wegpruefung.md`) | Lean-Aussage hier |
|---|---|---|
| (5R.4) | Schritt über Polynome: Ein Produkt nicht überall verschwindender Funktionen kann über einem endlichen Körper überall verschwinden; nötig ist der Polynomring und ein unendlicher Körper | L-09 liefert ein `YangN3Teil2.IsNonzeroPolyFun g` (Polynomfunktion **und** ein Punkt mit g ≠ 0), nicht nur eine Funktion. L-09 und L-10 setzen `[Infinite K]` voraus; das Produkt bildet der Beweis von L-10 mit `YangN3Teil2.IsNonzeroPolyFun.prod`, das selbst `[Infinite K]` verlangt. Die Proportionalität in `hI` ist die der Formen des Ausgangsverfahrens (`¬ ∃ c ≠ 0, α' = c • α`), die Ränge in `hr`, `hr'` die des Ausgangsverfahrens; beides bleibt nach `K327.apoint_change` erhalten |
| (5.2 b) | Umkehrinklusion M_T + b_0·M_T ⊆ K^T nicht ausgeschrieben | L-12 (`k2_eq_fiber`) hat als Schluss die Folgerung (5.2 e) mit allen Voraussetzungen ausdrücklich: (SC), (FE), `IsAModule alg (Kpp alg)`, die Gleichheit `2 * r = 2 * finrank K (Kpp alg) + (Yset alg).card`, Faser `fiber alg ξ ⊆ Yset alg`, `x, y ∈ Kpp alg ⊓ KOn (fiber alg ξ)`, `bVec alg 0 * x = y`. Die Umkehrinklusion ist Teil des Beweises; der Dateikopf von `R328Fasern.lean` nennt sie |
| (5.9) | Linearkombination w(t*)·v − v(t*)·w; Buchstabe W doppelt belegt | L-18 (`f0N_eq_subP1`) nennt nur `f0N`, `V0`, `subP1`; kein W. Voraussetzungen ausdrücklich: (SC), (SN2), `V0 alg ≠ ⊥`, `finrank K (f0N alg) ≤ finrank K (V0 alg) + 2`. Vorlage ist `Fam.V0_fam` über `YangN3Teil3.lemma_B` (dim X + 2 ≤ dim(X + a_1X + a_2X)), die die Rechnung mit dem kleinsten größten Index nicht braucht |
| (5.15) | Linearität von F_{e_i} in h nicht begründet; X für Zahl und Unterraum | In L-26 (`haupt_pencil`) sind `R S : ↥(f0N alg) →ₗ[K] (Fin 2 → K)` lineare Abbildungen; die Linearität ist damit Teil der Aussage. `Fl alg l` ist selbst als lineare Abbildung auf D_N erklärt (`R328Defs.lean`). Die Zahlen X_i sind `X : Fin 3 → K` mit `Function.Injective X`; ein Unterraum X kommt in den Lean-Aussagen nicht vor |

## 6. Abweichungen vom Wortlaut des Bauplans

Inhaltlich keine, außer der neuen Aussage L-36. Im Einzelnen (alt = Bauplan Abschnitt 11.2, neu = Lean-Datei):

| Stelle | alt | neu | Art |
|---|---|---|---|
| (5R.2) | Prosa „… der Nenner ist der Wert an e_{00} und nach (R) ungleich null“, ohne eigene Aussage im Gerüst | neue Aussage L-36 `b0_change` mit Voraussetzung (SN1) für das geänderte Verfahren (Abschnitt 4) | Berichtigung der gemeldeten Lücke; zusätzliche Aussage, bewiesen |
| L-09 | „… `b0num α α' x ≠ 0`, mit `b0num α α' x := …`, `S = matS x`, `τ j = fun y => matT x j y`“ | `b0num` als eigene `def` in `R328Frame.lean`, Rumpf mit `YangN3Teil2.matS x` und `fun y => YangN3Teil2.matT x j y` ausgeschrieben | nur Form |
| L-21, L-26 | „`det2 p q` steht für `p 0 * q 1 - p 1 * q 0`, als lokale Abkürzung oder ausgeschrieben“ | `def det2 (p q : Fin 2 → K) : K := p 0 * q 1 - p 1 * q 0` in `R328Buendel.lean` | nur Form (vom Bauplan freigestellt) |
| L-11 bis L-35 | abgekürzte Bindungen `(alg)`, `(hs)`, `(h2)`, `(hf)`, `(hmod)`, `(heq)`, `{m r}` | mit Typen ausgeschrieben: `{m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)`, `(hs : Scaled alg)`, `(h2 : YangN3Teil3.SN2 alg)`, `(hf : FiberProp alg)`, `(hmod : IsAModule alg (Kpp alg))`, `(heq : 2 * r = 2 * finrank K (Kpp alg) + (Yset alg).card)`, `(ξ : Fin 2 → K)` | nur Form |
| L-10 | `{m r} (alg) (h0 : ∀ t, alg.alpha t ≠ 0)` | `{m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (h0 : ∀ t, alg.alpha t ≠ 0)` | nur Form |
| L-29 | `(hs) (h2) (hf)` | wie im Bauplan; `h2` und `hf` werden im Beweis nicht gebraucht (L-10 liefert ein neues Verfahren), Lean meldet zwei Hinweise „Variable name … is not explicitly referenced“ | nur Form; Wortlaut nicht geändert |
| Dateien | `Upper3x2x8.lean` ohne Angabe der Importe | importiert nur `YangBounds.Basic`; der Beweisauftrag ergänzt die Importe von `Upper3x2x7.lean` | nur Form |

Die Wortlaute von L-01 bis L-08 und alle Definitionen in `R328Defs.lean` sind unverändert.

## 7. Lauf in GitHub Actions

Die Nummern trage ich nach, sobald der Lauf auf dem Pull Request und nach dem Merge auf `stufe12` vorliegt (Meldung an den Orchestrator und Pull Request).

## 8. Offene Aussagen (mit `sorry`), Zuschnitt für die nächste Runde

Jede Aussage darf im Beweis alle anderen Aussagen des Gerüsts benutzen, auch mit `sorry`. Die Dateien sind so geschnitten, dass mehrere Bearbeiter unabhängig voneinander arbeiten können: Jede Datei unten ist ein Auftrag; keiner ändert die Datei eines anderen. Benutzt ein Beweis eine Aussage aus einer anderen Gerüst-Datei, ergänzt er nur einen Import.

| Nr. | Datei | Lean-Name | Bauplan | Umfang (Einschätzung) | benutzt (Vorschlag) |
|---|---|---|---|---|---|
| L-09 | `R328Frame.lean` | `R328.pair_b0` | (5R.1), (5R.3) | mittel: (5R.1) als lineare Algebra, dann Polynomfunktion `b0num` mit Wert ≠ 0 (Muster `K327.pair_forms`; g := b0num) | `IsPolyFun`-Regeln aus `YangN3Teil2` |
| L-10 | `R328Frame.lean` | `R328.frame_b0` | (5R), (5R.4) | mittel bis groß: Abschrift von `Fam.frame_gen` mit einem weiteren Faktor (Produkt der `pair_b0`-Polynome) | L-09, L-36, `K327.apoint_change` |
| L-11 | `R328Fasern.lean` | `R328.fibers_YO` | (5.1) | klein: Abschrift aus dem Beweis von `Fam3.k2` (`hG0a`, `hG0b`, `hfibYO`) | `Fam.scaled_basics_gen` |
| L-12 | `R328Fasern.lean` | `R328.k2_eq_fiber` | (5.2) | mittel bis groß: Fasersumme aus `Fam3.k2` mit Gleichheitsfall, Dimensionsrechnung (5.2 e) | L-11, `K327.fiber_decomposition`, `Fam.decomp_gen` |
| L-13 | `R328Fasern.lean` | `R328.dsp_eq_prod` | (5.3) | mittel | L-11, L-12 |
| L-15 | `R328Fasern.lean` | `R328.KOn_Om_le_Kpp` | (5.6) | mittel: `hOmF` aus `Fam3.k2`, Summe über Fasern in Ω | L-11 |
| L-14 | `R328Raeume.lean` | `R328.Z_le_KOn_Om` | (5.5) | klein | `Fam.decomp_gen` (Teil 3), `Fam.scaled_basics_gen` |
| L-16 | `R328Raeume.lean` | `R328.KOn_Om_le_U_sup_Z` | (5.7) | klein | L-14, L-15 |
| L-17 | `R328Raeume.lean` | `R328.J30_eq_delta` | (5.8) | mittel: Abschrift von `Fam.KS'_fam` mit der Zahlenvoraussetzung | `Fam.delta_props`, `Fam.famV0_finrank_ker_le`, `Fam.famV0_finrank_cube_ge` |
| L-18 | `R328Raeume.lean` | `R328.f0N_eq_subP1` | (5.9) | klein bis mittel: Abschrift von `Fam.V0_fam` | `YangN3Teil3.lemma_B`, `Fam.spaces_gen` |
| L-19 | `R328Einschr.lean` | `R328.chi_Z_le` | (5.10) | mittel | L-11, `Fam.delta_props` |
| L-20 | `R328Einschr.lean` | `R328.chi_V0_le` | (5.11) | mittel | L-02, L-03, L-11 |
| L-22 | `R328Einschr.lean` | `R328.fl_linear` | (5.14) | klein: Rechnung aus den Definitionen | `Fl_fst`, `Fl_snd`, `piNl_apply` (`R328D.lean`) |
| L-23 | `R328Einschr.lean` | `R328.key_zero` | (5.17) | klein | L-03, L-04 |
| L-21 | `R328Buendel.lean` | `R328.pencil` | (5.16) | mittel: reine lineare Algebra, Polynom vom Grad ≤ 2 mit drei Nullstellen, Fallunterscheidung | – |
| L-24 | `R328HauptDaten.lean` | `R328.haupt_data` | (5.0) | klein bis mittel: Zahlen wie in L-28, dazu `K″ = K′ ⊕ Z` über Dimension | `Fam3.spaces_fam3`, `Fam3.kpp_fam3`, `Fam3.k1`, `Fam3.k2`, `Fam.decomp_gen`, `Fam.scaled_basics_gen` |
| L-25 | `R328HauptDaten.lean` | `R328.haupt_support` | (5.4), (5.12) | mittel | L-01, L-13, L-16, L-17, L-18, L-19, L-20, L-24 |
| L-26 | `R328HauptBuendel.lean` | `R328.haupt_pencil` | (5.13), (5.15) | mittel | L-02, L-13, L-24, L-25 |
| L-27 | `R328Haupt.lean` | `R328.haupt` | (5.18), (5H) | mittel | L-21, L-22, L-23, L-24, L-26 |
| L-32 | `Upper3x2x8.lean` | `Upper3x2x8.rank_three_two_eight_le_40` | (7b) | groß, aber mechanisch: Tabellen aus `verfahren/3x2x8-r40-hk71.json`, `decide +kernel` (2304 Indextupel) | Muster `Upper3x2x7.lean` |

Zusammen 20 Aussagen in 9 Dateien. Vorschlag nach Abschnitt 15.1 des Bauplans: in einer Runde die sechs Aufträge `R328Frame` (L-09, L-10), `R328Fasern` (L-11, L-12, L-13, L-15), `R328Raeume` (L-14, L-16, L-17, L-18), `R328Einschr` (L-19, L-20, L-22, L-23), `R328Buendel` (L-21), `Upper3x2x8` (L-32); in der folgenden `R328HauptDaten` (L-24, L-25), `R328HauptBuendel` (L-26), `R328Haupt` (L-27). Diese drei hängen nur an Aussagen des Gerüsts, nicht an deren Beweisen, und könnten auch in derselben Runde laufen, wenn Plätze frei sind.

Zusammensetzungen ohne eigenes `sorry` (7): L-28, L-29, L-30, L-31, L-33, L-34, L-35. Neu bewiesen ohne `sorry` (1): L-36.

## 9. Lücken

- **(5R.2)**: gemeldet von GPT 6.2 Astra in der Wegprüfung; vom Orchestrator in der strengeren Lesart als Lücke behandelt. Berichtigt im Wortlaut (Nachtrag im Bauplan) und in Lean (L-36, bewiesen). Abschnitt 4.
- **Keine weitere gefunden.** Beim Aufstellen der Aussagen habe ich für jede die Voraussetzungen gegen die Schritte (5.0) bis (5.18) gelesen: L-12 und L-13 brauchen die Gleichheit in (K2) als Voraussetzung, L-15 und L-16 brauchen sie nicht; L-17 und L-18 tragen ihre Zahlenvoraussetzungen ausdrücklich; L-19 und L-20 sind für leere Fasern trivial (χ = 0); in L-21 deckt (A1) den Fall E = 0 ab. Das ersetzt keine Prüfung nach Abschnitt 5.

## 10. Verbrauch

Keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke: lokaler Bau (Mathlib aus dem Cache, ganzer Bau unter 30 Minuten). Dauer aus Git: Vergabe 17:35 UTC, Commits auf dem Zweig `claude/project-thread-zu1e4w`.
