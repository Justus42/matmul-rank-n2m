Außerhalb der Stufen, ungeprüft, kein Status.

# Öffentliche Sätze und Obergrenze

Grundlage ist `main` bei `eb65231a0328becf52efda5abcd23cb15508c2b0`. Die Läufe fanden am 3. Dezember 2026 in einer separaten Arbeitskopie statt.

## Verfahren und Sätze

`Upper3x2x9.lean` verwendet das vorhandene Hopcroft–Kerr-Verfahren der Länge 30 und dessen ersten Block der Länge 15. Der erste Block verwendet aus den vorhandenen ganzzahligen Tabellen die Produkte 1 bis 15 und die ersten drei Spalten von `v` und `w`. Lean prüft seine 324 Koeffizientengleichungen über `ℤ` mit `decide +kernel`. Der Ganzzahlcast überträgt die Identität auf jeden Körper. [Quelldaten](../../../../verfahren/3x2x6-r30-hk71.json) · [Lean-Modul](../../../../lean/YangBounds/Upper3x2x6.lean)

`BilinearAlgorithm.appendColumns` schränkt die rechte Matrix auf zwei disjunkte Spaltenblöcke ein, übernimmt die Linearformen auf der linken Matrix und füllt die Ausgabekoeffizienten jedes Blocks außerhalb seiner Spalten mit null auf. `tensorRank_le_add_columns` folgt für beliebige Zeilen- und innere Dimensionen aus zwei Minimalverfahren. `Upper3x2x9.algorithm` verwendet die konkrete Spaltenaufteilung `6 + 3` und hat Länge `30 + 15 = 45`. Der Satz `YangBounds.Upper3x2x9.rank_three_two_nine_le_45` gilt über jedem Körper. [Upper3x2x9.lean](Upper3x2x9.lean)

Die Solutions verwenden `MatMulRank.tensorRank_eq_yangBounds`. Für neun Spalten kommt die Untergrenze aus `rank_3_2_9`, für vierzehn aus `rank_3_2_14_any` und für zwanzig aus `rank_3_2_20`. Die Köpfe entsprechen dem Auftrag. Insbesondere hat der Satz für vierzehn Spalten keinen `hTwo`-Binder. [Solution329.lean](Solution329.lean) · [Solution3214.lean](Solution3214.lean) · [Solution3220.lean](Solution3220.lean)

T-51 bis T-54 verwenden die quadratische Kernungleichung und die beiden Dimensionsidentitäten. T-52 wählt eine gemeinsame Richtung auf dem bewegten Rahmen. T-53 wechselt zu `RatFunc K`, entfernt die Nullformen und skaliert. T-54 wendet die Längenschranke auf ein Minimalverfahren an. Der öffentliche Kopf für T-55 und T-56 folgt dem Bauplan. [Bauplan](../bauplan-606.md) · [SlopeQuadraticRank.lean](SlopeQuadraticRank.lean) · [SolutionQuadraticSlope.lean](SolutionQuadraticSlope.lean)

## Umgebung und Läufe

