# Übersicht: Beweis von 24·m + 7 ≤ 5·R_K(⟨3,2,m⟩) für m ≥ 12

Diese Datei enthält den Beweis des Bündelsatzes `MatMulRank.yang_plus_one_from_twelve` in einem Stück: die Fallunterscheidung nach m mod 5, je Restklasse den benutzten Lean-Satz mit Datei, die Umrechnungen für B-036 und B-037 und den Nachweis, dass jedes m ≥ 12 erfasst ist. Je Restklasse steht, wo Charakteristik 2 eigens behandelt wird, mit Verweis auf die Prosa unter `erkundung/`. Sie ersetzt keine Beweisprosa der einzelnen Restklassen und setzt keinen Status. Maßgeblich ist der Lean-Text. Wo Prosa von einer Lean-Aussage abweicht, steht das in Abschnitt 6.

Die Lean-Namen und Dateien beziehen sich auf die Zieldateien unter `lean/` nach der Portierungstabelle in `PROTOKOLL.md`, Abschnitt 3, Stufe 14. Gelesen wurden die Quelldateien unter `erkundung/steigung-150-31/lean/` auf `stufe14` bei `ad49144`. Ihre SHA-256-Summen stimmen mit der Tabelle im Start-Eintrag der Stufe im Logbuch überein (Stand `a8c9f1e`), siehe Abschnitt 7. Die Dateien, die schon im Hauptbaum liegen, wurden unter `lean/` bei `ad49144` gelesen. Die Zuordnung der Schritte zu Deklarationen ist aus dem Lean-Text gelesen und nicht von Lean erzeugt. Die von Lean erzeugte Liste der Abhängigkeiten gehört zum Schlusslauf (`lean/prosa/s14_abhaengigkeiten.md`).

Abkürzungen für Dateien: `YB/` steht für `lean/YangBounds/`, `MR/` für `lean/MatMulRank/`. „Neu“ heißt: eine der 13 Dateien, die Stufe 14 portiert. „Hauptbaum“ heißt: liegt schon vor Stufe 14 unter `lean/`.

---

## 0. Der Satz

```lean
theorem yang_plus_one_from_twelve (K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m
```

im Namensraum `MatMulRank`, Datei `MR/YangPlusOneBundle.lean` (neu). Dabei ist `tensorRank` die Definition aus `MR/Definitions.lean`.

**Wortlaut.** Für jeden Körper K und jedes m ≥ 12 gilt 24·m + 7 ≤ 5·R_K(⟨3,2,m⟩). Die Aussage hat keine Voraussetzung an die Charakteristik, weder als Hypothese noch als Instanz. Gleichwertig: R_K(⟨3,2,m⟩) ≥ ⌈(24m + 7)/5⌉ = ⌈(24m + 2)/5⌉ + 1, also eins über der Schranke 5·R ≥ 24m + 2 aus Yangs Satz (`YangN3.yang_theorem_one_proof`). Diese Umformung ist nur Lesehilfe; Lean führt den Satz in der Form oben.

Der Satz ist eine Zwischenaussage für den Endsatz `MatMulRank.rank_three_two_yang_plus_one` (Aussage in `MR/ChallengeBundle.lean`, Lösung in `MR/SolutionBundle.lean`). Er erhält nach Abschnitt 3 keinen eigenen Status.

---

## 1. Rangbrücke

Die Restklassen 0, 1 und 4 benutzen Sätze über `YangBounds.tensorRank` (Definition aus `YB/Basic.lean`). Der Bündelsatz schreibt das Ziel dort zuerst mit

- `MatMulRank.tensorRank_eq_yangBounds` (`MR/Solution.lean`, Hauptbaum): Für jeden Körper K und alle n, l, m ist `tensorRank K n l m = YangBounds.tensorRank K n l m`

um (`rw [tensorRank_eq_yangBounds]`). Die Restklassen 2 und 3 benutzen B-036 und B-037 in der Form der Lösungsdateien des Hauptbaums. Diese sind schon über `MatMulRank.tensorRank` formuliert; dort entfällt die Umschreibung.

---

## 2. Fallunterscheidung nach m mod 5

