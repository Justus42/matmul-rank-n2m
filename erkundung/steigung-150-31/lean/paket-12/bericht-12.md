Außerhalb der Stufen, ungeprüft, kein Status.

# Paket 12: Sätze ohne 2 ≠ 0 über Paket 11

**übernommen (Quelle)** — Auftrag: `erkundung/char2-allgemein/auftrag-lean-p11.md`. Grundlage ist `main` bei `e2c53106f3252ad7de2103a213e8d1d38d13f19a`. Einzelne Claude-Code-Sitzung außerhalb der Stufen, ohne Subagenten und ohne Fremdmodelle. Vorlagen: Bestandsaufnahme §5 (`erkundung/char2-allgemein/bestandsaufnahme.md`), `paket-10/YangPlusOneSmall.lean`, `paket-7/SmallRanksAnyChar.lean`, `paket-9/YangPlusOne.lean`, `paket-11/SlopeHasse.lean` (`zero_d_s_eq_zero`).

## Ergebnis in Kürze

**hergeleitet (Prosa)** — Beide Ziele sind in Lean umgesetzt, ohne `(2 : K) ≠ 0` und ohne `sorry`. `#print axioms` nennt für jeden neuen Satz genau `[propext, Classical.choice, Quot.sound]`.

- Ziel 1: `59 ≤ R_K(⟨3,2,12⟩)` und `64 ≤ R_K(⟨3,2,13⟩)` für jeden Körper `K`.
- Ziel 2: `24m + 7 ≤ 5·R_K(⟨3,2,m⟩)` für jedes `m ≥ 14` mit `m % 5 = 4` und jeden Körper `K`.

Die Profilrechnung der Bestandsaufnahme (§5) trägt für beide Ziele. Kein Abbruch.

## Neue Dateien und Sätze

**hergeleitet (Prosa)** — Pfade relativ zu `erkundung/steigung-150-31/lean/paket-12/`.

| Datei | Modul beim Bau | Inhalt |
| --- | --- | --- |
| `YangPlusOneAnyChar.lean` | `YangBounds.YangPlusOneAnyChar` | Kern für beide Ziele |
| `Challenge3212Any.lean`, `Solution3212Any.lean` | `MatMulRank.Challenge3212Any`, `MatMulRank.Solution3212Any` | Ziel 1, m = 12 |
| `Challenge3213Any.lean`, `Solution3213Any.lean` | `MatMulRank.Challenge3213Any`, `MatMulRank.Solution3213Any` | Ziel 1, m = 13 |
| `ChallengeYangPlusOneFourModFive.lean`, `SolutionYangPlusOneFourModFive.lean` | `MatMulRank.ChallengeYangPlusOneFourModFive`, `MatMulRank.SolutionYangPlusOneFourModFive` | Ziel 2 |

| Lean-Name | Datei:Zeile | Kopf (gekürzt) |
| --- | --- | --- |
| `no_short_profile_any` (privat) | `YangPlusOneAnyChar.lean`:26 | ganzzahlige Profilrechnung, siehe unten |
| `exclude_yang_short_scaled_any` (privat) | `YangPlusOneAnyChar.lean`:47 | Anwendung auf den bewegten Rahmen |
| `yang_plus_one_algorithm_length_any` (privat) | `YangPlusOneAnyChar.lean`:64 | `12 ≤ m`, `m % 5 ∈ {2,3,4}` ⇒ `24m + 7 ≤ 5r` für jedes Verfahren |
| `YangBounds.lower_bound_yang_plus_one_small_any` | `YangPlusOneAnyChar.lean`:84 | `(K) [Field K] (m) (hm : m = 12 ∨ m = 13) : 24 * m + 7 ≤ 5 * tensorRank K 3 2 m` |
| `YangBounds.lower_bound_yang_plus_one_four_mod_five` | `YangPlusOneAnyChar.lean`:92 | `(K) [Field K] (m) (hm : 14 ≤ m) (hmod : m % 5 = 4) : 24 * m + 7 ≤ 5 * tensorRank K 3 2 m` |
| `MatMulRank.rank_three_two_twelve_ge_59_any` | `Challenge3212Any.lean`:50, `Solution3212Any.lean`:15 | `(K : Type u) [Field K] : 59 ≤ tensorRank K 3 2 12` |
| `MatMulRank.rank_three_two_thirteen_ge_64_any` | `Challenge3213Any.lean`:50, `Solution3213Any.lean`:15 | `(K : Type u) [Field K] : 64 ≤ tensorRank K 3 2 13` |
| `MatMulRank.rank_three_two_yang_plus_one_four_mod_five` | `ChallengeYangPlusOneFourModFive.lean`:50, `SolutionYangPlusOneFourModFive.lean`:15 | `(K : Type u) [Field K] (m : ℕ) (hm : 14 ≤ m) (hmod : m % 5 = 4) : 24 * m + 7 ≤ 5 * tensorRank K 3 2 m` |