- Lean 4.36.0, x86_64-unknown-linux-gnu, Commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, Release
- Lake 5.0.0-src+611c117
- Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` aus `lean/lake-manifest.json`
- Python 3.12.14 mit `python3 -I -B`, Git 2.56.1, GNU diffutils 3.10, GNU coreutils 9.7

Die Toolchain wurde aus dem Lean-Release `v4.36.0` in das Arbeitsverzeichnis entpackt. `PATH` zeigte zuerst auf deren `bin/`. `MATHLIB_CACHE_DIR` lag im Arbeitsverzeichnis. `lake env lean --version` bezog die im Manifest festgelegten Abhängigkeiten. Die Kopien nach `lean/` dienten dem lokalen Lauf. `SlopeDimensionsIntegrated.lean` wurde für den importierten Modulnamen als `YangBounds/SlopeDimensions.lean` kopiert. Für jede Kopie lief `cmp` gegen die jeweilige Vorlage.

### Exitcodes

Die Zeilen beginnen mit dem Exitcode. Bei Wiederholungen steht die Anzahl in Klammern. Die Befehle mit `../erkundung/`, alle Lake-Befehle und die beiden Arten von `cmp` für die Vergleiche liefen aus `lean/`. `$lauf` steht für das temporäre Verzeichnis der Vergleichsausgaben.

```text
0  git clone --branch main --single-branch https://github.com/Justus42/matmul-rank-n2m.git /workspace/work/matmul-rank-n2m
0  git rev-parse HEAD
0  git ls-remote --heads origin main
0  git switch -c codex/oeffentliche-saetze-und-obergrenze
0  curl -fsSL https://github.com/leanprover/lean4/releases/download/v4.36.0/lean-4.36.0-linux.tar.zst | tar --zstd -xf - --strip-components=1 -C /workspace/work/lean-toolchain
0  lake --version
0  lean --version
0  lake env lean --version
0  python3 --version
0  git --version
0  cmp --version | head -1
0  sha256sum --version | head -1
0 (2×)  cp ../erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean YangBounds/SlopePolynomial.lean
0 (2×)  cmp ../erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean YangBounds/SlopePolynomial.lean
0 (2×)  cp ../erkundung/steigung-bauplan/paket-b/SlopeFrame.lean YangBounds/SlopeFrame.lean
0 (2×)  cmp ../erkundung/steigung-bauplan/paket-b/SlopeFrame.lean YangBounds/SlopeFrame.lean
0 (2×)  cp ../erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean YangBounds/SlopeErrorSpace.lean
0 (2×)  cmp ../erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean YangBounds/SlopeErrorSpace.lean
0 (2×)  cp ../erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean YangBounds/SlopeMovingRelations1.lean
0 (2×)  cmp ../erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean YangBounds/SlopeMovingRelations1.lean
0 (2×)  cp ../erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean YangBounds/SlopeDimensions.lean
0 (2×)  cmp ../erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean YangBounds/SlopeDimensions.lean
0 (2×)  cp ../erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean YangBounds/SlopeBrentFixed.lean
0 (2×)  cmp ../erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean YangBounds/SlopeBrentFixed.lean
0 (2×)  cp ../erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean YangBounds/SlopeBrentMoving.lean
0 (2×)  cmp ../erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean YangBounds/SlopeBrentMoving.lean
0 (2×)  cp ../erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean YangBounds/SlopeQuadratic.lean
0 (2×)  cmp ../erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean YangBounds/SlopeQuadratic.lean
0 (2×)  cp ../erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean YangBounds/SlopeQuadraticBound.lean
0 (2×)  cmp ../erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean YangBounds/SlopeQuadraticBound.lean
0 (2×)  cp ../erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean YangBounds/SlopeGrowth.lean
0 (2×)  cmp ../erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean YangBounds/SlopeGrowth.lean
0 (2×)  cp ../erkundung/steigung-150-31/lean/paket-5/SmallRanks.lean YangBounds/SmallRanks.lean
0 (2×)  cmp ../erkundung/steigung-150-31/lean/paket-5/SmallRanks.lean YangBounds/SmallRanks.lean
0 (2×)  cp ../erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean YangBounds/SlopeGrowthTwo.lean
0 (2×)  cmp ../erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean YangBounds/SlopeGrowthTwo.lean
0 (2×)  cp ../erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean YangBounds/SlopeFiberK52.lean
0 (2×)  cmp ../erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean YangBounds/SlopeFiberK52.lean
0 (2×)  cp ../erkundung/steigung-150-31/lean/paket-7/SmallRanksNine.lean YangBounds/SmallRanksNine.lean
0 (2×)  cmp ../erkundung/steigung-150-31/lean/paket-7/SmallRanksNine.lean YangBounds/SmallRanksNine.lean
0 (2×)  cp ../erkundung/steigung-150-31/lean/paket-7/SmallRanksAnyChar.lean YangBounds/SmallRanksAnyChar.lean
0 (2×)  cmp ../erkundung/steigung-150-31/lean/paket-7/SmallRanksAnyChar.lean YangBounds/SmallRanksAnyChar.lean
0 (3×)  cp ../erkundung/steigung-150-31/lean/paket-8/Challenge3214.lean MatMulRank/Challenge3214.lean
0 (3×)  cmp ../erkundung/steigung-150-31/lean/paket-8/Challenge3214.lean MatMulRank/Challenge3214.lean
0 (3×)  cp ../erkundung/steigung-150-31/lean/paket-8/Challenge3220.lean MatMulRank/Challenge3220.lean
0 (3×)  cmp ../erkundung/steigung-150-31/lean/paket-8/Challenge3220.lean MatMulRank/Challenge3220.lean
0 (3×)  cp ../erkundung/steigung-150-31/lean/paket-8/Challenge329.lean MatMulRank/Challenge329.lean
0 (3×)  cmp ../erkundung/steigung-150-31/lean/paket-8/Challenge329.lean MatMulRank/Challenge329.lean
0 (3×)  cp ../erkundung/steigung-150-31/lean/paket-8/Solution3214.lean MatMulRank/Solution3214.lean
0 (3×)  cmp ../erkundung/steigung-150-31/lean/paket-8/Solution3214.lean MatMulRank/Solution3214.lean
0 (3×)  cp ../erkundung/steigung-150-31/lean/paket-8/Solution3220.lean MatMulRank/Solution3220.lean
0 (3×)  cmp ../erkundung/steigung-150-31/lean/paket-8/Solution3220.lean MatMulRank/Solution3220.lean
0 (3×)  cp ../erkundung/steigung-150-31/lean/paket-8/Solution329.lean MatMulRank/Solution329.lean
0 (3×)  cmp ../erkundung/steigung-150-31/lean/paket-8/Solution329.lean MatMulRank/Solution329.lean
0 (5×)  cp ../erkundung/steigung-150-31/lean/paket-8/Upper3x2x9.lean YangBounds/Upper3x2x9.lean
0 (5×)  cmp ../erkundung/steigung-150-31/lean/paket-8/Upper3x2x9.lean YangBounds/Upper3x2x9.lean
0 (2×)  cmp $lauf/block-original.txt $lauf/block-Challenge3214.txt
0 (2×)  cmp $lauf/block-original.txt $lauf/block-Challenge3220.txt
0 (2×)  cmp $lauf/block-original.txt $lauf/block-Challenge329.txt
0 (2×)  cp ../erkundung/steigung-150-31/lean/paket-8/ChallengeQuadraticSlope.lean MatMulRank/ChallengeQuadraticSlope.lean
0 (2×)  cmp ../erkundung/steigung-150-31/lean/paket-8/ChallengeQuadraticSlope.lean MatMulRank/ChallengeQuadraticSlope.lean
0 (2×)  cp ../erkundung/steigung-150-31/lean/paket-8/SlopeQuadraticRank.lean YangBounds/SlopeQuadraticRank.lean
0 (2×)  cmp ../erkundung/steigung-150-31/lean/paket-8/SlopeQuadraticRank.lean YangBounds/SlopeQuadraticRank.lean
0 (2×)  cp ../erkundung/steigung-150-31/lean/paket-8/SolutionQuadraticSlope.lean MatMulRank/SolutionQuadraticSlope.lean
0 (2×)  cmp ../erkundung/steigung-150-31/lean/paket-8/SolutionQuadraticSlope.lean MatMulRank/SolutionQuadraticSlope.lean
0  cmp $lauf/block-original.txt $lauf/block-ChallengeQuadraticSlope.txt
0  lake exe cache get Mathlib.Algebra.Algebra.Bilinear \
    Mathlib.Algebra.BigOperators.Fin \
    Mathlib.Algebra.BigOperators.Ring.Finset \
    Mathlib.Algebra.DualNumber \
    Mathlib.Algebra.Field.Defs \
    Mathlib.Algebra.Module.LinearMap.Defs \
    Mathlib.Algebra.MvPolynomial.CommRing \
    Mathlib.Algebra.MvPolynomial.Degrees \
    Mathlib.Algebra.MvPolynomial.Funext \
    Mathlib.Algebra.Order.Floor.Semiring \
    Mathlib.Algebra.Polynomial.Taylor \
    Mathlib.Data.Fin.VecNotation \
    Mathlib.Data.Fintype.Pigeonhole \
    Mathlib.Data.Int.Cast.Lemmas \
    Mathlib.Data.Matrix.Basic \
    Mathlib.Data.Matrix.Mul \
    Mathlib.Data.Rat.Floor \
    Mathlib.FieldTheory.IsAlgClosed.AlgebraicClosure \
    Mathlib.FieldTheory.IsAlgClosed.Basic \
    Mathlib.FieldTheory.RatFunc.AsPolynomial \
    Mathlib.FieldTheory.RatFunc.Basic \
    Mathlib.LinearAlgebra.Basis.VectorSpace \
    Mathlib.LinearAlgebra.Charpoly.Basic \
    Mathlib.LinearAlgebra.Determinant \
    Mathlib.LinearAlgebra.Dimension.Constructions \
    Mathlib.LinearAlgebra.Dimension.RankNullity \
    Mathlib.LinearAlgebra.Dual.Lemmas \
    Mathlib.LinearAlgebra.Eigenspace.Minpoly \
    Mathlib.LinearAlgebra.Eigenspace.Triangularizable \
    Mathlib.LinearAlgebra.FiniteDimensional.Lemmas \
    Mathlib.LinearAlgebra.LinearIndependent.Lemmas \
    Mathlib.LinearAlgebra.Matrix.Nondegenerate \
    Mathlib.LinearAlgebra.Matrix.NonsingularInverse \
    Mathlib.LinearAlgebra.Matrix.Rank \
    Mathlib.LinearAlgebra.Matrix.ToLin \
    Mathlib.LinearAlgebra.Matrix.ToLinearEquiv \
    Mathlib.LinearAlgebra.Pi \
    Mathlib.LinearAlgebra.Quotient.Basic \
    Mathlib.Order.Lattice.Nat \
    Mathlib.RingTheory.Derivation.Basic \
    Mathlib.RingTheory.Localization.FractionRing \
    Mathlib.RingTheory.MvPolynomial.Basic \
    Mathlib.RingTheory.MvPolynomial.Homogeneous \
    Mathlib.RingTheory.MvPolynomial.MonomialOrder.DegLex \
    Mathlib.RingTheory.Polynomial.Basic \
    Mathlib.RingTheory.Polynomial.UniqueFactorization \
    Mathlib.Tactic.FieldSimp \
    Mathlib.Tactic.FinCases \
    Mathlib.Tactic.Linarith \
    Mathlib.Tactic.LinearCombination \
    Mathlib.Tactic.NormNum \
    Mathlib.Tactic.Ring
