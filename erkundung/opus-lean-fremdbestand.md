Außerhalb der Stufen, ungeprüft, kein Status.

# Lean-Bausteine in fremden Beständen: Bestandsaufnahme

Auftrag: `erkundung/auftrag-opus-lean-fremdbestand.md`.

## 0. Lesestand, Vorgehen, Verbrauch

- **Lesestand:** `110d8f4f49ad2d394f05f8cf595d25c4bcb51577` („Auftrag Opus: Lean-Bausteine in fremden Bestaenden“). Das ist der erste Commit mit der Auftragsdatei. Auf `main` kam er mit dem Merge `50813ab` (#1395). Gelesen wurde auf `50813ab`.
- **Im Repo gelesen:** `CLAUDE.md`; aus `PROTOKOLL.md` Abschnitt 11 (darin 11.3, Lizenzregel); `erkundung/opus-machbarkeit-plus-eins-paket.md`; aus `erkundung/format-npm/` S1 §4.4 (Herleitung von (7)), `antigravity-stapleton-potential.md` §2.1 und `opus-gegenlesung-stapleton-kdg.md` (Wortlaut Mirandola–Zémor); `erkundung/radar/fable-schur-stabilitaet.md` §6.1 (MAC-K); `erkundung/fable-333-plus-eins.md` §4.2 und §9 ((MAC2), Lean-Einschätzung); `erkundung/palomar-formalien.md`; `lean/lakefile.toml`; `lit/QUELLEN.md` (Zitate zu Bläser, Tsyganov u. a.); die Kopfzeilen von `STATUS.md` und `LOG.md`.
- **Fremde Bestände, alle nur gelesen und gebaut, nichts ins Repo kopiert:**

| Bestand | Stand (Commit, Datum) | Lean | Mathlib | Lizenz |
|---|---|---|---|---|
| Mathlib `master` | `e597995…`, 16.12.2026 | v4.37.0 | – | Apache 2.0 |
| Formal Papers / PaperLib (`google-deepmind/formal-papers`) | `6fbdced…`, 11.12.2026 | **v4.36.0** | **`fc4f59e…` (v4.36.0)** | Apache 2.0 |
| TauCeti, wie von PaperLib angeheftet | `d91980b…` (Tag v4.36.0), 19.11.2026 | v4.36.0 | `fc4f59e…` | Apache 2.0 |
| TauCeti `main` | `b1f6289…`, 16.12.2026 | v4.37.0-rc2 | neuer | Apache 2.0 |
| cslib (angeheftet / `main`) | `22b3963…` (v4.36.0) / `c9d63f8…` | v4.36.0 / v4.37.0 | | Apache 2.0 |
| cslib-frontier (angeheftet / `main`) | `3edaa3e…` (release-v4.36.0) / `52b3d81…` | v4.36.0 / v4.37.0-rc2 | | Apache 2.0 |
| LeanCamCombi | `ef93e60…`, 15.12.2026 | v4.37.0-rc2 | | Apache 2.0 |
| MiscYD (`YaelDillies/MiscYD`, neuer Ort des Kneser-Satzes) | `f2f1d41…`, 28.10.2026 | v4.36.0-rc2 | | Apache 2.0 |
| 42 Periodenrepos `formal-papers-<Zeitraum>` | Stand 16.12.2026 | v4.36.0 (je Arbeit) | PaperLib `v4.36.0` | Apache 2.0 (Code) |

  **Wichtig für jede Übernahme:** PaperLib und seine angehefteten Abhängigkeiten stehen auf genau unserem Mathlib-Stand `fc4f59e…` und auf Lean v4.36.0 (`lean/lakefile.toml`, `lean/lean-toolchain`). Ein Versionssprung ist für sie nicht nötig. Mathlib `master`, TauCeti `main` und LeanCamCombi stehen dagegen schon auf v4.37.

- **Suche:**
  - Textsuche (Namen, Kopfkommentare, Literaturverweise) in allen oben genannten Beständen;
  - Abgleich der Dateilisten Mathlib `master` gegen `fc4f59e`: 98 neue Dateien, keine davon einschlägig;
  - Titel, Autoren und `status.axioms` aller 24 807 `formalization.yaml` der 42 Periodenrepos (über einen Sparse-Checkout nur dieser Dateien);
  - Volltext (README, Lean) von vier Arbeiten zur Matrixmultiplikation (§6).
- **Bau:** Lean v4.36.0 von den GitHub-Releases, der Mathlib-Cache von `cache.mathlib.org`. Den PaperLib/TauCeti-Cache aus dem GCS-Eimer wollte ich mit dem Skript `scripts/lake_cache.py` aus dem PaperLib-Repo holen. Dieser Aufruf wurde vom Auto-Modus der Sitzung abgelehnt (fremdes Skript), und ich habe ihn nicht umgangen. Stattdessen habe ich die nötigen PaperLib- und TauCeti-Module mit `lake build` aus dem Quelltext gebaut, auf Mathlib aus dem Cache. Das waren zwei Rechenblöcke, beide unter 30 Minuten:
  - Block 1: `PaperLib.AlgebraicGeometry.LinearSystem.SegreDimension`, 9648 Jobs, grün;
  - Block 2: die Module zu Kneser, Macaulay, Gotzmann, Rang ≤ 2, Meshulam, Riemann–Roch, Geschlecht und generischer Flachheit (§3).

  Danach `#print axioms` an jedem Satz, der in der Tabelle mit „gebaut“ steht.
- **Verbrauch:** keine Subagenten, keine Fremdmodelle, zwei Bau-Blöcke unter 30 Minuten. Kein fremder Code im Repo, keine Kontaktaufnahme, kein Issue, kein Pull Request an fremde Repos.

Alles unten ist eine Bestandsaufnahme. Dass ein fremder Satz in Lean steht und ohne Nichtstandard-Axiome baut, heißt nicht, dass seine Aussage das trifft, was wir brauchen. Die Passung habe ich an den Signaturen gelesen. Sie ist vor jeder Übernahme nach Abschnitt 5 zu prüfen. Formal Papers sagt selbst: „we expect there to be mistakes in the formalization process“ (Definitionen und Aussagen können vom Gemeinten abweichen).

## 1. Kern

1. **Den bilinearen Segre-Satz gibt es fertig.** PaperLib hat `MvPolynomial.exists_segre_eval_eq_zero_of_lt`: Über einem algebraisch abgeschlossenen Körper haben k < |σ| + |τ| − 1 Linearformen in den Koordinaten z_{ij} eine gemeinsame Nullstelle z = a ⊗ b mit a ≠ 0, b ≠ 0. Das ist genau die bilineare Fassung aus Machbarkeit §2.1 (c ≤ dim V + dim W − 2). Dazu gibt es Krull-Dimension, Höhe und Transzendenzgrad der Segre-Teilalgebra und eine Fassung für homogene Formen beliebigen positiven Grades. Gebaut, nur Standardaxiome. Die trilineare Fassung für (7) gibt es nicht, ebenso wenig die Dimension determinantieller Varietäten für (DG).
2. **Den linearen Kneser-Satz gibt es nirgends.** Mirandola–Zémor, Hou–Leung–Xiang und Bachoc–Serra–Zémor fehlen. Auch Lemma 2.7 fehlt. Es gibt nur den Gruppen-Kneser, in PaperLib (`Finset.kneser_add`, gebaut, nur Standardaxiome) und in MiscYD (Bakšys–Dillies, nicht gebaut).
3. **Die Macaulay-Schranke gibt es fertig.** `MvPolynomial.hilbertFun_add_one_le_macaulayUpper` steht für homogene Ideale in K[X₀, …, Xₙ] über jedem Körper. Gebaut, nur Standardaxiome. Gotzmanns Persistenzsatz für Ideale fehlt. Vorhanden sind nur die numerischen Teile (Gotzmann-Polynom, Persistenz der Binomialdarstellung, Stabilisierung) und Gotzmann-Ideale als Definition.
4. **Für Kurven und Flächen ist das meiste nicht da.**
   - Es fehlen die Klassifikation der Varietäten minimalen Grades, Gruson–Lazarsfeld–Peskine und die Offenheit geometrischer Integrität.
   - Vorhanden ist Riemann–Roch für algebraische Funktionenkörper, also für glatte Kurven (TauCeti). Ebenso ein kohomologisches Geschlecht dim H¹(X, 𝒪_X) mit χ(𝒪_X) = 1 − g und die generische Flachheit (TauCeti).
   - Für singuläre Quintiken mit arithmetischem Geschlecht über das Hilbert-Polynom reicht das nicht.
5. **Matrizenräume beschränkten Rangs: wesentlich mehr als erwartet.** PaperLib hat:
   - die Klassifikation der Räume vom Rang ≤ 2 nach Atkinson–Lloyd und Eisenbud–Harris (n × n, unendlicher Körper);
   - die Klassifikation der Räume vom Rang ≤ 1;
   - Meshulams Satz und Flanders' Dimensionsschranke über jedem Körper.

   Alles gebaut, nur Standardaxiome. Das ist der Baustein, den Fable für Zustand 82 bei κ = 2 vorschlägt (`fable-schur-stabilitaet.md` §5.2).
6. **Unser eigenes Gebiet ist in Formal Papers nicht formalisiert.** Unter den 24 807 Arbeiten fehlen Yang (arXiv:2609.14393), Tsyganov u. a. (arXiv:2609.22054), Bläser 1999/2003, Stapletons Arbeit zu unteren Schranken, Wu–Peng und Alekseev–Nazarov.
   - Formalisiert ist Landsberg–Ottaviani 2015 (untere Schranken für den Grenzrang über ℂ). Für ⟨n,2,m⟩ gibt das höchstens etwa 2m(n+1)/n, für ⟨3,2,m⟩ also 8m/3. Das liegt weit unter unseren Schranken: keine Vorwegnahme, kein Widerspruch.
   - Formalisiert sind außerdem Tichavský 2021, Bläser–Lysikov 2016 und ein 3×3-Verfahren vom Rang 23 (J. Stapleton 2025). Nichts davon berührt unsere Sätze.

## 2. Tabelle

„gebaut“: `#print axioms` am eigenen Bau dieser Sitzung (§0) zeigt genau `[propext, Classical.choice, Quot.sound]`. „nicht gebaut“: Angabe aus `formalization.yaml` bzw. aus der Quelle (Attribut `@[megatheorem]`/`@[megatheorem_corollary]` fehlt, kein `axiom`, kein `sorry`). Versionen: PaperLib `6fbdced…` auf TauCeti `d91980b…` (v4.36.0), Lean v4.36.0, Mathlib `fc4f59e…`, sofern nicht anders vermerkt. Lizenz überall Apache 2.0.

| Baustein | Quelle | Name | nur Standardaxiome? | Lizenz | Version | Übernahmeaufwand |
|---|---|---|---|---|---|---|
| 1a Segre bilinear (lineare Formen) | PaperLib `AlgebraicGeometry/LinearSystem/SegreDimension.lean` | `MvPolynomial.exists_segre_eval_eq_zero_of_lt` | ja, gebaut | Apache 2.0 | PaperLib `6fbdced`, v4.36.0, Mathlib `fc4f59e` | Adapter Bilinearform → `MvPolynomial (σ × τ)`: 150–300 Z.; dazu Einbindung (§5) |
| 1a′ Segre, homogene Formen positiven Grades | ebd. | `MvPolynomial.exists_segre_eval_eq_zero_of_isHomogeneous_of_lt` | ja, gebaut | Apache 2.0 | wie 1a | wie 1a |
| 1b Dimension der Segre-Varietät (affiner Kegel) | ebd. | `MvPolynomial.ringKrullDim_segreSubalgebra`, `height_maxIdeal_segreSubalgebra`, `trdeg_fractionRing_segreSubalgebra` (= \|σ\| + \|τ\| − 1) | ja, gebaut | Apache 2.0 | wie 1a | nur bei Eigenbau der trilinearen Fassung nötig (Vorlage) |
| 1c projektiver Schnittsatz für Hyperflächen | PaperLib `FieldTheory/IsAlgClosed/Projective.lean` | `IsAlgClosed.exists_eval_eq_zero_of_isHomogeneous_of_card_lt` (weniger als n homogene Formen in n Variablen haben eine Nullstelle ≠ 0), `MvPolynomial.exists_ne_zero_mem_zeroLocus_of_height_lt_natCard` (Höhenkriterium) | ja, gebaut | Apache 2.0 | wie 1a | Werkzeug für den Eigenbau von (7) |
| 1d Dimensionsformel ht p + dim A/p = dim A, Noether-Normalisierung | TauCeti `RingTheory/KrullDimension/FiniteType.lean` | (Modul, im Bau von 1a enthalten) | ja (Modul gebaut, Einzelsätze nicht abgefragt) | Apache 2.0 | TauCeti `d91980b` | Werkzeug |
| 1e Segre trilinear / Multi-Segre, für (7) | – | nicht gefunden. Nur (ℙ¹)^r in `FieldTheory/Finite/NormSystem.lean` (`exists_pureTensor_of_eval_segreCubeIdeal`) | – | – | – | Eigenbau nach Vorlage 1a/1b: 800–1500 Z. |
| 1f Dimension determinantieller Varietäten (Rang ≤ r, r ≥ 2), für (DG) | – | nicht gefunden. Nur 2×2-Minoren (`determinantalIdeal_fin_two_isPrime`, Segre-Bild als Nullstellenort) | – | – | – | wie bisher geschätzt (1500–3000 Z.) |
| 2a Kneser linear (Mirandola–Zémor Thm 3.3, Hou–Leung–Xiang, Bachoc–Serra–Zémor) | – | nicht gefunden (Mathlib, PaperLib, TauCeti, cslib, cslib-frontier, LeanCamCombi, MiscYD, Periodenrepos; arXiv:1501.06419 ist nicht im Korpus) | – | – | – | wie bisher: 800–1500 Z. |
| 2b Mirandola–Zémor Lemma 2.7 (Teilalgebren von Kⁿ haben eine Basis disjunkter Projektoren) | – | nicht gefunden. Werkzeug in Mathlib: `IsArtinianRing.equivPi`, `CompleteOrthogonalIdempotents` | – | – | – | 150–300 Z. (wie bisher) |
| 2c Kneser für Gruppen | PaperLib `Combinatorics/Additive/Kneser.lean` | `Finset.kneser_add`, `Finset.kneser_mul` | ja, gebaut | Apache 2.0 | wie 1a | nicht direkt nutzbar; Vorlage für die e-Transformation |
| 2c′ Kneser für Gruppen (Bakšys–Dillies) | MiscYD `MiscYD/AddCombi/Kneser/Kneser.lean` (aus LeanCamCombi verschoben am 1.2.2025) | `mul_kneser` | nicht gebaut; Hauptsatz ohne `sorry`, `KneserRuzsa.lean` enthält `sorry` | Apache 2.0 | `f2f1d41`, v4.36.0-rc2 | wie 2c |
| 3a Macaulay-Schranke | PaperLib `AlgebraicGeometry/HilbertScheme/MacaulayBound/Basic.lean` | `MvPolynomial.hilbertFun_add_one_le_macaulayUpper` | ja, gebaut | Apache 2.0 | wie 1a | Adapter h_b(j) = dim A^j b als Hilbertfunktion eines homogenen Ideals: 300–600 Z. |
| 3b Gotzmann (numerisch: Persistenz der Binomialdarstellung, Stabilisierung) | PaperLib `HilbertScheme/MacaulayCascade.lean`, `RingTheory/MvPolynomial/BorelIdeal/GotzmannIdeal.lean` | `Nat.macaulayUpper_gotzmannEval`, `PaperLib.MvPolynomial.exists_macaulayUpper_eq_of_le_macaulayUpper` | ja, gebaut | Apache 2.0 | wie 1a | nur Hilfssätze |
| 3c Gotzmanns Persistenzsatz für Ideale | – | nicht gefunden | – | – | – | nur für die Verschärfung in MAC-K nötig; nicht geschätzt |
| 4a Varietäten minimalen Grades (Xambó, Eisenbud–Harris) | – | nicht gefunden | – | – | – | Monate |
| 4b Riemann–Roch für Funktionenkörper (glatte Kurven) | TauCeti `FieldTheory/FunctionField/RiemannRoch/`, `Differential/CanonicalDivisor.lean` | `TauCeti.exists_isRiemannRochDivisor`, `TauCeti.exists_forall_dim_eq_degree_add_one_sub_genus` | ja, gebaut | Apache 2.0 | TauCeti `d91980b` | trägt nicht für singuläre Quintiken |
| 4c Geschlecht dim H¹(𝒪_X), χ = 1 − g | TauCeti `AlgebraicGeometry/Cohomology/Genus.lean` | `TauCeti.AlgebraicGeometry.eulerCharBelow_trivial_eq_one_sub_genus` | ja, gebaut | Apache 2.0 | TauCeti `d91980b` | setzt dim H¹ < ∞ voraus; Bezug zum Hilbert-Polynom fehlt |
| 4c′ Geschlecht ebener Kurven | TauCeti `AlgebraicGeometry/Cohomology/ProjectiveSpace/PlaneCurve.lean` | (nicht ausgelesen) | nicht gebaut | Apache 2.0 | nur TauCeti `main` (v4.37.0-rc2), nicht im angehefteten Stand | Mathlib-Sprung nötig |
| 4d Gruson–Lazarsfeld–Peskine | – | nicht gefunden. Grundlagen der Castelnuovo–Mumford-Regularität in PaperLib `RingTheory/GradedResolution/CastelnuovoMumfordReg/` | – | – | – | Monate |
| 4e generische Flachheit | TauCeti `AlgebraicGeometry/Morphisms/Flat/Generic.lean` | `AlgebraicGeometry.Scheme.Hom.exists_dense_open_flat` (Y lokal noethersch und reduziert, f quasikompakt und lokal von endlichem Typ) | ja, gebaut | Apache 2.0 | TauCeti `d91980b` | allein ohne Nutzen für Zustand 71 |
| 4f Offenheit geometrischer Integrität | – | nicht gefunden. Nur geometrisch integrale Varietäten über einem Körper (PaperLib `AlgebraicGeometry/Variety/GeometricallyIntegral.lean`) | – | – | – | – |
| 5a Räume vom Rang ≤ 2 (Atkinson–Lloyd, Eisenbud–Harris) | PaperLib `LinearAlgebra/Matrix/BoundedRankTwo.lean` | `Matrix.exists_areSubspaceEquiv_of_rank_le_two` | ja, gebaut | Apache 2.0 | wie 1a | Adapter rechteckig/Hom → n×n: 200–500 Z. |
| 5b Räume vom Rang ≤ 1 (Westwick, Atkinson–Lloyd) | PaperLib `LinearAlgebra/Matrix/BoundedRankSubspace.lean` | `Matrix.exists_areSubspaceEquiv_le_compressionSubspace_of_rank_le_one` | ja, gebaut | Apache 2.0 | wie 1a | klein |
| 5c Flanders-Schranke, Meshulam | PaperLib `LinearAlgebra/Matrix/Meshulam.lean` | `Matrix.finrank_le_mul_max_of_forall_rank_le` | ja, gebaut | Apache 2.0 | wie 1a | klein |
| 5d Atkinson–Lloyd allgemein (primitive Räume, Rang ≤ r) | – | nicht gefunden | – | – | – | – |
| 6 untere Schranken für Matrixmultiplikation | Formal Papers: Landsberg–Ottaviani (`formal-papers-2015/journals/toc-v011a011`) | `Papers.toc_v011a011.theorem_1_1_mul` (Grenzrang über ℂ) | laut `formalization.yaml` ja; nicht gebaut | Apache 2.0 (Code), Quelle CC BY 3.0 | PaperLib `v4.36.0` | nicht gebraucht |

## 3. Die Bausteine im Einzelnen

### 3.1 Segre- und projektiver Dimensionssatz

**Vorhanden in PaperLib.** Der Beweisweg ist genau die Skizze aus Machbarkeit §2.2:
- Segre-Teilalgebra und Quotientenabbildung;
- Transzendenzgrad und Krull-Dimension |σ| + |τ| − 1;
- Krull-Höhensatz und Nullstellensatz;
- Rang-eins-Punkte.

Die Aussage lautet (Signatur aus der Quelle, nur als Zitat):

```
MvPolynomial.exists_segre_eval_eq_zero_of_lt :
  ∀ {K σ τ} [Field K] [IsAlgClosed K] [Finite σ] [Finite τ] [Nonempty σ] [Nonempty τ] {k : ℕ},
    k < Nat.card σ + Nat.card τ - 1 →
    ∀ {ℓ : Fin k → MvPolynomial (σ × τ) K}, (∀ t, (ℓ t).IsHomogeneous 1) →
      ∃ a b, a ≠ 0 ∧ b ≠ 0 ∧ ∀ t, eval (fun p => a p.1 * b p.2) (ℓ t) = 0
```

Mit c = k und |σ| = dim V, |τ| = dim W ist k < dim V + dim W − 1 dasselbe wie c ≤ dim V + dim W − 2. Die Fassung `…_of_isHomogeneous_of_lt` erlaubt Formen beliebigen positiven Grades in den z_{ij}. Der Dateikopf vermerkt einen Schärfezeugen: drei Formen über `AlgebraicClosure ℚ` bei |σ| = |τ| = 2. Ebenfalls vorhanden und gebaut ist der projektive Schnittsatz für Hyperflächen: weniger als n homogene Formen positiven Grades in n Variablen haben über K̄ eine Nullstelle ≠ 0. Dazu kommt das Höhenkriterium dahinter.

**Für (KD) bei Δ = 0** genügt die bilineare Fassung: Inzidenz über K̄ plus Lemma 2.7 (Machbarkeit §2.3, Schritt 2).

**Für (7) nicht ausreichend.** (7) braucht nach S1 §4.4 den dreifachen Segre-Raum ℙ(X) × ℙ(Y) × ℙ^{a−1} und eine untere Dimensionsschranke für den gemeinsamen Nullort. Mit der bilinearen Fassung allein geht das nicht: Man müsste y ⊗ t als Rang-eins-Element in Y ⊗ U erzwingen, und dafür gibt es pro Koordinate von x eigene quadratische Formen. Die Zählung stimmt dann nicht mehr. Der Eigenbau einer trilinearen Fassung folgt aber dem Muster von PaperLib:
- `segreSubalgebra` für drei Faktoren mit ausgeglichenem Tridegree;
- Quotientenabbildung und Transzendenzgrad |σ| + |τ| + |υ| − 2;
- Krull-Dimension;
- dann dasselbe Höhen- und Nullstellensatz-Argument.

Die Dimensionsformel für endlich erzeugte Algebren liefert TauCeti. Ich schätze 800–1500 Zeilen, Risiko mittel: Die Vorlage existiert und baut.

**Für (DG) fehlt alles** außer dem Fall der 2×2-Minoren.

### 3.2 Linearer Kneser

Für den linearen Kneser habe ich in keiner Quelle etwas gefunden:
- weder unter den Namen Mirandola, Zémor, Bachoc, Hou, Leung, Xiang;
- noch über die Begriffe „Stabilisator“, „Produkt von Unterräumen“, „Schur-Produkt“ oder „Sternprodukt“ in Verbindung mit `finrank`.

arXiv:1501.06419 ist nicht unter den Arbeiten von Formal Papers. Formal Papers nimmt nur Arbeiten mit freizügiger Lizenz auf (README), das mag der Grund sein.

Der Gruppen-Kneser liegt zweimal vor:
- in PaperLib mit e-Transformation und Stabilisator-API (1300 Zeilen, gebaut);
- in MiscYD (Bakšys–Dillies).

Für Satz 3.3 taugt er höchstens als Gliederungsvorlage. Die lineare e-Transformation und der Übergang über K(t) für endliche Körper bleiben neu.

### 3.3 Hilbertfunktionen

**MAC-K** (`fable-schur-stabilitaet.md` §6.1) benutzt Macaulay in der Form h_b(3) ≤ h_2^{⟨2⟩}, mit h_b(j) = dim A^j b und dim A = 4. Das ist die Hilbertfunktion eines homogenen Ideals in K[X₀, …, X₃]: der Kern von Sym(A) → ⊕_j A^j b. Also passt `MvPolynomial.hilbertFun_add_one_le_macaulayUpper` mit n = 3. Der Adapter muss drei Dinge leisten:
- das Ideal definieren;
- Homogenität zeigen;
- `hilbertFun` mit dim A^j b gleichsetzen.

Gotzmann (S13) braucht MAC-K nur für die Verschärfung bei h₂ = 7. Für die beiden Ketten [7,4,2] und [8,4,2] wird die Verschärfung nach §6.1 nicht gebraucht.

**(MAC2)** (`fable-333-plus-eins.md` §4.2) leitet Fable ohne Macaulay her: dim V_{j+1} ≤ dim V_j + ⌊dim V_j/(j+1)⌋, mit (GI), Vertauschbarkeit und |F| ≥ j + 1. Der Fund ändert dort nichts.

### 3.4 Kurven und Flächen (⟨5,2,5⟩, Zustand 71)

Zustand 71 braucht nach Machbarkeit §4:
- simultane Triangulierung;
- deg Γ_z ≤ 5;
- p_a ≤ 1 über das Hilbert-Polynom;
- Riemann–Roch auf elliptischen, nodalen und kuspidalen Quintiken;
- Bézout;
- die Flächen minimalen Grades in ℙ⁴;
- Schnittzahlen auf F₁ und F₃.

Davon gibt es:
- Riemann–Roch nur für Funktionenkörper. Das ist die Normalisierung, nicht die singuläre Quintik.
- ein abstraktes Geschlecht dim H¹(𝒪_X). Seine Endlichkeit für eigentliche Schemata ist dort Voraussetzung, nicht Satz.
- die generische Flachheit.

Es fehlen das Hilbert-Polynom projektiver Kurven samt p_a, GLP, die Flächenklassifikation und die Offenheit geometrischer Integrität. Bézout habe ich nicht gezielt gesucht; in den Stichproben unter `AlgebraicGeometry/` war er nicht dabei.

### 3.5 Matrizenräume beschränkten Rangs

`Matrix.exists_areSubspaceEquiv_of_rank_le_two` lautet:

> Über einem unendlichen Körper ist jeder Unterraum V ⊆ M_n(K), dessen Elemente alle Rang ≤ 2 haben, links-rechts-äquivalent zu einem Unterraum eines der folgenden: Kompressionsraum (2,0), (0,2), (1,1) oder der schiefsymmetrische 3×3-Raum.

Das ist die Trichotomie, die Fable für 82/κ = 2 als „vermutet (Literatur aus dem Gedächtnis)“ führt (`fable-schur-stabilitaet.md`, Tabelle §9). Formuliert ist sie für quadratische Matrizen. Rechteckige Räume oder Räume in Hom(U, W) muss man durch Auffüllen mit Nullen einbetten. Danach ist die Äquivalenz zurückzuübersetzen. Dazu kommen Rang ≤ 1 über jedem Körper und Flanders/Meshulam über jedem Körper.

## 4. Unser Gebiet in Formal Papers

Durchsucht habe ich Titel und Autoren aller 24 807 Arbeiten (Stand 16.12.2026; die Arbeiten aus 2026 reichen bis arXiv 2611.x). Nach Arbeiten zu unteren Schranken für Matrixmultiplikation, Tensorrang und Bilinearkomplexität suchte ich zusätzlich mit Stichwörtern.

**Formalisiert und einschlägig:**

| Arbeit | Ort | Inhalt in Lean | Axiome (`formalization.yaml`) | Berührt uns? |
|---|---|---|---|---|
| Landsberg–Ottaviani, *New Lower Bounds for the Border Rank of Matrix Multiplication*, ToC 11 (2015) | `formal-papers-2015/journals/toc-v011a011` | `theorem_1_1_mul`: n·l·(n+m−1) ≤ m · R̲(⟨m,n,l⟩) für n ≤ m, über ℂ; Koszul-Abflachungen, R̲(⟨3,3,3⟩) ≥ 15; Brücke zu `Cslib.Tensor.mm` | Standard (nicht gebaut) | Nein. Für ⟨3,2,m⟩ gibt das R̲ ≥ 8m/3, weit unter 24k + 11 bzw. Yang. Kein Widerspruch (R̲ ≤ R), keine Vorwegnahme |
| Tichavský, *Characterization of Decomposition of Matrix Multiplication Tensors* (arXiv:2104.05323) | `formal-papers-2021/arxiv/2104.05323` | Struktur von Zerlegungen | Standard (nicht gebaut) | Nein, nach Kurzlesung |
| Bläser–Lysikov, *On degeneration of tensors and algebras* (arXiv:1606.04253) | `formal-papers-2016/arxiv/1606.04253` | Entartung | Standard (nicht gebaut) | Nein |
| J. Stapleton, *A 60-Addition, Rank-23 Scheme for 3x3* (arXiv:2508.03857) | `formal-papers-2025/arxiv/2508.03857` | ein Verfahren (obere Schranke) | Standard (nicht gebaut) | Nein (anderes Format, obere Schranke) |

**Nicht formalisiert:**
- Yang (arXiv:2609.14393);
- Tsyganov–Parkina–Samsonov–Rakhuba (arXiv:2609.22054);
- Bläser 1999 und 2003;
- Landsbergs Arbeiten zum Rang (nur die obige zum Grenzrang);
- Stapletons Arbeit zu unteren Schranken (Zenodo);
- Wu–Peng (Hexagon 2612.00461);
- Alekseev–Nazarov 2019;
- Mirandola–Zémor (arXiv:1501.06419).

**Weitere Treffer:** cslib-frontier hat `Cslib.Tensor.mm` und `Cslib.Tensor.Rank` mit asymptotischen oberen Schranken (`RectangularMM.lean`), aber keine exakten unteren Schranken kleiner Formate.

Unter den 188 Megatheoremen von PaperLib betrifft keines unsere Bausteine. Ich habe die vollständige Namensliste durchgesehen.

## 5. Wege der Übernahme

Für alles Gefundene gilt Apache 2.0, also nach 11.3: Übernahme erlaubt, mit Quelle und Lizenz in `lit/LIZENZEN.md` und im Dateikopf. Zwei Wege:

1. **Lake-Abhängigkeit.** `formal-papers` bei `6fbdced…` einbinden, als Verweis statt Kopie. Das zieht TauCeti, cslib und cslib-frontier nach, alle auf unserem Mathlib `fc4f59e`. Kein Versionssprung nötig.
   - **Kosten:** Der Importabschluss von `SegreDimension` umfasst 29 PaperLib-Module (22 300 Zeilen) und 328 TauCeti-Module (76 200 Zeilen); er reicht bis in die Schematheorie.
   - Ein Fremdcache war in dieser Sitzung nicht nutzbar (§0). Der Bau aus dem Quelltext dauerte trotzdem unter 30 Minuten (4 Kerne).
   - **Offene Frage:** Nimmt Palomar eine Lösung an, die außer Mathlib weitere Pakete importiert? `erkundung/palomar-formalien.md` regelt nur die Importe der `Challenge` (nur Mathlib) und verbietet Importe registrierter Projekte. Zu Fremdpaketen in der `Solution` steht dort nichts. Das muss vor diesem Weg an der Quelle geklärt werden.
2. **Herauslösen und Kopieren.** Die mathematisch nötige Kette für den bilinearen Segre-Satz umfasst etwa 5700 Zeilen in acht Dateien:
   - `SegreSubalgebra/Defs`, `SegreSubalgebra/Basic`, `SegreDimension`;
   - `IsAlgClosed/Projective`, `IsAlgClosed/Nullstellensatz`;
   - `Transcendence/RationalFunctionField`;
   - `GradedAlgebra/HomogeneousIdeal`;
   - aus TauCeti `KrullDimension/FiniteType` und `MvPolynomial/Ideal`.

   `SegreDimension` importiert zusätzlich `ProjectiveEmbeddings/Segre`, und damit die Schematheorie. Das wird für die Rang-eins-Identifikation gebraucht und wäre durch ein kurzes Lemma über Projektivierungen zu ersetzen.
   - **Schätzung:** 4000–6000 kopierte und gekürzte Zeilen in einem Lauf, plus Prüfaufwand.
   - Jede kopierte Datei unterliegt der Palomar-Grenze von 10 000 Zeilen und braucht den `module`-Kopf. PaperLib hat beides schon.

Für die Matrizenräume (5a–5c) und Macaulay (3a) sind die Importabschlüsse kleiner. Ich habe sie nicht ausgezählt.

## 6. Neuschätzung

Bezug ist die Tabelle in Machbarkeit §5. Alles vermutet. Die Zeilen zählen neu zu schreibenden Code. Die Übernahme nach §5 kommt hinzu: als Lake-Abhängigkeit fast keine eigenen Zeilen, aber die offene Palomar-Frage; als Kopie 4000–6000 Zeilen, die zu prüfen sind.

| Satz | bisher | neu | Was sich ändert |
|---|---|---|---|
| R(⟨4,4,5⟩) ≥ 44 über (7) + (KD) + Q-out + `delta_one_false` | 2600–5100 Z., 6–10 Läufe, Risiko hoch; Segre-Teil 1500–3000 | **2250–4400 Z., 5–9 Läufe, Risiko mittel bis hoch** | Bilinearer Segre-Satz fertig (Adapter 150–300). Trilinear für (7) bleibt Eigenbau, aber mit baubarer Vorlage (800–1500). Basiswechsel nach K̄ für die Konfiguration bleibt (200–500). Lemma 2.7 mit Rang-eins-Struktur (450–800), Q-out (250–400), `fourteen`-Gegenstück (200–400) und Profilbuchhaltung (200–500) unverändert. Die Vorbedingung bleibt: zuerst die Profilrechnung aus Machbarkeit §2.3 von einem zweiten Leser nachrechnen lassen |
| (KD) bei Δ = 0 allein | 450–800 zusätzlich zum Segre-Satz (1500–3000) | **800–1600 Z., 2–3 Läufe, Risiko mittel** | Segre bilinear liegt vor. Es bleiben Adapter, Basiswechsel und Lemma 2.7 |
| (K-DG) und Stapleton + 2 in Bereichen | 3500–6500 | **2100–4600 Z. plus Bereichsrechnung je Familie (500–1500)** | Nur der (KD)-Anteil wird billiger. Linearer Kneser (800–1500) fehlt weiter überall |
| ⟨3,3,m⟩ ≥ 6m + 2 (m ≥ 7, Fable) | 3000–5000 (Fable §9) | **unverändert 3000–5000** | (MAC2) braucht Macaulay nicht. Für (AS), Lemma A und Lemma B habe ich keine fremden Bausteine gefunden |
| MAC-K (⟨4,2,m⟩, Ketten [7,4,2], [8,4,2]) | nicht geschätzt | **300–600 Z. Adapter auf `hilbertFun_add_one_le_macaulayUpper`** | Macaulay liegt vor. Die Gotzmann-Verschärfung bleibt offen |
| ⟨5,2,5⟩ ≥ 39 | linearer Teil 1500–3000; Zustände 71/75/82 nicht absehbar | **Zustand 71: unverändert nicht absehbar. Zustand 82 bei κ = 2: Rang-≤-2-Klassifikation liegt vor (Adapter 200–500)** | Varietäten minimalen Grades, Riemann–Roch auf singulären Kurven über p_a und GLP fehlen weiter. Für diesen Zeitraum bleibt es Prosa |

**Folgerung:** Der Fund verschiebt die Reihenfolge aus Machbarkeit §5 nicht, senkt aber das Risiko von Schritt 4 (Segre) deutlich. Der kürzeste neue Strang wäre:
1. (KD) bei Δ = 0 auf dem PaperLib-Satz;
2. dann die trilineare Fassung nach derselben Vorlage;
3. dann ⟨4,4,5⟩ ≥ 44.

Vor Schritt 1 ist die Palomar-Frage aus §5 zu klären. Die Wahl zwischen Abhängigkeit und Kopie hängt davon ab.

## 7. Grenzen dieser Bestandsaufnahme

- **Treffsicherheit der Suche:** Die Suche war textbasiert, über Namen, Kopfkommentare und Literaturverweise. Ein Satz unter fremdem Namen und ohne Literaturverweis kann mir entgangen sein. Das gilt besonders in den 42 Periodenrepos: Dort habe ich nur Titel, Autoren und Axiomlisten gelesen, nicht die Lean-Dateien, außer bei den vier Arbeiten in §4.
- **Umfang der Prüfung:** Gebaut und mit `#print axioms` geprüft habe ich nur die Sätze mit „gebaut“ in §2. Ob ihre Aussagen dem Gemeinten entsprechen, habe ich an den Signaturen gelesen, nicht nach Abschnitt 5 geprüft.
- **Zeilenzahlen:** Alle Zeilenschätzungen sind Schätzungen nach dem Maßstab der Machbarkeitsanalyse (300–600 Zeilen je Lauf bei bekanntem Weg).
