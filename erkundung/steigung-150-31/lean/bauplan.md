Außerhalb der Stufen, ungeprüft, kein Status.

# Bauplan für die Steigung aus der Brent-Kopplung

Ziel ist `150 * m ≤ 31 * tensorRank K 3 2 m` für `(2 : K) ≠ 0`. Alle Defekte stammen aus demselben skalierten Verfahren. In Paket 2 ist dieses Verfahren der von `SlopeFrame.Moves` beschriebene Rahmen. Paket 3 wählt die Richtung erst über dem bewegten Rahmen, mit einem Parameter aus dessen konstantem Körper. Paket 4 verwendet die beiden vorhandenen Dimensionsidentitäten aus Paket F.

| Paket | Module unter `YangBounds/` bzw. `MatMulRank/` | Größtes technisches Risiko | Zwischenziel zum Abbrechen |
| --- | --- | --- | --- |
| 1 · Fester Rahmen | `SlopeBrentFixed` | `Ξ` braucht die eindeutigen `J³`-Koordinaten modulo `K′`. Ein Injektivitätsbeweis nur auf `J³₀` reicht dafür nicht. | T-01 und T-04 mit den vollständigen Kern- und Bildgleichheiten laden. D2* anschließend auf ganz `HLambda` laden. |
| 2 · Bewegter Rahmen | `SlopeBrentMoving` | Formale Ableitung in `X` und Koeffizientenderivation in `z` haben verschiedene Typen. Für die gerichtete zweite Ableitung muss die Richtung konstant sein. | Die drei Jets der unskalierten Relation angeben und T-14 sowie die gerichtete Inklusion T-18 mit Faktor zwei laden. |
| 3 · Richtung und Ränge | `SlopeBrentDirection` | Ein einziger konstanter Wert muss gleichzeitig beide Ränge und alle Nichtnullbedingungen auf `Ω` treffen. | T-20 mit explizitem konstantem Parameter laden. Anschließend die exakte Ranggleichheit T-21 und die Injektivität beider Koszul-Kopien T-24 laden. |
| 4 · Länge und Rang | `SlopeBrentBound`, `SolutionBrentSlope`, `ChallengeBrentSlope` | Die Rangbrücke beseitigt Nullformen und wechselt den Körper. Die Aussagen-Datei und die Lösungsdatei brauchen getrennte Importläufe mit identischem öffentlichem Satzkopf. | T-28 zunächst über `ℤ` laden. Danach die beiden öffentlichen Satzköpfe samt gemeinsamem Definitionsblock vergleichen. |

