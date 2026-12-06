Außerhalb der Stufen, ungeprüft, kein Status.

# Antigravity-Abgleich der Lean-Aussagen von Paket 16 (Yang + 1 für m = 16 über jedem Körper)

**übernommen (Quelle)** — Gegenstand: `erkundung/steigung-150-31/lean/paket-16/` auf `main`, Commit `5498e7901ad819087e93a370978404ec7a19d04a`. Auftrag: `erkundung/steigung-150-31/auftrag-antigravity-abgleich-paket-16.md`. Gelesen wurden ausschließlich die im Auftrag genannten Dateien: `CLAUDE.md`, die Lean-Dateien und die letzten drei Abschnitte von `bericht-16.md` in `erkundung/steigung-150-31/lean/paket-16/`, `lean/MatMulRank/Definitions.lean`, `tensorRank_eq_yangBounds` in `lean/MatMulRank/Solution.lean` (Zeilen 63–76), `erkundung/char2-allgemein/chatgpt-c16-w0-r1.md`, `erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md` (§0 bis §3) sowie der Satzkopf von `sixteen_short_profile` in `erkundung/steigung-150-31/lean/paket-15/SlopeFifteen.lean` (Zeilen 1438–1443). Gesperrte Dateien (`pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`) und sonstige nicht genannte Dateien (insbesondere `lean/MatMulRank/Challenge.lean` und `paket-17/ChallengeSlope40283.lean`) wurden nicht geöffnet.

**offen** — In der Arbeitsumgebung sind `lake`, `lean` und `elan` nicht installiert (`which lake lean elan` lieferte keinen Treffer). Ein eigener Lean-Lauf wurde daher nicht ausgeführt; der Abgleich erfolgte durch direkte Quelltext-, Prosa-, `cmp`-/`diff`- und SHA-256-Kontrolle.

## Übersicht der Urteile

| Kontrollpunkt | Urteil | Kurzbegründung |
|---|---|---|
| 1. Hauptaussage | **stimmt überein** | Challenge- und Solution-Satzköpfe wörtlich identisch, nur `[Field K]`, Definitionsblock bytegleich mit `lean/MatMulRank/Definitions.lean`. |
| 2. Zusammenbau ohne Lücke | **stimmt überein** | Alle Fälle (Charakteristik, B, w, R, ν) lückenlos abgedeckt; Rahmenannahmen (`Scaled`, `FiberProp`, `Moves`, gute Richtungen) werden für jedes Verfahren hergestellt. |
| 3. Fall 2 ≠ 0 | **stimmt mit Abweichung** (stört nicht) | `lower_bound_yang_plus_one_sixteen` wird nicht aufgerufen; stattdessen wiederholt `yang_plus_one_sixteen_algorithm_length_any` den Rahmenbau und ruft im Zweig `(2 : F) ≠ 0` von `c16_B_ne_three_any` direkt `c16_B_ne_three` ohne Zusatzannahme auf. |
| 4. Fall 2 = 0, Zweig B = 3 | **stimmt überein** | Alle fünf Satzköpfe entsprechen den Prosa-Schritten und sind gleich stark oder stärker; `FiberProp M` (in drei Sätzen) und `Scaled M` (in `c16_w0_no_small_DE`) entsprechen den dokumentierten Rahmenanschlüssen. |
| 5. Bericht (`bericht-16.md`) | **stimmt überein** | Alle 26 Satzzeilen, die 6 Prosa-Abweichungen, `diff`, `cmp` gegen `Definitions.lean`, Block-SHA-256, alle 9 Datei-SHA-256, `grep` und Probe-Inhalte stimmen exakt; Lean-Lauf und `cmp` gegen nicht gelesene Dateien bleiben **offen**. |

---

## Kontrollpunkt 1: Hauptaussage

**Urteil: stimmt überein.**

**übernommen (Quelle)** — Wörtlicher Vergleich der Satzköpfe:

- `erkundung/steigung-150-31/lean/paket-16/ChallengeYangPlusOneSixteenAny.lean`, Zeilen 50–51 (im `namespace MatMulRank`, `universe u` auf Zeile 48):

```lean
theorem rank_three_two_yang_plus_one_sixteen_any (K : Type u) [Field K] :
    24 * 16 + 7 ≤ 5 * tensorRank K 3 2 16 := by
```

- `erkundung/steigung-150-31/lean/paket-16/SolutionYangPlusOneSixteenAny.lean`, Zeilen 15–16 (im `namespace MatMulRank`, `universe u` auf Zeile 13):

```lean
theorem rank_three_two_yang_plus_one_sixteen_any (K : Type u) [Field K] :
    24 * 16 + 7 ≤ 5 * tensorRank K 3 2 16 := by
```

- `erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoWzeroR1.lean`, Zeilen 1135–1136 (im `namespace YangBounds`):

```lean
theorem lower_bound_yang_plus_one_sixteen_any (K : Type*) [Field K] :
    24 * 16 + 7 ≤ 5 * YangBounds.tensorRank K 3 2 16 := by
```

- `lean/MatMulRank/Solution.lean`, Zeilen 63–64 (von `SolutionYangPlusOneSixteenAny.lean`, Zeile 17 verwendet):

