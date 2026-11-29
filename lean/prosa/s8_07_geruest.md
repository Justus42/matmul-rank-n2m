# Bericht S8-07: Gerüst für die Familie ⟨3,2,5k+2⟩ in Lean

> **Hinweis vorab.** Diese Datei setzt keinen Status und enthält kein Prüfurteil. Den Status setzt nur der Orchestrator. Nach `CLAUDE.md` Regel 6 schreibe ich „bewiesen“ nur bei Status geprüft; die Zusammensetzungen heißen hier deshalb „zusammengesetzt, ohne eigenes `sorry`“. In diesem Auftrag ist kein Beweis einer der 17 offenen Aussagen gefüllt.

- Auftrag: S8-07, Stufe 8, Runde 3. Rolle: Formalisierer (Gerüst).
- Grundlage: `PROTOKOLL.md` Version 0.10 (Abschnitt 3, Stufe 8, „Nach dem Tor“; Stufe 6, „Aussagen ändern“, „Lücken“, „Fortschritt“), Bauplan `lean/prosa/s8_familie_bauplan.md` (ganz), Muster `lean/prosa/s6_04_geruest.md` und die `K327*`-Dateien. Stand `stufe8` bei `be51e26`.
- Gelesen außerdem: `CLAUDE.md`, `STATUS.md`, `LOG.md` (auf `main` bis zur Vergabe von Runde 3), `lean/YangBounds/S8KppDimBound.lean`, `lean/YangBounds/S8KppAnwendung.lean`, `lean/MatMulRank/ChallengeFamily.lean`, `lean/MatMulRank/Solution327.lean`, `lean/Axioms.lean`, `.github/scripts/lean_report.py`, die Satzköpfe und benutzten Beweise in `K327Defs`, `K327Basics`, `K327Spaces`, `K327Brent`, `K327Decomp`, `K327SatzG`, `K327Operators`, `K327Local`, `K327VectorW`, `K327Frame`, `K327Endsatz`.
- Zweig `claude/project-thread-q10hq4`, Pull Request an `stufe8`. Beginn und Ende stehen in den Git-Zeitstempeln des Zweigs.
- Keine Subagenten, kein Fremdmodell. Eingeblendet waren der Index des Projektgedächtnisses und ungefragt die Einzeleinträge `lean-yang-bounds`, `lean-build-cloud` und `git-regeln`; benutzt habe ich daraus nur die Hinweise zum lokalen Bau (Lean über GitHub-Releases, Mathlib aus den Quellen). Nichts ins Projektgedächtnis geschrieben.

---

## 0. Ergebnis in Zahlen

- Neue Dateien: 14 unter `lean/YangBounds/` (`FamDefs.lean` und die 13 Dateien aus Bauplan 3.4, ohne die Dateien des Tors) und 2 unter `lean/MatMulRank/` (`SolutionFamily.lean`, `FamilyCheck.lean`). Geändert: `lean/YangBounds.lean` (14 Importzeilen angehängt), `lean/Axioms.lean` (3 Importe, 23 Zeilen `#print axioms` angehängt), `.github/scripts/lean_report.py` (Liste `SKELETON_FAMILY`, Zusammenfassung `SKELETON <3,2,5k+2>`, zwei Module in `SOLUTION_MODULES`).
- Aussagen F-01 bis F-25: **17 mit `sorry`** (F-03 bis F-07, F-09 bis F-19, F-21), **2 aus dem Tor ohne `sorry`** (F-01, F-02, unverändert), **6 zusammengesetzt ohne eigenes `sorry`** (F-08, F-20, F-22, F-23, F-24, F-25).
- Der Endsatz (F-23 `YangBounds.Fam.lower_bound_family` und F-24 `MatMulRank.lower_bound_family` mit dem Wortlaut von `MatMulRank/ChallengeFamily.lean`) und die Gegenprobe k = 1 (F-25) haben kein eigenes `sorry`. Sie folgen im Gerüst aus F-01 bis F-21 und vorhandenen Sätzen.
- `FamDefs.lean` enthält kein `sorry`.
- Axiom-Bericht (Lauf 46282659546, Job 141408130357, im Pull Request auf `d53fa9e`): **3 der 25 Aussagen ohne `sorryAx`** (F-01, F-02, F-08), **22 mit `sorryAx`** (die 17 offenen und die 5 Zusammensetzungen F-20, F-22 bis F-25, die über sie laufen), 0 mit anderen Axiomen oder fehlend. Maßgeblich ist der Lauf auf `stufe8` nach dem Merge (Abschnitt 6).
- Abweichungen vom Bauplan: nur in der Form, keine macht eine Aussage leichter (Abschnitt 3).
- Lücken im Sinn des Protokolls: **keine** (Abschnitt 5).

## 1. Die Aussagen F-01 bis F-25

