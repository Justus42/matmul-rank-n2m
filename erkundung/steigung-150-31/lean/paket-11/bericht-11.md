Außerhalb der Stufen, ungeprüft, kein Status.

# Paket 11: Zweite Hasse-Ableitung und Fall B ohne `2 ≠ 0`

Grundlage ist `main` bei `b011423`. Vorlage ist Fables Antwort `erkundung/fable-char2/fable-char2-k52-antwort.md` (§§2, 3, 6) mit der Lesenotiz `pruefung-fable-char2-k52.md`. Das Paket hat zwei neue Lean-Dateien. Unter `lean/` liegt nach den Läufen nichts Neues. Die Abhängigkeiten wurden wie in Bericht 10 nur für die Läufe bytegleich nach `lean/YangBounds/` kopiert und danach wieder entfernt.

- `SlopeHasse.lean` (Modul `YangBounds.SlopeHasse`): Aufträge 1 bis 3
- `NineShortAnyChar.lean` (Modul `YangBounds.NineShortAnyChar`): Auftrag 4

## Ergebnis in Kürze

Alle vier Teilaufträge sind in Lean umgesetzt. Kein Satz trägt eine Voraussetzung an die Charakteristik. Es gibt kein `sorry`. `#print axioms` nennt für jeden neuen Satz genau `[propext, Classical.choice, Quot.sound]`.

- `moving_second_brent_range'` steht ohne `hTwo`: `(ker brentU).map brentQ ≤ subP1 M (J M) ⊓ Usp M`.
- Bei `d = 0` und Faserinklusion folgen `brentQ = 0` und `s = 0`.
- Für die Länge 44 bleibt nach der Profilreduktion nur Profil A `(v,g,d,e,h*,n,s) = (3,0,0,0,1,3,0)`. Profil B `(3,1,0,0,0,4,1)` scheidet aus.
- Als Brücke steht `rank_3_2_9_of_noCaseA`: Jeder Körper, für den Profil A über `RatFunc K` ausgeschlossen ist, erfüllt `45 ≤ tensorRank K 3 2 9`, ohne Annahme an die Charakteristik.

Die Übersetzung (H2) → (H2′) trägt ohne Lücke (Abschnitt „Übersetzung“).

## Neue Sätze

`A` steht für die Ausgabe `[propext, Classical.choice, Quot.sound]` von `#print axioms`.

| Lean-Name | Datei | Inhalt | Axiome |
| --- | --- | --- | --- |
| `exists_hasse_pair` | SlopeHasse | Auf `RatFunc k` gibt es eine Derivation `D₁` und eine `k`-lineare Abbildung `D₂` mit `D₁ z = 1`, `D₂ z = 0` und `D₂(fg) = D₂f·g + D₁f·D₁g + f·D₂g`. Kopf wie in Fable §6. | A |
| `total_second` | SlopeHasse | `D₂` des Werts `Σ Aᵢ(z)Q(ξᵢ)` ist `jetValue(D₂ξ) + jetFirst(D₁ξ) − Σ Bᵢ·p(ξᵢ)`, also (H2) vor der Normierung | A |
| `second_hasse_relation` | SlopeHasse | (H2′): Für `j ∈ J³₀` mit `brentU j = 0` gibt es `j' ∈ J³₀` mit `j'ᵢ = Q(D₁ξᵢ)` und `brentQ j = Σ aᵢ·Q(D₂ξᵢ) − brentU j'` | A |
| `moving_second_brent_range'` | SlopeHasse | T-17′: `(ker brentU).map brentQ ≤ subP1 M (J M) ⊓ Usp M` | A |
| `zero_d_S_inf_Usp` | SlopeHasse | `hInf` aus `usp_le_g` als eigener Satz: bei `d = 0` und FE gilt `S ⊓ U = ⊥` | A |
| `directional_square_eq` | SlopeHasse | `hz` aus `c_square_mem_usp` als eigener Satz: Für `h ∈ V₀` mit `psi h = 0` ist der zweite gerichtete Fehler längs `(1,0)` an `a₁h` gleich `c₁²h`. Statt `d = 0` genügt `brentU = 0`. | A |
| `zero_d_brentQ` | SlopeHasse | T-70′: bei `d = 0` und FE gilt `brentQ = 0` | A |
| `zero_d_s_eq_zero` | SlopeHasse | bei `d = 0` und FE gilt `s = 0` | A |
| `zero_d_no_positive_s` | NineShortAnyChar | `¬(d = 0 ∧ 0 < s)` im bewegten Rahmen mit FE, für beliebige `m`, `r` | A |
| `nine_short_profile_any` | NineShortAnyChar | L1 ohne `hTwo`: Länge 44, bewegter skalierter Rahmen mit FE ⇒ Profil A | A |
| `nine_short_scaled_caseA` | NineShortAnyChar | Ein skaliertes Verfahren der Länge 44 mit FE hat einen bewegten Rahmen mit Profil A | A |
| `nine_algorithm_length_bound_of_noCaseA` | NineShortAnyChar | `NoCaseA (RatFunc K)` ⇒ jedes Verfahren für ⟨3,2,9⟩ über `K` hat Länge ≥ 45 | A |
| `rank_3_2_9_of_noCaseA` | NineShortAnyChar | `NoCaseA (RatFunc K)` ⇒ `45 ≤ tensorRank K 3 2 9` | A |

