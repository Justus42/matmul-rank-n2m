Außerhalb der Stufen, ungeprüft, kein Status.

# Bestandsaufnahme der Voraussetzung 2 ≠ 0

**übernommen (Quelle)** — Auftrag: `erkundung/char2-allgemein/auftrag-bestandsaufnahme.md`. Einzelne Claude-Code-Sitzung außerhalb der Stufen, ohne Subagenten und ohne Fremdmodelle. Kein Lean-Lauf, keine Änderung an Lean-Dateien. Alle Aussagen über den Code stammen aus dem Lesen der Dateien am Stand `832a553`. Rechenskript: `erkundung/char2-allgemein/reserve.py` (Python 3, nur Standardbibliothek, exakte Arithmetik, Laufzeit etwa 2 s, Aufruf `python3 reserve.py`).

**übernommen (Quelle)** — Abkürzungen für Pfade: **L** = `erkundung/steigung-150-31/lean/`, **B** = `erkundung/steigung-bauplan/`. Zeilenangaben beziehen sich auf die Datei am genannten Stand. Bezeichnungen: u = `brentU`, w = `brentQ`, S = `subP1 M (J M)`, U = `Usp M`, ε = `epsilon`, ν = `nu`, x = 5r − 24m, h* = `hStar`, s = dim V₀, n = dim H = v + s.

## Kurzfassung

**hergeleitet (Prosa)** — Die Ausgangslage stimmt im Kern, mit drei Korrekturen:

1. `moving_joint_budget` (L `paket-3/SlopeQuadratic.lean`:559) gehört zu W1, nicht zu W2. Es gibt `hTwo` nur an `moving_direction_pair_bound` weiter (Zeile 563).
2. W2 hat zwei getrennte Stellen: W2a (Zeile 388, Θ(j) = 0 aus u(j) = −2Θ(j)) und W2b (Zeilen 417, 420, 422, Diagonale von `symmSix`).
3. Es gibt eine dritte Stelle **W3**: `eq_zero_of_quadratic_jet` in B `paket-a/SlopePolynomial.lean`:35–54. Sie trägt allein die Steigung 2115/440 aus B `paket-f` und kommt in keinem anderen Satz vor.

**hergeleitet (Prosa, Skript)** — Wichtigste Befunde der Reserve-Rechnung:

- m = 12 und 13 brauchen weder W1 noch W2. Ersetzt man K52 durch `zero_d_s_eq_zero` aus Paket 11 (d = 0 ⇒ s = 0, ohne `hTwo`), schließen dieselben Profilrechnungen. Dasselbe gilt für „eins über Yang“ bei jedem m ≥ 14 mit m ≡ 4 (mod 5). Für m ≡ 2, 3 (mod 5) gelten die Familiensätze ohnehin über jedem Körper. Offen bleiben für „eins über Yang“ in Charakteristik 2 nur m ≡ 0, 1 (mod 5).
- ⟨3,2,9⟩ hängt in Charakteristik 2 nur noch an W2 bei d = 0, und zwar ohne jede Reserve: Profil A verlangt 18 ≤ 17. Schon c = 1 bricht den Satz. Das ist `NoCaseA` aus Paket 11.
- ⟨3,2,20⟩, die Steigung 606/125 und „eins über Yang“ für m ≡ 0, 1 (mod 5) brauchen die Kernungleichung bei d ≥ 1. Dort hilft die Hasse-Fassung von W1 nicht, weil der Code dim(S ∩ U) für d ≥ 1 nirgends beschränkt. Eine Kernungleichung mit additiver Konstante K ≤ 3 würde alle drei retten (606/125 als 606m ≤ 125R + 2K).

## 1. Prüfung der Ausgangslage

### 1.1 W1

**übernommen (Quelle)** — L `paket-2/SlopeBrentMoving.lean`:

- `total_first` (78–88): Beim zweiten Ableiten von `unscaledFirst` entsteht der Term `-(2 : F) * Σ Bcoeff·pLinear` (Zeile 80).
- `differentiated_second` (276–299): Für j ∈ ker u gibt es j′ ∈ J³₀ mit `(2 : F) • brentQ M j = -brentU M j'` (Zeile 280).
- `mem_of_two_smul_mem` (313–315): Teilung durch 2 über `E.smul_mem (2 : F)⁻¹`.
- Verwendung in `moving_second_brent_range` (T-17, 318–328, Aufruf Zeile 326) und `moving_second_direction_range` (T-18, 342–407, Aufruf Zeile 404).