```lean
theorem tensorRank_eq_yangBounds (K : Type u) [Field K] (n l m : ℕ) :
    tensorRank K n l m = YangBounds.tensorRank K n l m := by
```

**hergeleitet (Prosa)** — Befund zu allen drei Teilfragen:

1. **Wörtliche Gleichheit:** `rank_three_two_yang_plus_one_sixteen_any` stimmt in `ChallengeYangPlusOneSixteenAny.lean` (Z. 50–51) und `SolutionYangPlusOneSixteenAny.lean` (Z. 15–16) zeichengleich überein, einschließlich Namensraum (`MatMulRank`), Universenvariable (`u`) und Typ. Die Solution verbindet Challenge-Rang und Projektrang über `rw [tensorRank_eq_yangBounds]` (Z. 17) und `exact YangBounds.lower_bound_yang_plus_one_sixteen_any K` (Z. 18).
2. **Keine Charakteristik-Annahme:** Sowohl in Challenge und Solution als auch in `YangBounds.lower_bound_yang_plus_one_sixteen_any` steht ausschließlich `[Field K]` ohne jede Charakteristik-Annahme (kein `(2 : K) ≠ 0`, kein `CharP`, kein `NeZero 2`).
3. **Definitionsblock:** Der 33-zeilige Block von `-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS` in `ChallengeYangPlusOneSixteenAny.lean` (Z. 12–44) ist mit `lean/MatMulRank/Definitions.lean` (Z. 26–58) bytegleich (`cmp` Exitcode 0; SHA-256 ohne abschließenden Zeilenumbruch: `7403d8085c34213b33f9d9bd588a82d5aa64f251f2281188fb47f7e4035967de`). Auch `module` (Z. 1), die vier `public import`-Zeilen (Z. 3–6) und `@[expose] public section` (Z. 8) stimmen wörtlich überein.

---

## Kontrollpunkt 2: Zusammenbau ohne Lücke

**Urteil: stimmt überein.**

**hergeleitet (Prosa)** — Vollständige Verfolgung der Beweiskette vom Hauptsatz bis zu den Einzelzweigen:

1. **Einstieg und Reduktion auf Profil C16:**
   - `MatMulRank.rank_three_two_yang_plus_one_sixteen_any` (`SolutionYangPlusOneSixteenAny.lean`, Z. 15–18) → `MatMulRank.tensorRank_eq_yangBounds` (`lean/MatMulRank/Solution.lean`, Z. 63) → `YangBounds.lower_bound_yang_plus_one_sixteen_any` (`SlopeSixteenCharTwoWzeroR1.lean`, Z. 1135–1138).
   - `lower_bound_yang_plus_one_sixteen_any` gewinnt über `tensorRank_attained` ein minimales Verfahren `alg : BilinearAlgorithm K 3 2 16 r` und ruft `YangBounds.yang_plus_one_sixteen_algorithm_length_any` (`SlopeSixteenCharTwoWzeroR1.lean`, Z. 1123–1132) auf:
     ```lean
     theorem yang_plus_one_sixteen_algorithm_length_any (K : Type*) [Field K] {r : ℕ}
         (alg : BilinearAlgorithm K 3 2 16 r) : 24 * 16 + 7 ≤ 5 * r := by
     ```
   - Per `by_contra! hShort` (Z. 1125) gilt `5 * r ≤ 24 * 16 + 6`. Darauf wird `sixteen_short_profile` (`paket-15/SlopeFifteen.lean`, Z. 1438–1443) angewendet:
     ```lean
     theorem sixteen_short_profile (K : Type u) [Field K] {r : ℕ}
         (alg : BilinearAlgorithm K 3 2 16 r) (hShort : 5 * r ≤ 24 * 16 + 6) :
         ∃ (r' : ℕ) (scaled : BilinearAlgorithm (RatFunc K) 3 2 16 r')
           (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 16 r'),
           r' ≤ r ∧ Scaled scaled ∧ FiberProp scaled ∧ Moves scaled M ∧ Scaled M ∧ r' = 78 ∧
           v M = 4 ∧ g M = 0 ∧ d M = 1 ∧ e M = 0 ∧ hStar M = 0 ∧ n M = 7 ∧ s M = 3 := by
     ```
   - **Herstellung der Hilfsannahmen:** `Scaled scaled`, `FiberProp scaled`, `Moves scaled M` und `Scaled M` werden für jedes kurze Verfahren `alg` über beliebigem Körper `K` durch `sixteen_short_profile` hergestellt, nicht vorausgesetzt. `FiberProp M` für den bewegten Rahmen wird in `c16_B_ne_four_of_alg` (`SlopeSixteen.lean`, Z. 3380–3382) und `c16_B3_char_two_false_of_alg` (`SlopeSixteenCharTwoWzeroR1.lean`, Z. 1098–1101) jeweils über `moving_fiberProp` aus `Scaled scaled`, `FiberProp scaled`, `Scaled M` und `Moves scaled M` erzeugt. Gute Richtungen werden nirgends vorausgesetzt, sondern über dem unendlichen Körper `F = RatFunc (RatFunc K)` (`infinite_ratFunc`) existentiell hergestellt (`exists_good_direction` in `c16_restriction` Z. 1529, `c16_B3_branch` Z. 1851, `c16_B3_branch_any` Z. 213; `generic_good_directions` in `c16_B3_w1_Yline` Z. 1989; drei gute Richtungen in `c16_B_ne_four` Z. 3277–3285).

