Außerhalb der Stufen, ungeprüft, kein Status.

# Familienschranke eins über Yang

Grundlage ist `main` bei `ecc519b367970fb4751d3383933efb8432de95c1`. Die Lean-Läufe fanden am 3. Dezember 2026 in einer separaten Arbeitskopie statt.

## Formale Kette

`yang_plus_one_algorithm_length` wechselt zu `RatFunc K` und entfernt über `removeZeroAlpha` die Nullformen auf der linken Matrix. Die gekürzte Länge `r'` ist höchstens die ursprüngliche Länge. `YangN3.yang_theorem_one_proof` liefert zusammen mit `ceil_bound_iff` die Untergrenze `24 * m + 2 ≤ 5 * r'`. Die Annahme eines zu kurzen Ausgangsverfahrens liefert `5 * r' ≤ 24 * m + 6`. `Fam.frame_gen` liefert den skalierten Rahmen mit FE, auf den `exclude_yang_short_scaled` angewandt wird. [Muster T-75 und T-76](../bauplan-k52-m9.md)

`exclude_yang_short_scaled` überträgt FE auf den bewegten Rahmen und wählt dort eine gute Richtung. Auf demselben Rahmen liefern `moving_joint_budget` und `moving_direction_bound` die Voraussetzungen der Kernungleichung. Mit `ν ≥ 0` folgt `5s ≤ 12g + 24d + h*`. Für `d = 0` setzt der Satz K52 in die Dimensionsformel `dim S = r' − 3m − g` ein. [YangPlusOne.lean](YangPlusOne.lean)

Der arithmetische Hilfssatz verwendet `2 ≤ x = 5r' − 24m ≤ 6`, DIM1 und DIM3. Daraus folgen zunächst `s > 0` und dann, nach Anwendung von K39a, `s ≥ 2`. K39b liefert `v ≥ 3`. Die zwei Fälle für `d` ergeben den Widerspruch.

- Für `d = 0` ergeben K52 und DIM3 die Abschätzung `9m ≤ 19x ≤ 114`. Das widerspricht `17 ≤ m`.
- Für `d > 0` ergeben DIM1 und `v ≥ 3` die Werte `d = 1` und `g ≤ 1` sowie `v + g + h* ≤ 4`. Die Kernungleichung liefert mit DIM3 `3(m − x) ≤ 5v + 7g + 19d − 5e + h* ≤ 41`. Daher liegt `m − x` zwischen 11 und 13. Aus `m − x = 5(5m − r')` folgt die Teilbarkeit durch fünf.

`lower_bound_yang_plus_one` wendet die Längenschranke auf ein Minimalverfahren an. `MatMulRank.rank_three_two_yang_plus_one` folgt über `MatMulRank.tensorRank_eq_yangBounds`. Beide Köpfe entsprechen dem Auftrag. [SolutionYangPlusOne.lean](SolutionYangPlusOne.lean)

## Umgebung und Läufe

- Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
- Lake version 5.0.0-src+611c117 (Lean version 4.36.0)
- Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, wie in `lean/lake-manifest.json` festgelegt
- Python 3.12.14 mit `python3 -I -B` für die Prüfskripte im Arbeitsverzeichnis
- git version 2.56.1, cmp (GNU diffutils) 3.10, sha256sum (GNU coreutils) 9.7

Toolchain und Mathlib-Cache waren aus dem vorherigen Dateilauf verfügbar. Für den Bau wurden die unten aufgeführten Module bytegleich nach `lean/` kopiert. `SlopeDimensionsIntegrated.lean` verwendet dort den importierten Modulnamen `YangBounds/SlopeDimensions.lean`. Die Kopien waren temporär und wurden nach den Läufen entfernt.

### Befehle und Exitcodes

Die Zeilen beginnen mit dem Exitcode. Bei Wiederholungen steht die Anzahl in Klammern. `$lauf` steht für das temporäre Verzeichnis der Vergleichsausgaben. Die Git-Befehle unten begannen im Repo-Wurzelverzeichnis.