Lean: `obtain h | h | h | h | h : m % 5 = 0 ∨ m % 5 = 1 ∨ m % 5 = 2 ∨ m % 5 = 3 ∨ m % 5 = 4 := by omega`.

| m mod 5 | erfasste m (mit m ≥ 12) | Lean-Satz | Datei |
|---|---|---|---|
| 0 | 15 | `YangBounds.lower_bound_yang_plus_one_fifteen` | `YB/SlopeFifteen.lean` (neu) |
| 0 | 20, 25, 30, … | `YangBounds.lower_bound_yang_plus_one_seventeen_all` | `YB/SlopeTwentyOne.lean` (Hauptbaum) |
| 1 | 16 | `YangBounds.lower_bound_yang_plus_one_sixteen_any` | `YB/SlopeSixteenCharTwoWzeroR1.lean` (neu) |
| 1 | 21, 26, 31, … | `YangBounds.lower_bound_yang_plus_one_seventeen_all` | `YB/SlopeTwentyOne.lean` (Hauptbaum) |
| 2 | 12, 17, 22, … | `MatMulRank.lower_bound_family` (B-036) | `MR/SolutionFamily.lean` (Hauptbaum) |
| 3 | 13, 18, 23, … | `MatMulRank.lower_bound_family3` (B-037) | `MR/SolutionFamily3.lean` (Hauptbaum) |
| 4 | 14, 19, 24, … | `YangBounds.lower_bound_yang_plus_one_four_mod_five` | `YB/YangPlusOneAnyChar.lean` (neu) |

Die Aussagen der benutzten Sätze, wörtlich aus Lean:

```lean
-- YB/SlopeFifteen.lean
theorem lower_bound_yang_plus_one_fifteen (K : Type u) [Field K] :
    24 * 15 + 7 ≤ 5 * YangBounds.tensorRank K 3 2 15

-- YB/SlopeTwentyOne.lean
theorem lower_bound_yang_plus_one_seventeen_all (K : Type u) [Field K] (m : ℕ)
    (hm : 17 ≤ m) (hmod : m % 5 = 0 ∨ m % 5 = 1) :
    24 * m + 7 ≤ 5 * YangBounds.tensorRank K 3 2 m

-- YB/SlopeSixteenCharTwoWzeroR1.lean
theorem lower_bound_yang_plus_one_sixteen_any (K : Type*) [Field K] :
    24 * 16 + 7 ≤ 5 * YangBounds.tensorRank K 3 2 16

-- MR/SolutionFamily.lean (B-036)
theorem lower_bound_family (K : Type u) [Field K] (k : ℕ) (hk : 1 ≤ k) :
    24 * k + 11 ≤ tensorRank K 3 2 (5 * k + 2)

-- MR/SolutionFamily3.lean (B-037)
theorem lower_bound_family3 (K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) :
    24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3)

-- YB/YangPlusOneAnyChar.lean
theorem lower_bound_yang_plus_one_four_mod_five (K : Type u) [Field K]
    (m : ℕ) (hm : 14 ≤ m) (hmod : m % 5 = 4) :
    24 * m + 7 ≤ 5 * YangBounds.tensorRank K 3 2 m
```

Keiner dieser sechs Sätze hat eine Voraussetzung an die Charakteristik von K.

### 2.0 Restklasse 0

Ist m = 15, so liefert `lower_bound_yang_plus_one_fifteen K` die Aussage (nach `subst`). Sonst ist m ≡ 0 (mod 5), m ≥ 12 und m ≠ 15, also m ≥ 20 ≥ 17 (`by omega`), und `lower_bound_yang_plus_one_seventeen_all K m _ (Or.inl h)` liefert sie.

### 2.1 Restklasse 1

Ist m = 16, so liefert `lower_bound_yang_plus_one_sixteen_any K` die Aussage. Sonst ist m ≡ 1 (mod 5), m ≥ 12 und m ≠ 16, also m ≥ 21 ≥ 17, und `lower_bound_yang_plus_one_seventeen_all K m _ (Or.inr h)` liefert sie.

### 2.2 Restklasse 2: Umrechnung für B-036