`NoCaseA k` ist eine neue Definition. Sie besagt: Kein skaliertes Verfahren der Länge 44 über `k` mit FE hat einen skalierten bewegten Rahmen mit FE und Profil A. Sie ist die einzige verbleibende Voraussetzung von `rank_3_2_9_of_noCaseA`. Ihr Beweis ist Fall A (L3 der Restbilanz) und steht aus.

Weitere öffentliche Definitionen: `shiftPolynomial`, `shiftRatFunc`, `hasse`, `hasseLinear`, `hasseDerivation`, `dotL`, `jetValue`, `jetFirst`, `NoCaseA`. Öffentliche Hilfssätze ohne eigene Achse: `constantCoeff_shiftPolynomial`, `shiftPolynomial_isUnit`.

## Aufbau

**Auftrag 1, Hasse-Ableitungen.** Gewählt ist der Weg über `RatFunc k`, nicht die Alternative mit polynomialen ξ. Der Ringhomomorphismus `k[X] → F⟦ε⟧`, `p ↦ p(z + ε)`, ist `Polynomial.eval₂RingHom`. Der konstante Koeffizient des Bildes ist `algebraMap p`, also ist das Bild jedes Nichtnullteilers nach `PowerSeries.isUnit_iff_constantCoeff` eine Einheit. `IsLocalization.lift` setzt die Abbildung auf `RatFunc k` fort. Das ist im fixierten Stand verfügbar, denn `RatFunc k` ist eine `IsFractionRing k[X]`-Instanz. `RatFunc.liftRingHom` passt nicht, weil es einen Körper als Ziel verlangt. `Dₙ f` ist der `n`-te Koeffizient. Beide Leibniz-Regeln folgen aus `PowerSeries.coeff_mul` und `Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk`. `Polynomial.hasseDeriv` wird nicht gebraucht. Zusätzliche Importe aus Mathlib: nur `Mathlib.RingTheory.PowerSeries.Inverse`.

**Auftrag 2.** `total_second` braucht neben der Leibniz-Regel zweiter Ordnung nur `D₂ 1 = 0`. Das folgt aus der Regel selbst: `D₂1 = D₂1 + D₁1·D₁1 + D₂1` und `D₁1 = 0`. Daraus folgt `D₂ c = 0` für Konstanten. Damit gelten `D₂(Aᵢ + zBᵢ) = 0`, `D₂ p(H) = p(D₂H)` und `D₂ Q(H) = Q(D₂H) − p(D₁H)`. Die Summe ergibt (H2) in der Form von Fables Kopf für `total_second`.

**Auftrag 3.** `zero_d_brentQ` setzt `brentU = 0` (T-69) in T-17′ ein, mit `ker 0 = ⊤` und `zero_d_S_inf_Usp`. `zero_d_s_eq_zero` folgt dem Weg aus Fable §3. Aus `brentU = brentQ = 0` geben `zero_brent_directional` und `zero_brent_quadratic_budgets` (Richtung aus `exists_good_direction` über dem unendlichen Körper `F`) `W = 0` und `bE = 0`, also `psi = 0`. Für `v ∈ V₀` folgt aus `directional_square_eq` die Gleichung `c₁²v = 0`. Punktweise ist dann `c₁v = 0`, und `c_comb_injective` gibt `v = 0`. Also ist `V₀ = ⊥` und `s = 0`.

