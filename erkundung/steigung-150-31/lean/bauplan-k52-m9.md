Außerhalb der Stufen, ungeprüft, kein Status.

# Bauplan zu K52 und zur Untergrenze für ⟨3,2,9⟩

**Ziel:** `45 ≤ YangBounds.tensorRank K 3 2 9` unter `(2 : K) ≠ 0`. Kein Obergrenzenbeweis, keine allgemeine neue Steigung, keine Lean-Implementierung in diesem Dokument.

**Bezugsstand:** `main` = `9ea3a25b08febc873efd86f30ec0cf929b34768a`, Merge PR 402 (Kernungleichung und Polynomwachstum). Die Satzköpfe und Definitionen des Bestands sind gegen diesen Stand abgeglichen. Die neuen Köpfe unten sind Entwürfe, nicht elaboriert. Die Nummern T-60 ff. sind die vorgeschlagene Fortsetzung, keine bereits formalisierten Sätze. Die Größenangaben schätzen den Implementierungsaufwand, nicht die mathematische Schwierigkeit.

[Vorlage bauplan-606.md](bauplan-606.md) · [Paket 1](paket-1/SlopeBrentFixed.lean) · [Paket 2](paket-2/SlopeBrentMoving.lean) · [Paket 3](paket-3/SlopeQuadratic.lean) · [Paket 4](paket-4/SlopeQuadraticBound.lean) · [Paket 5: Wachstum](paket-5/SlopeGrowth.lean) · [Paket 5: kleine Ränge](paket-5/SmallRanks.lean) · [K52 und Fallarithmetik](../quadratisch/chatgpt-7-k52.md) · [Audit K52](../quadratisch/pruefung-k52.md) · [K35–K39](../quadratisch/chatgpt-4-kette.md) · [Restfall m=9](../quadratisch/chatgpt-5-m9.md)

## Paket 6a · Quadratisches Wachstum

Vorgeschlagener Importname: `YangBounds.SlopeGrowthTwo` (alternativ Erweiterung von `SlopeGrowth`), Namensraum `YangBounds.Slope.Brent`. Importiere `YangBounds.SlopeGrowth` und `YangBounds.SlopeQuadratic`. Die Vorarbeiten verwenden `S4BedingterAusschluss`, `K327`, `Fam`, `Fam3`, `Module` sowie `S8.f0N`.

### Binder und Notation

Für den bewegten Abschnitt gelten die Binder aus Paket 5:

```lean
universe u
variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}
local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N
local notation "S" => fun M => Fam.subP1 M (J M)
```

`H`, `J`, `S`, `F`, `V` sind lokale Notationen, keine neuen öffentlichen Definitionen. `n M`, `s M`, `v M`, `g M`, `d M`, `e M`, `hStar M`, `x M` haben Typ `ℤ`. `finrank`, `bE`, `rE`, `qY`, `nu`, `epsilon` haben dagegen Typ `ℕ`. `V0 M` und `subP1 M` sind die Definitionen in `Fam`. Die sechs Monome stehen in `quadWeight M` aus Paket 3, in Reihenfolge `00,01,02,11,12,22`. Für diese Sätze ist keine Unendlichkeitsannahme über `k` nötig.

**Bestand aus PR 402:** `alpha_derivative`, `degree_one_independent`, `degree_one_growth`, `positive_s_defect`. `scaled_of_moves`, `prefixSpace`, `maximal_prefix_line` sind in `SlopeGrowth.lean` privat; in einem neuen Modul darf man sie nicht einfach unter ihrem privaten Namen voraussetzen. Entweder ergänze das bestehende Modul oder verwende die unten angegebene kleine lokale Hilfsstruktur. Eine zweite Definition der Defekte ist nicht erforderlich.

### T-60 · K35b, Unabhängigkeit der sechs Monome

```lean
theorem degree_two_independent (hm : Moves alg M)
    (hTwo : (2 : F) ≠ 0) {h : V}
    (hH : h ∈ H M) (h0 : h ≠ 0) :
    LinearIndependent F (fun i : Fin 6 => quadWeight M i * h)
```

**Beweisweg (Prosabeweis).** Schreibe eine angenommene Nullrelation als `h Q(a)=0` mit dem homogenen quadratischen Polynom `Q` mit sechs Koeffizienten; arbeite mit sechs Skalaren, ohne einen Polynomtyp einzuführen. Setze `j_i=h ∂_i Q(a)`; wegen `h∈H` liegen die drei Vektoren in `J`, und die Euler-Identität `Σ a_i j_i=2hQ(a)=0` gibt `j∈J30`. Differenziere an jeder Stelle mit `h(t)≠0` die skalare Gleichung `Q(a(t))=0` mit `exists_parameter_derivation` und `alpha_derivative`; dann gilt `Theta M j = -Σ D(q_ij) • (a_i*a_j*h) ∈ Kprime M`, weil alle sechs Monomprodukte in `S` liegen. Mit T7 (`decomp_gen`) und der Disjunktheit zu `Z` folgt `j=0`; K35a auf `h` macht jede der drei linearen Ableitungen identisch null, und `2≠0` macht auch die drei Diagonalkoeffizienten null.

Zur direkten Umsetzung seien die Koeffizienten `q00,q01,q02,q11,q12,q22`. Die drei Vektoren sind exakt:

```text
j0 = (2*q00) • h + q01 • (a1*h) + q02 • (a2*h)
j1 = q01 • h + (2*q11) • (a1*h) + q12 • (a2*h)
j2 = q02 • h + q12 • (a1*h) + (2*q22) • (a2*h)
```

Beim Ableiten ersetzt `Σ b_i j_i` die Summe `Σ c_i j_i`, da die Euler-Summe null ist. Am einfachsten denselben punktweisen Aufbau wie in `degree_one_independent` verwenden: `Fintype.linearIndependent_iff`, `funext t`, Fallunterscheidung `h t = 0`, `Fin.sum_univ_three` und explizite Sechser-Summe, `linear_combination` bzw. `ring`. Insbesondere dürfen die sechs Koeffizienten in `RatFunc k` liegen und ihre Ableitungen werden mitgeführt. Kein Frobenius-Abstieg, keine Wurzeln, kein allgemeines K35 für Grad D.