```text
0  git fetch origin main
0  git switch -c codex/familienschranke-eins-ueber-yang origin/main
0  git ls-remote --heads origin main
```

Aus `lean/`

```text
0  cp ../erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean YangBounds/SlopePolynomial.lean
0  cmp ../erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean YangBounds/SlopePolynomial.lean
0  cp ../erkundung/steigung-bauplan/paket-b/SlopeFrame.lean YangBounds/SlopeFrame.lean
0  cmp ../erkundung/steigung-bauplan/paket-b/SlopeFrame.lean YangBounds/SlopeFrame.lean
0  cp ../erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean YangBounds/SlopeErrorSpace.lean
0  cmp ../erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean YangBounds/SlopeErrorSpace.lean
0  cp ../erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean YangBounds/SlopeMovingRelations1.lean
0  cmp ../erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean YangBounds/SlopeMovingRelations1.lean
0  cp ../erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean YangBounds/SlopeDimensions.lean
0  cmp ../erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean YangBounds/SlopeDimensions.lean
0  cp ../erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean YangBounds/SlopeBrentFixed.lean
0  cmp ../erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean YangBounds/SlopeBrentFixed.lean
0  cp ../erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean YangBounds/SlopeBrentMoving.lean
0  cmp ../erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean YangBounds/SlopeBrentMoving.lean
0  cp ../erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean YangBounds/SlopeQuadratic.lean
0  cmp ../erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean YangBounds/SlopeQuadratic.lean
0  cp ../erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean YangBounds/SlopeQuadraticBound.lean
0  cmp ../erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean YangBounds/SlopeQuadraticBound.lean
0  cp ../erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean YangBounds/SlopeGrowth.lean
0  cmp ../erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean YangBounds/SlopeGrowth.lean
0  cp ../erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean YangBounds/SlopeGrowthTwo.lean
0  cmp ../erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean YangBounds/SlopeGrowthTwo.lean
0  cp ../erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean YangBounds/SlopeFiberK52.lean
0  cmp ../erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean YangBounds/SlopeFiberK52.lean
0  cp ../erkundung/steigung-150-31/lean/paket-9/ChallengeYangPlusOne.lean MatMulRank/ChallengeYangPlusOne.lean
0  cmp ../erkundung/steigung-150-31/lean/paket-9/ChallengeYangPlusOne.lean MatMulRank/ChallengeYangPlusOne.lean
0  cp ../erkundung/steigung-150-31/lean/paket-9/SolutionYangPlusOne.lean MatMulRank/SolutionYangPlusOne.lean
0  cmp ../erkundung/steigung-150-31/lean/paket-9/SolutionYangPlusOne.lean MatMulRank/SolutionYangPlusOne.lean
0 (2×)  cp ../erkundung/steigung-150-31/lean/paket-9/YangPlusOne.lean YangBounds/YangPlusOne.lean
0 (2×)  cmp ../erkundung/steigung-150-31/lean/paket-9/YangPlusOne.lean YangBounds/YangPlusOne.lean
0  cmp $lauf/block-original.txt $lauf/block-ChallengeYangPlusOne.txt
0  lake build YangBounds.SlopeGrowthTwo YangBounds.SlopeFiberK52 YangBounds.YangN3 MatMulRank.Solution
0 (2×)  lake env lean YangBounds/YangPlusOne.lean
0  cmp $lauf/block-original.txt $lauf/block-Definitions.txt
0  cmp $lauf/block-original.txt $lauf/block-Challenge329.txt
0  lake --version
0  lake env lean --version
0  git -C .lake/packages/mathlib rev-parse HEAD
0 (2×)  lake build YangBounds.YangPlusOne
0 (2×)  lake env lean MatMulRank/ChallengeYangPlusOne.lean
0 (2×)  lake env lean MatMulRank/SolutionYangPlusOne.lean
0 (2×)  cmp $lauf/check-ChallengeYangPlusOne.txt $lauf/check-SolutionYangPlusOne.txt
0  git ls-files -- YangBounds/SlopePolynomial.lean YangBounds/SlopeFrame.lean YangBounds/SlopeErrorSpace.lean YangBounds/SlopeMovingRelations1.lean YangBounds/SlopeDimensions.lean YangBounds/SlopeBrentFixed.lean YangBounds/SlopeBrentMoving.lean YangBounds/SlopeQuadratic.lean YangBounds/SlopeQuadraticBound.lean YangBounds/SlopeGrowth.lean YangBounds/SlopeGrowthTwo.lean YangBounds/SlopeFiberK52.lean MatMulRank/ChallengeYangPlusOne.lean MatMulRank/SolutionYangPlusOne.lean YangBounds/YangPlusOne.lean
0  rm -- YangBounds/SlopePolynomial.lean YangBounds/SlopeFrame.lean YangBounds/SlopeErrorSpace.lean YangBounds/SlopeMovingRelations1.lean YangBounds/SlopeDimensions.lean YangBounds/SlopeBrentFixed.lean YangBounds/SlopeBrentMoving.lean YangBounds/SlopeQuadratic.lean YangBounds/SlopeQuadraticBound.lean YangBounds/SlopeGrowth.lean YangBounds/SlopeGrowthTwo.lean YangBounds/SlopeFiberK52.lean MatMulRank/ChallengeYangPlusOne.lean MatMulRank/SolutionYangPlusOne.lean YangBounds/YangPlusOne.lean
```