2. **Fallunterscheidung nach `B = bE M : ℕ`:**
   - `c16_restriction` (`SlopeSixteen.lean`, Z. 1523–1527, charakteristikfrei): liefert `2 ≤ bE M` und `bE M ≤ 4`. Damit bleiben genau `B ∈ {2, 3, 4}`.
     ```lean
     theorem c16_restriction (hm : Moves alg M) (hs : Scaled M) (hg : g M = 0) (hd : d M = 1)
         (hh : hStar M = 0) (hn : n M = 7) (hsv : s M = 3) :
         2 ≤ bE M ∧ bE M ≤ 4 ∧ eta M ≤ 1 ∧
           6 * (7 - (bE M : ℤ)) ≤ (finrank F (HP2 M) : ℤ) + 3 * bE M + 3 * eta M - 3 ∧
           (bE M = 2 → 24 ≤ finrank F (HP2 M)) := by
     ```
   - `B ≠ 2`: `c16_B_ne_two` (`SlopeSixteen.lean`, Z. 1781–1782, charakteristikfrei).
   - `B ≠ 4`: `c16_B_ne_four_of_alg` (`SlopeSixteen.lean`, Z. 3380–3382) → `c16_B_ne_four` (`SlopeSixteen.lean`, Z. 3273–3274, charakteristikfrei).
   - `B ≠ 3`: `c16_B_ne_three_any` (`SlopeSixteenCharTwoWzeroR1.lean`, Z. 1105–1110).
   - `omega` (Z. 1132) schließt alle Werte von `bE M` lückenlos aus.

3. **Fallunterscheidung nach Charakteristik im Zweig `B = 3`:**
   - `c16_B_ne_three_any` (`SlopeSixteenCharTwoWzeroR1.lean`, Z. 1105–1110):
     ```lean
     theorem c16_B_ne_three_any (hsa : Scaled alg) (hfa : FiberProp alg) (hm : Moves alg M)
         (hs : Scaled M) (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) :
         bE M ≠ 3 := by
       by_cases hTwo : (2 : F) = 0
       · exact fun hB => c16_B3_char_two_false_of_alg hsa hfa hm hs hTwo hg hd hn hsv hB
       · exact c16_B_ne_three hm hs hTwo hg hd hn hsv
     ```
   - `by_cases hTwo : (2 : F) = 0` über dem Rahmenkörper `F = RatFunc (RatFunc K)` deckt `(2 : F) = 0` und `(2 : F) ≠ 0` vollständig ab.

4. **Fallunterscheidung nach `w` und `R` im Zweig `2 = 0, B = 3`:**
   - `c16_B3_char_two_false_of_alg` (`SlopeSixteenCharTwoWzeroR1.lean`, Z. 1098–1101) → `c16_B3_char_two_false` (`SlopeSixteenCharTwoWzeroR1.lean`, Z. 1085–1095).
   - **Zweig `w = finrank F (Isp M)`:**
     - `c16_B3_char_two_w_zero` (`SlopeSixteenCharTwoYline.lean`, Z. 613–619) ruft `c16_B3_branch_any` (`SlopeSixteenCharTwo.lean`, Z. 205–211) auf und erhält `finrank F (Isp M) ≤ 1`.
     - Per `rcases Nat.lt_or_ge (finrank F (Isp M)) 1`: `w = 0` bleibt übrig; `w ≥ 1` (also `w = 1`) fällt durch `c16_B3_w1_false` (`SlopeSixteenCharTwoYline.lean`, Z. 597–603) → `c16_B3_w1_Yline` (`SlopeSixteenCharTwo.lean`, Z. 1982–1986; schließt intern `ν = 0, R = 0` via `c16_R0_nu0_false` Z. 913 und `ν = 0, R = 1` via `c16_R1_u0_false` Z. 1220 und `c16_R1_u_ne_false` Z. 1496 aus, und liefert den verbleibenden Y-Linien-Zweig `ν = 1, R = 0, u = 1, q = 1`) → `c16_Yline_false` (`SlopeSixteenCharTwoYline.lean`, Z. 376–379).
   - **Zweig `R = rE M l` bei `w = 0`:**
     - `c16_B3_branch_any` (`SlopeSixteenCharTwo.lean`, Z. 205–211) liefert eine gute Richtung `l` mit `rE M l ≤ 1` und die Disjunktion `hbr` (entweder Y-Linie mit `rE M l = 0`, oder `ν = 0, u = 2, q = 1, a_U = 1` mit `rE M l = 1 → ... ∧ finrank F (EE M) = 1`).
     - Per `rcases Nat.lt_or_ge (rE M l) 1` (`SlopeSixteenCharTwoWzeroR1.lean`, Z. 1090):
       - `R < 1` (also `R = 0`, deckt beide `ν ∈ {0, 1}` zugleich ab): `c16_B3_char_two_R0_false` (`SlopeSixteenCharTwoWzero.lean`, Z. 474–478) → `c16_w0_R0_false` (`SlopeSixteenCharTwoWzero.lean`, Z. 446–457) → `H_le_WP1_of_w0` (`SlopeSixteenCharTwoWzero.lean`, Z. 419–420) + `c16_w0_R0_false_of_WP1` (`SlopeSixteenCharTwoClose.lean`, Z. 703–706).
       - `R ≥ 1` (zusammen mit `rE M l ≤ 1` also `R = 1`): Der erste Disjunkt von `hbr` hat `rE M l = 0` (`omega`), der zweite liefert `uDim M = 2`, `qDim M = 1`, `finrank F (EE M) = 1` für `c16_w0_R1_false` (`SlopeSixteenCharTwoWzeroR1.lean`, Z. 1063–1081) → `c16_w0_R1_DE_eq_DH'` (`SlopeSixteenCharTwoWzero.lean`, Z. 460–470) → `c16_w0_R1_DE_eq_DH` (`SlopeSixteenCharTwoClose.lean`, Z. 732–735) + `c16_w0_no_small_DE` (`SlopeSixteenCharTwoWzeroR1.lean`, Z. 935–937).