**hergeleitet (Prosa)** — Die Satznamen tragen den Zusatz `_any` bzw. `_four_mod_five`. So stoßen sie nicht mit den Sätzen aus Paket 10 zusammen, falls beide Pakete in einem Bau liegen.

## Aufbau

**hergeleitet (Prosa)** — Beide Ziele laufen über einen gemeinsamen Kern. Statt `m = 12 ∨ m = 13` (Paket 10) setzt er `12 ≤ m` und `m % 5 ∈ {2, 3, 4}` voraus. Die beiden öffentlichen Sätze spezialisieren ihn.

**hergeleitet (Prosa)** — Arithmetik (`no_short_profile_any`). Gegeben sind `x = 5r − 24m` mit `2 ≤ x ≤ 6`, DIM1 `x = v + g + 2d + 2e + h*`, DIM3 `5n = 3m − 3x + 5(g + d + e)`, `v = n − s`, die Nichtnegativität von g, d, e, h*, K39b (`2 ≤ s → 3 ≤ v`) und P11 (`d = 0 → s = 0`).

1. Aus `x = 5r − 24m` folgt `x ≡ m (mod 5)`. Mit `m % 5 ∈ {2, 3, 4}` und `2 ≤ x ≤ 6` ist also `x = m % 5 ≤ 4`.
2. Mit `m ≥ 12` folgt `m − x ≥ 10`. DIM3 gibt `n ≥ 6`.
3. DIM1 gibt `v ≤ x ≤ 4`, also `s = n − v ≥ 2`.
4. K39b (`large_s_defect`) gibt `v ≥ 3`. Mit DIM1 und `x ≤ 4` bleibt `2d ≤ 1`, also `d = 0`.
5. P11 (`zero_d_s_eq_zero`) gibt `s = 0`. Das widerspricht `s ≥ 2`.

Lean schließt jeden Schritt mit `omega`.

**hergeleitet (Prosa)** — Für m = 12 und 13 ist das die Rechnung aus Bericht 10, mit P11 statt K52 im letzten Schritt. Für m ≡ 4 (mod 5) ist es das Argument von `exclude_fourteen_short_scaled` (Paket 7) mit x = 4, mit P11 statt `usp_le_g` und `zero_d_s_bound`. Weder `quadratic_kernel_inequality` noch `zero_d_quadratic_bound` (K52) noch `moving_joint_budget` kommt vor. Damit fehlen W1 und W2 aus der Bestandsaufnahme. Eine gute Richtung (`exists_good_direction`) und `Infinite k` werden nicht mehr gebraucht. K39a (`positive_s_defect`) entfällt.

**übernommen (Quelle)** — Die übrigen Schritte sind wörtlich aus `paket-10/YangPlusOneSmall.lean` übernommen, ohne `hTwo`: Körperwechsel zu `RatFunc K`, `removeZeroAlpha`, Yangs Schranke über `yang_theorem_one_proof` und `ceil_bound_iff`, `Fam.frame_gen`, `exists_moving_frame` und `moving_fiberProp`. Die verwendeten Sätze aus früheren Paketen tragen keine Voraussetzung an die Charakteristik. Für `large_s_defect` und `zero_d_s_eq_zero` steht das in Bestandsaufnahme §1.4 und Bericht 11.

**hergeleitet (Prosa)** — Nebenbefund: Der private Kern `yang_plus_one_algorithm_length_any` gilt auch für m ≥ 12 mit m ≡ 2, 3 (mod 5). Diese Klassen decken die Familiensätze nach Bestandsaufnahme §4.2 ohnehin. Ein öffentlicher Satz dafür ist nicht Teil des Auftrags und fehlt.

**hergeleitet (Prosa)** — m = 9 fällt nicht unter den Kern (`12 ≤ m`). Dort ist `m − x = 5` und `n ≥ 3`, also ist `s ≥ 2` nicht erzwungen (Profil A, Bestandsaufnahme §5).

## Build

**übernommen (Quelle)** — Umgebung:

- Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
- Lake version 5.0.0-src+611c117 (Lean version 4.36.0)
- Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (`git -C .lake/packages/mathlib rev-parse HEAD`), wie in `lean/lake-manifest.json`
- `lean/lakefile.toml` und `lean/lake-manifest.json` unverändert