**Abhängigkeiten:** PR 402 `alpha_derivative`, K35a; T-02/T-03 bzw. T7 `decomp_gen`; Paket 3 `a_mul_H_mem_J`, `quadWeight`; `aVec_mul_mem_Kprime`, `mem_J30`. **Größe:** mittel. **Größtes Risiko:** korrekte Behandlung der gemischten Monome (ein Faktor zwei nur bei den Diagonalen) und der rationalen Koeffizientenableitungen.

### T-61 · Schnittlemma für zwei unabhängige H-Vektoren

```lean
theorem degree_one_lines_inter_bound (hm : Moves alg M)
    (hTwo : (2 : F) ≠ 0) {h h' : V}
    (hh : h ∈ H M) (hh' : h' ∈ H M)
    (hind : LinearIndependent F ![h, h']) :
    finrank F ↥(subP1 M (Submodule.span F {h}) ⊓
      subP1 M (Submodule.span F {h'})) ≤ 1
```

**Beweisweg (Prosabeweis).** Bei Schnittdimension mindestens zwei wähle zwei unabhängige Schnittvektoren `w_i=h f_i(a)=h' g_i(a)`, wobei `f_i,g_i` homogene Linearformen in drei Variablen sind. Die beiden Paare von Linearformen sind unabhängig, weil die beiden `w_i` unabhängig sind; durch Eliminieren von `h'` folgt `h(f1*g2−f2*g1)(a)=0`. T-60 macht sämtliche sechs Koeffizienten dieser quadratischen Form null, also ist `f1*g2=f2*g1` als formale Identität. Da `f1,f2` unabhängig sind, folgt `g1=c f1`, `g2=c f2` für ein gemeinsames `c`; nun liefert `f1(a)(h−c h')=0` im Raum `J` einen Widerspruch zu K35a und `hind`.

**Empfohlener kleiner Algebra-Helfer:** Statt UFD und `MvPolynomial` genügt ein Lemma für vier lineare Funktionale auf `Fin 3 → F`: Sind `f1,f2` unabhängig und gilt `f1(x)*g2(x)=f2(x)*g1(x)` für jedes `x`, dann existiert ein gemeinsames `c` mit `g1=c•f1`, `g2=c•f2`. Zum Beweis wähle `y` mit `f1(y)=0, f2(y)=1` (Rang zwei); auf `ker f1` verschwindet `g1`, zunächst wo `f2` nicht null ist und sonst durch Addition von `y`. Daraus folgt `g1=c•f1`; analog verschwindet `g2-c•f2` auf dem Komplement von `ker f1`, dann durch Addition eines Vektors mit `f1=1` auch auf dem Kern. Alternativ sind eine Basisergänzung von `f1,f2` und Koeffizientenvergleich im dreivariablen Polynomring korrekt; für diesen Satz ist die elementare Variante wahrscheinlich kürzer. Die Übertragung der sechs verschwindenden Koeffizienten in eine Identität für beliebiges `x` lässt sich mit `ring` ausführen.

**Abhängigkeiten:** T-60, PR 402 K35a, `famV0_f0N_le_J`; `Submodule.mem_span_singleton`, Dimensions-/Basisauswahl. **Größe:** mittel bis groß. **Größtes Risiko:** Übersetzung der Unabhängigkeit der beiden Schnittvektoren in die Unabhängigkeit der Koeffizientenfunktionale und saubere Konstruktion des Dimensionszeugen; nicht bloß eine Aussage über punktweise Werte auf den a-Fasern beweisen.

### T-62 · Wachstumslemma II

```lean
theorem degree_two_growth (hm : Moves alg M)
    (hTwo : (2 : F) ≠ 0) (W : Submodule F V)
    (hW : W ≤ H M) (hWdim : 2 ≤ finrank F W) :
    finrank F W + 3 ≤ finrank F (subP1 M W)
```

**Beweisweg (Prosabeweis).** Wähle den spätestmöglichen Präfixindex `p` mit `dim(W∩prefixSpace p)≥2`; die Restriktion auf die nächste Koordinate senkt die Dimension um höchstens eins, sodass dieser Schnitt genau Dimension zwei hat. Wähle eine Basis `h,h'` dieses Schnitts und setze `T=hP1+h'P1`, wofür K35a und T-61 zusammen `dim T≥5` liefern. Alle Vektoren aus `T` verschwinden vor `p`, deshalb gilt `dim(W∩T)≤2`; gleichzeitig liegt `W+T` in `subP1 M W`. Die Dimensionsformel ergibt `dim WP1 ≥ dim W + dim T − dim(W∩T) ≥ dim W+3`.

Implementierungshinweis: Verallgemeinere den privaten Präfixhelfer aus `SlopeGrowth.lean` auf `prefixNat (p : ℕ)` mit `0≤p≤r`; die Werte bei `0` und `r` sind `⊤` und `⊥`. Dann vermeidet man die Sonderbehandlung des Nachfolgers der letzten `Fin r`-Stelle; Rang-Nullität der Koordinatenauswertung auf `W⊓prefixNat p` gibt den Schritt. Bei Ergänzung im alten Modul kann auch `prefixSpace` direkt verwendet werden. Keine volle Stufenbasistheorie erforderlich.

**Abhängigkeiten:** T-61, K35a, Idee von `degree_one_growth`; `Submodule.finrank_sup_add_finrank_inf_eq`, `Submodule.finrank_mono`. **Größe:** mittel. **Größtes Risiko:** maximaler Präfixindex und exakte Kodimension eins bzw. höchstens eins; die beliebige Wahl zweier Vektoren in W ohne Präfixargument würde den gewünschten Wachstumsgewinn nicht rechtfertigen.

### T-63 · K39b

```lean
theorem large_s_defect (hm : Moves alg M)
    (hTwo : (2 : F) ≠ 0) (hpos : 2 ≤ s M) :
    3 ≤ v M
```