1  lake env lean MatMulRank/Challenge329.lean
0 (2×)  lake env lean MatMulRank/Challenge329.lean
0 (2×)  lake env lean MatMulRank/Challenge3214.lean
0 (2×)  lake env lean MatMulRank/Challenge3220.lean
0 (2×)  lake env lean MatMulRank/ChallengeQuadraticSlope.lean
0  cmp $lauf/block-original.txt $lauf/block-Definitions.txt
0  cmp $lauf/block-original.txt $lauf/block-ChallengeSlope.txt
1 (2×)  lake env lean YangBounds/Upper3x2x9.lean
0  lake env lean YangBounds/Upper3x2x9.lean
0  lake build YangBounds.Upper3x2x9
0  lake build YangBounds.Upper3x2x6 YangBounds.SmallRanksNine YangBounds.SmallRanksAnyChar MatMulRank.Solution YangBounds.SlopeQuadraticBound
0  lake env lean YangBounds/SlopeQuadraticRank.lean
0  lake build YangBounds.SlopeQuadraticRank
0  lake env lean MatMulRank/Solution329.lean
0  cmp $lauf/check-Challenge329.txt $lauf/check-Solution329.txt
0  lake env lean MatMulRank/Solution3214.lean
0  cmp $lauf/check-Challenge3214.txt $lauf/check-Solution3214.txt
0  lake env lean MatMulRank/Solution3220.lean
0  cmp $lauf/check-Challenge3220.txt $lauf/check-Solution3220.txt
0  lake env lean MatMulRank/SolutionQuadraticSlope.lean
0  cmp $lauf/check-ChallengeQuadraticSlope.txt $lauf/check-SolutionQuadraticSlope.txt
0  git ls-files -- YangBounds/SlopePolynomial.lean YangBounds/SlopeFrame.lean YangBounds/SlopeErrorSpace.lean YangBounds/SlopeMovingRelations1.lean YangBounds/SlopeDimensions.lean YangBounds/SlopeBrentFixed.lean YangBounds/SlopeBrentMoving.lean YangBounds/SlopeQuadratic.lean YangBounds/SlopeQuadraticBound.lean YangBounds/SlopeGrowth.lean YangBounds/SmallRanks.lean YangBounds/SlopeGrowthTwo.lean YangBounds/SlopeFiberK52.lean YangBounds/SmallRanksNine.lean YangBounds/SmallRanksAnyChar.lean MatMulRank/Challenge3214.lean MatMulRank/Challenge3220.lean MatMulRank/Challenge329.lean MatMulRank/ChallengeQuadraticSlope.lean YangBounds/SlopeQuadraticRank.lean MatMulRank/Solution3214.lean MatMulRank/Solution3220.lean MatMulRank/Solution329.lean MatMulRank/SolutionQuadraticSlope.lean YangBounds/Upper3x2x9.lean
0  rm -- YangBounds/SlopePolynomial.lean YangBounds/SlopeFrame.lean YangBounds/SlopeErrorSpace.lean YangBounds/SlopeMovingRelations1.lean YangBounds/SlopeDimensions.lean YangBounds/SlopeBrentFixed.lean YangBounds/SlopeBrentMoving.lean YangBounds/SlopeQuadratic.lean YangBounds/SlopeQuadraticBound.lean YangBounds/SlopeGrowth.lean YangBounds/SmallRanks.lean YangBounds/SlopeGrowthTwo.lean YangBounds/SlopeFiberK52.lean YangBounds/SmallRanksNine.lean YangBounds/SmallRanksAnyChar.lean MatMulRank/Challenge3214.lean MatMulRank/Challenge3220.lean MatMulRank/Challenge329.lean MatMulRank/ChallengeQuadraticSlope.lean YangBounds/SlopeQuadraticRank.lean MatMulRank/Solution3214.lean MatMulRank/Solution3220.lean MatMulRank/Solution329.lean MatMulRank/SolutionQuadraticSlope.lean YangBounds/Upper3x2x9.lean
0  git status --porcelain -- lean/
0  git diff --exit-code HEAD
0  sha256sum erkundung/steigung-150-31/lean/paket-8/Challenge3214.lean erkundung/steigung-150-31/lean/paket-8/Challenge3220.lean erkundung/steigung-150-31/lean/paket-8/Challenge329.lean erkundung/steigung-150-31/lean/paket-8/ChallengeQuadraticSlope.lean erkundung/steigung-150-31/lean/paket-8/SlopeQuadraticRank.lean erkundung/steigung-150-31/lean/paket-8/Solution3214.lean erkundung/steigung-150-31/lean/paket-8/Solution3220.lean erkundung/steigung-150-31/lean/paket-8/Solution329.lean erkundung/steigung-150-31/lean/paket-8/SolutionQuadraticSlope.lean erkundung/steigung-150-31/lean/paket-8/Upper3x2x9.lean erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean erkundung/steigung-bauplan/paket-b/SlopeFrame.lean erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean erkundung/steigung-150-31/lean/paket-5/SmallRanks.lean erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean erkundung/steigung-150-31/lean/paket-7/SmallRanksNine.lean erkundung/steigung-150-31/lean/paket-7/SmallRanksAnyChar.lean lean/lean-toolchain lean/lakefile.toml lean/lake-manifest.json lean/MatMulRank/Challenge.lean lean/MatMulRank/Definitions.lean lean/MatMulRank/Solution.lean lean/YangBounds/Upper3x2x6.lean verfahren/3x2x6-r30-hk71.json erkundung/steigung-bauplan/paket-f/ChallengeSlope.lean erkundung/steigung-150-31/lean/bauplan-606.md
0  sha256sum block-original.txt check-Challenge329.txt check-Challenge3214.txt check-Challenge3220.txt check-ChallengeQuadraticSlope.txt
0  rg -n '\bsorry\b' erkundung/steigung-150-31/lean/paket-8/Challenge3214.lean erkundung/steigung-150-31/lean/paket-8/Challenge3220.lean erkundung/steigung-150-31/lean/paket-8/Challenge329.lean erkundung/steigung-150-31/lean/paket-8/ChallengeQuadraticSlope.lean erkundung/steigung-150-31/lean/paket-8/SlopeQuadraticRank.lean erkundung/steigung-150-31/lean/paket-8/Solution3214.lean erkundung/steigung-150-31/lean/paket-8/Solution3220.lean erkundung/steigung-150-31/lean/paket-8/Solution329.lean erkundung/steigung-150-31/lean/paket-8/SolutionQuadraticSlope.lean erkundung/steigung-150-31/lean/paket-8/Upper3x2x9.lean
```
Der erste Challenge-Lauf verwendete die in dieser Lean-Version unbekannte Option `pp.width`. Die Ausgaben des Schlusslaufs verwenden die Standardformatierung. Die beiden ersten Läufe der Obergrenze meldeten zunächst einen Sichtbarkeitsfehler privater Hilfsdefinitionen und danach eine fehlende Vereinfachung beim Zugriff auf eine Teilmatrix. Die endgültige Datei verwendet `public section` und `restrictColumns_apply`. Beim Bau vorhandener Abhängigkeiten erschienen Linter-Hinweise.

## Aussagen-Abgleich

Für `cmp` wurden die `#check`-Zeilen einschließlich aller eingerückten Fortsetzungszeilen unverändert als Bytes aus den separaten Lean-Ausgaben übernommen. Warn- und Axiomausgaben blieben in den Laufprotokollen. Der Definitionsvergleich erfasst vom ersten Byte der BEGIN-Markierungszeile bis einschließlich des Zeilenumbruchs der END-Markierungszeile. Alle Vergleiche der Satzköpfe ergaben Exitcode 0. Die Definitionsblöcke der vier Challenges, aus `MatMulRank/Definitions.lean` und aus `ChallengeSlope.lean` ergaben je gegen `lean/MatMulRank/Challenge.lean` Exitcode 0.