**übernommen (Quelle)** — Zusammenfassung der Kette (Satzname, Datei, Zeile):

| Schritt | Satzname | Datei, Zeile |
|---|---|---|
| Challenge/Solution | `MatMulRank.rank_three_two_yang_plus_one_sixteen_any` | `paket-16/SolutionYangPlusOneSixteenAny.lean`, 15 |
| Rang-Gleichheit | `MatMulRank.tensorRank_eq_yangBounds` | `lean/MatMulRank/Solution.lean`, 63 |
| Hauptsatz `YangBounds` | `YangBounds.lower_bound_yang_plus_one_sixteen_any` | `paket-16/SlopeSixteenCharTwoWzeroR1.lean`, 1135 |
| Verfahrenslänge | `YangBounds.yang_plus_one_sixteen_algorithm_length_any` | `paket-16/SlopeSixteenCharTwoWzeroR1.lean`, 1123 |
| Profilreduktion C16 | `sixteen_short_profile` | `paket-15/SlopeFifteen.lean`, 1438 |
| `2 ≤ B ≤ 4` | `c16_restriction` | `paket-16/SlopeSixteen.lean`, 1523 |
| `B ≠ 2` | `c16_B_ne_two` | `paket-16/SlopeSixteen.lean`, 1781 |
| `B ≠ 4` | `c16_B_ne_four_of_alg`, `c16_B_ne_four` | `paket-16/SlopeSixteen.lean`, 3380 / 3273 |
| `B ≠ 3` (alle Char.) | `c16_B_ne_three_any` | `paket-16/SlopeSixteenCharTwoWzeroR1.lean`, 1105 |
| `B ≠ 3` (`2 ≠ 0`) | `c16_B_ne_three`, `c16_B3_branch` | `paket-16/SlopeSixteen.lean`, 3505 / 1845 |
| `B ≠ 3` (`2 = 0`) | `c16_B3_char_two_false_of_alg`, `c16_B3_char_two_false` | `paket-16/SlopeSixteenCharTwoWzeroR1.lean`, 1098 / 1085 |
| Zweigliste `B = 3` | `c16_B3_branch_any` | `paket-16/SlopeSixteenCharTwo.lean`, 205 |
| `w = 0` (`2 = 0`) | `c16_B3_char_two_w_zero`, `c16_B3_w1_false` | `paket-16/SlopeSixteenCharTwoYline.lean`, 613 / 597 |
| `w = 1` → Y-Linie | `c16_B3_w1_Yline` (`c16_R0_nu0_false`, `c16_R1_u0_false`, `c16_R1_u_ne_false`) | `paket-16/SlopeSixteenCharTwo.lean`, 1982 (913 / 1220 / 1496) |
| Y-Linien-Zweig | `c16_Yline_false` (`c16_Yline_square_plane`, `c16_Yline_lift`, `c16_Yline_errors_not_both_zero`) | `paket-16/SlopeSixteenCharTwoYline.lean`, 376 (`Close`, 1011 / 1077 / 1150) |
| `w = 0, R = 0` | `c16_B3_char_two_R0_false`, `c16_w0_R0_false`, `H_le_WP1_of_w0`, `c16_w0_R0_false_of_WP1` | `paket-16/SlopeSixteenCharTwoWzero.lean`, 474 / 446 / 419; `Close`, 703 |
| `w = 0, R = 1` | `c16_w0_R1_false`, `c16_w0_R1_DE_eq_DH'`, `c16_w0_R1_DE_eq_DH`, `c16_w0_no_small_DE` | `paket-16/SlopeSixteenCharTwoWzeroR1.lean`, 1063 / 935; `Wzero`, 460; `Close`, 732 |

---

## Kontrollpunkt 3: Fall 2 ≠ 0

**Urteil: stimmt mit Abweichung (stört nicht).**

