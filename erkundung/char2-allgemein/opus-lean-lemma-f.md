Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma F in Lean, die Rahmenbrücke und die Länge 88 für binäres ⟨3,2,18⟩

**Autor:** Claude Code (Opus). **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-lemma-f.md`, Auftragsnummer `opus-lean-lemma-f`.

**Lesestand:** `main` bei `c176fe3decce57d1204e21d60a5b818516419b09`, dem ersten Commit mit dem Auftrag. Gearbeitet habe ich am späteren Stand `59fab92cc2714166f26edc21e994583ebd6f2cc9`. `git diff c176fe3 59fab92` ist leer für `lean/`, `.github/`, den Auftrag und die beiden Prosaquellen (`erkundung/a10-a12/opus-binaerer-schritt-m10-12.md`, `erkundung/char2-allgemein/opus-gegenlesung-m18.md`).

**Verbrauch:** keine Subagenten und keine Fremdmodell-Anfragen. Vier Rechenblöcke, jeder unter 30 Minuten:
1. Toolchain, Mathlib-Cache und die benötigten Hauptbaum-Module bauen;
2. `BinaryLemmaF.lean`;
3. `BinaryFrameBridge.lean`;
4. `BinaryZeroD.lean` und der nachgestellte Workflow-Lauf.

**Belegarten.**
- *hergeleitet*: eigener Beweis in diesem Paket, in Lean ausgeführt.
- *nachgerechnet*: eine fremde Herleitung, die ich in Lean nachgebaut habe.
- *übernommen (Fundstelle)*: ein Satz des Lean-Hauptbaums, den ich benutze und nicht neu geprüft habe.

Alle Aussagen unten sind behauptet. Geprüft ist nichts. Der Lauf in GitHub Actions steht noch aus.

**Gelesen:**
- `CLAUDE.md` und `PROTOKOLL.md` §5 und §11.1, dazu die Liste unter `versuche/`. Zu Lemma F fand ich dort nichts; die nächstliegenden Einträge sind `V-A10-FQ-farben-jenseits-f2.md` und `V-KFQ-kubik-lemma-ueber-fq.md`.
- Die Prosaquellen: `opus-binaerer-schritt-m10-12.md` §§1, 2, 5 und Anhang B; `opus-gegenlesung-m18.md` Teil 1 A und C sowie Teil 2.
- Lean-Hauptbaum: `SlopeFrame.lean`, `SlopeSixteenCharTwoClose.lean` (Z. 1–83), `FamDefs.lean`, `FamFrame.lean`, `S8KppAnwendung.lean` (Z. 30–60), `SlopeFiberK52.lean`, `SlopeHasse.lean` (`zero_d_brentQ`, `zero_d_s_eq_zero`), `SlopeSixtyThreeCharTwo.lean` (`DEprime`, `quadratic_budget_two`), `SlopeDimensions.lean`, `YangPlusOneAnyChar.lean` (als Muster), `K327Defs.lean` (`scaleAlg`), `YangN3Teil2.lean` (`changeBasis`, `removeZeroAlpha`) und `YangN3Teil1.lean` (`baseChange_alpha_map`).

## Kurzantwort

1. **Ziel 1 steht** (hergeleitet). Lemma F steht als Lean-Satz, der lokal ohne `sorry` und nur mit den Standardaxiomen baut. Es zerfällt in zwei Teile:
   - einen Kern ohne jede Charakteristik-Annahme: Aus einem *Frobenius-Zeugen* folgen die Injektivität von (y₀, y₁, y₂) ↦ J(y₀) + a₁²J(y₁) + a₂²J(y₂), `DH M = ⊥` und `V0 M = ⊥`;
   - einen Rahmenteil: In Charakteristik 2 liefert jeder binäre Rahmen `alg` mit `Moves alg M` einen solchen Zeugen.
2. **Ziel 2 steht** (hergeleitet).
   - `six_n_le_S` gibt 6n ≤ dim S bei d = 0. Der Satz verbindet `quadratic_budget_two`, `HP2_le_S`, `zero_d_brentU`, `zero_d_brentQ`, `zero_brent_quadratic_budgets` und `exists_good_direction` mit Lemma F.
   - Die Rahmenbrücke ließ sich kurz schließen (Punkt 3). Damit schließt `binary_eighteen_length` die Länge 88 aus: Über jedem Körper mit 2 = 0 hat jedes Verfahren für ⟨3,2,18⟩ mit binären α-Koeffizienten Länge mindestens 89.
   - Über F₂ folgt `89 ≤ tensorRank (ZMod 2) 3 2 18` (`binary_eighteen_rank_zmod_two`).
3. **Rahmenbrücke** (§4).
   - *Im Hauptbaum vorhanden:* alle Bauschritte (`baseChange`, `removeZeroAlpha`, `frame_gen`, `exists_moving_frame`, `moving_fiberProp`).
   - *Im Hauptbaum fehlt:* Die Gestalt des Rahmens geht verloren. `Fam.frame_gen` ist ein reiner Existenzsatz und sagt nicht, dass sein `alg'` gleich `scaleAlg (changeBasis alg S T)` ist.
   - *Im Paket geschlossen:* `frame_gen_binary` wiederholt den Beweis von `frame_gen` wörtlich und gibt zusätzlich `BinaryFrame alg'` aus. Der Hauptbaum bleibt unverändert.