**Beweisweg (Prosabeweis).** Entfalte `s M` und wende T-62 auf `Fam.V0 M` an. `famV0_V0_le_f0N` gibt die notwendige Inklusion in H und `famV0_subP1_le` beschränkt das Produkt `V0 P1` durch H. Nach Umwandlung der Dimensionszahlen in `ℤ` und `v=n−s` folgt die Behauptung durch `omega`.

**Abhängigkeiten:** T-62, `famV0_V0_le_f0N`, `famV0_subP1_le`; dieselbe Schlussstruktur wie `positive_s_defect`. **Größe:** klein. **Größtes Risiko:** Nat/Int-Konversion, insbesondere `s` ist bereits ganzzahlig.

## Paket 6b · Faserstruktur im bewegten Rahmen

Vorgeschlagenes Modul `YangBounds.SlopeFiberK52`, zunächst mit Importen `YangBounds.SlopeQuadraticBound`, `YangBounds.FamFrame`, `YangBounds.R328Fasern`. Die bewegten Binder sind wie in Paket 6a. Der feste Abschnitt hat `{K : Type u} [Field K] {m r : ℕ} (M : BilinearAlgorithm K 3 2 m r)` mit lokalen `V`, `H`, `J`, `S` entsprechend über K.

**Wichtigster Befund zum Lean-Bestand:** Die Faserinklusion ist bereits als L-15 formalisiert. `R328.KOn_Om_le_Kpp` in `lean/YangBounds/R328Fasern.lean` verlangt nur `Scaled`, `FiberProp` und `IsAModule` von `Kpp`, nicht Gleichheit in K2, nicht SN2 und nicht FB. Es fehlt also nur die Gleichheitsfall-Spezialisierung von K1 und der Erhalt von FE unter `Moves`.

### Tatsächliche Definitionen und vorhandene Köpfe

Aus `lean/YangBounds/K327Defs.lean` (Namensraum `YangBounds.K327`):

```lean
-- Auszüge, mit dem impliziten Kontext der Originaldatei
def aPoint (t : Fin r) : Fin 2 → K := ![aVec alg 1 t, aVec alg 2 t]
def FiberProp : Prop :=
  ∀ t t', t ≠ t' → aPoint alg t = aPoint alg t' →
    alg.alpha t = alg.alpha t' ∨
      ((coeffMat (alg.alpha t)).rank = 1 ∧ (coeffMat (alg.alpha t')).rank = 1)
def IsAModule (M : Submodule K (Fin r → K)) : Prop :=
  ∀ x ∈ M, aVec alg 1 * x ∈ M ∧ aVec alg 2 * x ∈ M
```

`fiber alg ξ` ist die Finset-Faser; `chi alg ξ` ist ihr Indikator, `KOn X` der Raum der auf X getragenen Vektoren. `Yset` und `Om` sind die Rang-eins- bzw. Rang-zwei-Stellen. `Fam.frame_gen` in `FamFrame.lean` gibt (über unendlichem Körper, nach Entfernen der Nullformen) einen gleich langen Rahmen mit `Scaled alg' ∧ YangN3Teil3.SN2 alg' ∧ FiberProp alg'`.

Aus `erkundung/steigung-bauplan/paket-b/SlopeFrame.lean` (Namensraum `YangBounds.Slope`):

```lean
structure Moves (alg : BilinearAlgorithm k 3 2 m r)
    (M : BilinearAlgorithm F 3 2 m r) : Prop where
  a0_ne_zero : ∀ t : Fin r, shearedA alg 0 t ≠ 0
  a_eq : ∀ (i : Fin 3) (t : Fin r), aVec M i t = shearedA alg i t / shearedA alg 0 t
  b_eq : ∀ (i : Fin 3) (t : Fin r), bVec M i t = Bcoeff alg i t / shearedA alg 0 t
  p_eq : ∀ (j : Fin m) (t : Fin r), pVec M j t = pCoeff alg j t
  q_eq : ∀ (j : Fin m) (t : Fin r), qVec M j t = qCoeff alg j t - z k * pCoeff alg j t
```

Hier `Acoeff`/`Bcoeff` sind die konstant eingebetteten ursprünglichen `aVec`/`bVec` und `shearedA alg i t=Acoeff alg i t+z k*Bcoeff alg i t`. `exists_moving_frame alg hs` gibt `∃ M, Scaled M ∧ Moves alg M`. Es behauptet bislang nicht FE; dieses Lemma ergänzen, nicht die alte Existenzkonstruktion umbauen.

### T-64 · Gleichheit bewegter a-Punkte impliziert Gleichheit ursprünglicher a-Punkte

```lean
theorem moving_aPoint_eq_imp (hs : Scaled alg) (hm : Moves alg M)
    {t t' : Fin r} (h : aPoint M t = aPoint M t') :
    aPoint alg t = aPoint alg t'
```

**Beweisweg (Prosabeweis).** Für `i=1,2` folgt aus `h` und `hm.a_eq` nach Kreuzmultiplikation die Identität `A_i(z,t) A_0(z,t') = A_i(z,t') A_0(z,t)` in `RatFunc k`. Die Nenner sind nach `hm.a0_ne_zero` nichtnull, und die beiden Seiten sind Bilder von Polynomen vom Grad höchstens zwei. Übertrage die Gleichheit per Injektivität der Polynomeinbettung nach `Polynomial k` und nimm den konstanten Koeffizienten bzw. `Polynomial.eval 0`. Da `Scaled alg` die beiden ursprünglichen `a_0`-Werte auf eins setzt, erhält man die ursprüngliche a-Punktgleichheit.

**Abhängigkeiten:** `Moves.a_eq`, `Moves.a0_ne_zero`, `Acoeff`, `Bcoeff`, `shearedA`, `Scaled`, `aPoint`; keine neue T-Nummer aus den Paketen 1–5. **Größe:** mittel. **Größtes Risiko:** das RatFunc-API für die injektive Abbildung `Polynomial k → RatFunc k`; die genaue Bibliothekslemma-Bezeichnung ist hier nicht geprüft. Nicht `eval 0` auf beliebigen rationalen Funktionen verwenden, sondern erst die Nenner entfernen und auf die Polynomebene wechseln.