**Auftrag 4.** Fallunterscheidung mit DIM1, DIM2, `koszul_defects_nonneg`, K39a (`positive_s_defect`), K39b (`large_s_defect`) und `zero_d_s_eq_zero`. Mit `x = 4` gilt: Aus `d = 0` folgt `s = 0`, dann `2g + 3e + h* = 1`, also Profil A. Bei `d ≥ 1` und `s = 0` gibt DIM2 einen Widerspruch. Bei `d ≥ 1` und `s ≥ 1` erzwingen K39a und DIM1 `v = 2`, `d = 1`, dann `s = 2`, und K39b gibt `v ≥ 3`. Weder `quadratic_dim_three`, `usp_le_g` noch `zero_d_s_bound` werden gebraucht. Die Rangbrücke ist `nine_algorithm_length_bound` aus `SmallRanksNine.lean`, nur mit ausgetauschtem Ausschluss.

## Übersetzung (H2) → (H2′)

Fable hatte die Definitionen nur aus ihren Verwendungen erschlossen. Die Lesenotiz nennt diese Übersetzung als Fehlerquelle. In Lean trägt sie ohne Änderung an Fables Formel. Die Schritte in `second_hasse_relation`:

1. `jetValue ξ = 0` aus `j ∈ J³₀` über `sum_zero_iff`, wie in `differentiated_sum`.
2. `jetFirst ξ = 0` aus `brentU j = 0` über `first_normalized`.
3. `total_value` mit `D₁` gibt `jetValue(D₁ξ) = 0`, also `j' := (Q(D₁ξᵢ))ᵢ ∈ J³₀`, wie in `differentiated_second`.
4. `total_second` an der Stelle `t`, mit `sum_normalized` für `D₂ξ`, `first_normalized` für `j'` und `second_normalized` für `j`, gibt `0 = A₀(t)·[Σ aᵢQ(D₂ξᵢ) − brentU j' − brentQ j](t)`.
5. `A₀(t) ≠ 0` (`hm.a0_ne_zero`) kürzt.

Die drei Normierungslemmata passen also ohne Zusatzannahme. Der erste Summand liegt in `S` wie in `moving_brent_range` (`a₀ = 1`, Werte von `Q` in `J`). Der zweite liegt nach `moving_brent_range` in `S`. `second_mem_U` liefert `U`. Eine Stelle, an der die Übersetzung nicht trägt, habe ich nicht gefunden.

Vorzeichen: Fable schreibt `0 = D^[2](𝔾ξ) = 𝔾^[2]ξ + …` mit `𝔾^[2] = −G₂`. In Lean entspricht `−Σ Bᵢ·p(ξᵢ)` in `total_second` dem Term `𝔾^[2]ξ`. Das Ergebnis (H2′) stimmt mit Fables Formel überein.

## Abweichungen und Kopien

- Die Hilfssätze aus `SlopeBrentMoving.lean` sind dort `private`. In `SlopeHasse.lean` stehen deshalb wörtliche Kopien als `private`: `fixed_beta_derivative`, `p_derivative`, `Q_derivative`, `alpha_parameter_derivative`, `total_value`, `a_scaled`, `b_scaled`, `sum_normalized`, `sum_zero_iff`, `sum_syzygy`, `pi_coordinates`, `first_normalized`, `second_normalized`, `syzygy_coordinates`, `moving_scaled`, `second_mem_U`. `unscaledValue` und `unscaledFirst` heißen hier `jetValue` und `jetFirst` und sind öffentlich, weil `total_second` sie im Kopf nennt.
- Aus `SlopeFiberK52.lean` sind `zero_d_inf_eq_bot` und `first_direction_zero` als `private` kopiert.
- Fables Kopf für `total_second` war ein Kommentar. Der Lean-Kopf nimmt `D₁`, `D₂` und die drei Eigenschaften als Argumente und schreibt `dotL D₂`, `dot D₁` für die Einträge.
- `directional_square_eq` setzt `brentU = 0` voraus statt `hm`, `hf`, `hd`. Das ist schwächer und reicht.
- Auftrag 4 ist als Profilsatz plus bedingte Rangschranke umgesetzt. Ein unbedingter Satz `45 ≤ tensorRank K 3 2 9` in Charakteristik 2 ist nicht möglich, solange Fall A offen ist.

## Build