Wie in Paket 11 war `release.lean-lang.org` gesperrt. `elan` kam über `elan-init.sh` aus dem GitHub-Repo `leanprover/elan`. Die Toolchain kam als `lean-4.36.0-linux.tar.zst` aus den GitHub-Releases von `leanprover/lean4`. Entpackt wurde sie mit dem Python-Paket `zstandard`, weil `zstd` fehlte. Eingebunden wurde sie mit `elan toolchain link leanprover/lean4:v4.36.0`. `lake exe cache get` holte 9117 Dateien in 1 min 4 s.

**übernommen (Quelle)** — Wie in den Berichten 10 und 11 wurden die Abhängigkeiten und die neuen Dateien nur für die Läufe nach `lean/` kopiert, mit `cmp` als bytegleich geprüft und danach entfernt. Danach gab `git status --porcelain` nur `erkundung/steigung-150-31/lean/paket-12/` aus, und `git diff --exit-code HEAD` endete mit Exitcode 0. Kopien (Quelle → Ziel unter `lean/`):

```text
erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean            YangBounds/SlopePolynomial.lean
erkundung/steigung-bauplan/paket-b/SlopeFrame.lean                 YangBounds/SlopeFrame.lean
erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean            YangBounds/SlopeErrorSpace.lean
erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean      YangBounds/SlopeMovingRelations1.lean
erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean  YangBounds/SlopeDimensions.lean
erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean        YangBounds/SlopeBrentFixed.lean
erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean       YangBounds/SlopeBrentMoving.lean
erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean         YangBounds/SlopeQuadratic.lean
erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean    YangBounds/SlopeQuadraticBound.lean
erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean            YangBounds/SlopeGrowth.lean
erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean         YangBounds/SlopeGrowthTwo.lean
erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean          YangBounds/SlopeFiberK52.lean
erkundung/steigung-150-31/lean/paket-11/SlopeHasse.lean            YangBounds/SlopeHasse.lean
paket-12/YangPlusOneAnyChar.lean                                   YangBounds/YangPlusOneAnyChar.lean
paket-12/Challenge3212Any.lean                                     MatMulRank/Challenge3212Any.lean
paket-12/Solution3212Any.lean                                      MatMulRank/Solution3212Any.lean
paket-12/Challenge3213Any.lean                                     MatMulRank/Challenge3213Any.lean
paket-12/Solution3213Any.lean                                      MatMulRank/Solution3213Any.lean
paket-12/ChallengeYangPlusOneFourModFive.lean                      MatMulRank/ChallengeYangPlusOneFourModFive.lean
paket-12/SolutionYangPlusOneFourModFive.lean                       MatMulRank/SolutionYangPlusOneFourModFive.lean
```

**übernommen (Quelle)** — Befehle aus `lean/`, mit Exitcode und Laufzeit (real):

| Befehl | Exitcode | Laufzeit |
| --- | --- | --- |
| `lake exe cache get` | 0 | 1 min 4 s |
| `timeout 1800s lake build YangBounds.SlopeGrowthTwo YangBounds.SlopeFiberK52 YangBounds.YangN3 MatMulRank.Solution` | 0 | 1 min 44 s |
| `timeout 1800s lake build YangBounds.SlopeHasse YangBounds.YangPlusOneAnyChar` | 0 | 7,9 s |
| `timeout 1800s lake env lean YangBounds/SlopeHasse.lean` | 0 | 4,7 s |
| `timeout 1800s lake env lean YangBounds/YangPlusOneAnyChar.lean` | 0 | 3,2 s |
| `timeout 1800s lake build MatMulRank.Solution3212Any MatMulRank.Solution3213Any MatMulRank.SolutionYangPlusOneFourModFive` | 0 | unter 1 min |
| `timeout 1800s lake env lean MatMulRank/Challenge3212Any.lean` | 0 | |
| `timeout 1800s lake env lean MatMulRank/Solution3212Any.lean` | 0 | |
| `timeout 1800s lake env lean MatMulRank/Challenge3213Any.lean` | 0 | |
| `timeout 1800s lake env lean MatMulRank/Solution3213Any.lean` | 0 | |
| `timeout 1800s lake env lean MatMulRank/ChallengeYangPlusOneFourModFive.lean` | 0 | |
| `timeout 1800s lake env lean MatMulRank/SolutionYangPlusOneFourModFive.lean` | 0 | |
| `timeout 1800s lake env lean <scratch>/Char2Check.lean` | 1, dann 1, dann 0 | |

Der Build-Befehl für das Paket ist also, nach dem Kopieren:

```text
cd lean
lake exe cache get
lake build YangBounds.YangPlusOneAnyChar MatMulRank.Solution3212Any MatMulRank.Solution3213Any MatMulRank.SolutionYangPlusOneFourModFive
```

**übernommen (Quelle)** — `YangPlusOneAnyChar.lean` baute beim ersten Lauf ohne Fehler. Die Bau-Ausgaben enthalten für die neuen Module keine Warnung. Die Warnungen im Log stammen aus vorhandenen Dateien. Die Challenges melden je die vorgesehene Warnung `declaration uses 'sorry'` in Zeile 50.

**übernommen (Quelle)** — `Char2Check.lean` lag nur im Scratch-Verzeichnis. Die Datei importiert die drei Solutions und `Mathlib.Algebra.Field.ZMod`, setzt `Fact (Nat.Prime 2)` und wendet die drei Sätze auf `ZMod 2` an (m = 12, 13, 19). Die ersten beiden Läufe scheiterten an der fehlenden Instanz `Field (ZMod 2)` (zuerst ohne Import, dann mit dem falschen Import `Mathlib.Data.ZMod.Basic`). Mit `Mathlib.Algebra.Field.ZMod` lief die Datei mit Exitcode 0. Ihre `#check`-Ausgabe:

```text
YangBounds.lower_bound_yang_plus_one_small_any : ∀ (K : Type u_1) [inst : Field K] (m : ℕ),
  m = 12 ∨ m = 13 → 24 * m + 7 ≤ 5 * YangBounds.tensorRank K 3 2 m
YangBounds.lower_bound_yang_plus_one_four_mod_five : ∀ (K : Type u_1) [inst : Field K] (m : ℕ),
  14 ≤ m → m % 5 = 4 → 24 * m + 7 ≤ 5 * YangBounds.tensorRank K 3 2 m
```

**übernommen (Quelle)** — Durchsuchung von `YangPlusOneAnyChar.lean` und der drei Solutions nach `sorry`, `admit`, `native_decide`, `opaque`, `axiom`: keine Treffer.

## Aussagen-Abgleich

**übernommen (Quelle)** — Wie in Bericht 10: Ein Python-Skript übernahm aus den getrennten Läufen die `#check`-Zeilen samt eingerückten Fortsetzungszeilen als Bytes. `cmp` Challenge gegen Solution ergab für alle drei Paare Exitcode 0. Der Block zwischen `-- BEGIN SHARED DEFINITIONS` und `-- END SHARED DEFINITIONS` stimmt in allen drei neuen Challenges und in `MatMulRank/Definitions.lean` mit `lean/MatMulRank/Challenge.lean` überein (`cmp`, je Exitcode 0). Gemeinsame `#check`-Ausgaben:

```text
MatMulRank.rank_three_two_twelve_ge_59_any.{u} (K : Type u) [Field K] : 59 ≤ MatMulRank.tensorRank K 3 2 12
MatMulRank.rank_three_two_thirteen_ge_64_any.{u} (K : Type u) [Field K] : 64 ≤ MatMulRank.tensorRank K 3 2 13
MatMulRank.rank_three_two_yang_plus_one_four_mod_five.{u} (K : Type u) [Field K] (m : ℕ) (hm : 14 ≤ m)
  (hmod : m % 5 = 4) : 24 * m + 7 ≤ 5 * MatMulRank.tensorRank K 3 2 m
```

```text
9adb1396197999ae47594f42cf24aace40d942f56286dbce8bd5d1d47f74ec8a  block-original.txt
2b54ae4a7cac59fc6e16aa80d6b85200bdc65cdc67835c05f9600206b2cecb47  check-Challenge3212Any.txt
0f77c52d9f12f74cafeedab20ca3a83775adabe74aad26de285ca149bf377aa5  check-Challenge3213Any.txt
faea2d49ff7a82db3f531ee3bf0746c55d52fecc1d1b6a77227e2a428fbc4a06  check-ChallengeYangPlusOneFourModFive.txt
```

`block-original.txt` hat dieselbe Prüfsumme wie in Bericht 10.

## Axiome

**übernommen (Quelle)** — Ausgaben der direkten Läufe.

`YangPlusOneAnyChar.lean`:

```text
'_private.YangBounds.YangPlusOneAnyChar.0.YangBounds.no_short_profile_any' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.YangBounds.YangPlusOneAnyChar.0.YangBounds.exclude_yang_short_scaled_any' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'_private.YangBounds.YangPlusOneAnyChar.0.YangBounds.yang_plus_one_algorithm_length_any' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'YangBounds.lower_bound_yang_plus_one_small_any' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.lower_bound_yang_plus_one_four_mod_five' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Solutions:

```text
'MatMulRank.rank_three_two_twelve_ge_59_any' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_thirteen_ge_64_any' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_yang_plus_one_four_mod_five' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Challenges (vorgesehener Satzplatz):