**übernommen (Quelle)** — Abhängige Sätze mit `hTwo`:

| Satz | Datei:Zeile | nutzt |
|---|---|---|
| `moving_brent_pair_bound` | L paket-2/SlopeBrentMoving.lean:484, Aufruf 491 | T-17 |
| `moving_rank_bounds` | L paket-2/SlopeBrentMoving.lean:494, Aufruf 500 | T-17 |
| `moving_direction_pair_bound` | L paket-2/SlopeBrentMoving.lean:514, Aufruf 525 | T-18 |
| `zero_brentU_brentQ` (T-70) | L paket-6/SlopeFiberK52.lean:170, Aufruf 173 | T-17 |
| `moving_joint_budget` (T-45) | L paket-3/SlopeQuadratic.lean:559, Aufruf 563 | T-18 |

**hergeleitet (Prosa)** — `moving_brent_pair_bound` und `moving_rank_bounds` stehen in keinem Beweis eines Hauptsatzes. Eine Suche nach ihren Namen in allen `.lean`-Dateien unter `erkundung/` und `lean/` findet nur die Definitionen und `#print axioms`. `zero_brentU_brentQ` fehlt in der Ausgangslage. `moving_joint_budget` ist dort W2 zugeordnet. Sein einziger Gebrauch von `hTwo` ist aber der Aufruf von `moving_direction_pair_bound` in Zeile 563, also W1.

### 1.2 W2

**übernommen (Quelle)** — L `paket-3/SlopeQuadratic.lean`:

- `symmSix` (244–248) hat `(2 : K)` auf der Diagonale.
- `sum_alpha_rows` (278–285): `syzMap (qRows x) = 2 • quadraticEval x`.
- `quadratic_coupling` (327–349): Auf Ω gilt Σ aᵢ·rowErrorᵢ = u(j) + 2Θ(j).
- `quadratic_witness_injective` (357–432) nutzt `hTwo` an zwei Stellen:
  - **W2a**, Zeilen 371 und 388: Aus u(j) = −2Θ(j) und u(j) ∈ Z ∩ K′ = 0 folgt Θ(j) = 0.
  - **W2b**, Zeilen 417, 420, 422: Aus 2·x₀ = 2·x₃ = 2·x₅ = 0 folgt x₀ = x₃ = x₅ = 0.
- `quadratic_kernel_bound` (T-42, 435–456, Aufruf 448).

**übernommen (Quelle)** — Abhängige Sätze mit `hTwo`:

| Satz | Datei:Zeile, Aufruf |
|---|---|
| `quadratic_dimension_budget` (T-49) | L paket-4/SlopeQuadraticBound.lean:20, Aufruf 40 |
| `quadratic_kernel_inequality` | L paket-4/SlopeQuadraticBound.lean:52, Aufruf 65 |
| `quadratic_master` (T-51) | L paket-8/SlopeQuadraticRank.lean:17, Aufruf 24 |
| `zero_d_quadratic_bound` (K52, T-73) | L paket-6/SlopeFiberK52.lean:256, Aufruf 263 |

**übernommen (Quelle)** — `erkundung/fable-char2/chatgpt-41-char2-hasse-lesung.md`, Zeile 258, nennt dieselben zwei Stellen in `quadratic_witness_injective`. `erkundung/astra-lage-10/openrouter/astra-char2-k52.md` nennt W1 und den zweiten, unabhängigen Aufruf in `zero_d_quadratic_bound`.

### 1.3 Dritte Stelle W3

**übernommen (Quelle)** — B `paket-a/SlopePolynomial.lean`:35–54, `eq_zero_of_quadratic_jet`. Ein Polynom vom Grad ≤ 2 mit verschwindendem Wert und verschwindender erster und zweiter gewöhnlicher Ableitung an z ist null. Der Schritt `(taylor z p).coeff 2 * 2 = 0 ⇒ coeff 2 = 0` steht in Zeile 49. Kette:

- B `paket-e/SlopeMovingRelations2.lean`: `relation_eq_zero_of_dotted_error` (118–135, Aufruf 134), `second_error_kernel_bot` (138–160, Aufrufe 155 und 157), `moving_frame_dimension_bound` (163, Aufruf 168)
- B `paket-f/SlopeBound.lean`: `scaled_length_bound` (39, Aufruf 46), `algorithm_length_bound` (55), `rank_lower_bound` (66)