Schreibe m = 5k + 2 mit k = m / 5 (`obtain ⟨k, rfl⟩ : ∃ k, m = 5 * k + 2 := ⟨m / 5, by omega⟩`). Aus m ≥ 12 folgt 5k ≥ 10, also k ≥ 2, insbesondere k ≥ 1, wie B-036 verlangt. B-036 gibt

  24k + 11 ≤ R, also 5R ≥ 120k + 55.

Andererseits ist 24m + 7 = 24(5k + 2) + 7 = 120k + 55 = 5(24k + 11). Also 24m + 7 ≤ 5R, mit Gleichheit der Schranken: In dieser Restklasse ist die Aussage genau B-036 mal 5. Lean schließt mit `omega` aus `hB := lower_bound_family K k (by omega)`.

### 2.3 Restklasse 3: Umrechnung für B-037

Schreibe m = 5k + 3 mit k = m / 5. Aus m ≥ 12 folgt 5k ≥ 9, also k ≥ 2 (k ist ganz), wie B-037 verlangt. B-037 gibt

  24k + 16 ≤ R, also 5R ≥ 120k + 80.

Andererseits ist 24m + 7 = 24(5k + 3) + 7 = 120k + 79 = 5(24k + 16) − 1. Also 24m + 7 ≤ 5R − 1 < 5R. Für ganzzahliges R sind 5R ≥ 120k + 79 und 5R ≥ 120k + 80 gleichwertig, denn 5R ist durch 5 teilbar und 120k + 79 nicht. In dieser Restklasse ist die Aussage also gleichwertig zu B-037. Lean schließt mit `omega` aus `hB := lower_bound_family3 K k (by omega)`.

### 2.4 Restklasse 4

Aus m ≡ 4 (mod 5) und m ≥ 12 folgt m ≥ 14 (`by omega`), und `lower_bound_yang_plus_one_four_mod_five K m _ h` liefert die Aussage.

---

## 3. Jedes m ≥ 12 ist erfasst

Sei m ≥ 12 und ρ = m mod 5 ∈ {0, 1, 2, 3, 4}.

- ρ = 0: Die Werte m ≥ 12 mit ρ = 0 sind 15, 20, 25, …. Der Wert 15 geht an `lower_bound_yang_plus_one_fifteen`, jeder andere ist ≥ 20 ≥ 17 und erfüllt `hmod` mit dem linken Zweig.
- ρ = 1: Die Werte sind 16, 21, 26, …. Der Wert 16 geht an `lower_bound_yang_plus_one_sixteen_any`, jeder andere ist ≥ 21 ≥ 17 und erfüllt `hmod` mit dem rechten Zweig.
- ρ = 2: Die Werte sind 12, 17, 22, …, also m = 5k + 2 mit k ≥ 2 ≥ 1.
- ρ = 3: Die Werte sind 13, 18, 23, …, also m = 5k + 3 mit k ≥ 2.
- ρ = 4: Die Werte sind 14, 19, 24, …, also m ≥ 14.

Die fünf Fälle sind erschöpfend, und in jedem Fall sind die Voraussetzungen des benutzten Satzes (Untergrenze an m oder k, Restklassenbedingung) erfüllt. Keine Restklasse braucht ein m unter 12. Die Werte m = 9, 10, 11 kommen nicht vor; sie gehören nach Abschnitt 3 nicht zum Ziel der Stufe.

Nicht benutzt wird `YangBounds.lower_bound_yang_plus_one_small_any` (`YB/YangPlusOneAnyChar.lean`, m = 12 oder m = 13). Die Werte 12 und 13 deckt der Bündelsatz mit B-036 (k = 2) und B-037 (k = 2) ab. Der Satz kommt nach Abschnitt 3 als Zwischenaussage mit.

---

## 4. Gemeinsamer Aufbau der Restklassen 0, 1 und 4

Die Sätze für die Restklassen 0, 1 und 4 haben denselben äußeren Aufbau. Er wird hier nur genannt; die Beweise der einzelnen Restklassen sind nicht Gegenstand dieser Datei.