### T-65 · Erhalt von FE

```lean
theorem moving_fiberProp (hs : Scaled alg) (hf : FiberProp alg)
    (hsM : Scaled M) (hm : Moves alg M) :
    FiberProp M
```

**Beweisweg (Prosabeweis).** Bei verschiedenen Indizes mit gleichem bewegtem a-Punkt liefert T-64 die ursprüngliche a-Punktgleichheit, also darf `hf` angewandt werden. Im ersten Zweig von FE sind die ursprünglichen Alphaformen gleich; `hm.a_eq` und `hm.b_eq` geben Gleichheit aller sechs Einträge der bewegten Alphaformen, mithin Gleichheit der Formen per Basisextensionalität. Im zweiten Zweig sind beide ursprünglichen Formen Rang eins, das heißt die ursprünglichen `cVec`-Werte für i=1,2 sind null (`Fam.scaled_basics_gen`). Die Minorenformel aus `moving_frame_coordinates` zeigt, dass auch die bewegten `cVec`-Werte null sind; erneut `scaled_basics_gen` liefert Rang eins für beide.

**Abhängigkeiten:** T-64, `Fam.scaled_basics_gen`, `moving_frame_coordinates`, `Moves`-Felder, Basislemma für Linearformen (via `unitMatrix`). **Größe:** mittel. **Größtes Risiko:** Gleichheit der Alphaformen aus Einträgen ableiten, und die Rang-eins-Aussage nicht mit einer unbelegten Rangsatz-Invarianz ersetzen. `SN2` und FB werden weder benötigt noch als unter der Scherung invariant behauptet.

### T-66 · Modulstruktur aus d=0

Fester Abschnitt:

```lean
theorem zero_d_isAModule (hs : Scaled M) (hd : d M = 0) :
    IsAModule M (Kpp M)
```

**Beweisweg (Prosabeweis).** Entfalte `d M` und verwandle die ganzzahlige Gleichheit in `finrank K (Kpp M)=finrank K (Kprime M)+finrank K (J30 M)`. `Fam3.k1 M hs` enthält als letzte Komponente genau die Implikation von dieser Gleichheit auf `IsAModule M (Kpp M)`. Anwenden und schließen; eine erneute Konstruktion von `Kprime⊕Z` ist nicht nötig.

**Abhängigkeiten:** K1 `Fam3.k1` in `Fam3K1.lean`; Definition `d` aus `SlopeDimensions`; T-03 ist eine Teilkomponente des Bestands. **Größe:** klein. **Größtes Risiko:** Gleichheit zwischen Nat- und Int-Dimensionen umformen.

### T-67 · Faserinklusion bei d=0

```lean
theorem zero_d_omega_le_Kpp (hs : Scaled M)
    (hf : FiberProp M) (hd : d M = 0) :
    KOn (Om M) ≤ Kpp M
```

**Beweisweg (Prosabeweis).** Wende `R328.KOn_Om_le_Kpp M hs hf` auf die Modulstruktur aus T-66 an. Dieser vorhandene Satz liefert die Inklusion bereits ohne weitere Gleichheitsannahmen. Die Faserindikatoren, die T8-Zerlegung und die Reinheit der Fasern sind in seiner Beweiskette enthalten, siehe unten.

**Abhängigkeiten:** T-66, L-15 `R328.KOn_Om_le_Kpp`. **Größe:** klein (voraussichtlich Einzeiler). **Größtes Risiko:** den Satz aus `R328Fasern` tatsächlich importieren, statt irrtümlich die stärkeren Hypothesen des benachbarten `dsp_eq_prod` zu übernehmen.

#### Faser-Bausteine: tatsächlich vorhandener Bestand

Die folgenden Sätze liegen im Hauptbaum, nicht bloß in den Erkundungspaketen. Sie sollten nicht neu formalisiert werden.

| Baustein | Datei / Name | Funktion |
| --- | --- | --- |
| K1 | `Fam3K1.lean`: `Fam3.k1` | Bei Gleichheit der Dimensionen Modulstruktur von K″ |
| T8 | `FamBrent.lean`: `Fam.decomp_gen` (erste Komponente) | `Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊤` |
| Faserindikatoren | `K327Defs.lean`: `fiberSet`, `fiberInd`, `fiber`, `chi`, `KOn`, `mem_KOn` | Faser und Trägerraum |
| Faserzerlegung | `fiber_decomposition` (bereits in `R328Fasern.lean` aufgerufen) | Bild der Indikatormultiplikation auf einem Modul ist sein Schnitt mit dem Faserträgerraum |
| L-11 | `R328Fasern.lean`: `R328.fibers_YO` | Reine Y- bzw. Ω-Fasern, identische Alphaformen auf Ω-Fasern |
| Faserüberdeckung | ebenda: `R328.fas_cover` | `KOn T ≤ (Kpp ⊓ KOn T) + b0 (Kpp ⊓ KOn T)` |
| Ω-Faser | ebenda: `R328.fas_Om_eq` | Der volle Faserträgerraum liegt in K″, da b0 konstant ist |
| L-15 | ebenda: `R328.KOn_Om_le_Kpp` | Summe über alle Ω-Koordinaten liefert die gesuchte Inklusion |

Die vorhandene Signatur lautet exakt:

```lean
theorem KOn_Om_le_Kpp {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (hs : Scaled alg) (hf : FiberProp alg)
    (hmod : IsAModule alg (Kpp alg)) :
    KOn (Om alg) ≤ Kpp alg
```

Damit entfallen die früher erwogenen neuen Faserindikatorbeweise, FB, `frame_b0`, die Gleichheit in K2, `dim U=p−g`, `D=U×U` und das alte eindimensionale Fehlerargument K43 für diesen Paketauftrag.

## Paket 6c · K52, verschwindende Fehler

