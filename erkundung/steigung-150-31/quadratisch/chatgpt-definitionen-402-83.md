Außerhalb der Stufen, ungeprüft, kein Status.

# Definitionsabgleich der Kette zur Steigung 402/83

**übernommen (Quelle)** — Auftrag `erkundung/steigung-150-31/auftrag-chatgpt-definitionen-402-83.md`; Repository `Justus42/matmul-rank-n2m`, Zweig `main`, Lesung am 06.12.2026. Gegenstand ist die in Paket 17 benutzte Definitionskette, nicht die Neuprüfung sämtlicher Bestandssätze. Die Datei enthält ausschließlich die Ergebnisse dieser Lesung; keine Änderung am Repository, kein Lean-Lauf.

**hergeleitet (Prosa)** — Ergebnis: Die fünf Kontrollpunkte tragen im angegebenen Lesebereich. Die wesentliche formale Abweichung ist die Beschränkung von `psi` auf H statt auf ganz J. Diese Beschränkung ist für R43 und die Steigung unschädlich: Alle tatsächlich eingesetzten Argumente der Abbildung liegen in H. `GoodDirection` garantiert nicht mehr, als die beiden benötigten Rangdominanzbedingungen auf festen Definitionsbereichen und die Nichtnullheit von c_λ auf Ω. Das genügt. Die Größe ν wird dagegen ausdrücklich auf dem größeren Definitionsbereich H_λ berechnet. Die fünf Defekte sind genau die ganzzahligen Größen des Bauplans und ihre Nichtnegativität verlangt nur SC. Die Rangbrücke verwendet keinen Gleichheitsschluss für den Rang nach Körpererweiterung.

**offen** — Die Prüfung ist eine Quelltextlesung, keine erneute Kernel-, Comparator- oder transitive Axiomenprüfung. Die Blob-SHAs stehen in §7. Ein einheitlicher Commit-SHA wurde nicht separat abgefragt. Für die optionalen Berichte in Paket 1 und Paket 3 ergaben die Namensversuche keine Datei; siehe §7. Die materiellen Definitionen dieser Pakete wurden direkt gelesen.

## 0. Konventionen und Zuordnung der Module

**übernommen (Quelle)** — `bericht-14.md`, Z. 173–197, ordnet die temporär beim Bau erzeugten Module ihren Quellen zu. Insbesondere entspricht `YangBounds.SlopeDimensions` der integrierten Datei `erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean`, nicht einer früheren nichtintegrierten Fassung. `YangBounds.SlopeFrame`, `SlopeErrorSpace`, `SlopeBrentFixed`, `SlopeBrentMoving`, `SlopeQuadratic`, `SlopeRestProfiles` und `SlopeTwentyOne` sind die entsprechend benannten Dateien in der Kopierliste. Die Definitionen g,d stammen aus `SlopeErrorSpace`, während n,s,v,e,hStar,x im integrierten Dimensionsmodul stehen. Diese Zuordnung ist wichtig, weil gleiche Buchstaben in älteren Prosatexten auch andere Objekte bezeichnen.

**hergeleitet (Prosa)** — Im Folgenden bezeichne F den Körper des jeweils betrachteten Verfahrens, V=F^r und die Multiplikation von Elementen von V die koordinatenweise Multiplikation. Die Buchstaben H,W,E,T,EE,B,R,ν werden wie in `chatgpt-gegenlesung-r43.md` §0–1 und `claudecode-606-char2.md`, Z. 9, verwendet. Insbesondere ist W hier V₀, nicht die lineare Ausgabeabbildung `Wmap`; B ist eine Zahl, nicht der gleichnamige Quotientenoperator aus Paket D. Ebenso ist E hier ker ψ und nicht der in Bauplan §5, Z. 169, als E bezeichnete gemeinsame Fehlerbildraum auf D_N. Der κ aus R43 ist eine Quotientendimension, nicht die vektorwertige Funktion `errorKappa` in `SlopeErrorSpace.lean:55`.

## 1. Kontrollpunkt Rahmen

### 1.1 Skalierung und Bewegungsdaten

**übernommen (Quelle)** — `K327Defs.lean:55` (Namespace `YangBounds.K327`):

```lean
def Scaled : Prop := ∀ t, alg.alpha t (unitMatrix 0 0) = 1
```

**hergeleitet (Prosa)** — Nach `S4BedingterAusschluss.lean:256` ist aVec der erste α-Spaltenvektor; `Scaled alg` ist daher exakt a₀=1 an jeder Summandenstelle. Es ist keine Forderung an den Rang der einzelnen α-Matrizen außer der dadurch erzwungenen Nichtnullheit, kein Profilfilter und keine Faserforderung.

**übernommen (Quelle)** — `SlopeFrame.lean:22,45–46,49–55`:

```lean
def z (k : Type u) [Field k] : RatFunc k := RatFunc.X

def shearedA (alg : BilinearAlgorithm k 3 2 m r) (i : Fin 3) : Fin r → F :=
  fun t => Acoeff alg i t + z k * Bcoeff alg i t

structure Moves (alg : BilinearAlgorithm k 3 2 m r)
    (M : BilinearAlgorithm F 3 2 m r) : Prop where
  a0_ne_zero : ∀ t : Fin r, shearedA alg 0 t ≠ 0
  a_eq : ∀ (i : Fin 3) (t : Fin r), aVec M i t = shearedA alg i t / shearedA alg 0 t
  b_eq : ∀ (i : Fin 3) (t : Fin r), bVec M i t = Bcoeff alg i t / shearedA alg 0 t
  p_eq : ∀ (j : Fin m) (t : Fin r), pVec M j t = pCoeff alg j t
  q_eq : ∀ (j : Fin m) (t : Fin r), qVec M j t = qCoeff alg j t - z k * pCoeff alg j t
```

**hergeleitet (Prosa)** — Hier ist F=`RatFunc k` (`SlopeFrame.lean:26`); die vier `*coeff`-Funktionen in Z. 29–42 betten die Einträge des Ausgangsverfahrens über `algebraMap k F` ein. Mit A_i,B_i als dessen α-Spalten und p_j,q_j als dessen β-Zeilen ist Moves also genau die in Bauplan §5, S-05 (Z. 146–148), verlangte Beziehung: a_i=(A_i+zB_i)/(A₀+zB₀), b_i=B_i/(A₀+zB₀), p'_j=p_j und q'_j=q_j−zp_j. Die Nichtnullheit des Nenners gehört zum Vertrag. Moves enthält keine Aussagen über Dimensionsprofile, Faser-Eigenschaften, Fehlerdimensionen oder gute Richtungen. Aus `a_eq` für i=0 und `a0_ne_zero` folgt schon a₀=1; der Konstruktor liefert SC zusätzlich ausdrücklich. M hat denselben Parameter r wie alg. Die Korrektheit des Verfahrens ist durch seinen Typ `BilinearAlgorithm` vorgegeben, nicht durch eine zusätzliche ungenannte Prämisse in Moves.

### 1.2 Herstellung des Rahmens

**übernommen (Quelle)** — `SlopeFrame.lean:142–143`:

```lean
theorem exists_moving_frame (alg : BilinearAlgorithm k 3 2 m r) (hs : Scaled alg) :
    ∃ M : BilinearAlgorithm F 3 2 m r, Scaled M ∧ Moves alg M := by
```

**hergeleitet (Prosa)** — Der umgebende Binder in Z. 24 ist `{k : Type u} [Field k] {m r : ℕ}`. Somit sind auch endliche Körper und Charakteristik 2 erlaubt. Der Körperwechsel nach F erhält zunächst r. Der Basiswechsel benutzt T=[[1,z],[0,1]], T⁻¹=[[1,−z],[0,1]], beide über F; det T=1. In Z. 130–139 wird die Nichtnullheit von A₀+zB₀ aus dem konstanten Glied 1 und der Injektivität der Polynomeinbettung nach F gewonnen. Das ist keine Annahme über eine spezialisierte Auswertung von z. Die Normierung `scaleAlg` und `scale_props` (Z. 191–205) erzeugen die fünf Felder von Moves und SC für dasselbe M. Division erfolgt nur durch den jeweils nachgewiesenen nichtverschwindenden Nenner. Der Bericht in Paket B (Z. 5, 9–27) stimmt damit überein.