**hergeleitet (Prosa)** — W3 hat dieselbe Natur wie W1: Die zweite gewöhnliche Ableitung liefert das Doppelte des quadratischen Taylor-Koeffizienten. W3 liegt aber in einer eigenen Kette. `SlopeBrentMoving.lean` importiert `SlopeMovingRelations1`, nicht `SlopeMovingRelations2` (Importzeilen 3–4). Kein Satz der Tabelle außer B paket-f verwendet W3.

### 1.4 Keine weiteren Stellen im Baum

**übernommen (Quelle)** — L `paket-6/SlopeGrowthTwo.lean`:154 unterscheidet `by_cases hTwo : (2 : F) = 0` und behandelt beide Zweige. Den Fall 2 = 0 erledigt `square_columns_independent` (Zeile 51). `large_s_defect` (444) trägt keine Voraussetzung. Unter `lean/` gibt es keinen Treffer für `(2 : _) ≠ 0`, `CharP` oder `ringChar`. Außerhalb des Baums hat `erkundung/defektklassifikation/e2-lean/R328E2.lean` dieselbe Art von Stelle (`symmetric_relation_zero`, Zeile 190, und `(2 : K)⁻¹` in 274–276). Keine Datei der Tabelle importiert sie.

## 2. Abhängigkeitsbaum (Aufgabe 1)

**übernommen (Quelle)** — Je Hauptsatz der Weg von der Challenge bis zur Stelle. „KI“ steht für `quadratic_kernel_inequality`, „K52“ für `zero_d_quadratic_bound`.

| Hauptsatz | braucht | Weg (Datei:Zeile) |
|---|---|---|
| ⟨3,2,9⟩, R = 45 | W1 (T-17, T-18), W2 | L paket-8/Solution329.lean:21 → L paket-7/SmallRanksNine.lean `rank_3_2_9`:109 → `nine_algorithm_length_bound`:82 → `exclude_nine_short_scaled`:55. Darin `moving_joint_budget` Zeile 67 (T-18), KI Zeile 69 (W2), K52 Zeile 78 (T-17 über FiberK52:261, W2 über FiberK52:263) |
| ⟨3,2,20⟩, R ≥ 98 | W1 (T-18), W2 | L paket-8/Solution3220.lean:19 → L paket-5/SmallRanks.lean `rank_3_2_20`:87 → `length_from_small_profile`:51 → `exclude_short_scaled`:23. Darin `moving_joint_budget` Zeile 35, KI Zeile 37. Kein K52 |
| Steigung 606/125 | W1 (T-18), W2 | L paket-8/SolutionQuadraticSlope.lean:19 → L paket-8/SlopeQuadraticRank.lean `quadratic_rank_lower_bound`:65 → `quadratic_algorithm_length_bound`:54 → `scaled_quadratic_length_bound`:33. Darin `moving_joint_budget` Zeile 45, `quadratic_master` Zeile 47 → KI (Zeile 24) |
| eins über Yang, m ≥ 17 | W1 (T-17, T-18), W2 | L paket-9/SolutionYangPlusOne.lean:19 → L paket-9/YangPlusOne.lean `lower_bound_yang_plus_one`:97 → `yang_plus_one_algorithm_length`:79 → `exclude_yang_short_scaled`:45. Darin `moving_joint_budget` Zeile 58, KI Zeile 60, K52 Zeile 69 |
| m = 12 und 13 | W1 (T-17), W2 | L paket-10/Solution3212.lean:18 und Solution3213.lean:18 → L paket-10/YangPlusOneSmall.lean `lower_bound_yang_plus_one_small`:90 → `yang_plus_one_small_algorithm_length`:71 → `exclude_yang_short_scaled_small`:41. Darin nur K52, Zeile 61. Kein `moving_joint_budget`, kein KI |
| Steigung 2115/440 (B paket-f) | nur W3 | B paket-f/SolutionSlope.lean:19 → B paket-f/SlopeBound.lean `rank_lower_bound`:66 → `algorithm_length_bound`:55 → `scaled_length_bound`:39 → `moving_frame_dimension_bound` Zeile 46 → W3 |