1. **Längenaussage.** Jeder der Sätze folgt aus einer Aussage über die Länge r jedes Verfahrens (`yang_plus_one_fifteen_algorithm_length` in `YB/SlopeFifteen.lean`, `yang_plus_one_sixteen_algorithm_length_any` in `YB/SlopeSixteenCharTwoWzeroR1.lean`, `yang_plus_one_seventeen_all_algorithm_length` in `YB/SlopeTwentyOne.lean`, `yang_plus_one_algorithm_length_any` in `YB/YangPlusOneAnyChar.lean`), angewandt auf ein Verfahren minimaler Länge (`tensorRank_attained`).
2. **Körperwechsel.** Ein Verfahren der Länge r mit 5r ≤ 24m + 6 wird nach K(w) = `RatFunc K` gehoben, Summanden mit α = 0 werden gestrichen (`YangN3Teil2.removeZeroAlpha`), dann skaliert (`Fam.frame_gen`) und in den bewegten Rahmen über K(w)(z) gebracht (`exists_moving_frame`). Die Charakteristik bleibt dabei gleich.
3. **Profil.** Die Dimensionsidentitäten DIM1, DIM2 (`slope_dimension_identities`, `YB/SlopeDimensions.lean`), die Nichtnegativität der Defekte (`koszul_defects_nonneg`), K39b (`large_s_defect`, `YB/SlopeGrowthTwo.lean`) und d = 0 ⇒ s = 0 (`zero_d_s_eq_zero`, `YB/SlopeHasse.lean`), für m ≥ 15 außerdem s ≤ 3g + 6d (`s_bound_three`, `YB/SlopeRestProfiles.lean`), lassen nur endlich viele Profile zu oder keines.
4. **Ausschluss der übrigen Profile** je Restklasse, siehe Abschnitt 5.

Für m = 4 mod 5 (m ≥ 14) bleibt nach Schritt 3 kein Profil übrig (`no_short_profile_any`). Für m ≥ 17 mit m ≡ 0, 1 (mod 5) und m ≠ 21 ebenso (`no_short_profile_seventeen`, `YB/SlopeRestProfiles.lean`). Für m = 15, 16 und 21 bleiben Profile, die eigens ausgeschlossen werden.

---

## 5. Charakteristik 2 je Restklasse

Die Tabelle nennt die Stellen, an denen ein benutzter Beweis nach der Charakteristik verzweigt oder eine Aussage nur unter einer Annahme an die Charakteristik führt. Gefunden wurden sie durch Lesen des Lean-Texts (Suche nach `(2 : F) = 0`, `(2 : F) ≠ 0`, `(3 : F) = 0`, `CharP` in den benutzten Dateien), nicht durch eine von Lean erzeugte Abhängigkeitsliste. Die Verzweigung geschieht stets im Körper des bewegten Rahmens F = K(w)(z) oder K(w); er hat dieselbe Charakteristik wie K. Die Prosa unter `erkundung/` ist nur genannt; sie gilt in Stufe 14 nicht als gegeben.

### 5.0 Allen Restklassen 0, 1, 4 gemeinsam

- `degree_two_independent` (`YB/SlopeGrowthTwo.lean`, Hauptbaum; T-60, K35b): Die sechs quadratischen Vielfachen eines Vektors 0 ≠ h ∈ H sind unabhängig. Der Beweis verzweigt nach `(2 : F) = 0`: bei 2 = 0 tötet ein Frobenius-Argument (`square_columns_independent`) die Diagonalkoeffizienten, bei 2 ≠ 0 folgt es aus dem Gradienten. Der Satz selbst gilt über jedem Körper. Er geht über `degree_two_growth` in `large_s_defect` (K39b) ein, das alle drei Restklassen benutzen. Nach `lean/prosa/s13_abhaengigkeiten.md` erreicht der Endsatz von Stufe 13 aus `SlopeGrowthTwo.lean` keine Konstante; diese Stelle war also nicht Teil des Wegs von Stufe 13.
- `zero_d_s_eq_zero` (`YB/SlopeHasse.lean`, Hauptbaum) trägt im Docstring „in every characteristic“ und hat keine Annahme an 2.

### 5.1 Restklasse 4 (m ≥ 14)

Außer 5.0 keine eigene Behandlung. Der Modul-Docstring von `YB/YangPlusOneAnyChar.lean` sagt: „`zero_d_s_eq_zero` (no assumption on `2`) gives `s = 0`. Neither the quadratic kernel inequality nor K52 is used.“ Damit entfallen die Sätze mit Voraussetzung 2 ≠ 0 aus `YB/SlopeQuadraticBound.lean` und `YB/SlopeFiberK52.lean`. Die Datei nennt keine Prosaquelle.

