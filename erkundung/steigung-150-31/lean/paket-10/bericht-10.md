Außerhalb der Stufen, ungeprüft, kein Status.

# Rangschranken über Yang

Grundlage ist `main` bei `abb73451c00b4aa3f4c5801a39ef1334b1ac0eab`. Die Lean-Läufe fanden am 3. Dezember 2026 in einer separaten Arbeitskopie statt.

## Verwendung von `17 ≤ m` in Paket 9

Außer im arithmetischen Hilfssatz verwendet `yang_plus_one_algorithm_length` die Hypothese indirekt. Das `by omega` beim Aufruf von `YangN3.yang_theorem_one_proof` leitet daraus `3 ≤ m` ab. In der neuen Datei folgt diese Abschätzung explizit als `hmYang` aus `m = 12 ∨ m = 13`. Die übrigen Vorkommen außerhalb von `no_short_profile` reichen die Hypothese durch die Beweiskette weiter. [Paket-9-Vorlage](../paket-9/YangPlusOne.lean)

## Arithmetik und Rangschranken

Die wiederholte Ausführung von `aufzaehlung.py` ergab dieselben Bytes wie `aufzaehlung.txt`. Die beiden fraglichen Listen sind leer. [Aufzählung](../../restliste/aufzaehlung.txt)

| m | r | x | Tupel |
| --- | --- | --- | --- |
| 12 | 58 | 2 | `[]` |
| 13 | 63 | 3 | `[]` |

`YangPlusOneSmall.lean` übernimmt Körperwechsel, Kürzung der Nullformen, Skalierung mit FE, bewegten Rahmen und gute Richtung aus Paket 9. Der arithmetische Hilfssatz verwendet DIM1, DIM3, K39b und K52. Die separate Kernungleichung und K39a entfallen in dieser Fassung.

Aus `x = 5r − 24m` und `2 ≤ x ≤ 6` folgt in beiden Größen `m − x = 10`. DIM3 liefert `n = 6 + g + d + e`. Aus DIM1 folgt `v ≤ x ≤ 3`, also ist `s = n − v ≥ 3`. K39b erzwingt `v ≥ 3`. Bei zwölf Spalten widerspricht das bereits `x = 2`. Bei dreizehn Spalten beansprucht `v = 3` den ganzen Defekt `x = 3`, sodass `g = d = e = h* = 0` und `n = 6`. K52 würde dann `36 ≤ 24` verlangen. Lean schließt die ganzzahligen Ungleichungen mit `omega`. [YangPlusOneSmall.lean](YangPlusOneSmall.lean)

Die öffentliche Lösung nutzt `MatMulRank.tensorRank_eq_yangBounds` und spezialisiert die Familienschranke für beide Größen. Daraus folgen die Satzköpfe `rank_three_two_twelve_ge_59` und `rank_three_two_thirteen_ge_64` jeweils unter `(2 : K) ≠ 0`. [Solution3212.lean](Solution3212.lean) · [Solution3213.lean](Solution3213.lean)

## Umgebung und Läufe

- Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
- Lake version 5.0.0-src+611c117 (Lean version 4.36.0)
- Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` aus `lean/lake-manifest.json`
- Python 3.12.14, git version 2.56.1, cmp (GNU diffutils) 3.10
- sha256sum (GNU coreutils) 9.7, timeout (GNU coreutils) 9.7

Toolchain und Mathlib-Cache waren aus dem vorherigen Dateilauf verfügbar. Die fünf neuen Lean-Dateien und die explorativen Abhängigkeiten wurden bytegleich nach `lean/` kopiert und nach den Läufen entfernt. `SlopeDimensionsIntegrated.lean` wurde unter dem importierten Modulnamen `YangBounds/SlopeDimensions.lean` abgelegt. Die Rechenblöcke für Aufzählung, Lake-Bau und direkte Dateiläufe hatten jeweils ein Limit von 1 800 Sekunden.

### Befehle und Exitcodes

Die Zeilen beginnen mit dem Exitcode. `$lauf` steht für das temporäre Verzeichnis der Vergleichsausgaben. Die Git-Befehle unten begannen im Repo-Wurzelverzeichnis. Exitcode 1 bei `diff -u` bezeichnet den Unterschied zwischen Vorlage und neuer Datei.

```text
0  git fetch origin main
0  git rev-parse origin/main
0  git switch -c codex/kleine-schranken-ueber-yang origin/main
1  diff -u erkundung/steigung-150-31/lean/paket-9/YangPlusOne.lean erkundung/steigung-150-31/lean/paket-10/YangPlusOneSmall.lean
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
0  cp ../erkundung/steigung-150-31/lean/paket-10/Challenge3212.lean MatMulRank/Challenge3212.lean
0  cmp ../erkundung/steigung-150-31/lean/paket-10/Challenge3212.lean MatMulRank/Challenge3212.lean
0  cp ../erkundung/steigung-150-31/lean/paket-10/Challenge3213.lean MatMulRank/Challenge3213.lean
0  cmp ../erkundung/steigung-150-31/lean/paket-10/Challenge3213.lean MatMulRank/Challenge3213.lean
0  cp ../erkundung/steigung-150-31/lean/paket-10/Solution3212.lean MatMulRank/Solution3212.lean
0  cmp ../erkundung/steigung-150-31/lean/paket-10/Solution3212.lean MatMulRank/Solution3212.lean
0  cp ../erkundung/steigung-150-31/lean/paket-10/Solution3213.lean MatMulRank/Solution3213.lean
0  cmp ../erkundung/steigung-150-31/lean/paket-10/Solution3213.lean MatMulRank/Solution3213.lean
0  cp ../erkundung/steigung-150-31/lean/paket-10/YangPlusOneSmall.lean YangBounds/YangPlusOneSmall.lean
0  cmp ../erkundung/steigung-150-31/lean/paket-10/YangPlusOneSmall.lean YangBounds/YangPlusOneSmall.lean
0  cmp $lauf/block-original.txt $lauf/block-Challenge3212.txt
0  cmp $lauf/block-original.txt $lauf/block-Challenge3213.txt
0  timeout 1800s lake build YangBounds.SlopeGrowthTwo YangBounds.SlopeFiberK52 YangBounds.YangN3 MatMulRank.Solution
0  cmp $lauf/block-original.txt $lauf/block-Definitions.txt
0  cmp $lauf/block-original.txt $lauf/block-ChallengeYangPlusOne.txt
0  lake --version
0  lake env lean --version
0  git -C .lake/packages/mathlib rev-parse HEAD
0  timeout 1800s lake env lean YangBounds/YangPlusOneSmall.lean
0  timeout 1800s lake build YangBounds.YangPlusOneSmall
0  timeout 1800s lake env lean MatMulRank/Challenge3212.lean
0  timeout 1800s lake env lean MatMulRank/Solution3212.lean
0  cmp $lauf/check-Challenge3212.txt $lauf/check-Solution3212.txt
0  timeout 1800s lake env lean MatMulRank/Challenge3213.lean
0  timeout 1800s lake env lean MatMulRank/Solution3213.lean
0  cmp $lauf/check-Challenge3213.txt $lauf/check-Solution3213.txt
0  git ls-files -- YangBounds/SlopePolynomial.lean YangBounds/SlopeFrame.lean YangBounds/SlopeErrorSpace.lean YangBounds/SlopeMovingRelations1.lean YangBounds/SlopeDimensions.lean YangBounds/SlopeBrentFixed.lean YangBounds/SlopeBrentMoving.lean YangBounds/SlopeQuadratic.lean YangBounds/SlopeQuadraticBound.lean YangBounds/SlopeGrowth.lean YangBounds/SlopeGrowthTwo.lean YangBounds/SlopeFiberK52.lean MatMulRank/Challenge3212.lean MatMulRank/Challenge3213.lean MatMulRank/Solution3212.lean MatMulRank/Solution3213.lean YangBounds/YangPlusOneSmall.lean
0  rm -- YangBounds/SlopePolynomial.lean YangBounds/SlopeFrame.lean YangBounds/SlopeErrorSpace.lean YangBounds/SlopeMovingRelations1.lean YangBounds/SlopeDimensions.lean YangBounds/SlopeBrentFixed.lean YangBounds/SlopeBrentMoving.lean YangBounds/SlopeQuadratic.lean YangBounds/SlopeQuadraticBound.lean YangBounds/SlopeGrowth.lean YangBounds/SlopeGrowthTwo.lean YangBounds/SlopeFiberK52.lean MatMulRank/Challenge3212.lean MatMulRank/Challenge3213.lean MatMulRank/Solution3212.lean MatMulRank/Solution3213.lean YangBounds/YangPlusOneSmall.lean
```

Aus dem Repo-Wurzelverzeichnis

```text
0  timeout 1800s python3 -I -B erkundung/steigung-150-31/restliste/aufzaehlung.py
0  cmp erkundung/steigung-150-31/restliste/aufzaehlung.txt $lauf/aufzaehlung.log
0  rg -n '17 ≤ m|\bhm\b' erkundung/steigung-150-31/lean/paket-9/YangPlusOne.lean
0  git rev-parse HEAD
0  python3 --version
0  git --version
0  cmp --version
0  sha256sum --version
0  timeout --version
0  git ls-remote --heads origin main
0  git status --porcelain -- lean/
0  git diff --exit-code HEAD
0  sha256sum erkundung/steigung-150-31/lean/paket-10/Challenge3212.lean erkundung/steigung-150-31/lean/paket-10/Challenge3213.lean erkundung/steigung-150-31/lean/paket-10/Solution3212.lean erkundung/steigung-150-31/lean/paket-10/Solution3213.lean erkundung/steigung-150-31/lean/paket-10/YangPlusOneSmall.lean erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean erkundung/steigung-bauplan/paket-b/SlopeFrame.lean erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean lean/lean-toolchain lean/lakefile.toml lean/lake-manifest.json lean/MatMulRank/Challenge.lean lean/MatMulRank/Definitions.lean lean/MatMulRank/Solution.lean lean/YangBounds/YangN3.lean lean/YangBounds/CeilBound.lean erkundung/steigung-150-31/lean/paket-9/YangPlusOne.lean erkundung/steigung-150-31/lean/paket-9/ChallengeYangPlusOne.lean erkundung/steigung-150-31/lean/paket-9/SolutionYangPlusOne.lean erkundung/steigung-150-31/restliste/aufzaehlung.py erkundung/steigung-150-31/restliste/aufzaehlung.txt
0  sha256sum --check --quiet $lauf/source-sha256.log
0  rg -n '\bsorry\b' erkundung/steigung-150-31/lean/paket-10/Challenge3212.lean erkundung/steigung-150-31/lean/paket-10/Challenge3213.lean erkundung/steigung-150-31/lean/paket-10/Solution3212.lean erkundung/steigung-150-31/lean/paket-10/Solution3213.lean erkundung/steigung-150-31/lean/paket-10/YangPlusOneSmall.lean
```

Aus `$lauf`

```text
0  sha256sum block-original.txt check-Challenge3212.txt check-Challenge3213.txt
```

## Aussagen-Abgleich

Das Prüfskript übernahm aus den getrennten Läufen die `#check`-Zeilen samt eingerückten Fortsetzungszeilen unverändert als Bytes. Beide Vergleiche Challenge gegen Solution ergaben Exitcode 0. Die gemeinsamen Ausgaben lauten