**übernommen (Quelle)** — Zum Vergleich: ⟨3,2,14⟩ (R ≥ 69) geht in L paket-8/Solution3214.lean:18 über `rank_3_2_14_any` (L paket-7/SmallRanksAnyChar.lean:59), ohne `hTwo`. Die ältere Fassung `rank_3_2_14` (L paket-5/SmallRanks.lean:82) hat denselben Baum wie ⟨3,2,20⟩.

## 3. Was an den Stellen verbraucht wird (Aufgabe 2)

**hergeleitet (Prosa)** — Die Aussagen, die weiterfließen:

- **T-17 in K52.** `zero_brentU_brentQ` gibt bei d = 0 aus u = 0 (T-69, `zero_d_brentU`, FiberK52:159, ohne `hTwo`) die Gleichung w = 0. Dann gibt `zero_brent_quadratic_budgets` (FiberK52:202) bE = 0, EE = ⊥ und qY = 0.
- **W2 in K52.** Setzt man das in `quadratic_dimension_budget` ein, also 6(n − bE) ≤ dim HP2 + qY + 3·dim EE, und nimmt `HP2_le_S` hinzu, folgt 6n ≤ dim S = r − 3m − g (L paket-9/YangPlusOne.lean:62–69).
- **T-18 in `moving_joint_budget`.** Die Paarschranke dim range F_l ≤ ε + dim(range u_l ∩ U) hat nach `directional_omega_rank` (SlopeQuadratic:537) den Wert 2ε − ν. Mit `rank_directional_H_eq` (496) folgt bE + rE ≤ 2ε − ν.
- **W2 in KI.** Die Schranke wird verkettet mit dim HP2 ≤ n + 5v (`quadratic_target_bound`, 148), dim EE ≤ 2rE (`rank_EE_le`, 587), qY ≤ 4ν + h* (`Y_error_bound`, 648) und ε ≤ g + 2d (`moving_direction_bound`, L paket-2:256, ohne `hTwo`). Das ergibt KI: 5s ≤ 12g + 24d + h* − 2ν (L paket-4/SlopeQuadraticBound.lean:56).
- **W3.** `second_error_kernel_bot` macht f × g injektiv, also dim W ≤ 2·dim E. Mit `first_error_kernel` (B paket-e/SlopeMovingRelations1.lean:310–312, s ≤ dim W + 4·dim E) folgt s ≤ 6·dim E. Mit `error_space_dimension` (B paket-d/SlopeErrorSpace.lean:240) gilt dim E ≤ 3(g + d).

**hergeleitet (Prosa)** — Die Zahlen, gegen die am Ende verglichen wird:

| Hauptsatz | Endvergleich |
|---|---|
| Steigung 606/125 | KI + DIM1 + DIM2 ⇒ `quadratic_master`: 6m + 9v + 5g + 48e + 17h* + 4ν ≤ 25x, also 6m ≤ 25(5r − 24m), d. h. 606m ≤ 125r (L paket-8/SlopeQuadraticRank.lean:22, 50) |
| ⟨3,2,20⟩ | KI ⇒ `hB1`: 3m − 8x ≤ 2g + 9d − 15e − 4h* (SmallRanks:41). Mit m = 20, x = 5 bleibt v = 0, s = 12 (Zeile 46). `positive_s_defect` verlangt v ≥ 2 (Zeile 48) |
| ⟨3,2,9⟩ | KI ⇒ 5s ≤ 12g + 24d + h* (SmallRanksNine:70) ⇒ Profile A (v,g,d,e,h*,n,s) = (3,0,0,0,1,3,0) und B (3,1,0,0,0,4,1) (`nine_short_profiles`, 24). K52 schließt beide aus: A 18 ≤ 17, B 24 ≤ 16 |
| eins über Yang, m ≥ 17 | Bei d = 0 schließt K52 aus: 6n ≤ r − 3m − g, mit n ≈ 3m/5. Bei d = 1 gibt KI m − x ≤ 13, die Länge verlangt 5 ∣ m − x, und m ≥ 17, x ≤ 6 geben m − x ≥ 11 (`no_short_profile`, YangPlusOne:18–38) |
| m = 12 und 13 | m − x = 10 ⇒ n ≥ 6 ⇒ s ≥ 2 ⇒ v ≥ 3 (K39b) ⇒ d = 0 ⇒ K52: 6n ≤ r − 3m − g bricht (YangPlusOneSmall:18–34) |
| Steigung 2115/440 | s ≤ 6·dim E ≤ 18(g + d) mit DIM1, DIM2 ⇒ 3m ≤ 88x ⇒ 2115m ≤ 440r (B paket-f/SlopeBound:20–31) |