**übernommen (Quelle)** — Satzköpfe im Vergleich:

- `erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean`, Zeilen 3742–3758:

```lean
theorem yang_plus_one_sixteen_algorithm_length (K : Type*) [Field K] (hTwo : (2 : K) ≠ 0)
    {r : ℕ} (alg : BilinearAlgorithm K 3 2 16 r) : 24 * 16 + 7 ≤ 5 * r := by
```
```lean
theorem lower_bound_yang_plus_one_sixteen (K : Type*) [Field K] (hTwo : (2 : K) ≠ 0) :
    24 * 16 + 7 ≤ 5 * YangBounds.tensorRank K 3 2 16 := by
```

- `erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean`, Zeilen 3505–3506:

```lean
theorem c16_B_ne_three (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) ≠ 0) (hg : g M = 0)
    (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) : bE M ≠ 3 := by
```

- `erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoWzeroR1.lean`, Zeilen 1105–1110 und 1123–1138:

```lean
theorem c16_B_ne_three_any (hsa : Scaled alg) (hfa : FiberProp alg) (hm : Moves alg M)
    (hs : Scaled M) (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) :
    bE M ≠ 3 := by
  by_cases hTwo : (2 : F) = 0
  · exact fun hB => c16_B3_char_two_false_of_alg hsa hfa hm hs hTwo hg hd hn hsv hB
  · exact c16_B_ne_three hm hs hTwo hg hd hn hsv
```

**hergeleitet (Prosa)** — Abweichung und Bewertung:

- **Welche Abweichung liegt vor:** `lower_bound_yang_plus_one_sixteen_any` ruft `lower_bound_yang_plus_one_sixteen` (und `yang_plus_one_sixteen_algorithm_length`) **nicht** auf. Stattdessen wiederholt `yang_plus_one_sixteen_algorithm_length_any` (`SlopeSixteenCharTwoWzeroR1.lean`, Z. 1123–1132) denselben äußeren Rahmenbau (`sixteen_short_profile`, `c16_restriction`, `c16_B_ne_two`, `c16_B_ne_four_of_alg`) und verlagert die Fallunterscheidung `by_cases hTwo : (2 : F) = 0` auf die Ebene des bewegten Rahmens in `c16_B_ne_three_any` (Z. 1108). Erst dort wird im Zweig `(2 : F) ≠ 0` direkt der bisherige Ausschluss `c16_B_ne_three` (`SlopeSixteen.lean`, Z. 3505) aufgerufen. `bericht-16.md` (Z. 1221) dokumentiert genau diese Struktur.
- **Ob sie stört:** Nein. Es kommt keinerlei zusätzliche Annahme hinzu; `c16_B_ne_three` erhält exakt die Parameter `(hm, hs, hTwo, hg, hd, hn, hsv)` ohne `FiberProp`, genau wie in `yang_plus_one_sixteen_algorithm_length` (`SlopeSixteen.lean`, Z. 3750). Die Fallunterscheidung direkt über `F = RatFunc (RatFunc K)` erspart zudem den Charakteristik-Transport `two_ne_zero_ratFunc₂` (`SlopeSixteen.lean`, Z. 3733). Die Aussage für `(2 : K) ≠ 0` ist inhaltlich identisch.

---

## Kontrollpunkt 4: Fall 2 = 0, Zweig B = 3

**Urteil: stimmt überein.**

**übernommen (Quelle)** — Wörtliche Satzköpfe der fünf zu prüfenden Sätze (alle im Namensraum `YangBounds.Slope.Brent` mit impliziten Abschnitts-Variablen `{k : Type v} [Field k] {m r : ℕ}`, `{alg : BilinearAlgorithm k 3 2 m r}`, `{M : BilinearAlgorithm (RatFunc k) 3 2 m r}` und Abkürzungen `F := RatFunc k`, `V := Fin r → F`, `H := S8.f0N`):

1. `erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoYline.lean`, Zeilen 613–615:
```lean
theorem c16_B3_char_two_w_zero (hm : Moves alg M) (hs : Scaled M) (hF : FiberProp M)
    (hTwo : (2 : F) = 0) (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3)
    (hB : bE M = 3) : finrank F (Isp M) = 0 := by
```

2. `erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoWzero.lean`, Zeilen 474–476:
```lean
theorem c16_B3_char_two_R0_false (hm : Moves alg M) (hs : Scaled M) (hF : FiberProp M)
    (hTwo : (2 : F) = 0) (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3)
    (hB : bE M = 3) {l : Fin 2 → F} (hgood : GoodDirection M l) (hR : rE M l = 0) : False :=
```
   (dazu der reine `w = 0`-Kernsatz `c16_w0_R0_false`, ebenda Zeilen 446–449:
```lean
theorem c16_w0_R0_false (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3)
    (hw : finrank F (Isp M) = 0) {l : Fin 2 → F} (hgood : GoodDirection M l)
    (hR : rE M l = 0) : False := by
```
   )