## 1. Paket und Build

| Datei | Inhalt |
|---|---|
| `lean/paket-lemma-f/BinaryLemmaF.lean` | `FrobWitness`, `diag_injective`, `V0_eq_bot`, `DH_eq_bot` |
| `lean/paket-lemma-f/BinaryFrameBridge.lean` | `BinaryCoeffs`, `BinaryFrame`, Erhalt unter Basiswechsel, Nullformen-Streichung und Rahmenbau; `kappa_ne_zero`; `frobWitness_of_moves`; `binary_DH_eq_bot`, `binary_V0_eq_bot` |
| `lean/paket-lemma-f/BinaryZeroD.lean` | `frame_gen_binary`, `binary_moving_frame`, `six_n_le_S`, `binary_eighteen_length`, `binary_eighteen_rank_zmod_two` |

Alle Pfade liegen unter `erkundung/char2-allgemein/`.

- **Modulliste:** `erkundung/char2-allgemein/lean/paket-lemma-f-module.txt`, in Bauordnung.
- **Workflow:** In `.github/workflows/erkundung-n2n.yml` ist genau ein Matrixeintrag dazugekommen, `paket-lemma-f` mit `listdir: char2-allgemein/lean`, dazu die zwei zugehörigen Pfade unter `pull_request` und unter `push`. Sonst ist nichts geändert.
- **Unter `lean/`** ist nichts geändert. Die Dateien wurden nur für den Build in `lean/YangBounds/` kopiert und danach wieder entfernt (`git status` sauber).

**Build-Ergebnis (lokal, Lean 4.36.0, Mathlib wie `lean/lake-manifest.json`).** Ich habe die Workflow-Schritte mit `.github/scripts/erkundung_pakete.py` nachgestellt: `stage`, dann `lake build YangBounds.BinaryLemmaF YangBounds.BinaryFrameBridge YangBounds.BinaryZeroD`, dann `sorry-check`, `gen-axioms` und `axiom-report`.
- `Build completed successfully`;
- `SORRY-COUNT|0`;
- `AXIOM-SUMMARY|theorems=47|nonstandard=0`;
- keine Warnungen in den drei Modulen.

Maßgeblich ist der Lauf in Actions (Protokoll §5.1.4). Er läuft mit dem Pull Request an.

Prüfsummen (sha256) der gebauten Fassung; nach dem letzten Build nicht mehr geändert:
- `paket-lemma-f/BinaryLemmaF.lean`: `1ba48a9fdd1416a4c725d42d80bdf3c32d2de52d453b2e5d5c011d647cadbd5b`
- `paket-lemma-f/BinaryFrameBridge.lean`: `bf5d596f7f93c3c937e55fed208917929d59896a12083565608d989d042ad9df`
- `paket-lemma-f/BinaryZeroD.lean`: `d5299fd8355ef44a6149a2363602e8b7d30452fff79e4c583033b2870e981e62`
- `paket-lemma-f-module.txt`: `d1829bf7b8702210bc62ae5709b575a30f5708f9226d37d6c9f6e41806a910e5`