**übernommen (Quelle)** — `FamFrame.lean:55–58` (zusätzlich zur Prüfung des Übergangs von beliebigen zu skalierten Verfahren geöffnet):

```lean
theorem frame_gen [Infinite K] {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h0 : ∀ t, alg.alpha t ≠ 0) :
    ∃ alg' : BilinearAlgorithm K 3 2 m r,
      Scaled alg' ∧ YangN3Teil3.SN2 alg' ∧ FiberProp alg' := by
```

**hergeleitet (Prosa)** — `SlopeKappa.lean:357–369` beginnt mit einem beliebigen Verfahren über K, installiert die Unendlichkeitsinstanz auf RatFunc K, verwendet `baseChange`, entfernt Null-α-Summanden und erhält r'≤r. Erst danach wird `Fam.frame_gen` eingesetzt. Die zusätzliche SN2- und FiberProp-Ausgabe wird durch `obtain ⟨scaled, hs, -, -⟩` verworfen. `exists_moving_frame scaled hs` konstruiert über RatFunc (RatFunc K) den endgültigen Rahmen. Dieser zweite transzendente Parameter ist unabhängig von den Koeffizienten des skalierten Ausgangsverfahrens. Die Längenungleichung wird auf diesem einen M der Länge r' angewandt; es werden keine Dimensionen zwischen zwei Rahmen gleichgesetzt. Der einzige zusätzliche Unendlichkeitsbinder in `frame_gen` wird intern hergestellt. Bauplan §4, Z. 124–129, beschreibt genau diese beiden Körperwechsel; sein dortiger Transport von `2 ≠ 0` gehört zur früheren Steigung und wird in Paket 17 nicht benötigt.

**offen** — Die importierten Implementierungen von `baseChange`, `removeZeroAlpha`, `scaleAlg` und den Bestandssätzen zur Rahmenkonstruktion wurden nicht vollständig revidiert. Hier ist die explizite Verbindung ihrer gelieferten Typen und Zeugen geprüft, kein erneuter transitive Abhängigkeitsbeweis.

**hergeleitet (Prosa)** — **Urteil 1: stimmt überein.** Moves/SC sind die verlangten Daten; `exists_moving_frame` benötigt nur SC des Eingangs. Für den Hauptsatz werden die Voraussetzungen intern hergestellt, ohne Charakteristik- oder Profilbedingung. Die Faser-Eigenschaft ist auf dem kritischen Pfad nicht erforderlich.

## 2. Kontrollpunkt Räume und Abbildungen

### 2.1 J, K′, H, W, K″ und J³₀

**übernommen (Quelle)** — `S4BedingterAusschluss.lean:256,259,262,265,268–274,277,359` (Namespace `YangBounds.S4BedingterAusschluss`):

```lean
def aVec (i : Fin 3) : Fin r → K := fun t => alg.alpha t (unitMatrix i 0)
def bVec (i : Fin 3) : Fin r → K := fun t => alg.alpha t (unitMatrix i 1)
def pVec (k : Fin m) : Fin r → K := fun t => alg.beta t (unitMatrix 0 k)
def qVec (k : Fin m) : Fin r → K := fun t => alg.beta t (unitMatrix 1 k)

def Wmap : (Fin r → K) →ₗ[K] Matrix (Fin 3) (Fin m) K where
  toFun v := ∑ t, v t • alg.coeff t
  map_add' v v' := by simp [add_smul, Finset.sum_add_distrib]
  map_smul' c v := by simp [Finset.smul_sum, smul_smul]

def Kprime : Submodule K (Fin r → K) := LinearMap.ker (Wmap alg)
def Jspace : Submodule K (Fin r → K) := Submodule.span K (Set.range (qVec alg))
def cVec (i : Fin 3) : Fin r → K := bVec alg i - aVec alg i * bVec alg 0
```

**hergeleitet (Prosa)** — Damit ist J das Bild der q-Koeffizientenabbildung, K′ der Kern der linearen Ausgabeabbildung (nicht der Kern von ψ), und c_i=b_i−a_ib₀ mit richtigem Vorzeichen. Wegen a₀=1 ist c₀=0. Die in Prosa §0 verwendete Injektivität des c-Paars modulo K′ bezieht sich auf genau dieses K′. Keine andere Ausgabematrix oder ein Quotient wird hier als K′ eingesetzt.

**übernommen (Quelle)** — `S8KppAnwendung.lean:43–45`, `FamDefs.lean:42–48`, `K327Defs.lean:148–150,172–176`:

```lean
def f0N : Submodule K (Fin r → K) :=
  Jspace alg ⊓ (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 1)) ⊓
    (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 2))

def V0 : Submodule K (Fin r → K) :=
  f0N alg ⊓ (f0N alg).comap (LinearMap.mulLeft K (aVec alg 1)) ⊓
    (f0N alg).comap (LinearMap.mulLeft K (aVec alg 2))

def subP1 (X : Submodule K (Fin r → K)) : Submodule K (Fin r → K) :=
  X ⊔ X.map (LinearMap.mulLeft K (aVec alg 1)) ⊔ X.map (LinearMap.mulLeft K (aVec alg 2))

def Kpp : Submodule K (Fin r → K) :=
  Kprime alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (aVec alg 1)) ⊔
    (Kprime alg).map (LinearMap.mulLeft K (aVec alg 2))

def J30 : Submodule K (Fin 3 → Fin r → K) :=
  (⨅ i : Fin 3, (Jspace alg).comap (pr i)) ⊓ LinearMap.ker (syzMap alg)

theorem mem_J30 {j : Fin 3 → Fin r → K} :
    j ∈ J30 alg ↔ (∀ i, j i ∈ Jspace alg) ∧ j 0 + aVec alg 1 * j 1 + aVec alg 2 * j 2 = 0 := by
```

**hergeleitet (Prosa)** — `comap` bedeutet Urbild unter der Multiplikation, nicht Division durch einen Vektor a_i. Die Definition funktioniert auch bei Nullkoordinaten. Also H=f0N={h∈J:a₁h,a₂h∈J}, W=V₀={h∈H:a₁h,a₂h∈H}. S=`subP1 M (Jspace M)`=J+a₁J+a₂J. K″=K′+a₁K′+a₂K′ und J³₀={j∈J³:j₀+a₁j₁+a₂j₂=0}. Diese Räume stimmen mit Bauplan §5, Z. 153–165, und R43-Gegenlesung §0 überein. Insbesondere ist H ein gemeinsamer, von λ unabhängiger Definitionsbereich. `SlopeKappa.lean:46` verwendet die lokale Notation `H` für `S8.f0N` und nicht für H_λ.

### 2.2 Ω, Y und die π-Abbildung

**übernommen (Quelle)** — `K327Defs.lean:86–91,108–115`:

```lean
noncomputable def Yset : Finset (Fin r) :=
  Finset.univ.filter fun t => (coeffMat (alg.alpha t)).rank = 1

noncomputable def Om : Finset (Fin r) :=
  Finset.univ.filter fun t => (coeffMat (alg.alpha t)).rank = 2

def onSet (X : Finset (Fin r)) : (Fin r → K) →ₗ[K] (Fin r → K) where
  toFun v t := if t ∈ X then v t else 0
  map_add' v w := by
    funext t
    by_cases h : t ∈ X <;> simp [h]
  map_smul' c v := by
    funext t
    by_cases h : t ∈ X <;> simp [h]
```

**hergeleitet (Prosa)** — Wegen SC ist die α-Matrix (3×2) an jeder Stelle nicht null; ihr Rang ist daher 1 oder 2. Die Mengen Y und Ω sind disjunkt und partitionieren Fin r. In der skalierten Matrix ist die erste Spalte a mit a₀=1; Rang 1 bedeutet b=b₀a, äquivalent c₁=c₂=0. Somit verschwindet c_i auf Y und auf Ω ist das Paar (c₁,c₂) punktweise nicht gleichzeitig null. `onSet` stellt die Einschränkung mit anschließender Nullfortsetzung ins volle V dar. Das ist die in der R43-Gegenlesung, Z. 33, explizit verlangte Konvention. In `SlopeQuadratic.lean:59–69` wird dieselbe Partition bzw. Nullheit benutzt.

