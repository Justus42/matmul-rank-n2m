Außerhalb der Stufen, ungeprüft, kein Status.

# Paket 16: Kernabrechnung (16), Stützlemmata, Dreieckskopplung und Restliste von C16

**übernommen (Quelle)** — Auftrag: `erkundung/char2-allgemein/auftrag-lean-c16.md`. Grundlage ist `main` bei `9e85e50c5d008834aeef5d802ef33395b352778d` (Merge von PR #529). Gearbeitet hat eine Claude-Code-Sitzung außerhalb der Stufen, ohne Subagenten und ohne Fremdmodelle. Prosa-Vorlagen: `erkundung/char2-allgemein/chatgpt-c16.md` (§2 bis §5, L1 bis L3, (20)) und `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md` (§0, §2 bis §5, (16), (20) bis (22), Anhang). Lesenotiz: `pruefung-paket-15-c16.md`. Lean-Muster: `paket-15/SlopeFifteen.lean`, auf dem die neue Datei aufbaut.

## Ergebnis in Kürze

**hergeleitet (Prosa)** — Ziel 1 ist vollständig in Lean umgesetzt, über jedem Körper. Von Ziel 3 sind L1 (beide Formen und die Zwei-Geraden-Form), der erste Teil von L2, die Faserkonstanz und der Eigenvektorteil von L3, die Dreieckskopplung (20) und die Normalform des Büschels aus §2.2 umgesetzt. Von Ziel 2 sind die Grobschranken von C16 umgesetzt: 2 ≤ B ≤ 4, η ≤ 1, w ≤ 1, im Zweig I ≠ 0 dim HP₂ ≤ 21 und B ≠ 2. Dazu kommt die Ganzzahl-Abrechnung von §4.1 als endliche Fallprüfung. Deren Ungleichungen sind dort aber Voraussetzungen und nicht aus dem Algorithmus hergeleitet. Ziel 4, der Hauptsatz 24·16 + 7 ≤ 5·R(⟨3,2,16⟩), ist **nicht** erreicht. Deshalb gibt es keine Challenge- und Solution-Datei und keinen Aussagen-Abgleich für einen Hauptsatz; siehe „Was offen bleibt“. Kein Satz enthält `sorry`. `#print axioms` nennt für jeden der 21 aufgeführten Sätze genau `[propext, Classical.choice, Quot.sound]`.

- Ziel 1, (16): dim K₂(E) ≤ h* + 3B + 3η − s und 6(n − B) ≤ dim HP₂ + h* + 3B + 3η − s, für jeden Körper und jedes skalierte Verfahren (`kernel_count`, `six_n_sub_B_le`). Dieselbe Schranke gilt für den Kern `K2` aus Paket 3 (`kernel_count_K2`).
- Ziel 2: siehe oben. Offen sind der Ausschluss von B = 2 für w = 0, die Budgets (20) bis (22) als Sätze über das Verfahren, die Sättigung (35)/(10) und (24), (32) bis (34).
- Ziel 3: siehe oben. Offen sind der zweite Teil von L2 (Form (9)), der Interpolationsteil von L3 (a_λ-Invarianz ⇒ b₀-Invarianz), der Gradientensatz und (21)/(23) aus §3.1 sowie die Ausschlüsse der §2 (B = 4), §4 und §5.
- Ziel 4: nicht erreicht.

## Neue Dateien

**übernommen (Quelle)** — Unter `erkundung/steigung-150-31/lean/paket-16/`:

- `SlopeSixteen.lean`: Modul `YangBounds.SlopeSixteen`, 1088 Zeilen, `public import YangBounds.SlopeFifteen`. Namensräume `YangBounds.Slope.Brent` (Abschnitte `Fixed` über einem beliebigen Körper `K` und `Support` über `F = RatFunc k`) und `YangBounds` (`c16_integer_filter`).
- `bericht-16.md`: dieser Bericht.

## Sätze (Datei `SlopeSixteen.lean`, Zeile)

### Allgemeine Hilfsmittel

**übernommen (Quelle)** — 

- Z. 46 `pencil_rank_one`: Ist dim U = 2 und haben M₁, M₂ und M₁ + M₂ jeweils Rang ≤ 1, so haben M₁ und M₂ einen gemeinsamen Kernvektor ≠ 0, oder dim(Bild M₁ + Bild M₂) ≤ 1. Das ist die Normalform von §2.2.
- Z. 234 `finrank_inf_ker_add`: dim(P ⊓ ker f) + dim f(P) = dim P, für einen Unterraum P und eine lineare Abbildung f.

### Kernabrechnung (16), Abschnitt `Fixed`

**übernommen (Quelle)** — Definitionen: `ZH` (Z. 120, Vektoren auf Ω mit Nullstellen außerhalb), `EEOm` (Z. 124, Bild von EE auf Ω), `eta` (Z. 127, η = dim(EE|Ω ∩ Z_H)), `Epow` (Z. 130, E⁶ in H⁶), `K2E` (Z. 133, Kern der quadratischen Auswertung auf E⁶), `jSyz` (Z. 155), `deltaH` (Z. 189), `Xpair` (Z. 204), `koszulDiff` (Z. 207), `Dsp` (Z. 212), `Mspace` (Z. 215), `psiCube` (Z. 261), `Mzero` (Z. 266), `rowsLHS` (Z. 278), `epowEquiv` (Z. 483), `k2Equiv` (Z. 585).

- Z. 171 `jSyz_mem_J30`, Z. 198 `deltaH_mem_J30`: Beide Seiten der Syzygiengleichung liegen in J³.
- Z. 243 `finrank_Mspace_ge`: dim K₂(E) − h* + s ≤ dim M.
- Z. 268 `finrank_Mspace_le`: dim M ≤ 3B + dim M₀.
- Z. 323 `rows_mem`, Z. 399 `rows_injective`: Die drei Zeilen von (15) liegen in EE|Ω ∩ Z_H, und die Zeilenabbildung ist auf M₀ injektiv.
- Z. 445 `finrank_Mzero_le`: dim M₀ ≤ 3η.
- Z. 469 **`kernel_count`**: `(finrank K (K2E M) : ℤ) ≤ hStar M + 3 * bE M + 3 * eta M - s M`.
- Z. 491 `finrank_Epow`: dim E⁶ = 6·dim E.
- Z. 497 **`six_n_sub_B_le`**: `6 * (n M - bE M) ≤ (finrank K (HP2 M) : ℤ) + hStar M + 3 * bE M + 3 * eta M - s M`.
- Z. 600 `finrank_K2_eq`, Z. 603 **`kernel_count_K2`**: Der Kern `K2` aus Paket 3 hat dieselbe Dimension wie `K2E`, also gilt (16) auch für ihn.

### L2, (20) und L3, Abschnitt `Fixed`

**übernommen (Quelle)** — 

- Z. 512 **`sq_minors_independent`** (`[CharP K 2]`): Für 0 ≠ h ∈ H sind c₁²h und c₂²h linear unabhängig. Das ist der erste Teil von L2.
- Z. 532 `row_identity`: Für jede Fortsetzung g von π und jedes Tripel v aus E gilt auf Ω die Zeilengleichung g(Σ a_k v_k) + Σ b_k v_k = u(δ₀)(v₁) + u(δ₁)(v₂).
- Z. 570 **`triangle_coupling`**: (20) auf Ω für jede 3×3-Matrix T mit Einträgen in E, in jeder Charakteristik.
- Z. 609 `brentU_eq_ext`: Der Brent-Fehler hängt nicht von der Wahl der Fortsetzung g ab.
- Z. 621 **`fiber_b_const`**: Unter `FiberProp` tragen Punkte von Ω mit demselben a-Punkt dieselben b_i.
- Z. 638 **`fiber_b_mul`**: Ist f auf Ω getragen und Eigenvektor eines trennenden a_λ, so ist f Eigenvektor jedes b_i.

### L1 und C16, Abschnitt `Support` (F = RatFunc k)

**übernommen (Quelle)** — 

- Z. 690 `cLam_mul_eq_zero`: Für β ≠ 0 und y ∈ H folgt aus c_β·y = 0 auf Ω schon y = 0.
- Z. 716 **`support_line`** (L1): Für 0 ≠ h ∈ V₀, eine affine Form l und β ≠ 0 folgt aus c_β·l·h = 0 auf Ω schon l = 0.
- Z. 737 **`support_line_ratio`** (L1, Quotientenform): Für unabhängige λ, μ und ein festes r₀ folgt aus „l·h = 0 oder c_μ = r₀·c_λ“ an jedem Punkt von Ω schon l = 0.
- Z. 760 `prodCoeff_eq_zero`: Das Produkt zweier affiner Formen ist nur dann null, wenn eine von ihnen null ist.
- Z. 802 **`support_two_lines`** (L1, zwei Geraden): Für 0 ≠ h ∈ I folgt aus c_β·l·l′·h = 0 auf Ω schon l = 0 oder l′ = 0.
- Z. 823 **`c16_restriction`**: Bei g = 0, d = 1, h* = 0, n = 7, s = 3 gilt 2 ≤ B ≤ 4, η ≤ 1, 6(7 − B) ≤ dim HP₂ + 3B + 3η − 3, und B = 2 erzwingt dim HP₂ ≥ 24.
- Z. 862 `inner_dim_le_one`: s ≤ 4 ⇒ dim I ≤ 1, also w ≤ 1.
- Z. 914 `HP2_le_of_inner`: dim H = 7 und 0 ≠ h₀ ∈ I ⇒ dim HP₂ ≤ 21 (Grundlage: `quad_mul_quad`, Z. 872, 36 Fälle).
- Z. 979 **`c16_inner_B_ne_two`**: In C16 mit 0 ≠ h₀ ∈ I gilt B ≠ 2.

### Ganzzahl-Abrechnung, Namensraum `YangBounds`

**übernommen (Quelle)** — Z. 1045 **`c16_integer_filter`**: endliche Fallprüfung (`omega`) über ganzen Zahlen. Voraussetzungen sind die in §4.1 zitierten Ungleichungen: (4) mit g = 0, d = 1, s = 3; (16) mit h* = 0, n = 7 und η ≤ 1; dim HP₂ ≤ 21; (21) mit ℓ = 1 + q − u und a_U ≤ d = 1; (22) und das Paarbild B + R ≤ 2u für ν = 0; „R = 1 und a_U = 0 ⇒ ν ≥ 1“; der Hub aus Paket 14 für R = ν = 0, B = 2t. Schluss: B ∈ {3, 4}, t ≤ 1, für ν > 0 genau (u, q, ν, σ, ε, B, R) = (1, 1, 1, 1, 2, 3, 0), für ν = 0 (u, q, a_U) = (2, 1, 1), R = 1 ⇒ (B, ε, σ, a_b) = (3, 2, 2, 1) und B = 4 ⇒ (R, ε, σ, a_b) = (0, 2, 2, 0).

## Lean-Weg zu den einzelnen Zielen

### Ziel 1: (16)

**hergeleitet (Prosa)** — Statt des verschachtelten Raums K₂ ⊆ E⁶ arbeitet die Datei mit Unterräumen von H⁶ und H⁶ × H³ (`K2E`, `Dsp`, `Mspace`, `Mzero`). Der Grund: Lean fand für Produkte über verschachtelten Unterräumen die Instanzen `AddCommGroup` und `Module.Free` nicht. `finrank_K2_eq` überträgt das Ergebnis auf `K2` aus Paket 3. Die Kette ist dim K₂(E) − h* + s ≤ dim M ≤ 3B + dim M₀ ≤ 3B + 3η. Die erste Ungleichung kommt aus der Syzygie in J³ (`jSyz_mem_J30`, `deltaH_mem_J30`) und der Kodimension h* − s des Bildes. Die zweite kommt aus ψ³ auf M, deren Bild in (Bild ψ)³ liegt. Die dritte nutzt die Zeilen von (15) in EE|Ω ∩ Z_H und deren Injektivität auf M₀. (16) in der zweiten Form folgt mit dim E⁶ = 6(n − B) und dim E⁶ ≤ dim HP₂ + dim K₂(E).

### Ziel 2: Restliste von C16

**hergeleitet (Prosa)** — `c16_restriction` setzt (16), die Schranke η ≤ e_Ω ≤ d und die Wachstumssätze der Pakete 5 und 15 zusammen. `inner_dim_le_one` nutzt das Wachstum vom Grad zwei (`degree_two_growth`) mit V₀ ⊇ I·P₁. Für B = 2 verlangt (16) dim HP₂ ≥ 24. Im Zweig I ≠ 0 ist H = h₀P₂ ⊕ Fh′, und `quad_mul_quad` zeigt dann dim HP₂ ≤ 21. Damit entfällt B = 2 dort. Im Zweig w = 0 fehlt die Schranke dim HP₂ ≤ 18 aus den zwei linearen Syzygien von §3.2 und (25). Die Ganzzahl-Abrechnung ist als reine Fallprüfung umgesetzt. Die Budgets (20) bis (22) selbst sind nicht formalisiert, weil U, A, M_Y, Y, ν, q_Y und a_b in Lean noch nicht als Objekte des Verfahrens definiert sind.

### Ziel 3: L1 bis L3 und (20)

**hergeleitet (Prosa)** — L1 läuft über `cLam_mul_eq_zero`: Auf Ω ist c_β y = 0 nur für y = 0 möglich, weil c_β als Minor der skalierten Spalten keine Nullstelle auf Ω hat. Danach wirken die Unabhängigkeitssätze vom Grad eins (`degree_one_independent`, für h ∈ V₀) und zwei (`degree_two_independent`, für h ∈ I). Für die Quotientenform werden die Punkte mit c_μ = r₀c_λ über die Unabhängigkeit von λ und μ wieder auf c_β·l·h = 0 mit β = μ − r₀λ zurückgeführt. L2 nutzt die Frobenius-Unabhängigkeit (`pow_columns_independent`) in Charakteristik 2. Für (20) wird die Zeilengleichung (`row_identity`) mit a_i gewichtet und summiert. Θ fängt dabei den antisymmetrischen Teil auf.

## Befunde zur Prosa

**hergeleitet (Prosa)** — 

1. (20) braucht keine obere Dreiecksgestalt der Matrix. Die Formel gilt auf Ω für jede 3×3-Matrix mit Einträgen in E, in jeder Charakteristik (`triangle_coupling`).
2. L1 gilt mit einem beliebigen c_β (β ≠ 0), nicht nur mit c_λ für gute Richtungen. In der Quotientenform genügt die Unabhängigkeit von λ und μ, und r₀ darf ein beliebiges Element von F sein.
3. §4.1 leitet a_U = 1 her. Dazu braucht die Fallprüfung a_U ≤ d = 1. Das folgt aus a_U = dim(A ∩ U) ≤ dim A = d und steht im Skript des Anhangs (`aU>min(d,u)`), aber nicht in (21). Ohne diese Zeile findet `omega` ein Gegenbeispiel. Die Ungleichungen σ ≤ 1 + p, p ≤ q, u − a_U ≤ q, a_b ≤ a_U, σ − p ≤ a_U und p ≤ u − a_U braucht der Schluss von §4.1 nicht.
4. t ≤ 1 im Zweig ν = 0 stützt sich auf den Hub aus Paket 14. Für B = 4, R = 0 schließt erst „B = 2t ⇒ s ≤ t“ den Fall t = 2 aus.

## Abweichungen und vorsichtigere Lesarten

**hergeleitet (Prosa)** — `c16_integer_filter` setzt die zitierten Ungleichungen voraus und leitet sie nicht her. Der Satz zeigt nur, dass die Liste von §4.1 aus ihnen folgt. Ebenso setzt `fiber_b_mul` die Trennungseigenschaft von a_λ auf Ω voraus. Den Interpolationsschritt von L3, also dass a_λ-invariante Räume auch b₀-invariant sind, enthält die Datei nicht.

## Build

**übernommen (Quelle)** — Umgebung:

- Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
- Lake version 5.0.0-src+611c117 (Lean version 4.36.0)
- Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (`git -C .lake/packages/mathlib rev-parse HEAD`), wie in `lean/lake-manifest.json`
- `lean/lakefile.toml` und `lean/lake-manifest.json` unverändert

**übernommen (Quelle)** — Der Server `release.lean-lang.org` antwortete mit 403. Deshalb wurde das Archiv `lean-4.36.0-linux` von den GitHub-Releases von `leanprover/lean4` geladen und mit Python (`zstandard`) entpackt. Danach wurde es mit `elan toolchain link` eingebunden und für `lean/` als Override gesetzt. Der Override steht in `~/.elan`, nicht im Repo.

**übernommen (Quelle)** — Die Abhängigkeiten und die neue Datei wurden wie in Bericht 15 nur für die Läufe nach `lean/` kopiert. Danach wurden sie mit `cmp` als bytegleich bestätigt und entfernt. Zuletzt gab `git status --porcelain` nur `?? erkundung/steigung-150-31/lean/paket-16/` aus, und `git diff --exit-code HEAD` endete mit Exitcode 0. Kopien (Quelle → Ziel unter `lean/`):

```text
erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean → YangBounds/SlopePolynomial.lean
erkundung/steigung-bauplan/paket-b/SlopeFrame.lean → YangBounds/SlopeFrame.lean
erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean → YangBounds/SlopeErrorSpace.lean
erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean → YangBounds/SlopeMovingRelations1.lean
erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean → YangBounds/SlopeDimensions.lean
erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean → YangBounds/SlopeBrentFixed.lean
erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean → YangBounds/SlopeBrentMoving.lean
erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean → YangBounds/SlopeQuadratic.lean
erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean → YangBounds/SlopeQuadraticBound.lean
erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean → YangBounds/SlopeGrowth.lean
erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean → YangBounds/SlopeGrowthTwo.lean
erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean → YangBounds/SlopeFiberK52.lean
erkundung/steigung-150-31/lean/paket-11/SlopeHasse.lean → YangBounds/SlopeHasse.lean
erkundung/steigung-150-31/lean/paket-13/SlopeOmega.lean → YangBounds/SlopeOmega.lean
erkundung/steigung-150-31/lean/paket-14/SlopeRestProfiles.lean → YangBounds/SlopeRestProfiles.lean
erkundung/steigung-150-31/lean/paket-14/SlopeTwentyOne.lean → YangBounds/SlopeTwentyOne.lean
erkundung/steigung-150-31/lean/paket-15/SlopeFifteen.lean → YangBounds/SlopeFifteen.lean
erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean → YangBounds/SlopeSixteen.lean
```

**übernommen (Quelle)** — Letzter Lauf, im Verzeichnis `lean/`, nachdem die Build-Produkte von `SlopeSixteen` gelöscht waren (die Abhängigkeiten waren in dieser Sitzung schon gebaut):

```text
$ timeout 1800 lake build YangBounds.SlopeSixteen
ℹ [5384/5385] Built YangBounds.SlopeSixteen (8.2s)
Build completed successfully (5385 jobs).
real 0m10.128s   Exitcode 0

$ timeout 1800 lake env lean YangBounds/SlopeSixteen.lean
real 0m8.549s    Exitcode 0
```

**übernommen (Quelle)** — Die Ausgabe von `lake env lean` enthält genau 21 Zeilen, alle von `#print axioms`, und keinen Fehler und keine Warnung. Die Warnungen im Protokoll von `lake build` stammen aus älteren Dateien unter `lean/YangBounds/` (`Basic.lean`, `YangN3Teil2.lean`, `YangN3Teil3.lean` u. a.), nicht aus `SlopeSixteen.lean`. `grep -nE "sorry|admit|native_decide|^axiom|[^a-z]axiom |opaque|implemented_by|extern"` über die neue Datei findet außer den `#print axioms`-Zeilen nichts.

### Probe über ZMod 2

**übernommen (Quelle)** — `Char2Check16.lean` lag nur im Scratch-Verzeichnis und während des Laufs unter `lean/MatMulRank/`. Danach wurde die Datei entfernt. Inhalt: Import von `YangBounds.SlopeSixteen` und `Mathlib.Algebra.Field.ZMod`, Instanz `Fact (Nat.Prime 2)`, `#check` von `kernel_count`, `kernel_count_K2`, `six_n_sub_B_le`, `sq_minors_independent`, `triangle_coupling`, `fiber_b_mul` (je mit `K := ZMod 2`), `pencil_rank_one` (`F := ZMod 2`), `support_line`, `support_two_lines`, `c16_restriction`, `c16_inner_B_ne_two`, `HP2_le_of_inner` (je mit `k := ZMod 2`), dazu `example : CharP (ZMod 2) 2 := inferInstance`. Befehl `timeout 1800 lake env lean MatMulRank/Char2Check16.lean`, Exitcode 0, ohne Fehler und Warnung, real 2,46 s. SHA-256 der Probe: `f07744aa5b7ab0a018a0784b1c70ecbbd90b5baa1cba0b7490d8c34928396a25`. Erste Ausgabe:

```text
kernel_count : ∀ (M : YangBounds.BilinearAlgorithm (ZMod 2) 3 2 ?m.4 ?m.5),
  YangBounds.K327.Scaled M →
    ↑(Module.finrank (ZMod 2) ↥(K2E M)) ≤ YangBounds.Slope.hStar M + 3 * ↑(bE M) + 3 * ↑(eta M) - YangBounds.Slope.s M
```

## Aussagen-Abgleich

**offen** — Es gibt keinen Hauptsatz und deshalb keine Challenge- und Solution-Datei. Ein Abgleich entfällt.

## Axiome

**übernommen (Quelle)** — Ausgabe von `lake env lean YangBounds/SlopeSixteen.lean`, sortiert:

```text
'YangBounds.Slope.Brent.HP2_le_of_inner' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.brentU_eq_ext' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.c16_inner_B_ne_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.c16_restriction' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.cLam_mul_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.fiber_b_const' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.fiber_b_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.finrank_K2_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.inner_dim_le_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.kernel_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.kernel_count_K2' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.pencil_rank_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.prodCoeff_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.row_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.six_n_sub_B_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.sq_minors_independent' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.support_line' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.support_line_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.support_two_lines' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.triangle_coupling' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.c16_integer_filter' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Prüfsummen (SHA-256)

**übernommen (Quelle)** — Neue Datei:

```text
f35c304982e2cb7ee509ec31ce2e8329ebea4a5bd98a5a955c6b9ebf0fef3df7  erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean
```

**übernommen (Quelle)** — Auftrag, Prosa-Vorlagen und Werkzeugdateien:

```text
f8f60ff377cdbe02d8dc17c4ce727c8b9f4bcda414016c753902c82aef841fbb  erkundung/char2-allgemein/auftrag-lean-c16.md
9adcdcab248c234c41018ad31be3d27968931d527e05a3d1fc6dd9c4351c3ef4  erkundung/char2-allgemein/chatgpt-c16.md
3aa61ef1c32b65ff442bd3d16ef383aa36c43c7d54bc6e2089e90ec38d28fb46  erkundung/char2-allgemein/chatgpt-restprofile-15-16.md
582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a  lean/lean-toolchain
22ace114bd4f99c8096152e07a78c0f4eb5d227c42b9207e6f8fef30456c074c  lean/lake-manifest.json
a19ec469f17e5d2b5ac0edf557f2ccd00fc4a85fb762d931088519d5fbc17787  lean/lakefile.toml
```

**übernommen (Quelle)** — Vorlagen (kopierte Abhängigkeiten):

```text
e4db8dd3292f573b42b433c28f283007d7a4cb9d7651978a86c2d32f0239c42d  erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean
f32a01f9b4f1658c76b095431bcc92f51a7440165468ab8b04c47ce6618ca416  erkundung/steigung-bauplan/paket-b/SlopeFrame.lean
f830efcb9976278a3b1d006b5b6f4037bb69d416c0681f5e0036a21b999b14c4  erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean
ff999968ba60be21654392fd549b4c16e4a5fc12793cc6a8e50910c9f584b0ba  erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean
8c40912a400b90330f5b270432d281ffc60e1970fa6e8d4301663b923d47f3d8  erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean
d0b09190df9c41d028ad06557b7ee265402dbff23ccce46d46ab37dc2996c85b  erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean
a02403d57c8fb0943125e7281dbe88556838b7ecccf804a95eb13dab65e6bc66  erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean
018d3bad30cc7054ca72ac58bf5dcce2f1c07a5344fe7b6559d37b0b71ff5001  erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean
58227ac8c822bf994eafe399fa75accb345e035897ea3242b57fefafbc4f449a  erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean
879ed0f6655cedb31aabd5bb36cef2312808f360ab6cb85a34522731be1baafe  erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean
67c3cc72b79ae979dcafdbc19b661da2e6c11d7c4417ba776b51427da6aa6042  erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean
9d69951041c41c746cfb90e36e1d8f11bb63b730ffc6f9fa6b53316d5c47ff5c  erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean
70402386a3db183770f52f8e31a682aedb9855d201085e3a138dcc38142a136f  erkundung/steigung-150-31/lean/paket-11/SlopeHasse.lean
a99df51d1cb15d8514f294f3433046e2062ff2a68843aedfc3c3201e35b65137  erkundung/steigung-150-31/lean/paket-13/SlopeOmega.lean
e473a55dfe98876df401e442fac30067ffe99a14e203f731f6589d3b5123c7f5  erkundung/steigung-150-31/lean/paket-14/SlopeRestProfiles.lean
d148b252cb29e399145639c19c4cd0d42b3b2c1749f90a2ac7bad24e87d164a8  erkundung/steigung-150-31/lean/paket-14/SlopeTwentyOne.lean
4f0df89fe52e293b6d47954835be58da75881d2e56a2efae34e18ca34b49421b  erkundung/steigung-150-31/lean/paket-15/SlopeFifteen.lean
```

**übernommen (Quelle)** — Probe `Char2Check16.lean` (entfernt): `f07744aa5b7ab0a018a0784b1c70ecbbd90b5baa1cba0b7490d8c34928396a25`.

## Verbrauch

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Zwei Rechenblöcke: der erste von etwa 07:59 bis 08:29 UTC (Lean-Arbeit), der zweite ab 08:29 UTC (letzter Build, Probe, Aufräumen, Bericht). Kein Lean-Lauf dauerte länger als wenige Minuten.

## Was offen bleibt

**offen** — Der Hauptsatz 24·16 + 7 ≤ 5·R(⟨3,2,16⟩) ist nicht erreicht. Es fehlen genau diese Schritte:

1. **B = 2 bei w = 0.** (16) verlangt dann dim HP₂ ≥ 24 (`c16_restriction`). Die Prosa (§3.2, (25)) schließt das mit dim HP₂ ≤ 18 aus den zwei linearen Syzygien von [W | a₁W | a₂W] (Rang 7) aus. Dazu fehlen in Lean die Syzygien als Objekte, ihre 3×2-Polynommatrix und die Schranke für HP₂.
2. **Budgets (20) bis (22) als Sätze über das Verfahren.** U, A, a_U, a_b, M_Y, Y, ν, q_Y, ε, σ und p sind in Lean nicht definiert. `c16_integer_filter` zeigt nur, dass die Liste von §4.1 aus diesen Ungleichungen folgt.
3. **Sättigung (35)/(10), (24) und (32) bis (34).** Sie sind nicht formalisiert.
4. **Ausschlüsse von `chatgpt-c16.md`.** §2 (B = 4, mit der Normalform `pencil_rank_one` als erstem Schritt), der Gradientensatz und (21)/(23) aus §3.1, §4 und §5 fehlen. Von ihren Stützlemmata sind L1, der erste Teil von L2, die Faserteile von L3 und (20) vorhanden. Es fehlen der zweite Teil von L2 (Form (9)) und die Interpolation in L3 (a_λ-Invarianz ⇒ b₀-Invarianz).
5. **Zusammenbau.** Wie in Paket 15 wäre zuletzt die Zählung über m = 16 bis zur Aussage über `MatMulRank.tensorRank` zu führen, mit Challenge, Solution und Aussagen-Abgleich.

**hergeleitet (Prosa)** — Keiner der offenen Schritte ist an einem Prosa-Schritt gescheitert, der sich als falsch erwiesen hätte. Sie sind aus Zeitgründen nicht begonnen. Die Befunde 1 bis 4 oben sind Ergänzungen oder Präzisierungen, keine Widersprüche zur Prosa.

---

# Nachtrag: Folgeauftrag (gleicher Zweig, gleicher Pull Request)

**übernommen (Quelle)** — Der Folgeauftrag von Justus nennt fünf Ziele: (1) B ≠ 2 bei w = 0 über dim HP₂ ≤ 18, (2) die Größen aus (20)–(22) als Teile des Verfahrens samt Budgets, (3) Sättigung des Paarbilds und Ratio-Invarianz (10), (4) Ausschluss von B = 4 und Abschluss in Charakteristik ≠ 2 mit eigenem Hauptsatz 24·16 + 7 ≤ 5·R(⟨3,2,16⟩), (5) danach die Zweige in Charakteristik 2. Die Regeln des ursprünglichen Auftrags gelten weiter. Bis zu drei Blöcke zu je 30 Minuten.

**übernommen (Quelle)** — Die Zeilenangaben in den Abschnitten oben beziehen sich auf die erste Fassung von `SlopeSixteen.lean` (SHA-256 `f35c3049…`). Die Datei ist nur ergänzt worden, dabei haben sich die Zeilennummern verschoben. Alle Zeilenangaben in diesem Nachtrag beziehen sich auf die neue Fassung (Prüfsumme unten).

## Ergebnis in Kürze

**übernommen (Quelle)** — Erreicht sind die Ziele 1 und 3 und der größere Teil von Ziel 2. Von Ziel 4 sind die drei Einzelausschlüsse §2.1, §2.3 und §2.4 von `chatgpt-c16.md` erreicht, jeweils unter ausdrücklichen Zweig-Hypothesen. Für Ziel 5 sind der zweite Teil von L2 und der Interpolationsteil von L3 erreicht. Der Hauptsatz 24·16 + 7 ≤ 5·R(⟨3,2,16⟩) für Körper mit 2 ≠ 0 ist **nicht** erreicht. Deshalb gibt es keine Challenge- und Solution-Dateien und keinen Aussagen-Abgleich für ihn. Die Stelle, an der es hängt, steht unten unter „Wo es hängt“. Alles liegt weiter in der einen Datei `erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean`, ohne `sorry`.

## Neue Sätze und Definitionen (Datei `SlopeSixteen.lean`, Zeile)

### Ziel 1: B ≠ 2 in beiden Zweigen, Abschnitt `Support` (F = RatFunc k)

| Name | Zeile | Inhalt |
|---|---|---|
| `finrank_HP2_add_le` | 1693 | dim HP₂ + 3n ≤ 3·dim HP₁ + s |
| `c16_HP2_le` | 1771 | für n = 7, s = 3: dim HP₂ ≤ 18 + 3w und w ≤ 1 |
| `c16_B_ne_two` | 1781 | im Profil von C16 (g = 0, d = 1, h* = 0, n = 7, s = 3) gilt B ≠ 2 |

**hergeleitet (Prosa)** — Der Lean-Weg weicht von §3.2 der Vorarbeit ab (zwei lineare Syzygien, zwölf kubische Syzygien). Die Summenabbildung (HP₁)³ → V, (x₀, x₁, x₂) ↦ x₀ + a₁x₁ + a₂x₂, trifft ganz HP₂. Ihr Kern enthält das Bild von H³ unter der Koszul-Abbildung Δ(h₀, h₁, h₂) = (a₁h₀ + a₂h₁, −h₀ + a₂h₂, −h₁ − a₁h₂). Der Kern von Δ auf H³ wird durch die dritte Koordinate injektiv in V₀ = {h ∈ H : a₁h, a₂h ∈ H} abgebildet. Also hat Δ(H³) Dimension mindestens 3n − s. Daraus folgt `finrank_HP2_add_le`. Zusammen mit (7) aus Paket 15 (`finrank_HP1_le`: dim HP₁ + 3s ≤ 3n + w) ergibt sich dim HP₂ ≤ 6n − 8s + 3w, also 18 + 3w für C16. Für w = 0 ist das die Schranke 18 aus §3.2, für w = 1 die Schranke 21. Beide liegen unter 24, und `c16_restriction` verlangt dim HP₂ ≥ 24 bei B = 2. Die polynomiale Syzygien-Rechnung der Vorarbeit wird damit nicht gebraucht, und eine Fallteilung nach w entfällt.

### Ziel 2: Größen aus (20)–(22) und Budgets, Abschnitt `Fixed` (jeder Körper K)

| Name | Zeile | Inhalt |
|---|---|---|
| `Asp` | 668 | A = S ⊓ L₀ |
| `uDim` | 671 | u = dim U, U = `R328.Usp` = K′ ⊓ K(Ω) |
| `aU` | 674 | a_U = dim (A ⊓ U) |
| `bInv` | 677 | U ⊓ b₀⁻¹U |
| `aB` | 681 | a_b = dim (U ⊓ b₀⁻¹U) |
| `qDim` | 684 | q = dim des Bilds von K(Ω) in V/C |
| `KpY`, `CY`, `MY`, `ell` | 687–694 | Einschränkungen auf Y, M_Y = K′|_Y ⊓ b₀⁻¹(C|_Y), ℓ = dim M_Y |
| `aU_le_uDim` | 697 | a_U ≤ u |
| `aU_le_d` | 700 | a_U ≤ d, direkt aus A ⊓ U ≤ A |
| `uDim_le_inf_L0_add_q` | 707 | u ≤ dim (U ⊓ L₀) + q |
| `S_eq_Kprime` | 727 | S = K′ bei g = 0 |
| `uDim_le_aU_add_q` | 743 | u − a_U ≤ q |
| `uDim_le_d_add_q` | 750 | u ≤ d + q |
| `aB_le_aU` | 756 | a_b ≤ a_U |
| `finrank_U_sup_bU` | 765 | dim (U + b₀U) = 2u − a_b |
| `brent_sum_top` | 788 | Hilfssatz zur Brent-Summe |
| `ell_eq` | 833 | ℓ = g + d + q − u (in ℤ) |
| `nu_le_ell` | 947 | ν ≤ ℓ |
| `d_sub_aU_le_ell` | 954 | d − a_U ≤ ℓ |
| `eps_le_nu_add_u` | 972 | ε ≤ ν + u |
| `sig_le_u` | 986 | σ ≤ u |
| `bE_le_U_sup_bU` | 1049 | B ≤ dim (U + b₀U) bei ν = 0 |
| `rE_le_aB` | 1077 | R ≤ a_b bei ν = 0 |

**hergeleitet (Prosa)** — a_U ≤ d folgt, wie im Auftrag angegeben, direkt aus A ∩ U ⊆ A. Dazu kommen dim A = d (`finrank_S_inf_L0`) und g = 0. Die Größen ν, ε und σ sind über die Richtungsabbildungen einer festen Richtung λ definiert (`epsL`, `nuL`, `WLam`, `sigL`). (22) ist `ell_eq`.

### Ziel 3: Sättigung und Ratio-Invarianz, Abschnitt `Fixed`

| Name | Zeile | Inhalt |
|---|---|---|
| `pair_in_U` | 1011 | bei ν = 0: u_λ(h), w_λ(h) ∈ U und b₀u_λ(h) − w_λ(h) = c_λψ(h) |
| `pair_saturation` | 1104 | bei ν = 0, u = 2, B + R = 4: Paarbild = U², c_λ·ψ(H) = U + b₀U, dim (U + b₀U) = B, a_b = R |
| `ratio_invariant` | 1155 | (10): U + b₀U ist invariant unter r_c = c_μ/c_λ |
| `support_W` | 1180 | (11): supp(h|_Ω) ⊆ supp U für h ∈ W |
| `mix_mem_U` | 1220 | (7) in der Form a_λ·u_μ(h) − … ∈ U |
| `uOnH_ratio` | 1269 | (13): bei a_b = 0 und r_c-invariantem U gilt u_μ = r_c·u_λ |
| `ell_invariant` | 1302 | Hilfssatz zu (14) |
| `pencil_kernel` | 1325 | §2.2, erster Schritt: ist U nicht r_c-invariant, so hat M_λ einen Kernvektor ≠ 0 |

### Ziel 4 und 5: Stützlemmata und Einzelausschlüsse (Namensraum `YangBounds.Slope.Brent`, zweiter Block)

| Name | Zeile | Inhalt |
|---|---|---|
| `exists_interp` | 1813 | Interpolation auf endlich vielen Punkten |
| `polyAt_mul_mem`, `mul_mem_of_interp` | 1830, 1855 | aus a-Invarianz folgt Invarianz unter jeder Funktion von a |
| `card_values_le`, `card_pairs_le` | 1870, 1907 | Wertezählung |
| `L2_ratio_const` | 1960 | L2, zweiter Teil (Form (9), Charakteristik 2): c′/c ist konstant auf den Nullstellen von f |
| `exists_interp_deg` | 1990 | Interpolation mit Gradschranke |
| `L3_interp` | 2017 | L3, Interpolationsteil: a_λ-Invarianz ⇒ b_i-Invarianz (unter `FiberProp`, trennendes λ) |
| `ratio_invariant_branch_false` | 2042 | §2.1 ausgeschlossen |
| `common_kernel_false` | 2140 | §2.3 ausgeschlossen |
| `image_line_false` | 2227 | §2.4 ausgeschlossen |

**übernommen (Quelle)** — Hypothesen der drei Ausschlüsse (wörtlich in der Datei): `Moves alg M`, `Scaled M`, bei §2.3/§2.4 zusätzlich `FiberProp M` und eine Richtung λ, die die a-Punkte von Ω trennt. Ferner c_λ ≠ 0 auf Ω, ν_λ = 0 (`∀ h, onSet Y (uOnH λ h) = 0`), u = 2, B + R_λ = 4, a_b = 0 und ein h ∈ W mit h ≠ 0. §2.1 verlangt dazu eine zweite, unabhängige Richtung μ mit denselben Eigenschaften und die r_c-Invarianz von U. §2.3 verlangt 0 ≠ f ∈ U mit a₁f, a₂f ∈ U. §2.4 verlangt eine unabhängige Richtung μ und dim UP₁ ≤ 3.

**hergeleitet (Prosa)** — Der Beweis von `image_line_false` folgt §2.4. (i) U ist nicht a_λ-invariant (sonst b₀U ⊆ U nach `L3_interp`, gegen a_b = 0). (ii) Es gibt f im Kern von x ↦ a_λx + U. (iii) U = span(f, af). (iv) a²f ∉ U. (v) UP₁ = span(f, af, a²f). Danach P, Q aus (17) und die Fallteilung nach der Zahl N der a-Werte auf supp f: Für N ≤ 3 liegt b₀U in span(f, af, a²f) (`exists_interp_deg`), dann ist dim (U + b₀U) ≤ 3 < 4. Für N ≥ 4 verschwindet XP − Q, also ist deg P ≤ 1, und `support_line` (L1) liefert mit (11) den Widerspruch.

## Wo es hängt

**offen** — Der Ausschluss von B = 4 ist als Ganzes nicht zusammengesetzt. Die drei Einzelausschlüsse stehen. Es fehlen diese Glieder:

1. **Zweig-Hypothesen aus den Budgets.** Bei B = 4 im Profil von C16 sind ν_λ = 0, u = 2, R_λ = 0 (also B + R = 4) und a_b = 0 für eine gute Richtung herzuleiten, aus (4) von Paket 14 und den Budgets oben. Die Bausteine sind da (`c16_integer_filter` und die Ungleichungen aus Ziel 2). Es fehlen die Budgets q_Y ≤ min(ℓ, 4ν + h*) und die Grassmann-Ungleichungen mit p, und damit die Kopplung der Lean-Größen an die ganzzahlige Liste.
2. **Gute Richtungen.** Die Ausschlüsse brauchen eine oder zwei unabhängige Richtungen mit c ≠ 0 auf Ω, ν = 0 und Trennung der a-Punkte. Dass es über F = RatFunc k unendlich viele solcher Richtungen gibt (endlich viele schlechte Richtungen sind zu meiden), ist nicht formalisiert. `exists_good_direction` aus Paket 15 liefert nur eine Richtung mit den Eigenschaften von dort.
3. **§2.2, zweiter Schritt.** `pencil_kernel` gibt für jede gute Richtung einen Kernvektor von M_λ. Daraus „das ganze Büschel λ₁M₁ + λ₂M₂ hat Rang ≤ 1“ zu schließen, braucht die 2×2-Minoren als Polynome in (λ₁, λ₂) und deren Verschwinden auf unendlich vielen Richtungen. Das fehlt. Die Normalform `pencil_rank_one` (erste Fassung) ist vorhanden. Ihre Ausgabe ist aber noch nicht an die Eingaben von `common_kernel_false` (f mit fP₁ ⊆ U) und `image_line_false` (dim UP₁ ≤ 3) angeschlossen.
4. **§3 (Charakteristik ≠ 2).** Der Gradientensatz (§3.1) und der Abschluss der vier Wachstumszweige sind nicht begonnen.
5. **Zusammenbau.** Die Zählung über m = 16 bis zu `MatMulRank.tensorRank` mit `sixteen_short_profile` (Paket 15) ist nicht begonnen.

**offen** — Ziel 5 (§4, §5 in Charakteristik 2) ist über `L2_ratio_const` und `L3_interp` hinaus nicht begonnen.

**hergeleitet (Prosa)** — Keiner dieser Schritte ist an einem Prosa-Schritt gescheitert, der sich als falsch erwiesen hätte. Sie blieben aus Zeitgründen offen. Zwei Präzisierungen zur Prosa: (a) Die Schranke (25) folgt schon aus der Koszul-Abzählung zusammen mit (7) und gilt dann für w = 0 und w = 1 zugleich. (b) Die Ausschlüsse §2.1, §2.3 und §2.4 brauchen W ≠ 0 nur in der Form eines h ∈ V₀ mit h ≠ 0. Die Sätze nehmen die Zweig-Hypothesen ausdrücklich an und leiten sie nicht her.

## Build

**übernommen (Quelle)** — Gleiches Vorgehen wie oben: Die 17 Abhängigkeiten (Liste wie oben) und `SlopeSixteen.lean` wurden vorübergehend nach `lean/YangBounds/` kopiert. Die Build-Produkte von `SlopeSixteen` wurden gelöscht, danach liefen:

```text
$ cd lean && timeout 1800 lake build YangBounds.SlopeSixteen
ℹ [5388/5389] Built YangBounds.SlopeSixteen (16s)
Build completed successfully (5389 jobs).
(Exit 0, 19 s Wandzeit; alle anderen Module „Replayed“)

$ timeout 900 lake env lean YangBounds/SlopeSixteen.lean
(Exit 0; keine Warnung, kein Fehler; 56 Zeilen „depends on axioms“)
```

**übernommen (Quelle)** — Die Warnungen im `lake build`-Protokoll stammen alle aus wiederabgespielten Modulen unter `lean/` (`Basic`, `FamBasics`, `K327*`, `S4BedingterAusschluss`, `YangN3Teil1–3`, `YangN4Haupt`). Keine stammt aus `SlopeSixteen.lean`.

**übernommen (Quelle)** — `grep -n 'sorry\|admit\|native_decide\|^axiom\|opaque'` auf die neue Datei findet nichts.

## Axiome

**übernommen (Quelle)** — Alle 56 `#print axioms`-Zeilen der Datei melden genau `[propext, Classical.choice, Quot.sound]`. Neu dazugekommen sind die Zeilen für `finrank_HP2_add_le`, `c16_HP2_le`, `c16_B_ne_two`, `aU_le_d`, `uDim_le_aU_add_q`, `uDim_le_d_add_q`, `aB_le_aU`, `finrank_U_sup_bU`, `brent_sum_top`, `ell_eq`, `brentU_Y_mem`, `nu_le_ell`, `d_sub_aU_le_ell`, `eps_le_nu_add_u`, `sig_le_u`, `bE_le_U_sup_bU`, `rE_le_aB`, `pair_saturation`, `ratio_invariant`, `support_W`, `mix_mem_U`, `uOnH_ratio`, `ell_invariant`, `pencil_kernel`, `exists_interp`, `exists_interp_deg`, `polyAt_mul_mem`, `mul_mem_of_interp`, `card_values_le`, `card_pairs_le`, `L2_ratio_const`, `L3_interp`, `ratio_invariant_branch_false`, `common_kernel_false` und `image_line_false`.

## Probe über ZMod 2

**übernommen (Quelle)** — Die Probe `lean/MatMulRank/Char2Check16.lean` wurde um `#check`-Zeilen für die neuen Sätze erweitert und lief mit Exit 0, ohne Fehler: `finrank_HP2_add_le`, `c16_HP2_le`, `c16_B_ne_two` (k := ZMod 2), `aU_le_d`, `uDim_le_d_add_q`, `ell_eq`, `nu_le_ell`, `d_sub_aU_le_ell`, `pair_saturation`, `ratio_invariant`, `support_W`, `uOnH_ratio`, `pencil_kernel`, `L2_ratio_const`, `L3_interp` (K := ZMod 2), `ratio_invariant_branch_false`, `common_kernel_false`, `image_line_false` (k := ZMod 2). Danach wurde die Probe wieder gelöscht. SHA-256 der Probe: `1902a5cb0f25fd717a3848ca0bbeafdabdaaf99c7a9e00472aae5b2ed63eb35f`.

## Aussagen-Abgleich

**offen** — Entfällt, weil kein Hauptsatz erreicht ist (siehe „Wo es hängt“).

## Aufräumen

**übernommen (Quelle)** — Jede der 17 Kopien wurde vor dem Löschen mit `cmp` mit ihrer Vorlage verglichen (keine Abweichung). Danach wurden sie und `lean/YangBounds/SlopeSixteen.lean` entfernt. `git status` zeigt nur Änderungen unter `erkundung/steigung-150-31/lean/paket-16/`.

## Prüfsummen (SHA-256)

```text
8bfe883f07c8b4bd5b2467177bc0a04f2011e70668249e0a15ea136f8a8c9eab  erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean
f8f60ff377cdbe02d8dc17c4ce727c8b9f4bcda414016c753902c82aef841fbb  erkundung/char2-allgemein/auftrag-lean-c16.md
9adcdcab248c234c41018ad31be3d27968931d527e05a3d1fc6dd9c4351c3ef4  erkundung/char2-allgemein/chatgpt-c16.md
```

**übernommen (Quelle)** — Die Prüfsummen der Vorlagen und Werkzeugdateien sind unverändert (siehe oben).

## Verbrauch (Folgeauftrag)

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Zwei der drei erlaubten Blöcke wurden genutzt: der erste von 09:11 bis 09:41 UTC, der zweite ab 09:41 UTC bis zum Abschluss vor 10:05 UTC. Zu Beginn des ersten Blocks wurde der Container neu gestartet. Lean hing danach im Lesen der .olean-Dateien, bis diese vorab eingelesen waren. Ein einzelner Lean-Lauf dauerte höchstens wenige Minuten.

---

# Nachtrag: dritter Block (gleicher Zweig, gleicher Pull Request)

**übernommen (Quelle)** — Auftrag von Justus für den dritten Block, in dieser Reihenfolge: (1) die Annahmen der Ausschlüsse §2.1, §2.3, §2.4 (ν = 0, u = 2, B + R = 4, a_b = 0) aus den Budgets und (4) von Paket 14 herleiten oder genau benennen, welche Ungleichung fehlt. (2) §2.2, zweiter Schritt, über die 2×2-Minoren, wobei mehr Richtungen als der Grad der Minoren genügen. (3) §3 und Zusammenbau bis 24·16 + 7 ≤ 5·R(⟨3,2,16⟩) für Körper mit 2 ≠ 0, dazu Challenge, Solution und Aussagen-Abgleich. Charakteristik 2 nicht anfangen.

**übernommen (Quelle)** — Die Datei ist wieder nur ergänzt worden. Durch die Einfügungen haben sich die Zeilen ab 1798 verschoben. Die Zeilenangaben dieses Nachtrags gelten für die neue Fassung (Prüfsumme unten). Neue Zeilen der Sätze aus dem ersten Nachtrag, soweit verschoben: `exists_interp` 1854, `polyAt_mul_mem` 1871, `mul_mem_of_interp` 1896, `card_values_le` 1911, `card_pairs_le` 1948, `L2_ratio_const` 2001, `exists_interp_deg` 2031, `L3_interp` 2194, `ratio_invariant_branch_false` 2219, `common_kernel_false` 2317, `image_line_false` 2404. Die Sätze bis Zeile 1797 stehen unverändert an ihrer Stelle.

## Ergebnis in Kürze

**übernommen (Quelle)** — Punkt 1 ist für den Zweig B = 4 erreicht, und zwar ohne fehlende Ungleichung (`c16_B4_hypotheses`). Punkt 2 ist als allgemeiner Satz über Multiplikationsbüschel erreicht (`pencil_minor`, `pencil_kernel_all`). Er ist noch nicht mit den Ausschlüssen zu einem Satz „B ≠ 4“ verbunden. Punkt 3 ist **nicht** begonnen. Der Hauptsatz für Körper mit 2 ≠ 0 fehlt weiter, deshalb gibt es weiter keine Challenge- und Solution-Dateien und keinen Aussagen-Abgleich. Die Datei enthält kein `sorry`.

## Neue Sätze (Datei `SlopeSixteen.lean`, Zeile)

| Name | Zeile | Inhalt |
|---|---|---|
| `c16_B4_hypotheses` | 1798 | g = 0, d = 1, B = 4, c_λ ≠ 0 auf Ω ⇒ ν_λ = 0 (als `∀ h, onSet Y (uOnH λ h) = 0`), u = 2, B + R_λ = 4, a_b = 0 |
| `minor_eq_zero_of_not_li` | 2050 | zwei abhängige Vektoren haben unter je zwei Linearformen verschwindenden 2×2-Minor |
| `pencil_minor` | 2072 | ist das Paar (a₁ + t b₁, a₂ + t b₂) für drei verschiedene t abhängig, so ist (x a₁ + y b₁, x a₂ + y b₂) für alle x, y abhängig |
| `pencil_kernel_all` | 2131 | dim U = 2: hat y ↦ (a₁ + t a₂)y + U für drei verschiedene t einen Kernvektor ≠ 0, so hat jedes Glied x a₁ + z a₂ einen |

## Punkt 1: Annahmen der Ausschlüsse aus den Budgets

**hergeleitet (Prosa)** — Für B = 4 und g = 0, d = 1 genügen diese Ungleichungen, alle schon in Lean: B + R ≤ ε + σ (`rank_directional_H_eq` und `finrank_pair_eq'`), ε ≤ g + 2d (`moving_direction_bound`), σ ≤ g + 2d (`sigma_bound`), σ ≤ u (`sig_le_u`), q ≤ g + d (`omega_projection_bound_of_dir`), u ≤ d + q (`uDim_le_d_add_q`), ν ≤ ℓ = g + d + q − u (`nu_le_ell`, `ell_eq`) und (22) (`bE_le_U_sup_bU`, `finrank_U_sup_bU`). Die Kette lautet: 4 + R ≤ ε + σ ≤ 4 ergibt R = 0 und σ = 2. Mit σ ≤ u ≤ 1 + q ≤ 2 folgt u = 2 und q = 1. Dann gilt ν ≤ 1 + 1 − 2 = 0. Mit ν = 0 gibt (22) 4 ≤ 2u − a_b = 4 − a_b, also a_b = 0.

**hergeleitet (Prosa)** — Gebraucht werden weder die Kernabrechnung (16) noch t noch η. Aus (4) von Paket 14 wird nur B + R ≤ ε + σ verwendet. Für den Zweig B = 4 **fehlt keine Ungleichung**. Nicht in Lean sind dagegen drei Voraussetzungen von `c16_integer_filter`: ν + σ ≤ g + 2d, die Folgerung „R = 1 und a_U = 0 ⇒ ν ≥ 1“ und die Grassmann-Ungleichungen mit p. Diese drei braucht nur der Zweig B = 3, nicht B = 4.

**offen** — Die übrigen Voraussetzungen der Ausschlüsse sind nicht aus dem Profil hergeleitet:
- **Fasereigenschaft:** `FiberProp M` liefert für das bewegte Verfahren voraussichtlich die Reduktion von Paket 15 (`moving_fiberProp`, eingebunden in `SlopeFifteen.lean` ab Zeile 1372). Angeschlossen ist sie hier nicht.
- **Trennende Richtung:** Eine Richtung, die die a-Punkte von Ω trennt, ist nicht hergeleitet.
- **W ≠ 0:** Das ist aus s = 3 sofort klar, aber nicht als Satz eingebunden.

## Punkt 2: §2.2 über die Minoren

**hergeleitet (Prosa)** — `pencil_minor` folgt dem Hinweis im Auftrag. Sind die beiden Bildvektoren für (x, y) unabhängig, so gibt es zwei Linearformen mit Minor 1 (Basis des Spanns, Fortsetzung mit `LinearMap.exists_extend`). Unter diesen Formen ist der Minor von (a₁ + t b₁, a₂ + t b₂) ein Polynom vom Grad ≤ 2 in t. Er verschwindet an drei verschiedenen Stellen und ist daher null (direkt über die Differenzen, ohne Polynomring). Dann ist auch x²c₀ + xy c₁ + y²c₂ = 0, ein Widerspruch zum Minor 1. `pencil_kernel_all` überträgt das auf y ↦ a y + U mit einer Basis von U (dim U = 2). Das gilt über jedem Körper. Drei Richtungen genügen.

**offen** — Es fehlt der Anschluss an das Verfahren, genau diese Glieder:
1. **Drei gute Richtungen:** drei Werte t mit c_{(1,t)} ≠ 0 auf Ω, für die zusammen mit einer unabhängigen Richtung μ die Voraussetzungen von `pencil_kernel` gelten. Nach `c16_B4_hypotheses` sind ν = 0, u = 2, B + R = 4 und a_b = 0 für jede solche Richtung erfüllt. Es fehlt nur die Zählung, dass auf Ω je Punkt höchstens ein t ausfällt, und dass `Scaled` dabei c₁ = c₂ = 0 an einem Punkt von Ω ausschließt.
2. **Fallunterscheidung von §2:** entweder ist U für ein unabhängiges Paar r_c-invariant (dann `ratio_invariant_branch_false`), oder für keines (dann liefert `pencil_kernel` für jede der drei Richtungen einen Kernvektor). Sie ist nicht als Satz geschrieben.
3. **Vom Kernvektor zum Rang:** Aus „jedes Glied hat einen Kernvektor ≠ 0“ folgt mit dim U = 2 der Rang ≤ 1 für M₁, M₂ und M₁ + M₂ (Rang-Defekt). Das ist die Eingabe von `pencil_rank_one` (Zeile 48). Ihre zwei Ausgänge sind noch an die Ausschlüsse anzuschließen: ein gemeinsamer Kernvektor f ergibt a₁f, a₂f ∈ U (`common_kernel_false`), eine gemeinsame Bildgerade ergibt dim UP₁ ≤ dim U + 1 = 3 (`image_line_false`).

## Punkt 3

**offen** — §3 (Gradientensatz, Abschluss der Wachstumszweige in Charakteristik ≠ 2) und der Zusammenbau bis 24·16 + 7 ≤ 5·R(⟨3,2,16⟩) sind nicht begonnen. Darum gibt es weiter keine Challenge, keine Solution und keinen Aussagen-Abgleich. Charakteristik 2 wurde wie verlangt nicht angefangen.

## Build, Axiome, Probe

**übernommen (Quelle)** — Gleiches Vorgehen wie oben, Build-Produkte von `SlopeSixteen` vorher gelöscht:

```text
$ cd lean && timeout 1800 lake build YangBounds.SlopeSixteen
ℹ [5388/5389] Built YangBounds.SlopeSixteen (17s)
Build completed successfully (5389 jobs).
(Exit 0, 20 s Wandzeit; keine Warnung aus SlopeSixteen.lean)

$ timeout 900 lake env lean YangBounds/SlopeSixteen.lean
(Exit 0; keine Warnung, kein Fehler; 59 Zeilen „depends on axioms“, alle genau [propext, Classical.choice, Quot.sound])
```

**übernommen (Quelle)** — Neue `#print axioms`-Zeilen: `c16_B4_hypotheses`, `pencil_minor`, `pencil_kernel_all`. `minor_eq_zero_of_not_li` geht in `pencil_minor` ein. `grep -n 'sorry\|admit\|native_decide\|^axiom\|opaque'` findet nichts.

**übernommen (Quelle)** — Probe `lean/MatMulRank/Char2Check16.lean`: alle `#check`-Zeilen des ersten Nachtrags und dazu `c16_B4_hypotheses (k := ZMod 2)`, `pencil_minor (K := ZMod 2)`, `pencil_kernel_all (K := ZMod 2)`. Exit 0, kein Fehler, danach gelöscht. SHA-256 der Probe: `0870ab1dff05ec8141dbc582e810ef5194ff40ac506493c37fbdcc8b8e33487e`.

**übernommen (Quelle)** — Die 17 Kopien und `lean/YangBounds/SlopeSixteen.lean` wurden nach `cmp`-Vergleich mit den Vorlagen entfernt. `git status` zeigt nur Änderungen unter `erkundung/steigung-150-31/lean/paket-16/`.

## Prüfsummen (SHA-256)

```text
ec8b69c21ca4ce8707e24a7ac73ef8c8567c174c3f6b9c7259e6669e96a7f7c2  erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean
f8f60ff377cdbe02d8dc17c4ce727c8b9f4bcda414016c753902c82aef841fbb  erkundung/char2-allgemein/auftrag-lean-c16.md
9adcdcab248c234c41018ad31be3d27968931d527e05a3d1fc6dd9c4351c3ef4  erkundung/char2-allgemein/chatgpt-c16.md
```

## Verbrauch (dritter Block)

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Ein Block, von 10:09 UTC bis zum Abschluss vor 10:25 UTC. Jeder Lean-Lauf dauerte unter einer Minute.

---

# Nachtrag: vierte Folge (bis zu drei Blöcke, gleicher Zweig, gleicher Pull Request)

**übernommen (Quelle)** — Auftrag von Justus, in dieser Reihenfolge: (1) Satz „B ≠ 4“ mit drei guten Richtungen, Fallunterscheidung aus §2, Rang ≤ 1 aus den Kernvektoren, Anschluss von `pencil_rank_one` an `common_kernel_false` und `image_line_false`, Fasereigenschaft über `moving_fiberProp`, trennende Richtung und W ≠ 0. (2) Zweig B = 3: die drei fehlenden Ungleichungen, dann B ≠ 3. (3) §3 und Zusammenbau bis 24·16 + 7 ≤ 5·R(⟨3,2,16⟩) für Körper mit 2 ≠ 0, Challenge/Solution und Aussagen-Abgleich. Charakteristik 2 nicht anfangen. Nach jedem erreichten Punkt committen und pushen. Beginn 10:35 UTC.

## Punkt 1: B ≠ 4 (Stand des ersten Commits dieser Folge)

**übernommen (Quelle)** — Zeilen in `SlopeSixteen.lean` in der Fassung mit SHA-256 `bfef5f4b2fa362f12570ae13fa61176b230695284b88ee2f7db1b143205d86c8`. Die Einfügungen verschieben die Zeilen ab 2186 gegenüber dem dritten Nachtrag.

| Name | Zeile | Inhalt |
|---|---|---|
| `mulQ`, `mulQ_apply` | 2186, 2189 | M_a : U → V/U, y ↦ a y + U |
| `rank_le_one_of_ker` | 2193 | dim U = 2 und ein Kernvektor ≠ 0 ⇒ Rang ≤ 1 |
| `indep_dir` | 2202 | (1, t), (1, t′) mit t ≠ t′ sind unabhängig |
| `exists_bad_c` | 2680 | endliche Ausnahmemenge: außerhalb ist c_{(1,t)} ≠ 0 auf ganz Ω (je Punkt von Ω höchstens ein t, `Scaled` schließt c₁ = c₂ = 0 auf Ω aus) |
| `exists_bad_sep` | 2697 | endliche Ausnahmemenge: außerhalb trennt (1, t) die a-Punkte von Ω (je Paar verschiedener Punkte höchstens ein t) |
| `c16_B_ne_four` | 2718 | `Moves alg M`, `Scaled M`, `FiberProp M`, g = 0, d = 1, s = 3 ⇒ B ≠ 4 |
| `c16_B_ne_four_of_alg` | 2825 | dasselbe mit `Scaled alg`, `FiberProp alg` statt `FiberProp M` (über `moving_fiberProp`) |

**hergeleitet (Prosa)** — Gang von `c16_B_ne_four`:
- **W ≠ 0:** aus s = 3 gibt es h ∈ V₀ mit h ≠ 0.
- **Drei Richtungen:** Weil RatFunc k unendlich ist, liegt eine Menge T von drei Werten außerhalb beider Ausnahmemengen. Jedes t ∈ T ist gut und trennend. `c16_B4_hypotheses` gibt für jedes solche t: ν = 0, u = 2, B + R = 4, a_b = 0.
- **Fall §2.1:** Ist U für ein Paar t ≠ t′ aus T r_c-invariant, greift `ratio_invariant_branch_false`.
- **Andernfalls:** Für jedes t ∈ T gibt es ein x ∈ U mit r_c x ∉ U, mit einem t′ ∈ T, t′ ≠ t. `pencil_kernel` liefert dann einen Kernvektor von M_{(1,t)}, `pencil_kernel_all` einen für jedes Glied. `rank_le_one_of_ker` gibt Rang ≤ 1 für M₁, M₂ und M₁ + M₂, und `pencil_rank_one` teilt in zwei Fälle. Gemeinsamer Kernvektor f: a₁f, a₂f ∈ U, dann `common_kernel_false`. Gemeinsame Bildgerade: (UP₁)/U liegt in Bild M₁ + Bild M₂, also dim UP₁ ≤ 2 + 1 = 3 (`finrank_map_mkQ_add`), dann `image_line_false`.

**hergeleitet (Prosa)** — Damit ist B = 4 im Profil von C16 in jeder Charakteristik ausgeschlossen, unter `FiberProp` (über `moving_fiberProp` aus `FiberProp alg`). Gebraucht wird keine Annahme über die Charakteristik. `#print axioms` meldet für beide Sätze genau `[propext, Classical.choice, Quot.sound]`. Die Datei kompiliert mit `lake env lean` ohne Warnung und ohne Fehler. Der vollständige Build folgt am Ende dieser Folge.

## Punkt 2: Zweig B = 3 (Stand des zweiten Commits dieser Folge)

**übernommen (Quelle)** — Zeilen in der Fassung mit SHA-256 `38b8941cede866d52b172b959ba1c3b96c6f6b436c648829bd5af2e9b75e6f65`. Die Sätze aus Punkt 1 stehen jetzt bei `c16_B_ne_four` 2784 und `c16_B_ne_four_of_alg` 2891.

| Name | Zeile | Inhalt |
|---|---|---|
| `qY_le_ell` | 1836 | (21): q_Y ≤ ℓ, weil jeder erste Brent-Fehler auf Y in M_Y liegt (`brentU_Y_mem`) |
| `c16_B3_branch` | 1845 | 2 ≠ 0, g = 0, d = 1, n = 7, s = 3, B = 3 ⇒ es gibt eine gute Richtung λ mit w = 1, R_λ = 1, dim HP₂ = 21, dim EE = 1, q_Y = 0, ν_λ = 0, u = 2, a_b = 1 |

**hergeleitet (Prosa)** — Der Weg weicht vom Auftrag ab. Die drei im zweiten Nachtrag genannten Ungleichungen braucht man in Charakteristik ≠ 2 gar nicht. Gebraucht werden:
- das alte quadratische Budget (5) mit δ_T = 0, in Lean schon vorhanden als `quadratic_dimension_budget` (Paket 4, mit 2 ≠ 0): 6(n − B) ≤ dim HP₂ + q_Y + 3·dim EE;
- dim HP₂ ≤ 18 + 3w mit w ≤ 1 (`c16_HP2_le`);
- dim EE ≤ d (`finrank_EE_le_d`) und dim EE ≤ 2R (`rank_EE_le`);
- q_Y ≤ ℓ (neu);
- die Budgets aus Punkt 1 des dritten Nachtrags.

Die Rechnung: Bei B = 3 gilt 3 + R ≤ ε + σ ≤ 4, also σ ≥ 1, u ≥ 1, ℓ = 1 + q − u ≤ 1 und q_Y ≤ 1. Mit 24 ≤ dim HP₂ + q_Y + 3·dim EE ergibt sich:
- R = 0 gibt EE = 0 und 24 ≤ 21 + 1, unmöglich.
- R = 1 und w = 0 gibt 24 ≤ 18 + 1 + 3, unmöglich.
- Es bleibt w = 1, R = 1. Dann gilt ε = σ = 2, u = 2, q = 1, ℓ = 0, ν = q_Y = 0, dim EE = 1 und dim HP₂ = 21. Aus (22) folgt a_b = 1.

Das ist genau der Wachstumszweig (1, 3, 1, 21) aus §3 von `chatgpt-c16.md`. Die anderen drei Wachstumszweige dort haben B = 4 und fallen nach Punkt 1.

**offen** — Nicht hergeleitet sind ν + σ ≤ g + 2d, „R = 1 und a_U = 0 ⇒ ν ≥ 1“ und die Ungleichungen mit p. Für Charakteristik ≠ 2 sind sie nach der Rechnung oben überflüssig. Sie gehören zum Filter für Charakteristik 2, der hier nicht begonnen wird. Der Satz B ≠ 3 selbst ist mit dem Restzweig (1, 3, 1, 21) identisch mit §3.1, also Punkt 3.

## Punkt 3: §3.1 und Zusammenbau (Stand am Ende dieser Folge)

**übernommen (Quelle)** — Endgültige Zeilen in der Fassung mit SHA-256 `6f80c11b86b2676af7cf64c6ef763e33fa292d22b2482dcd79d13e230176a16c`: `c16_B4_hypotheses` 1798, `qY_le_ell` 1836, `c16_B3_branch` 1845, `EE_relation` 1904, `mulQ` 2307, `rank_le_one_of_ker` 2314, `indep_dir` 2323, `exists_bad_c` 2801, `exists_bad_sep` 2818, `c16_B_ne_four` 2839, `c16_B_ne_four_of_alg` 2946.

| Name | Zeile | Inhalt |
|---|---|---|
| `EE_relation` | 1904 | (18) in elementarer Form: Haben beide Koordinatenrichtungen ν = 0 und gilt dim EE = 1, so gibt es 0 ≠ f ∈ EE und (α, β) ≠ (0, 0) mit β·a₁f − α·a₂f ∈ U |

**offen** — Der Hauptsatz 24·16 + 7 ≤ 5·R(⟨3,2,16⟩) für Körper mit 2 ≠ 0 ist **nicht** erreicht. Deshalb gibt es weiter keine Challenge- und Solution-Dateien und keinen Aussagen-Abgleich. Es hängt am Restzweig (w, B, R, dim HP₂) = (1, 3, 1, 21) aus `c16_B3_branch`, also an §3.1 von `chatgpt-c16.md`. Von dessen Gliedern stehen (18) (`EE_relation`), die Dreieckskopplung (20) als Identität auf Ω (`triangle_coupling`, erster Teil dieses Pakets) und die injektive Auswertung von h₀P₃ (`degree_three_independent`, Paket 15). Es fehlen in dieser Reihenfolge:
1. **(20) global und (21):** (20) auf ganz V (auf Y beide Seiten null) und die Schranke rk G ≤ 1 für die Gradientenabbildung G : K₂(E) → J³₀. Gebraucht werden dazu Z ∩ U = 0, u_Brent(j) ∈ U und die Injektivität von Θ auf J³₀. Die letzte liegt als `syzygy_zero_of_Theta_mem` (Paket 15) vor, angeschlossen ist sie nicht.
2. **Block h₀P₂:** Für 0 ≠ h₀ ∈ I ist h₀P₂ ⊆ H sechsdimensional (`quadSpan_le_H`, Paket 15). Daraus folgt dim(E ∩ h₀P₂) ≥ 3 (dim E = 4, dim H = 7). Die Koszul-Relation zweier Quadriken Q, Q′ in diesem Schnitt liegt in K₂(E), und ihr Gradientenbild ist h₀(Q∂ᵢQ′ − Q′∂ᵢQ)(a), wie in (22). Das ist nicht formalisiert.
3. **Gradientensatz:** Gilt Q∂ᵢQ′ = Q′∂ᵢQ für i = 0, 1, 2 bei 2 ≠ 0, so sind Q und Q′ abhängig. Die Prosa beweist das über den ggT homogener Polynome. Dafür gibt es in Lean noch nichts. Ein Weg über symmetrische Matrizen (Q = xᵀAx, ∇Q = 2Ax) wäre wohl kürzer, ist aber nicht begonnen.
4. **Schluss über ∧²L:** Für ein dreidimensionales L im Schnitt hat die Abbildung ∧²L → J³₀ Rang ≤ 1, also einen Kern der Dimension ≥ 2. Jede alternierende Zweiform in drei Dimensionen ist zerlegbar, und mit 3. folgt der Widerspruch.
5. **Zusammenbau:** Mit `sixteen_short_profile` (Paket 15), `c16_B_ne_two`, `c16_B_ne_four_of_alg`, `c16_restriction` (2 ≤ B ≤ 4) und B ≠ 3 aus 1. bis 4. ergäbe sich der Hauptsatz wie bei m = 15 über `tensorRank_attained`. Für `quadratic_dimension_budget` ist dort 2 ≠ 0 in RatFunc(RatFunc K) zu übertragen.

**hergeleitet (Prosa)** — Keiner dieser Schritte ist an der Prosa gescheitert. Sie blieben aus Zeitgründen offen. Am aufwendigsten sind 2. und 3., weil dort zum ersten Mal Polynome in drei Variablen mit den Auswertungen in V gekoppelt werden müssen.

## Build, Axiome, Probe (Ende dieser Folge)

**übernommen (Quelle)** — Gleiches Vorgehen wie oben, Build-Produkte von `SlopeSixteen` vorher gelöscht:

```text
$ cd lean && timeout 1800 lake build YangBounds.SlopeSixteen
ℹ [5388/5389] Built YangBounds.SlopeSixteen (23s)
Build completed successfully (5389 jobs).
(Exit 0, 33 s Wandzeit; keine Warnung aus SlopeSixteen.lean)

$ timeout 900 lake env lean YangBounds/SlopeSixteen.lean
(Exit 0; keine Warnung, kein Fehler; 64 Zeilen „depends on axioms“, alle genau [propext, Classical.choice, Quot.sound])
```

**übernommen (Quelle)** — `grep -n 'sorry\|admit\|native_decide\|^axiom\|opaque'` findet nichts. Neue `#print axioms`-Zeilen: `qY_le_ell`, `c16_B3_branch`, `EE_relation`, `c16_B_ne_four`, `c16_B_ne_four_of_alg`.

**übernommen (Quelle)** — Probe `lean/MatMulRank/Char2Check16.lean`: alle früheren `#check`-Zeilen und dazu `@c16_B_ne_four`, `@c16_B_ne_four_of_alg`, `@c16_B3_branch`, `@qY_le_ell`, `@EE_relation`, `@exists_bad_c`, `@exists_bad_sep` sowie `c16_B_ne_four (k := ZMod 2)`. Exit 0, kein Fehler, danach gelöscht. SHA-256 der Probe: `19abe1d3700b1ddc8210def2f15c09789703a78b373d364e8063596d73ee58e1`.

**übernommen (Quelle)** — Die 17 Kopien und `lean/YangBounds/SlopeSixteen.lean` wurden nach `cmp`-Vergleich mit den Vorlagen entfernt. `git status` zeigt nur Änderungen unter `erkundung/steigung-150-31/lean/paket-16/`.

## Prüfsummen (SHA-256, Ende dieser Folge)

```text
6f80c11b86b2676af7cf64c6ef763e33fa292d22b2482dcd79d13e230176a16c  erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean
f8f60ff377cdbe02d8dc17c4ce727c8b9f4bcda414016c753902c82aef841fbb  erkundung/char2-allgemein/auftrag-lean-c16.md
9adcdcab248c234c41018ad31be3d27968931d527e05a3d1fc6dd9c4351c3ef4  erkundung/char2-allgemein/chatgpt-c16.md
3aa61ef1c32b65ff442bd3d16ef383aa36c43c7d54bc6e2089e90ec38d28fb46  erkundung/char2-allgemein/chatgpt-restprofile-15-16.md
```

## Regelabweichung

**übernommen (Quelle)** — Der Betreff des zweiten Commits dieser Folge (`e657612`) enthält entgegen der Regel des Auftrags ein Zahlwort. Ohne Force-Push lässt sich das nicht mehr ändern, es bleibt deshalb stehen.

## Verbrauch (diese Folge)

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Ein Block von 10:35 UTC bis zum Abschluss vor 11:00 UTC. Von den erlaubten drei Blöcken wurde nur dieser genutzt. Jeder Lean-Lauf dauerte unter einer Minute.

## Nachtrag zu Punkt 3: Glieder 3 und 4 von §3.1 (zweiter Block dieser Folge)

**übernommen (Quelle)** — Nach dem Commit `6e17330` ging die Arbeit im zweiten erlaubten Block weiter (ab 10:52 UTC). Der Abschnitt „Verbrauch (diese Folge)“ oben ist damit überholt, der neue Stand folgt am Ende. Zeilen in der Fassung mit SHA-256 `618a4b607e91d159a850b3efaf68b14a9a80211cd11ced44f0304722e8000fd7`:

| Name | Zeile | Inhalt |
|---|---|---|
| `quadForm`, `quadDir` | 2336, 2341 | ternäre Quadrik Q(x) mit Koeffizienten in der Monomreihenfolge X₀², X₀X₁, X₀X₂, X₁², X₁X₂, X₂², und ihre Richtungsableitung D_vQ(x) = Σ vᵢ∂ᵢQ(x) |
| `quadForm_line`, `quadDir_line` | 2345, 2350 | Einschränkung auf die Gerade p + s·v |
| `quadForm_eq_zero` | 2356 | verschwindet Q an jedem Punkt, so sind die Koeffizienten null (Auswertung an eᵢ und eᵢ + eⱼ, ohne Annahme an den Körper) |
| `quad_gradient` | 2379 | Gradientensatz (2 ≠ 0): aus Q(x)·D_vQ′(x) = Q′(x)·D_vQ(x) für alle x, v und Q ≠ 0 folgt Q′ = c·Q |
| `quadComm`, `quadComm_comb` | 2417, 2422 | Kommutator κ(Q, Q′); auf Kombinationen dreier Quadriken durch die 2×2-Minoren gegeben |
| `quad_triple_false` | 2435 | (2 ≠ 0) Für drei unabhängige Quadriken erfüllen κ(Q₀,Q₁), κ(Q₀,Q₂), κ(Q₁,Q₂) keine nichttriviale lineare Relation |

**hergeleitet (Prosa)** — Der Gradientensatz wird nicht wie in der Prosa über den ggT bewiesen, sondern über die Einschränkung auf Geraden. Wähle p mit Q(p) ≠ 0 und setze R = Q′ − cQ mit c = Q′(p)/Q(p). Dann gilt R(p) = 0, und die Voraussetzung gilt auch für (Q, R). Auf der Geraden p + s·v ist Q(p+sv)·D_vR(p+sv) − R(p+sv)·D_vQ(p+sv) = Q(p)·D_vR(p) + 2Q(p)·R(v)·s + (…)·s². Auswerten bei s = 0, 1, −1 ergibt D_vR(p) = 0 und 4Q(p)·R(v) = 0. Mit 2 ≠ 0 folgt R(v) = 0 für jedes v, also R = 0. Dieser Weg braucht weder Polynomringe noch Faktorisierung.

**hergeleitet (Prosa)** — `quad_triple_false` ist Glied 4. Jedes Element (α, β, γ) ≠ 0 von ∧² eines dreidimensionalen Raums ist ein Keil a ∧ b unabhängiger Koeffizientenvektoren, mit expliziter Wahl je nach dem ersten von null verschiedenen Eintrag. Der Kommutator der beiden Kombinationen ist dann die gegebene Relation, und `quad_gradient` widerspricht der Unabhängigkeit. Damit fehlen für §3.1 noch die Glieder 1 und 2: die Kopplung, die (21) liefert, und die Übersetzung der Koszul-Relation im Block h₀P₂ in den Kommutator κ, also (22) zusammen mit `degree_three_independent`. Danach fehlt der Zusammenbau (Glied 5).

## Nachtrag zu Punkt 3: Glied 1 von §3.1

**übernommen (Quelle)** — Zeilen in der Fassung, die mit diesem Commit eingecheckt wird (Prüfsumme am Ende der Folge):

| Name | Inhalt |
|---|---|
| `gradV` | j_∇ = (T_x + T_xᵀ)(1, a₁, a₂)ᵀ für sechs Koeffizienten, wie in (19) |
| `theta_grad` | (20) global mit (7): Sei x ∈ K₂(E) (Koeffizienten in E = ker ψ mit Σ quadWeight·x = 0), und beide Koordinatenrichtungen haben ν = 0, dazu q_Y = 0. Dann ist j_∇ ∈ J³₀, und es gibt Zeilenfehler eᵢ ∈ EE ∩ U mit Θ(j_∇) − Σ aᵢeᵢ ∈ U |
| `grad_pair_dependent` | (21) in Zwei-Vektor-Form: Unter denselben Voraussetzungen und dim EE = 1 sind je zwei Gradiententupel j_∇(x), j_∇(y) linear abhängig |

**hergeleitet (Prosa)** — Gang von `theta_grad`:
- **Auf Ω:** `triangle_coupling` mit einer Fortsetzung g von π (`LinearMap.exists_extend`). Für j = T_x·a ∈ J³₀ ist Σ aᵢ g(jᵢ) − Θ(j) = u_Brent(j).
- **Auf Y:** dort gilt c₁ = c₂ = 0, also bᵢ = aᵢb₀ und Θ(j_∇) = b₀·Σ aᵢ(j_∇)ᵢ = 2b₀·Σ quadWeight·x = 0. Die eᵢ und u_Brent(j) verschwinden auf Y, Letzteres wegen q_Y = 0.
- **Zugehörigkeit zu U:** u_Brent(j) liegt in K′ und hat Träger in Ω, also in U.

Gang von `grad_pair_dependent`: Modulo U ist Θ(j_∇(x)) ≡ c₁a₁f + c₂a₂f, mit EE = span f (dim EE = 1). Nach `EE_relation` erfüllen a₁f und a₂f modulo U eine nichttriviale Relation, also gibt es (l₁, l₂) ≠ 0 mit Θ(l₁j_∇(x) + l₂j_∇(y)) ∈ U ⊆ K′. Mit `syzygy_zero_of_Theta_mem` (Paket 15) folgt l₁j_∇(x) + l₂j_∇(y) = 0. Für `theta_grad` ist der Linter für unbenutzte simp-Argumente abgeschaltet (`set_option linter.unusedSimpArgs false in`), weil eine gemeinsame simp-Liste für alle Fälle von `fin_cases` dient.

## Nachtrag zu Punkt 2 und 3: Glied 2 von §3.1, B ≠ 3 und Zusammenbau (dritter Block dieser Folge)

**übernommen (Quelle)** — Der dritte erlaubte Block begann nach dem Commit `070f3e4` um 11:05 UTC. Die Glieder 2 und 5 der Liste oben stehen jetzt ohne `sorry` in Lean, ebenso der Satz B ≠ 3 und der Hauptsatz für Körper mit 2 ≠ 0. Die Liste „Wo es hängt“ im Abschnitt Punkt 3 dieser Folge ist damit für Charakteristik ≠ 2 abgearbeitet. Zeilen in der Fassung mit SHA-256 `938d3004289e91b06d812da8236bbb65033e4a48035a030f8d070d2126cc5c73` (3764 Zeilen):

| Name | Zeile | Inhalt |
|---|---|---|
| `c16_restriction` | 1523 | unverändert: 2 ≤ B ≤ 4 im Profil C16 |
| `c16_B_ne_two` | 1781 | unverändert |
| `c16_B3_branch` | 1845 | unverändert, Restzweig (w, B, R, dim HP₂) = (1, 3, 1, 21) |
| `EE_relation` | 1904 | unverändert |
| `gradV`, `theta_grad`, `grad_pair_dependent` | 1957, 1966, 2105 | unverändert (Glied 1) |
| `quad_triple_false` | 2706 | unverändert (Glieder 3 und 4) |
| `c16_B_ne_four_of_alg` | 3380 | unverändert (Punkt 1) |
| `linE`, `gradLin` | 3397, 3400 | Linearform l·x und die Zeilen der Gradientenmatrix einer Quadrik: ∂ᵢQ(x) = linE (gradLin Q i) x |
| `commCoeff`, `eval_commCoeff` | 3404, 3407 | die Kubik x ↦ κ(Q,Q′)(x, eᵢ) als Koeffizientenvektor in der Reihenfolge von `toP10` (über `lqCoeff`, Paket 15), mit Auswertungsformel |
| `eval_toP10_comb`, `eval_toP10_zero` | 3415, 3422 | Linearität der Auswertung von `toP10` |
| `quadComm_eq` | 3426 | κ(Q,Q′)(x, v) = Σᵢ vᵢ·κ(Q,Q′)(x, eᵢ) |
| `quadP`, `quadP_apply` | 3435, 3438 | für h₀ ∈ I die lineare Abbildung q ↦ Σ_b q_b·(P₂)_b·h₀ nach H (`quad_mul_mem_H`, Paket 15), punktweise h₀(t)·Q(1, a₁(t), a₂(t)) |
| `koszul_false` | 3452 | Glied 2 mit Schluss: Im Zweig ν = 0 (beide Koordinatenrichtungen), q_Y = 0, dim EE = 1, mit 2 ≠ 0, gibt es kein 0 ≠ h₀ ∈ I mit drei unabhängigen Quadriken Q₀, Q₁, Q₂, für die ψ(Qᵢh₀) = 0 gilt |
| `c16_B_ne_three` | 3505 | (2 ≠ 0) Im Profil C16 (g = 0, d = 1, n = 7, s = 3) gilt B ≠ 3 |
| `two_ne_zero_ratFunc₂` | Namensraum `YangBounds`, 3733 | 2 ≠ 0 geht von K auf K(z)(w) über |
| `yang_plus_one_sixteen_algorithm_length` | 3742 | (2 ≠ 0) jeder Algorithmus für ⟨3,2,16⟩ der Länge r erfüllt 24·16 + 7 ≤ 5r |
| `lower_bound_yang_plus_one_sixteen` | 3755 | (2 ≠ 0) 24·16 + 7 ≤ 5·R_K(⟨3,2,16⟩) |

**hergeleitet (Prosa)** — Gang von `koszul_false` (Glied 2 der Liste):
- **Koszul-Tupel:** Für unabhängige Quadriken Qᵢ, Qⱼ mit Qᵢh₀, Qⱼh₀ ∈ E = ker ψ liegt x_b = (Qⱼ)_b·Qᵢh₀ − (Qᵢ)_b·Qⱼh₀ koordinatenweise in E. Punktweise gilt Σ_b quadWeight_b·x_b = h₀·(Qⱼ(p)Qᵢ(p) − Qᵢ(p)Qⱼ(p)) = 0 mit p = (1, a₁, a₂). Also liegt x in K₂(E).
- **Gradiententupel:** Punktweise ist gradV(x)ₐ = h₀·(Qᵢ(p)·∂ₐQⱼ(p) − Qⱼ(p)·∂ₐQᵢ(p)) = h₀·κ(Qᵢ,Qⱼ)(p, eₐ). Das ist (22) für den Block h₀P₂.
- **Kopplung:** `grad_pair_dependent` für die Paare (0,1) und (0,2) gibt (l₁, l₂) ≠ 0 mit l₁·gradV(x₀₁) + l₂·gradV(x₀₂) = 0.
- **Auswertung:** Für jedes a ist das eine Kubik in p, die h₀ längs des Rahmens tötet. `cubic_form_zero` (Paket 15, über `degree_three_independent`) gibt ihre Koeffizienten null. Also gilt l₁·κ(Q₀,Q₁)(x, eₐ) + l₂·κ(Q₀,Q₂)(x, eₐ) = 0 für alle x, und mit `quadComm_eq` für alle (x, v).
- **Schluss:** `quad_triple_false` mit (α, β, γ) = (l₁, l₂, 0) widerspricht der Unabhängigkeit.

**hergeleitet (Prosa)** — Gang von `c16_B_ne_three`. Angenommen ist B = 3. Dann gibt `c16_B3_branch` eine gute Richtung λ mit ν_λ = 0, dazu dim I = 1, dim EE = 1 und q_Y = 0. Die dritte Klausel von `GoodDirection` verlangt rk(Y ∘ u_{eᵢ}) ≤ rk(Y ∘ u_λ) = 0. Deshalb gilt ν = 0 auch für beide Koordinatenrichtungen, wie `theta_grad` es braucht. Wähle 0 ≠ h₀ ∈ I. Das Bild von ψ ∘ `quadP` liegt im Bild von ψ und hat daher Dimension ≤ B = 3. Nach der Rangformel hat der Kern in F⁶ Dimension ≥ 3. Drei Vektoren einer Basis des Kerns (`Module.finBasis`, `Fin.castLE`) liefern die Quadriken für `koszul_false`. Gegenüber Glied 2 der Liste oben genügt also die Schranke dim ker ≥ 6 − B, ohne dim H = 7 und ohne `quadSpan_le_H`.

**hergeleitet (Prosa)** — Zusammenbau (Glied 5), wie bei m = 15. Angenommen ist 5r ≤ 24·16 + 6. Dann liefert `sixteen_short_profile` (Paket 15) einen skalierten Algorithmus mit FiberProp und einen bewegten Rahmen M über K(z)(w) im Profil C16. `c16_restriction` gibt 2 ≤ B ≤ 4. Die Fälle fallen so weg:
- B = 2 durch `c16_B_ne_two`;
- B = 4 durch `c16_B_ne_four_of_alg`, in jeder Charakteristik;
- B = 3 durch `c16_B_ne_three`, mit 2 ≠ 0 in K(z)(w) aus `two_ne_zero_ratFunc₂`.

Die Schranke für R_K folgt über `tensorRank_attained`.

**hergeleitet (Prosa)** — Zu Punkt 2 des Auftrags: Die drei dort genannten Ungleichungen (ν + σ ≤ g + 2d; R = 1 und a_U = 0 ⇒ ν ≥ 1; die Ungleichungen mit p) wurden nicht formalisiert. Der Weg zu B ≠ 3 für 2 ≠ 0 braucht sie nicht. Der Grund steht im Abschnitt Punkt 2 dieser Folge. Sie bleiben **offen** für den Filter in Charakteristik 2, der nach dem Auftrag nicht begonnen wurde.

## Challenge, Solution und Aussagen-Abgleich (dritter Block dieser Folge)

**übernommen (Quelle)** — Neue Dateien in diesem Paket:

| Datei | Inhalt | Zeilen |
|---|---|---|
| `ChallengeYangPlusOneSixteen.lean` | Hauptsatz zu m = 16 mit Voraussetzung `(2 : K) ≠ 0`, mit `sorry` | 57 |
| `SolutionYangPlusOneSixteen.lean` | derselbe Satz, Beweis über `YangBounds.lower_bound_yang_plus_one_sixteen` | 23 |

Die Challenge-Datei ist eine Kopie von `paket-15/ChallengeYangPlusOneFifteen.lean`. Laut `diff` sind nur diese Zeilen geändert:
- die Titelzeile 10;
- die Satzzeilen 50 und 51, mit neuem Namen, der Voraussetzung `(hTwo : (2 : K) ≠ 0)` und 16 statt 15;
- die Zeilen 56 und 57 für `#check` und `#print axioms`.

Der Satz:

```lean
theorem rank_three_two_yang_plus_one_sixteen (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) :
    24 * 16 + 7 ≤ 5 * tensorRank K 3 2 16 := by
```

**übernommen (Quelle)** — Aussagen-Abgleich, wie in Bericht 15:
- **`#check`-Ausgaben:** Aus den getrennten Läufen von Challenge und Solution wurde jeweils die `#check`-Ausgabe samt Fortsetzungszeile herausgeschnitten, mit `sed` vom Satznamen bis vor die Axiomzeile. `cmp` ergab Exitcode 0.
- **Definitionsblock:** Der Block von `-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS` hat 33 Zeilen. Er stimmt in `ChallengeYangPlusOneSixteen.lean` mit `lean/MatMulRank/Challenge.lean` und mit `lean/MatMulRank/Definitions.lean` überein (`cmp`, je Exitcode 0).
- **Prüfsumme:** SHA-256 des Blocks ohne abschließenden Zeilenumbruch: `7403d8085c34213b33f9d9bd588a82d5aa64f251f2281188fb47f7e4035967de`, wie in den Berichten 14 und 15.

Gemeinsame `#check`-Ausgabe:

```
MatMulRank.rank_three_two_yang_plus_one_sixteen.{u} (K : Type u) [Field K] (hTwo : 2 ≠ 0) :
  24 * 16 + 7 ≤ 5 * MatMulRank.tensorRank K 3 2 16
```

Die Ausgabe zeigt `2 ≠ 0` ohne Typangabe. Im Quelltext beider Dateien steht `(2 : K) ≠ 0`.

## Build, Axiome, Probe (Ende des dritten Blocks)

**übernommen (Quelle)** — Kopiert wurde wie in Bericht 15: die 17 Abhängigkeiten nach `lean/YangBounds/`, `SlopeSixteen.lean` nach `lean/YangBounds/`, Challenge und Solution nach `lean/MatMulRank/`.

| Befehl (in `lean/`) | Exitcode | Dauer |
|---|---|---|
| `timeout 1800 lake build YangBounds.SlopeSixteen MatMulRank.SolutionYangPlusOneSixteen` (vorher `.lake/build/{lib/lean,ir}/YangBounds/SlopeSixteen.*` gelöscht) | 0 | 32 s, davon `Built YangBounds.SlopeSixteen (28s)` |
| `lake env lean MatMulRank/ChallengeYangPlusOneSixteen.lean` | 0 | 2,0 s |
| `lake env lean MatMulRank/SolutionYangPlusOneSixteen.lean` | 0 | 2,8 s |

Schluss der Bau-Ausgabe:

```
info: YangBounds/SlopeSixteen.lean:3762:0: 'YangBounds.two_ne_zero_ratFunc₂' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixteen.lean:3763:0: 'YangBounds.yang_plus_one_sixteen_algorithm_length' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixteen.lean:3764:0: 'YangBounds.lower_bound_yang_plus_one_sixteen' depends on axioms: [propext, Classical.choice, Quot.sound]
ℹ [5442/5443] Built MatMulRank.SolutionYangPlusOneSixteen (1.7s)
info: MatMulRank/SolutionYangPlusOneSixteen.lean:22:0: MatMulRank.rank_three_two_yang_plus_one_sixteen.{u} (K : Type u) [Field K] (hTwo : 2 ≠ 0) :
  24 * 16 + 7 ≤ 5 * MatMulRank.tensorRank K 3 2 16
info: MatMulRank/SolutionYangPlusOneSixteen.lean:23:0: 'MatMulRank.rank_three_two_yang_plus_one_sixteen' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (5443 jobs).
```

**übernommen (Quelle)** — Warnungen und Axiome:
- Die Bau-Ausgabe enthält keine Warnung zu `SlopeSixteen.lean` oder zu den neuen MatMulRank-Dateien. Die übrigen Warnungen stammen aus vorhandenen Dateien.
- Die Challenge meldet in Zeile 50 die vorgesehene Warnung `declaration uses 'sorry'`. Ihre Axiomzeile nennt `sorryAx`, wie vorgesehen.
- `SlopeSixteen.lean` hat 73 Zeilen mit `depends on axioms`, alle mit genau `[propext, Classical.choice, Quot.sound]`. Neu sind darunter `koszul_false`, `c16_B_ne_three` und die drei Sätze im Namensraum `YangBounds`.
- In `SlopeSixteen.lean` und `SolutionYangPlusOneSixteen.lean` wurde mit `grep -nE` nach `sorry|admit|native_decide|^axiom|opaque` gesucht. Exitcode 1, keine Treffer.

**übernommen (Quelle)** — Probe über `ZMod 2`. Die Datei `Char2Check16e.lean` ist die Probe `Char2Check16d.lean` aus dem vorigen Stand. Sie importiert zusätzlich `MatMulRank.SolutionYangPlusOneSixteen` und hat diese neuen Zeilen:
- `#check` für `theta_grad`, `grad_pair_dependent`, `quad_gradient (K := ZMod 2)`, `quad_triple_false (K := ZMod 2)`, `koszul_false`, `c16_B_ne_three`, `c16_B_ne_three (k := ZMod 2)`, `yang_plus_one_sixteen_algorithm_length (ZMod 2)` und `lower_bound_yang_plus_one_sixteen (ZMod 2)`;
- `example : ¬ ((2 : ZMod 2) ≠ 0) := by decide`, also ist die Voraussetzung des Hauptsatzes über `ZMod 2` falsch;
- mit `Fact (Nat.Prime 3)` die Anwendung `MatMulRank.rank_three_two_yang_plus_one_sixteen (ZMod 3) (by decide)`.

Der Lauf mit `lake env lean` ergab Exitcode 0 und 410 Ausgabezeilen ohne `error` und ohne `warning`. Die Sätze werden über `ZMod 2` angenommen, verlangen dort aber 2 ≠ 0 im jeweiligen Körper. SHA-256 der Probe: `6fab9414b01c59b18da21c74de90049d5ee7be197972c8c735a32f0d0dfcb130`. Danach wurde sie gelöscht.

## Prüfsummen (SHA-256, Ende des dritten Blocks)

```
938d3004289e91b06d812da8236bbb65033e4a48035a030f8d070d2126cc5c73  erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean
80b9796f508043a86e63fdefa4c8a470847dce2034d1eaf1be18cc49ede830a9  erkundung/steigung-150-31/lean/paket-16/ChallengeYangPlusOneSixteen.lean
ec14ca7caf53285eeb55b79e6382390ac481e1dfbbc32813218d9dcce2cf0885  erkundung/steigung-150-31/lean/paket-16/SolutionYangPlusOneSixteen.lean
66607db89055830218d4fce093498b587723eae650cbed65abfd96b0edc79b23  lean/MatMulRank/Challenge.lean
98eb2347b1c741c3683414fc0eb24547b3e1f6335901cecc1087cdbae656bb44  lean/MatMulRank/Definitions.lean
f6547d4cec1aa7bf25b7a4779d8fad3aeb0e6df8731fb34503ad107c6ab61d3c  lean/MatMulRank/Solution.lean
```

## Aufräumen (Ende des dritten Blocks)

**übernommen (Quelle)** — Die Kopien unter `lean/YangBounds/` und `lean/MatMulRank/` wurden nach dem Abgleich (`cmp`, Exitcode 0) wieder gelöscht. `git status` zeigt unter `lean/` keine Änderung. Charakteristik 2 wurde nicht begonnen.

## Verbrauch (ganze Folge, ersetzt die Angaben oben)

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Drei Blöcke ab 10:35 UTC, der dritte von 11:05 UTC bis zum Abschluss vor 11:30 UTC. Kein Lean-Lauf dauerte länger als eine Minute.

## Regelabweichung (Nachtrag)

**übernommen (Quelle)** — Im Abschnitt „Nachtrag zu Punkt 3: Glieder 3 und 4 von §3.1“ steht im ersten Absatz „hergeleitet (Prosa)“ das Wort „bewiesen“. Gemeint ist der Weg der Prosa zum Gradientensatz, kein Status. Weil der Bericht nur ergänzt wird, bleibt die Stelle stehen.

---

# Nachtrag: Charakteristik 2 (Auftrag `auftrag-lean-c16-char2.md`, gleicher Zweig, gleicher Pull Request)

**übernommen (Quelle)** — Auftrag: `erkundung/char2-allgemein/auftrag-lean-c16-char2.md` (Zweig `claude/auftraege-a9-c16-char2`, inzwischen auf `main`). PR #531 war zu Beginn noch offen, deshalb geht die Arbeit auf `claude/auftrag-lean-c16-22b6od` weiter. Die neuen Sätze stehen in der neuen Datei `SlopeSixteenCharTwo.lean` (Modul `YangBounds.SlopeSixteenCharTwo`, `public import YangBounds.SlopeSixteen`). `SlopeSixteen.lean` und die Challenge-/Solution-Dateien sind nicht geändert. Keine Subagenten, keine Fremdmodelle. Erster Block ab 14:04 UTC.

## Ziel 1: die drei offenen Ungleichungen (Stand des ersten Commits)

**übernommen (Quelle)** — Zeilen in `SlopeSixteenCharTwo.lean` mit SHA-256 `d596d2d1dd9faa697da57bb0a18cb3c5d5291b344ee21803039218a7450c52a6` (308 Zeilen). Alle Sätze gelten über jedem Körper `k` im bewegten Rahmen über `RatFunc k`, ohne Annahme über die Charakteristik.

| Name | Zeile | Inhalt |
|---|---|---|
| `nu_eq_nuL` | 43 | `nu` aus Paket 3 und `nuL` aus Paket 16 sind gleich |
| `nuL_add_sigL_le` | 49 | ν + σ ≤ g + 2d, wenn c_λ ≠ 0 auf Ω |
| `nuL_add_sigL_le_q` | 57 | schärfer, für jede Richtung: ν + σ ≤ g + d + q |
| `rE_le_aU_add_nuL` | 66 | R ≤ a_U + ν für jede Richtung |
| `nu_pos_of_rE_aU` | 86 | R = 1 und a_U = 0 ⇒ ν ≥ 1 |
| `pL` | 92 | p = dim P(b₀W_λ) |
| `sigL_le_d_add_pL` | 100 | σ ≤ d + p |
| `pL_le_qDim` | 108 | p ≤ q |
| `pL_le_sigL` | 112 | p ≤ σ |
| `sigL_sub_pL_le_aU` | 129 | σ − p ≤ a_U |
| `sigL_add_aU_le` | 142 | σ + a_U − u ≤ σ − p |
| `pL_add_aU_le_uDim` | 158 | p ≤ u − a_U |

**hergeleitet (Prosa)** — Zu ν + σ ≤ g + 2d: Die Ungleichung stand schon in Paket 14 als `nu_add_sigma_le` ((12) dort), mit `nu` statt `nuL`. Es fehlte nur die Gleichheit der beiden ν (`LinearMap.range_comp`). Die Voraussetzung c_λ ≠ 0 auf Ω ist nötig, weil der Beweis in Paket 14 P(K^Ω) ⊆ P(c_λV) benutzt. Ohne sie gilt für jede Richtung die schärfere Form ν + σ ≤ ℓ + u = g + d + q (`nu_le_ell`, `sig_le_u`, `ell_eq`).

**hergeleitet (Prosa)** — Zu „R = 1 und a_U = 0 ⇒ ν ≥ 1“: Bewiesen ist die allgemeinere Ungleichung R ≤ a_U + ν. Das Bild u_λ(E) liegt in A (Paket 14, `uOnHE_range_le_A`). Die Einschränkung auf Y hat Rang ≤ ν, ihr Kern liegt in A ∩ K^Ω ⊆ A ∩ U. Keine Voraussetzung über λ, auch nicht c_λ ≠ 0.

**hergeleitet (Prosa)** — Zu den Ungleichungen mit p: W_λ ⊆ S ∩ U (`directional_second_mem`, Paket 13) und die Rangformel für x ↦ P(b₀x). Der Kern auf W_λ liegt in A ∩ U, und A ∩ U liegt im Kern auf U. σ ≤ d + p ist `projected_error_budget'` (Paket 13). Keine fehlende Voraussetzung.

## Ziel 2: Restliste in Charakteristik 2 (Stand des zweiten Commits)

**übernommen (Quelle)** — Zeilen in `SlopeSixteenCharTwo.lean` mit SHA-256 `ddd068ede707d9e7a06fc26406559078dd37918b5b625286264da48817e12531` (705 Zeilen). Die Sätze aus Ziel 1 stehen unverändert an ihren Zeilen.

| Name | Zeile | Inhalt |
|---|---|---|
| `uOnH_lin` | 172 | u_λ = λ₁u₁ + λ₂u₂ auf H |
| `rE_le_EE` | 191 | R ≤ dim EE für jede Richtung |
| `c16_B3_branch_any` | 205 | Profil C16, B = 3, **jede Charakteristik**: es gibt eine gute Richtung λ mit w ≤ 1, t ≤ 1, R ≤ 1, dim HP₂ ≤ 18 + 3w und entweder (ν, R, u, q, σ, ε) = (1, 0, 1, 1, 1, 2) oder ν = 0, (u, q, a_U) = (2, 1, 1), wobei R = 1 die Werte (a_b, ε, σ) = (1, 2, 2) und dim EE = 1 erzwingt |
| `quad_gradient_two` | 324 | Gradientensatz in Charakteristik 2 (unendlicher Körper): aus Q·D_vQ′ = Q′·D_vQ überall und Unabhängigkeit von Q, Q′ folgt D_vQ ≡ 0 |
| `sq_coeff_of_quadDir`, `sqQuad` | 388, 427 | D_vQ ≡ 0 ⇒ keine gemischten Monome; die Quadrat-Ebene span(X₀², X₁², X₂²), Dimension ≤ 3 |
| `sq_of_comm_zero` | 417 | Verschwindender Kommutator zweier unabhängiger Kombinationen ⇒ die erste ist Summe von Quadraten |
| `grad_pair_dependent_le` | 468 | (21) für dim EE ≤ 1 (bei EE = 0 verschwindet jedes Gradiententupel) |
| `koszul_squares` | 495 | Charakteristik 2, ν = 0 in beiden Koordinatenrichtungen, q_Y = 0, dim EE ≤ 1: drei unabhängige Quadriken Q mit ψ(Q·h₀) = 0 (0 ≠ h₀ ∈ I) sind Summen von Quadraten |
| `square_plane` | 588 | dieselben Voraussetzungen und B ≤ 3: ker(Q ↦ ψ(Q·h₀)) = Quadrat-Ebene, also E ∩ h₀P₂ = G₂ = span(h₀, a₁²h₀, a₂²h₀) |
| `c16_B3_square_plane` | 631 | Profil C16, B = 3, Charakteristik 2, gute Richtung mit ν = 0, u = 2, q = 1: E ∩ h₀P₂ = G₂ |

**hergeleitet (Prosa)** — `c16_B3_branch_any` ist die Ganzzahl-Abrechnung von §4.1 der Vorarbeit für B = 3, jetzt mit allen Eingängen aus Lean: (4) aus Paket 14 (`rank_filter`, `finrank_V0_le_T_add_bE`, Paarrang, ε ≤ 2, q ≤ 1), die drei Ungleichungen aus Ziel 1, (21), (22) und dim HP₂ ≤ 18 + 3w. Die Kernabrechnung (16) und der Hub aus Paket 14 werden bei B = 3 nicht gebraucht (B = 2t ist bei ungeradem B unmöglich). Es bleiben sechs Zweige: w ∈ {0, 1} mal {(R, ν) = (0, 1), (0, 0), (1, 0)}.

**hergeleitet (Prosa)** — (30) wird anders als in §4 von `chatgpt-c16.md` hergeleitet. Dort ist (24) aus §4.5 der Vorarbeit übernommen, also über die Nullität δ_T des Dreieckszeugen und das Budget (5) in Charakteristik 2. Beides ist in Lean nicht vorhanden. Stattdessen läuft der Gradientenweg aus §5.1 auch im Zweig R = 0. Bei EE = 0 ist jedes Gradiententupel null, bei dim EE = 1 haben je zwei Rang ≤ 1. Für drei unabhängige Quadriken Q₀, Q₁, Q₂ im Kern geben die drei Paare von Koszul-Tupeln drei Relationen. Jede ist ein verschwindender Kommutator κ(Qᵢ, ·) mit einer unabhängigen Kombination. Damit ist jedes Qᵢ eine Summe von Quadraten, ohne den Keilschluss über ∧²L. Der Gradientensatz selbst wird über Geraden bewiesen: Wähle p mit Q(p) ≠ 0 und D(p, ·) ≠ 0 (unendlicher Körper) und setze R = Q′ − cQ mit R(p) = 0. In Charakteristik 2 ist D_vQ längs p + sv konstant. Das gibt D_R(p, ·) = 0 und R(v)·D(p, v) = 0, also R = 0, gegen die Unabhängigkeit. Ein ggT-Argument wird nicht gebraucht.

**offen** — Ziel 2 ist **nicht** erreicht. Es hängt an zwei Stellen:
1. **w = 0.** `c16_B3_branch_any` lässt w = 0 zu. Für 2 ≠ 0 schließt `c16_B3_branch` w = 0 über das alte quadratische Budget (5) mit δ_T = 0 aus. In Charakteristik 2 braucht die Vorarbeit dafür (§4.2, §4.3 von `chatgpt-restprofile-15-16.md`): bei R = 0 das Budget (5) mit δ_T ≤ 21 − dim HP₂ (Diagonalsurjektivität (26)), bei R = 1 das Normalformlemma §4.3 (zwei lineare Syzygien, Matrixbüschel über dem algebraischen Abschluss, fünf unabhängige Koeffizienten). Keines davon ist in Lean, und `chatgpt-c16.md` behandelt w = 0 bei B = 3 nicht. Der Gradientenweg trägt hier nicht: Ohne Block h₀P₂ gibt es keine Koszul-Paare von Quadriken. Die Kerndimension ≥ 5 − t der Diagonalrelationen auf E³, die der Gradientenweg liefert, widerspricht für sich dim E = 4 nicht.
2. **ν = 1 (R = 0).** `theta_grad` und damit (30) brauchen ν = 0 in beiden Koordinatenrichtungen. Im Y-Linien-Zweig übernimmt §4 von `chatgpt-c16.md` (24) und (33) aus der Vorarbeit, also wieder aus dem δ_T-Budget. In Lean ist (30) für ν = 1 nicht hergeleitet.

## Ziel 3: §4, w = 1, B = 3, R = 0 (Stand des dritten und vierten Commits)

**übernommen (Quelle)** — Zeilen in `SlopeSixteenCharTwo.lean` mit SHA-256 `8b4b2ffc1683ef242c83e49b69fe30a6a8e9b64eb0a6f1a1ee888c3bf1d44eda` (1143 Zeilen). Die Sätze aus Ziel 1 und Ziel 2 stehen unverändert an ihren Zeilen. Die neuen Sätze liegen im Abschnitt `BranchRZero`.

| Name | Zeile | Inhalt |
|---|---|---|
| `Y_zero_of_good` | 677 | gute Richtung mit ν = 0 ⇒ u_i hat für beide Koordinatenrichtungen keinen Y-Anteil |
| `quadP_single` | 699 | Q·h₀ für ein Einheitsmonom ist das Gewicht mal h₀ |
| `c16_R0_first_errors` | 707 | (25) und §4.1, erster Satz, Charakteristik 2, ν = 0, R = 0: ψ(a_i h₀) = −c_i h₀, u_i(a_i h₀) = 0, c_i²h₀ ∈ U, also U = span(c₁²h₀, c₂²h₀) |
| `uOnH_liftH_comm` | 793 | (4) auf Hebungen, jede Charakteristik: u_λ(ℓ_μh) + ℓ_λu_μ(h) = u_μ(ℓ_λh) + ℓ_μu_λ(h) für h ∈ V₀ |
| `f_zero_of_sq_span` | 809 | §4.1, letzter Satz (L2 mit Form (9), Charakteristik 2): U = span(c₁²h, c₂²h), f, a₁f, a₂f ∈ U ⇒ f = 0 |
| `c16_R0_nu0_false` | 913 | **eigener Satz:** Profil C16, B = 3, Charakteristik 2, gute Richtung mit ν = 0, R = 0, u = 2, q = 1, 0 ≠ h₀ ∈ I: `False` |
| `c16_B3_branch_two` | 1071 | Restliste in Charakteristik 2 für w = 1: es bleiben nur (ν, R) = (1, 0) mit (u, q, σ, ε) = (1, 1, 1, 2) und (ν, R) = (0, 1) mit (u, q, a_U, a_b, ε, σ) = (2, 1, 1, 1, 2, 2), dim EE = 1; dazu t ≤ 1 und dim HP₂ ≤ 21 |

**hergeleitet (Prosa)** — Damit gilt in Lean: **B = 3 fällt in Charakteristik 2 im Zweig w = 1, R = 0, ν = 0.** Der Weg folgt §4 und §4.1 von `chatgpt-c16.md`, mit drei Abweichungen:
1. (24) ist nicht übernommen. Es kommt aus `c16_B3_square_plane` (Ziel 2, Gradientenweg). Aus E ∩ h₀P₂ = G₂ folgen ψ(h₀) = ψ(a_i²h₀) = 0. u_i(E) = 0 folgt aus R = 0 und der zweiten Klausel von `GoodDirection`.
2. Die Koordinaten werden nicht gewechselt. Gerechnet wird in den Koordinatenrichtungen. `GoodDirection` liefert dafür alles Nötige: R und ν der Koordinaten sind höchstens die der guten Richtung. L2 in der Fassung `support_line_ratio` braucht c_i ≠ 0 auf Ω nicht. Punkte mit c₁ = 0 werden getrennt behandelt (bei β ≠ 0 ist dort auch c₂ = 0, bei β = 0 tauschen die Rollen von λ und μ).
3. Der Schluss §4.3 läuft ohne (28). Bei ν = 0 liegt jeder erste Fehler in U ⊆ K^Ω. Darum gelten (25) und (26) global, nicht nur auf Ω. Nach f = 0 verschwinden u₁, u₂ auf allen sechs Monomen von h₀P₂, also auch u_λ = λ₁u₁ + λ₂u₂ (`uOnH_lin`). Für die gute Richtung λ ist dann w_λ = −c_λψ auf h₀P₂ mit Bild in U, also Rang ≤ 2. Weil c_λ ≠ 0 auf Ω und ψ auf Ω getragen ist, hat q ↦ c_λψ(Q·h₀) denselben Kern wie ψ, also die Quadrat-Ebene mit Dimension ≤ 3. Der Rang ist damit ≥ 3. Widerspruch. Die Unabhängigkeit der drei Vektoren in (28) (K35a) wird so nicht gebraucht.

**hergeleitet (Prosa)** — Kein Prosaschritt von §4.1 und §4.3 hat sich als falsch erwiesen. In Charakteristik 2 ergibt (25) in Lean w_i(a_ih₀) = c_i·c_i·h₀ ohne Vorzeichen, da e_i = 0.

**offen** — §4.2 (ν = 1, R = 0) ist nicht formalisiert. Es hängt an (24) für ν = 1. `c16_B3_square_plane` braucht ν = 0 in beiden Koordinatenrichtungen, weil `theta_grad` (Paket 15) nur dann Θ(j_∇) ∈ U liefert. §4 von `chatgpt-c16.md` übernimmt (24) und die Y-Bedingung (33) für ν = 1 aus §4.5 der Vorarbeit, also aus dem δ_T-Budget. Das steht weder in Lean noch in `chatgpt-c16.md`. Nach der Prosa folgen aus (24) für ν = 1 dann (25)–(27) und f = 0 wie bei ν = 0. Das ist in Lean nicht geprüft. Für den Schluss braucht man dann statt U ⊆ K^Ω die Abrechnung „Rang des zweiten Fehlers ≤ dim U + ν = 2“ aus §4.3.

## Ziel 4: §5, w = 1, B = 3, R = 1

**offen** — Nicht formalisiert. Vorhanden ist (30) für diesen Zweig (`c16_B3_square_plane` gilt für ν = 0 unabhängig von R). Es hängt an einer Stelle vor §5.2: Die Paragraphen §5.2 („für unendlich viele Richtungen ist u_λ(h) ein nichtnulliges Vielfaches von f₀“, „zwei unabhängige gute Richtungen“) und §5.4 (Ratio-Invarianz (10) von D = U + b₀U unter r_c = c₂/c₁) brauchen die Werte ν = 0, R = 1, B + R = 4 für mindestens zwei unabhängige Richtungen gleichzeitig. In Lean sind sie nur für die eine gute Richtung aus `c16_B3_branch_any` bekannt. Für B = 4 lieferte `c16_B4_hypotheses` sie für jede Richtung mit c_λ ≠ 0, weil B = 4 sie erzwingt. Bei B = 3 kann eine andere Richtung in einem anderen Zweig liegen. `c16_R0_nu0_false` schließt (ν, R) = (0, 0) nur für Richtungen aus, die `GoodDirection` erfüllen. Es fehlt ein Lemma der Art „im Zweig R = 1 haben alle Richtungen (1, t) bis auf endlich viele ν = 0 und R = 1“ (Halbstetigkeit der Ränge). Danach wären `pair_saturation`, `ratio_invariant`, `support_W`, `card_pairs_le`, `support_line_ratio` und `support_two_lines` aus `SlopeSixteen.lean` für §5.4 verwendbar. §5.3 bis zu f₁₂ = 0 ginge mit `uOnH_liftH_comm` und `f_zero_of_sq_span` wie in Ziel 3, wenn u_i(h₀) = 0 gilt. §5.2 braucht zusätzlich die Faserlage von f₀ und L1.

## Ziel 5: Hauptsatz ohne Charakteristik-Annahme

**offen** — Nicht erreicht. Es fehlen in Charakteristik 2 bei B = 3 noch: w = 0 (beide R, siehe Ziel 2), w = 1 mit (ν, R) = (1, 0) (Ziel 3) und w = 1 mit (ν, R) = (0, 1) (Ziel 4). Deshalb gibt es keine neue Challenge, keine neue Solution und keinen Aussagen-Abgleich. Die vorhandenen Dateien mit `(2 : K) ≠ 0` sind unverändert.

## Build, Axiome, Probe (Charakteristik 2)

**übernommen (Quelle)** — Kopiert wurden wie in Paket 15 die 17 Abhängigkeiten und `SlopeSixteen.lean` nach `lean/YangBounds/` (Kopierliste wie im Abschnitt „Build, Axiome, Probe (Ende des dritten Blocks)“), dazu `SlopeSixteenCharTwo.lean`. Während der Arbeit lief `lake env lean YangBounds/SlopeSixteenCharTwo.lean` (je etwa 15 s). Abschluss:

| Befehl (in `lean/`) | Exitcode | Dauer |
|---|---|---|
| `timeout 1700 lake build YangBounds.SlopeSixteenCharTwo` (vorher `.lake/build/{lib/lean,ir}/YangBounds/SlopeSixteenCharTwo.*` gelöscht) | 0 | unter 1 min, davon `Built YangBounds.SlopeSixteenCharTwo (14s)` |
| `lake env lean <Probe>/Char2Check.lean` | 0 | nicht gemessen |

Schluss der Bau-Ausgabe:

```
info: YangBounds/SlopeSixteenCharTwo.lean:1135:0: 'YangBounds.Slope.Brent.c16_R0_first_errors' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixteenCharTwo.lean:1137:0: 'YangBounds.Slope.Brent.uOnH_liftH_comm' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixteenCharTwo.lean:1139:0: 'YangBounds.Slope.Brent.f_zero_of_sq_span' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixteenCharTwo.lean:1141:0: 'YangBounds.Slope.Brent.c16_R0_nu0_false' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixteenCharTwo.lean:1143:0: 'YangBounds.Slope.Brent.c16_B3_branch_two' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (5391 jobs).
```

**übernommen (Quelle)** — Warnungen und Axiome:
- Die Bau-Ausgabe enthält keine Warnung zu `SlopeSixteenCharTwo.lean`.
- Die Datei hat 24 Zeilen mit `depends on axioms`, alle mit genau `[propext, Classical.choice, Quot.sound]`. Darunter sind alle Hauptsätze der Ziele 1 bis 3.
- `grep -nE "sorry|admit|native_decide|^axiom|opaque"` auf die Datei: Exitcode 1, keine Treffer.

**übernommen (Quelle)** — Probe über `ZMod 2`. Die Datei lag außerhalb des Repos (Notizordner der Sitzung) und wurde mit `lake env lean` aus `lean/` übersetzt. Inhalt:
- `import YangBounds.SlopeSixteenCharTwo`, `import Mathlib.Algebra.Field.ZMod`;
- `example : (2 : RatFunc (ZMod 2)) = 0`, bewiesen über `RatFunc.C` und `map_ofNat`, also ist die Voraussetzung `hTwo` der neuen Sätze über `ZMod 2` erfüllbar;
- `#check` für `c16_R0_nu0_false (ZMod 2)`, `c16_B3_branch_two (ZMod 2)`, `c16_B3_square_plane (ZMod 2)`, `c16_B3_branch_any (ZMod 2)`.

Exitcode 0, 83 Ausgabezeilen ohne `error` und ohne `warning`. SHA-256 der Probe: `d9ae4b565beddf85b5cb71447c9a737227c6692bbf6c06145bb933d95f7660d9`.

## Prüfsummen (SHA-256, Charakteristik 2)

```
8b4b2ffc1683ef242c83e49b69fe30a6a8e9b64eb0a6f1a1ee888c3bf1d44eda  erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwo.lean
938d3004289e91b06d812da8236bbb65033e4a48035a030f8d070d2126cc5c73  erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean
```

## Aufräumen (Charakteristik 2)

**übernommen (Quelle)** — Die 19 Kopien unter `lean/YangBounds/` wurden mit `cmp` gegen ihre Quellen geprüft (alle gleich) und gelöscht. `git status` zeigt unter `lean/` keine Änderung.

## Verbrauch (Charakteristik 2)

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Ein Block ab 14:04 UTC, Abschluss vor 14:35 UTC. Kein Lean-Lauf dauerte länger als 30 Minuten.

## Restzweige in Charakteristik 2 (Auftrag `auftrag-lean-c16-char2-rest.md`)

**übernommen (Quelle)** — Alle neuen Sätze liegen in `SlopeSixteenCharTwo.lean`, SHA-256 `3681b3b14f67da837154cd27f5ab86a30a8cb5b7d8ff69117364498c9717d62c` (2254 Zeilen). Die Sätze der früheren Abschnitte stehen unverändert an ihren alten Zeilen (bis Zeile 1071). Keiner wurde abgeschwächt. Andere Dateien unter `lean/` und in den Paketen 1 bis 16 wurden nicht verändert.

| Name | Zeile | Abschnitt | Inhalt |
|---|---|---|---|
| `first_errors_of_u_zero` | 1094 | `BranchRZero` | (25) und die ersten Fehler von `c16_R0_first_errors`, aber mit „u_i(h₀) = 0 für beide Koordinaten“ statt R = 0 |
| `rank_contra_of_u_zero` | 1178 | `BranchRZero` | der Schluss von `c16_R0_nu0_false` als eigener Satz: u_λ verschwindet auf allen Q·h₀ ⇒ `False` |
| `c16_R1_u0_false` | 1220 | `BranchRZero` | §5.3/§5.4, Charakteristik 2, ν = 0, R = 1, u = 2, q = 1, zwei verschiedene Richtungen (1, t), (1, t′), beide mit c ≠ 0 auf Ω, die zweite ohne Y-Anteil, u_i(h₀) = 0: `False` |
| `exists_smul_of_finrank_le_one` | 1469 | `BranchRZero` | Hilfssatz: in einem Raum der Dimension ≤ 1 ist jedes x ein Vielfaches eines e ≠ 0 |
| `c16_R1_u_ne_false` | 1496 | `BranchRZero` | §5.2, Charakteristik 2, `FiberProp`, gute Richtung mit ν = 0, R = 1, u = 2, q = 1, nicht beide u_i(h₀) null: `False` |
| `pencil_rank_lsc` | 1737 | `Pencil` | Ziel 1, allgemein: im Büschel f + t·g fällt der Rang nur an endlich vielen t unter seinen Wert bei t₀ |
| `pencil_rank_generic` | 1805 | `Pencil` | Ziel 1, allgemein, unendlicher Körper: generischer Rang, Ausnahmen endlich, rk g ≤ generischer Rang |
| `c16_B3_branch_of_good` | 1850 | `Generic` | `c16_B3_branch_any` für eine beliebige gute Richtung λ (gleicher Beweis) |
| `uOnHE_pencil`, `uY_pencil` | 1921, 1928 | `Generic` | u_{(1,t)} = u_{(1,0)} + t·u_{(0,1)} auf E und für den Y-Teil auf H |
| `generic_good_directions` | 1940 | `Generic` | Ziel 1 für C16: außerhalb einer endlichen Menge ist jede Richtung (1, t) gut, und alle haben dasselbe R und denselben Y-Rang |
| `c16_B3_w1_Yline` | 1982 | `Generic` | **Restliste für w = 1 in Charakteristik 2 mit `FiberProp`:** (ν, R) = (0, 0) und (0, 1) fallen; es bleibt nur der Y-Linien-Zweig (ν, R, u, q, σ, ε) = (1, 0, 1, 1, 1, 2) |
| `c16_B3_w1_Yline_of_alg` | 2028 | `Generic` | dasselbe mit `FiberProp` aus `alg` über `moving_fiberProp`, wie `c16_B_ne_four_of_alg` |
| `theta_grad_E0` | 2051 | `GradE` | Gradientenweg ohne ν = 0: verschwinden beide Koordinaten-Fehler auf E und gilt q_Y = 0, so ist jedes j_∇(x), x ∈ K₂(E), null |

### Ziel 1: Halbstetigkeit der Ränge

**hergeleitet (Prosa)** — Erreicht. `pencil_rank_lsc` wählt einen r × r-Minor von f + t₀g, der nicht verschwindet. Nach Wahl dualer Koordinaten (`LinearMap.exists_extend`) ist er ein Polynom in t, das nicht null ist und deshalb nur endlich viele Nullstellen hat. `pencil_rank_generic` nimmt t₀ mit maximalem Rang. Die Ausnahmen sind dann die endlich vielen t mit kleinerem Rang. Für rk g ≤ rk(f + t₀g) benutzt der Beweis die Halbstetigkeit des Büschels g + s·f bei s = 0 und rk(g + s·f) = rk(f + s⁻¹g) für s ≠ 0. Dabei wird s außerhalb beider endlicher Ausnahmemengen gewählt. `generic_good_directions` wendet das zweimal an: auf u|_E (Rang R) und auf den Y-Teil von u|_H (Rang ν). Dazu kommt die endliche Ausnahmemenge für c_{(1,t)} ≠ 0 auf Ω (`exists_bad_c`). So erhält man unendlich viele gute Richtungen mit denselben Werten R und ν, insbesondere zwei unabhängige.

### Ziel 2: w = 0 bei B = 3

**offen** — Nicht erreicht. Zuerst wurde geprüft, ob es schon vorliegt. In Paket 15 und 16 steht dazu nichts: `bericht-15.md` vermerkt die Diagonalschranke (18) aus §2.3 der Vorarbeit als nicht umgesetzt, und `c16_B3_branch_any` lässt w = 0 offen. §2.1, §2.3, §4.2 und §4.3 von `chatgpt-restprofile-15-16.md` brauchen das Budget (5) mit δ_T, die Diagonalsurjektivität (26) und die Normalform §3.2 (zwei lineare Syzygien, primitives Kreuzprodukt, Matrixbüschel über dem algebraischen Abschluss). Nichts davon ist in Lean vorhanden. Der Auftrag reichte für keinen dieser Bausteine. Der Gradientenweg (`theta_grad`, `theta_grad_E0`) hilft hier nicht, weil bei w = 0 der Block h₀P₂ fehlt.

### Ziel 3: ν = 1 bei w = 1, B = 3, R = 0

**hergeleitet (Prosa)** — Teilweise. `theta_grad_E0` ist der Gradientenweg aus §5.1 ohne die Voraussetzung ν = 0. Bei R = 0 verschwinden die Fehler beider Koordinatenrichtungen auf E (zweite Klausel von `GoodDirection`), also sind die Zeilenfehler e_i von `theta_grad` null. Auf Ω gilt dann Θ(j_∇) = −u(j) wie in `theta_grad`. Außerhalb von Ω ist Θ(j_∇)(t) = 0, weil dort b_i = a_i b₀ gilt und in Charakteristik 2 der Faktor 2 die quadratische Relation tötet. Mit q_Y = 0 verschwindet auch u(j) außerhalb von Ω. Dann ist Θ(j_∇) = −u(j) ∈ K′, und `syzygy_zero_of_Theta_mem` gibt j_∇ = 0.

**offen** — Der fehlende Schritt ist genau (24) für ν = 1. Ohne q_Y = 0 gilt nur Θ(j_∇) = −u(j) + 1_{Ω^c}·u(j). Der Zusatz ist der Anteil des ersten Brent-Fehlers des Dreieckszeugen außerhalb von Ω. Er liegt im Bild von 1_{Y}∘u, also in einem Raum der Dimension q_Y ≤ 1, aber nicht in K′. Die Gradiententupel verschwinden also nur auf einem Unterraum der Kodimension ≤ q_Y der Diagonalrelationen. §4.5 von `chatgpt-restprofile-15-16.md` schließt von genau dieser Kodimension auf (32) = (24): Mindestens zwei der drei Quadrat-Koszulrelationen liegen in D_*, und ihre alternierenden Koeffizientenmatrizen spannen G₂. Dieses Argument ist in Lean nicht vorhanden. Für q_Y = 1 bräuchte man eine Fassung von `koszul_squares` mit nur zwei unabhängigen Relationen und dem Kongruenzschluss für alternierende 3 × 3-Matrizen in Charakteristik 2.

**offen** — Befund zur Prosa: §4 von `chatgpt-c16.md` übernimmt im ν = 1-Zweig (33), also L = U ⊕ Y₀, ausdrücklich „als notwendige Bedingung“. Es sagt selbst, (33) sei „nicht als FE-Folgerung für beliebige Verfahren zu verstehen“. In §4.5 der Vorarbeit wird (33) aus „L enthält sämtliche ersten Fehler“ und dim L = 2 hergeleitet. Beides hängt wieder an (24). §4.2/§4.3 sind darum in Lean nicht angefangen. Ein Prosaschritt hat sich nicht als falsch erwiesen. Er ist nur nicht in sich geschlossen.

### Ziel 4: R = 1 bei w = 1, B = 3

**hergeleitet (Prosa)** — Erreicht, mit `FiberProp` als Voraussetzung (wie `c16_B_ne_four`; aus `alg` über `c16_B3_w1_Yline_of_alg`). Für die Richtungen werden mit Ziel 1 zwei generische t ≠ t′ gewählt. Beide sind gut und haben dasselbe R. Liegt das generische R bei 0, fällt der Zweig ν = 0 durch `c16_R0_nu0_false`. Für R = 1 hat die zweite Richtung keinen Y-Anteil: der Y-Rang ist generisch gleich, und bei ν = 0 ist er null. Dann wird nach u_i(h₀) getrennt:
1. **Nicht beide u_i(h₀) null (§5.2), `c16_R1_u_ne_false`.** Wie in der Prosa entsteht aus (31)/(32) koordinatenweise ein Vektor e ≠ 0 mit eP₁ ⊆ U. Dann gilt entweder U ⊆ span(e, a₁e, a₂e), und `support_W` mit `support_line_ratio` gibt den Widerspruch. Oder e liegt auf einer Faser, `fiber_b_const` legt die Quadrate c_i²h₀ in U, und `f_zero_of_sq_span` gibt den Widerspruch.
2. **Beide u_i(h₀) null (§5.3/§5.4), `c16_R1_u0_false`.** `first_errors_of_u_zero` liefert (25) und f₁₂ = 0 wie in Ziel 3. Statt der Ratio-Klassen aus §5.4 läuft ein Rangschluss über die Paarabbildung. Für jede der beiden Richtungen λ hat Q ↦ u_λ(Q·h₀) Rang ≤ 1, weil das Bild in EE liegt und dim EE ≤ 1 ist. Q ↦ w_λ(Q·h₀) hat Rang ≤ 2, weil das Bild in U liegt und u = 2 ist. Nach der Paaridentität b₀u_λ − w_λ = c_λψ und c_λ ≠ 0 auf Ω liegt der Schnitt beider Kerne im Kern von ψ(Q·h₀), also in der Quadrat-Ebene. Der Schnitt hat Dimension ≥ 5 + 4 − 6 = 3. Damit ist er die Quadrat-Ebene, und u_λ verschwindet auf allen Quadraten. Aus den zwei verschiedenen Richtungen folgt u₁ = u₂ = 0 auf den Quadraten, und `rank_contra_of_u_zero` schließt.

**hergeleitet (Prosa)** — Abweichungen von §5: (a) die Ratio-Gruppen von §5.4 werden durch den Rangschluss ersetzt; (b) „unendlich viele Richtungen mit denselben Werten“ kommt aus Ziel 1 statt aus der Prosa; (c) `FiberProp` ist Voraussetzung, wie bei B = 4. Ein Prosaschritt von §5.2 bis §5.4 hat sich nicht als falsch erwiesen.

### Ziel 5: Hauptsatz über jedem Körper

**offen** — Nicht erreicht. In Charakteristik 2 fehlen bei B = 3 noch w = 0 (Ziel 2) und bei w = 1 der Y-Linien-Zweig (ν, R) = (1, 0) (Ziel 3). `c16_B3_w1_Yline_of_alg` lässt genau diesen Zweig übrig. Darum gibt es keine neue Challenge- oder Solution-Datei ohne `(2 : K) ≠ 0` und keinen Aussagen-Abgleich mit `cmp`. Die vorhandenen Dateien sind unverändert.

### Build, Axiome, Probe

**übernommen (Quelle)** — Gebaut wie in Paket 15: 18 Dateien (17 Abhängigkeiten und `SlopeSixteen.lean`) und dazu `SlopeSixteenCharTwo.lean` nach `lean/YangBounds/` kopiert, Kopierliste wie oben. Während der Arbeit lief `lake env lean YangBounds/SlopeSixteenCharTwo.lean` (15 bis 30 s). Abschluss:

| Befehl (in `lean/`) | Exitcode | Dauer |
|---|---|---|
| `timeout 1700 lake build YangBounds.SlopeSixteenCharTwo` (vorher `.lake/build/{lib/lean,ir}/YangBounds/SlopeSixteenCharTwo.*` gelöscht) | 0 | 27 s, davon `Built YangBounds.SlopeSixteenCharTwo (24s)` |
| `lake env lean <Probe>/Char2Check.lean` | 0 | unter 1 min |

Schluss der Bau-Ausgabe:

```
info: YangBounds/SlopeSixteenCharTwo.lean:2246:0: 'YangBounds.Slope.Brent.c16_R1_u0_false' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixteenCharTwo.lean:2248:0: 'YangBounds.Slope.Brent.c16_R1_u_ne_false' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixteenCharTwo.lean:2250:0: 'YangBounds.Slope.Brent.c16_B3_w1_Yline' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixteenCharTwo.lean:2252:0: 'YangBounds.Slope.Brent.theta_grad_E0' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixteenCharTwo.lean:2254:0: 'YangBounds.Slope.Brent.c16_B3_w1_Yline_of_alg' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (5391 jobs).
```

**übernommen (Quelle)** — Warnungen und Axiome:
- Die Bau-Ausgabe enthält keine Warnung zu `SlopeSixteenCharTwo.lean`.
- Die Datei hat 35 Zeilen mit `depends on axioms`, alle mit genau `[propext, Classical.choice, Quot.sound]`. Darunter sind alle neuen Sätze der Tabelle bis auf die drei kleinen Hilfssätze `exists_smul_of_finrank_le_one`, `uOnHE_pencil` und `uY_pencil`, die nur in den Beweisen verwendet werden.
- `grep -nE "sorry|admit|native_decide|^axiom|opaque"` auf die Datei: Exitcode 1, keine Treffer.

**übernommen (Quelle)** — Probe über `ZMod 2`. Es ist dieselbe Datei wie im Abschnitt „Build, Axiome, Probe (Charakteristik 2)“ (Notizordner, `lake env lean` aus `lean/`), ergänzt um `#check` für `c16_R1_u0_false`, `c16_R1_u_ne_false`, `c16_B3_w1_Yline`, `generic_good_directions`, `theta_grad_E0`, `pencil_rank_generic` und `c16_B3_w1_Yline_of_alg`, jeweils mit `ZMod 2`. Exitcode 0, 190 Ausgabezeilen ohne `error` und ohne `warning`. SHA-256 der Probe: `1e29581ac47bebe40613138c0aa7cf897303e7d6b43bd6ab3e76375854b3db6b`.

### Prüfsummen (SHA-256)

```
3681b3b14f67da837154cd27f5ab86a30a8cb5b7d8ff69117364498c9717d62c  erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwo.lean
938d3004289e91b06d812da8236bbb65033e4a48035a030f8d070d2126cc5c73  erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean
```

### Aufräumen

**übernommen (Quelle)** — Die Kopien unter `lean/YangBounds/` wurden mit `cmp` gegen ihre Quellen geprüft (alle gleich) und gelöscht. `git status` zeigt unter `lean/` keine Änderung.

### Verbrauch

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Zwei Blöcke ab 14:40 UTC, Abschluss vor 15:20 UTC. Kein Lean-Lauf dauerte länger als 30 Minuten.

## Abschluss in Charakteristik 2 (Auftrag `auftrag-lean-c16-char2-abschluss.md`)

**übernommen (Quelle)** — Einzelne Sitzung außerhalb der Stufen, ohne Subagenten und ohne Fremdmodelle. Die neuen Sätze liegen in der neuen Datei `SlopeSixteenCharTwoClose.lean` (1231 Zeilen). Sie importiert `YangBounds.SlopeSixteenCharTwo` und `Mathlib.LinearAlgebra.CrossProduct`. Bestehende Dateien in `paket-16/` und anderswo blieben unverändert. Die Zeilenangaben unten beziehen sich auf `SlopeSixteenCharTwoClose.lean`. Wo nichts anderes steht, nehmen die Sätze die Voraussetzungen des bewegten Rahmens (`Moves alg M`, `Scaled M`) und `(2 : F) = 0` an.

**übernommen (Quelle)** — Offenlegung zur Leseliste. Um die Schnittstellen zu klären, habe ich über die genannten Dateien hinaus Signaturen und einzelne Beweiszeilen per `grep` und `sed` gelesen. Gelesen habe ich in `paket-1/SlopeBrentFixed.lean`, `paket-3/SlopeQuadratic.lean`, `paket-6/SlopeGrowthTwo.lean`, `paket-14/SlopeRestProfiles.lean`, `paket-14/SlopeTwentyOne.lean`, `paket-15/SlopeFifteen.lean` und `paket-16/SlopeSixteen.lean`, in den Definitionen unter `lean/YangBounds/` (`R328Defs.lean`, `R328D.lean`, `K327Defs.lean`, `SlopeErrorSpace.lean`, `S4BedingterAusschluss.lean`) sowie in Mathlib-Quellen. Geändert wurde keine dieser Dateien.

### Ziel 1: Schnittstelle der kubischen Unabhängigkeit

**übernommen (Quelle)** — Befund: Die Schnittstelle gilt schon in der benötigten Fassung. `degree_three_independent` (`paket-15/SlopeFifteen.lean`:441) und `cubic_form_zero` (ebenda :837) setzen `h ∈ V0 M` und `h ≠ 0` voraus, also 0 ≠ h ∈ W = V₀, nicht h ∈ I. Ein neuer Satz war nicht nötig. Der Zweig w = 0 hat damit seinen Eingang.

### Ziel 2: Dreieckszeuge mit (A6)

**hergeleitet (Prosa)** — Formalisiert ist der Zeuge 𝒟 ↪ D_E ⊆ D_H in der Zählform. Die Kappen (A8), η = 0 und L = 18 sind nicht verwendet.

| Satz | Zeile | Inhalt |
|---|---|---|
| `diagEval`, `DH`, `DE`, `mem_DE` | 44–72 | (A7): Diagonalauswertung (e₀,e₁,e₂) ↦ e₀ + a₁²e₁ + a₂²e₂ auf H³, D_H = Kern, D_E = D_H ∩ E³ |
| `theta_grad_ker` | 94 | Gradient Θ(j_∇) = 0 für x ∈ E⁶ mit quadratischer Relation, verschwindenden Zeilenfehlern und verschwindendem Y-Teil von u_B(Ma) |
| `offdiag_zero` | 236 | (A5)–(A7): Gradient null und erster Zeilenfehler null ⇒ x₀₁ = x₀₂ = x₁₂ = 0 (über (A3) `c_comb_Kprime` und K35a) |
| `witness_kernel_diag` | 356 | Auf dem Kern der Zeilenfehler und des Y-Teils liegt die Diagonale (x₀₀, x₁₁, x₂₂) in D_E, die übrigen Einträge sind null |
| `triangle_witness` | 380 | dim K₂(E) ≤ q_Y + 3·dim EE + dim D_E |

### Ziel 3: w = 0, R = 0

**hergeleitet (Prosa)** — Formalisiert ist §1.1 ab „Damit ist dim WP₁ = 7, H = WP₁“, also unter der Voraussetzung `hWH : H M ≤ subP1 M (V0 M)`. Das ist (A10) mit dim D_H + L ≤ 21. Der Schritt „Die sechs Koeffizienten d_i^a spannen W“ ist in Lean ohne ggT-Argument geführt. `two_le_syz` (532) liefert aus `syz_bound` und dim WP₁ = 7 mindestens zwei unabhängige lineare Syzygien von W. `V0_le_midSet` (597) zeigt a₁a₂W ⊆ H + a₁²H + a₂²H über die Wachstumssätze `degree_one_growth` und `degree_two_growth`: Wäre der Spann der Koeffizienten ein echter Teilraum von W, widerspräche das der Wachstumsschranke. Primitivität und Kreuzprodukt werden dafür nicht gebraucht.

| Satz | Zeile | Inhalt |
|---|---|---|
| `two_le_syz` | 532 | dim H = 7, dim W = 3 ⇒ der Raum der linearen Syzygien von W hat Dimension ≥ 2 |
| `V0_le_midSet` | 597 | a₁a₂·W ⊆ Bild der Diagonalauswertung |
| `HP2_le_diag` | 622 | unter `hWH`: HP₂ ⊆ H + a₁²H + a₂²H (A10) |
| `finrank_DH_add_HP2_le` | 679 | unter `hWH`: dim D_H + L ≤ 21 |
| `six_E_le` | 690 | 6·dim E ≤ L + dim K₂(E) |
| `c16_w0_R0_false_of_WP1` | 703 | unter `hWH`: g = 0, d = 1, n = 7, s = 3, B = 3, gute Richtung mit R = 0 ⇒ `False` (24 ≤ 22) |

**offen** — Der erste Teil von §1.1 ist nicht formalisiert: w = 0 ⇒ dim WP₁ = 7 (Ausschluss von dim WP₁ = 6). Die Prosa braucht dafür drei Syzygien, das Verschwinden ihrer Determinante über `cubic_form_zero`, den Rang über dem Bruchkörper, ein primitives Kreuzprodukt und ggT-Argumente in F[X₀,X₁,X₂]. Die Lean-Lücke ist genau die Aussage `hWH : H M ≤ subP1 M (V0 M)` unter w = 0. Nur über sie geht die Bedingung w = 0 in die Sätze von Ziel 3 und 4 ein. Ohne sie ist der Zweig w = 0, R = 0 in Lean nicht ausgeschlossen.

### Ziel 4: w = 0, R = 1

**hergeleitet (Prosa)** — Formalisiert ist (A11), D_* = D_H, und zwar in der Form D_E = D_H:

| Satz | Zeile | Inhalt |
|---|---|---|
| `c16_w0_R1_DE_eq_DH` | 732 | unter `hWH`, u = 2, q = 1, dim EE = 1: D_E = D_H |

**offen** — Das Normalformlemma §1.3 ist nicht begonnen: der Matrixsatz rk[M₁|M₂] = 3, primitives Kreuzprodukt, unabhängige Komponenten ⇒ Koeffizientenspann ≥ 5, mit algebraischem Abschluss nur für diese Matrizen. Damit ist auch der Schluss §1.4 für R = 1 offen.

### Ziel 5: Y-Linien-Zweig, (A17)–(A30)

**hergeleitet (Prosa)** — Formalisiert sind (A18) bis (A22) und die erste Hälfte von (A23). Für q_Y ≤ 1 verwende ich `qY_le_ell` und `ell_eq` mit u ≥ 1 und q = 1 aus `c16_B3_branch_any`. Die Fassung von (A19) ist eine Zählform. Aus (16), dem Dreieckszeugen und (A18) folgt codim_{D_H} D_E ≤ 1. Statt dim K_sq = 3 genügt die Abbildung F³ → H³, c ↦ Σcᵢ·Tᵢ, und ihr Urbild von D_E hat Dimension ≥ 2. Die Unabhängigkeit der drei Tripel wird nicht gebraucht. Das Kongruenzlemma ist punktweise und ohne Charakteristik-Annahme formuliert: Zwei Koeffiziententripel mit Kreuzprodukt ≠ 0 (über `crossProduct_ne_zero_iff_linearIndependent` aus Mathlib) erzwingen x = y = z = 0. Dabei sind (x, y, z) die Werte von ψ(g₀), ψ(g₁), ψ(g₂) an einer Stelle t. Die Fallunterscheidung x ≠ 0, y ≠ 0, z ≠ 0 läuft mit `linear_combination`. Die Matrix-Normalform der Prosa (Kongruenz alternierender Matrizen) wird nicht benutzt.

| Satz | Zeile | Inhalt |
|---|---|---|
| `inner_mul_mem_H` | 764 | h₀ ∈ I ⇒ h₀, aᵢh₀, aᵢaⱼh₀ ∈ H |
| `HP2_le_diag_add_three` | 774 | (A18): 0 ≠ h₀ ∈ I, dim H = 7 ⇒ L ≤ dim(H + a₁²H + a₂²H) + 3 |
| `cong_point` | 866 | (A20), Kongruenzlemma, punktweise, über jedem Körper |
| `DH_le_DE_add_one` | 904 | (A19): dim H = 7, dim E = 4, EE = 0, q_Y ≤ 1, 0 ≠ h₀ ∈ I ⇒ dim D_H ≤ dim D_E + 1 |
| `Yline_square_plane_in_E` | 922 | (A21) unter den Voraussetzungen von `DH_le_DE_add_one`: ψ(h₀) = ψ(a₁²h₀) = ψ(a₂²h₀) = 0 |
| `c16_Yline_square_plane` | 1011 | (A21) in Zweigform: g = 0, d = 1, n = 7, s = 3, B = 3, gute Richtung mit R = 0, 0 ≠ h₀ ∈ I ⇒ G₂ ⊆ E |
| `psi_lift` | 1033 | (A2), zweite Zeile, auf Ω: ψ(aᵢx) = aᵢψ(x) + uᵢ(x) − cᵢx |
| `lift_square_Om` | 1055 | (A22), Rechenkern: ψ(x) = 0, uᵢ(x) = 0, ψ(aᵢ²x) = 0 ⇒ auf Ω ψ(aᵢx) = −cᵢx und uᵢ(aᵢx) = 0 |
| `c16_Yline_lift` | 1077 | (A22) in Zweigform, Koordinatenrichtungen i = 1, 2 |
| `w_of_u_zero` | 1113 | (A2), dritte Zeile: uᵢ(x) = 0 ⇒ wᵢ(x) = −cᵢψ(x) und wᵢ(x) ∈ K′ |
| `c16_Yline_errors_not_both_zero` | 1150 | (A23), erste Hälfte, Zweigform mit u = 1: u₁(a₁h₀) und u₂(a₂h₀) verschwinden nicht beide |

**hergeleitet (Prosa)** — Befund zu (A22)/(A23): Für die erste Hälfte von (A23) braucht man keine zwei generischen guten Richtungen. In den Koordinatenrichtungen gilt wᵢ(aᵢh₀) = cᵢ²h₀ global (`w_of_u_zero`; außerhalb Ω ist cᵢ = 0). `sq_minors_independent` gilt genau für diese Richtungen. Die Invertierbarkeit von cᵢ auf Ω wird an dieser Stelle nicht gebraucht.

**offen** — Nicht formalisiert sind die zweite Hälfte von (A23) (𝓛 = U ⊕ Y₀ mit dim 𝓛 = u + ℓ = 2, dafür die Y-Projektion der ersten Fehler in M_Y nach `brentU_Y_mem`), (A24), die Vertauschung (A25)/(A26) mit `uOnH_liftH_comm`, das Trägerargument (A27) für f = 0 (mit `support_line_ratio` beziehungsweise `L2_ratio_const` für c₁ = 0 auf Teilen von Ω) und der Rangwiderspruch (A28)–(A30). Der Y-Linien-Zweig ist in Lean also noch nicht ausgeschlossen.

### Ziel 6: Hauptsatz über jedem Körper

**offen** — Nicht erreicht, weil die Ziele 3 bis 5 Lücken haben (siehe oben). Neue Challenge- und Solution-Dateien ohne `(2 : K) ≠ 0` gibt es daher nicht, und der Aussagen-Abgleich mit `cmp` entfällt.

### Build, Axiome, Probe

**übernommen (Quelle)** — Gebaut wie in Paket 16: Toolchain v4.36.0, Mathlib `fc4f59e`, `lake exe cache get`. Die 19 Abhängigkeiten (die 17 Pakete aus dem Bericht sowie `SlopeSixteen.lean` und `SlopeSixteenCharTwo.lean`) und die neue Datei wurden nach `lean/YangBounds/` kopiert. Die alten Build-Produkte der neuen Datei habe ich vorher gelöscht. Befehl aus `lean/`:

```
timeout 1700 lake build YangBounds.SlopeSixteenCharTwoClose
```

**übernommen (Quelle)** — Ausgabe: Exitcode 0, letzte Zeile `Build completed successfully (5397 jobs).`. Die Datei selbst wurde in 8,5 s gebaut. Zur neuen Datei enthält die Ausgabe keine Warnung. Die 20 `#print axioms`-Zeilen am Dateiende (Zeilen 1193–1231) melden alle genau `[propext, Classical.choice, Quot.sound]`. Das gilt für `theta_grad_ker`, `offdiag_zero`, `witness_kernel_diag`, `triangle_witness`, `V0_le_midSet`, `HP2_le_diag`, `finrank_DH_add_HP2_le`, `six_E_le`, `c16_w0_R0_false_of_WP1`, `c16_w0_R1_DE_eq_DH`, `HP2_le_diag_add_three`, `cong_point`, `DH_le_DE_add_one`, `Yline_square_plane_in_E`, `c16_Yline_square_plane`, `psi_lift`, `lift_square_Om`, `c16_Yline_lift`, `w_of_u_zero` und `c16_Yline_errors_not_both_zero`. `grep -nE "sorry|admit|native_decide|^axiom|opaque"` auf die Datei liefert keine Treffer.

**übernommen (Quelle)** — Probe (Notizordner, `lake env lean` aus `lean/`): `#check` von `c16_Yline_square_plane`, `c16_Yline_errors_not_both_zero`, `c16_w0_R0_false_of_WP1` und `cong_point` mit `ZMod 2` sowie von `triangle_witness` mit `ZMod 3`. Dazu kommen die Fakten `(2 : ZMod 2) = 0` und `(2 : ZMod 3) ≠ 0` per `decide`. Exitcode 0, 93 Ausgabezeilen ohne Fehlermeldung und ohne Warnung. SHA-256 der Probe: `571c31bc06a05b9694fdd457185556f750c7c970079ce69d4d5f76f267c0b726`. Die Probe zeigt nur, dass sich die Aussagen über diesen Körpern instanziieren lassen. Ein Hauptsatz für ZMod 2 oder ZMod 3 liegt nicht vor.

### Prüfsummen (SHA-256)

```
06bfe1d32303a880df0b5e94626367e2c782f35252d44a5b852a2344c3fcf6f7  erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoClose.lean
3681b3b14f67da837154cd27f5ab86a30a8cb5b7d8ff69117364498c9717d62c  erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwo.lean
938d3004289e91b06d812da8236bbb65033e4a48035a030f8d070d2126cc5c73  erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean
```

### Aufräumen

**übernommen (Quelle)** — Die Kopien unter `lean/YangBounds/` wurden mit `cmp` gegen ihre Quellen geprüft und gelöscht. Unter `lean/` zeigt `git status` danach keine Änderung.

### Verbrauch

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Zwei Blöcke ab 16:29 UTC, Abschluss gegen 17:10 UTC. Kein Lean-Lauf dauerte länger als 30 Minuten.

## Restlücken in Charakteristik 2 (Auftrag `auftrag-lean-c16-char2-abschluss-2.md`)

**übernommen (Quelle)** — Gegenstand: die Restlücken des vorigen Abschnitts. Prosa: `erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md` (§1.1, §1.3, §2.3, §2.4, §3). Gegenlesung: `erkundung/char2-allgemein/gegenlesung-c16-char2-claude.md` (§2, §4.4, §6, §7, §8). Neue Dateien in diesem Ordner: `SlopeSixteenCharTwoYline.lean` (importiert `SlopeSixteenCharTwoClose`), `SlopeSixteenCharTwoWzero.lean` (importiert `SlopeSixteenCharTwoYline`) und die Probe `SlopeSixteenCharTwoProbe.lean`. Bestehende Dateien unter `lean/`, die Pakete 1 bis 15 und die bestehenden Sätze von Paket 16 sind unverändert. Die Bezeichnungen sind die des Rahmens: F = RatFunc k, H = `S8.f0N`, W = `V0`, I = `Isp`, U = `R328.Usp`, w = dim I.

### Ziel 1: w = 0 ⇒ H ⊆ WP₁ (§1.1, (A9))

**hergeleitet (Prosa)** — Der Weg der Prosa über primitive Kreuzprodukte und ggT wird nicht gebraucht. Ich habe einen linear-algebraischen Weg gewählt, der nur `cubic_form_zero` (kubische Unabhängigkeit), `syz_bound` und `degree_two_growth` benutzt. Syz(W) bezeichnet die linearen Syzygien (x₀, x₁, x₂) ∈ W³ mit x₀ + a₁x₁ + a₂x₂ = 0.

1. Determinantentrick (`no_syz_section`, `syz_proj_not_inj`): Ist dim Syz(W) ≥ 3 = dim W, so gibt es zu jedem μ ∈ F³ eine Syzygie x ≠ 0 mit Σ μᵢxᵢ = 0. Andernfalls ist x ↦ Σ μᵢxᵢ ein Isomorphismus Syz(W) → W. Seine Umkehrung liefert Matrizen X₀, X₁, X₂ mit Σ μᵢXᵢ = 1. Die Kubik p ↦ det(Σ pᵢXᵢ) (`det_cubic`) tötet nach der Adjunktenformel jeden Vektor von W an jeder Koordinate. Nach `cubic_form_zero` ist sie null, hat bei μ aber den Wert 1.
2. Vier Syzygien (`false_of_syz_of_Isp_zero`): Sei I = 0. Mit μ = e₂, e₁, e₁ − e₂ und c e₁ − e₂ (c ∉ {0, 1}, F ist unendlich) erhält man Syzygien p, q, r, s mit p₂ = 0, q₁ = 0, r₁ = r₂ und s₂ = c s₁. Setze u = p₁, v = q₂, y = r₁. Wegen I = 0 sind u, v unabhängig, und y ist kein Vielfaches von u. Daraus folgt, dass p, q, r unabhängig sind. Liegt y in X = span(u, v), so liegen p, q, r in D = {x ∈ Syz(W) : x₁, x₂ ∈ X}. Es gilt aber dim D ≤ dim Syz(X) + dim W/X ≤ 1 + 1, denn `syz_bound` und `degree_two_growth` geben dim Syz(X) ≤ 6 − 5. Liegt y nicht in X, so sind u, v, y unabhängig. Dann sind p, q, r, s unabhängig, gegen dim Syz(W) ≤ 9 − 6 = 3.
3. `H_le_WP1_of_w0`: Ist H ⊄ WP₁, so gilt dim WP₁ ≤ 6, weil WP₁ ⊆ H. Nach Rang und Kern von (x₀, x₁, x₂) ↦ x₀ + a₁x₁ + a₂x₂ auf W³ ist dann dim Syz(W) ≥ 9 − 6 = 3. Schritt 2 gibt den Widerspruch.

**hergeleitet (Prosa)** — Damit gelten der Ausschluss w = 0, R = 0 und (A11) ohne die Präsentationsvoraussetzung. Primitivität und ggT kommen in diesem Weg nicht vor.

| Satz | Datei, Zeile | Inhalt |
|---|---|---|
| `det_cubic` | `SlopeSixteenCharTwoWzero.lean`, 52 | p ↦ det(Σ pᵢXᵢ) ist eine Kubik `toP10 c`, über jedem Körper |
| `SyzW` (abbrev) | 80 | Syz(W) = cube W ⊓ ker ev3 |
| `no_syz_section` | 85 | kein linearer Schnitt ρ : W → Syz(W) mit Σ μᵢρ(w)ᵢ = w |
| `syz_proj_not_inj` | 150 | dim W = 3, dim Syz(W) ≥ 3 ⇒ zu jedem μ eine Syzygie x ≠ 0 mit Σ μᵢxᵢ = 0 |
| `syz_mem`, `syz_rel`, `syz_ext`, `solve_smul` | 183, 186, 191, 200 | Hilfssätze |
| `false_of_syz_of_Isp_zero` | 207 | dim W = 3, dim Syz(W) ≥ 3, dim I = 0 ⇒ False |
| `H_le_WP1_of_w0` | 418 | dim H = 7, dim W = 3, dim I = 0 ⇒ H ≤ WP₁ |
| `c16_w0_R0_false` | 445 | `c16_w0_R0_false_of_WP1` mit `hw : finrank F (Isp M) = 0` statt `hWH` |
| `c16_w0_R1_DE_eq_DH'` | 459 | `c16_w0_R1_DE_eq_DH` mit `hw` statt `hWH` |
| `c16_B3_char_two_R0_false` | 473 | B = 3, 2 = 0, `FiberProp M`: keine gute Richtung mit R = 0 |
| `c16_B3_char_two_R0_false_of_alg` | 480 | dasselbe mit `Scaled alg`, `FiberProp alg` |
| `syz_pair_triple_mem_DH` | 490 | (A12) im Rahmen, jede Charakteristik: zwei Syzygien x, y und r, s mit Σᵢ (rᵢxᵢ + sᵢyᵢ) = 0 geben ein Tripel von D_H (Ziel 2, Schritt 3) |

### Ziel 2: Normalformlemma §1.3 und w = 0, R = 1

**offen** — Das Normalformlemma ist nicht formalisiert, und der Fall w = 0, R = 1 ist in Lean nicht ausgeschlossen. Verfügbar sind (A11) in der Form `c16_w0_R1_DE_eq_DH'` (D_E = D_H), jetzt ohne die Präsentationsvoraussetzung, und die Konstruktion (A12) im Rahmen (`syz_pair_triple_mem_DH`). Es fehlen genau diese Schritte:

1. Der Matrixsatz nach Weg 1 der Gegenlesung §4.4: Zu M₁, M₂ ∈ F^{3×3} mit rk[M₁|M₂] = 3, mit unabhängigen Komponenten des Kreuzprodukts M₁X × M₂X und ohne gemeinsamen Linearfaktor hat der Spann der Formen (A12) modulo span(L₁, L₂) Dimension ≥ 5. Dazu gehören die Fallteilung regulär/singulär, die Normalformen (A13) und (A15) über dem algebraischen Abschluss und die Minoren (A14)/(A16). Für die Rückkehr nach F braucht man die Rang-Invarianz bei Körpererweiterung und die ggT-Invarianz über das lineare Kriterium Af = Bg. Nichts davon liegt in Lean vor.
2. Die Brücke vom Rahmen zu den Voraussetzungen des Matrixsatzes. Der Weg von Ziel 1 liefert H ⊆ WP₁, also dim Syz(W) = 2 bei dim H = 7. Er liefert aber keine Teilerfremdheit des Kreuzprodukts und keine Unabhängigkeit seiner Komponenten. Diese beiden Voraussetzungen müssten eigens aus dem Rahmen hergeleitet werden, etwa aus `cubic_form_zero`, `degree_one_growth` und `degree_two_growth`. Eine solche Herleitung habe ich nicht.
3. Die Übersetzung in die Matrixsprache. Dass die Tripel (ℋ₀(r)(a), ℋ₁(r)(a), ℋ₂(r)(a)) aus (A12) in D_H liegen, zeigt `syz_pair_triple_mem_DH`, und zwar in jeder Charakteristik. Die Gleichung ℋ₀ + a₁²ℋ₁ + a₂²ℋ₂ = 0 ist die Identität Q_x·L_x + Q_y·L_y − a₁a₂·Σᵢ (rᵢxᵢ + sᵢyᵢ) an jeder Koordinate. Es fehlt der Schluss vom Matrixsatz zu „Komponentenspann in H ≥ 5“. Dazu braucht man, dass der Kern der Auswertung W ⊗ P₁ → H genau Syz(W) ist (dim 2), und die Wahl einer Basis von W. Daraus folgt der Widerspruch zu D_H ⊆ E³ mit dim E = 4.

### Ziel 3: Y-Linien-Zweig, zweite Hälfte von (A23) und (A24)–(A30)

**hergeleitet (Prosa)** — Geschlossen in `SlopeSixteenCharTwoYline.lean`. Für 𝓛 genügt eine eigene Definition `Lsp` = {f ∈ K′ : f|_Y ∈ M_Y} mit der oberen Schranke dim 𝓛 ≤ u + ℓ. Die Zerlegung (A23) wird nur in der Form „jedes f ∈ 𝓛 ist U-Teil plus Vielfaches eines festen y₀“ gebraucht (`Lsp_split`, `Lsp_split_parts`). (A24) liefert aus der Abhängigkeit der beiden quadratischen Fehler einen von null verschiedenen Vektor β c₁²h₀ − α c₂²h₀ in U. Bei u = 1 ist U also sein Spann. (A27), f = 0, folgt aus `f_zero_of_sq_mem`. Das ist eine Fassung von `f_zero_of_sq_span` mit u ≤ 2 und f im Spann von c₁²h, c₂²h, mit demselben Beweisgang. Für (A28) zeigt `psi_quad_rank` direkt, dass q ↦ ψ(q·h₀) Rang ≥ 3 hat. Der Rangwiderspruch (A29)/(A30) steht in `rank_contra_of_Om_zero`: Der Teil, der auf Y verschwindet, liegt in U, und der Y-Teil liegt in b₀·M_Y. Zwei generische gute Richtungen (`generic_good_directions`) braucht man nicht.

| Satz | Datei, Zeile | Inhalt |
|---|---|---|
| `cLam_zero_off_Om`, `psi_zero_off_Om` | `SlopeSixteenCharTwoYline.lean`, 42, 47 | c_λ und ψ verschwinden außerhalb Ω |
| `pair_rel` | 52 | b₀u_λ − w_λ = c_λψ global |
| `dirW_mem_Kprime` | 68 | w_λ(x) ∈ K′ |
| `Lsp` (def), `finrank_Lsp_le` | 74, 77 | 𝓛 und dim 𝓛 ≤ u + ℓ |
| `Usp_le_Lsp`, `uOnH_mem_Lsp` | 95, 104 | U ⊆ 𝓛, erste Fehler in 𝓛 |
| `Lsp_split`, `Lsp_split_parts` | 116, 141 | (A23), zweite Hälfte |
| `f_zero_of_sq_mem` | 153 | (A27) |
| `rank_contra_of_Om_zero` | 256 | (A28)–(A30), Rangwiderspruch |
| `psi_quad_rank` | 314 | (A28), Rang ≥ 3 |
| `c16_Yline_false` | 376 | w = 1, B = 3, R = 0, u = q = 1, 2 = 0, h₀ ∈ I, h₀ ≠ 0 ⇒ False |
| `c16_B3_w1_false` | 597 | B = 3, 2 = 0, `FiberProp M`, dim I = 1 ⇒ False (über `c16_B3_w1_Yline`) |
| `c16_B3_w1_false_of_alg` | 606 | dasselbe mit `Scaled alg`, `FiberProp alg` |
| `c16_B3_char_two_w_zero` | 613 | B = 3, 2 = 0, `FiberProp M` ⇒ dim I = 0 |
| `c16_B3_char_two_w_zero_of_alg` | 622 | dasselbe mit `Scaled alg`, `FiberProp alg` |

**hergeleitet (Prosa)** — Stand für B = 3 in Charakteristik 2 mit `FiberProp`: w = 1 ist ausgeschlossen, also w = 0. Für w = 0 ist R = 0 ausgeschlossen (`c16_B3_char_two_R0_false`). Offen bleibt nur w = 0, R = 1 (Ziel 2). `FiberProp` geht nur über `c16_B3_w1_Yline` ein.

### Ziel 4: Hauptsatz über jedem Körper

**offen** — Nicht erreicht, weil Ziel 2 offen ist. Neue Challenge- und Solution-Dateien ohne `(2 : K) ≠ 0` gibt es daher nicht, und der Aussagen-Abgleich mit `cmp` entfällt.

### Build, Axiome, Probe

**übernommen (Quelle)** — Gebaut wie in Paket 16: Toolchain v4.36.0, Mathlib `fc4f59e`, `lake exe cache get`. `elan` ließ sich nicht installieren, weil die Abfrage der neuesten Version bei GitHub mit 403 scheiterte. Ich habe daher das Archiv `lean-4.36.0-linux.tar.zst` direkt von den GitHub-Releases geladen, im Notizordner entpackt und vorn in den `PATH` gesetzt. Die 20 Abhängigkeiten aus dem vorigen Abschnitt (mit `paket-f/SlopeDimensionsIntegrated.lean` als `SlopeDimensions.lean`) und die beiden neuen Dateien wurden nach `lean/YangBounds/` kopiert. Die alten Build-Produkte der neuen Dateien habe ich vorher gelöscht. Befehl aus `lean/`:

```
timeout 1700 lake build YangBounds.SlopeSixteenCharTwoWzero
```

**übernommen (Quelle)** — Ausgabe: Exitcode 0, `Built YangBounds.SlopeSixteenCharTwoYline (6.9s)`, `Built YangBounds.SlopeSixteenCharTwoWzero (5.5s)`, letzte Zeile `Build completed successfully (5401 jobs).`, Gesamtzeit 14,3 s. Alle Warnungen der Ausgabe stammen aus bestehenden Dateien unter `lean/YangBounds/` (`Basic`, `FamBasics`, `K327*`, `S4BedingterAusschluss`, `YangN3Teil1` bis `YangN4Haupt`). Zu den beiden neuen Dateien gibt es keine Warnung. `grep -nE "sorry|admit|native_decide|^axiom|opaque"` auf beide Dateien liefert keine Treffer.

**übernommen (Quelle)** — `#print axioms`: `SlopeSixteenCharTwoYline.lean` ab Zeile 631 (15 Sätze: `cLam_zero_off_Om`, `pair_rel`, `finrank_Lsp_le`, `Usp_le_Lsp`, `uOnH_mem_Lsp`, `Lsp_split`, `Lsp_split_parts`, `f_zero_of_sq_mem`, `rank_contra_of_Om_zero`, `psi_quad_rank`, `c16_Yline_false`, `c16_B3_w1_false`, `c16_B3_w1_false_of_alg`, `c16_B3_char_two_w_zero`, `c16_B3_char_two_w_zero_of_alg`). `SlopeSixteenCharTwoWzero.lean` ab Zeile 533 (16 Sätze: `toP10_add'`, `toP10_sub'`, `det_cubic`, `no_syz_section`, `syz_proj_not_inj`, `syz_mem`, `syz_rel`, `syz_ext`, `solve_smul`, `false_of_syz_of_Isp_zero`, `H_le_WP1_of_w0`, `c16_w0_R0_false`, `c16_w0_R1_DE_eq_DH'`, `c16_B3_char_two_R0_false`, `c16_B3_char_two_R0_false_of_alg`, `syz_pair_triple_mem_DH`). Jede Zeile meldet genau `[propext, Classical.choice, Quot.sound]`.

**übernommen (Quelle)** — Probe `SlopeSixteenCharTwoProbe.lean` (`lake env lean` aus `lean/`, nicht Teil des Builds): die Fakten `(2 : ZMod 2) = 0` und `(2 : ZMod 3) ≠ 0` per `decide`. Dazu `#check` mit `ZMod 2` für `c16_Yline_false`, `c16_B3_w1_false`, `c16_B3_w1_false_of_alg`, `c16_B3_char_two_w_zero`, `c16_B3_char_two_w_zero_of_alg`, `f_zero_of_sq_mem`, `rank_contra_of_Om_zero`, `Lsp_split`, `det_cubic`, `H_le_WP1_of_w0`, `false_of_syz_of_Isp_zero`, `c16_w0_R0_false`, `c16_w0_R1_DE_eq_DH'`, `c16_B3_char_two_R0_false`, `c16_B3_char_two_R0_false_of_alg` und `syz_pair_triple_mem_DH`. Mit `ZMod 3` kommen `pair_rel`, `psi_quad_rank`, `finrank_Lsp_le`, `H_le_WP1_of_w0`, `det_cubic` und `syz_pair_triple_mem_DH` hinzu. Exitcode 0, 261 Ausgabezeilen ohne Fehlermeldung und ohne Warnung. Die Probe zeigt nur, dass sich die Aussagen über diesen Körpern instanziieren lassen. Ein Hauptsatz für ZMod 2 oder ZMod 3 liegt nicht vor.

### Prüfsummen (SHA-256)

```
fc2c1e3968f67c5b114f94a9078fa67bccc321402728925a52b62a023530c247  erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoYline.lean
92fe929ab9bb9ce8415ec3473e091eae0c675e554b5793f2f91d861c7ffedcbb  erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoWzero.lean
25ea2276011f146115e1898bf07b5edc632c871bd6a9a337a10bb0aac1b8d5b6  erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoProbe.lean
06bfe1d32303a880df0b5e94626367e2c782f35252d44a5b852a2344c3fcf6f7  erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoClose.lean
3681b3b14f67da837154cd27f5ab86a30a8cb5b7d8ff69117364498c9717d62c  erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwo.lean
938d3004289e91b06d812da8236bbb65033e4a48035a030f8d070d2126cc5c73  erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean
```

**übernommen (Quelle)** — Die letzten drei Dateien sind unverändert, ihre Prüfsummen stimmen mit denen des vorigen Abschnitts überein.

### Aufräumen

**übernommen (Quelle)** — Die Kopien unter `lean/YangBounds/` wurden mit `cmp` gegen ihre Quellen geprüft und gelöscht. Unter `lean/` zeigt `git status` danach keine Änderung.

### Verbrauch

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Zwei Blöcke ab 18:33 UTC, Abschluss gegen 19:10 UTC. Kein Lean-Lauf dauerte länger als 30 Minuten. Nicht gelesen habe ich `versuche/`, weil der Auftrag das Lesen auf die genannten Dateien beschränkt.

## Letzter Zweig w = 0, R = 1 und Hauptsatz über jedem Körper (Auftrag `auftrag-lean-c16-w0-r1.md`)

**übernommen (Quelle)** — Auftrag: `erkundung/char2-allgemein/auftrag-lean-c16-w0-r1.md`. Prosa: `erkundung/char2-allgemein/chatgpt-c16-w0-r1.md`, §§1, 2 und 4. Einzelne Sitzung außerhalb der Stufen, ohne Subagenten und ohne Fremdmodelle. Neue Dateien in diesem Ordner: `SlopeSixteenCharTwoWzeroR1.lean` (Modul `YangBounds.SlopeSixteenCharTwoWzeroR1`, importiert `YangBounds.SlopeSixteenCharTwoWzero` und `Mathlib.Algebra.Module.Submodule.Union`), `ChallengeYangPlusOneSixteenAny.lean`, `SolutionYangPlusOneSixteenAny.lean` und die Probe `SlopeSixteenCharTwoWzeroR1Probe.lean`. Bestehende Dateien unter `lean/`, die Pakete 1 bis 15 und die bestehenden Dateien und Sätze von Paket 16 sind unverändert. Die Zeilenangaben beziehen sich auf `SlopeSixteenCharTwoWzeroR1.lean`.

**übernommen (Quelle)** — Offenlegung zur Leseliste. Über die genannten Dateien hinaus habe ich Signaturen und einzelne Zeilen per `grep` und `sed` gelesen: `degree_one_independent` und `degree_one_growth` (`paket-5/SlopeGrowth.lean`), `degree_two_growth` (`paket-6/SlopeGrowthTwo.lean`), `Isp`, `mem_V0_iff`, `mem_Isp_iff`, `H_mem_J`, `sixteen_short_profile` (`paket-15/SlopeFifteen.lean`), `psi`, `HE`, `bE` und die Rang-Kern-Zeile in `paket-3/SlopeQuadratic.lean`, die Fundstellen von `basics_aVec_zero` (`lean/YangBounds/FamBasics.lean`) und `infinite_ratFunc` (`lean/YangBounds/YangN3Teil1.lean`) sowie Mathlib-Quellen. Von `versuche/` habe ich `README.md` und die Dateien `V-*.md` gelesen, nicht die Rundenberichte `s2-*` und `s4-*`. Geändert wurde keine dieser Dateien.

### Ziel 1: Ausschluss des Zweigs (§§1, 2, 4)

**hergeleitet (Prosa)** — Umgesetzt ist die bevorzugte Variante `c16_w0_no_small_DE` aus §4. Die Prosa trägt an jeder Stelle. Ich habe keinen Schritt umgangen. Abweichungen in der Form, nicht im Inhalt:

1. Die Büschelabbildungen A, B werden nicht als Abbildungen nach W angelegt. Stattdessen steht ⟨v, z⟩ = Σⱼ vⱼzⱼ für v ∈ F³ und eine Syzygie z (`pairV`). Den Koordinatenwechsel beschreibt eine invertierbare Matrix R mit den Zeilen p, q, r. Die neuen Formen sind bᵢ = Σⱼ (R⁻¹)ⱼᵢ aⱼ (`bF`), b₀ ist beliebig. Daraus folgen Σᵢ Rᵢⱼ bᵢ = aⱼ (`sum_R_bF`), Σⱼ aⱼzⱼ = Σᵢ bᵢ⟨Rᵢ, z⟩ (`ev_eq_bF`) und K35a für jedes bᵢ (`bF_cancel`).
2. (4) steht in der Form „verschwindet ⟨·, z⟩ auf zwei unabhängigen Vektoren, so ist z = 0“ (`syz_pair_zero`, `ker_pairR_le_one`). Der Beweis ergänzt die zwei Vektoren mit dem Kreuzprodukt zu einer Basis (`exists_det_ne`) und kürzt b₂ nach K35a.
3. (5) ist `syz_two_false`: Zwei unabhängige Syzygien über einem X ≤ W mit dim X ≤ 2 gibt es nicht. Für dim X = 2 kommt das aus `syz_bound` und `degree_two_growth`, für dim X = 1 aus `degree_one_growth`.
4. §1.2 (`singular_pencil_false`) folgt (6)–(10). Die Determinante wird in Koordinaten auf W gerechnet. Dazu dient eine lineare Abbildung κ : V → F³, die auf W injektiv ist (`exists_coordW`, `zMat`). Für die zwei Werte T in (7) nehme ich nicht das Paar (x, y), sondern (x, x + y) mit zwei Werten T ∉ {0, −1}. Grund: Aus „det(A + tB) = 0 für alle t“ folgt det B = 0 nicht ohne Koeffizientenvergleich, und in Charakteristik 2 fallen T = 1 und T = −1 zusammen. Im unabhängigen Fall von (7) liegen alle sechs Koeffizienten in span(u, v) (`third_mem_of_det`), gegen (5). Im abhängigen Fall gibt der Vektor h aus (9) nach zweimaligem Kürzen ein h ≠ 0 in I.
5. §1.3 (`bad_lines`): Bei det(A + tB) ≢ 0 (als Polynom über F) sind die schlechten Geraden ker⟨·, y⟩ und ker⟨·, x + ty⟩ für die Nullstellen t. Im identisch singulären Fall gibt es nach §1.2 einen gemeinsamen Kernvektor p von x und y, und jede schlechte Gerade ist F·p. Die Ebene (`good_plane`) wird mit `Submodule.exists_forall_notMem_of_forall_ne_top` aus Mathlib gewählt (endliche Vereinigung echter Unterräume über unendlichem Körper). Statt W_p ≠ W_q liefert `good_plane` direkt dim(W_p ∩ W_q) ≤ 1.
6. §2: Statt (F²)³ ist der Parameterraum K ⊆ Syz(W)³ (`syzCube`, `sumD`). Gebraucht wird nur dim K ≥ 3 (Rang und Kern), nicht dim K = 3. Den Kern von ev_b (14) liefert `evb_kernel` über R⁻¹. (18) ist `hComp_sum_sq` mit beliebigem b₀ und gewöhnlichem `linear_combination`; `syz_pair_triple_mem_DH` wird nicht benutzt. (19) und das Inverse durch eintragsweises Quadrieren stehen in `frob_inv`, `diag_of_new`, `back_of_new` und `new_mem_E`.

| Satz | Zeile | Inhalt |
|---|---|---|
| `sum_R_bF`, `ev_eq_bF`, `comp_eq_pair` | 84, 94, 104 | Koordinatenwechsel: Σᵢ Rᵢⱼbᵢ = aⱼ, Σⱼ aⱼzⱼ = Σᵢ bᵢ⟨Rᵢ, z⟩, zⱼ = Σᵢ (R⁻¹)ⱼᵢ⟨Rᵢ, z⟩ |
| `bF_cancel` | 121 | K35a für bᵢ: bᵢw = 0, w ∈ J ⇒ w = 0 |
| `syz_pair_zero` | 149 | (4): ⟨R₀, z⟩ = ⟨R₁, z⟩ = 0, R invertierbar ⇒ z = 0 |
| `exists_det_ne` | 163 | Ergänzung zweier unabhängiger Vektoren zu einer invertierbaren Matrix |
| `syz_two_false` | 177 | (5): keine zwei unabhängigen Syzygien über X ≤ W, dim X ≤ 2 |
| `exists_coordW` | 205 | Koordinaten V → F³, injektiv auf W |
| `third_mem_of_det` | 244 | det(b, a, c) = 0, a, b unabhängig ⇒ c ∈ span(a, b) |
| `singular_pencil_false` | 277 | §1.2, (6)–(10): verschiedene Kerngeraden im singulären Büschel ⇒ Widerspruch zu w = 0 |
| `ker_pairR_le_one` | 463 | dim ker⟨·, z⟩ ≤ 1 für z ≠ 0 |
| `finrank_syzW_two` | 483 | dim Syz(W) = 2 |
| `bad_lines` | 517 | §1.3: endlich viele Geraden enthalten alle Kernvektoren nichtnulliger Syzygien |
| `good_plane` | 663 | (11)/(12): R mit ⟨p, ·⟩, ⟨q, ·⟩ injektiv, ⟨p, z⟩, ⟨q, z⟩ unabhängig für z ≠ 0, dim(W_p ∩ W_q) ≤ 1 |
| `frob_inv` | 768 | Σⱼ Rₖⱼ²(R⁻¹)ⱼᵢ² = δₖᵢ in Charakteristik 2 |
| `diag_of_new` | 791 | (19): Σᵢ bᵢ²hᵢ = 0 ⇒ (Σᵢ (R⁻¹)ⱼᵢ²hᵢ)ⱼ ist eine Diagonalrelation |
| `new_mem_E` | 810 | §2.2: dann liegt jedes hᵢ in E |
| `evb_kernel` | 825 | (14): Kern von ev_b auf W³ |
| `hComp_sum_sq` | 899 | (17)/(18) mit beliebigem b₀ |
| `c16_w0_no_small_DE` | 935 | §4: `Moves`, `Scaled`, 2 = 0, dim H = 7, dim W = 3, dim I = 0, E ≤ H mit allen Komponenten von D_H ⇒ 5 ≤ dim E |
| `c16_w0_R1_false` | 1063 | Eingänge von `c16_w0_R1_DE_eq_DH'` ⇒ `False` (5 ≤ dim E = 7 − 3) |

### Ziel 2: Zweigliste für B = 3

**hergeleitet (Prosa)** — `c16_B3_char_two_false` (1085): B = 3, 2 = 0, `FiberProp M` ⇒ `False`. `c16_B3_char_two_w_zero` gibt w = 0, `c16_B3_branch_any` eine gute Richtung mit R ≤ 1. R = 0 fällt mit `c16_B3_char_two_R0_false`. Bei R = 1 ist der Y-Linien-Zweig (R = 0) ausgeschlossen, und der Zweig ν = 0 liefert u = 2, q = 1 und dim EE = 1 für `c16_w0_R1_false`. Dazu `c16_B3_char_two_false_of_alg` (1098) mit `FiberProp alg`. `c16_B_ne_three_any` (1105) setzt das mit `c16_B_ne_three` (2 ≠ 0) zu B ≠ 3 über jedem Körper zusammen. B = 2 und B = 4 schließen `c16_B_ne_two` und `c16_B_ne_four_of_alg` ohne Annahme an die Charakteristik aus.

### Ziel 3: Hauptsatz über jedem Körper

**hergeleitet (Prosa)** — `YangBounds.yang_plus_one_sixteen_algorithm_length_any` (1123) und `YangBounds.lower_bound_yang_plus_one_sixteen_any` (1135): 24·16 + 7 ≤ 5·R_K(⟨3,2,16⟩) für jeden Körper K. Der Beweis folgt `yang_plus_one_sixteen_algorithm_length` aus `SlopeSixteen.lean`. Die Fallunterscheidung nach 2 = 0 steckt in `c16_B_ne_three_any` und läuft über dem Körper des bewegten Rahmens. `lower_bound_yang_plus_one_sixteen` wird daher nicht aufgerufen, sein Beweisgang aber übernommen.

**hergeleitet (Prosa)** — Challenge `ChallengeYangPlusOneSixteenAny.lean` und Solution `SolutionYangPlusOneSixteenAny.lean` nach dem Muster der Pakete 14 und 17. Satz `MatMulRank.rank_three_two_yang_plus_one_sixteen_any (K : Type u) [Field K] : 24 * 16 + 7 ≤ 5 * tensorRank K 3 2 16`, ohne `(2 : K) ≠ 0`. Die Challenge unterscheidet sich von `ChallengeYangPlusOneSixteen.lean` nur in Kopfzeile, Satzname und Wegfall von `hTwo` (`diff`: Zeilen 10, 50, 56, 57).

### Build, Axiome, Probe

**übernommen (Quelle)** — Toolchain v4.36.0 als Archiv `lean-4.36.0-linux.tar.zst` von den GitHub-Releases, im Notizordner entpackt und vorn in den `PATH` gesetzt. Mathlib `fc4f59e` über `lake exe cache get`, `lakefile.toml` und `lake-manifest.json` unverändert. Nach `lean/YangBounds/` kopiert: die 22 Dateien der Kopierliste des Abschnitts „Restlücken in Charakteristik 2“ (mit `paket-f/SlopeDimensionsIntegrated.lean` als `SlopeDimensions.lean`, dazu `SlopeSixteenCharTwo`, `-Close`, `-Yline`, `-Wzero`) und die neue Datei. Challenge und Solution nach `lean/MatMulRank/`. Befehle aus `lean/`:

| Befehl | Exitcode | Dauer |
|---|---|---|
| `timeout 1700 lake build YangBounds.SlopeSixteenCharTwoWzero` (Abhängigkeiten) | 0 | 3 min 43 s |
| `timeout 1700 lake build YangBounds.SlopeSixteenCharTwoWzeroR1 MatMulRank.SolutionYangPlusOneSixteenAny` (vorher `.lake/build/{lib/lean,ir}/YangBounds/SlopeSixteenCharTwoWzeroR1.*` gelöscht) | 0 | 1 min 22 s, davon `Built YangBounds.SlopeSixteenCharTwoWzeroR1 (15s)` |
| `lake env lean MatMulRank/ChallengeYangPlusOneSixteenAny.lean` | 0 | nicht gemessen |
| `lake env lean MatMulRank/SolutionYangPlusOneSixteenAny.lean` | 0 | nicht gemessen |
| `lake env lean ../erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoWzeroR1Probe.lean` | 0 | nicht gemessen |

Schluss der Bau-Ausgabe:

```
info: MatMulRank/SolutionYangPlusOneSixteenAny.lean:22:0: MatMulRank.rank_three_two_yang_plus_one_sixteen_any.{u} (K : Type u) [Field K] :
  24 * 16 + 7 ≤ 5 * MatMulRank.tensorRank K 3 2 16
info: MatMulRank/SolutionYangPlusOneSixteenAny.lean:23:0: 'MatMulRank.rank_three_two_yang_plus_one_sixteen_any' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (5459 jobs).
```

**übernommen (Quelle)** — Warnungen und Axiome:
- Die Bau-Ausgabe enthält keine Warnung zu `SlopeSixteenCharTwoWzeroR1.lean` oder `SolutionYangPlusOneSixteenAny.lean`. Die übrigen Warnungen stammen aus vorhandenen Dateien unter `lean/YangBounds/`.
- `SlopeSixteenCharTwoWzeroR1.lean` hat ab Zeile 1141 26 `#print axioms`-Zeilen, alle mit genau `[propext, Classical.choice, Quot.sound]`: `pairV_mem`, `bF_cancel`, `bF_mul_mem`, `syz_pair_zero`, `exists_det_ne`, `syz_two_false`, `exists_coordW`, `third_mem_of_det`, `singular_pencil_false`, `ker_pairR_le_one`, `finrank_syzW_two`, `bad_lines`, `good_plane`, `frob_inv`, `back_of_new`, `diag_of_new`, `new_mem_E`, `evb_kernel`, `hComp_sum_sq`, `c16_w0_no_small_DE`, `c16_w0_R1_false`, `c16_B3_char_two_false`, `c16_B3_char_two_false_of_alg`, `c16_B_ne_three_any`, `YangBounds.yang_plus_one_sixteen_algorithm_length_any`, `YangBounds.lower_bound_yang_plus_one_sixteen_any`. Die Solution meldet für `rank_three_two_yang_plus_one_sixteen_any` ebenfalls genau diese drei Axiome.
- `grep -nE "sorry|admit|native_decide|^axiom|opaque"` auf `SlopeSixteenCharTwoWzeroR1.lean` und `SolutionYangPlusOneSixteenAny.lean`: Exitcode 1, keine Treffer.
- Die Challenge enthält wie vorgesehen genau ein `sorry` (Zeile 52), mit der Warnung `declaration uses 'sorry'` und der Axiomzeile `[propext, sorryAx, Classical.choice, Quot.sound]`.

### Aussagen-Abgleich

**übernommen (Quelle)**:
- Aus den getrennten Läufen von Challenge und Solution wurde die `#check`-Ausgabe (zwei Zeilen, ohne Dateipräfix und ohne Axiomzeile) herausgeschnitten. `cmp` endete mit Exitcode 0. Gemeinsame Ausgabe:

```
MatMulRank.rank_three_two_yang_plus_one_sixteen_any.{u} (K : Type u) [Field K] :
  24 * 16 + 7 ≤ 5 * MatMulRank.tensorRank K 3 2 16
```

- Der Block von `-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS` (33 Zeilen) in `ChallengeYangPlusOneSixteenAny.lean` ist bytegleich mit `lean/MatMulRank/Challenge.lean`, `lean/MatMulRank/Definitions.lean` und `paket-17/ChallengeSlope40283.lean` (`cmp`, je Exitcode 0). SHA-256 des Blocks ohne abschließenden Zeilenumbruch: `7403d8085c34213b33f9d9bd588a82d5aa64f251f2281188fb47f7e4035967de`, wie in den Berichten 14 und 17.

### Probe über ZMod 2 und ZMod 3

**übernommen (Quelle)** — `SlopeSixteenCharTwoWzeroR1Probe.lean` (nicht Teil des Builds) importiert `MatMulRank.SolutionYangPlusOneSixteenAny` und `Mathlib.Algebra.Field.ZMod`. Inhalt: `(2 : ZMod 2) = 0` und `(2 : ZMod 3) ≠ 0` per `decide`; `example` mit `MatMulRank.rank_three_two_yang_plus_one_sixteen_any` und `YangBounds.lower_bound_yang_plus_one_sixteen_any` je für `ZMod 2` und `ZMod 3`; `#check` mit `ZMod 2` für `c16_w0_no_small_DE`, `c16_w0_R1_false`, `c16_B3_char_two_false`, `c16_B3_char_two_false_of_alg`, `c16_B_ne_three_any`, `singular_pencil_false`, `good_plane`, `new_mem_E` und mit `ZMod 3` für `c16_B_ne_three_any`, `good_plane`. Exitcode 0, 138 Ausgabezeilen ohne `error`, `warning` und `sorry`. Anders als in den früheren Proben ist der Hauptsatz für `ZMod 2` und `ZMod 3` hier selbst instanziiert.

### Prüfsummen (SHA-256)

```
79557733f5a8631ec6bf19f6ef5184702ac5a9977784b2e1fe291de1c6fcad19  erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoWzeroR1.lean
0341cd9b33a80c123af2c947b8613deaba54477e92daa28199d85c3a80571c4e  erkundung/steigung-150-31/lean/paket-16/ChallengeYangPlusOneSixteenAny.lean
cc25361f5cde1609a6534af03b92d6eeefd96aa5e9f3ee35ae0bb6f8fecb7fa6  erkundung/steigung-150-31/lean/paket-16/SolutionYangPlusOneSixteenAny.lean
bc8a185314d221b96982a5bc0cbf8865928709500e93c5290a0499fc98c03d2b  erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoWzeroR1Probe.lean
92fe929ab9bb9ce8415ec3473e091eae0c675e554b5793f2f91d861c7ffedcbb  erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoWzero.lean
fc2c1e3968f67c5b114f94a9078fa67bccc321402728925a52b62a023530c247  erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoYline.lean
06bfe1d32303a880df0b5e94626367e2c782f35252d44a5b852a2344c3fcf6f7  erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoClose.lean
3681b3b14f67da837154cd27f5ab86a30a8cb5b7d8ff69117364498c9717d62c  erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwo.lean
938d3004289e91b06d812da8236bbb65033e4a48035a030f8d070d2126cc5c73  erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean
```

**übernommen (Quelle)** — Die letzten fünf Dateien sind unverändert, ihre Prüfsummen stimmen mit denen des vorigen Abschnitts überein.

### Aufräumen

**übernommen (Quelle)** — Die 25 Kopien unter `lean/` (22 Abhängigkeiten, die neue Datei, Challenge und Solution) wurden mit `cmp` gegen ihre Quellen geprüft (alle gleich) und gelöscht. Unter `lean/` zeigt `git status` danach keine Änderung.

### Offen

**offen** — Die Prosa und die neuen Lean-Sätze sind ungeprüft. Ein Prüfer nach Abschnitt 5 des Protokolls hat weder die Aussagen noch den Build nachvollzogen. Der Build lief nur in dieser Sitzung, nicht in Actions.

### Verbrauch

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Ein Block ab 19:30 UTC, Abschluss gegen 20:00 UTC. Kein Lean-Lauf dauerte länger als 30 Minuten.
