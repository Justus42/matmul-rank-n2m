Außerhalb der Stufen, ungeprüft, kein Status.

# Polynomwachstum zweiten Grades und verschwindende Fehler

Grundlage war `main` bei `22ff2f7f2317f5fda38629ead7ffd5c27851d86f`. Die vier neuen Lean-Module laden T-60 bis T-81 und den charakteristikfreien Endsatz für ⟨3,2,14⟩. Die Pakete 1–5 blieben unverändert. [Bauplan](bauplan-k52-m9.md) · [K52](../quadratisch/pruefung-k52.md) · [Charakteristik zwei](../quadratisch/gemini-11-char2-m14.md) · [Prüfnotiz](../quadratisch/pruefung-char2-m14.md)

## Satzköpfe

Die mit dem Bauplan verglichenen 19 Köpfe stimmen nach Normalisierung der Leerzeichen und den vier beauftragten Änderungen überein. Der Binder `(hTwo : (2 : F) ≠ 0)` entfällt bei T-60 `degree_two_independent`, T-61 `degree_one_lines_inter_bound`, T-62 `degree_two_growth` und T-63 `large_s_defect`. Bei T-60 deckt Frobenius den Fall `(2 : F) = 0` ab. T-61 bis T-63 übernehmen den charakteristikfreien Kopf über ihre Abhängigkeit von T-60. T-64 bis T-69 haben wie im Bauplan keine Charakteristikannahme. T-70 und T-73 behalten `hTwo`. Die Köpfe von T-71 und T-72 bleiben gemäß Bauplan ohne diesen Binder.

## Aussagen und Axiomausgaben

Alle 24 öffentlichen Sätze wurden im jeweiligen Dateilauf geladen. In der Tabelle steht `A` für die vollständige Ausgabe `[propext, Classical.choice, Quot.sound]` von `#print axioms`. In den neuen Lean-Dateien gibt es keine `sorry`-Stellen, keine neu deklarierten Axiome und kein `native_decide`, `admit` oder `opaque`.

| Aussage | Lean-Name | Stand | `#print axioms` |
| --- | --- | --- | --- |
| T-60 · K35b | `degree_two_independent` | Sechs unabhängige quadratische Vielfache eines Nichtnullvektors aus H | A |
| T-61 | `degree_one_lines_inter_bound` | Die beiden Grad-eins-Räume schneiden sich in höchstens einer Dimension | A |
| T-62 | `degree_two_growth` | Dimensionszuwachs um mindestens drei | A |
| T-63 · K39b | `large_s_defect` | Aus s ≥ 2 folgt v ≥ 3 | A |
| T-64 | `moving_aPoint_eq_imp` | Gleichheit der ursprünglichen a-Punkte durch Spezialisierung nach Kreuzmultiplikation | A |
| T-65 | `moving_fiberProp` | FE bleibt im bewegten Rahmen erhalten | A |
| T-66 | `zero_d_isAModule` | Modulstruktur von K″ bei d = 0 | A |
| T-67 | `zero_d_omega_le_Kpp` | Ω-Trägerraum liegt bei d = 0 in K″ | A |
| T-68 | `dsp_fst_mem_L0` | Erste Komponente von D liegt unter der Faserinklusion in L₀ | A |
| T-69 | `zero_d_brentU` | Erster Brent-Fehler verschwindet bei d = 0 | A |
| T-70 | `zero_brentU_brentQ` | Zweiter Brent-Fehler verschwindet bei erstem Fehler null und 2 ≠ 0 | A |
| T-71a | `zero_brent_directional` | Beide gerichteten Fehler verschwinden | A |
| T-71b | `zero_brent_quadratic_budgets` | bE und qY sind null, EE ist der Nullraum | A |
| T-72 | `HP2_le_S` | Quadratischer Zielraum liegt in S | A |
| T-73 · K52 | `zero_d_quadratic_bound` | Bei d = 0 und 2 ≠ 0 gilt 6n ≤ dim S | A |
| T-74 | `nine_short_profiles` | Genau die beiden Kandidatenprofile des Bauplans als Disjunktion | A |
| T-75 | `exclude_nine_short_scaled` | K52 schließt beide Profile im bewegten Rahmen mit FE aus | A |
| T-76 | `nine_algorithm_length_bound` | Rangbrücke über Körperwechsel, Entfernung von Nullsummanden und Skalierung | A |
| T-77 | `YangBounds.rank_3_2_9` | Rang mindestens 45 für ⟨3,2,9⟩ bei 2 ≠ 0 | A |
| T-78 | `usp_le_g` | Bei d = 0 gilt dim U ≤ g | A |
| T-79 | `w_mem_Usp` | Bei d = 0 liegt der zweite gerichtete Fehler auf H in U | A |
| T-80 | `c_comb_injective` | Die Gleichung c₁h₁ + c₂h₂ = 0 auf H erzwingt h₁ = h₂ = 0 | A |
| T-81 | `zero_d_s_bound` | Bei d = 0 gilt s ≤ 2 dim U | A |
| Endsatz | `YangBounds.rank_3_2_14_any` | Rang mindestens 69 für ⟨3,2,14⟩ über jedem Körper | A |