**übernommen (Quelle)** — `Fam3K3.lean:61–71` und `R328Defs.lean:70–71`:

```lean
theorem range_jL : LinearMap.range (jL alg) = Jspace alg :=
  Fintype.range_linearCombination K (qVec alg)

noncomputable def piJ : ↥(Jspace alg) →ₗ[K] (Fin r → K) :=
  (Fintype.linearCombination K (pVec alg)).comp
    ((LinearEquiv.ofInjective (jL alg) (jL_injective alg)).symm.toLinearMap.comp
      (LinearEquiv.ofEq _ _ (range_jL alg).symm).toLinearMap)

theorem piJ_eq (x : ↥(Jspace alg)) (y : Fin m → K) (hy : jv alg y = x) :
    piJ alg x = piv alg y := by

noncomputable def piN : ↥(f0N alg) →ₗ[K] (Fin r → K) :=
  (piJ alg).comp (Submodule.inclusion (famV0_f0N_le_J alg))
```

**hergeleitet (Prosa)** — piJ nimmt das eindeutige q-Urbild (über dem gegebenen Körper) und bildet es mit p ab. Also π(qy)=py. Der Typ von piN ist exakt die Einschränkung von π auf H; es findet keine beliebige Erweiterung auf V und kein Wechsel des Körpers statt. Das entspricht auch dem Koordinatenvertrag in `SlopeFrame.lean:65–70` und Bauplan S-06. Für die weiteren Definitionen darf dasselbe π verwendet werden.

### 2.3 ψ, E, T, EE

**übernommen (Quelle)** — Die tatsächlichen Definitionen von ψ, HE und EE stehen bereits in `SlopeQuadratic.lean:30–52`, nicht erst in Paket 14. Wortlaut (mit den lokalen Notationen H=f0N und V=Fin r→K):

```lean
def psi : H M →ₗ[K] V :=
  (onSet (Om M)).comp (R328.piN M + (LinearMap.mulLeft K (bVec M 0)).comp (H M).subtype)

def HE : Submodule K (H M) := LinearMap.ker (psi M)

def heInAmbient : HE M →ₗ[K] V := (H M).subtype.comp (HE M).subtype

def bE : ℕ := finrank K (LinearMap.range (psi M))

def uOnH (l : Fin 2 → K) : H M →ₗ[K] V :=
  (directionalU M l).comp (Submodule.inclusion (f0N_le_HLambda M l))

def uOnHE (l : Fin 2 → K) : HE M →ₗ[K] V := (uOnH M l).domRestrict (HE M)

def rE (l : Fin 2 → K) : ℕ := finrank K (LinearMap.range (uOnHE M l))

def EE : Submodule K V :=
  LinearMap.range (uOnHE M ![1, 0]) ⊔ LinearMap.range (uOnHE M ![0, 1])
```

**hergeleitet (Prosa)** — `psi` ist h↦(π(h)+b₀h)|Ω, mit Nullfortsetzung auf Y. Das Pluszeichen stimmt mit R43-Gegenlesung Z. 33 und (I) überein. Nicht zu verwechseln mit der anderen κ-Abbildung `errorKappa` aus Paket D, die ein Minuszeichen hat. Lean definiert ψ nur auf H; die Prosa definiert ψ auf J und schränkt anschließend auf H ein. Diese Abweichung betrifft die allgemeine Aussage (14) bei h∈H mit a_i h∈J, aber nicht die Verwendung in Paket 17: Für h∈W und für h∈T liegen sowohl h als auch a_i h in H. Insbesondere ist der stärkere Definitionsbereich der Prosa für den Steigungsweg nicht nötig. `HE` ist der Kern in H, E=H_e=ker(ψ|H); `heInAmbient` ist lediglich die kanonische Einbettung. `EE` ist die Summe der vollen Bilder der beiden u_i auf E, keine Summe von nur Ω- oder Y-Projektionen. `tErr` wird später gesondert auf Ω projiziert.

**übernommen (Quelle)** — `SlopeRestProfiles.lean:44,47,49–50,116–120,161–162,223–224`:

```lean
def V0H : Submodule K (H M) := (V0 M).comap (H M).subtype

def Tsp : Submodule K (H M) := HE M ⊓ V0H M

theorem finrank_V0H : finrank K (V0H M) = finrank K (V0 M) :=
  (Submodule.comapSubtypeEquivOfLe (famV0_V0_le_f0N M)).finrank_eq

def tPair : (Tsp M × Tsp M) →ₗ[K] V :=
  (LinearMap.mulLeft K (cVec M 1)).comp
      ((H M).subtype.comp ((Tsp M).subtype.comp (LinearMap.fst K (Tsp M) (Tsp M)))) +
    (LinearMap.mulLeft K (cVec M 2)).comp
      ((H M).subtype.comp ((Tsp M).subtype.comp (LinearMap.snd K (Tsp M) (Tsp M))))

def tErr : Submodule K V :=
  ((Tsp M).map (uOnH M (direction 0)) ⊔ (Tsp M).map (uOnH M (direction 1))).map (onSet (Om M))

def tErrY (i : Fin 2) : Tsp M →ₗ[K] V :=
  (onSet (Yset M)).comp ((uOnH M (direction i)).comp (Tsp M).subtype)
```

**hergeleitet (Prosa)** — `V0H` ist W in der Darstellung als Unterraum von H. Die Finrank-Gleichheit ist ausdrücklich vorhanden. `Tsp` ist E∩W in dieser Darstellung, also derselbe Raum mit denselben Dimensionen; `tPair` schickt das erste Paarargument über c₁, das zweite über c₂ in V. Die Inklusionen durch zwei Subtypen verändern keine Koordinate. `tErr` erfasst Ω-Projektionen der u_i(T), `tErrY` die Y-Projektion je einer Abbildung auf T. Beide bleiben von EE als vollem Fehlerraum unterschieden.

**übernommen (Quelle)** — `SlopeKappa.lean:51,54–55,58,65–66`:

```lean
def CT : Submodule K V := LinearMap.range (tPair M)

theorem finrank_CT (hs : Scaled M) : finrank K (CT M) = 2 * finrank K (Tsp M) :=
  finrank_range_tPair M hs

def kappa : ℕ := finrank K ((LinearMap.range (psi M)).map (CT M).mkQ)

theorem kappa_add_two_T_le (hs : Scaled M) :
    kappa M + 2 * finrank K (Tsp M) ≤ bE M + finrank K (EE M) := by
```

**hergeleitet (Prosa)** — C_T=c₁T+c₂T und κ ist die Dimension des Bildes von ψ(H) in V/C_T. Dieses Bild ist kanonisch (ψ(H)+C_T)/C_T; ein Einschluss ψ(H)⊆C_T wird nicht vorausgesetzt. Die Gleichung dim C_T=2t macht die Lean-Definition gleich der Prosafassung dim(ψ(H)+C_T)−2t. Wegen des echten Quotientenbildes ist κ≥0 automatisch. Für die Schranke mit EE gilt: `tErr` ist ein Bild der Summe u₁(T)+u₂(T), die in EE enthalten ist; folglich dim tErr≤dim EE. Damit ist die durch Paket 17 eingesetzte Budgetgröße dieselbe wie in der Prosa, nicht eine stillschweigend verkleinerte Fehlerdimension.

### 2.4 Anwendbarkeit der Lift- und c-Paar-Rechnung

**übernommen (Quelle)** — `SlopeTwentyOne.lean:117–119,124,129–130,150–151`:

```lean
theorem psi_liftH_eq (hs : Scaled M) (l : Fin 2 → K) (h : H M) (hv : (h : V) ∈ V0 M) :
    psi M (liftH M l h hv) =
      lVec M l * psi M h + onSet (Om M) (uOnH M l h) - cLam M l * (h : V) := by

theorem uOnH_mem_Kprime (hs : Scaled M) (l : Fin 2 → K) (h : H M) : uOnH M l h ∈ Kprime M :=

theorem onSet_Om_of_Y_zero (hs : Scaled M) {w : V} (hY : onSet (Yset M) w = 0) :
    w ∈ KOn (Om M) ∧ onSet (Om M) w = w := by

theorem c_comb_Kprime (hs : Scaled M) {h₁ h₂ : V} (hh₁ : h₁ ∈ H M) (hh₂ : h₂ ∈ H M)
    (hK : cVec M 1 * h₁ + cVec M 2 * h₂ ∈ Kprime M) : h₁ = 0 ∧ h₂ = 0 := by
```

**hergeleitet (Prosa)** — Genau die nötige Beschränkung hv∈V₀ steht in der Liftformel. Auf dem gemeinsamen Kern der sieben Bedingungen in R43 gehören die Klammern x′−a₁x+h und y′−a₁y zu H, da x,y,x′,y′∈T⊆W und h∈W. Die Y-Bedingung macht die Ω-Projektion des Fehlers gleich dem ganzen Fehler in K′. Der Kopf `c_comb_Kprime` liefert dann beide Klammern null, nicht bloß eine schwächere Injektivität auf T. Die weitere Liftrechnung mit y∈T und analog x∈T ist ebenfalls typgerecht. Somit betrifft die eingeschränkte ψ-Definition keinen benötigten Schritt. Die beiden Richtungen `direction 0` und `direction 1` entsprechen i=1 und i=2 der Prosa.

**hergeleitet (Prosa)** — **Urteil 2: stimmt mit unschädlicher Abweichung überein.** ψ hat in Lean den kleineren Definitionsbereich H; T/E werden als Unterräume von H dargestellt. Alle eingesetzten Räume, Werte, Dimensionen und Abbildungen entsprechen nach kanonischer Einbettung der Prosa. Die R43-Rechnung benötigt ψ auf J\H nicht. In einem späteren Satz, der (14) für beliebiges h∈H ohne a_i h∈H verlangt, müsste man dagegen die ψ-Abbildung auf J definieren oder diesen Definitionsbereich ausdrücklich herstellen.

## 3. Kontrollpunkt Defekte und Dimensionsidentitäten

### 3.1 Wörtliche Definitionen

**übernommen (Quelle)** — `SlopeErrorSpace.lean:24,58,61`:

```lean
local notation "S" => subP1 M (Jspace M)

def g : ℤ := (finrank F (Kprime M) : ℤ) - finrank F S

def d : ℤ := (finrank F (Kpp M) : ℤ) - finrank F (Kprime M) - finrank F (J30 M)
```

**übernommen (Quelle)** — `SlopeDimensionsIntegrated.lean:26,29,32,35,38,41,44,47,50,53`:

```lean
def «k′» : ℤ := (finrank F (Kprime M) : ℤ)
def ℓ : ℤ := (finrank F (Kpp M) : ℤ)
def ρ : ℤ := (finrank F (J30 M) : ℤ)
def n : ℤ := (finrank F (f0N M) : ℤ)
def s : ℤ := (finrank F (V0 M) : ℤ)
def v : ℤ := n M - s M
def e : ℤ := 3 * «k′» M - 3 * (m : ℤ) + n M - ℓ M
def hStar : ℤ := ρ M - 3 * n M + s M
def δ : ℤ := ℓ M - 3 * (m : ℤ)
def x (_M : BilinearAlgorithm F 3 2 m r) : ℤ := 5 * (r : ℤ) - 24 * (m : ℤ)
```

**hergeleitet (Prosa)** — Der Abgleich mit der Tabelle in Bauplan §5 (Z. 155–161) ist für jede einzelne Größe exakt: k′=dim K′, ℓ=dim K″, ρ=dim J³₀, n=dim H, s=dim W, v=n−s, g=k′−dim S, d=ℓ−k′−ρ, e=3k′−3m+n−ℓ, h*=ρ−3n+s und x=5r−24m. Insbesondere ist d nicht ℓ−3m (das ist δ), und h* ist nicht die Kernelgröße s. Alle Differenzen finden in ℤ statt; es gibt keine abgeschnittene Subtraktion in ℕ. Das in `SlopeDimensionsIntegrated.lean` nicht erneut definierte g,d stammt aus genau dem importierten `SlopeErrorSpace`-Modul der Kopierliste. Auch der Bericht F dokumentiert die Integration dieser Definitionen (Z. 58–73).

### 3.2 DIM1 und DIM2

**übernommen (Quelle)** — `SlopeDimensionsIntegrated.lean:56–62`:

```lean
theorem slope_dimension_identities (hs : Scaled M) :
    x M = v M + g M + 2 * d M + 2 * e M + hStar M ∧
      5 * s M = 3 * (m : ℤ) - 8 * x M + 10 * g M + 15 * d M + 15 * e M + 5 * hStar M := by
  have hKprime := decomp_finrank_Kprime M
  have hSyzygy := (syzygy_dimension M hs).2
  simp only [x, v, g, d, e, hStar, «k′», ℓ, ρ, n, s]
  constructor <;> omega
```

**hergeleitet (Prosa)** — Die beiden Konjunkte sind wortgleich zu den verlangten DIM1/DIM2 nach Übersetzung der Notation. Zur unabhängigen algebraischen Kontrolle: Aus k′=r−3m und ρ+dim S=3m folgt ρ=6m−r+g. Ferner ℓ=k′+ρ+d=3m+g+d, also n=ℓ−3k′+3m+e=15m−3r+g+d+e. Setzt man dies in h*=ρ−3n+s ein, so folgt s=h*+39m−8r+2g+3d+3e. Mit x=5r−24m ergibt sich 5s=3m−8x+10g+15d+15e+5h*. Schließlich v=n−s=5r−24m−g−2d−2e−h*, also DIM1. Die Vorzeichen und Koeffizienten stimmen. Die zwei benutzten Dimensionsgrundlagen entsprechen Bauplan S-07/S-09; sie werden in der Lean-Datei ausdrücklich als Hilfssätze aufgerufen. Es tritt keine Richtung λ auf und kein Körperwechsel innerhalb dieser Gleichungen.

### 3.3 Nichtnegativität

**übernommen (Quelle)** — `SlopeDimensionsIntegrated.lean:65–66`:

```lean
theorem koszul_defects_nonneg (hs : Scaled M) :
    0 ≤ v M ∧ 0 ≤ g M ∧ 0 ≤ d M ∧ 0 ≤ e M ∧ 0 ≤ hStar M := by
```

**hergeleitet (Prosa)** — Der umgebende Binder in Z. 21 verlangt nur `[Field F]` und ein Verfahren `M`; im Satzkopf kommt allein SC hinzu. Die fünf Beweiszweige in Z. 67–90 entsprechen den mathematischen Bedeutungen: v≥0 aus V₀⊆H; g≥0 aus S⊆K′ (`syzygy_dimension`); d≥0 aus dem dritten Konjunkt von `k1 M hs`; e≥0 aus `S8.kpp_dim_bound_alg M hs` (der Satzkopf in `S8KppAnwendung.lean:83–84` lautet `finrank K (Kpp alg) + 3 * m ≤ 3 * finrank K (Kprime alg) + finrank K (f0N alg)`); h*≥0 durch Rang-Nullität auf H³, Bild der Koszulabbildung in J³₀ und die Schranke dim ker≤s. Tatsächlich genügt die letzte Ungleichung, denn 3n=dim Bild+dim Kern≤ρ+s. Es braucht keine Gleichheit der Kerndimension und insbesondere keine Division durch 2. Die Prosa S-08 verlangt dieselbe Inklusions- und Kernkette.