## 4. Reserve-Tabelle (Aufgabe 3)

### 4.1 Modell der Abschwächungen

**übernommen (Quelle)** — Paket 11 (L `paket-11/SlopeHasse.lean`) beweist ohne `hTwo`:

- T-17′ `moving_second_brent_range'` (376): w(ker u) ⊆ S ∩ U.
- `zero_d_S_inf_Usp` (406): S ∩ U = ⊥ bei d = 0 und FE.
- `zero_d_brentQ` (480): w = 0 bei d = 0 und FE.
- `zero_d_s_eq_zero` (488): s = 0 bei d = 0 und FE, im Folgenden **P11**.

Eine Fassung T-18′ für die gerichteten Fehler gibt es nicht (`bericht-11.md`, „Was offen bleibt“). Der zugrunde liegende Text sagt dazu: „Der Versuch, durch bloßen Austausch der Ableitung die ursprüngliche Bildinklusion herzuleiten, scheitert …“ (`astra-char2-k52.md`). Die Lesung `chatgpt-41-char2-hasse-lesung.md`, Zeile 178, bestätigt, dass T-18 damit nicht ersetzt ist.

**hergeleitet (Prosa)** — Die Szenarien im Skript:

- **W1 nur Hasse (W1H).** Bei d = 0 mit FE gilt u = 0 und w = 0. Alle gerichteten Fehler verschwinden (`zero_brent_directional`, FiberK52:192). Dann gilt das Budget trivial, und K52 bleibt erhalten, soweit W2 hält. Bei d ≥ 1 gibt der Code keine Schranke für dim(S ∩ U), weder in den Paketen 1 bis 11 noch im Bauplan; `usp_le_g` braucht d = 0. Ohne T-18 fehlt `moving_joint_budget` und damit KI. Im Modell entfällt KI bei d ≥ 1. P11 steht zur Verfügung.
- **W1H + t (Messgröße, keine Herleitung).** Angenommen wird dim((ker u_l).map w_l) ≤ (ε − ν) + t bei d ≥ 1. Dann gilt bE + rE ≤ 2ε − ν + t, und KI erhält den Zusatz 6t.
- **W2 + c.** Angenommen wird dim K2 ≤ qY + 3·dim EE + c. Dann erhalten KI und K52 je den Zusatz c. Die Herleitung in §3 ist linear im Zusatz.
- **Beides.** KI entfällt bei d ≥ 1. K52 hat den Zusatz c.

**hergeleitet (Prosa)** — Im Skript wird ν im ungünstigsten Fall gesetzt (ν = 0 in KI). Die ganzzahligen Profile werden vollständig aufgezählt. Für die Steigungen dient ein exaktes lineares Programm mit Eckenaufzählung. Die Ableitung „KI + D ⇒ `quadratic_master` + 2D“ prüft das Skript auf einem Gitter nach („ok“).

### 4.2 Ergebnis

**hergeleitet (Skript `reserve.py`)** — „hält“ bedeutet: Mit den Tatsachen, die der Beweis heute benutzt, bleibt kein Profil übrig. Wo P11 nötig ist, steht es dabei. P11 ist charakteristikfrei und liegt in Lean vor; der Zusammenbau in den jeweiligen Beweis fehlt.