Aus dem Repo-Wurzelverzeichnis

```text
0  git rev-parse HEAD
0  python3 --version
0  git --version
0  cmp --version
0  sha256sum --version
0  git status --porcelain -- lean/
0  git diff --exit-code HEAD
0  sha256sum erkundung/steigung-150-31/lean/paket-9/ChallengeYangPlusOne.lean erkundung/steigung-150-31/lean/paket-9/SolutionYangPlusOne.lean erkundung/steigung-150-31/lean/paket-9/YangPlusOne.lean erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean erkundung/steigung-bauplan/paket-b/SlopeFrame.lean erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean lean/lean-toolchain lean/lakefile.toml lean/lake-manifest.json lean/MatMulRank/Challenge.lean lean/MatMulRank/Definitions.lean lean/MatMulRank/Solution.lean lean/YangBounds/YangN3.lean lean/YangBounds/CeilBound.lean erkundung/steigung-150-31/lean/paket-8/Challenge329.lean erkundung/steigung-150-31/lean/bauplan-k52-m9.md
0  sha256sum --check --quiet $lauf/source-sha256.log
0  rg -n '\bsorry\b' erkundung/steigung-150-31/lean/paket-9/ChallengeYangPlusOne.lean erkundung/steigung-150-31/lean/paket-9/SolutionYangPlusOne.lean erkundung/steigung-150-31/lean/paket-9/YangPlusOne.lean
```

Aus `$lauf`

```text
0  sha256sum block-original.txt check-ChallengeYangPlusOne.txt
```

Der erste direkte Lauf von `YangPlusOne.lean` meldete einen unbenutzten Nichtnegativitätsbinder im arithmetischen Hilfssatz. Der Schlusslauf verwendet die kürzere Fassung. Der Bau vorhandener Abhängigkeiten gab Linter-Hinweise aus. Die Challenge meldete den vorgesehenen Satzplatz.

## Aussagen-Abgleich

Das Prüfskript übernahm aus beiden separaten Lean-Ausgaben die `#check`-Zeile mit allen eingerückten Fortsetzungszeilen unverändert als Bytes. `cmp` der beiden Ausgaben ergab Exitcode 0. Die gemeinsame Ausgabe lautet

```text
MatMulRank.rank_three_two_yang_plus_one.{u} (K : Type u) [Field K] (hTwo : 2 ≠ 0) (m : ℕ) (hm : 17 ≤ m) :
  24 * m + 7 ≤ 5 * MatMulRank.tensorRank K 3 2 m
```