## 2. Achsenliste

`#print axioms` (lokal, über `gen-axioms`) gibt für jeden der 47 Sätze der drei Module nur Teilmengen von {`propext`, `Classical.choice`, `Quot.sound`}. Für die Hauptsätze lautet die Ausgabe wörtlich `[propext, Classical.choice, Quot.sound]`:

`diag_injective`, `V0_eq_bot`, `DH_eq_bot`, `binaryFrame_scaleAlg_changeBasis`, `frobWitness_of_moves`, `binary_DH_eq_bot`, `binary_V0_eq_bot`, `frame_gen_binary`, `binary_moving_frame`, `six_n_le_S`, `binary_eighteen_length`, `binary_eighteen_rank_zmod_two`.

## 3. Die Sätze im Wortlaut

Namensraum `YangBounds.Slope.Binary`. `F` steht für `RatFunc k`.

**Zeuge (Definition).**
```lean
def FrobWitness (M : BilinearAlgorithm K 3 2 m r) : Prop :=
  ∃ (P : Fin 3 → Matrix (Fin 3) (Fin 2) K) (ρ : Fin r → K),
    (∀ (i : Fin 3) (t : Fin r), M.alpha t (P i) = aVec M i t ^ 2 * ρ t) ∧
      (Matrix.of fun (a : Fin 3) (i : Fin 3) => P i a 1).det ≠ 0
```

**Lemma F, Kern** (hergeleitet; beliebiger Körper `K`, keine Annahme an die Charakteristik).
```lean
theorem diag_injective (hs : Scaled M) (hw : FrobWitness M) (y : Fin 3 → Fin m → K)
    (h : jv M (y 0) + aVec M 1 * aVec M 1 * jv M (y 1) + aVec M 2 * aVec M 2 * jv M (y 2) = 0) :
    y = 0
theorem V0_eq_bot (hs : Scaled M) (hw : FrobWitness M) : V0 M = ⊥
theorem DH_eq_bot (hs : Scaled M) (hw : FrobWitness M) : Brent.DH M = ⊥   -- M über RatFunc k
```
`jv M y = Σ_j y_j • qVec M j` ist J(y) (`K327Defs.lean`). `V0` ist `Fam.V0`, und `Brent.DH` ist der Kern von `diagEval` aus `SlopeSixteenCharTwoClose.lean`.

**Binäre Koeffizienten und binärer Rahmen (Definitionen).**
```lean
def BinaryCoeffs (A : BilinearAlgorithm k 3 2 m r) : Prop :=
  ∀ (t : Fin r) (a : Fin 3) (b : Fin 2),
    A.alpha t (unitMatrix a b) * A.alpha t (unitMatrix a b) = A.alpha t (unitMatrix a b)

def BinaryFrame (alg : BilinearAlgorithm k 3 2 m r) : Prop :=
  ∃ (c : Fin r → Fin 3 → Fin 2 → k) (S : Matrix (Fin 3) (Fin 3) k)
    (T : Matrix (Fin 2) (Fin 2) k) (ν : Fin r → k),
    (∀ t a b, c t a b * c t a b = c t a b) ∧ S.det ≠ 0 ∧ T.det ≠ 0 ∧
      ∀ (t : Fin r) (X : Matrix (Fin 3) (Fin 2) k),
        alg.alpha t X = ν t * ∑ a, ∑ b, c t a b * (S * X * T) a b
```