| Hauptsatz | W1 nur Hasse | W2 + c (c = 1, 2, 3) | beides |
|---|---|---|---|
| ⟨3,2,9⟩ | hält unverändert, über Paket 11 (`nine_short_profile_any` ohne KI, K52 mit `zero_d_brentQ`). W2 wird bei d = 0 weiter exakt gebraucht | bricht schon bei c = 1: Profil A (3,0,0,0,1,3,0) mit 18 ≤ 17 + c. P11 hilft nicht, Profil A hat s = 0 | bricht (Profil A) |
| ⟨3,2,20⟩ | bricht: Profil (3,0,1,0,0,10,7) überlebt, auch mit K39b und P11. Mit Zusatz t: t = 1 hält, t = 2 bricht. Zulässiger Gesamtzusatz in KI: höchstens 10 | hält unverändert für c = 1, 2, 3 | bricht (Profil (3,0,1,0,0,10,7)) |
| Steigung 606/125 | bricht: Ohne KI bei d ≥ 1 ist das lineare Programm unbeschränkt, es bleibt nur Yangs Steigung 24/5. Mit Zusatz t: 606m ≤ 125R + 12t, Steigung unverändert | hält mit schwächerer Konstante: 606m ≤ 125R + 2c | bricht (24/5) |
| eins über Yang, m ≥ 17 | bricht für m ≡ 0, 1 (mod 5), geprüft bis m = 400. Hält für m ≡ 4 (§5). m ≡ 2, 3 sind durch die Familiensätze gedeckt. Mit Zusatz t: t = 1 versagt nur m = 21, t = 2, 3 versagen m = 20, 21, also hält es mit größerem Mindest-m (alle m ≥ 22) | hält unverändert (alle m ≥ 17) | bricht für m ≡ 0, 1 (mod 5) |
| m = 12 und 13 | hält unverändert | hält unverändert | hält unverändert. Mit P11 statt K52 braucht der Beweis weder W1 noch W2 (§5) |
| Steigung 2115/440 | nicht betroffen (nur W3) | nicht betroffen | nicht betroffen |

**hergeleitet (Skript)** — Ergänzungen:

- **Wann 606/125 über Yang liegt.** Die Schranke ⌈(606m − K′)/125⌉ liegt bei K′ = 0, 2, 4 für jedes m ≥ 22 über Yangs ⌈(24m+2)/5⌉, bei K′ = 6 und 12 ab m ≥ 27, bei K′ = 24 ab m ≥ 27 und bei K′ = 36 ab m ≥ 32 (geprüft bis m = 2000).
- **Hypothetisch σ ≤ ε.** Gilt bei d ≥ 1 nur dim((ker u_l).map w_l) ≤ ε, entfällt also der Gewinn −ν, so wird KI zu 5s ≤ h* + 12ε + 4ν. Die Steigung sinkt dann auf 266/55 ≈ 4,8364.
- **W2b ganz verloren, W2a erhalten.** Angenommen wird dim K2 ≤ qY + 3·dim EE + 3·dim HE, die Diagonale also vollständig verloren. Dann wird KI zu 2s ≤ 3v + h* + 12ε − 2ν, und die Steigung sinkt auf 294/61 ≈ 4,8197. Sie liegt damit noch über 24/5. ⟨3,2,20⟩ bricht in dieser Fassung. Für „eins über Yang“ (m ≡ 0, 1) ergibt sich mit K = 0 ein Mindest-m von 42.
- **W3.** Mit Zusatz c, also s ≤ 6·dim E + c, folgt 2115m ≤ 440R + c. Für c ≤ 3 liegt die Schranke wie im Original ab m ≥ 177 über Yang. Fällt W3 ganz weg, ist das lineare Programm unbeschränkt, und es bleibt nur 24/5.

**offen** — Wie groß der Verlust in Charakteristik 2 wirklich ist, entscheidet der Code nicht:

- W1 bei d ≥ 1: keine Schranke für dim(S ∩ U).
- W2a: Ohne 2 folgt aus Zeile 371 nur u(j) = 0, über Θ(j) nichts.
- W2b: Verlust bis zu 3·dim HE.

Die Zusätze t und c sind Messgrößen, keine Herleitungen.

## 5. Vorlage ⟨3,2,14⟩ (Aufgabe 4)

**übernommen (Quelle)** — L `paket-7/SmallRanksAnyChar.lean`, `exclude_fourteen_short_scaled` (19–32):

1. x = 4 (Zeile 24). Aus DIM1 und DIM2 folgt s = 2 + 2g + 3d + 3e + h* (Zeile 26), also s ≥ 2.
2. `large_s_defect` gibt v ≥ 3 (Zeile 27). Das ist charakteristikfrei, siehe §1.4.
3. DIM1 erzwingt dann d = 0 und e = 0 (Zeilen 28–29).
4. Bei d = 0 mit FE gelten `usp_le_g` (FiberK52:277, dim U ≤ g, Zeile 30) und `zero_d_s_bound` (FiberK52:442, s ≤ 2·dim U, Zeile 31), beide ohne `hTwo`.
5. Es folgt s ≤ 2g < 2 + 2g.

Weder KI noch K52 kommen vor, also weder W1 noch W2.