| Nr. | Glied | Datei | voller Lean-Name | `sorry` |
|---|---|---|---|---|
| F-01 | 3 (3a) | `lean/YangBounds/S8KppDimBound.lean` | `YangBounds.S8.kpp_dim_bound` | nein (Tor, unverändert) |
| F-02 | 3 (3b) | `lean/YangBounds/S8KppAnwendung.lean` | `YangBounds.S8.kpp_dim_bound_alg` | nein (Tor, unverändert) |
| F-03 | 0-a | `lean/YangBounds/FamBasics.lean` | `YangBounds.Fam.scaled_basics_gen` | ja |
| F-04 | 0-b | `lean/YangBounds/FamBasics.lean` | `YangBounds.Fam.spaces_gen` | ja |
| F-05 | 0-c | `lean/YangBounds/FamBrent.lean` | `YangBounds.Fam.brent_groups_gen` | ja |
| F-06 | 0-d | `lean/YangBounds/FamBrent.lean` | `YangBounds.Fam.decomp_gen` | ja |
| F-07 | 0-e | `lean/YangBounds/FamDelta.lean` | `YangBounds.Fam.delta_props` | ja |
| F-08 | 1 (1a) | `lean/YangBounds/FamFrame.lean` | `YangBounds.Fam.frame_gen` | nein (zusammengesetzt) |
| F-09 | 2 | `lean/YangBounds/FamRestfall.lean` | `YangBounds.Fam.restfall_fam` | ja |
| F-10 | 2 (Folgerungen) | `lean/YangBounds/FamRestfall.lean` | `YangBounds.Fam.spaces_fam` | ja |
| F-11 | 4 | `lean/YangBounds/FamV0.lean` | `YangBounds.Fam.V0_fam` | ja |
| F-12 | 5 | `lean/YangBounds/FamV0.lean` | `YangBounds.Fam.KS'_fam` | ja |
| F-13 | 6 (6a) | `lean/YangBounds/FamGM.lean` | `YangBounds.Fam.theta_le_fam` | ja |
| F-14 | 3 (3c) | `lean/YangBounds/FamGM.lean` | `YangBounds.Fam.kpp_fam` | ja |
| F-15 | 6 | `lean/YangBounds/FamGM.lean` | `YangBounds.Fam.satzG_GM_fam` | ja |
| F-16 | 7 | `lean/YangBounds/FamSatzG.lean` | `YangBounds.Fam.satzG_G0_G3_fam` | ja |
| F-17 | 8 | `lean/YangBounds/FamG4.lean` | `YangBounds.Fam.G4'_fam` | ja |
| F-18 | 9 | `lean/YangBounds/FamOperators.lean` | `YangBounds.Fam.operators_fam` | ja |
| F-19 | 10 | `lean/YangBounds/FamLocal.lean` | `YangBounds.Fam.local_fam` | ja |
| F-20 | 11 | `lean/YangBounds/FamKern.lean` | `YangBounds.Fam.kern_fam` | nein (zusammengesetzt) |
| F-21 | 1 (1b) | `lean/YangBounds/FamFrame.lean` | `YangBounds.Fam.no_zero_forms_fam` | ja |
| F-22 | Endsatz (E-a) | `lean/YangBounds/FamEndsatz.lean` | `YangBounds.Fam.no_algorithm_family` | nein (zusammengesetzt) |
| F-23 | Endsatz (E-b) | `lean/YangBounds/FamEndsatz.lean` | `YangBounds.Fam.lower_bound_family` | nein (zusammengesetzt) |
| F-24 | Endsatz (Aussagen-Datei) | `lean/MatMulRank/SolutionFamily.lean` | `MatMulRank.lower_bound_family` | nein (zusammengesetzt) |
| F-25 | Endsatz (E-c), Gegenprobe k = 1 | `lean/MatMulRank/FamilyCheck.lean` | `MatMulRank.lower_bound_family_check_k_one` | nein (zusammengesetzt) |

„nein (zusammengesetzt)“ heißt: kein eigenes `sorry`. Solange eine benutzte Aussage `sorry` hat, zeigt der Axiom-Bericht für die Zusammensetzung `sorryAx`.

**Kontext der neuen Dateien.** `namespace YangBounds.Fam`, `open S4BedingterAusschluss K327 Module` und `open S8 (f0N)` (in `FamFrame` zusätzlich `Matrix` für `*ᵥ`, dort ohne `S8`), `variable {K : Type u} [Field K]`. Kein `[Infinite K]` im Kern; `[Infinite K]` steht nur in F-08, F-21, F-22. Die Familienaussagen haben die Köpfe `(k : ℕ) (hk : 1 ≤ k) (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10))`, dann `(hs : Scaled alg) (h2 : YangN3Teil3.SN2 alg)` und wo nötig `(hf : FiberProp alg)` (F-09 statt `hs` mit `(h1 : YangN3Teil3.SN1 alg)`, wie im Bauplan).

Jede Datei hat den Kopf `module`, nur `public import` und `@[expose] public section` wie die `K327*`-Dateien. Kein eigenes Axiom, kein `native_decide`.