3. `erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoWzeroR1.lean`, Zeilen 1063–1066:
```lean
theorem c16_w0_R1_false (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3)
    (hw : finrank F (Isp M) = 0) (hu : uDim M = 2) (hq : qDim M = 1)
    (hEE : finrank F (EE M) = 1) : False := by
```
   (dazu die Hilfsschnittstelle `c16_w0_no_small_DE`, ebenda Zeilen 935–937:
```lean
theorem c16_w0_no_small_DE (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hn : finrank F (H M) = 7) (hW : finrank F (V0 M) = 3) (hw : finrank F (Isp M) = 0)
    (E : Submodule F (H M)) (hED : ∀ e ∈ DH M, ∀ i, e i ∈ E) : 5 ≤ finrank F E := by
```
   )

4. `erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoYline.lean`, Zeilen 376–379:
```lean
theorem c16_Yline_false (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3)
    {l : Fin 2 → F} (hgood : GoodDirection M l) (hR : rE M l = 0) (hu1 : uDim M = 1)
    (hq1 : qDim M = 1) {h₀ : V} (hI : h₀ ∈ Isp M) (h0 : h₀ ≠ 0) : False := by
```

5. `erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoWzeroR1.lean`, Zeilen 1085–1087:
```lean
theorem c16_B3_char_two_false (hm : Moves alg M) (hs : Scaled M) (hF : FiberProp M)
    (hTwo : (2 : F) = 0) (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3)
    (hB : bE M = 3) : False := by
```

**hergeleitet (Prosa)** — Abgleich jedes Satzkopfs gegen `chatgpt-c16-char2-abschluss.md` (§0–§3) und `chatgpt-c16-w0-r1.md` (§§0–4):

- **`c16_Yline_false` — stärker als die Prosa (`chatgpt-c16-char2-abschluss.md` §2):**
  - *Weggefallene Prosa-Voraussetzungen (stärker):* Keine Festlegung auf `m = 16, r = 78`, kein `v = 4, e = 0, h* = 0`, kein `FiberProp`, kein `ν = 1`, `σ = 1`, `ε = 2`, `q_Y = 1` (stattdessen wird `q_Y ≤ ℓ = 1` aus `u = q = 1` abgeleitet), kein `finrank F (Isp M) = 1` (ein einzelnes `0 ≠ h₀ ∈ Isp M` genügt) und keine zwei generischen guten Richtungen (`generic_good_directions` aus §2.3 Z. 280; Koordinatenrichtungen genügen bis (A27), nur eine gute Richtung geht in (A29)–(A30) ein).
  - *Zusätzliche Voraussetzungen:* keine.
- **`c16_B3_char_two_w_zero` — gleich stark bzw. stärker als die Prosa (`chatgpt-c16-char2-abschluss.md` §2 + §3 Z. 452–453, 466):**
  - *Weggefallene Prosa-Voraussetzungen (stärker):* Keine Festlegung auf `m = 16, r = 78, v = 4, e = 0, h* = 0`; eine gute Richtung wird intern über `c16_B3_branch_any` und `c16_B3_w1_Yline` erzeugt.
  - *Zusätzliche Voraussetzungen:* `hF : FiberProp M` steht explizit im Satzkopf (während `chatgpt-c16-char2-abschluss.md` §0 `FiberProp` nicht in (A1) aufführt, es aber in §3 Z. 464, 466 über `c16_B3_w1_Yline` / `c16_B3_w1_Yline_of_alg` einbindet und `chatgpt-c16-w0-r1.md` §4 Z. 280 ausdrücklich „`c16_B3_char_two_w_zero` (unter FiberProp)“ nennt). Für jedes kurze Verfahren wird `FiberProp` über `sixteen_short_profile` + `moving_fiberProp` hergestellt (`c16_B3_char_two_w_zero_of_alg`, Z. 622).
- **`c16_B3_char_two_R0_false` — stärker bezüglich `w` als `chatgpt-c16-char2-abschluss.md` §1.2, mit `FiberProp` wegen des integrierten `w = 1`-Ausschlusses:**
  - *Entsprechung:* Der reine Prosa-Schritt §1.1–§1.2 (`w = 0, R = 0`, beide `ν`) entspricht direkt `c16_w0_R0_false` (`SlopeSixteenCharTwoWzero.lean`, Z. 446), das ohne `FiberProp`, ohne `ν`-Fallteilung und ohne `L = 18` oder `η = 0` auskommt. `c16_B3_char_two_R0_false` (Z. 474) ersetzt die Voraussetzung `hw : finrank F (Isp M) = 0` durch den internen Aufruf von `c16_B3_char_two_w_zero`, weshalb `hF : FiberProp M` hinzutritt.
  - *Weggefallene Prosa-Voraussetzungen:* Kein `m = 16, r = 78, v = 4, e = 0, h* = 0`, kein `w = 0`, kein `ν`, `L = 18`, `η = 0`.
  - *Zusätzliche Voraussetzungen:* `hF : FiberProp M` (wie oben, nur durch den Wegfall von `hw` bedingt; `c16_w0_R0_false` benötigt es nicht).