**hergeleitet (Prosa)** — Der Kniff: Die Länge ist so kurz (x ≤ 4), dass v ≥ 3 schon d = 0 erzwingt. Bei d = 0 gibt es eine charakteristikfreie Schranke für s: U14 (s ≤ 2g) oder P11 (s = 0). Die Kernungleichung wird nur gebraucht, um d ≥ 1 auszuschließen. Bei x ≤ 4 und v ≥ 3 ist d ≥ 1 durch DIM1 ausgeschlossen.

**hergeleitet (Skript)** — Wo derselbe Kniff greift. Der Lauf mit nur K39a, K39b und P11 (oder U14) ergibt:

- **m = 12 (x = 2).** n ≥ 6 und v ≤ 2 geben s ≥ 4, dann widerspricht K39b (v ≥ 3) schon allein.
- **m = 13 (x = 3).** v = 3 erzwingt d = 0, dann widerspricht P11 bzw. U14 der Ungleichung s ≥ 2. Die Sätze für m = 12 und 13 lassen sich also ohne `hTwo` führen, wenn man in `exclude_yang_short_scaled_small` den Aufruf von K52 (YangPlusOneSmall:61) durch `zero_d_s_eq_zero` oder durch `usp_le_g` und `zero_d_s_bound` ersetzt. Gebaut ist das nicht.
- **Eins über Yang, m ≡ 4 (mod 5), m ≥ 14.** Hier ist x = 4, und das Argument ist wörtlich das von ⟨3,2,14⟩. Das ergäbe 24m + 7 ≤ 5R für diese m über jedem Körper. m = 9 fällt heraus: Profil A hat s = 0, s ≥ 2 ist also nicht erzwungen.
- **m ≡ 2, 3 (mod 5).** Der Kniff greift ebenfalls; die Familiensätze decken diese Klassen ohnehin über jedem Körper.
- **Kein Ersatz.** Der Kniff ersetzt nichts bei m ≡ 0, 1 (mod 5) (x = 5, 6, d = 1 möglich), bei ⟨3,2,20⟩ (x = 5, Profil (3,0,1,0,0,10,7)), bei ⟨3,2,9⟩ (s = 0) und bei den beiden Steigungen. Die Steigungen brauchen eine Schranke für s bei beliebigem d.

## 6. Empfehlung (Aufgabe 5)

**hergeleitet (Prosa, Skript)** — In Charakteristik 2 fallen W1 und W2 zugleich weg. Für die Sätze mit KI ist daher die gemeinsame Schnittstelle der richtige Ersatz, nicht W1 oder W2 allein: eine Kernungleichung nur für d ≥ 1, mit additiver Konstante K. Bei d = 0 erledigt P11 alles außer ⟨3,2,9⟩. Ergebnis des Skripts (Abschnitt „Weak char-free kernel inequality“), zusammen mit K39a, K39b und P11:

| K | ⟨3,2,20⟩ | eins über Yang (alle m ≥ 17) | 606/125 |
|---|---|---|---|
| 0 bis 3 | hält | hält für alle m ≥ 17 | 606m ≤ 125R + 2K |
| 4 bis 10 | hält | versagt nur bei m = 21 (Profil (3,1,1,0,0,11,8), x = 6) | 606m ≤ 125R + 2K |
| 11 | bricht (Profil (3,0,1,0,0,10,7)) | versagt bei m = 20, 21 | 606m ≤ 125R + 2K |

**hergeleitet (Skript)** — Damit retten K ≤ 3 drei der sechs Hauptsätze vollständig und 606/125 mit additiver Konstante: ⟨3,2,20⟩, „eins über Yang“ für alle m ≥ 17 (zusammen mit §5) sowie m = 12 und 13 (diese schon nach §5 ohne KI). Nicht gerettet werden ⟨3,2,9⟩ (W2 bei d = 0 exakt, `NoCaseA`) und 2115/440 (W3).

**hergeleitet (Prosa)** — Lean-Köpfe, nicht bewiesen. Erstens der empfohlene gemeinsame Ersatz. Er setzt keine Richtung voraus, ν ist weggelassen; alle Verwender brauchen nur diese Form (YangPlusOne:61, SmallRanks:41, SlopeQuadraticRank:22 mit ν ≥ 0):