**Importe.** Jede Datei importiert `FamDefs` (direkt oder über eine andere) und die Dateien der Aussagen aus der Spalte „hängt ab von“ bzw. „folgt aus“ des Bauplans, dazu die `K327*`-Datei, aus der der spätere Beweis abschreibt (für die dort allgemein formulierten Hilfssätze). Der Graph ist kreisfrei:

| Datei | importiert |
|---|---|
| `FamDefs` | `K327Defs`, `S8KppAnwendung` |
| `FamBasics` | `FamDefs`, `K327Basics`, `K327Spaces` |
| `FamBrent` | `FamBasics`, `K327Brent`, `K327Decomp` |
| `FamDelta` | `FamDefs` |
| `FamRestfall` | `FamBasics`, `FamBrent`, `K327Restfall` |
| `FamV0` | `FamDelta`, `FamRestfall`, `K327VectorW` |
| `FamGM` | `FamV0`, `FamBrent`, `FamDelta`, `FamRestfall` (über `FamDefs` auch `S8KppAnwendung` mit F-02) |
| `FamSatzG` | `FamGM`, `FamBasics`, `FamBrent`, `FamRestfall`, `K327Fibers`, `K327SatzG` |
| `FamG4` | `FamSatzG`, `FamV0`, `FamDelta` |
| `FamOperators` | `FamSatzG`, `FamGM`, `FamBrent`, `FamRestfall`, `K327Operators` |
| `FamLocal` | `FamOperators`, `FamSatzG`, `FamV0`, `FamBrent`, `K327Local` |
| `FamKern` | `FamSatzG`, `FamG4`, `FamLocal` |
| `FamFrame` | `FamDefs`, `YangN3`, `K327Frame` |
| `FamEndsatz` | `FamKern`, `FamFrame`, `YangN3Teil1`, `YangN3` |
| `MatMulRank/SolutionFamily` | `MatMulRank.Definitions`, `MatMulRank.Solution`, `YangBounds.FamEndsatz` (nicht `MatMulRank.ChallengeFamily`, gleicher Satzname) |
| `MatMulRank/FamilyCheck` | `MatMulRank.SolutionFamily` |

**Unverändert** (nachgesehen mit `git diff --stat be51e26`): alle `K327*.lean`, `S8KppDimBound.lean`, `S8KppAnwendung.lean`, `Challenge.lean`, `Challenge327.lean`, `ChallengeFamily.lean`, `Definitions.lean`, `Solution.lean`, `Solution327.lean`, `comparator.json`, `comparator327.json`, `lean/palomar327/`, `formalization.yaml`, `lakefile.toml`, `lake-manifest.json`, `lean-toolchain`, alle Workflows. Keine `comparator*.json` für die Familie, keine Registerdaten.

## 2. Endgültige Wortlaute

Die Wortlaute stehen so in den Dateien (ohne Docstring, bis vor `:=`). Die Docstrings geben jede Aussage zusätzlich in Worten wieder.

### 2.1 Definitionen (`lean/YangBounds/FamDefs.lean`, ohne `sorry`)

```lean
def V0 : Submodule K (Fin r → K) :=
  f0N alg ⊓ (f0N alg).comap (LinearMap.mulLeft K (aVec alg 1)) ⊓
    (f0N alg).comap (LinearMap.mulLeft K (aVec alg 2))

def subP1 (X : Submodule K (Fin r → K)) : Submodule K (Fin r → K) :=
  X ⊔ X.map (LinearMap.mulLeft K (aVec alg 1)) ⊔ X.map (LinearMap.mulLeft K (aVec alg 2))

def omega12 : Fin r → K := aVec alg 1 * bVec alg 2 - aVec alg 2 * bVec alg 1

def delta : (Fin 3 → Fin r → K) →ₗ[K] (Fin 3 → Fin r → K) :=
  LinearMap.pi ![(LinearMap.mulLeft K (aVec alg 1)).comp (pr 0) +
      (LinearMap.mulLeft K (aVec alg 2)).comp (pr 1),
    -(pr 0) + (LinearMap.mulLeft K (aVec alg 2)).comp (pr 2),
    -(pr 1) - (LinearMap.mulLeft K (aVec alg 1)).comp (pr 2)]

theorem delta_apply (h : Fin 3 → Fin r → K) :
    delta alg h = ![aVec alg 1 * h 0 + aVec alg 2 * h 1, -h 0 + aVec alg 2 * h 2,
      -h 1 - aVec alg 1 * h 2]

def cube (M : Submodule K (Fin r → K)) : Submodule K (Fin 3 → Fin r → K) :=
  ⨅ i : Fin 3, M.comap (pr i)

theorem mem_cube {M : Submodule K (Fin r → K)} {h : Fin 3 → Fin r → K} :
    h ∈ cube M ↔ ∀ i, h i ∈ M
```

(Abschnitt `variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)`; `cube` und `mem_cube` nur mit `{r : ℕ}`.) `f0N` ist `YangBounds.S8.f0N` aus `S8KppAnwendung.lean`, unverändert (Abschnitt 3, Abweichung A1):

