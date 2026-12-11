Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Paket A des Lean-Bauplans für ⟨3,2,9⟩ (Wegdatei Nr. 1–4)

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-a.md`. Gelesen wurden nur `CLAUDE.md`, der Auftrag, die Dateien seiner Leseliste und die Lean-Dateien an den Stellen, die der Bauplan in den Zeilen 1–4 nennt. Dazu kamen die Definitionen, die diese Stellen benutzen (`K327Defs`, `R328Defs`, `SlopeDimensions`, `SlopeErrorSpace`, `SlopeQuadratic`, `SlopeBrentFixed`, `FamBasics`, `SlopeFrame`). Keine Subagenten, keine Fremdmodelle. Basis ist `main` bei Commit `bde0035`.

## Ergebnis in Kürze

Eine neue Datei `RigidFrameA.lean` mit 386 Zeilen und dem Modulnamen `YangBounds.RigidFrameA`, Namensraum `YangBounds.Rigid`. Alle vier Köpfe der Zeilen 1–4 schließen ohne `sorry`. Jeder neue Satz hat die Axiome `[propext, Classical.choice, Quot.sound]`. Die einzige Abhängigkeit außerhalb von `lean/YangBounds/` ist P11/`NineShortAnyChar.lean`. `SlopeHasse.lean` und `SlopeGrowthTwo.lean` liegen inzwischen im Hauptbaum. `SlopeHasse.lean` ist dort bytegleich mit P11 (geprüft mit `cmp`).

## Neue Definitionen und Sätze

Abkürzungen im Folgenden: `F = RatFunc k`, `alg : BilinearAlgorithm k 3 2 9 44`, `M : BilinearAlgorithm F 3 2 9 44`. `J` steht für `S4BedingterAusschluss.Jspace`, `H` für `S8.f0N`.

### Nr. 1: Bestand verdrahten

```lean
def ProfileA (M : BilinearAlgorithm F 3 2 m r) : Prop :=
  v M = 3 ∧ g M = 0 ∧ d M = 0 ∧ e M = 0 ∧ hStar M = 1 ∧ n M = 3 ∧ s M = 0

structure CaseA (alg : BilinearAlgorithm k 3 2 9 44)
    (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) : Prop where
  scaled_alg : Scaled alg
  fiber_alg : FiberProp alg
  scaled : Scaled M
  moves : Moves alg M
  fiber : FiberProp M
  profile : ProfileA M

theorem noCaseA_iff : NoCaseA k ↔ ∀ alg M, CaseA alg M → False
theorem exists_caseA (alg) (hs : Scaled alg) (hf : FiberProp alg) : ∃ M, CaseA alg M
theorem rank_3_2_9_of_noCaseA' (K) (h : ∀ (alg : … RatFunc K …) M, CaseA alg M → False) :
    45 ≤ YangBounds.tensorRank K 3 2 9
theorem nine_algorithm_length_bound_of_noCaseA' (K) (h : …) (alg : BilinearAlgorithm K 3 2 9 r) :
    45 ≤ r
```

Dazu die Zugriffe `CaseA.v_eq`, `g_eq`, `d_eq`, `e_eq`, `hStar_eq`, `n_eq` und `s_eq` (die sieben Profilgleichungen) sowie `CaseA.brentU_eq_zero` und `CaseA.brentQ_eq_zero` (aus `zero_d_brentU` und `zero_d_brentQ`).

**Abweichung:** Der Bauplan nennt `hA` eine Struktur, die „die Voraussetzungen im Rumpf von `NoCaseA k`“ bündelt. Sie heißt hier `CaseA alg M`. Ihre sechs Felder sind genau die sechs Voraussetzungen im Rumpf von `NoCaseA` in derselben Reihenfolge. `ProfileA` ist eine `def` und kürzt die sieben Profilgleichungen ab. `noCaseA_iff` zeigt, dass beide Formulierungen gleichwertig sind. Die s-Folge `zero_d_s_eq_zero` steckt schon in `ProfileA` (sie ist die siebte Gleichung) und wird nicht eigens geführt.

### Nr. 2: `frame_dims`

```lean
theorem frame_dims (hA : CaseA alg M) :
    subP1 M (J M) = Kprime M ∧
      (finrank F (subP1 M (J M)), finrank F (J M), finrank F (H M), finrank F (J30 M),
        finrank F (V0 M), finrank F (Kpp M)) = (17, 9, 3, 10, 0, 27)