```lean
namespace YangBounds.Slope.Brent

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {N : BilinearAlgorithm (RatFunc k) 3 2 m r}

/-- Kernel inequality for positive defect, without `2 ≠ 0`, with additive slack 3. -/
theorem quadratic_kernel_inequality_two_free (hm : Moves alg N) (hs : Scaled N)
    (hf : FiberProp N) (hd : 1 ≤ d N) :
    5 * s N ≤ 12 * g N + 24 * d N + hStar N + 3 := by
  sorry
```

**hergeleitet (Prosa)** — Zweitens zwei Teilköpfe, aus denen der erste mit K = 6t + c folgt (t = 0, c ≤ 3). Die Herleitung ist die von §3, mit den Zusätzen durchgereicht:

```lean
/-- W1 replacement: T-18 in dimension form, without `2 ≠ 0`. -/
theorem moving_direction_pair_bound_two_free (hm : Moves alg N) (hs : Scaled N)
    (hf : FiberProp N) (hd : 1 ≤ d N) (l : Fin 2 → k) :
    finrank (RatFunc k) (LinearMap.range (directionalF N (liftDirection l))) ≤
      2 * epsilon N (liftDirection l) - nu N (liftDirection l) := by
  sorry

/-- W2 replacement: the quadratic kernel bound up to three dimensions. -/
theorem quadratic_kernel_bound_two_free {K : Type u} [Field K] {m r : ℕ}
    (M : BilinearAlgorithm K 3 2 m r) (hs : Scaled M) (hd : 1 ≤ d M) :
    finrank K (K2 M) ≤ qY M + 3 * finrank K (EE M) + 3 := by
  sorry

end YangBounds.Slope.Brent
```

**hergeleitet (Prosa)** — Zum Verhältnis der Köpfe:

- Der W1-Teilkopf erlaubt kaum Spiel. Schon t = 1 (Zusatz 6) kostet m = 21.
- Allein rettet keiner der beiden Teilköpfe einen Satz, denn in Charakteristik 2 fehlen beide Stellen.
- Mit dem bekannten T-17′ liefert der Code für den W1-Teil nur w(ker u_l) ⊆ S ∩ U. Gebraucht würde dazu eine Schranke dim((ker u_l).map w_l) ≤ ε − ν (+ t) bei d ≥ 1.
- Für den W2-Teil zeigen W2a und W2b (§1.2), dass mehr als die Diagonale verloren geht. Ob der Verlust konstant bleibt, ist **offen**.

**hergeleitet (Skript, Abschnitt „Fallback“)** — Rückfallebene, falls nur eine grobere Schranke erreichbar ist: Jede charakteristikfreie Schranke s ≤ A·x + B für d ≥ 1 mit festen A und B gibt mit DIM2 3m ≤ (8 + 5A)x + 5B. Daraus folgen:

- die Steigung (24 + 3/(8 + 5A))/5 > 24/5, also stets mehr als Yang;
- „eins über Yang“ für alle hinreichend großen m.

**hergeleitet (Skript)** — Beispiele: A = 1, B = 0 ergibt 63/13 ≈ 4,8462 mit m = 21 als einziger Ausnahme ab 17. A = 3, B = 0 ergibt 111/23 ≈ 4,8261, „eins über Yang“ dann erst ab m = 42; ⟨3,2,20⟩ bricht. Die übrigen Werte stehen in der Skriptausgabe.

**offen** — Ob einer der drei Köpfe in Charakteristik 2 gilt, ist nicht untersucht. ⟨3,2,9⟩ braucht einen eigenen Ausschluss von Profil A (`NoCaseA`, L paket-11/NineShortAnyChar.lean:72). Die Steigung 2115/440 braucht eine Hasse-Fassung von W3. Für sie müsste der Term R(D₂X, D₂Y) aus der zweiten Hasse-Regel kontrolliert werden; der Code enthält dazu nichts.

## 7. Grenzen dieser Bestandsaufnahme

**offen** — Kein Lean-Build, keine Prüfung nach Abschnitt 5 des Protokolls. Die Teile „nicht in einem Hauptsatz verwendet“ und „von keiner Datei der Tabelle importiert“ beruhen auf Textsuche (`grep`) über alle `.lean`-Dateien unter `lean/` und `erkundung/`. Die Profilrechnungen verwenden nur die in §3 genannten Ungleichungen. Weitere charakteristikfreie Tatsachen, die in einem Beweis nicht benutzt werden, könnten einzelne „bricht“-Zeilen retten.