### 5.2 Restklasse 0, Wert 15

- Profil: `fifteen_profile` (`YB/SlopeFifteen.lean`) lässt nur (v, g, d, e, h*, s) = (3, 0, 1, 0, 0, 4) zu, also n = 7, s = 4. `exclude_n7_s4` schließt es aus.
- `exclude_n7_s4` benutzt `inner_space_bound` (über `degree_two_growth`, also 5.0) und `line_quad_inter_le_one`. Dieses stützt sich über `cross_relation` und `cubic_form_zero` auf `degree_three_independent` (zehn kubische Vielfache von 0 ≠ h ∈ V₀ unabhängig). Dessen Beweis verzweigt nach `(3 : F) = 0`: in Charakteristik 3 entfernt ein Frobenius-Argument (`pow_columns_independent` mit p = 3) die reinen Kuben; sonst folgt es aus dem Faktor 3. Eine eigene Verzweigung für Charakteristik 2 hat dieser Satz nicht; Charakteristik 2 geht hier nur über 5.0 ein.
- `YB/SlopeFifteen.lean` enthält außerdem `degree_four_independent`, der nach `(2 : F) = 0` verzweigt (Frobenius mit p = 2). Nach Textsuche in den 13 Dateien und im Hauptbaum benutzt ihn keine andere Deklaration; er steht nur in `#print axioms`. Er liegt also nicht auf dem Weg des Bündelsatzes (siehe Abschnitt 6, Punkt 7).
- Prosa: `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md`, §1.2 (kubische und quartische Unabhängigkeit), §1.3 (Ausschluss A15 und A16).

### 5.3 Restklasse 1, Wert 16

Der Wert 16 ist die einzige Stelle, an der der Beweis in einen eigenen Zweig für Charakteristik 2 mit mehreren Dateien läuft.

- Profil: `sixteen_short_profile` (in `YB/SlopeFifteen.lean`) lässt in jeder Charakteristik nur das Profil C16 = (v, g, d, e, h*, n, s) = (4, 0, 1, 0, 0, 7, 3) mit r = 78 übrig. A16 fällt durch `exclude_n7_s4` (wie in 5.2), B16 durch `exclude_n8_s5` (über `quad_quad_inter_le_three`, `cross_relation'` und `cubic_form_zero`, also ebenfalls über `degree_three_independent` mit der Verzweigung nach `(3 : F) = 0`), D16 durch `exclude_D16_moving` (über `six_n_le_of_null_defects`). Prosa: `chatgpt-restprofile-15-16.md`, §1.3, §1.4, §2.2.
- In C16 gilt 2 ≤ B ≤ 4 mit B = dim ψ(H) (`c16_restriction`, `YB/SlopeSixteen.lean`, jede Charakteristik).
- B = 2: `c16_B_ne_two` (`YB/SlopeSixteen.lean`), ohne Annahme an 2.
- B = 4: `c16_B_ne_four_of_alg` (`YB/SlopeSixteen.lean`), ohne Annahme an 2. Prosa: `erkundung/char2-allgemein/chatgpt-c16.md`, §2 („B=4: vollständiger Ausschluss in jeder Charakteristik“).
- B = 3: `c16_B_ne_three_any` (`YB/SlopeSixteenCharTwoWzeroR1.lean`) verzweigt nach `(2 : F) = 0`:
  - 2 ≠ 0: `c16_B_ne_three` (`YB/SlopeSixteen.lean`), Voraussetzung `(hTwo : (2 : F) ≠ 0)`. Prosa: `erkundung/char2-allgemein/chatgpt-c16.md`, §3.
  - 2 = 0: `c16_B3_char_two_false_of_alg` (`YB/SlopeSixteenCharTwoWzeroR1.lean`), Voraussetzung `(hTwo : (2 : F) = 0)`. Sein Beweis zerlegt nach w = dim I und R = r_E(λ):
    - w ≤ 1 und die Zweigliste: `c16_B3_branch_any` (`YB/SlopeSixteenCharTwo.lean`, jede Charakteristik).
    - w = 1: `c16_B3_w1_false` (`YB/SlopeSixteenCharTwoYline.lean`). `c16_B3_w1_Yline` (`YB/SlopeSixteenCharTwo.lean`) lässt nur den Y-Linien-Zweig (ν, R, u, q, σ, ε) = (1, 0, 1, 1, 1, 2) übrig, `c16_Yline_false` (`YB/SlopeSixteenCharTwoYline.lean`) schließt ihn aus. Ergebnis `c16_B3_char_two_w_zero`: w = 0. Prosa: `erkundung/char2-allgemein/chatgpt-c16.md`, §4 und §5; `erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md`, §2.
    - w = 0, R = 0: `c16_B3_char_two_R0_false` (`YB/SlopeSixteenCharTwoWzero.lean`) über `c16_w0_R0_false`, das `H_le_WP1_of_w0` (H ⊆ WP₁) in `c16_w0_R0_false_of_WP1` (`YB/SlopeSixteenCharTwoClose.lean`, mit dem Dreieckszeugen `triangle_witness`) einsetzt. Prosa: `erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md`, §0.1, §1.1, §1.2.
    - w = 0, R = 1: `c16_w0_R1_false` (`YB/SlopeSixteenCharTwoWzeroR1.lean`) über `c16_w0_R1_DE_eq_DH'` und `c16_w0_no_small_DE` (5 ≤ dim E gegen dim E = 4). Prosa: `erkundung/char2-allgemein/chatgpt-c16-w0-r1.md`, §§1, 2 und 4.