**Erhaltung** (hergeleitet).
```lean
theorem binaryCoeffs_zmod_two (A : BilinearAlgorithm (ZMod 2) 3 2 m r) : BinaryCoeffs A
theorem binaryCoeffs_baseChange {L : Type u} [Field L] [Algebra k L]
    {A : BilinearAlgorithm k 3 2 m r} (h : BinaryCoeffs A) : BinaryCoeffs (A.baseChange L)
theorem binaryCoeffs_removeZeroAlpha {A : BilinearAlgorithm k 3 2 m r} (h : BinaryCoeffs A) :
    BinaryCoeffs (YangN3Teil2.removeZeroAlpha A)
theorem binaryFrame_scaleAlg_changeBasis {A : BilinearAlgorithm k 3 2 m r} (h : BinaryCoeffs A)
    (S : Matrix (Fin 3) (Fin 3) k) (T : Matrix (Fin 2) (Fin 2) k) (hS : IsUnit S.det)
    (hT : IsUnit T.det) (h1 : YangN3Teil3.SN1 (YangN3Teil2.changeBasis A S T hS hT)) :
    BinaryFrame (scaleAlg (YangN3Teil2.changeBasis A S T hS hT) h1)
```

**κ ≠ 0** (hergeleitet).
```lean
def gRow (T : Matrix (Fin 2) (Fin 2) k) (b : Fin 2) : F := emb (T 0 b) + z k * emb (T 1 b)
def gMat (T : Matrix (Fin 2) (Fin 2) k) : Matrix (Fin 2) (Fin 2) F :=
  !![gRow T 0, gRow T 1; emb (T 1 0), emb (T 1 1)]
theorem kappa_ne_zero {T : Matrix (Fin 2) (Fin 2) k} (hT : T.det ≠ 0) :
    ∑ b, gRow T b ^ 2 * (gMat T).adjugate b 1 ≠ 0
```

**Lemma F, Rahmenteil** (hergeleitet). `alg : BilinearAlgorithm k 3 2 m r`, `M : BilinearAlgorithm (RatFunc k) 3 2 m r`.
```lean
theorem frobWitness_of_moves (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M) :
    FrobWitness M
theorem binary_DH_eq_bot (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M)
    (hs : Scaled M) : Brent.DH M = ⊥
theorem binary_V0_eq_bot (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M)
    (hs : Scaled M) : Fam.V0 M = ⊥
```

**Rahmenbrücke** (hergeleitet; `frame_gen_binary` ist nachgerechnet aus `Fam.frame_gen`).
```lean
theorem frame_gen_binary [Infinite K] {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h0 : ∀ t, alg.alpha t ≠ 0) (hbin : BinaryCoeffs alg) :
    ∃ alg' : BilinearAlgorithm K 3 2 m r,
      Scaled alg' ∧ YangN3Teil3.SN2 alg' ∧ FiberProp alg' ∧ BinaryFrame alg'
theorem binary_moving_frame (hTwo : (2 : K) = 0) {m r : ℕ}
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) :
    ∃ r' ≤ r, ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 m r')
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 m r'),
      Scaled alg ∧ FiberProp alg ∧ BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        DH M = ⊥ ∧ V0 M = ⊥
```

**Folgerung bei d = 0** (hergeleitet).
```lean
theorem six_n_le_S (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M) (hd : d M = 0)
    (hTwo : (2 : F) = 0) (hw : FrobWitness M) :
    6 * n M ≤ (finrank F (subP1 M (Jspace M)) : ℤ)
```
`subP1 M (Jspace M)` ist S, `n M = dim f0N M` (`SlopeDimensions.lean`), und `d M` ist der Defekt aus `SlopeErrorSpace.lean`.

**Binäres ⟨3,2,18⟩** (hergeleitet).
```lean
theorem binary_eighteen_length {K : Type u} [Field K] (hTwo : (2 : K) = 0) {r : ℕ}
    (alg0 : BilinearAlgorithm K 3 2 18 r) (hbin : BinaryCoeffs alg0) : 89 ≤ r
theorem binary_eighteen_rank_zmod_two : 89 ≤ YangBounds.tensorRank (ZMod 2) 3 2 18
```
`tensorRank` ist die Definition aus `lean/YangBounds/Basic.lean` (kleinste Länge eines `BilinearAlgorithm`).

## 4. Zuordnung zu den Prosaschritten von Lemma F

Prosa: `opus-binaerer-schritt-m10-12.md`.