```text
MatMulRank.rank_three_two_twelve_ge_59.{u} (K : Type u) [Field K] (hTwo : 2 ≠ 0) : 59 ≤ MatMulRank.tensorRank K 3 2 12
MatMulRank.rank_three_two_thirteen_ge_64.{u} (K : Type u) [Field K] (hTwo : 2 ≠ 0) : 64 ≤ MatMulRank.tensorRank K 3 2 13
```

Die Definitionsblockvergleiche umfassten beide Markierungszeilen samt Zeilenumbrüchen. Gegen `lean/MatMulRank/Challenge.lean` ergaben beide neuen Challenges, `MatMulRank/Definitions.lean` und die Paket-9-Challenge jeweils Exitcode 0.

```text
9adb1396197999ae47594f42cf24aace40d942f56286dbce8bd5d1d47f74ec8a  block-original.txt
3adf9f7fcc57e9153d20bb6fe6fd4b3d153ca40bcda88d15961d26ae3652a7d9  check-Challenge3212.txt
6197c06c4167973b48d5e921de00124442d96e701e727611d57814513c9fea65  check-Challenge3213.txt
```

## Axiomausgaben und Satzplätze

Das `sorry` in `Challenge3212.lean` gehört zum Satz für zwölf Spalten. Das `sorry` in `Challenge3213.lean` gehört zum Satz für dreizehn Spalten. Lean gab in den beiden Challenge-Läufen jeweils die entsprechende Warnung aus. Die folgenden Axiomausgaben stammen aus den direkten Läufen.