- Zusammen: `yang_plus_one_sixteen_algorithm_length_any` schließt B ∈ {2, 3, 4} in jeder Charakteristik aus, also gibt es kein Verfahren der Länge r mit 5r ≤ 24·16 + 6.

### 5.4 Restklassen 0 und 1, m ≥ 17

- m ≠ 21: `exclude_short_scaled_seventeen` (`YB/SlopeRestProfiles.lean`, Hauptbaum). Der Modul-Docstring sagt „No assumption on `2`“. Es bleibt kein Profil.
- m = 21: `exclude_short_scaled_twenty_one` über `exclude_twenty_one_moving` (`YB/SlopeTwentyOne.lean`, Hauptbaum). Im verbleibenden Zweig (b_E, t, s, n) = (6, 2, 8, 11) verzweigt der Beweis nach `(2 : F) = 0`:
  - 2 = 0: Liftrechnung (`lift_consequences`, `second_lift` mit Voraussetzung `(2 : K) = 0`), dann sechs unabhängige Vektoren in E (`six_independent`, Instanz `[CharP F 2]`) gegen dim E = 5. Prosa: `erkundung/char2-allgemein/chatgpt-restprofile.md`, §4.2 und §4.4.
  - 2 ≠ 0: quadratisches Budget `quadratic_dimension_budget` (`YB/SlopeQuadraticBound.lean`, Voraussetzung `(hTwo : (2 : K) ≠ 0)`). Prosa: Modul-Docstring „the quadratic budget of packages 3 and 4“.
  - Der Zweig b_E = 2t (§4.3) braucht nach dem Docstring keine Annahme an die Charakteristik.

### 5.5 Restklassen 2 und 3 (B-036, B-037)

Keine Behandlung der Charakteristik. In `YB/Fam*.lean`, `YB/Fam3*.lean`, `MR/SolutionFamily.lean` und `MR/SolutionFamily3.lean` kommt keine der oben genannten Annahmen vor. B-036 und B-037 gelten über jedem Körper und haben nach `PROTOKOLL.md`, Abschnitt 3, Stufe 14, den Status geprüft. Der Bündelsatz benutzt sie unverändert.

### 5.6 Zwischenaussagen mit einer Annahme an die Charakteristik

Diese Sätze gelten nur unter ihrer Voraussetzung. Sie werden hier nirgends als Aussage über jedem Körper geführt.