| Prosaschritt | Lean | Beleg |
|---|---|---|
| §1.1 Daten: λ_{i,t} = α_t(x_i vᵀ), a_i = λ_i/λ_0, J(y) = β_t(w yᵀ) | `aVec M i` (bei skaliertem M ist a₀ = 1), `jv M y` = β^M_t(e₁yᵀ) (`beta_rowOne`) | hergeleitet |
| §1.1 „multipliziere die t-te Koordinate mit λ_{0,t}², setze λ² = α(x^{[2]} v^{[2]ᵀ})“ | im Kern abstrahiert: α^M_t(Pᵢ) = aᵢ(t)²·ρ_t (`FrobWitness`); ρ_t entspricht λ_{0,t} bis auf einen gemeinsamen Faktor | hergeleitet |
| §1.1 „multipliziere mit C_t, summiere, Brent-Identität“ | `diag_injective`, Schritt `hsum` mit `M.correct` | hergeleitet |
| §1.1 „x_i^{[2]} unabhängig wegen det(X^{[2]}) = det(X)²; κ ≠ 0“ | Bedingung `det ≠ 0` im Zeugen; im Rahmenteil `RingHom.map_det` mit `frobenius F 2` und `Matrix.det_adjugate`, `Matrix.det_smul` | hergeleitet |
| Anhang B1 (Frobenius auf binären Formen) | `sq_sum_of_two` und `hc` (c² = c) im Schritt `hsq` von `frobWitness_of_moves` | hergeleitet |
| Anhang B2 (κ = c·v₁v₂(v₁ + v₂)) | `kappa_ne_zero`: κ = g₀ g₁ (g₁ − g₀) mit g_b = T_{0b} + z T_{1b} | hergeleitet |
| Anhang B3 (det(X^{[2]}) = det(X)²) | `RingHom.map_det (frobenius F 2)` | hergeleitet (Mathlib) |
| §2.2 Rückübersetzung des bewegten Rahmens (v(z) = p + z q, w(z), keine Zusatzwahl in `frame_gen`) | `hA`, `hB`, `hkey` in `frobWitness_of_moves`: α^M_t(X)·A₀(z) = ν_t Σ c_t(a,b)(S X G)_{ab} mit G = [[1, z], [0, 1]]·T | hergeleitet |
| §2.2 κ ≠ 0 in k(z) aus der Unabhängigkeit von p, q | `kappa_ne_zero` aus `T.det ≠ 0`, `lin_ne_zero` (Koeffizientenvergleich in `Polynomial k`) | hergeleitet |
| §1.2 F1 (H ∩ a₁⁻¹H = 0) und F2 (s = 0) | `V0_eq_bot`; der Beweis benutzt nur g ∈ J und a₁(a₁g) ∈ J, also genau das F1-Argument | hergeleitet |
| §1.2 F3 (2n ≤ m) | **nicht formalisiert**; für m = 18 nicht gebraucht (`opus-gegenlesung-m18.md` A.4) | — |
| §1.3 F4 (D_H = 0) | `DH_eq_bot`, `binary_DH_eq_bot` | hergeleitet |
| §1.1 Bemerkung „binär müssen nur die α_t sein“ | `BinaryCoeffs` und `BinaryFrame` betreffen nur `alpha`; β und C sind frei | hergeleitet |

**Abweichungen von der Prosa im Weg, nicht in der Aussage.**
- Statt S⁻¹ und G⁻¹ nehme ich die Adjunkten: Pᵢ = adj(S)·Qᵢ·adj(G) mit Qᵢ = xᵢ^{[2]} g^{[2]ᵀ}. Das ändert alle Pᵢ um denselben Faktor det S · det G, und der fällt in ρ.
- Die Spaltenmatrix ist κ·adj(S)·S^{[2]}. Ihre Determinante ist κ³ · det(S)² · det(S)².
- Der Kern braucht keine Charakteristik 2. Die Charakteristik geht nur über den Zeugen ein, also über Frobenius auf c² = c.

## 5. Folgerung bei d = 0 und Länge 88 bei m = 18

Prosa: `opus-gegenlesung-m18.md` A.1, A.3 und Teil 2 Punkt 1.