theorem finrank_Kprime (hA : CaseA alg M) : finrank F (Kprime M) = 17
```

Weg: `S_eq_Kprime`, `decomp_finrank_Kprime` (dim K′ = 44 − 27), `basics_finrank_Jspace` und die Definitionen von g, d, e, n, s in `SlopeDimensions` und `SlopeErrorSpace`. Danach rechnet `omega` in ℤ. Der Bauplan verlangt keine Abweichung. `finrank_Kprime` ist ein Hilfssatz für Nr. 3.

### Nr. 3: `frame_split`

```lean
def thetaOm (M) (hs : Scaled M) : J30 M →ₗ[F] KOn (Om M)   -- Θ restricted to J³₀, codomain K^Ω

structure SplitData (M) : Prop where
  card_Y : (Yset M).card = 34
  card_Om : (Om M).card = 10
  usp_eq_bot : Usp M = ⊥
  kpp_eq : Kprime M ⊔ KOn (Om M) = Kpp M
  disjoint : Disjoint (Kprime M) (KOn (Om M))
  isCompl_in_Kpp :
    IsCompl ((Kprime M).comap (Kpp M).subtype) ((KOn (Om M)).comap (Kpp M).subtype)
  theta_bijective : ∃ hs : Scaled M, Function.Bijective (thetaOm M hs)
  kpp_sup_b0 : Kpp M ⊔ (Kprime M).map (LinearMap.mulLeft F (bVec M 0)) = ⊤

theorem frame_split (hA : CaseA alg M) : SplitData M
theorem isCompl_comap_of_sup_eq (hsup : p ⊔ q = t) (hdis : Disjoint p q) :
    IsCompl (p.comap t.subtype) (q.comap t.subtype)
```

Weg:
- |Y| = 34 folgt aus `k2` (mit `zero_d_isAModule`) und `k3` mit dim K″ = 27 und dim V₀ = 0.
- |Ω| = 10 folgt aus der disjunkten Zerlegung `fas_mem_Y_or_Om` und `fas_not_mem_Y_of_Om`.
- U = ⊥ folgt aus `usp_le_g` mit g = 0.
- K′ ⊔ K^Ω = K″ folgt aus `decomp_Kprime_le_Kpp`, `zero_d_omega_le_Kpp` und dem Dimensionsabgleich 17 + 10 − 0 = 27.
- Θ ist injektiv auf J³₀ nach `decomp_gen`. Sein Bild liegt in K^Ω nach `Z_le_KOn_Om`. Wegen dim J³₀ = 10 = dim K^Ω (`satzG_finrank_kOn`) ist Θ dann bijektiv.
- K″ ⊔ b₀K′ = ⊤ ist das erste Glied von `decomp_gen`.

**Abweichungen:**
- „IsCompl von K′ und KOn Ω in C“ steht zweimal in der Struktur, als Paar `kpp_eq`/`disjoint` im Umgebungsraum und als `IsCompl` der zurückgezogenen Unterräume im Typ `Submodule F (Kpp M)`. Die zweite Form liefert der allgemeine Hilfssatz `isCompl_comap_of_sup_eq`.
- `thetaOm` braucht `Scaled M` für die Bildinklusion. Deshalb ist das Feld `theta_bijective` als `∃ hs : Scaled M, …` formuliert. Wegen der Beweisirrelevanz kann Paket B es mit jedem `hs` benutzen, etwa mit `hA.scaled`. Der Wert ist `thetaOm_apply : (thetaOm M hs j : Fin r → F) = Theta M j`.
- `SplitData` ist allgemein über `F`, `m` und `r` gehalten. Nur `frame_split` setzt m = 9, r = 44.

### Nr. 4: `pi_on_parts`

```lean
def PiValues (M) : Prop :=
  ∀ h : H M,
    (∀ t ∈ Om M, piN M h t = -(bVec M 0 t * h t)) ∧
    ∀ (i : Fin 3) (hmem : aVec M i * h ∈ J M),
      (∀ t ∈ Om M, piJ M ⟨_, hmem⟩ t = -(bVec M i t * h t)) ∧
      (∀ t ∈ Yset M, piJ M ⟨_, hmem⟩ t = aVec M i t * piN M h t)

theorem quadratic_budgets (hA : CaseA alg M) : bE M = 0 ∧ EE M = ⊥ ∧ qY M = 0
theorem piValues_of (M) (hs : Scaled M) (hdir : ∀ l, directionalU M l = 0) (hHE : HE M = ⊤) :
    PiValues M