- **`c16_w0_R1_false` — wörtlich gleich stark wie der Fahrplan in `chatgpt-c16-w0-r1.md` §0 (Z. 30) & §4 (Z. 269, 280), und stärker als die Zweigprosa:**
  - *Entsprechung:* Exakt dieselben Eingänge wie `c16_w0_R1_DE_eq_DH'` (`Moves`, `Scaled`, `(2 : F) = 0`, `g = 0, d = 1, n = 7, s = 3, B = 3`, `w = 0`, `u = 2`, `q = 1`, `dim EE = 1`). Der Beweis folgt `chatgpt-c16-w0-r1.md` §§1, 2, 4 (bevorzugte Variante `c16_w0_no_small_DE`) statt des Normalform-Wegs aus `chatgpt-c16-char2-abschluss.md` §1.3–§1.4.
  - *Weggefallene Prosa-Voraussetzungen (stärker):* Kein `FiberProp`, kein `m = 16, r = 78, v = 4, e = 0, h* = 0`, keine gute Richtung `l`, kein `R = 1`, `ν = 0`, `a_U = a_b = 1`, `σ = ε = 2`, `L = 18`, `η = 0`.
  - *Hinweis zur Hilfsschnittstelle `c16_w0_no_small_DE` (Z. 935–937):* Gegenüber dem Kurz-Satzkopf in `chatgpt-c16-w0-r1.md` §4 Z. 278 steht `hs : Scaled M` explizit im Kopf (in §0 Z. 22, 30 der Prosa vorausgesetzt, dort für `a₀ = 1` benutzt), und `E` hat typmäßig sauberer den Typ `Submodule F (H M)` statt `E : Submodule F V` mit `hE : E ≤ H M`. Das stört nicht.
- **`c16_B3_char_two_false` — gleich stark bzw. stärker als der Gesamtabschluss (`chatgpt-c16-char2-abschluss.md` §3, `chatgpt-c16-w0-r1.md` §4 Z. 280):**
  - *Weggefallene Prosa-Voraussetzungen (stärker):* Kein `m = 16, r = 78, v = 4, e = 0, h* = 0`, keine gute Richtung `l`, keine Vorgaben für `w, R, ν, u, q, EE`.
  - *Zusätzliche Voraussetzungen:* `hF : FiberProp M` (wie in `chatgpt-c16-w0-r1.md` §4 Z. 280 und §3 der Abschlussprosa; die Verfahrensfassung `c16_B3_char_two_false_of_alg`, Z. 1098–1101, stellt `FiberProp M` aus `Scaled alg` und `FiberProp alg` her).

---

## Kontrollpunkt 5: Bericht (`bericht-16.md`, letzter Abschnitt)

**Urteil: stimmt überein** (für alle ohne Lean-Lauf und innerhalb der Leseliste nachprüfbaren Angaben; Build-Ausgabe, `#check`-Ausgabe und `cmp` gegen nicht gelesene Dateien bleiben **offen**).

**hergeleitet (Prosa)** — Abgleich der Angaben in `erkundung/steigung-150-31/lean/paket-16/bericht-16.md`, Zeilen 1176–1294:

1. **Satzzeilen (`SlopeSixteenCharTwoWzeroR1.lean`):**
   - Alle 21 in der Tabelle (Z. 1193–1213) genannten Sätze sowie alle 5 in Ziel 2 und Ziel 3 (Z. 1217, 1221) genannten Sätze liegen exakt auf den angegebenen Zeilen:
     - `sum_R_bF` (84), `ev_eq_bF` (94), `comp_eq_pair` (104), `bF_cancel` (121), `syz_pair_zero` (149), `exists_det_ne` (163), `syz_two_false` (177), `exists_coordW` (205), `third_mem_of_det` (244), `singular_pencil_false` (277), `ker_pairR_le_one` (463), `finrank_syzW_two` (483), `bad_lines` (517), `good_plane` (663), `frob_inv` (768), `diag_of_new` (791), `new_mem_E` (810), `evb_kernel` (825), `hComp_sum_sq` (899), `c16_w0_no_small_DE` (935), `c16_w0_R1_false` (1063), `c16_B3_char_two_false` (1085), `c16_B3_char_two_false_of_alg` (1098), `c16_B_ne_three_any` (1105), `YangBounds.yang_plus_one_sixteen_algorithm_length_any` (1123), `YangBounds.lower_bound_yang_plus_one_sixteen_any` (1135).
   - Die 26 `#print axioms`-Einträge (Z. 1248) beginnen ab Zeile 1141 (`open YangBounds.Slope.Brent in` auf Z. 1141, erstes `#print axioms pairV_mem` auf Z. 1142, letztes `#print axioms YangBounds.lower_bound_yang_plus_one_sixteen_any` auf Z. 1190) und stimmen in Anzahl und Reihenfolge exakt mit dem Bericht überein.
   - `ChallengeYangPlusOneSixteenAny.lean` enthält genau ein `sorry` auf Zeile 52 (wie in Z. 1250 angegeben). `grep -nE "sorry|admit|native_decide|^axiom|opaque"` auf `SlopeSixteenCharTwoWzeroR1.lean` und `SolutionYangPlusOneSixteenAny.lean` liefert Exitcode 1 (keine Treffer, wie in Z. 1249 angegeben).

