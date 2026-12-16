Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht: ⟨3,3,m⟩ ≥ 6m + 2 in Lean, Etappe 2, Teil B (Lemma B)

Auftrag: `erkundung/format-npm/auftrag-opus-lean-333-etappe2.md`, Teil B.
Quelle: `erkundung/fable-333-plus-eins.md` §5.2, mit `erkundung/antigravity-gegenlesung-333.md`, Prüfpunkte 1 und 2.

## Lesestand

`main` bei `e2d16a65c0581d26971d6845234c4e1ec53e3e39` (`e2d16a6`, Merge #1403). Das ist der erste Commit auf `main`, der die Auftragsdatei enthält.

Gelesen: `CLAUDE.md`, aus `PROTOKOLL.md` die Überschriften sowie die Abschnitte 5 und 11.1, der Auftrag, Fable §§0–1, §5, §6.2 und §9 bis §10, Neon Prüfpunkte 1 bis 3 und die unabhängigen Proben, die Bauliste `paket-stapleton-module.txt`, der Workflow `erkundung-n2n.yml` mit dem Hilfsskript, `lean/YangBounds/Basic.lean` (`BilinearAlgorithm`) und die Köpfe von `PlusOneFrame.lean` und `PlusOneGeneric.lean`. `STATUS.md` und `LOG.md` habe ich nur überflogen. Nichts daraus wird hier benutzt.

## Die gewählte abstrakte Aussage

Die Datei hängt nur an Mathlib und an `YangBounds.Basic`. Sie benutzt weder den generischen Körper `GField` des Pakets noch eine Datei aus Etappe 1 oder Teil A. Namensraum: `YangBounds.ThreeThreeLemmaB`.

### Schreibweise in Lean

- V = K³ (Spalten), V* = K³ (Zeilen), Paarung `p' ⬝ᵥ v`.
- V* ⊗ V ist `Matrix (Fin 3) (Fin 3) K`, mit p′ ⊗ v = `vecMulVec p' v`. Die Spur ist dann die Paarung (`Matrix.trace_vecMulVec`), und sl ist der Kern der Spur.
- (X_K ⊗ Y_K)* ist `Matrix (Fin 3) (Fin m) K`.
- Zu einer Zerlegung `alg : BilinearAlgorithm K 3 3 m r`: `Lmap alg t p' = (α_t(e_i p′))_i`, `Bmap alg t v = (β_t(v e_yᵀ))_y` und `phi alg t ω = Lmat t * ω * Bmat t`. Es gilt `phi_vecMulVec`: Φ_t(p′ ⊗ v) = L_t(p′) ⊗ B_t(v).
- Die Brent-Gleichungen in dualer Form (BR) werden aus `alg.correct` bewiesen, nicht vorausgesetzt (`brent`): ∑_t C_t(i′, y′) · Φ_t(ω) = tr(ω) · e_{i′y′}.
- S₀ ist der Kern einer linearen Abbildung π : (X_K ⊗ Y_K)* → K^N, also Q = im π ≅ (X_K ⊗ Y_K)*/S₀. Etappe 3 wählt π als Koordinaten des Quotienten nach S₀.

### Baustein 1: Spezialisierung

```lean
theorem rank_map_le_of_injective {R : Type*} [CommRing R] {F : Type*} [Field F]
    (ιF : R →+* F) (hι : Function.Injective ιF) (φ : R →+* K) (M : Matrix ι κ R) {t : ℕ}
    (h : (M.map ιF).rank ≤ t) : (M.map φ).rank ≤ t
```

Prosa: Hat eine Matrix über einem kommutativen Ring R nach einer injektiven Abbildung in einen Körper F höchstens den Rang t, dann hat sie nach jedem Ringhomomorphismus R → K in einen Körper höchstens den Rang t. Beweis über einen Minor der Größe t + 1, der nach φ nicht verschwindet (`exists_det_submatrix_ne_zero`). Dann verschwindet er in R nicht und deshalb auch in F nicht. Dazu `rank_map_le_of_fractionRing` für R ein Integritätsbereich und F = `FractionRing R`. Die Aussage ist allgemeiner als „K[z₁, z₂] und Stellen aus K²“. Sie deckt jede Auswertung ab, auch über endlichem K.

### Baustein 2: spurfreie Tensoren

```lean
def pts : Fin 4 → Fin 3 → K := ![![1, 0, 0], ![1, 1, 0], ![1, 0, 1], ![1, 1, 1]]

theorem mem_span_gens_of_trace_eq_zero (ω : Matrix (Fin 3) (Fin 3) K) (h : trace ω = 0) :
    ω ∈ Submodule.span K (gens K)
```

mit `gens K = {p' ⊗ v | p' einer der vier Punkte, p' ⬝ᵥ v = 0}`. Prosa: Die Tensoren p′ ⊗ v mit p′v = 0 zu den vier Punkten (1,0,0), (1,1,0), (1,0,1), (1,1,1) einer Karte spannen sl ⊂ V* ⊗ V auf, über jedem Körper K. Der Beweis gibt ω als ausdrückliche Linearkombination von acht solchen Tensoren an. Die Koeffizienten sind ganzzahlige Ausdrücke in den Einträgen von ω. Es wird nirgends dividiert, deshalb gilt der Beweis in jeder Charakteristik.

### Baustein 3: Spurfaktorisierung und direkte Summe

```lean
theorem finrank_range_le [FiniteDimensional K Q] (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q)
    (t₀ : ℕ)
    (h : ∀ k : Fin 4, finrank K (Submodule.span K (pointSet alg π (pts K k))) ≤ 2 * t₀) :
    finrank K (LinearMap.range π) ≤ 8 * t₀ + m / 3

theorem lemmaB_points [FiniteDimensional K Q] (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q) (t₀ : ℕ)
    (h : ∀ k : Fin 4, finrank K (Submodule.span K (pointSet alg π (pts K k))) ≤ 2 * t₀) :
    3 * m ≤ finrank K (LinearMap.ker π) + 8 * t₀ + m / 3
```

mit `pointSet alg π p = {π(Φ_t(p ⊗ v)) | t, p ⬝ᵥ v = 0}`. Prosa: Sei `alg` eine Zerlegung von ⟨3,3,m⟩ über K und π linear auf (X_K ⊗ Y_K)* mit Kern S₀. Spannen zu jedem der vier Punkte p′ die Klassen π(L_t(p′) ⊗ B_t(v)) mit p′v = 0 einen Raum der Dimension höchstens 2t₀ auf, dann gilt dim Q ≤ 8t₀ + ⌊m/3⌋, also 3m ≤ dim S₀ + 8t₀ + ⌊m/3⌋.

Die Schritte entsprechen Fable §5.2:
- Schritt 2: `Q0` ist die Summe der vier Räume, also gilt `dim Q0 ≤ 8 t₀`. `map_phi_mem_Q0` gibt π(Φ_t(sl)) ⊆ Q0 mit Baustein 2.
- Schritt 3 (`mkQ_phi`): Modulo Q0 gilt [πΦ_t(ω)] = tr(ω) · z_t mit z_t = [πΦ_t(e₀* ⊗ e₀)]. Wie bei Neon wird keine Zerlegung V* ⊗ V = sl ⊕ K·I benutzt, nur ein Tensor der Spur 1. Deshalb gilt das auch in Charakteristik 3. Dass die z_t den Quotienten erzeugen, folgt aus `brent`.
- Schritt 4 (`three_mul_card_le`): Sind die z_{a(s)} linear unabhängig, so ist jedes L_{a(s)} injektiv, also bijektiv (hier geht n = k = 3 ein). Die Abbildung (v_s)_s ↦ ∑_s B_{a(s)}(v_s) von K^{3κ} nach K^m ist dann injektiv, also gilt 3κ ≤ m. Das ist die direkte Summe der Y_t.
- Die Basis unter den z_t liefert Mathlibs `exists_linearIndependent'`. `finrank_range_le` zeigt im π ⊆ Q0 + span{w_{a(s)}} und zählt.

### Lemma B (Schritt 1 mit Anschluss)

```lean
def tau (P : Fin 3 → R) (j : Fin 2) : Fin 3 → R :=
  fun b => (if b = j.succ then 1 else 0) - (if b = 0 then P j.succ else 0)

def genMat (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)) (P : Fin 3 → R) :
    Matrix (Fin r) (Fin 2 × Fin N) R :=
  Matrix.of fun t jk => ∑ a, ∑ b, P a * tau P jk.1 b *
    algebraMap K R (π (phi alg t (single a b 1)) jk.2)

theorem lemmaB {R : Type*} [CommRing R] [Algebra K R] {F : Type*} [Field F] (ιF : R →+* F)
    (hι : Function.Injective ιF) {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K))
    (P : Fin 3 → R) (t₀ : ℕ) (hpts : ∀ k : Fin 4, ∃ φ : R →ₐ[K] K, ∀ i, φ (P i) = pts K k i)
    (hgen : ((genMat alg π P).map ιF).rank ≤ t₀) :
    3 * m ≤ finrank K (LinearMap.ker π) + 8 * t₀ + m / 3

noncomputable def Pgen (K : Type u) [Field K] : Fin 3 → MvPolynomial (Fin 2) K :=
  ![1, MvPolynomial.X 0, MvPolynomial.X 1]

theorem lemmaB_mvPolynomial {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)) (t₀ : ℕ)
    (hgen : ((genMat alg π (Pgen K)).map
      (algebraMap (MvPolynomial (Fin 2) K) (FractionRing (MvPolynomial (Fin 2) K)))).rank ≤ t₀) :
    3 * m ≤ finrank K (LinearMap.ker π) + 8 * t₀ + m / 3
```

Prosa (`lemmaB_mvPolynomial`): Sei `alg` eine Zerlegung von ⟨3,3,m⟩ über einem beliebigen Körper K und π : (X_K ⊗ Y_K)* → K^N linear mit Kern S₀. Die Matrix mit den Zeilen t ↦ ([π(L_t(p) ⊗ B_t(τ₁))], [π(L_t(p) ⊗ B_t(τ₂))]) am Punkt p = (1, z₁, z₂), mit τ₁ = e₂ − z₁e₁ und τ₂ = e₃ − z₂e₁ wie bei Fable (in Lean nullbasiert: `tau P j = e_{j+1} − P_{j+1} e₀`), hat Einträge in K[z₁, z₂]. Hat sie über K(z₁, z₂) höchstens den Rang t₀, dann gilt

**(B) 3m − dim S₀ ≤ 8 t₀ + ⌊m/3⌋**, in Lean als `3 * m ≤ dim S₀ + 8 * t₀ + m / 3`. Die Form ohne Subtraktion ist gleichwertig, weil dim S₀ ≤ 3m ist.

`lemmaB` ist die allgemeine Fassung. Dort ist R eine beliebige kommutative K-Algebra mit injektiver Abbildung in einen Körper und P ein Punkt mit Koordinaten in R. Jeder der vier Punkte muss das Bild von P unter einem K-Algebrenhomomorphismus R → K sein (`hpts`). Die Ungleichung für das Bild in Q ⊗ T* folgt aus der Ungleichung für die Zeilen über die zwei Projektionen auf Q (`finrank_span_pointSet_le`, Neon Prüfpunkt 1, letzter Punkt). Dabei wird p₀ = 1 benutzt, damit τ₁, τ₂ den Raum p′^⊥ aufspannen. Die vier Punkte liegen alle in der Karte p₀ = 1 (Fable §5.2, Bemerkung; Neon Prüfpunkt 1, Hinweis). Ein Kartenwechsel kommt nicht vor.

## Neue und geänderte Dateien

- neu: `erkundung/format-npm/lean/paket-stapleton/ThreeThreeLemmaB.lean` (594 Zeilen, `module`-Kopf, `@[expose] public section`);
- neu: dieser Bericht `erkundung/format-npm/lean/paket-stapleton/bericht-333-teil-b.md`;
- ergänzt: `erkundung/format-npm/lean/paket-stapleton-module.txt`, am Ende ein Block „Etappe 2B“ mit einer Zeile.

Nichts unter `lean/` ist geändert, und keine fertige Datei ist umgeschrieben. Kein `sorry`, kein `native_decide`, keine eigenen Axiome, keine fremden Lean-Bibliotheken.

## `#print axioms`

Lokal mit Lean 4.36.0 und dem Mathlib-Stand aus `lean/lake-manifest.json`. Die Datei lag dafür nur als Arbeitskopie unter `lean/YangBounds/` und wurde danach wieder entfernt. Gebaut wurde mit `lake build YangBounds.ThreeThreeLemmaB`, ohne Warnungen in diesem Modul. Alle 21 Sätze hängen nur von `propext`, `Classical.choice` und `Quot.sound` ab. `vecMulVec_sum` braucht nur `propext` und `Quot.sound`. Insbesondere:

```
'YangBounds.ThreeThreeLemmaB.rank_map_le_of_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.ThreeThreeLemmaB.mem_span_gens_of_trace_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.ThreeThreeLemmaB.finrank_range_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.ThreeThreeLemmaB.lemmaB_points' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.ThreeThreeLemmaB.lemmaB' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.ThreeThreeLemmaB.lemmaB_mvPolynomial' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Actions-Lauf

Der Workflow `Lean build (erkundung n2n)` (`.github/workflows/erkundung-n2n.yml`) baut mit dem Matrixeintrag `paket-stapleton` die ganze Bauliste und prüft `sorry` und die Axiome je Satz.

- Lauf 49887667499 zu Pull Request #1407: Zweig-Commit `9f2f1b2`, Merge-Commit des Pull Requests `23e0d07`. **success**, alle fünf Matrixeinträge grün.
- Job „Build paket-stapleton and report axioms“ (153739860160): `✔ Built YangBounds.ThreeThreeLemmaB (7.8s)`. Die Prüfung auf `sorry` hat bestanden. Im Axiom-Bericht stehen für das Modul `YangBounds.ThreeThreeLemmaB` alle 21 Sätze sowie die Hilfskonstanten mit `propext, Classical.choice, Quot.sound` oder einer Teilmenge davon.

Dieser Nachtrag ändert nur den Bericht. Sein Commit löst denselben Workflow noch einmal aus.

## Stand

Teil B ist vollständig formalisiert. Alle vier Schritte von Fable §5.2 sind abstrakt bewiesen. Offen bleibt nur, was der Auftrag ausdrücklich als Hypothese zulässt: die Anbindung von `hgen` an R und t₀ am generischen Punkt.

Abweichungen und Präzisierungen gegenüber der Prosa:
- Schritt 1 ist allgemeiner gefasst (beliebiger Ring R, injektiv in einen Körper). Die Spezialisierung wird für jeden K-Punkt der Algebra bewiesen, nicht nur für Stellen aus K².
- Q ist als Bild einer linearen Abbildung π mit Kern S₀ gefasst statt als Quotient. Das ist gleichwertig. `lemmaB_points` und `finrank_range_le` nehmen jeden endlichdimensionalen Zielraum, also auch den Quotienten selbst (π = `S₀.mkQ`). `lemmaB` verlangt dagegen Koordinaten π : … → K^N, weil der Rang einer Matrix gebraucht wird.
- Die Bedingung 𝒜L = L, die Zahlen d, l, g und S₀ ⊗ F ⊆ S kommen in diesem Teil nicht vor. Sie gehen nur über t₀ und `hgen` ein.

## Was Etappe 3 zum Anschluss braucht

1. **S₀ und π.** Lemma A (Teil A) liefert S₀ über K. Für `lemmaB` braucht man eine K-lineare Abbildung π : `Matrix (Fin 3) (Fin m) K` → K^N mit Kern S₀, etwa die Koordinaten von `S₀.mkQ` in einer Basis des Quotienten (`Module.finBasis`). Dann ist `finrank K (ker π) = dim S₀`.
2. **Die Hypothese `hgen`.** Zu zeigen ist, dass die Zeilenmatrix `genMat alg π P` über einem Körper, der R enthält, höchstens den Rang t₀ = 2m + l − 2 dim S₀ hat. Nach Neon Prüfpunkt 1, erster Punkt, ist das der Homomorphiesatz: R enthält S₀ ⊗ T*, also hat das Bild von R in Q_F ⊗ T* die Dimension rk M − 2 dim S₀. Dafür braucht man (a) die Zeilen von M aus dem Paket (Zeile t = L_t(p) ⊗ B_t|_T) in der hiesigen Schreibweise, (b) S₀ ⊗ F ⊆ S aus Lemma A und (N), (c) rk M = 2m + l. Zwei Wege:
   - mit `lemmaB_mvPolynomial`: den Satz am Punkt (1, z₁, z₂) über K(z₁, z₂) beweisen. Dann muss man den Rang vom generischen Körper des Pakets (`GField`, Bruchkörper eines Polynomrings in mehr Variablen) auf K(z₁, z₂) übertragen, oder die Bilanz gleich dort führen;
   - mit `lemmaB` direkt: R = `GPoly K d a` und F = `GField K d a`, P die generische Zeile des Pakets. Dann ist `hpts` zu zeigen: zu jedem der vier Punkte ein K-Algebrenhomomorphismus `GPoly → K`, der P auf den Punkt schickt. Hat P keine erste Koordinate 1 (in `PlusOneGeneric` ist p = `prow`), muss man vorher normieren oder `genMat` mit einem allgemeinen Kartenvektor nachbauen. Der Rang ändert sich dabei nicht, wenn die erste Koordinate in F invertierbar ist.
3. **Die Arithmetik von Fable §6.2.** Mit d = dim S₀ = m − 2 + h und t₀ = 4 − g folgt aus `lemmaB` die Ungleichung h ≥ 2m + 2 − 8(4 − g) − ⌊m/3⌋. Der Rest ist `omega` nach Fallunterscheidung g ∈ {3, 4}.
4. **Gleiche Zerlegung.** `lemmaB` arbeitet mit `BilinearAlgorithm K 3 3 m r` aus `YangBounds.Basic`. Das Paket nutzt `BilinearAlgorithm K (d+1) (a+1) m r` mit d = a = 2, also denselben Typ. Die Abbildungen L_t und B_t hier (`Lmap`, `Bmap`) sind mit `avec` und `bvec` aus `PlusOneFrame` abzugleichen. Dort ist L_t(p)(x) = α_t(x p) mit x als Spalte und p als Zeile, hier `Lmat t i a = α_t(e_i e_aᵀ)`.

## Grenzen und Offenlegung

- Eine Sitzung, keine Subagenten, keine Fremdmodelle.
- Lokale Rechenblöcke je unter fünf Minuten.
- Lean-Werkzeugkette lokal von GitHub-Releases geladen, Mathlib-Cache über `lake exe cache get`. Nichts davon liegt im Repo.
- Kein Urteil über die Prosa. Die Formalisierung bestätigt nur die abstrakten Bausteine in der hier gewählten Fassung. Dass diese Fassung zum Beweisentwurf passt, ist mit dem Anschluss in Etappe 3 zu zeigen.