**`six_n_le_S`** (hergeleitet aus übernommenen Hauptbaum-Sätzen).
- *Übernommen:*
  - `zero_d_brentU` (`SlopeFiberK52.lean`, T-69);
  - `zero_d_brentQ` (`SlopeHasse.lean`, T-70′);
  - `exists_good_direction` (`SlopeQuadratic.lean`, T-48);
  - `zero_brent_quadratic_budgets` (`SlopeFiberK52.lean`, T-71b), mit dem Ergebnis bE = 0, EE = ⊥, q_Y = 0;
  - `quadratic_budget_two` (`SlopeSixtyThreeCharTwo.lean`), 6(n − B) ≤ dim HP₂ + q_Y + 3 dim EE + dim 𝒟′;
  - `HP2_le_S` (`SlopeFiberK52.lean`, T-72);
  - `DE_le_DH` (`SlopeSixteenCharTwoClose.lean`); die Inklusion 𝒟′ ⊆ D_E liest der Beweis aus der Definition von `DEprime` ab.
- *Hergeleitet:* Mit `DH_eq_bot` ist 𝒟′ = ⊥. Daraus folgt 6n ≤ dim HP₂ ≤ dim S. Das ist genau der Schluss aus der Gegenlesung, A.3, dritter Spiegelstrich.

**`binary_eighteen_length`** (hergeleitet).
- *Rahmen:* `binary_moving_frame` gibt r′ ≤ r, den bewegten Rahmen M mit `Moves`, `Scaled`, `FiberProp`, dazu `DH M = ⊥` und `V0 M = ⊥`.
- *Übernommen:* `YangN3.yang_theorem_one_proof` über K(x)(z) mit `ceil_bound_iff` und `tensorRank_le`. Das gibt 434 ≤ 5r′. Zusammen mit r′ ≤ r ≤ 88 bleiben r′ ∈ {87, 88}, also x = 5r′ − 24m ∈ {3, 8}.
- *Übernommen:* DIM1 und DIM2 (`slope_dimension_identities`), Nichtnegativität (`koszul_defects_nonneg`), `decomp_finrank_Kprime` (dim K′ + 3m = r′) und die Definition g = dim K′ − dim S (`SlopeErrorSpace.lean`).
- *Hergeleitet* (privates Lemma `no_binary_eighteen_profile`, `omega`):
  - s = 0 nach Lemma F. DIM2 lautet dann 0 = 54 − 8x + 10g + 15d + 15e + 5h*.
  - Bei x = 3 ist das unmöglich.
  - Bei x = 8 bleibt 10 = 10g + 15d + 15e + 5h*. Daraus folgt d = e = 0.
  - Mit `six_n_le_S` gilt dann 6n ≤ dim S = r′ − 54 − g. DIM1 gibt n = 8 − g − h*.
  - Die verbleibenden (g, h*) = (1, 0) und (0, 2) verletzen das: 42 ≤ 33 bzw. 36 ≤ 34.
  - Das ist die Rechnung aus A.1, vierter Spiegelstrich.
- **Unterschied zur Prosa:** Die Prosa setzt r = 88 und nimmt B-040 (88 ≤ R) als Eingang. In Lean braucht man B-040 nicht. Nach der Nullformen-Streichung kann r′ < r sein, deshalb wird auch r′ = 87 ausgeschlossen. Den Fall r′ ≤ 86 schließt Yangs Schranke aus.
- **Übernommen (nicht in Lean nachgesehen):** Die Obergrenze R ≤ 5m − ⌊m/16⌋ = 89 (B-043, `upper_floor16`) steht in `stand.yml` als geprüft. Zusammen mit `binary_eighteen_rank_zmod_two` gäbe sie R_{F₂}(⟨3,2,18⟩) = 89. Das Paket enthält nur die untere Schranke.

## 6. Die Rahmenbrücke: was im Hauptbaum steht und was fehlte