Der Bytevergleich der Definitionsblöcke erfasste beide Markierungszeilen einschließlich ihrer Zeilenumbrüche. Die Blöcke der neuen Challenge, der Lösungsvorlage `MatMulRank/Definitions.lean` und von `paket-8/Challenge329.lean` ergaben jeweils gegen `lean/MatMulRank/Challenge.lean` Exitcode 0.

```text
9adb1396197999ae47594f42cf24aace40d942f56286dbce8bd5d1d47f74ec8a  block-original.txt
6e2103cf1d3c698dec3606bd5f2a135bb89ca056c3a036d3f81f1546051400c3  check-ChallengeYangPlusOne.txt
```

## Axiomausgaben und Satzplatz

Die folgenden Ausgaben stammen aus den abschließenden direkten Läufen. Das einzige `sorry` steht im Satzplatz der Challenge.

```text
ChallengeYangPlusOne.lean:53:  sorry
```

**YangPlusOne.lean**

```text
'_private.YangBounds.YangPlusOne.0.YangBounds.no_short_profile' depends on axioms: [propext, Quot.sound]
'_private.YangBounds.YangPlusOne.0.YangBounds.two_ne_zero_ratFunc' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.YangBounds.YangPlusOne.0.YangBounds.exclude_yang_short_scaled' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.YangBounds.YangPlusOne.0.YangBounds.yang_plus_one_algorithm_length' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'YangBounds.lower_bound_yang_plus_one' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**ChallengeYangPlusOne.lean**

```text
'MatMulRank.rank_three_two_yang_plus_one' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
```

**SolutionYangPlusOne.lean**

```text
'MatMulRank.rank_three_two_yang_plus_one' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## SHA-256 der Dateien

Die Prüfsummen gelten für die drei Lean-Dateien und die aufgeführten Vorlagen. Die temporären Kopien haben wegen der Bytevergleiche dieselben Prüfsummen. Der SHA-256 dieses Berichts steht in der PR-Beschreibung.

```text
72beb2ea6952a7472a01d24c930c3529562eb73d387f137fc2b75c4fcb5a1ab6  erkundung/steigung-150-31/lean/paket-9/ChallengeYangPlusOne.lean
dd773118df4b9a7de6bf6da7b74eb68bd97a20c227f3a5b3ffe41175f851a7c3  erkundung/steigung-150-31/lean/paket-9/SolutionYangPlusOne.lean
cca66dc01382a05f0f81b973fb6e4050afa69155a6209658d4e41e547622392c  erkundung/steigung-150-31/lean/paket-9/YangPlusOne.lean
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
582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a  lean/lean-toolchain
a19ec469f17e5d2b5ac0edf557f2ccd00fc4a85fb762d931088519d5fbc17787  lean/lakefile.toml
22ace114bd4f99c8096152e07a78c0f4eb5d227c42b9207e6f8fef30456c074c  lean/lake-manifest.json
66607db89055830218d4fce093498b587723eae650cbed65abfd96b0edc79b23  lean/MatMulRank/Challenge.lean
98eb2347b1c741c3683414fc0eb24547b3e1f6335901cecc1087cdbae656bb44  lean/MatMulRank/Definitions.lean
f6547d4cec1aa7bf25b7a4779d8fad3aeb0e6df8731fb34503ad107c6ab61d3c  lean/MatMulRank/Solution.lean
d80ded126a3d228805af2d55ab0dc844b577ac30911a577d795c26e30f184f64  lean/YangBounds/YangN3.lean
1f825ddb9757136bf03d7deb34b2d490faea049d532d95a2c0256663fbf8a77e  lean/YangBounds/CeilBound.lean
2e13bc81c93bd76dc9f4faa36ed097631d49c53493840bee8aad417bc56a7b6f  erkundung/steigung-150-31/lean/paket-8/Challenge329.lean
5cdd6bcd30c123339f54b58e7f8c9337c0c2dffa6f47ac5f29b538c2c8c1a459  erkundung/steigung-150-31/lean/bauplan-k52-m9.md
```