```lean
def f0N : Submodule K (Fin r → K) :=
  Jspace alg ⊓ (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 1)) ⊓
    (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 2))
```

### 2.2 Aussagen

F-01 und F-02 stehen unverändert in `S8KppDimBound.lean` und `S8KppAnwendung.lean`. F-02:

```lean
theorem kpp_dim_bound_alg (hs : Scaled alg) :
    finrank K (Kpp alg) + 3 * m ≤ 3 * finrank K (Kprime alg) + finrank K (f0N alg)
```

(im Abschnitt `variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)`).

**F-03** (`sorry`), `lean/YangBounds/FamBasics.lean`

```lean
theorem scaled_basics_gen {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    YangN3Teil3.SN1 alg ∧
      (∀ (i : Fin 3) (x : Matrix (Fin 2) (Fin m) K),
        YangN3Teil3.f alg i x = aVec alg i * YangN3Teil3.bvec alg x) ∧
      (∀ y : Fin m → K, YangN3Teil3.φ alg 0 y = jv alg y) ∧
      (∀ t, (coeffMat (alg.alpha t)).rank = 1 ∨ (coeffMat (alg.alpha t)).rank = 2) ∧
      (∀ t, (coeffMat (alg.alpha t)).rank = 1 ↔ cVec alg 1 t = 0 ∧ cVec alg 2 t = 0)
```

**F-04** (`sorry`), `lean/YangBounds/FamBasics.lean`

```lean
theorem spaces_gen {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    YangN3Teil3.J alg = Jspace alg ∧
      LinearIndependent K (qVec alg) ∧
      finrank K (Jspace alg) = m ∧
      (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) = f0N alg ∧
      (YangN3Teil3.Ssub alg).map (YangN3Teil3.φ alg 0) = V0 alg ∧
      (∀ p : Submodule K (Fin m → K),
        finrank K (p.map (YangN3Teil3.φ alg 0)) = finrank K p) ∧
      (finrank K (LinearMap.range (YangN3Teil3.L alg)) = finrank K (YangN3Teil3.Kbar alg) →
        Kprime alg = subP1 alg (Jspace alg))
```

**F-05** (`sorry`), `lean/YangBounds/FamBrent.lean`

```lean
theorem brent_groups_gen {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    (∀ (i : Fin 3) (k : Fin m), aVec alg i * qVec alg k ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (k : Fin m), bVec alg i * pVec alg k ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (k : Fin m),
        aVec alg i * pVec alg k - bVec alg i * qVec alg k ∈ Kprime alg) ∧
      LinearIndependent K
        (fun ik : Fin 3 × Fin m => (Kprime alg).mkQ (bVec alg ik.1 * qVec alg ik.2)) ∧
      Kprime alg ⊔
          Submodule.span K (Set.range fun ik : Fin 3 × Fin m => bVec alg ik.1 * qVec alg ik.2) =
        ⊤ ∧
      Jspace alg ≤ Kprime alg ∧
      (∀ y : Fin m → K, kappa alg y ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (y : Fin m → K), bVec alg i * piv alg y ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (y : Fin m → K),
        aVec alg i * piv alg y - bVec alg i * jv alg y ∈ Kprime alg) ∧
      (∀ i : Fin 3, i ≠ 0 → ∀ y : Fin m → K,
        cVec alg i * jv alg y - aVec alg i * kappa alg y ∈ Kprime alg)
```

**F-06** (`sorry`), `lean/YangBounds/FamBrent.lean`

```lean
theorem decomp_gen {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊤ ∧
      r ≤ finrank K (Kpp alg) + finrank K (Kprime alg) ∧
      (∀ j ∈ J30 alg, Theta alg j = cVec alg 1 * j 1 + cVec alg 2 * j 2) ∧
      Set.InjOn (Theta alg) (J30 alg) ∧
      Disjoint ((J30 alg).map (Theta alg)) (Kprime alg) ∧
      (Kprime alg = subP1 alg (Jspace alg) →
        finrank K (J30 alg) + finrank K (Kprime alg) = 3 * m) ∧
      ∀ (i k : Fin 3), ∀ j ∈ Jspace alg,
        (aVec alg i * bVec alg k - aVec alg k * bVec alg i) * j ∈ Kpp alg
```

**F-07** (`sorry`), `lean/YangBounds/FamDelta.lean`

```lean
theorem delta_props {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (h : Fin 3 → Fin r → K) :
    syzMap alg (delta alg h) = 0 ∧
      Theta alg (delta alg h) = -(cVec alg 1 * h 0 + cVec alg 2 * h 1 + omega12 alg * h 2) ∧
      (delta alg h = 0 ↔ h 0 = aVec alg 2 * h 2 ∧ h 1 = -(aVec alg 1 * h 2)) ∧
      (h ∈ cube (f0N alg) → delta alg h ∈ cube (Jspace alg))
```