Feste und bewegte Binder wie oben; zusätzlich `open R328 (Dsp Gmap cLam Usp)` beziehungsweise qualifizierte Namen. `onSet` ist der vorhandene Restriktionsoperator mit Nullfortsetzung. Der folgende Beweis benutzt nur d=0, nicht g=0. Er formalisiert bewusst nicht Astras stärkere positive-d-Variante.

### T-68 · Erste Komponente von D liegt in L0

Fester Abschnitt:

```lean
theorem dsp_fst_mem_L0 (hs : Scaled M)
    (hOm : KOn (Om M) ≤ Kpp M)
    {p : V × V} (hp : p ∈ R328.Dsp M) :
    p.1 ∈ L0 M
```

**Beweisweg (Prosabeweis).** Aus der Definition von `Dsp` folgt `p.1,p.2∈Kprime M` und `Gmap M p=b0*p.1−p.2` verschwindet auf Y. Unter SC bilden `Yset` und `Om` eine Partition (`R328.fas_mem_Y_or_Om`), weshalb `Gmap M p∈KOn (Om M)` und somit in K″ liegt. Addiere `p.2∈Kprime≤Kpp` und erhalte `b0*p.1∈Kpp`; zusammen mit `p.1∈Kprime` ist das genau die Definition von `L0`.

**Abhängigkeiten:** T-67 (als späterer Lieferant von `hOm`), `R328.Dsp`, `R328.Gmap`, `K327.mem_KOn`, `R328.fas_mem_Y_or_Om`, T-05-Notation `L0`. **Größe:** klein bis mittel. **Größtes Risiko:** `onSet Y` ist eine Nullfortsetzung im Umgebungsraum, keine Abbildung in einen Subtyp der Y-Indizes; die beiden Bedeutungen nicht vermischen.

### T-69 · Erster Brent-Fehler verschwindet

Bewegter Abschnitt:

```lean
theorem zero_d_brentU (hm : Moves alg M) (hs : Scaled M)
    (hf : FiberProp M) (hd : d M = 0) :
    brentU M = 0
```

**Beweisweg (Prosabeweis).** Für jedes `j : J30 M` liegt das Paar `(brentU M j, brentQ M j)` nach T-08 in Dsp; T-67 und T-68 geben somit `brentU M j∈L0 M`. T-14 liefert gleichzeitig Zugehörigkeit zu `S M`. T-05 macht bei `d=0` die Dimension von `S⊓L0` null und damit diesen Schnitt zum Nullraum; punktweise folgt `brentU M j=0` und per LinearMap-Extensionalität die gewünschte Gleichheit.

**Abhängigkeiten:** T-05 `finrank_S_inf_L0`, T-08 `brent_pair_mem`, T-14 `moving_brent_range`, T-67, T-68. **Größe:** klein. **Größtes Risiko:** `finrank=0` als Submodule-Gleichheit verwenden, nicht nur als Zahlengleichheit.

### T-70 · Zweiter Brent-Fehler verschwindet

```lean
theorem zero_brentU_brentQ (hm : Moves alg M) (hs : Scaled M)
    (hTwo : (2 : F) ≠ 0) (hu : brentU M = 0) :
    brentQ M = 0
```

**Beweisweg (Prosabeweis).** T-17 besagt `(ker brentU).map brentQ ≤ range brentU ⊓ Usp`. Setzt man `hu` ein, wird die linke Seite zum Bild von `brentQ` auf dem ganzen Definitionsraum und die rechte zum Nullraum. Daher ist das Bild null und `brentQ M=0`.

**Abhängigkeiten:** T-17 `moving_second_brent_range`, T-69 als Lieferant der Hypothese. **Größe:** klein. **Größtes Risiko:** Umschreiben von `map ⊤` in `range` und des Kerns der Nullabbildung.

### T-71 · Verschwinden der gerichteten Fehler und der H-Fehlerbudgets

Fester Abschnitt, ohne Bewegtheitsannahme; der Aufrufer liefert beide Nullabbildungen:

```lean
theorem zero_brent_directional (hs : Scaled M)
    (hu : brentU M = 0) (hq : brentQ M = 0)
    (l : Fin 2 → K) :
    directionalU M l = 0 ∧ directionalW M l = 0

theorem zero_brent_quadratic_budgets (hs : Scaled M)
    (hu : brentU M = 0) (hq : brentQ M = 0)
    (l : Fin 2 → K) (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    bE M = 0 ∧ EE M = ⊥ ∧ qY M = 0
```

**T-71a (`zero_brent_directional`), Beweisweg.** T-09 `directional_factor` identifiziert das gerichtete Fehlerpaar auf `HLambda` mit dem negativen globalen Brent-Paar an `directionSyzygy`. Mit `hu` und `hq` wird es für jede Richtung und jeden Eingabevektor null. Projiziere auf die beiden Komponenten des Paares und benutze Extensionalität für die zwei LinearMaps. **Abhängigkeiten:** T-09; **Größe:** klein; **Risiko:** Vorzeichen und Domäne `HLambda M l`.

**T-71b (`zero_brent_quadratic_budgets`), Beweisweg.** Aus T-71a ist `directionalOnH` null; T-43 gibt unter `hnz` die Identität `bE+rE=0` und damit `bE=0` (T-43 verwendet intern T-10 und die Nichtnullheit von `cLam` auf Ω). Weil T-71a für alle Richtungen gilt, verschwinden beide Koordinatenbilder auf HE und folglich deren Supremum `EE`. Mit `hu` ist auch das Bild von `onSet Y ∘ brentU` null, also `qY=0`. **Abhängigkeiten:** T-71a, T-10 `directional_d2`, T-43 `rank_directional_H_eq`, Definitionen `EE`, `qY`, `directionalOnH`, `uOnHE`. **Größe:** klein bis mittel. **Risiko:** HE ist ein Submodul *in H*, nicht direkt in V; man braucht für den Nullschluss aber keine neue Äquivalenz HE ≃ H.