| Satz | Datei | Voraussetzung | Rolle im Bündelsatz |
|---|---|---|---|
| `YangBounds.lower_bound_yang_plus_one_sixteen` | `YB/SlopeSixteen.lean` | `(2 : K) ≠ 0` | nicht benutzt; ersetzt durch `lower_bound_yang_plus_one_sixteen_any` |
| `YangBounds.yang_plus_one_sixteen_algorithm_length` | `YB/SlopeSixteen.lean` | `(2 : K) ≠ 0` | nicht benutzt |
| `c16_B_ne_three`, `c16_B3_branch` | `YB/SlopeSixteen.lean` | `(2 : F) ≠ 0` | Zweig 2 ≠ 0 von `c16_B_ne_three_any` |
| `quadratic_dimension_budget` | `YB/SlopeQuadraticBound.lean` | `(2 : K) ≠ 0` | Zweig 2 ≠ 0 bei m = 21 |
| `c16_B3_char_two_false`, `c16_B3_char_two_false_of_alg`, `c16_w0_R1_false`, `c16_w0_no_small_DE` | `YB/SlopeSixteenCharTwoWzeroR1.lean` | `(2 : F) = 0` | Zweig 2 = 0 von `c16_B_ne_three_any` |
| `c16_B3_char_two_R0_false`, `c16_w0_R0_false` | `YB/SlopeSixteenCharTwoWzero.lean` | `(2 : F) = 0` | dito |
| `c16_Yline_false`, `c16_B3_w1_false`, `c16_B3_char_two_w_zero` | `YB/SlopeSixteenCharTwoYline.lean` | `(2 : F) = 0` | dito |
| `c16_B3_w1_Yline` und weitere | `YB/SlopeSixteenCharTwo.lean` | `(2 : F) = 0` | dito |
| `second_lift`, `six_independent` | `YB/SlopeTwentyOne.lean` | `(2 : K) = 0` bzw. `[CharP F 2]` | Zweig 2 = 0 bei m = 21 |

Die Liste ist aus dem Lean-Text gelesen und nicht vollständig für alle Hilfssätze.

---

## 6. Abweichungen und Hinweise

Maßgeblich ist Lean. Die folgenden Punkte ändern keine Lean-Aussage.

1. **Docstring von `SlopeSixteenCharTwo.lean`.** Der Modul-Docstring endet mit „All statements hold over every field `k` … none uses an assumption on the characteristic.“ Das trifft auf die dort aufgezählten Sätze zu. Dieselbe Datei enthält aber auch Sätze mit Voraussetzung `(hTwo : (2 : F) = 0)`, etwa `koszul_squares`, `square_plane`, `c16_B3_square_plane`, `c16_R0_first_errors`, `f_zero_of_sq_span`, `c16_R0_nu0_false`, `c16_B3_branch_two`, `first_errors_of_u_zero`, `c16_R1_u0_false`, `c16_R1_u_ne_false`, `c16_B3_w1_Yline`, `c16_B3_w1_Yline_of_alg`. Der Satz des Docstrings gilt also nicht für die ganze Datei.
2. **Weg bei w = 0 ohne ggT und ohne Normalform.** `chatgpt-c16-char2-abschluss.md` §1.1 und §1.3 arbeiten im Polynomring mit primitiven Kreuzprodukten, ggT und einem Normalformlemma. Nach ihren Docstrings ersetzen `YB/SlopeSixteenCharTwoWzero.lean` den ggT durch lineare Algebra (Determinantentrick `syz_proj_not_inj`) und `YB/SlopeSixteenCharTwoWzeroR1.lean` die Normalform durch den Weg aus `chatgpt-c16-w0-r1.md` („No normal form, no gcd, no algebraic closure“).
3. **Schranken (A8).** Nach dem Docstring von `YB/SlopeSixteenCharTwoClose.lean` sind die Schranken (A8) aus `chatgpt-c16-char2-abschluss.md` §0.1 nicht formalisiert, weil sie nicht gebraucht werden.
4. **Liftrechnung bei m = 21.** Nach dem Docstring von `YB/SlopeTwentyOne.lean` ersetzt Lean nie h = a₁x + a₂y + e, wie `chatgpt-restprofile.md` §4 es tut; die Diagonalterme 2a_ic_ix treten nur im Schritt ψ(a_i²x) auf, wo 2 = 0 benutzt wird.
5. **Lage von `sixteen_short_profile`.** Die Profilreduktion für m = 16 liegt in `YB/SlopeFifteen.lean`, nicht in `YB/SlopeSixteen.lean`.
6. **m = 12 und m = 13.** Der Docstring von `YB/YangPlusOneAnyChar.lean` nennt m = 12, 13 als öffentliche Fälle (`lower_bound_yang_plus_one_small_any`). Der Bündelsatz benutzt dafür B-036 und B-037 (Abschnitt 3).
7. **Quartische Unabhängigkeit.** `chatgpt-restprofile-15-16.md` §1.2 leitet neben der kubischen auch die quartische Unabhängigkeit (10) für 0 ≠ h ∈ I her. Lean formalisiert sie als `degree_four_independent`, benutzt sie aber nicht (Punkt 5.2). Die Ausschlüsse von A15, A16 und B16 kommen in Lean mit der kubischen Unabhängigkeit aus.
8. **Herkunft der Prosa.** Die in Abschnitt 5 genannten Dateien unter `erkundung/char2-allgemein/` sind die Prosaquellen, die die Lean-Docstrings selbst nennen. Sie sind ungeprüft und gelten in Stufe 14 nicht als gegeben. Abgleiche, Gegenlesungen, Lesenotizen `pruefung-*.md` und Paketberichte sind nicht benutzt.