```text
Challenge3212.lean:52:  sorry
Challenge3213.lean:52:  sorry
```

**YangPlusOneSmall.lean**

```text
'_private.YangBounds.YangPlusOneSmall.0.YangBounds.no_short_profile_small' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.YangBounds.YangPlusOneSmall.0.YangBounds.two_ne_zero_ratFunc' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.YangBounds.YangPlusOneSmall.0.YangBounds.exclude_yang_short_scaled_small' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.YangBounds.YangPlusOneSmall.0.YangBounds.yang_plus_one_small_algorithm_length' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'YangBounds.lower_bound_yang_plus_one_small' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Challenge3212.lean**

```text
'MatMulRank.rank_three_two_twelve_ge_59' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
```

**Solution3212.lean**

```text
'MatMulRank.rank_three_two_twelve_ge_59' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Challenge3213.lean**

```text
'MatMulRank.rank_three_two_thirteen_ge_64' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
```

**Solution3213.lean**

```text
'MatMulRank.rank_three_two_thirteen_ge_64' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## SHA-256 der Dateien

Die Prüfsummen gelten für die fünf Lean-Dateien und die aufgeführten Vorlagen. Die temporären Kopien haben wegen der Bytevergleiche dieselben Prüfsummen. Der SHA-256 dieses Berichts steht in der PR-Beschreibung.

```text
168792e616b9b88596541fa97600912c83b6577b091c45de7552327ffaab2ccb  erkundung/steigung-150-31/lean/paket-10/Challenge3212.lean
0d63531b36ab73186de379ecaf03a297ba3005867aedf187b49dfad76ecc0552  erkundung/steigung-150-31/lean/paket-10/Challenge3213.lean
76ead1fc09ffa00508b07ff95112c611db49822cb22487e78de90d5dc139278e  erkundung/steigung-150-31/lean/paket-10/Solution3212.lean
df61e6445138e24a7a83ec1a96e940683c2dbd51d1cab47cbe2165fa70025f7a  erkundung/steigung-150-31/lean/paket-10/Solution3213.lean
1b5be0fb30727114d8c00cd8abc6e429cff9aa54e1e476962eeb06e59c703df1  erkundung/steigung-150-31/lean/paket-10/YangPlusOneSmall.lean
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
cca66dc01382a05f0f81b973fb6e4050afa69155a6209658d4e41e547622392c  erkundung/steigung-150-31/lean/paket-9/YangPlusOne.lean
72beb2ea6952a7472a01d24c930c3529562eb73d387f137fc2b75c4fcb5a1ab6  erkundung/steigung-150-31/lean/paket-9/ChallengeYangPlusOne.lean
dd773118df4b9a7de6bf6da7b74eb68bd97a20c227f3a5b3ffe41175f851a7c3  erkundung/steigung-150-31/lean/paket-9/SolutionYangPlusOne.lean
44879c5a1d883570e4effc7c56c7790229b87bc2229e218869f1728a7f592806  erkundung/steigung-150-31/restliste/aufzaehlung.py
8b01f9c1615fb9289d98db2ca936eaab8c6b15a2866306ed97d0cc5ac39cdd25  erkundung/steigung-150-31/restliste/aufzaehlung.txt
```