**hergeleitet (Prosa)** — Für s,n sind Nichtnegativität als Dimensionszahlen und für B,R,ν,t,κ die Darstellung in ℕ ausreichend. x≥0 folgt aus DIM1 und den fünf Defekten. Die Eliminierung verwendet die gleichen g,d,e,h*,v auf dem einen bewegten M. Der Aufruf `koszul_defects_nonneg M hs` in `SlopeKappa.lean:342` entnimmt exakt die fünf benötigten Nichtnegativitäten.

**offen** — Die transitiven Beweiskörper von K1, `decomp_finrank_Kprime` und der Koszul-Kernschranke sind nicht erneut vollständig geprüft. Der Kontrollpunkt betrifft hier deren konkrete Verwendung und die im gelesenen Satzkopf tatsächlich sichtbaren Voraussetzungen.

**hergeleitet (Prosa)** — **Urteil 3: stimmt überein.** Definitionen und beide Gleichungen stimmen exakt. Die Nichtnegativitäten folgen im Rahmen der benutzten Bestandssätze unter SC, ohne zusätzliche Charakteristik-, Faser- oder Profilannahme.

## 4. Kontrollpunkt Richtungsgrößen und Existenz der guten Richtung

### 4.1 Die Definitionsbereiche

**übernommen (Quelle)** — `SlopeErrorSpace.lean:27`, `R328Defs.lean:40,43`, `SlopeBrentFixed.lean:269–293`:

```lean
def direction : Fin 2 → Fin 2 → F := ![![1, 0], ![0, 1]]

def lVec (l : Fin 2 → K) : Fin r → K := l 0 • aVec alg 1 + l 1 • aVec alg 2
def cLam (l : Fin 2 → K) : Fin r → K := l 0 • cVec alg 1 + l 1 • cVec alg 2

def HLambda (l : Fin 2 → K) : Submodule K V :=
  J M ⊓ (J M).comap (LinearMap.mulLeft K (lVec M l))

def piBase (l : Fin 2 → K) : HLambda M l →ₗ[K] V :=
  (piJ M).comp (Submodule.inclusion inf_le_left)

def piAlong (l : Fin 2 → K) : HLambda M l →ₗ[K] V :=
  (piJ M).comp (LinearMap.codRestrict (J M)
    ((LinearMap.mulLeft K (lVec M l)).comp (HLambda M l).subtype) (fun h => h.2.2))

def directionalU (l : Fin 2 → K) : HLambda M l →ₗ[K] V :=
  piAlong M l - (LinearMap.mulLeft K (lVec M l)).comp (piBase M l) +
    (LinearMap.mulLeft K (cLam M l)).comp (HLambda M l).subtype

def directionalW (l : Fin 2 → K) : HLambda M l →ₗ[K] V :=
  (LinearMap.mulLeft K (bVec M 0)).comp (piAlong M l) -
    (LinearMap.mulLeft K (lVec M l * bVec M 0 + cLam M l)).comp (piBase M l)

def directionalF (l : Fin 2 → K) : HLambda M l →ₗ[K] V × V :=
  (directionalU M l).prod (directionalW M l)
```

**hergeleitet (Prosa)** — ℓ_λ=λ₁a₁+λ₂a₂ und c_λ=λ₁c₁+λ₂c₂; Lean benutzt die Indizes 0,1 für die beiden Richtungskoeffizienten. H_λ={h∈J:ℓ_λ h∈J}. H⊆H_λ für jede λ, da a₁h,a₂h∈J und J ein Unterraum ist. `directionalU` ist die Prosaabbildung u_λ(h)=π(ℓ_λh)−ℓ_λπ(h)+c_λh; `directionalW` ist w_λ(h)=b₀π(ℓ_λh)−(ℓ_λb₀+c_λ)π(h). Die Paarabbildung `directionalF` hat beide Komponenten auf demselben H_λ. Insbesondere folgt b₀u_λ−w_λ=c_λ(π(h)+b₀h); weil c_λ auf Y verschwindet, ist das c_λψ(h) mit ψ auf J im Sinne der Prosa. Auf H ist dies genau die Lean-ψ. Die Vorzeichen stimmen mit (I). `uOnH` schränkt u_λ auf H ein, `uOnHE` weiter auf E, wie in §2.3 zitiert.

**übernommen (Quelle)** — `SlopeQuadratic.lean:39,49,56–57` und `SlopeBrentMoving.lean:21–23`:

```lean
def bE : ℕ := finrank K (LinearMap.range (psi M))
def rE (l : Fin 2 → K) : ℕ := finrank K (LinearMap.range (uOnHE M l))
def nu (l : Fin 2 → K) : ℕ :=
  finrank K (LinearMap.range ((onSet (Yset M)).comp (directionalU M l)))

def epsilon {K : Type u} [Field K] {m r : ℕ}
    (N : BilinearAlgorithm K 3 2 m r) (l : Fin 2 → K) : ℕ :=
  finrank K (LinearMap.range (directionalU N l))
```

**hergeleitet (Prosa)** — Damit B=rk ψ|H, R=rk u_λ|E, ν=rk((u_λ|Y) auf H_λ), ε=rk(u_λ auf H_λ). Die Nullfortsetzung nach der Y-Restriktion ändert die Dimension nicht. Wichtig: ν ist weder ein Rang auf E noch lediglich auf H; R ist kein projizierter Rang auf Y oder Ω. Daraus folgen unter geeigneter guter Richtung die benötigten Vergleiche, ohne Gleichheit zwischen den Rängen auf H und H_λ zu behaupten. `nu_add_sigma_le` (Paket 14, `SlopeTwentyOne.lean:555–558`) benutzt dieselbe `nu` und σ als Bild der Einschränkung von `directionalW` auf ker `directionalU`, also ebenfalls auf H_λ:

```lean
theorem nu_add_sigma_le (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    (nu M l : ℤ) + finrank F ((LinearMap.ker (directionalU M l)).map (directionalW M l)) ≤
      g M + 2 * d M := by
```

**hergeleitet (Prosa)** — Dieser Satzkopf sowie `SlopeBrentMoving.lean:256–258` (`moving_direction_bound`) verbinden dieselbe Richtungsvariable mit derselben Bewegungsstruktur. Letzterer lautet:

```lean
theorem moving_direction_bound (hm : Moves alg M) (hs : Scaled M)
    (l : Fin 2 → RatFunc k) :
    (epsilon M l : ℤ) ≤ g M + 2 * d M := by
```

**hergeleitet (Prosa)** — Es gibt hier keinen Binder, der λ auf den Konstantenkörper der Bewegung beschränkt. `SlopeKappa.lean:301–313` darf deshalb für das später gewählte λ beide Aussagen zugleich benutzen. Die Paarrangrechnung mit H⊆H_λ gibt B+R≤ε+σ; es wird nicht eine Gleichheit von Paarrängen auf H und H_λ behauptet. Die benötigte Q19-Form B+R≤2g+4d−ν ist damit dimensions- und richtungskonsistent.

### 4.2 Was GoodDirection genau aussagt

**übernommen (Quelle)** — `SlopeQuadratic.lean:580–584,587–588`:

```lean
def GoodDirection (l : Fin 2 → K) : Prop :=
  (∀ t ∈ Om M, cLam M l t ≠ 0) ∧
  (∀ i : Fin 2, rE M (direction i) ≤ rE M l) ∧
  ∀ i : Fin 2, finrank K (LinearMap.range ((onSet (Yset M)).comp (uOnH M (direction i)))) ≤
    finrank K (LinearMap.range ((onSet (Yset M)).comp (uOnH M l)))

theorem rank_EE_le (l : Fin 2 → K) (hgood : GoodDirection M l) :
    finrank K (EE M) ≤ 2 * rE M l := by
```