theorem pi_on_parts (hA : CaseA alg M) : HE M = ⊤ ∧ PiValues M
```

Weg:
- `quadratic_budgets` nimmt `exists_good_direction` mit beiden Körperparametern gleich `F` (`Infinite F` aus `infinite_ratFunc`) und dann `zero_brent_quadratic_budgets`.
- HE = ⊤ folgt aus `finrank_HE_add_bE` und bE = 0.
- π h = −b₀h auf Ω: HE = ⊤ heißt `psi M h = 0`, und `psi` ist `onSet Ω (π h + b₀h)`.
- π(aᵢh) für i = 1, 2: `zero_brent_directional` liefert `directionalU M (direction i) = 0`, also π(aᵢh) = aᵢπh − cᵢh. Auf Ω ergibt das −bᵢh. Auf Y verschwindet cᵢ (`scaled_basics_gen`), es bleibt aᵢπh. Für i = 0 gilt a₀ = 1.

Private Hilfssätze: `lVec_direction`, `cLam_direction`, `pi_succ`.

**Abweichung:** Der Bauplan kürzt „π(aᵢh)“ ab. In Lean ist π `Fam3.piJ` auf `J` und braucht einen Beleg aᵢh ∈ J. `PiValues` quantifiert über jeden solchen Beleg `hmem` und kommt so ohne `Scaled M` im Kopf aus. Für h ∈ H liefert `a_mul_H_mem_J hs i h` den Beleg. `pi_on_parts` gibt zusätzlich nichts über `EE` und `qY` aus. Diese Budgets stehen in `quadratic_budgets` bereit.

## Build

Lean `4.36.0` (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) und Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` aus `lean/lake-manifest.json`. Die Toolchain kam wie in Bericht 11 als `lean-4.36.0-linux.tar.zst` aus den GitHub-Releases von `leanprover/lean4` und wurde mit `elan toolchain link` eingebunden. `reservoir.lean-lang.org` war gesperrt. Das störte `lake exe cache get` nicht.

Kopien für die Läufe nach `lean/YangBounds/`:
- `erkundung/steigung-150-31/lean/paket-11/NineShortAnyChar.lean`
- `erkundung/steigung-150-31/lean/paket-a9-a/RigidFrameA.lean`

Beide Kopien waren bytegleich (`cmp`). Alle übrigen Abhängigkeiten, auch `SlopeHasse` und `SlopeGrowthTwo`, liegen auf `main`. Nach den Läufen wurden beide Kopien und ihre Bauprodukte unter `lean/.lake/build` gelöscht. `git status` zeigt unter `lean/` keine Änderung, und `git diff --exit-code lean/lakefile.toml lean/lake-manifest.json` endet mit Exitcode 0.

Befehle aus `lean/`:

| Befehl | Exitcode | Laufzeit (real) |
| --- | --- | --- |
| `lake exe cache get` | 0 | 1 min 0 s |
| `lake build YangBounds.NineShortAnyChar YangBounds.R328D YangBounds.SlopeSixteen YangBounds.SlopeDimensions YangBounds.SlopeQuadratic YangBounds.SlopeBrentFixed YangBounds.K327SatzG YangBounds.R328Raeume YangBounds.Fam3K1 YangBounds.Fam3K2 YangBounds.Fam3K3 YangBounds.R328Fasern` (Vorbau, ohne neues Modul) | 0 | 2 min 15 s |
| `lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA` (letzte Fassung, beide Module frisch) | 0 | 6,3 s (NineShortAnyChar 1,7 s, RigidFrameA 1,9 s) |
| `lake env lean YangBounds/RigidFrameA.lean` (letzte Fassung) | 0 | 2,6 s |
| `lake env lean YangBounds/NineShortAnyChar.lean` | 0 | 2,8 s |

Paket-Befehl:

```
cd lean
lake exe cache get
lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA
```

Zwischenläufe von `lake env lean YangBounds/RigidFrameA.lean`, in Reihenfolge:
1. Exitcode 1: `Jspace` mehrdeutig zwischen `Slope.Jspace` und `S4BedingterAusschluss.Jspace`, `KOn` ohne Körperangabe, `fas_*` mit explizitem Algorithmus.
2. Exitcode 1: `rw` an `Usp M` und an `finrank_top`.
3. Exitcode 1: dasselbe an `finrank_top`.
4. Exitcode 0.

Danach kamen weitere `#print axioms` dazu, und ein Kommentar wurde berichtigt. Die letzte Fassung wurde erneut gebaut (Tabelle oben).