Quellen für die Beweisfolge und die numerischen Testfälle. [Übergabe, §§1–7, 11, 12.1](https://github.com/Justus42/matmul-rank-n2m/blob/a8f5c9f5b7d8d527696b9858b06218088b5db53e/erkundung/steigung-150-31/uebergabe-chatgpt.md) · [Prüfnotiz](https://github.com/Justus42/matmul-rank-n2m/blob/a8f5c9f5b7d8d527696b9858b06218088b5db53e/erkundung/steigung-150-31/pruefnotiz.md) · [Numerische Gegenprobe](../test/antwort.md) · [Pakete A–F](../../steigung-bauplan/bauplan.md) · [PR 370](https://github.com/Justus42/matmul-rank-n2m/pull/370)

## Paket 1 · Fester Rahmen

In `YangBounds.Slope.Brent` stehen die Kürzel `V` für `Fin r → K`, `J M` für `Jspace M` und `S M` für `subP1 M (Jspace M)`. Die Sektion bindet `{K : Type u} [Field K] {m r : ℕ} (M : BilinearAlgorithm K 3 2 m r)`. Sie öffnet `S4BedingterAusschluss K327 Fam Fam3 Module` und aus `R328` die Namen `Dsp Fl Gmap cLam lVec`. Die Namen `P`, `image`, `projectedMul`, `g` und `d` kommen aus `YangBounds.SlopeErrorSpace`. Die Definitionen `Z`, `L0`, `Xi`, `HLambda`, `piBase`, `piAlong`, `piSyzygy`, `brentU`, `brentQ`, `directionalU`, `directionalW`, `directionalF` und `directionSyzygy` stehen in [SlopeBrentFixed.lean](paket-1/SlopeBrentFixed.lean).

```lean
-- T-01. The image and full kernel of the Brent sum map.
theorem xi_range_ker :
    LinearMap.range (Xi M) = S M ∧ LinearMap.ker (Xi M) = Kprime M ⊔ Z M

-- T-02, T17. Every alpha minor sends `J` to `K″`.
theorem minor_mul_mem_Kpp (hs : Scaled M) (i l : Fin 3) {j : V} (hj : j ∈ J M) :
    (aVec M i * bVec M l - aVec M l * bVec M i) * j ∈ Kpp M

-- T-03, K1. Each alpha coordinate multiplies `Z` into `K″`.
theorem a_mul_Z_le (hs : Scaled M) (l : Fin 3) :
    (Z M).map (LinearMap.mulLeft K (aVec M l)) ≤ Kpp M

-- T-04, L1. The image of `K″` under `Ξ` is exactly the restricted kernel.
theorem xi_map_Kpp (hs : Scaled M) : (Kpp M).map (Xi M) = S M ⊓ L0 M

-- T-05, L1. The restricted kernel costs exactly `d` dimensions.
theorem finrank_S_inf_L0 (hs : Scaled M) :
    (finrank K ↥(S M ⊓ L0 M) : ℤ) = d M

-- T-06, P2. On `S` the projected direction fits in a single alpha image.
theorem projected_direction_on_S (hs : Scaled M) (l : Fin 2 → K) :
    image M (cLam M l) (S M) ≤ image M (lVec M l) (Kpp M)

-- T-07, P2. The projected directional image costs at most `g+d` dimensions.
theorem projected_direction_bound (hs : Scaled M) (l : Fin 2 → K) :
    (finrank K (image M (cLam M l) (Kprime M)) : ℤ) ≤ g M + d M

-- T-08. The two Brent errors form a pair in `D` on all of `J³₀`.
theorem brent_pair_mem (hs : Scaled M) (j : J30 M) :
    (brentU M j, brentQ M j) ∈ Dsp M

-- T-09. The extended map is the negative of the Brent pair on its Koszul syzygy.
theorem directional_factor (hs : Scaled M) (l : Fin 2 → K) (h : HLambda M l) :
    directionalF M l h =
      -(brentU M (directionSyzygy M l h), brentQ M (directionSyzygy M l h))

-- T-10, D2*. Membership in `D` and the error identity on the enlarged domain.
theorem directional_d2 (hs : Scaled M) (l : Fin 2 → K) (h : HLambda M l) :
    directionalF M l h ∈ Dsp M ∧
      Gmap M (directionalF M l h) =
        cLam M l * (piBase M l h + bVec M 0 * (h : V))

-- T-11. The original domain is contained in the enlarged directional domain.
theorem f0N_le_HLambda (l : Fin 2 → K) : S8.f0N M ≤ HLambda M l

-- T-12. Restriction gives precisely the existing directional map on `D_N`.
theorem directionalF_restrict (l : Fin 2 → K) :
    (directionalF M l).comp (Submodule.inclusion (f0N_le_HLambda M l)) = Fl M l

-- T-13. The projected directional error is the negative projected Brent correction.
theorem directional_projected (hs : Scaled M) (l : Fin 2 → K) (h : HLambda M l) :
    piBase M l h - bVec M 0 * (h : V) ∈ Kprime M ∧
      P M (bVec M 0 * directionalU M l h) =
        -P M (cLam M l * (piBase M l h - bVec M 0 * (h : V)))
```

T-01 verwendet `decomp_W_Theta_eq_zero` auf ganz `J³` und die Brent-Gleichung `W_bq`. T-02 ist die letzte Konklusion von `Fam.decomp_gen`, T-03 die erste Konklusion von `Fam3.k1`. Für T-04 gilt `w − b₀ Ξ(w) ∈ K″` durch T-02 mit Index null und die Ausgabezerlegung. T-05 ist Rang-Nullität auf `K″`, mit dem disjunkten Kern `K′ ⊔ Z`. T-06 verwendet T-02 für alle Minoren, T-07 T-03 für den Kern der gerichteten Multiplikation auf `K″` und ein Komplement von `S` in `K′`. T-08 benutzt die Brent-Gruppen und `cᵢ|Y = 0`. T-09 setzt das Koszul-Tripel in beide Brent-Komponenten ein. T-10 folgt aus T-08, T-09 und der G-Identität. T-11 und T-12 schließen an `R328.d2` auf dessen ursprünglichem Definitionsbereich an. T-13 erweitert die gerichtete Projektionsformel aus Paket D.

## Paket 2 · Bewegter Rahmen

Das Modul importiert `SlopeBrentFixed`, `SlopeFrame`, `SlopePolynomial` und für die vorhandenen Jet-Techniken `SlopeMovingRelations1`. Für die konkreten Köpfe unten gilt weiter `namespace YangBounds.Slope.Brent` mit denselben geöffneten Namensräumen. Im bewegten Teil bindet es `{k : Type u} [Field k] {m r : ℕ} {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}`.

```lean
def epsilon {K : Type u} [Field K] {m r : ℕ}
    (N : BilinearAlgorithm K 3 2 m r) (l : Fin 2 → K) : ℕ :=
  finrank K (LinearMap.range (directionalU N l))

def liftDirection {k : Type u} [Field k] (l : Fin 2 → k) : Fin 2 → RatFunc k :=
  fun i => algebraMap k (RatFunc k) (l i)
```

```lean
-- T-14 · L2
theorem moving_brent_range (hm : Moves alg M) :
    LinearMap.range (brentU M) ≤ subP1 M (S4BedingterAusschluss.Jspace M)

-- T-15 · L3a
theorem moving_brent_bound (hm : Moves alg M) (hs : Scaled M) :
    (finrank (RatFunc k) (LinearMap.range (brentU M)) : ℤ) ≤ 2 * g M + 3 * d M ∧
    (finrank (RatFunc k) (LinearMap.range ((onSet (Om M)).comp (brentU M))) : ℤ) ≤
      2 * g M + 3 * d M

-- T-16 · L3b
theorem moving_direction_bound (hm : Moves alg M) (hs : Scaled M)
    (l : Fin 2 → RatFunc k) :
    (epsilon M l : ℤ) ≤ g M + 2 * d M

-- T-17 · L4 auf J³₀
theorem moving_second_brent_range (hm : Moves alg M) (hs : Scaled M)
    (hTwo : (2 : RatFunc k) ≠ 0) :
    (LinearMap.ker (brentU M)).map (brentQ M) ≤
      LinearMap.range (brentU M) ⊓ R328.Usp M

-- T-18 · L4 auf H_λ
theorem moving_second_direction_range (hm : Moves alg M) (hs : Scaled M)
    (hTwo : (2 : RatFunc k) ≠ 0) (l : Fin 2 → k) :
    (LinearMap.ker (directionalU M (liftDirection l))).map
        (directionalW M (liftDirection l)) ≤
      LinearMap.range (directionalU M (liftDirection l)) ⊓ R328.Usp M
```

T-14 benutzt `Slope.moving_frame_coordinates` zur Darstellung von `jᵢ = q_z ξᵢ`. Die unskalierte Relation ist `R(X) = ∑ᵢ (Aᵢ + X Bᵢ)(q − X p) ξᵢ`. Ihre Jets bei `z` sind `0`, `−A₀(z) u(j)` und `−2 A₀(z) Q(j)`. Die totale Ableitung von `R(z) = 0` liefert nach Division durch `A₀(z)` den Ausdruck für `u(j)` in `S`. Die Koeffizientenableitung ist die Derivation aus Paket A. Auf `ker u` ist das punktierte Tripel wieder eine Syzygie. Die totale Ableitung des ersten Jets gibt `2 Q(j) = −u(j̇)`. T-08 liefert den Träger in `Ω` und Zugehörigkeit zu `K′`.

Für T-15 wird `P(b₀ u(j)) = ∑ᵢ P(cᵢ κ(jᵢ))` aus den Brent-Gruppen und `brent_G_formula` hergeleitet. Paket D beschränkt die Summe der beiden Projektionsbilder durch `2(g+d)`. T-14 und T-05 begrenzen die nicht projizierte Restdimension durch `d`. Die Projektion auf `Ω` erhöht den Rang nicht. Für T-16 treten T-13 und T-07 an die Stelle des gemeinsamen Projektionsbudgets.

T-18 verwendet das gerichtete Relationspolynom `A₀(X) q_X η − A_λ(X) q_X ξ`. Seine Jets bei `z` sind `0`, `−A₀(z) u_λ(h)` und `−2 A₀(z) w_λ(h)`. Der konstant eingebettete Binder `l` stellt sicher, dass seine Koeffizienten bei der Derivation nach `z` fest bleiben. Die erste totale Ableitung auf dem Kern liefert `q_z ξ̇ ∈ HLambda M (liftDirection l)`. Die zweite liefert `2 w_λ(h) = −u_λ(q_z ξ̇)`. T-10 liefert wieder den Träger. T-17 allein würde nur Zugehörigkeit zum größeren Bild von `brentU` geben. T-14 bis T-16 benötigen keine Charakteristikannahme.

## Paket 3 · Richtung und Ranghaushalt

Das Modul importiert `SlopeBrentMoving`. Die folgende nichtberechenbare Sektion bindet `{K : Type u} [Field K] {m r : ℕ} (M : BilinearAlgorithm K 3 2 m r)` mit `V = Fin r → K` in `YangBounds.Slope.Brent`. `HE` liegt im Umgebungsraum und `LinearMap.ker (psi M)` in `f0N M`.

```lean
noncomputable def psi : S8.f0N M →ₗ[K] V :=
  (onSet (Om M)).comp
    (R328.piN M + (LinearMap.mulLeft K (bVec M 0)).comp (S8.f0N M).subtype)

def HE : Submodule K V := (LinearMap.ker (psi M)).map (S8.f0N M).subtype

def bE : ℕ := finrank K (LinearMap.range (psi M))

def directionalOnH (l : Fin 2 → K) : S8.f0N M →ₗ[K] V × V :=
  (directionalF M l).comp (Submodule.inclusion (f0N_le_HLambda M l))

def uOnHE (l : Fin 2 → K) : LinearMap.ker (psi M) →ₗ[K] V :=
  ((directionalU M l).comp (Submodule.inclusion (f0N_le_HLambda M l))).domRestrict
    (LinearMap.ker (psi M))

def rE (l : Fin 2 → K) : ℕ := finrank K (LinearMap.range (uOnHE M l))

def EE : Submodule K V :=
  LinearMap.range (uOnHE M ![1, 0]) ⊔ LinearMap.range (uOnHE M ![0, 1])

def DirectionGood (l : Fin 2 → K) : Prop :=
  (∀ t ∈ Om M, cLam M l t ≠ 0) ∧ rE M ![1, 0] ≤ rE M l ∧
    rE M ![0, 1] ≤ rE M l

def koszulPair : (↥(V0 M ⊓ HE M) × ↥(V0 M ⊓ HE M)) →ₗ[K] V :=
  (((LinearMap.mulLeft K (cVec M 1)).comp (V0 M ⊓ HE M).subtype).comp
      (LinearMap.fst K _ _)) +
    (((LinearMap.mulLeft K (cVec M 2)).comp (V0 M ⊓ HE M).subtype).comp
      (LinearMap.snd K _ _))
```

T-19 hat eigene Binder und braucht kein `M`. T-20 verwendet zwei Körper, wobei `K` der konstante Körper ist. In T-21 bis T-26 gelten wieder die Binder der Sektion.

```lean
-- T-19 · Konstante Spezialisierung eines Rangs zweier linearer Abbildungen
theorem exists_rank_pencil_parameter {k F A B : Type u} [Field k] [Infinite k] [Field F]
    [Algebra k F] [AddCommGroup A] [Module F A] [FiniteDimensional F A]
    [AddCommGroup B] [Module F B] [FiniteDimensional F B]
    (f g : A →ₗ[F] B) (ps : Finset (Polynomial F)) (hps : ∀ p ∈ ps, p ≠ 0) :
    ∃ t : k, (∀ p ∈ ps, p.eval (algebraMap k F t) ≠ 0) ∧
      finrank F (LinearMap.range f) ≤
        finrank F (LinearMap.range (f + (algebraMap k F t) • g)) ∧
      finrank F (LinearMap.range g) ≤
        finrank F (LinearMap.range (f + (algebraMap k F t) • g))

-- T-20 · Gemeinsame Wahl der Richtung
theorem exists_good_direction {k F : Type u} [Field k] [Infinite k] [Field F] [Algebra k F]
    {m r : ℕ} (N : BilinearAlgorithm F 3 2 m r) (hs : Scaled N) :
    ∃ t : k, DirectionGood N ![1, algebraMap k F t]

-- T-21 · L5, Gleichheit
theorem rank_directional_H_eq (hs : Scaled M) (l : Fin 2 → K)
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    bE M + rE M l = finrank K (LinearMap.range (directionalOnH M l))

-- T-22 · L5, Schranke
theorem rank_directional_H_le (l : Fin 2 → K)
    (hsecond : (LinearMap.ker (directionalU M l)).map (directionalW M l) ≤
      LinearMap.range (directionalU M l) ⊓ R328.Usp M) :
    finrank K (LinearMap.range (directionalOnH M l)) ≤ 2 * epsilon M l

-- T-23 · E_e
theorem rank_error_on_HE (hs : Scaled M)
    (hbrent : LinearMap.range (brentU M) ≤ subP1 M (S4BedingterAusschluss.Jspace M))
    (l : Fin 2 → K) (hgood : DirectionGood M l) :
    EE M ≤ subP1 M (S4BedingterAusschluss.Jspace M) ⊓ L0 M ∧
      (finrank K (EE M) : ℤ) ≤ min (d M) (2 * (rE M l : ℤ))

-- T-24 · Zwei unabhängige Koszul-Kopien
theorem koszul_pair_inj : Function.Injective (koszulPair M)

-- T-25 · L6
theorem koszul_error_bound (hs : Scaled M) :
    2 * finrank K ↥(V0 M ⊓ HE M) ≤ bE M + finrank K (EE M)

-- T-26 · L7
theorem slope_error_budget (hs : Scaled M) (l : Fin 2 → K)
    (hbudget : bE M + rE M l ≤ 2 * epsilon M l)
    (hEE : (finrank K (EE M) : ℤ) ≤ min (d M) (2 * (rE M l : ℤ)))
    (hdir : (epsilon M l : ℤ) ≤ g M + 2 * d M) :
    finrank K (V0 M) ≤ 3 * epsilon M l ∧
      (3 * (epsilon M l : ℤ)) ≤ 3 * g M + 6 * d M
```

T-19 kann quadratische Testmatrizen über die Bilder von `f` und `g` verwenden. Für `range f` spaltet man `f.rangeRestrict` mit `LinearMap.exists_rightInverse_of_surjective` und die Bildinklusion mit `LinearMap.exists_leftInverse_of_injective`. Die Kompression von `f + X g` auf `range f` hat die Form `1 + X A`. Ihre Determinante hat konstanten Term eins. Analog ergibt die Kompression auf `range g` die Form `B + X 1`. Ihre Determinante ist das monische charakteristische Polynom von `−B`. Bei Nichtnullheit der Determinante hat das Büschel mindestens den Rang des jeweiligen Bildes. Die beiden Determinantenpolynome kommen zu `ps`. Endlich viele Nullstellen können das injektive Bild des unendlichen Körpers `k` nicht ausschöpfen. T-20 nimmt zusätzlich die Polynome `c₁(t) + X c₂(t)` für `t ∈ Ω`. Sie sind nach `scaled_basics_gen` nichtnull. Die Linearität der Richtungsformel auf dem festen Kern von `psi` identifiziert das Büschel mit `uOnHE`. Dazu T-12 auf `H` anwenden und die Linearität von `π` in `ℓ_λ h` nutzen.

T-21 vergleicht den Kern des Fehlerpaares auf `H` mit dem Kern von `uOnHE` über D2*. T-22 projiziert das Bild des Paares auf seine erste Komponente. Der Kern dieser Projektion entspricht dem zweiten Fehler auf dem Kern des ersten. T-23 nutzt T-09 und D2* auf `HE` sowie T-05. Für T-24 führt eine Nullrelation beider Kopien zum Tripel `(-a₁h₁-a₂h₂,h₁,h₂)` in `J³₀`, auf dem `Theta` nach `decomp_gen` injektiv ist. Für T-25 liegen die beiden Kopien nach Projektion auf `Ω` in `(onSet Ω)(EE) + range psi`. Die Projektion bleibt auf den Kopien injektiv, da `cᵢ|Y = 0`. T-26 benutzt Rang-Nullität von `psi` eingeschränkt auf `V₀`, also `s ≤ dim(V₀ ∩ HE) + bE`, und kombiniert T-25 mit den drei Bindern.

## Paket 4 · Länge und Rang

`SlopeBrentBound` importiert `SlopeBrentDirection`, die bytegleiche `SlopeDimensionsIntegrated.lean` als `YangBounds.SlopeDimensions` und `FamFrame`. Die Köpfe stehen in `YangBounds.Slope.Brent`. T-27 und T-28 binden `{K : Type u} [Field K] {m r : ℕ} (M : BilinearAlgorithm K 3 2 m r)`.

```lean
-- T-27 · S1
theorem slope_arithmetic_one (hs : Scaled M) (hbudget : s M ≤ 3 * g M + 6 * d M) :
    3 * (m : ℤ) + 15 * e M + 5 * hStar M ≤ 8 * x M + 5 * g M + 15 * d M

-- T-28 · S2
theorem slope_arithmetic_two (hs : Scaled M)
    (hS1 : 3 * (m : ℤ) + 15 * e M + 5 * hStar M ≤ 8 * x M + 5 * g M + 15 * d M) :
    6 * (m : ℤ) + 15 * v M + 60 * e M + 25 * hStar M + 5 * g M ≤ 31 * x M

-- T-29 · Skalierte Verfahren über dem konstanten Körper
theorem scaled_brent_length_bound {k : Type u} [Field k] [Infinite k] {m r : ℕ}
    (alg : BilinearAlgorithm k 3 2 m r) (hs : Scaled alg) (hTwo : (2 : k) ≠ 0) :
    150 * m ≤ 31 * r

-- T-30 · Beliebige Verfahren über dem Ausgangskörper
theorem brent_algorithm_length_bound (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0)
    {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) :
    150 * m ≤ 31 * r

-- T-31 · Rang in YangBounds
theorem brent_rank_lower_bound (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) (m : ℕ) :
    150 * m ≤ 31 * YangBounds.tensorRank K 3 2 m
```

T-27 setzt das Fehlerbudget in DIM2 ein. T-28 verdoppelt S1 und verwendet DIM1. Beide wirken ausschließlich in `ℤ`. T-29 erzeugt mit S-05 den bewegten Rahmen, transportiert `hTwo` per Injektivität und wählt über T-20 `T : k`. Für dieselbe eingebettete Richtung laufen T-16, T-18 und T-21 bis T-26. T-28, S-08 und `x = 5r − 24m` geben `6m ≤ 31x` und damit die Längenschranke in `ℕ`. T-30 verwendet `infinite_ratFunc`, `BilinearAlgorithm.baseChange`, `YangN3Teil2.removeZeroAlpha` und `Fam.frame_gen` wie Paket F. Die Längenmonotonie geht von dem gekürzten Verfahren zurück zum Ausgangsverfahren. T-31 wendet T-30 auf `YangBounds.tensorRank_attained` an.

T-32 steht in `MatMulRank.SolutionBrentSlope`. Das Modul importiert `MatMulRank.Definitions`, `MatMulRank.Solution` und `YangBounds.SlopeBrentBound`. Der Übergang lautet `rw [MatMulRank.tensorRank_eq_yangBounds]`, gefolgt von T-31. T-33 steht unter demselben Namen in der separaten `MatMulRank.ChallengeBrentSlope` mit den Importen aus `paket-f/ChallengeSlope.lean`. Beide Köpfe lauten im Namensraum `MatMulRank` mit `universe u`:

```lean
-- T-32 und T-33 · Öffentlicher Lösungs- und Challenge-Satzkopf
theorem rank_three_two_brent_slope_lower_bound (K : Type u) [Field K]
    (hTwo : (2 : K) ≠ 0) (m : ℕ) :
    150 * m ≤ 31 * tensorRank K 3 2 m
```

T-33 verwendet den Block zwischen den beiden Markierungen `BEGIN SHARED DEFINITIONS` und `END SHARED DEFINITIONS` einschließlich der Markierungen bytegleich aus [ChallengeSlope.lean](../../steigung-bauplan/paket-f/ChallengeSlope.lean). Der künftige separate Challenge-Satzplatz trägt ein `sorry`. Für die Lösung ist der Beweis T-32 vorgesehen. Beide Module wie in PR 370 getrennt laden, den `#check`-Satztyp und den Definitionsblock vergleichen und beide `#print axioms`-Ausgaben protokollieren.