**Alternative für T-71b:** Direkt mit T-10 auf H und punktweisem Kürzen von `cLam` zeigen, dass `psi M=0`. T-43 kapselt diesen Schritt bereits; seine Nutzung vermeidet private Hilfslemmata wie `directional_zero_iff`. Keine Rangdominanz der Richtung ist für K52 selbst erforderlich, nur Nichtnullheit auf Ω. Im Endsatz wird die für die Kernungleichung ohnehin gewählte `GoodDirection` benutzt.

### T-72 · Quadratischer Zielraum liegt in S

```lean
theorem HP2_le_S (hs : Scaled M) :
    HP2 M ≤ subP1 M (J M)
```

**Beweisweg (Prosabeweis).** Entfalte `HP2` als Bild von `quadraticEval M (H M).subtype`. Für jede der sechs Komponenten gilt die Inklusion: h liegt in J, `a_i*h` liegt in J, und jeder quadratische Term `a_i*a_j*h` ist daher ein Element eines der beiden Multiplikationsbilder von J in `subP1`. Addiere die sechs Beiträge; alternativ benutze den bereits vorhandenen linearen Auswertungsaufbau in `quadratic_target_bound`, ohne dessen Dimensionsschranke zu verwenden.

**Abhängigkeiten:** `a_mul_H_mem_J`, `famV0_f0N_le_J`, `quadWeight`, `quadraticEval`, `Fam.subP1`. **Größe:** klein bis mittel. **Größtes Risiko:** `HP2 M` ist ein Bildraum, nicht der volle Raum aller quadratischen Funktionen auf den Indizes.

### T-73 · K52, Kernschranke bei d=0

Bewegter Abschnitt:

```lean
theorem zero_d_quadratic_bound (hm : Moves alg M) (hs : Scaled M)
    (hf : FiberProp M) (hTwo : (2 : F) ≠ 0) (hd : d M = 0)
    (l : Fin 2 → F) (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    6 * n M ≤ (finrank F (subP1 M (J M)) : ℤ)
```

**Beweisweg (Prosabeweis, vollständige Zusammensetzung).** T-69 und T-70 geben das vollständige Verschwinden der beiden Brent-Abbildungen. T-71 liefert `bE=0`, `EE=⊥`, `qY=0`, sodass die bereits bewiesene T-49 `quadratic_dimension_budget` zu `6*n≤dim HP2` kollabiert. T-72 gibt `dim HP2≤dim S` und beendet die Rechnung. Mit `g=dim Kprime−dim S` und `K327.decomp_finrank_Kprime` erhält man bei Bedarf `6*n≤r−3*m−g`, ohne zusätzliche Faserrechnung.

**Abhängigkeiten:** T-69–T-72, T-49 (enthält T-42 `quadratic_kernel_bound` und Rang-Nullität), T-05/T-08/T-09/T-10/T-14/T-17 transitiv. **Größe:** klein. **Größtes Risiko:** die richtige ganzzahlige Form des T-49-Budgets; kein Rückgriff auf das nur schwächere allgemeine Fehlerbudget, in dem bei d=0 noch g und hStar stehen.

**Optionaler, nicht benötigter Zusatz:** Ein richtungsfreier Kopf mit `[Infinite k]` kann `exists_good_direction M (k := k) hs` benutzen und `hnz` aus `.1` gewinnen. Für den Endsatz ist das nicht nötig. Ebenso braucht man keinen eigenen Satz `d=0 ⇒ s=0`: K52 zusammen mit `quadratic_target_bound` erzwingt zwar `s=0`, aber die beiden konkreten Dimensionswidersprüche unten reichen direkt.

## Paket 7 · Fallarithmetik und Rangbrücke für m=9

Vorgeschlagenes Modul `YangBounds.SmallRanksNine` mit Importen `YangBounds.SlopeGrowthTwo`, `YangBounds.SlopeFiberK52`, `YangBounds.SmallRanks` (bei Erweiterung der alten Dateien entsprechend anpassen). Die beweistechnischen privaten Helfer von `SmallRanks.lean` sind nicht als öffentliche Deklarationen verfügbar; die drei Brückenschritte können in der bestehenden Datei ergänzt oder aus ihrer Struktur übernommen werden. Eine Verallgemeinerung des bestehenden `hcase`-Satzes für m=14/20 ist nicht erforderlich.

### T-74 · Zwei verbleibende Defekttupel (reine Arithmetik)

Im festen Abschnitt mit `{K : Type u} [Field K] (M : BilinearAlgorithm K 3 2 9 44)`:

```lean
theorem nine_short_profiles (hs : Scaled M)
    (hker : 5 * s M ≤ 12 * g M + 24 * d M + hStar M)
    (hK39a : 0 < s M → 2 ≤ v M)
    (hK39b : 2 ≤ s M → 3 ≤ v M) :
    (v M = 3 ∧ g M = 0 ∧ d M = 0 ∧ e M = 0 ∧
      hStar M = 1 ∧ n M = 3 ∧ s M = 0) ∨
    (v M = 3 ∧ g M = 1 ∧ d M = 0 ∧ e M = 0 ∧
      hStar M = 0 ∧ n M = 4 ∧ s M = 1)
```

**Beweisweg (Prosabeweis und exakt geprüfte Enumeration).** `slope_dimension_identities`, `quadratic_dim_three` und `koszul_defects_nonneg` ergeben bei `x=4` die zwei unten stehenden Gleichungen und alle Nichtnegativitäten; zudem gilt `n=s+v`, `s≥0`. Die Kernungleichung liefert `5s≤12g+24d+hStar`, nachdem der nichtnegative ν-Term weggelassen wurde. Mit K39a und K39b als Implikationen kann `omega` nach Fallunterscheidung `s=0`, `s=1`, `s≥2` (ggf. zusätzlich über `d=0,1,2`) den verbleibenden disjunktiven Satz beweisen. Alternativ darf der Satz nur die beiden Widerspruchsprofile für `d,g,n` ausgeben; die ausführliche Fassung ist für den Audit nützlicher.