**F-08** (zusammengesetzt, ohne eigenes `sorry`), `lean/YangBounds/FamFrame.lean`

```lean
theorem frame_gen [Infinite K] {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h0 : ∀ t, alg.alpha t ≠ 0) :
    ∃ alg' : BilinearAlgorithm K 3 2 m r,
      Scaled alg' ∧ YangN3Teil3.SN2 alg' ∧ FiberProp alg'
```

**F-09** (`sorry`), `lean/YangBounds/FamRestfall.lean`

```lean
theorem restfall_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (h1 : YangN3Teil3.SN1 alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (YangN3Teil3.Kbar alg) = 4 * k + 2 ∧
      finrank K (LinearMap.range (YangN3Teil3.L alg)) = 4 * k + 2 ∧
      finrank K (LinearMap.range (YangN3Teil3.H alg)) = 2 * k + 2 ∧
      finrank K (YangN3Teil3.N alg) = 3 * k ∧
      finrank K (YangN3Teil3.Ssub alg) + 2 = 3 * k
```

**F-10** (`sorry`), `lean/YangBounds/FamRestfall.lean`

```lean
theorem spaces_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (Kprime alg) = 9 * k + 4 ∧
      Kprime alg = subP1 alg (Jspace alg) ∧
      finrank K (f0N alg) = 3 * k ∧
      finrank K (V0 alg) + 2 = 3 * k ∧
      finrank K (J30 alg) = 6 * k + 2 ∧
      finrank K ((J30 alg).map (Theta alg)) = 6 * k + 2
```

**F-11** (`sorry`), `lean/YangBounds/FamV0.lean`

```lean
theorem V0_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    f0N alg = subP1 alg (V0 alg) ∧ ∀ v ∈ V0 alg, wP alg v 2 ≤ Jspace alg
```

**F-12** (`sorry`), `lean/YangBounds/FamV0.lean`

```lean
theorem KS'_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    J30 alg = (cube (f0N alg)).map (delta alg)
```

**F-13** (`sorry`), `lean/YangBounds/FamGM.lean`

```lean
theorem theta_le_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    (J30 alg).map (Theta alg) ≤ Kpp alg
```

**F-14** (`sorry`), `lean/YangBounds/FamGM.lean`

```lean
theorem kpp_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (Kpp alg) = 15 * k + 6
```

**F-15** (`sorry`), `lean/YangBounds/FamGM.lean`

```lean
theorem satzG_GM_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (Kpp alg) = 15 * k + 6 ∧
      IsAModule alg (Kpp alg) ∧
      Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg) ∧
      Disjoint (Kprime alg) ((J30 alg).map (Theta alg)) ∧
      Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊤
```

**F-16** (`sorry`), `lean/YangBounds/FamSatzG.lean`

```lean
theorem satzG_G0_G3_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) :
    (∀ t t', aPoint alg t = aPoint alg t' → (t ∈ Yset alg ↔ t' ∈ Yset alg)) ∧
      (∀ t ∈ Om alg, ∀ t' ∈ Om alg, aPoint alg t = aPoint alg t' →
        alg.alpha t = alg.alpha t') ∧
      (∀ t ∈ Yset alg, cVec alg 1 t = 0 ∧ cVec alg 2 t = 0) ∧
      (∀ z ∈ Om alg, cVec alg 1 z ≠ 0 ∨ cVec alg 2 z ≠ 0) ∧
      (Yset alg).card = 18 * k + 8 ∧ (Om alg).card = 6 * k + 2 ∧
      (∀ ξ : Fin 2 → K, fiber alg ξ ⊆ Yset alg →
        (fiber alg ξ).card =
          2 * finrank K ((Kpp alg).map (LinearMap.mulLeft K (chi alg ξ)))) ∧
      Disjoint (Kprime alg) (KOn (Om alg)) ∧
      Kpp alg = Kprime alg ⊔ KOn (Om alg) ∧
      (J30 alg).map (Theta alg) = KOn (Om alg)
```

**F-17** (`sorry`), `lean/YangBounds/FamG4.lean`

```lean
theorem G4'_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) :
    ∀ z ∈ Om alg, ∃ v ∈ V0 alg, v z ≠ 0
```

**F-18** (`sorry`), `lean/YangBounds/FamOperators.lean`

```lean
theorem operators_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) :
    finrank K ((Kpp alg).map (onSet (Yset alg))) = 9 * k + 4 ∧
      IsAModule alg ((Kpp alg).map (onSet (Yset alg))) ∧
      ∃ τ ν : (Fin (24 * k + 10) → K) →ₗ[K] (Fin (24 * k + 10) → K),
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)),
          τ m ∈ (Kpp alg).map (onSet (Yset alg)) ∧ ν m ∈ (Kpp alg).map (onSet (Yset alg))) ∧
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)), ∀ i : Fin 3, i ≠ 0 →
          τ (aVec alg i * m) = aVec alg i * τ m ∧ ν (aVec alg i * m) = aVec alg i * ν m) ∧
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)),
          bVec alg 0 * bVec alg 0 * m = bVec alg 0 * τ m - ν m) ∧
        ∀ y : Fin (5 * k + 2) → K,
          onSet (Yset alg) (kappa alg y) = -τ (onSet (Yset alg) (jv alg y)) ∧
          onSet (Yset alg) (bVec alg 0 * piv alg y) = -ν (onSet (Yset alg) (jv alg y))
```