Die Ausgabe zu `RigidFrameA` enthält keine Warnung. Die Warnungen im Baulog stammen aus vorhandenen Dateien (`Basic`, `FamBasics`, `K327*`, `R328Raeume`, `S4BedingterAusschluss`, `YangN3Teil*`, `YangN4Haupt`). Eine Durchsuchung von `RigidFrameA.lean` nach `sorry`, `admit`, `native_decide`, `opaque` und `axiom` fand nur die Zeilen mit `#print axioms`.

## Axiomausgabe

Ausgabe von `lake env lean YangBounds/RigidFrameA.lean`, letzte Fassung, in Dateireihenfolge:

```
'YangBounds.Rigid.noCaseA_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.exists_caseA' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rank_3_2_9_of_noCaseA'' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.nine_algorithm_length_bound_of_noCaseA'' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.CaseA.v_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.CaseA.g_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.CaseA.d_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.CaseA.e_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.CaseA.hStar_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.CaseA.n_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.CaseA.s_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.thetaOm_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.YangBounds.RigidFrameA.0.YangBounds.Rigid.lVec_direction' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.YangBounds.RigidFrameA.0.YangBounds.Rigid.cLam_direction' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.YangBounds.RigidFrameA.0.YangBounds.Rigid.pi_succ' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.CaseA.brentU_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.CaseA.brentQ_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.frame_dims' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_Kprime' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.isCompl_comap_of_sup_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.frame_split' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.piValues_of' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.quadratic_budgets' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pi_on_parts' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Prüfsummen (SHA-256)

```
d9ee57c93f3881ea53b64aa183ebf33c3ffe79feb3d91768ecf7f4ca290ed82b  erkundung/steigung-150-31/lean/paket-a9-a/RigidFrameA.lean
ef3a752189bb148e61997b89e538cca921391a063e892d9326af4bce1d77a4fe  erkundung/steigung-150-31/lean/paket-11/NineShortAnyChar.lean
```

## Hinweise für Paket B

- **Import und Schnittstelle:** `import YangBounds.RigidFrameA` und `open YangBounds.Rigid`. Für einen Bau muss `NineShortAnyChar.lean` aus P11 mitkopiert werden. Die Schnittstelle ist `(hA : CaseA alg M)` mit `alg : BilinearAlgorithm k 3 2 9 44` und `M : BilinearAlgorithm (RatFunc k) 3 2 9 44`, nicht eine Voraussetzung `NoCaseA` oder eine Konjunktion. Das Ziel der Pakete B bis N ist `CaseA alg M → False` unter `[CharP (RatFunc k) 2]` oder `(2 : RatFunc k) = 0`. `noCaseA_iff` macht daraus `NoCaseA k`.
- **Zugriffe:** `hA.scaled`, `hA.moves`, `hA.fiber` und `hA.profile`, die sieben Profilgleichungen als `hA.d_eq` usw., dazu `hA.brentU_eq_zero` und `hA.brentQ_eq_zero`.
- **Dimensionen:** `(frame_dims hA).2` ist ein Tupel aus ℕ-Werten. Einzelwerte erhält man mit `simp only [Prod.mk.injEq] at h` und `obtain`. dim K′ = 17 steht direkt als `finrank_Kprime hA`.
- **Θ:** `(frame_split hA).theta_bijective` ist ein Existenzsatz über `hs : Scaled M`. Für Gleichungen in `Fin 44 → F` benutzt man `thetaOm_apply`.
- **Mehrdeutigkeit:** Neben `S4BedingterAusschluss.Jspace` gibt es `Slope.Jspace` als `abbrev`. Wer `Slope` öffnet, muss `Jspace` qualifizieren.
- **HE und π:** HE ist ein Unterraum von `H M` (`S8.f0N M`). `pi_on_parts hA` gibt `HE M = ⊤` und `PiValues M`. Für den Beleg `aᵢh ∈ J` nimmt man `a_mul_H_mem_J hA.scaled i h`. Die Werte gelten punktweise für `t ∈ Om M` oder `t ∈ Yset M`. Der Bauplan nennt für Nr. 5 (`eval_spaces`) außerdem `EE = ⊥` und `bE = 0`. Beides liefert `quadratic_budgets hA`.
- **Allgemeinheit:** `PiValues`, `piValues_of`, `SplitData` und `thetaOm` gelten für beliebige `F`, `m` und `r`.

## Was offen bleibt

In den Zeilen 1–4 ist kein Kopf offen. Paket B und alle späteren Pakete wurden nicht bearbeitet.