```text
MatMulRank.rank_three_two_nine_eq_45.{u} (K : Type u) [Field K] (hTwo : 2 ≠ 0) : MatMulRank.tensorRank K 3 2 9 = 45
MatMulRank.rank_three_two_fourteen_ge_69.{u} (K : Type u) [Field K] : 69 ≤ MatMulRank.tensorRank K 3 2 14
MatMulRank.rank_three_two_twenty_ge_98.{u} (K : Type u) [Field K] (hTwo : 2 ≠ 0) : 98 ≤ MatMulRank.tensorRank K 3 2 20
MatMulRank.rank_three_two_quadratic_slope_lower_bound.{u} (K : Type u) [Field K] (hTwo : 2 ≠ 0) (m : ℕ) :
  606 * m ≤ 125 * MatMulRank.tensorRank K 3 2 m
```

```text
9adb1396197999ae47594f42cf24aace40d942f56286dbce8bd5d1d47f74ec8a  block-original.txt
7e453cf934d6e9a7237b24cb35cdaf994396d06a8167de8a007687a834865f5c  check-Challenge329.txt
01f037128bf3e0cb4a2b1ed483f93af9529c0e21db688e66d2d647268095ea24  check-Challenge3214.txt
27ebba60c0680c7a5729a5cfd29bb8d20f8b99e2c355394abbfc9d2c56001c7d  check-Challenge3220.txt
c56edd75b91eca434ef9776cefa6f0529b397e1f469f79fa2b9dd255059e921c  check-ChallengeQuadraticSlope.txt
```
## Axiomausgaben und Satzplätze