**F-19** (`sorry`), `lean/YangBounds/FamLocal.lean`

```lean
theorem local_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) :
    ∀ v ∈ V0 alg, ∀ z ∈ Om alg, v z = 0
```

**F-20** (zusammengesetzt, ohne eigenes `sorry`), `lean/YangBounds/FamKern.lean`

```lean
theorem kern_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) : False
```

**F-21** (`sorry`), `lean/YangBounds/FamFrame.lean`

```lean
theorem no_zero_forms_fam [Infinite K] (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) :
    ∀ t, alg.alpha t ≠ 0
```

**F-22** (zusammengesetzt, ohne eigenes `sorry`), `lean/YangBounds/FamEndsatz.lean`

```lean
theorem no_algorithm_family [Infinite K] (k : ℕ) (hk : 1 ≤ k) :
    IsEmpty (BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10))
```

**F-23** (zusammengesetzt, ohne eigenes `sorry`), `lean/YangBounds/FamEndsatz.lean`

```lean
theorem lower_bound_family (K : Type u) [Field K] (k : ℕ) (hk : 1 ≤ k) :
    24 * k + 11 ≤ tensorRank K 3 2 (5 * k + 2)
```

**F-24** (zusammengesetzt, ohne eigenes `sorry`), `lean/MatMulRank/SolutionFamily.lean`

```lean
theorem lower_bound_family (K : Type u) [Field K] (k : ℕ) (hk : 1 ≤ k) :
    24 * k + 11 ≤ tensorRank K 3 2 (5 * k + 2)
```

**F-25** (zusammengesetzt, ohne eigenes `sorry`), `lean/MatMulRank/FamilyCheck.lean`

```lean
theorem lower_bound_family_check_k_one (K : Type u) [Field K] :
    35 ≤ tensorRank K 3 2 7
```


## 3. Abweichungen vom Bauplan

Alle Abweichungen betreffen die Form. Keine ändert den Inhalt einer Aussage, keine macht eine Aussage leichter.

- **A1 (`f0N`).** Der Bauplan (3.2) legt `f0N` in `FamDefs.lean`. Die Definition liegt schon ohne `sorry` als `YangBounds.S8.f0N` in `S8KppAnwendung.lean`, und die bewiesene Aussage F-02 (`kpp_dim_bound_alg`) ist mit ihr formuliert. Ich definiere sie nicht neu: `FamDefs.lean` importiert `S8KppAnwendung`, und jede Gerüstdatei öffnet mit `open S8 (f0N)` genau diesen einen Namen. Damit steht in den Aussagen wörtlich `f0N alg` wie im Bauplan, es ist derselbe Lean-Ausdruck wie in F-02, und keine bewiesene Aussage ändert ihren Wortlaut. Ein vollständiges `open S8` unterbleibt, weil `S8.kappa` (aus `S8KppDimBound.lean`) mit `K327.kappa` zusammenstößt, das F-05 und F-18 benutzen.
- **A2 (F-01, F-02).** Unverändert übernommen, Namensraum `YangBounds.S8` (nicht `YangBounds.Fam`), Dateien des Tors.
- **A3 (Schreibweise).** `range` → `LinearMap.range`, `mulLeft (aVec alg i)` → `LinearMap.mulLeft K (aVec alg i)`, `SN1`/`SN2` → `YangN3Teil3.SN1`/`YangN3Teil3.SN2`, `N`/`Ssub`/`L`/`H`/`Kbar`/`φ`/`J` → mit Präfix `YangN3Teil3.`; im letzten Glied von F-04 und F-06 ist `∀ p` als `∀ p : Submodule K (Fin m → K)` und `∀ i k` als `∀ (i k : Fin 3)` getypt.
- **A4 (F-03, F-05).** Der Bauplan sagt „wie `K327.scaled_basics` bzw. `K327.brent_groups` mit `Fin m`“. Der Wortlaut ist der dortige mit `{m r : ℕ}`, `BilinearAlgorithm K 3 2 m r`, `Fin 7` → `Fin m`.
- **A5 (F-16, F-18).** Der Bauplan sagt „wie `K327.satzG_G0_G3` bzw. `K327.operators` ohne `IsW`, mit …“. Der Wortlaut ist der dortige mit dem Kopf der Familie, ohne `{w} (hw : IsW alg w)`, mit `(Yset alg).card = 18 * k + 8`, `(Om alg).card = 6 * k + 2` (F-16), `= 9 * k + 4`, `Fin (24 * k + 10) → K` und `y : Fin (5 * k + 2) → K` (F-18).
- **A6 (F-20).** Bauplan: `(k) (hk) (alg) : Scaled alg → SN2 alg → FiberProp alg → False`. Lean: `(k) (hk) (alg) (hs : Scaled alg) (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) : False`. Das ist derselbe Typ (benannte statt anonyme Voraussetzungen).
- **A7 (F-24, F-25).** Namen: F-24 heißt wie der Satz der Aussagen-Datei `MatMulRank.lower_bound_family`, F-25 `MatMulRank.lower_bound_family_check_k_one` (Bauplan Abschnitt 4). F-25 ist wie im Bauplan mit `norm_num at h` geschlossen.
- **A8 (Zusätze ohne `sorry`).** `FamDefs.lean` enthält zusätzlich die Lemmas `delta_apply` und `mem_cube` (nicht im Bauplan, Beweis vollständig), damit spätere Aufträge `delta` und `cube` ohne Auspacken der Definitionen benutzen können.
- **A9 (Axiom-Bericht).** F-01 und F-02 standen schon als Zeilen im Bericht (S8-01, S8-05) und werden nicht doppelt angelegt. Die neue Liste `SKELETON_FAMILY` in `lean_report.py` nennt alle 25 Aussagen; die Zusammenfassung `SKELETON <3,2,5k+2> (F-01 to F-25)` zählt über alle 25, mit einer Zeile `FAMILY|F-xx|Status|Name` je Aussage. `lean/Axioms.lean` hat je eine Zeile für F-03 bis F-25 (F-01, F-02 standen schon dort).