**hergeleitet (Prosa)** — Die drei Bedingungen sind (i) Nichtnullheit c_λ(ω) für alle ω∈Ω, (ii) Dominanz des Rangbüschels u_λ auf E gegenüber beiden Koordinatenrichtungen, (iii) Dominanz des Y-Rangs des Büschels auf H gegenüber beiden Koordinatenrichtungen. Die letzte Bedingung wird nicht direkt mit `nu M l` formuliert. Wegen H⊆H_λ ist der rechte Rang in (iii) aber ≤ν, wie in `SlopeKappa.lean:146–161` ausdrücklich realisiert. Ebenso sind die Y-Ränge auf T als Einschränkungen auf T⊆H ≤ν. Für C1–C3 wird nur der κ-Rang genutzt; für C4–C7 je der Rang ≤ν. Die Abschätzung dim EE≤2R folgt aus (ii) und der Dimensionsschranke einer Summe von Bildern. Für Q19 genügt (i). Alle Verwendungen entsprechen daher §1.1 der R43-Gegenlesung und §2.3 der Claude-Prosa.

**hergeleitet (Prosa)** — Die Bezeichnung „gute Richtung“ wird in der Prosa teilweise mit generischer Maximalität umschrieben. Lean fordert lediglich Dominanz gegenüber den beiden Koordinatenrichtungen, nicht globale Maximalität über alle λ. Auch wird kein maximaler Rang auf den variierenden H_λ gefordert. Das ist eine formal schwächere, aber für den gesamten Steigungsweg hinreichende Fassung. Es wäre unzulässig, aus GoodDirection allein eine stärkere Aussage für beliebige Richtungen abzuleiten; Paket 17 tut dies nicht.

### 4.3 Existenz einer gemeinsamen Richtung

**übernommen (Quelle)** — `SlopeQuadratic.lean:867–868`:

```lean
theorem exists_good_direction {k : Type u} [Field k] [Infinite k] [Algebra k K] (hs : Scaled M) :
    ∃ t : k, GoodDirection M ![1, algebraMap k K t] := by
```

**hergeleitet (Prosa)** — Der hier lokal gebundene Körper k für den Richtungsparameter ist nicht zwingend der Konstantenkörper der Bewegungsvariable. Der umgebende Rahmenkörper K kann auch selbst als k gewählt werden. In Z. 808–831 wird pro ω∈Ω die Menge der t mit c₁(ω)+t c₂(ω)=0 als endlich erkannt: Falls c₂(ω)=0, ist c₁(ω)≠0; andernfalls gibt es über dem Rahmenkörper höchstens eine Lösung, und die Körpereinbettung ist injektiv. Da Ω endlich ist, sind alle verbotenen Parameter hierfür endlich viele.

**übernommen (Quelle)** — `SlopeQuadratic.lean:838–846`:

```lean
private def pencilRanks (f g : A →ₗ[F] C) (t : F) : Prop :=
  finrank F (LinearMap.range f) ≤ finrank F (LinearMap.range (f + t • g)) ∧
  finrank F (LinearMap.range g) ≤ finrank F (LinearMap.range (f + t • g))

private theorem choose_pencils {k : Type u} [Field k] [Infinite k] [Algebra k F]
    (f g : A →ₗ[F] C) (f' g' : B →ₗ[F] C)
    (Zbad : Set k) (hZ : Zbad.Finite) :
    ∃ t : k, t ∉ Zbad ∧ pencilRanks f g (algebraMap k F t) ∧
      pencilRanks f' g' (algebraMap k F t) := by
```

**hergeleitet (Prosa)** — Die Implementierung bildet die Vereinigung der endlich vielen verbotenen Parameter für Nichtnullheit und beide Büschel (Z. 848–862). In der konkreten Anwendung (Z. 870–892) ist das erste Büschel `uOnHE` auf E, das zweite `onSet Yset ∘ uOnH` auf H. Beides sind feste Definitionsbereiche; kein Rangbüschel auf dem veränderlichen H_λ wird verwendet. Zur mathematischen Erklärung des Endlichkeitsarguments: Ein nichtverschwindender maximaler Minor von f ist der konstante Term eines entsprechenden Minors von f+tg; ein nichtverschwindender maximaler Minor von g ist höchster Koeffizient eines Minors von f+tg. Beide Polynome haben endlich viele Nullstellen. Bei Rang null ist die betreffende Bedingung automatisch. Auch nach Einschränkung auf den eingebetteten unendlichen Körper bleiben die verbotenen Parameter endlich. Die Lean-Kette benutzt `finite_bad_pencil` und die gemeinsame Auswahl, nicht eine unzulässige Annahme zweier unabhängig gewählter Richtungen. Die Formen `uOnHE_pencil` und `uOnH_pencil` verbinden die beiden ausgewählten Büschel mit derselben λ=(1,t).

**übernommen (Quelle)** — `SlopeKappa.lean:337–344`:

```lean
theorem slope_402_83_moving (hm : Moves alg M) (hs : Scaled M) :
    402 * (m : ℤ) ≤ 83 * (r : ℤ) := by
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  have hC1 := weighted_C1 hm hs _ hgood
  obtain ⟨hv, hg, hd, he, hh⟩ := koszul_defects_nonneg M hs
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := rfl
  omega
```

**hergeleitet (Prosa)** — Paket 17 setzt den Parameterkörper k der Richtungswahl gleich F (hier RatFunc des Ausgangskörpers). Deshalb ist die gewählte Richtung über dem bewegten Rahmenkörper definiert und unendlicher Konstantenkörper wird nicht zusätzlich vorausgesetzt. Der Satz `moving_direction_bound` akzeptiert ausdrücklich beliebige Richtungen in F; es entsteht also keine Unvereinbarkeit mit einer konstanten Richtungsvariable in einem Ableitungsargument. Der Richtungsparameter darf eine rationale Funktion sein. `weighted_C1` erhält ein einziges GoodDirection-Zeugnis für dasselbe M. Sämtliche Summanden mit ν,R beziehen sich auf dieses λ.

**hergeleitet (Prosa)** — **Urteil 4: stimmt mit unschädlicher Abweichung überein.** Die Ranggrößen stimmen exakt mit der Prosa. GoodDirection hat die minimal nötigen Dominanzbedingungen statt einer umfassenden Maximalitätsaussage; sie werden simultan hergestellt. Der Unterschied zwischen H und H_λ sowie zwischen Ω- und Y-Einschränkungen ist korrekt abgebildet.

## 5. Kontrollpunkt Rangbrücke

### 5.1 Definitionen der beiden Ränge

**übernommen (Quelle)** — `lean/MatMulRank/Definitions.lean:41–46,53–54`:

```lean
structure BilinearAlgorithm (K : Type u) [Field K] (n l m r : ℕ) where
  alpha : Fin r → (Matrix (Fin n) (Fin l) K →ₗ[K] K)
  beta : Fin r → (Matrix (Fin l) (Fin m) K →ₗ[K] K)
  coeff : Fin r → Matrix (Fin n) (Fin m) K
  correct : ∀ (A : Matrix (Fin n) (Fin l) K) (B : Matrix (Fin l) (Fin m) K),
    A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k

noncomputable def tensorRank (K : Type u) [Field K] (n l m : ℕ) : ℕ :=
  sInf {r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}
```

**übernommen (Quelle)** — `lean/YangBounds/Basic.lean:45–50,99–107,111–118`:

```lean
structure BilinearAlgorithm (K : Type u) [Field K] (n l m r : ℕ) where
  alpha : Fin r → (Matrix (Fin n) (Fin l) K →ₗ[K] K)
  beta : Fin r → (Matrix (Fin l) (Fin m) K →ₗ[K] K)
  coeff : Fin r → Matrix (Fin n) (Fin m) K
  correct : ∀ (A : Matrix (Fin n) (Fin l) K) (B : Matrix (Fin l) (Fin m) K),
    A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k

theorem exists_bilinearAlgorithm (K : Type u) [Field K] (n l m : ℕ) :
    ∃ r, Nonempty (BilinearAlgorithm K n l m r) :=
  ⟨_, ⟨standardAlgorithm K n l m⟩⟩

noncomputable def tensorRank (K : Type u) [Field K] (n l m : ℕ) : ℕ := by
  classical
  exact Nat.find (exists_bilinearAlgorithm K n l m)

theorem tensorRank_attained :
    Nonempty (BilinearAlgorithm K n l m (tensorRank K n l m)) := by
  classical
  exact Nat.find_spec (exists_bilinearAlgorithm K n l m)

theorem tensorRank_le (alg : BilinearAlgorithm K n l m r) : tensorRank K n l m ≤ r := by
  classical
  exact Nat.find_min' (exists_bilinearAlgorithm K n l m) ⟨alg⟩
```