Die folgenden Ausgaben stammen aus den jeweiligen erfolgreichen direkten Läufen. Das erlaubte `sorry` steht jeweils im Satzplatz der angegebenen Challenge. Die Solutions und die beiden YangBounds-Module verwenden ausschließlich Lean-Standardaxiome.

```text
Challenge3220.lean:53:  sorry
ChallengeQuadraticSlope.lean:53:  sorry
Challenge329.lean:53:  sorry
Challenge3214.lean:52:  sorry
```

**Challenge3214.lean**

```text
'MatMulRank.rank_three_two_fourteen_ge_69' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
```

**Challenge3220.lean**

```text
'MatMulRank.rank_three_two_twenty_ge_98' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
```

**Challenge329.lean**

```text
'MatMulRank.rank_three_two_nine_eq_45' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
```

**ChallengeQuadraticSlope.lean**

```text
'MatMulRank.rank_three_two_quadratic_slope_lower_bound' depends on axioms: [propext,
 sorryAx,
 Classical.choice,
 Quot.sound]
```

**SlopeQuadraticRank.lean**

```text
'YangBounds.Slope.Brent.quadratic_master' depends on axioms: [propext, Classical.choice, Quot.sound]
'_private.YangBounds.SlopeQuadraticRank.0.YangBounds.Slope.Brent.two_ne_zero_in_ratFunc' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'YangBounds.Slope.Brent.scaled_quadratic_length_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.quadratic_algorithm_length_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.quadratic_rank_lower_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Solution3214.lean**

```text
'MatMulRank.rank_three_two_fourteen_ge_69' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Solution3220.lean**