## 4. Vorschlag für die Beweisaufträge

Jede der 17 offenen Aussagen liegt in genau einer Datei; jede dieser Dateien gehört genau einem späteren Auftrag. Ein Beweisauftrag darf alle Aussagen des Gerüsts benutzen, auch solange sie `sorry` zeigen (die Importe oben machen sie sichtbar). Deshalb hängen die Aufträge nicht voneinander ab und können in beliebiger Aufteilung gleichzeitig laufen. Gemeinsame Dateien (`FamDefs.lean`, `lean/Axioms.lean`, `.github/scripts/lean_report.py`, `lean/YangBounds.lean`) muss kein Beweisauftrag ändern; Hilfssätze legt jeder Auftrag in seiner eigenen Datei an (mit eindeutigem Präfix, etwa `basics_`, `brent_`, `gm_`), nicht in `FamDefs.lean`.

| Auftrag | Datei (einzige Lean-Datei des Auftrags) | Aussagen | Vorlage zum Abschreiben | Größe (Bauplan 5) |
|---|---|---|---|---|
| P-1 | `lean/YangBounds/FamGM.lean` | F-13, F-14, F-15 | Bauplan Glied 6, 3 (3c); `S8.kpp_dim_bound_alg` | mittel |
| P-2 | `lean/YangBounds/FamSatzG.lean` | F-16 | `K327.satzG_G0_G3` (`K327SatzG.lean`) | groß |
| P-3 | `lean/YangBounds/FamG4.lean` | F-17 | Bauplan Glied 8 | klein |
| P-4 | `lean/YangBounds/FamOperators.lean` | F-18 | `K327.operators` (`K327Operators.lean`) | groß |
| P-5 | `lean/YangBounds/FamLocal.lean` | F-19 | `K327.local_contradiction` (`K327Local.lean`) | groß |
| P-6 | `lean/YangBounds/FamDelta.lean` | F-07 | Bauplan Glied 0-e (Rechnung) | klein |
| P-7 | `lean/YangBounds/FamRestfall.lean` | F-09, F-10 | `K327.restfall` (`K327Restfall.lean`) | klein |
| P-8 | `lean/YangBounds/FamV0.lean` | F-11, F-12 | Bauplan Glied 4, 5; `vector_w` (`K327VectorW.lean`) | mittel |
| P-9 | `lean/YangBounds/FamBasics.lean` | F-03, F-04 | `K327.scaled_basics`, `K327Spaces.lean` | mittel |
| P-10 | `lean/YangBounds/FamBrent.lean` | F-05, F-06 | `K327.brent_groups`, `K327Decomp.lean` | groß |
| P-11 | `lean/YangBounds/FamFrame.lean` | F-21 | `K327.no_zero_forms` (`K327Frame.lean`) | klein |

Nach der Reihenfolge des Protokolls (zuerst die Strecke nach K″, dann Restfall und V_0, zuletzt der Rahmen) und mit höchstens 6 Aufträgen je Runde:

- **Runde 4:** P-1 bis P-5 (Strecke nach K″, 7 Aussagen), als sechster Platz P-6 (`FamDelta`, wird von F-13, F-15, F-17 benutzt), wenn der Orchestrator die Reihenfolge als Vorrang liest; sonst Runde 5.
- **Runde 5:** P-7 bis P-10 (Restfall, V_0 und Glied 0), dazu P-6, falls nicht in Runde 4; P-11, wenn „zuletzt der Rahmen“ als Vorrang gelesen wird.
- **Runde 6:** P-11 (Rahmen), falls nicht vorher.