2. **Abweichungen von der Prosa (Z. 1184–1191, Punkte 1–6) und Ziel 3 (Z. 1221):**
   - Alle 6 genannten Abweichungen stimmen mit `SlopeSixteenCharTwoWzeroR1.lean` überein:
     1. `pairV` (Z. 50), `bF` (Z. 73) mit beliebigem `b₀`, `sum_R_bF` (Z. 84), `ev_eq_bF` (Z. 94), `bF_cancel` (Z. 121).
     2. (4) über `syz_pair_zero` (Z. 149) und `ker_pairR_le_one` (Z. 463), Basisergänzung per `exists_det_ne` (Z. 163, mit `crossProduct_ne_zero_iff_linearIndependent`).
     3. (5) als `syz_two_false` (Z. 177) über `syz_bound`, `degree_one_growth`, `degree_two_growth`.
     4. §1.2 (`singular_pencil_false`, Z. 277) mit `exists_coordW` (Z. 205), `zMat` (Z. 219), `third_mem_of_det` (Z. 244); Aufruf in `bad_lines` (Z. 610–650) mit `(x, x + 1 • y)` und zwei Werten `T₁, T₂ ∉ {0, -1}`.
     5. §1.3 (`bad_lines`, Z. 517; `good_plane`, Z. 663) mit `Submodule.exists_forall_notMem_of_forall_ne_top` (Z. 680, 708) und direktem Schluss `finrank F ↥(Wp ⊓ Wq) ≤ 1` (Z. 670). *(Kleine Zusatzbeobachtung, nicht störend: `good_plane` vermeidet in `fam` (Z. 704–707) nur `Tp` und `lp ⊔ P` für `P ∈ L`, nicht `lp` separat; das ist zulässig, da `bad_lines` stets eine nichtleere Menge `L` liefert und die Unabhängigkeit `hpq` (Z. 740–745) direkt aus `hG` folgt.)*
     6. §2 mit `syzCube` (Z. 859), `sumD` (Z. 876), nur `3 ≤ finrank F K` (Z. 947), `evb_kernel` (Z. 825), `hComp_sum_sq` (Z. 899, ohne `syz_pair_triple_mem_DH`), `frob_inv` (Z. 768), `back_of_new` (Z. 781), `diag_of_new` (Z. 791), `new_mem_E` (Z. 810).
   - Ziel 3 (Z. 1221): Die Angabe, dass `lower_bound_yang_plus_one_sixteen` nicht aufgerufen, sein Beweisgang aber übernommen wird, trifft exakt zu.

3. **`diff`, `cmp`, Probe und Prüfsummen (Z. 1223, 1252–1280):**
   - `diff` zwischen `ChallengeYangPlusOneSixteen.lean` und `ChallengeYangPlusOneSixteenAny.lean`: Unterschiede liegen tatsächlich exakt auf den Zeilen 10, 50, 56 und 57 (Kopfzeile, Satzname, Wegfall von `hTwo`, `#check`/`#print axioms`), wie in Z. 1223 angegeben.
   - `cmp` des 33-zeiligen Blocks `-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS` zwischen `ChallengeYangPlusOneSixteenAny.lean` und `lean/MatMulRank/Definitions.lean`: Exitcode 0; SHA-256 ohne abschließenden Zeilenumbruch ist exakt `7403d8085c34213b33f9d9bd588a82d5aa64f251f2281188fb47f7e4035967de` (wie in Z. 1262 angegeben).
   - Alle 9 in Z. 1271–1279 aufgeführten SHA-256-Prüfsummen (`SlopeSixteenCharTwoWzeroR1.lean`, `ChallengeYangPlusOneSixteenAny.lean`, `SolutionYangPlusOneSixteenAny.lean`, `SlopeSixteenCharTwoWzeroR1Probe.lean`, `SlopeSixteenCharTwoWzero.lean`, `SlopeSixteenCharTwoYline.lean`, `SlopeSixteenCharTwoClose.lean`, `SlopeSixteenCharTwo.lean`, `SlopeSixteen.lean`) stimmen zeichengleich mit den Dateien im Repository überein.
   - Alle in Z. 1266 beschriebenen Inhalte von `SlopeSixteenCharTwoWzeroR1Probe.lean` (Imports, `decide`-Beispiele für `ZMod 2` und `ZMod 3`, `example`-Instanziierungen der beiden Hauptsätze sowie alle `#check`-Zeilen) stimmen mit den Zeilen 1–28 der Datei überein.

**offen** — Folgende Punkte aus dem letzten Abschnitt von `bericht-16.md` wurden hier nicht eigenständig ausgeführt:
- die Lean-Bau- und Probe-Läufe sowie die Laufzeit-`cmp`-Prüfung der `#check`-Ausgaben und der `#print axioms`-Ausgaben (Z. 1229–1260, 1266), da in der VM kein Lean installiert ist;
- der `cmp`-Abgleich des Definitionsblocks gegen `lean/MatMulRank/Challenge.lean` und `paket-17/ChallengeSlope40283.lean` (Z. 1262), da diese Dateien nicht auf der Leseliste des Auftrags standen.