**Im Hauptbaum vorhanden (übernommen).**
- `BilinearAlgorithm.baseChange` mit `baseChange_alpha_map` (`YangN3Teil1.lean`): Die Formen nach dem Basiswechsel stimmen auf Matrizen über K mit den alten überein.
- `YangN3Teil2.removeZeroAlpha` (`YangN3Teil2.lean`): Die Formen werden nur umindiziert.
- `Fam.frame_gen` (`FamFrame.lean`). Der Beweis baut `scaleAlg (changeBasis alg (matS x) (matT x) hS hT) h1`, aber die Aussage lautet nur `∃ alg', Scaled alg' ∧ SN2 alg' ∧ FiberProp alg'`.
- `exists_moving_frame` und `Moves` (`SlopeFrame.lean`). `Moves alg M` legt nur `aVec`, `bVec`, `pVec`, `qVec` von M fest, als Funktionen von `alg` und z. Das genügt, weil α^M_t durch seine Werte auf den sechs Einheitsmatrizen bestimmt ist (`alpha_expand`).
- `moving_fiberProp` (`SlopeFiberK52.lean`): FE überträgt sich auf M.

**Was fehlte.** Kein Satz des Hauptbaums sagt, wie die α-Formen des Rahmens `alg` aus dem Ausgangsverfahren entstehen. Grund ist der Existenzquantor in `frame_gen`. Ohne diese Gestalt lässt sich die Binarität nicht von `alg0` zu `alg` tragen.

**Wie das Paket die Lücke schließt** (ohne Änderung unter `lean/`).
1. `BinaryCoeffs` überlebt `baseChange` und `removeZeroAlpha` (`binaryCoeffs_baseChange`, `binaryCoeffs_removeZeroAlpha`).
2. `binaryFrame_scaleAlg_changeBasis`: Jedes `scaleAlg (changeBasis A S T)` mit binärem A ist ein `BinaryFrame`, mit ν_t = α′_t(e₀₀)⁻¹.
3. `frame_gen_binary` ist der Beweis von `Fam.frame_gen`, Zeile für Zeile übernommen, mit einer zusätzlichen Komponente im abschließenden `refine`. Alle benutzten Sätze sind öffentlich: `pair_forms`, `lemmaA_with_factor`, `scale_props`, `apoint_change`, `sn2_of_stronglyNormalized`.
4. `frobWitness_of_moves` rechnet aus `BinaryFrame alg` und `Moves alg M` den Zeugen aus. Dabei braucht es keine Zusatzwahl im Rahmen, wie §2.2 der Prosa sagt. κ ≠ 0 folgt allein aus det T ≠ 0.
5. `binary_moving_frame` setzt die Schritte so zusammen, wie `YangPlusOneAnyChar.lean` und `SlopeRestProfiles.lean` es für beliebige Verfahren tun.

**Wenn man die Brücke in den Hauptbaum übernehmen wollte,** wäre die kleinste Änderung eine zweite Fassung von `frame_gen`, die die Gestalt `scaleAlg (changeBasis alg S T)` mit ausgibt. Dann entfiele die Kopie `frame_gen_binary`. Das ist ein Vorschlag; im Hauptbaum habe ich nichts geändert.

## 7. Offen und nicht formalisiert

- F3 (2n ≤ m) fehlt. Es ist für m = 18 nicht nötig.
- Die Steigung 327/67 (Gegenlesung C) ist nicht formalisiert. Das Paket liefert nur deren gemeinsamen Prosa-Eingang: `DH M = ⊥`, also 𝒟′ = 0, für binäre Verfahren im bewegten Rahmen, über `binary_moving_frame`. Die Elimination in C.2 und C.3 bräuchte zusätzlich `brent_row_seven` oder die sechs Budgetsätze und eine eigene Arithmetik.
- Aussagen-Abgleich nach §5.1.3 steht aus. Zu prüfen wäre insbesondere:
  - `BinaryCoeffs` ist eine Bedingung an die α-Koeffizienten in der Standardbasis; über `ZMod 2` gilt sie immer;
  - `tensorRank (ZMod 2) 3 2 18` ist der Rang über F₂;
  - die Ausgabe von `binary_moving_frame` ist derselbe Rahmen, auf dem die Hauptbaum-Sätze arbeiten.
- Kein Eintrag in `versuche/`. Ziel 1 ist ohne Abbruch erreicht, kein Ansatz ist gescheitert.