Keine zwei Aufträge teilen eine Datei. Ändert ein Beweis den Wortlaut seiner Aussage (Abschnitt „Aussagen ändern“), betrifft das die Dateien, die sie benutzen; dann muss der Auftrag die Zusammensetzungen (F-20, F-22, F-23) prüfen und gegebenenfalls in `FamKern.lean`/`FamEndsatz.lean` nachziehen. Das sollte im Auftrag ausdrücklich erlaubt oder untersagt werden, damit zwei Aufträge einer Runde nicht dieselbe dieser Dateien ändern.

## 5. Lücken

**Keine.** Beim Hinschreiben habe ich jede Aussage gegen den Beweisgang des Bauplans gelesen, besonders die Stellen, an denen das Gerüst nur `(hs)` voraussetzt, wo der 7/34-Satz `(h2)` hatte:

- F-04, letztes Glied (`rk L = dim Q → K′ = J + a_1J + a_2J`) braucht nur (SC): `spaces_range_L` benutzt `restfall` nur für die Dimensionsgleichheit, die Inklusion `range L ≤ Q` gilt immer, und `spaces_Kprime_eq` braucht danach nur die Brent-Gruppe (A) und (SC).
- F-04, `φ_0(Ŝ) = V_0`: Ŝ = N ∩ φ_1^{-1}φ_0(N) ∩ φ_2^{-1}φ_0(N), unter (SC) ist φ_i = a_i·φ_0, φ_0 ist injektiv, und φ_0(N) = f_0(N); das Bild ist {g ∈ f_0(N) : a_ig ∈ f_0(N)} = V_0.
- F-06: Injektivität von Θ auf J³_0 und Θ(J³_0) ∩ K′ = 0 kommen aus `decomp_W_Theta_eq_zero` (allgemein, ohne Voraussetzung); die Formel Θ = c_1j_1 + c_2j_2 auf J³_0 ist reine Rechnung mit c_i = b_i − a_ib_0.
- F-07: Θ(δ(h)) = −(c_1h_0 + c_2h_1 + ω_12h_2) gilt ohne (SC), weil `cVec` als b_i − a_i·b_0 erklärt ist (`S4BedingterAusschluss.lean`, Zeile 359).
- Endsatz: Er folgt im Gerüst aus F-01 bis F-21; der Bau ist grün, und die Zusammensetzungen F-20, F-22 bis F-25 haben kein eigenes `sorry` (Abschnitt 6).

## 6. Bau und Axiom-Bericht

Lauf im Pull Request: `lean-project.yml` 46282659546, Job 141408130357, Kopf `d53fa9e`, success. Aus dem Log:

- „shared definitions and imports identical“; „Build completed successfully (4385 jobs).“
- „SORRY: 17 declaration(s) with 'declaration uses sorry' in the build log“ und „SORRY: 17 'sorry' token(s) in the sources outside comments“, alle in `FamBasics` (2), `FamBrent` (2), `FamDelta` (1), `FamRestfall` (2), `FamV0` (2), `FamGM` (3), `FamSatzG` (1), `FamG4` (1), `FamOperators` (1), `FamLocal` (1), `FamFrame` (1), also genau die 17 vorgesehenen. „INTENDED: 3 declaration(s) and 3 token(s)“ (die drei Aussagen-Dateien).
- „TOTAL: SORRY=22, STANDARD=102“.
- „SKELETON <3,2,5k+2> (F-01 to F-25): 22 with sorryAx, 3 without sorryAx (STANDARD), 0 OTHER or MISSING, of 25“. Ohne `sorryAx`: F-01 `YangBounds.S8.kpp_dim_bound`, F-02 `YangBounds.S8.kpp_dim_bound_alg`, F-08 `YangBounds.Fam.frame_gen`, je „propext, Classical.choice, Quot.sound“. Alle übrigen zeigen „propext, sorryAx, Classical.choice, Quot.sound“.
- Unverändert: „SKELETON <3,2,7> (G-01 to G-32): 0 with sorryAx, 32 without sorryAx“, „FINAL <3,2,7>: 4 of 4 named theorems STANDARD“; `YangBounds.S8.kpp_finrank_eq_21` weiter ohne `sorryAx`.

Lokal habe ich nicht fertig gebaut: Mathlib lief aus den Quellen und war beim Lauf in Actions noch nicht fertig; der Bau wurde danach abgebrochen. Maßgeblich ist der Lauf in Actions. Den Lauf auf `stufe8` nach dem Merge nennt die Meldung an den Orchestrator.

## 7. Dateien und Verbrauch

- Diese Datei: `lean/prosa/s8_07_geruest.md`. Die Lean-Dateien und die übrigen geänderten Dateien stehen in Abschnitt 0.
- Subagenten: keine. Fremdmodell-Anfragen: keine.
- Dauer: aus den Git-Zeitstempeln des Zweigs `claude/project-thread-q10hq4`.