Für T-60 wählt K35a im Fall der Charakteristik zwei drei Zeilen der mit h gewichteten Auswertungsmatrix mit nichtverschwindender Determinante. Sie stammen aus dem Träger von h. Der Frobenius bildet die Determinante auf ihr Quadrat ab. Damit sind auch die quadrierten Spalten unabhängig. T-62 wählt den ersten Präfixindex mit Restdimension höchstens zwei. Eine einzelne Koordinatenauswertung kostet höchstens eine Dimension. Der Rest hat daher genau Dimension zwei.

T-81 verwendet `YangN4Haupt.exists_coords` für eine injektive Einschränkung von U auf `dim U` Koordinaten. D2* und T-79 übertragen die Injektivität auf das Bild von `psi`. Auf dem Kern der Einschränkung von `psi` auf V₀ liefert D2* den Vektor c₁²h in U. T-80 liefert dessen Injektivität in h. Die beiden Dimensionen addieren sich per Rang-Nullität. Bei m = 14 und r = 68 ergeben DIM1, DIM2 und K39b die Gleichheiten d = e = 0 und die Untergrenze s ≥ 2 + 2g. T-78 und T-81 liefern s ≤ 2g. Die Rechnung verwendet weder die quadratische Kernungleichung noch eine Charakteristikannahme.

## Lean-Lauf

Lean `4.36.0`, `x86_64-unknown-linux-gnu`, Release, Commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Mathlib `v4.36.0`, Commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

| Befehl aus `lean/` | Exitcode |
| --- | --- |
| `lake env lean --version` | 0 |
| `git -C .lake/packages/mathlib rev-parse HEAD` | 0 |
| `git -C .lake/packages/mathlib describe --tags --exact-match HEAD` | 0 |
| `lake build +YangBounds.SlopeGrowth +YangBounds.SmallRanks +YangBounds.R328Fasern` | 0 |
| `lake build +YangBounds.SlopeGrowthTwo +YangBounds.SlopeFiberK52` | 0 |
| `lake build +YangBounds.SlopeFiberK52` | 0 |
| `lake build +YangBounds.SlopeGrowthTwo +YangBounds.SlopeFiberK52 +YangBounds.SmallRanksNine +YangBounds.SmallRanksAnyChar` | 0 |
| `lake env lean YangBounds/SlopeGrowthTwo.lean` | 0 |
| `lake env lean YangBounds/SlopeFiberK52.lean` | 0 |
| `lake env lean YangBounds/SmallRanksNine.lean` | 0 |
| `lake env lean YangBounds/SmallRanksAnyChar.lean` | 0 |
| `lake env lean /workspace/work/lean-tools/k52/RankExamples.lean` vor dem Bau der ZMod-Abhängigkeit | 1 |
| `lake build +Mathlib.Algebra.Field.ZMod` | 0 |
| `lake env lean /workspace/work/lean-tools/k52/RankExamples.lean` | 0 |
| `sha256sum /workspace/work/lean-tools/k52/RankExamples.lean .lake/packages/mathlib/Mathlib/Algebra/Field/ZMod.lean` | 0 |
| `git diff --exit-code HEAD -- lakefile.toml lake-manifest.json` | 0 |