```text
x = 5*44 − 24*9 = 4
v+g+2d+2e+h* = 4
5n = 15 + 5(g+d+e), also n = 3+g+d+e
s = n−v ≥ 0
5s ≤ 12g+24d+h*
s>0 ⇒ v≥2
s≥2 ⇒ v≥3
```

Vollständige Enumeration (Reihenfolge `(v,g,d,e,h*,n,s)`):

```text
29 Tupel aus DIM1, DIM3, n=s+v und Nichtnegativität.
16 davon erfüllen die Kernungleichung ohne ν.
9 bleiben nach Ausschluss von v=0 (K39a, da n≥3).
2 bleiben nach den beiden K39-Implikationen:
(3,0,0,0,1,3,0)
(3,1,0,0,0,4,1)
```

**Unabhängig ausgeführte Python-Kontrollrechnung für dieses Dokument:**

```python
from itertools import product
p = [(v,g,d,e,h,n,s)
     for v,g,d,e,h in product(range(5), repeat=5)
     if v+g+2*d+2*e+h == 4
     for n in range(10) for s in range(n+1)
     if n == s+v and 5*n == 27-12+5*(g+d+e)]
p1 = [t for t in p if 5*t[6] <= 12*t[1]+24*t[2]+t[4]]
p2 = [t for t in p1 if not (t[0] == 0 and t[6] > 0)]
p3 = [t for t in p2 if (t[6] == 0 or t[0] >= 2)
                       and (t[6] < 2 or t[0] >= 3)]
print(len(p), len(p1), len(p2), len(p3), p3)
```

Ausgabe:

```text
29 16 9 2 [(3, 0, 0, 0, 1, 3, 0), (3, 1, 0, 0, 0, 4, 1)]
```

Die Schleifengrenzen sind vollständig: DIM1 beschränkt jede der fünf nichtnegativen Defektvariablen durch 4, und DIM3 gibt `3≤n≤7`. Die Python-Rechnung ist lediglich eine zusätzliche Kontrolle, kein Lean-Beweis; `omega` oder explizite Fallunterscheidungen liefern den formalen Nachweis ohne externe Rechenannahmen.

**Abhängigkeiten:** DIM1/S-07, S-08, T-50 `quadratic_dim_three`, PR 402 `quadratic_kernel_inequality`, K39a, T-63. **Größe:** klein. **Größtes Risiko:** `omega` erst nach Einsetzen von m,r, `x=4`, den notwendigen Vorzeichenbedingungen und `v=n−s` aufrufen; keine nichtlinearen Produkte von Unbekannten stehen lassen.

### T-75 · Ausschluss des skalierten kurzen Verfahrens mit FE

Namensraum `YangBounds` (wie `SmallRanks.lean`), `open Slope Slope.Brent K327 Module`, bei Bedarf lokale `J`-Notation:

```lean
theorem exclude_nine_short_scaled {k : Type u} [Field k] [Infinite k]
    (alg : BilinearAlgorithm k 3 2 9 44) (hs : Scaled alg)
    (hf : FiberProp alg) (hTwo : (2 : k) ≠ 0) : False
```

**Beweisweg (Prosabeweis).** Wähle mit `exists_moving_frame` ein einziges M über `RatFunc k`, übertrage FE mittels T-65 und `2≠0` mittels Injektivität des `algebraMap`; wähle wie in `SmallRanks.exclude_short_scaled` (privat) eine konstante gute Richtung. T-45 und T-16 geben die Voraussetzungen von `quadratic_kernel_inequality`, und PR 402 K39a sowie T-63 liefern die beiden Wachstumsimplikationen für dasselbe M. T-74 reduziert auf die beiden Tupel, in beiden ist `d M=0`; T-73 (mit `hgood.1`) liefert `6*n≤dim S`, wobei `dim S=17−g` aus `g` und `decomp_finrank_Kprime` folgt. Die beiden Zweige erzwingen `18≤17` bzw. `24≤16`; `omega` schließt.

```text
Fall 1: d=0, n=3, g=0; 6n=18 > 17=dim S.
Fall 2: d=0, n=4, g=1; 6n=24 > 16=dim S.
```

**Abhängigkeiten:** `exists_moving_frame`, T-65, T-48 `exists_good_direction`, T-45 `moving_joint_budget`, T-16 `moving_direction_bound`, PR 402 `quadratic_kernel_inequality`, `positive_s_defect`, T-63, T-74, T-73, `K327.decomp_finrank_Kprime`. **Größe:** mittel. **Größtes Risiko:** FE-Hypothese beim Erzeugen des bewegten Rahmens erhalten und die gesamte Defektarithmetik auf dem gleichen M durchführen; nicht die Defekte des Ausgangsrahmens oder einer Spezialisierung verwenden.

### T-76 · Längenschranke für beliebige Verfahren

```lean
theorem nine_algorithm_length_bound (K : Type u) [Field K]
    (hTwo : (2 : K) ≠ 0) {r : ℕ}
    (alg : BilinearAlgorithm K 3 2 9 r) :
    45 ≤ r
```

**Beweisweg (Prosabeweis).** Übertrage das Verfahren wie in `SmallRanks.length_from_small_profile` nach `RatFunc K` und entferne Null-Alphaformen mit `YangN3Teil2.removeZeroAlpha`; die neue Länge r' ist höchstens r. Die bereits formalisierte Yang-Schranke `YangN3.yang_theorem_one_proof` gibt `44=ceil((24*9+2)/5)≤r'`, denn `218/5=43.6`; unter der Annahme `r<45` folgt also `r'=44`. `Fam.frame_gen` gibt im unendlichen Körper einen gleich langen skalierten Rahmen mit FE, wobei diesmal die FE-Komponente des Ergebnisses behalten wird (SN2 darf entfallen). Nach dem Transfer von `2≠0` und Substitution der Längengleichheit widerspricht T-75 der Existenz dieses Rahmens.