Lean `4.36.0` (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), Lake `5.0.0-src+611c117`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` aus `lean/lake-manifest.json`. `lakefile.toml` und `lake-manifest.json` unverändert (`git diff --exit-code` mit Exitcode 0).

Umgebung: `release.lean-lang.org` war gesperrt. Die Toolchain kam als `lean-4.36.0-linux.tar.zst` aus den GitHub-Releases von `leanprover/lean4` und wurde mit `elan toolchain link` eingebunden. `cache.mathlib.org` war zunächst gesperrt und wurde für die Sitzungsumgebung freigegeben. Danach holte `lake exe cache get` 9117 Dateien in 42 s.

Befehle aus `lean/`, nach dem Kopieren der Abhängigkeiten (Liste wie Bericht 10, dazu `paket-5/SmallRanks.lean`, `paket-7/*.lean`) und der beiden neuen Dateien nach `YangBounds/`:

| Befehl | Exitcode | Laufzeit (real) |
| --- | --- | --- |
| `lake exe cache get` | 0 | 42 s |
| `lake build YangBounds.SlopeFiberK52 YangBounds.SmallRanks YangBounds.SlopeGrowthTwo` | 0 | 1 min 32 s |
| `lake build YangBounds.SlopeHasse YangBounds.NineShortAnyChar` (neue Module frisch, Rest aus dem Bau davor) | 0 | 9,9 s (SlopeHasse 5,0 s, NineShortAnyChar 2,2 s) |
| `lake env lean YangBounds/SlopeHasse.lean` | 0 | 6,6 s |
| `lake env lean YangBounds/NineShortAnyChar.lean` | 0 | 3,3 s |
| `lake env lean <scratch>/Char2Check.lean` | 0 | 20 s |

Der Build-Befehl für das Paket ist also:

```
cd lean
lake exe cache get
lake build YangBounds.SlopeHasse YangBounds.NineShortAnyChar
```

Die Ausgabe des letzten Baus enthält für die beiden neuen Module keine Warnung. Die Warnungen im Log stammen aus vorhandenen Dateien (`Basic`, `YangN3Teil2`, `YangN3Teil3` und andere).

`Char2Check.lean` lag nur im Scratch-Verzeichnis. Die Datei instanziiert `zero_d_s_eq_zero` über `RatFunc (ZMod 2)` und `rank_3_2_9_of_noCaseA` über `ZMod 2` und gibt die Köpfe von `moving_second_brent_range'`, `exists_hasse_pair`, `zero_d_brentQ` und `nine_short_profile_any` mit `#check` aus. Keiner der Köpfe enthält eine Annahme an `2`.

Zwischenläufe von `lake env lean YangBounds/SlopeHasse.lean`, in Reihenfolge: 1 (fehlender Import `PowerSeries`, nach 10 min von Hand abgebrochen), 1 (Abschnittsvariablen für die Leibniz-Regel nicht elaboriert, `rw`-Reihenfolge), 1 (dasselbe), 0, 0 (nach Entfernen unbenutzter `simp`-Argumente). `NineShortAnyChar.lean`: 0 beim ersten Lauf.

Durchsuchung der beiden Dateien nach `sorry`, `admit`, `native_decide`, `opaque`, `axiom`: keine Treffer.

## Prüfsummen (SHA-256)

```
70402386a3db183770f52f8e31a682aedb9855d201085e3a138dcc38142a136f  erkundung/steigung-150-31/lean/paket-11/SlopeHasse.lean
ef3a752189bb148e61997b89e538cca921391a063e892d9326af4bce1d77a4fe  erkundung/steigung-150-31/lean/paket-11/NineShortAnyChar.lean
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
9d69951041c41c746cfb90e36e1d8f11bb63b730ffc6f9fa6b53316d5c47ff5c  erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean
67c3cc72b79ae979dcafdbc19b661da2e6c11d7c4417ba776b51427da6aa6042  erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean
```

`SlopeDimensionsIntegrated.lean` lag beim Lauf als `YangBounds/SlopeDimensions.lean`. Die temporären Kopien waren bytegleich mit `cmp` geprüft.

## Was offen bleibt

- Fall A ist unberührt. `NoCaseA` ist die einzige Voraussetzung von `rank_3_2_9_of_noCaseA`.
- Fables §4 (K52′, κ, die Fassung über 𝒳) ist nicht in Lean übersetzt.
- `moving_second_direction_range` (T-18) hat dieselbe Stelle mit der 2. Eine Fassung ohne `hTwo` habe ich nicht gebaut, sie wird für Fall B nicht gebraucht.
- Eine Prüfung nach Abschnitt 5 steht aus. Diese Datei setzt keinen Status.