---

## 7. Gelesene Dateien

Quelldateien unter `erkundung/steigung-150-31/lean/` auf `stufe14` bei `ad49144` (SHA-256 gleich der Tabelle im Start-Eintrag von Stufe 14 im Logbuch):

| Quelle | Ziel | SHA-256 |
|---|---|---|
| `paket-12/YangPlusOneAnyChar.lean` | `YB/YangPlusOneAnyChar.lean` | `dae808d31f891fba2378f20a3d4fe271876c217cec49811c6eb4ec511ea9e88d` |
| `paket-15/SlopeFifteen.lean` | `YB/SlopeFifteen.lean` | `4f0df89fe52e293b6d47954835be58da75881d2e56a2efae34e18ca34b49421b` |
| `paket-16/SlopeSixteen.lean` | `YB/SlopeSixteen.lean` | `938d3004289e91b06d812da8236bbb65033e4a48035a030f8d070d2126cc5c73` |
| `paket-16/SlopeSixteenCharTwo.lean` | `YB/SlopeSixteenCharTwo.lean` | `3681b3b14f67da837154cd27f5ab86a30a8cb5b7d8ff69117364498c9717d62c` |
| `paket-16/SlopeSixteenCharTwoClose.lean` | `YB/SlopeSixteenCharTwoClose.lean` | `06bfe1d32303a880df0b5e94626367e2c782f35252d44a5b852a2344c3fcf6f7` |
| `paket-16/SlopeSixteenCharTwoWzero.lean` | `YB/SlopeSixteenCharTwoWzero.lean` | `92fe929ab9bb9ce8415ec3473e091eae0c675e554b5793f2f91d861c7ffedcbb` |
| `paket-16/SlopeSixteenCharTwoYline.lean` | `YB/SlopeSixteenCharTwoYline.lean` | `fc2c1e3968f67c5b114f94a9078fa67bccc321402728925a52b62a023530c247` |
| `paket-16/SlopeSixteenCharTwoWzeroR1.lean` | `YB/SlopeSixteenCharTwoWzeroR1.lean` | `79557733f5a8631ec6bf19f6ef5184702ac5a9977784b2e1fe291de1c6fcad19` |
| `paket-19/YangPlusOneBundle.lean` | `MR/YangPlusOneBundle.lean` | `3ea96a30ed3b8c584843500386e1914892040a25a2139e5d9156f1890887307b` |

Hauptbaum bei `ad49144`: `MR/Solution.lean`, `MR/SolutionFamily.lean`, `MR/SolutionFamily3.lean`, `YB/SlopeTwentyOne.lean`, `YB/SlopeRestProfiles.lean`, `YB/SlopeGrowthTwo.lean`, `YB/SlopeHasse.lean`, `YB/SlopeQuadraticBound.lean`, `YB/FamEndsatz.lean`, `YB/Fam3Endsatz.lean`, dazu `lean/prosa/s13_abhaengigkeiten.md` für die Angabe in 5.0.