**hergeleitet (Prosa)** — Die öffentlichen und internen Verfahrensstrukturen haben dieselben vier Felder und dieselbe Allquantifizierung über A und B. Die Summe ist die exakte bilineare Matrixmultiplikation, nicht eine Grenzform oder nur eine Gleichheit auf einer Auswahl von Eingaben. Nullsummanden sind erlaubt, was das Minimum nicht verändert. Intern wählt `Nat.find` die kleinste Länge, öffentlich wird das Infimum der nichtleeren Menge derselben Längen verwendet. Das Schulverfahren liefert die Nichtleerheit für beliebige natürliche n,l,m. Insbesondere ist der öffentliche Rang nicht aufgrund einer Konvention für sInf der leeren Menge null. `tensorRank_attained` liefert ein `Nonempty`-Zeugnis für ein Verfahren der Länge R; es ist keine bloße Annäherung an das Minimum. Dass die Zeugen nicht algorithmisch ausgerechnet werden müssen, ist für eine Existenzschranke unproblematisch.

### 5.2 Gleichheit der Definitionen und Anschluss von Paket 17

**übernommen (Quelle)** — `lean/MatMulRank/Solution.lean:37–50,63–76`:

```lean
def BilinearAlgorithm.toYangBounds (alg : BilinearAlgorithm K n l m r) :
    YangBounds.BilinearAlgorithm K n l m r where
  alpha := alg.alpha
  beta := alg.beta
  coeff := alg.coeff
  correct := fun A B => alg.correct A B

def BilinearAlgorithm.ofYangBounds (alg : YangBounds.BilinearAlgorithm K n l m r) :
    BilinearAlgorithm K n l m r where
  alpha := alg.alpha
  beta := alg.beta
  coeff := alg.coeff
  correct := fun A B => alg.correct A B

theorem tensorRank_eq_yangBounds (K : Type u) [Field K] (n l m : ℕ) :
    tensorRank K n l m = YangBounds.tensorRank K n l m := by
  unfold tensorRank
  apply le_antisymm
  · -- `sInf ≤ R`: the project's minimal algorithm is an algorithm of the Challenge.
    obtain ⟨alg⟩ := YangBounds.tensorRank_attained (K := K) (n := n) (l := l) (m := m)
    apply Nat.sInf_le
    rw [Set.mem_ofPred_eq]
    exact ⟨BilinearAlgorithm.ofYangBounds alg⟩
  · -- `R ≤ sInf`: the infimum is attained, and that algorithm is one of the project.
    have hmem := Nat.sInf_mem (tensorRank_set_nonempty K n l m)
    rw [Set.mem_ofPred_eq] at hmem
    obtain ⟨alg⟩ := hmem
    exact YangBounds.tensorRank_le (BilinearAlgorithm.toYangBounds alg)
```

**hergeleitet (Prosa)** — Beide Konversionen erhalten K,n,l,m,r sowie alle Eingabeformen und Ausgabekoeffizienten wörtlich. Richtung öffentlich≤intern: internes Minimalverfahren konvertieren und das Infimum durch seine Länge nach oben beschränken. Richtung intern≤öffentlich: öffentliches Infimum ist ein Element der nichtleeren Längenmenge, dessen Verfahren wird in die interne Struktur konvertiert; `tensorRank_le` liefert die Schranke. Keine Ranggleichheit nach Erweiterung von K und keine Rahmenannahme gehen in diese Gleichheit ein. `tensorRank_set_nonempty` (Z. 55–60) verwendet das interne Minimalverfahren und die Konversion.

**übernommen (Quelle)** — `SlopeKappa.lean:357–358,372–375`:

```lean
theorem slope_402_83_algorithm_length (K : Type u) [Field K] {m r : ℕ}
    (alg : BilinearAlgorithm K 3 2 m r) : 402 * m ≤ 83 * r := by

theorem lower_bound_slope_402_83 (K : Type u) [Field K] (m : ℕ) :
    402 * m ≤ 83 * YangBounds.tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact slope_402_83_algorithm_length K alg
```

**hergeleitet (Prosa)** — Der Existenzzeuge wird hier für den ursprünglichen Körper K entnommen. Die Längenungleichung für beliebige Verfahren wird unmittelbar auf dieses Minimalverfahren angewandt. Die beiden Rangdefinitionen über demselben Körper werden über `tensorRank_eq_yangBounds` identifiziert. Die Rangbrücke verlangt insbesondere nicht R_K=R_F: Für die Schranke genügt der Transport eines K-Verfahrens nach F bei unveränderter oder verkleinerter Länge. Das gilt auch bei m=0 (die Zielungleichung ist dann 0≤83r); kein Ausschluss kleiner m ist in den Köpfen enthalten.

**hergeleitet (Prosa)** — **Urteil 5: stimmt überein.** `tensorRank_eq_yangBounds` ist eine Gleichheit der beiden Rangdefinitionen über demselben Körper; `tensorRank_attained` liefert ein Verfahren genau minimaler Länge. Die Verbindung von Paket 17 zur üblichen Tensorrangdefinition ist nicht nur eine einseitige Abschätzung einer eingeschränkten Algorithmusklasse.

## 6. Schlusskontrolle des Zusammenwirkens

**hergeleitet (Prosa)** — Aus den abgeglichenen Größen kann man die kritische Eliminierung direkt reproduzieren. Mit t=dim T und D_EE=dim EE gelten R43 (s≤t+3κ+4ν), κ+2t≤B+D_EE, s≤t+B, D_EE≤2R und Q19 (B+R≤2g+4d−ν). Multipliziert man R43 mit 1 und ersetzt 3κ durch 3B+3D_EE−6t, erhält man s≤3B+3D_EE−5t+4ν. Wegen t≥s−B folgt 6s≤8B+3D_EE+4ν. Q19 und D_EE≤2R geben 6s≤16g+32d−4ν−2R und damit 3s≤8g+16d−2ν−R. Alle Größen stammen aus demselben M und derselben guten Richtung.

**hergeleitet (Prosa)** — Aus DIM2 folgt 9m=15s+24x−30g−45d−45e−15h*. Einsetzen der fünffachen letzten s-Schranke gibt 9m≤24x+10g+35d−45e−15h*−10ν−5R. Verdoppeln und 2d=x−v−g−2e−h* aus DIM1 einsetzen liefert 18m+35v+15g+160e+65h*+20ν+10R≤83x. Die fünf Defekte sowie ν,R sind nichtnegativ. Somit 18m≤83x=415r−1992m, also 2010m≤415r, äquivalent 402m≤83r. Diese Rechnung benutzt lediglich ganzzahlige Ungleichungen, nicht die Invertierbarkeit von 2 oder 5 im Körper. Das entspricht `SlopeKappa.lean:316–344`. Keine quadratische Zeugenrechnung und kein LP werden benötigt.

**hergeleitet (Prosa)** — Bilanz der Kontrollpunkte:

| Kontrollpunkt | Urteil | Maßgeblicher Befund |
|---|---|---|
| 1 Rahmen | stimmt überein | SC und Moves werden auf einem M hergestellt; keine weitere Voraussetzung im Ziel |
| 2 Räume | stimmt mit Abweichung überein | ψ nur auf H, E/T als Subtypen; für sämtliche verwendeten Lifts ausreichend |
| 3 Defekte | stimmt überein | exakt DIM1/DIM2 über ℤ, Nichtnegativität unter SC |
| 4 Richtungsgrößen | stimmt mit Abweichung überein | Dominanz beider Koordinatenrichtungen statt globaler Maximalität; ν korrekt auf H_λ, eine gemeinsame Richtung |
| 5 Rangbrücke | stimmt überein | identische Verfahrensklassen, beidseitige Ranggleichheit und attained |