Die temporäre Beispieldatei instanziiert `rank_3_2_9` über ℚ und `rank_3_2_14_any` über `ZMod 2`. Ihr SHA-256 lautet `032531741b44df61fa48873993e4ae358443ea49322aa31a40a4dfccfac6e7fc`. Der SHA-256 von `Mathlib/Algebra/Field/ZMod.lean` lautet `b3185517ed801aba006e4611df7d011c81b4fc0a5df627b9e37bf7cf412848ef`.

Die folgenden Exitcodes gehören zu den Dateiläufen während der Umsetzung vor dem abschließenden Lauf. Die erfolgreiche Prüfroutine `python3 /workspace/work/lean-tools/k52/check.py` aus dem Repositorium vergleicht 15 Kopien byteweise, vergleicht 19 Planköpfe und gleicht 24 Axiomausgaben mit ihren Deklarationen ab. Zwei Vorläufe der Prüfroutine endeten mit Exitcode 1, weil die Liste zunächst nach Quellreihenfolge verglichen wurde und ein Satz mit einzeiligem Termkörper bei der Kopfextraktion fehlte.

| Befehl für Zwischenfassungen aus `lean/` | Exitcodes in Reihenfolge |
| --- | --- |
| `lake env lean YangBounds/SlopeGrowthTwo.lean` | 1, 0, 1, 1, 1, 1, 1, 1, 0 |
| `lake env lean YangBounds/SlopeFiberK52.lean` | 1, 0, 1, 1, 1, 1, 1, 1, 0 |
| `lake env lean YangBounds/SmallRanksNine.lean` | 1, 0 |
| `lake env lean YangBounds/SmallRanksAnyChar.lean` | 0 |

## Kopien und SHA-256

Jeder Kopierbefehl nach `lean/YangBounds/` endete mit Exitcode 0. Aus `erkundung/steigung-bauplan/` kamen `paket-a/SlopePolynomial.lean`, `paket-b/SlopeFrame.lean`, `paket-d/SlopeErrorSpace.lean`, `paket-e/SlopeMovingRelations1.lean` und `paket-f/SlopeDimensionsIntegrated.lean`. Die letzte Datei wurde bytegleich als `SlopeDimensions.lean` kopiert. Aus `erkundung/steigung-150-31/lean/` kamen `SlopeBrentFixed`, `SlopeBrentMoving`, `SlopeQuadratic`, `SlopeQuadraticBound`, `SlopeGrowth`, `SmallRanks` und die vier neuen Module unter ihrem jeweiligen Dateinamen.

Die Liste enthält die rekursiven lokalen YangBounds-Quellen der vier neuen Module einschließlich aller 15 Kopien. Die Pfade sind relativ zu `lean/`.