```text
'MatMulRank.rank_three_two_twenty_ge_98' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Solution329.lean**

```text
'MatMulRank.rank_three_two_nine_eq_45' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**SolutionQuadraticSlope.lean**

```text
'MatMulRank.rank_three_two_quadratic_slope_lower_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Upper3x2x9.lean**

```text
'_private.YangBounds.Upper3x2x9.0.YangBounds.restrictColumns_apply' depends on axioms: [propext, Quot.sound]
'_private.YangBounds.Upper3x2x9.0.YangBounds.Upper3x2x9.tensor_identity_three' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'YangBounds.tensorRank_le_add_columns' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Upper3x2x9.rank_three_two_nine_le_45' depends on axioms: [propext, Classical.choice, Quot.sound]
```
## SHA-256 der Dateien

Die Prüfsummen gelten für die Paketdateien und die aufgeführten Vorlagen im Repo. Die temporären Kopien haben wegen der Bytevergleiche dieselben Prüfsummen. Der SHA-256 dieses Berichts steht in der PR-Beschreibung.

```text
4847822af77de221504689bf0aa6c494804fcecc6a7a9a2451543883c67e68a1  erkundung/steigung-150-31/lean/paket-8/Challenge3214.lean
526d4a49879b4e5ea319e3e6f98442f53ed8b7029f67e8daaa066b8a28f12ae9  erkundung/steigung-150-31/lean/paket-8/Challenge3220.lean
2e13bc81c93bd76dc9f4faa36ed097631d49c53493840bee8aad417bc56a7b6f  erkundung/steigung-150-31/lean/paket-8/Challenge329.lean
d91476a7edbe0f2b6fc4776425208c1ceff086825947eed15dbc0dcbb98bf827  erkundung/steigung-150-31/lean/paket-8/ChallengeQuadraticSlope.lean
4ecd71d7fc8c6b1ffa3a28807f056bff3d2e39c4c12ab3d732f35e89daeb3b93  erkundung/steigung-150-31/lean/paket-8/SlopeQuadraticRank.lean
9ed29279c8c814e632afd34ef5383f7c95cf042d4abf3222a1ea8bd5723c5a64  erkundung/steigung-150-31/lean/paket-8/Solution3214.lean
ccd90970534d5a0cbb3e34cb3e96d654dfcce0cf7c929034b1b6598e33cbe29f  erkundung/steigung-150-31/lean/paket-8/Solution3220.lean
a8ae3ebe1b8b4caee95b2cff3c0c03507a4e62bbbf09e3bf92a7c316defb7818  erkundung/steigung-150-31/lean/paket-8/Solution329.lean
66564a7244df4f69208419a62c7ae503986a603d02b06937b582c234ac700312  erkundung/steigung-150-31/lean/paket-8/SolutionQuadraticSlope.lean
6cab3f21fc72953abb9a648d64672ed34b200b9b3b7dfc27fa92b7a3d89b96c7  erkundung/steigung-150-31/lean/paket-8/Upper3x2x9.lean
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
14fba478f6aae23d7c6b773aa40e9088e98e57e5f8aa3b9daa58ed5cbe619519  erkundung/steigung-150-31/lean/paket-5/SmallRanks.lean
67c3cc72b79ae979dcafdbc19b661da2e6c11d7c4417ba776b51427da6aa6042  erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean
9d69951041c41c746cfb90e36e1d8f11bb63b730ffc6f9fa6b53316d5c47ff5c  erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean
3358b287e87d24586e532a96244a3a3e808392bf3de059a21b41c5558e4d867e  erkundung/steigung-150-31/lean/paket-7/SmallRanksNine.lean
64d2ce41c63d5ce4aba6b533dbd170f9690271e68a9101749a4448101a043321  erkundung/steigung-150-31/lean/paket-7/SmallRanksAnyChar.lean
582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a  lean/lean-toolchain
a19ec469f17e5d2b5ac0edf557f2ccd00fc4a85fb762d931088519d5fbc17787  lean/lakefile.toml
22ace114bd4f99c8096152e07a78c0f4eb5d227c42b9207e6f8fef30456c074c  lean/lake-manifest.json
66607db89055830218d4fce093498b587723eae650cbed65abfd96b0edc79b23  lean/MatMulRank/Challenge.lean
98eb2347b1c741c3683414fc0eb24547b3e1f6335901cecc1087cdbae656bb44  lean/MatMulRank/Definitions.lean
f6547d4cec1aa7bf25b7a4779d8fad3aeb0e6df8731fb34503ad107c6ab61d3c  lean/MatMulRank/Solution.lean
1a8764c09690a2e0f71ee4dcc90f2eadf90dc0db3cf0b2ed79bcd3ce60c6717a  lean/YangBounds/Upper3x2x6.lean
6c8fb92da3a05092040def6619c09798ee3352b65b6b869c1efe37622dd7ba16  verfahren/3x2x6-r30-hk71.json
1c94f66e10126b8d91bd965beb5c767e8d45846f780eaed87de5e17b60b4c5b9  erkundung/steigung-bauplan/paket-f/ChallengeSlope.lean
dff4f6701513d4286df1aa48dc97fbc6497fd02bd75683c88b014e552f82f620  erkundung/steigung-150-31/lean/bauplan-606.md
```