```text
'MatMulRank.rank_three_two_twelve_ge_59_any' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_thirteen_ge_64_any' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_yang_plus_one_four_mod_five' depends on axioms: [propext,
 sorryAx,
 Classical.choice,
 Quot.sound]
```

## Prüfsummen (SHA-256)

**übernommen (Quelle)** — Neue Dateien und die wichtigsten Vorlagen. Der SHA-256 dieses Berichts steht in der PR-Beschreibung.

```text
9fa0f7bf7c5d2aac08c4910f913f11c67d6d7092aace659d58f4fc8db97a27a3  erkundung/steigung-150-31/lean/paket-12/Challenge3212Any.lean
9c5b215bacbc053adfeffda3eac5fc5fd6333279849bec4a7a5c506746093bdc  erkundung/steigung-150-31/lean/paket-12/Challenge3213Any.lean
29b49b7ef2c15dde0a2a4924227692e191a28e50c17d89383b73e6566007c959  erkundung/steigung-150-31/lean/paket-12/ChallengeYangPlusOneFourModFive.lean
c311876499663a431f251d9df0d1ab040480a3a34619116ba825c780f4032806  erkundung/steigung-150-31/lean/paket-12/Solution3212Any.lean
b6a46e8c7b1c6f2549f719526d4d2a18d86b8fa111c720279d6e751d1d1b45cc  erkundung/steigung-150-31/lean/paket-12/Solution3213Any.lean
ffe0d88e531fe4bd83a78fa04d845e3359f2c7a4d5274c5012c92447f358e0e1  erkundung/steigung-150-31/lean/paket-12/SolutionYangPlusOneFourModFive.lean
dae808d31f891fba2378f20a3d4fe271876c217cec49811c6eb4ec511ea9e88d  erkundung/steigung-150-31/lean/paket-12/YangPlusOneAnyChar.lean
70402386a3db183770f52f8e31a682aedb9855d201085e3a138dcc38142a136f  erkundung/steigung-150-31/lean/paket-11/SlopeHasse.lean
9d69951041c41c746cfb90e36e1d8f11bb63b730ffc6f9fa6b53316d5c47ff5c  erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean
67c3cc72b79ae979dcafdbc19b661da2e6c11d7c4417ba776b51427da6aa6042  erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean
1b5be0fb30727114d8c00cd8abc6e429cff9aa54e1e476962eeb06e59c703df1  erkundung/steigung-150-31/lean/paket-10/YangPlusOneSmall.lean
582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a  lean/lean-toolchain
a19ec469f17e5d2b5ac0edf557f2ccd00fc4a85fb762d931088519d5fbc17787  lean/lakefile.toml
22ace114bd4f99c8096152e07a78c0f4eb5d227c42b9207e6f8fef30456c074c  lean/lake-manifest.json
66607db89055830218d4fce093498b587723eae650cbed65abfd96b0edc79b23  lean/MatMulRank/Challenge.lean
98eb2347b1c741c3683414fc0eb24547b3e1f6335901cecc1087cdbae656bb44  lean/MatMulRank/Definitions.lean
f6547d4cec1aa7bf25b7a4779d8fad3aeb0e6df8731fb34503ad107c6ab61d3c  lean/MatMulRank/Solution.lean
d80ded126a3d228805af2d55ab0dc844b577ac30911a577d795c26e30f184f64  lean/YangBounds/YangN3.lean
```

**übernommen (Quelle)** — Die Prüfsummen von `SlopeHasse.lean`, `SlopeFiberK52.lean` und `SlopeGrowthTwo.lean` stimmen mit Bericht 11 überein. Die übrigen Vorlagen in `lean/` und `YangPlusOneSmall.lean` stimmen mit Bericht 10 überein.

## Verbrauch

**übernommen (Quelle)** — Ein Rechenblock, deutlich unter 30 Minuten. Keine Subagenten, keine Fremdmodell-Anfragen.

## Was offen bleibt

**offen** — Eine Prüfung nach Abschnitt 5 des Protokolls steht aus. Diese Datei setzt keinen Status. Die Bestandsaufnahme nennt weitere offene Punkte, die dieses Paket nicht berührt: „eins über Yang“ für m ≡ 0, 1 (mod 5), ⟨3,2,20⟩, ⟨3,2,9⟩ (Fall A) und die beiden Steigungen.