**Abhängigkeiten:** PR 402 Rangbrückenmuster in `paket-5/SmallRanks.lean`, `infinite_ratFunc`, `baseChange`, `removeZeroAlpha_alpha_ne_zero`, `removeZeroAlpha_length_le`, `YangN3.yang_theorem_one_proof`, `tensorRank_le`, `Fam.frame_gen`, T-75. **Größe:** klein bis mittel. **Größtes Risiko:** `r'=44` im abhängigen Typ des Verfahrens einsetzen (`subst r'` oder entsprechende Umformung); beide RatFunc-Körperwechsel und die Nichtnullheit von 2 korrekt typisieren. `two_ne_zero_ratFunc` ist in Paket 5 privat, daher dort ergänzen oder die kurze Einbettungsrechnung lokal wiederholen.

### T-77 · Endsatz im Namensraum YangBounds

```lean
theorem rank_3_2_9 (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) :
    45 ≤ YangBounds.tensorRank K 3 2 9
```

**Beweisweg (Prosabeweis).** `tensorRank_attained (K := K) (n := 3) (l := 2) (m := 9)` liefert ein Verfahren der minimalen Länge. Auf dieses Verfahren wird T-76 angewandt. Die erhaltene Längenschranke ist unmittelbar die gewünschte Rangschranke, ohne Obergrenzenannahme und ohne Veröffentlichungsschritt.

**Abhängigkeiten:** T-76, `YangBounds.tensorRank_attained`; Muster `rank_3_2_14` und `rank_3_2_20`. **Größe:** klein. **Größtes Risiko:** keine zusätzliche mathematische Schwierigkeit, lediglich Argumentreihenfolge und Namensraum.

## Abhängigkeitsplan und Zwischenziele

| Zwischenziel | Sätze | Wichtigste vorhandene Grundlage |
| --- | --- | --- |
| A: K35b | T-60 | K35a, alpha_derivative, T7 |
| B: K39b | T-61–T-63 | T-60, Präfixmethode aus Paket 5 |
| C: FE | T-64–T-65 | Fam.frame_gen, Moves, Minorenformel |
| D: Faserinklusion | T-66–T-67 | Fam3.k1, R328.KOn_Om_le_Kpp (L-15) |
| E: K52 | T-68–T-73 | T-05/T-08/T-09/T-10/T-14/T-17/T-42/T-49 |
| F: Endsatz | T-74–T-77 | PR 402, T-63, T-65, T-73 |

Die Zweige A/B und C/D/E können getrennt bearbeitet werden. Insbesondere K52 selbst hängt nicht von K35b oder K39b ab; diese werden erst für die Endarithmetik benötigt. Größte neue technische Arbeiten sind T-60, T-61, T-62 und T-64/T-65. Der gesamte Rest ist überwiegend Zusammensetzung bereits formalisierter Ergebnisse.

Vorgeschlagene Abschlusskontrolle nach dem Muster von Paket 5: getrennte Import-/Dateiläufe der neuen Module, `#check` und `#print axioms` mindestens für T-60, T-63, T-65, T-67, T-73 und T-77; keine neuen Axiome oder `sorry` im Lösungsmodul. Ein eventueller öffentlicher `MatMulRank`-Satzkopf und Challenge-Datei sind nicht Bestandteil dieses Auftrags; eine spätere Brücke kann `MatMulRank.tensorRank_eq_yangBounds` verwenden.

## Status und Grenzen dieses Entwurfs

- **Bewiesen als Prosaschluss:** K35b in char≠2 mit drei linearen Ableitungen, Schnittlemma und Präfixwachstum, Erhalt von FE, Zusammensetzung von K52 und Schlussarithmetik. Die Prosa benutzt die vorhandenen, in den oben angegebenen Quellen beschriebenen Bausteine.
- **Skizze der Lean-Umsetzung:** alle neuen Deklarationen T-60 ff., insbesondere der Algebra-Helfer für T-61 und der RatFunc/Polynomial-Übergang in T-64. Die Satzköpfe verwenden nachgesehene Repository-Definitionen, sind aber nicht elaboriert. Die vorgeschlagenen Modulnamen und Nummern sind Arbeitsentscheidungen; die vorhandenen privaten Helfer sind ausdrücklich als solche markiert.
- **Offen als Implementierungsarbeit:** Ausführung und Prüfung der neuen Lean-Beweisterme. Kein Lean-Lauf in diesem Auftrag; der oben dokumentierte Python-Lauf prüfte ausschließlich die zwei verbleibenden ganzzahligen Tupel. Keine Änderung am Repository und keine Neuheitsbehauptung.

## Quellenstand

Alle folgenden Dateien wurden am oben angegebenen Commit eingesehen (bei längeren Dateien die einschlägigen Deklarationen und Beweisabschnitte):

- `erkundung/steigung-150-31/lean/bauplan-606.md`, `paket-1/SlopeBrentFixed.lean`, `paket-2/SlopeBrentMoving.lean`, `paket-3/SlopeQuadratic.lean`, `paket-4/SlopeQuadraticBound.lean`, `paket-5/SlopeGrowth.lean`, `paket-5/SmallRanks.lean`.
- `erkundung/steigung-bauplan/paket-b/SlopeFrame.lean`, `paket-c/SlopeDimensions.lean`.
- `lean/YangBounds/K327Defs.lean`, `FamDefs.lean`, `FamFrame.lean`, `FamBasics.lean`, `FamBrent.lean`, `Fam3K1.lean`, `R328Defs.lean`, `R328Fasern.lean`.
- `erkundung/steigung-150-31/quadratisch/chatgpt-7-k52.md` (relevante Abschnitte zum Bauplan und m=9); frühere K35/K39-Prosa und die K52-Auditlinie als Bezugsquellen.

[Fixierter Repository-Stand](https://github.com/Justus42/matmul-rank-n2m/tree/9ea3a25b08febc873efd86f30ec0cf929b34768a) · [PR 402](https://github.com/Justus42/matmul-rank-n2m/pull/402) · [L-15 im Hauptbaum](https://github.com/Justus42/matmul-rank-n2m/blob/9ea3a25b08febc873efd86f30ec0cf929b34768a/lean/YangBounds/R328Fasern.lean)