```text
7a7333188b76d46490c40ba88586fc08ffeaa8b7dc970d8f92ae5f56608150e5  YangBounds/Basic.lean
1f825ddb9757136bf03d7deb34b2d490faea049d532d95a2c0256663fbf8a77e  YangBounds/CeilBound.lean
d7d595ce486410a182bf829559ce5b9d6c94450443f8ecc1d741354d7b04132d  YangBounds/Fam3J30.lean
bbf9083715d8c437cf7db31c2a87a59a3b5b438904d8c6f2fe8794c854fb3210  YangBounds/Fam3K1.lean
8f712643805b583f34aad58a265981ee2b8b31757f7ff41eff03d5e1249a980a  YangBounds/Fam3K2.lean
86659d89cf7c0ea726389fb193a5fe3a7722f20a614fb97a6cb540b9f48fc6d3  YangBounds/Fam3K3.lean
60ecb564c7cb21fe832474d876c4ab19934e9d5523b832be2480f9b95d906135  YangBounds/FamBasics.lean
de112036b14aeb464fe1be60a682171f90ac69adcb586231a0f820804748ad21  YangBounds/FamBrent.lean
c0aaae4464f673ea71996cd06839c6881af0e4e11f3eb7503ec02457f516ef63  YangBounds/FamDefs.lean
45757ef625a36d043a819a90e5207ef6d56b840c2fae9826e0314005a01b6214  YangBounds/FamDelta.lean
f84880f8f6e3b7d79b7457bbecd130b2c635a6eb933870c10885dd690fa90d8f  YangBounds/FamFrame.lean
04ed733a0ff989224bde31e90864a4409d29762cc713763f6613526afca41547  YangBounds/FamRestfall.lean
9b306526a9746091aea9b59ac4a1b9d07d385b55814e9512868492cef1f058fa  YangBounds/FamV0.lean
371f0fd2c65aea8be6291a392f6a3838e9ee3330831833cedf73eecf5a5b256f  YangBounds/K327APoints.lean
e90112740983e0fd2c376ee13eab2961c23ba69fd32180a134130a132003a88c  YangBounds/K327Basics.lean
65b71b0ac4f7615425171c5f2150b5d9b1d9f3f15e5b3b0e6d9487f892b90a7b  YangBounds/K327Brent.lean
9440c0a62cfb2b1e5f16481a953d59c6bca19adbb502029c24525cc398c29a26  YangBounds/K327CaseE2SatzR.lean
909e15b3857ba6769a51c88ef259afb13f2a1087c1e7ae3c2bcb33b4ab68a2fe  YangBounds/K327CaseE2Shape.lean
ddbd8a2786dab1f420a8a33ae59629b6d1bca2abafd40e56d074c59ef6183260  YangBounds/K327CaseE3SatzR.lean
a0e23a5ed91324c7c8edc2ee90665431b6027ec0d0fcbd4f733bf74873ffca04  YangBounds/K327CaseE3Shape.lean
80c74f6b16ffe04b45b93f0b6867ed5be966d4c5cb76a9bf341f74d464e83307  YangBounds/K327Closing.lean
eaca5259d8d554b17735aa4c1635167480daf4a138409dfaaea8ba3fb5be549b  YangBounds/K327Decomp.lean
9de2cf559a8f5cdf8baf1fe47cd787906d8039fc9454d7471d53a1fce12bf0c6  YangBounds/K327Defs.lean
d7a9b9fed5312b39474fd51fbbd0e6af7607d9ab5cae5b181281334e060f1eaa  YangBounds/K327Fibers.lean
afbf63813107f6b1c91ab0b6be18a741c70effc50771374057769c6fce01a503  YangBounds/K327Frame.lean
ebe0ae4be10c47926902574dcbc7ed71166dcf2a8faec3c91a57f13076a2be12  YangBounds/K327Koszul.lean
6ba0e9bae098aec789b2908dd57127943e7a197a5e48574f31f79a3a41344411  YangBounds/K327LemmaA.lean
70ad5eb1332701b95af38fc7c0f8bc4f8558581433bf0358118ff9052feec094  YangBounds/K327PairForms.lean
18390e1713ed80dd5192c2cb03b2ccd89ac392ee64528141c97971cbb6b56f55  YangBounds/K327Restfall.lean
6be1be8bbad58d05bdebf3e0cc7845d36146980945317c554849f4bc715a2a74  YangBounds/K327SatzG.lean
b097d48226020264cd34f91768a0eac7caaa44411f131c2352bf3d318926496b  YangBounds/K327SatzGM.lean
a75699dca7a87ef47c1f6cf34d07b3c7df20af9d2e499a8e2c87f7b771d28946  YangBounds/K327Scale.lean
4a9cbe807eb95791cc6d9b0460282edf8ff44975e37d6f2824cc3c7c05c6fe8e  YangBounds/K327Spaces.lean
18f006d33bae9e549cade55dd7403eb9d19f647acb19a9c70c9dc9fa7bd9f501  YangBounds/K327VectorW.lean
18ccd38d09ee9a18d6a4ca192ffc5f5af8a06d91c6ef439960b326e4fbfb2d2a  YangBounds/R328D.lean
f828c12fbfe2c16b7d28aab3c52707ca7d353ca6af0ee8aa6185c747b6812145  YangBounds/R328Defs.lean
f9d8519841e6e94bcdb68d1f8b6326fd4df1540ecc85877681ca3fcc1a50abc3  YangBounds/R328Fasern.lean
6515360b3acc280541d7df901a66e120397308b8c974cd866831f0a548ef2eaa  YangBounds/S4BedingterAusschluss.lean
6134e2a9499815cab7cbecc4ea5d1d7fff82717f9b23142b46637ad9627ec661  YangBounds/S8KppAnwendung.lean
df5d1477fbc963f0d2aab98267eed58507631a7eba18de845d75d9341176bea2  YangBounds/S8KppDimBound.lean
d0b09190df9c41d028ad06557b7ee265402dbff23ccce46d46ab37dc2996c85b  YangBounds/SlopeBrentFixed.lean
a02403d57c8fb0943125e7281dbe88556838b7ecccf804a95eb13dab65e6bc66  YangBounds/SlopeBrentMoving.lean
8c40912a400b90330f5b270432d281ffc60e1970fa6e8d4301663b923d47f3d8  YangBounds/SlopeDimensions.lean
f830efcb9976278a3b1d006b5b6f4037bb69d416c0681f5e0036a21b999b14c4  YangBounds/SlopeErrorSpace.lean
9d69951041c41c746cfb90e36e1d8f11bb63b730ffc6f9fa6b53316d5c47ff5c  YangBounds/SlopeFiberK52.lean
f32a01f9b4f1658c76b095431bcc92f51a7440165468ab8b04c47ce6618ca416  YangBounds/SlopeFrame.lean
879ed0f6655cedb31aabd5bb36cef2312808f360ab6cb85a34522731be1baafe  YangBounds/SlopeGrowth.lean
67c3cc72b79ae979dcafdbc19b661da2e6c11d7c4417ba776b51427da6aa6042  YangBounds/SlopeGrowthTwo.lean
ff999968ba60be21654392fd549b4c16e4a5fc12793cc6a8e50910c9f584b0ba  YangBounds/SlopeMovingRelations1.lean
e4db8dd3292f573b42b433c28f283007d7a4cb9d7651978a86c2d32f0239c42d  YangBounds/SlopePolynomial.lean
018d3bad30cc7054ca72ac58bf5dcce2f1c07a5344fe7b6559d37b0b71ff5001  YangBounds/SlopeQuadratic.lean
58227ac8c822bf994eafe399fa75accb345e035897ea3242b57fefafbc4f449a  YangBounds/SlopeQuadraticBound.lean
14fba478f6aae23d7c6b773aa40e9088e98e57e5f8aa3b9daa58ed5cbe619519  YangBounds/SmallRanks.lean
64d2ce41c63d5ce4aba6b533dbd170f9690271e68a9101749a4448101a043321  YangBounds/SmallRanksAnyChar.lean
3358b287e87d24586e532a96244a3a3e808392bf3de059a21b41c5558e4d867e  YangBounds/SmallRanksNine.lean
d80ded126a3d228805af2d55ab0dc844b577ac30911a577d795c26e30f184f64  YangBounds/YangN3.lean
c240a40a5607579aea57f0fcde5b2a081ae6e99295202ec95b1ac206f9a9ea23  YangBounds/YangN3Teil1.lean
2b12d5711f9d86c51bca144724b527d49ee3fb36a1fc3b86b7beaab20764ea89  YangBounds/YangN3Teil2.lean
af0e5cda084259b5cd6897fbe81b6ac770dc31a5f229da96e7a7e8d77ac2dfce  YangBounds/YangN3Teil3.lean
1ba1d8285cf7e7c0e9afcf1dcaab173db9a9abebb908f8dad30d95b1a048c8c9  YangBounds/YangN4Haupt.lean
```

Der lokale Lauf umfasste den gezielten Bau der Importkette, die vier Dateiläufe und die zwei Beispielinstanzen. Ein vollständiger Projektbau, `leanchecker`, ein Comparator, GitHub Actions und numerische Läufe gehörten nicht zu diesem Lauf.