**hergeleitet (Prosa)** — Gesamturteil: Die im vorangegangenen Paket-17-Abgleich offen gelassene semantische Zuordnung der importierten Hauptgrößen ist für den Steigungsweg geschlossen. Es wurde keine definitionsbedingte mathematisch störende Abweichung gefunden. Die beiden harmlosen Formabweichungen (ψ auf H und die minimale Definition von GoodDirection) sind bewusst zu erhalten; eine Verallgemeinerung dieser Hilfssätze über ihren tatsächlich angegebenen Bereich hinaus wäre ein separater Auftrag.

## 7. Leseliste und Blob-SHAs

**übernommen (Quelle)** — Die folgenden SHA-Werte sind die vom GitHub-Dateizugriff zurückgegebenen Blob-SHAs, keine Commit-SHAs und keine SHA-256-Prüfsummen. Alle erfolgreichen Abrufe in diesem Auftrag erfolgten auf `main`. Relative Pfade beziehen sich auf die Wurzel von `Justus42/matmul-rank-n2m`. Zur Nachprüfung kann jeder Pfad unter `https://github.com/Justus42/matmul-rank-n2m/blob/main/` geöffnet werden. Zitiert wurden die ursprünglichen Quellzeilen, nicht die temporären Kopien unter `lean/YangBounds/`.

| Gelesene Auftragsdateien / direkte Quellen | Blob-SHA |
|---|---|
| `erkundung/steigung-150-31/auftrag-chatgpt-definitionen-402-83.md` | `15500e2d26c82f92ff3f9f42e87bdfd5760be2e2` |
| `erkundung/steigung-150-31/lean/paket-17/SlopeKappa.lean` | `7ace5421532e1e5f1aae4259e7bc167eeb6d784f` |
| `erkundung/steigung-150-31/lean/paket-17/bericht-17.md` | `d3f016985ddb6132b8c3e88f549e56f378dad25b` |
| `erkundung/steigung-150-31/lean/paket-14/bericht-14.md` | `8b3bd4a58a6f3a1e20d45d980417cfaa5d54ef12` |
| `erkundung/steigung-bauplan/paket-b/SlopeFrame.lean` | `22eee56e09f94bd3941567da84e9a5488e49722a` |
| `erkundung/steigung-bauplan/paket-b/bericht.md` | `7897ae78303665455356f5c3280c6bb21039569a` |
| `erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean` | `3eb9387932ffa7e7ac5c539e7d095b801b163299` |
| `erkundung/steigung-bauplan/paket-f/bericht.md` | `5cf13ed17398fe9c7087d2a34645e3cfdd5b82cd` |
| `erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean` | `2165b2c14d64da0fd743b92f7596aaf9dc4efb45` |
| `erkundung/steigung-bauplan/paket-d/bericht.md` | `b07478bbc5d94589f19ccee3ac08420fe053f407` |
| `erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean` | `91fb39a6a1336c8f1abc8fbb11b3792c2a4ecb83` |
| `erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean` | `de705d8f4c8a53578fccc38023b5bfbc464f8137` |
| `erkundung/steigung-150-31/lean/paket-14/SlopeRestProfiles.lean` | `46980d75d79357f0ff0634b1126dc262906c29b6` |
| `erkundung/steigung-150-31/lean/paket-14/SlopeTwentyOne.lean` | `3f9e721a77b2e6ad43a1bbbf5ada276b982f003c` |
| `lean/MatMulRank/Solution.lean` | `1302b9fa7117f1b4d55b4559cb2d317653adc521` |
| `lean/YangBounds/Basic.lean` | `59fecfd562255cf1c8be7b8c9d6c8660eb384caa` |
| `erkundung/steigung-bauplan/bauplan.md` (§3–5) | `66099284f3a2f8eef9a8a08d4e322d772ab50f0b` |
| `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` (§0–1) | `32570bc384d786af219328bb3ec82314d7c5fb7b` |
| `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` (§0–2) | `f6d3a792981934cba0f227ae0be8dda1a798f5d9` |

**übernommen (Quelle)** — Zusätzlich für die fehlenden Definitionen und deren unmittelbare Modulanschlüsse geöffnete Dateien. Bei den Zwischenmodulen wurden vor allem Importe und relevante Deklarationszeilen gesucht; sie werden der Vollständigkeit halber aufgeführt. Die direkte Quelle `FamFrame.lean` ist auch in Bauplan §4 ausdrücklich als Normierungsbrücke genannt.

| Zusätzliche Datei | Zweck | Blob-SHA |
|---|---|---|
| `lean/YangBounds/FamV0.lean` | V₀⊆H, Importpfad zu V₀ | `7e9d7306da506713f66cf8245e263dc124283ca8` |
| `lean/YangBounds/Fam3K3.lean` | piJ, jL, q-Bild | `0135c062f156e6641d31d24e26633237440e066b` |
| `lean/YangBounds/Fam3J30.lean` | Anschluss J³₀ und Dimensionsgrundlage | `e0e213fcfcf2401eb1420568416234f25e2f6442` |
| `lean/YangBounds/K327Defs.lean` | Scaled, Y, Ω, onSet, Kpp, J30 | `2b3adc4aaf51ba17c2426cb27ec3bc4f485e18ac` |
| `lean/YangBounds/R328D.lean` | Import zur Definition piN | `ebb1ef7d629381c6e64c9b759eb9582cb03f176b` |
| `lean/MatMulRank/Definitions.lean` | öffentliche Rangdefinition | `4d6e3167f22264304f87d393e94587b2b7cbeca2` |
| `lean/YangBounds/FamDefs.lean` | V0, subP1, Import zu f0N | `c852df0af6f1b885f1a001b18c5307d3394ca680` |
| `lean/YangBounds/S4BedingterAusschluss.lean` | a,b,p,q,c, Wmap, Kprime, Jspace | `c2d8604fa75520790aa343dda2b51717c525828b` |
| `lean/YangBounds/R328Defs.lean` | lVec, cLam, piN | `809b792e381d5ea437bf3c058a785d5ee0c122a9` |
| `lean/YangBounds/FamDelta.lean` | Importpfad zu FamDefs | `d363f869c1607f59a82d1d1d4ac1b14786c01863` |
| `lean/YangBounds/K327VectorW.lean` | Importpfad zur Kern-/V₀-Notation | `33f17f467cdc3bbca3e572364e031a4f34732818` |
| `lean/YangBounds/K327APoints.lean` | Importpfad zu Scaled | `36ad4cc003282a33784fa8ee689ad61b96b4a405` |
| `lean/YangBounds/S8KppAnwendung.lean` | Definition H=f0N und e-Budget | `5c56bd6317c16a602cf5bdc474f3a7e9914d4e1b` |
| `lean/YangBounds/FamBasics.lean` | Importpfad zu FamDefs | `a5fda9151d54fd1f142027955bfb13501b3c4331` |
| `lean/YangBounds/FamFrame.lean` | Kopf frame_gen für die Rangbrücke | `e4344bd75df610033fb43b79494f17de00e07ecd` |
| `erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean` | ε, moving_direction_bound, Import aus Paket 3 | `08329518def74955cbf2228b3f7cc8043366f3ef` |

**offen** — Für die Berichte von Paket 1 und 3 wurden je `bericht-1.md` bzw. `bericht-3.md`, `bericht.md` und `bericht-paket-1.md` bzw. `bericht-paket-3.md` versucht; alle Abrufe lieferten 404. Andere Namen oder die vollständige Ordnerliste wurden nicht ermittelt. Es wird deshalb nicht behauptet, dass es dort keinerlei Berichte gibt. Die Tabellen führen nur tatsächlich erfolgreich abgerufene Dateien auf. Die zusätzlich geöffneten Module dienten der Definitionssuche; nicht sämtliche davon enthielten am Ende die gesuchte Deklaration. Die ausdrücklich gesperrten `pruefung-*.md`, LOG.md, STATUS.md und `erkundung/lage-n2m.md` wurden nicht geöffnet. Kein neuer Lean-Lauf; kein eigener Axiom- oder Buildbericht; keine Statusvergabe.
