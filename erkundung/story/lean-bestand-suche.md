Außerhalb der Stufen, ungeprüft, kein Status.

# Vorhandener Lean-Code für die teuren Bausteine von „plus zwei“

Auftrag: `erkundung/story/auftrag-lean-bestand-suche.md`. Lesestand im Repo: `main` bei Commit `132ce02020da2c94cddf85c14214a6641bf874b2` (18.12.2026). Suchstand: 18.12.2026.

| Baustein | Fund | Lizenz | Abdeckung | Ersparnis (geschätzt) |
|---|---|---|---|---|
| R2 (Segre, bilinear) | PaperLib (Google DeepMind, `formal-papers`): `MvPolynomial.exists_segre_eval_eq_zero_of_lt` in `PaperLib/AlgebraicGeometry/LinearSystem/SegreDimension.lean` | Apache-2.0 | bilinearer Segre-Satz vollständig: weniger als dim V + dim W − 1 Linearformen auf V ⊗ W haben über K̄ eine gemeinsame Nullstelle a ⊗ b mit a ≠ 0, b ≠ 0 | 600–1 200 Zeilen, wenn die Abhängigkeit tragbar ist (§2.1) |
| R2 (Segre, trilinear, S1 (7)) | kein fertiger Satz; Bausteine in derselben Datei und in `PaperLib/FieldTheory/IsAlgClosed/Projective.lean` | Apache-2.0 | Vorlage: Segre-Teilalgebra, ihre Krull-Dimension über den Transzendenzgrad, Höhenkriterium für gemeinsame Nullstellen | 30–50 % des trilinearen Teils, etwa 300–800 Zeilen |
| R2/R3 (projektiver Dimensionssatz) | PaperLib `IsAlgClosed.exists_eval_eq_zero_of_isHomogeneous_of_card_lt` und `MvPolynomial.exists_ne_zero_mem_zeroLocus_of_height_lt` (`Projective.lean`) | Apache-2.0 | Kegelform des Dimensionssatzes: weniger homogene Formen als Variablen haben über K̄ eine gemeinsame Nullstelle ≠ 0; dazu das Kriterium Höhe < Variablenzahl | enthalten in den Zeilen oben; für R3 etwa 100–300 Zeilen |
| R3 (determinantielle Orte) | Mathlib `RingTheory/MvPolynomial/DeterminantalIdeal.lean` (am angehefteten Stand vorhanden); Tau Ceti `Matrix.uncurry_mem_zeroLocus_determinantalIdeal_iff` (`TauCeti/LinearAlgebra/Matrix/Rank/Closed.lean`) | Apache-2.0 | nur Definitionen und „Rang ≤ r genau dann, wenn alle (r+1)-Minoren verschwinden“; die Kodimension (m−r)(n−r) fehlt überall | 50–150 Zeilen; der teure Kern bleibt |
| R7 (Kneser linear, Mirandola–Zémor Satz 3.3, in F^N) | kein Fund im Setting F^N mit komponentenweisem Produkt | – | – | – |
| R7 (Vorlagen) | (a) Kneser für Gruppen: PaperLib `Finset.kneser_mul` (`PaperLib/Combinatorics/Additive/Kneser.lean`); Bakšys–Dillies `Finset.mul_kneser` in `gdahia/ExtendingPollardForTRepresentableSums`; (b) lineare e-Transformation und linearer Cauchy–Davenport in Körpererweiterungen: DeepMind `formal-papers-2024`, arXiv:2406.19026, `SubspaceProduct.lean`; `vaca22/riemann-roch-function-fields`, `RiemannRoch/LinearKneser.lean` | alle Apache-2.0 | Beweisgerüst (Dyson-e-Transformation, Stabilisator, Induktion) in verwandtem Setting, nicht der Satz selbst | 100–300 Zeilen als Vorlage |
| R13 (Profil-Buchhaltung, Restlisten) | kein Fund | – | projektspezifisch; kein externer Bestand zu erwarten | – |

Summe, grob: 1 000–2 500 der geschätzten 12 000–27 000 Zeilen, fast ganz bei R2 und damit mittelbar bei R8 und R9. Die Zahl hängt an der Entscheidung in §2.1. Alle Funde sind Lean 4. Keiner ist von mir gebaut worden (§4).

## 1. Methode

- **Mathlib:** flacher Klon von `leanprover-community/mathlib4` am Kopf `3e40c8d6c761a62ad3428a769c5a2e35c2d05d6e` (18.12.2026, Lean `v4.38.0-rc1`), dazu der im Repo angeheftete Stand `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (16.11.2026, Lean `v4.36.0`). Textsuche nach Segre, Kneser, determinantal, Krull-Dimension, Transzendenzgrad, Höhensatz, Noether-Normalisierung, e-Transformation. Offene und geschlossene Pull Requests über die GitHub-Suche, einzelne Pull Requests über `git fetch origin pull/N/head`.
- **Google DeepMind:** `google-deepmind/formal-papers` (PaperLib, Kopf `6fbdced1be1cb1154052f19f5ca64052e32dc819`, 10.12.2026), `formal-papers-2015` (Liste der arXiv-Einträge), `formal-papers-2024` (Eintrag arXiv:2406.19026, Kopf `ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3`), `google-deepmind/formal-conjectures` (Kopf `cf95275ab9c511809aadb90ee53855a2c9054188`). Dazu Tau Ceti (`TauCetiProject/TauCeti`, Kopf `29f3df25f8ea30b06c34d3f8eeb97136f1b83b55`), auf dem PaperLib aufbaut.
- **Tensorrang und Matrixmultiplikation:** `fallnlove/mm325_proof` (Tsyganov u. a., arXiv:2609.22054), `tejasvi/rank333-f2` (Tomar, arXiv:2610.11823), arXiv:2610.01639 (Rudich–Rousseau; kein Repo-Link in den arXiv-Metadaten), dazu `Sergio280/lean-kronecker-tensor-rank`, `AIV5/mmrank21`, `Myles-Li/matmul-4x4-rank-41`, `Lotus-in-Igne/rank334-f2`, `jbasdekis7/border-rank-3x3-lean`, `muse-science-researcher/tensor-geometry-333`, `thomasahle/matrix-multiplication`, `NERV-WMY/segre-generic-ranks-lean`, `erenup/segre-secant-cohen-macaulay`, `spectra-research/asymptotic-tensor-rank-semicontinuity`. Palomar über die Such-Schnittstelle `data.palomar-registry.org/api/v1/results` (Stichwörter Segre, Kneser, determinantal, tensor rank, matrix multiplication, Krull dimension, Cauchy Davenport).
- **Sonstiges GitHub:** Repo- und Code-Suche über die GitHub-Schnittstelle (Stichwörter u. a. „linear Kneser“, „Kneser Submodule“, „Mirandola“, „Zemor“, „Vosper“, „product Singleton“, „Segre IsAlgClosed“, „determinantal height“, „Eagon Northcott“). Web-Suche nach Lean-Fassungen von Hou–Leung–Xiang und des projektiven Dimensionssatzes.

Zu „Ivanov“ und „Wang“ habe ich kein Lean-Repo gefunden, das sich ihnen zuordnen lässt. Die Suche nach den Namen allein war zu unscharf.

## 2. Funde im Einzelnen

### 2.1 R2: bilinearer Segre-Satz in PaperLib

- **Link:** https://github.com/google-deepmind/formal-papers, Datei `PaperLib/AlgebraicGeometry/LinearSystem/SegreDimension.lean` (975 Zeilen), Kopf `6fbdced1…`.
- **Sätze:**
  - `MvPolynomial.exists_segre_eval_eq_zero_of_lt`: K algebraisch abgeschlossen, σ, τ endlich und nicht leer, k < |σ| + |τ| − 1, ℓ : Fin k → MvPolynomial (σ × τ) K homogen vom Grad 1. Dann gibt es a : σ → K und b : τ → K mit a ≠ 0, b ≠ 0 und ℓ t (a ⊗ b) = 0 für alle t.
  - `MvPolynomial.exists_segre_eval_eq_zero_of_isHomogeneous_of_lt`: dasselbe für homogene Formen positiven Grades.
  - `MvPolynomial.ringKrullDim_segreSubalgebra`, `height_maxIdeal_segreSubalgebra`, `trdeg_fractionRing_segreSubalgebra`: Dimension, Höhe und Transzendenzgrad der Segre-Teilalgebra sind |σ| + |τ| − 1.
  - `exists_three_linearForms_segre_only_trivial_algClosure_rat`: Schärfe an einem Beispiel über dem Abschluss von ℚ.
- **Versionen:** Lean `v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, Tau Ceti `d91980bdc255e6e50506be147ad9bcb88eb9fcc0`, dazu cslib und cslib-frontier. Toolchain und Mathlib-Stand sind **dieselben wie in `lean/` dieses Repos**.
- **Lizenz:** Apache-2.0 (Dateikopf „The PaperLib contributors“, `LICENSE` des Repos). Tau Ceti ebenfalls Apache-2.0. Nach Protokoll 11.3 ist eine Übernahme erlaubt, mit Quelle und Lizenz in `lit/LIZENZEN.md` und im Dateikopf.
- **Abdeckung:** Das ist wörtlich die bilineare Fassung, die `erkundung/opus-machbarkeit-plus-eins-paket.md` §2.1 als gemeinsamen Engpass nennt („c Bilinearformen auf V × W mit c ≤ dim V + dim W − 2 haben über K̄ eine gemeinsame Nullstelle mit x ≠ 0 und y ≠ 0“). Der Beweis folgt der dort skizzierten Route: Segre-Teilalgebra, Höhe des maximalen Ideals, Krull, Nullstellensatz. Er trägt die bilineare Inzidenz von (KD) (R8) und den bilinearen Teil von R2. Die trilineare Fassung für S1 (7) liefert er nicht (§2.2).
- **Prüfstand der Quelle:** Nach README von `formal-papers` sind alle Inhalte KI-erzeugt und „agent-reviewed“, ohne menschliche Durchsicht. Unbewiesene Literatursätze tragen dort das Attribut `@[megatheorem]` und ein privates Axiom. Im Import-Abschluss von `SegreDimension.lean` (29 PaperLib-Module, rund 22 000 Zeilen; mit Tau Ceti 640 Module, rund 200 000 Zeilen am Kopf von Tau Ceti) finde ich per Textsuche kein `megatheorem`, kein `sorry` und kein `axiom`. Der Dateikopf sagt: „All results are proved unconditionally under standard Lean axioms“. Gebaut und mit `#print axioms` geprüft habe ich das nicht.
- **Risiko Abhängigkeit:** Der Import-Abschluss ist groß, weil die Datei auch die schematheoretische Segre-Einbettung und Teile der reellen algebraischen Geometrie aus Tau Ceti zieht. Für den Satz selbst wird vermutlich nur ein Bruchteil gebraucht. Zwei Wege:
  1. PaperLib als Lake-Abhängigkeit einbinden (Verweis statt Kopie). Das bringt Tau Ceti, cslib und cslib-frontier mit. Die Aussagen-Dateien des Repos dürfen nach Protokoll nur Lean-Kern und Mathlib benutzen; ob eine Beweisdatei im Hauptbaum weitere Bibliotheken importieren darf und ob der Comparator damit umgeht, ist eine Frage an Justus.
  2. Die nötigen Teile kopieren und ausdünnen (Apache erlaubt das). Wie viel davon übrig bleibt, weiß ich nicht. Ein Probelauf, der nur die Kette bis `exists_segre_eval_eq_zero_of_lt` gegen reines Mathlib baut, würde es zeigen.
- **Ersparnis:** Die Gesamtdarstellung setzt für R2 1 500–3 000 Zeilen an, für bilinear und trilinear zusammen. Ich schätze den bilinearen Anteil auf 600–1 200 Zeilen. Sie entfallen bei Weg 1 fast ganz. Bei Weg 2 bleiben Portierungskosten, die ich nicht beziffern kann.

### 2.2 R2 trilinear und R3: Werkzeuge in PaperLib und Tau Ceti

- **`PaperLib/FieldTheory/IsAlgClosed/Projective.lean`** (479 Zeilen, Apache-2.0, gleicher Stand):
  - `MvPolynomial.exists_ne_zero_mem_zeroLocus_of_height_lt`: Ein Ideal I in K[σ] mit Höhe < |σ| hat über jedem algebraisch abgeschlossenen Oberkörper eine Nullstelle ≠ 0.
  - `IsAlgClosed.exists_eval_eq_zero_of_isHomogeneous_of_card_lt`: Weniger homogene Formen positiven Grades als Variablen haben eine gemeinsame Nullstelle ≠ 0.
  - `MvPolynomial.projective_nullstellensatz_tfae`: projektiver Nullstellensatz.
  Das ist die Kegelform des projektiven Dimensionssatzes für den vollen projektiven Raum. Den Satz „dim (X ∩ H₁ ∩ … ∩ H_c) ≥ dim X − c“ für eine beliebige Varietät X gibt es dort nicht als eigenen Satz. Für X = Segre-Kegel steckt er im Beweis von §2.1.
- **Trilinear:** Eine Segre-Teilalgebra mit drei Faktoren und ihre Dimension |σ| + |τ| + |υ| − 2 finde ich nirgends. `PaperLib/FieldTheory/Finite/NormSystem.lean` behandelt den r-fachen Segre-Würfel (ℙ¹)^r, nur mit Faktoren der Dimension 2 und für Bézout-Schranken. Das ist keine Vorlage für (7). `PaperLib/NumberTheory/Height/ProjectiveMorphism.lean` hat `segrePi` (Mehrfach-Segre-Abbildung) nur als injektive Abbildung, ohne Dimensionstheorie. Der Beweis von §2.1 lässt sich nach meiner Lesung auf drei Faktoren übertragen: Monom-Bijektion, Transzendenzgrad, Höhe, Krull. Das wäre neuer Code, mit §2.1 als Vorlage.
- **Tau Ceti `TauCeti/RingTheory/KrullDimension/FiniteType.lean`:** Krull-Dimension einer endlich erzeugten Algebra über einem Körper gleich Transzendenzgrad (für Bereiche), invariant unter Körpererweiterung. Das ist der Punkt „dim = Transzendenzgrad“, den `opus-machbarkeit-plus-eins-paket.md` §2.2 in Mathlib nicht fand. `TauCeti/RingTheory/KrullDimension/Integral.lean` enthält die Invarianz unter ganzen Erweiterungen. In Mathlib liegt sie als offener Pull Request 41904 (`Mathlib/RingTheory/KrullDimension/Integral.lean`, Autor rshlyakh, Stand 29.11.2026), nicht gemergt.
- **R3, determinantielle Orte:**
  - Mathlib `Mathlib/RingTheory/MvPolynomial/DeterminantalIdeal.lean` (Jiabai Wang, 2026, Apache-2.0): `Matrix.mvPolynomialMinor`, `MvPolynomial.determinantalIdeal`, `fg_determinantalIdeal`, `map_determinantalIdeal`. Die Datei liegt schon am angehefteten Stand `fc4f59e`. Offener Pull Request 46997 ergänzt Monotonie in der Minorengröße (`mono_determinantalIdeal`, `determinantalIdeal_le_of_card_le`).
  - Tau Ceti `TauCeti/LinearAlgebra/Matrix/Rank/Closed.lean`: `uncurry_mem_zeroLocus_determinantalIdeal_iff`, die Nullstellenmenge des Ideals der t-Minoren ist die Menge der Matrizen vom Rang < |t|; dazu Zariski-Abgeschlossenheit von Rangbedingungen für lineare Familien.
  - PaperLib `PaperLib/AlgebraicGeometry/ProjectiveEmbeddings/Segre.lean`: `range_segre_eq_zeroLocus_determinantalIdeal` (Segre-Bild = Nullstellen der 2 × 2-Minoren), `mem_secantLocus_range_segre_iff_rank_le` (k-Sekanten = Rang ≤ k).
  - **Nicht gefunden:** Höhe oder Kodimension des determinantiellen Ideals ((m − r)(n − r)), Dimension der determinantiellen Varietät, Vektorbündel über einer offenen Teilmenge. Das ist der Kern von R3 und bleibt offen. Ein naheliegender Weg wäre die Inzidenzvarietät {(A, U) : U ⊆ ker A} mit der Dimensionsrechnung aus §2.1. Dafür gibt es keine Vorlage.
- **Ersparnis:** trilinear 300–800 Zeilen (Vorlage), R3 50–150 Zeilen (Definitionen, Rang-Minoren-Äquivalenz). Den teuren Teil von R3 deckt kein Fund.

### 2.3 R7: Kneser linear

**Mirandola–Zémor Satz 3.3 selbst:** kein Fund. Gesucht habe ich unter dem Namen, unter „product Singleton“, unter Schur- bzw. komponentenweisem Produkt von Codes und unter „Kneser“ zusammen mit `Submodule`. `formal-papers-2015` enthält weder arXiv:1501.06419 noch arXiv:1501.00602 (Bachoc–Serra–Zémor, Vosper für Körpererweiterungen). Das sage ich nur nach der Liste der Verzeichnisnamen.

**Verwandte Funde, als Vorlage brauchbar:**

1. **Kneser für endliche Mengen in kommutativen Gruppen.**
   - PaperLib `Finset.kneser_mul`, `kneser_quotient_mul`, `PaperLib/Combinatorics/Additive/Kneser.lean` (1 352 Zeilen), Apache-2.0, Lean `v4.36.0`, Mathlib `fc4f59e`.
   - Bakšys–Dillies `Finset.mul_kneser`, `Finset.mul_strict_kneser` in https://github.com/gdahia/ExtendingPollardForTRepresentableSums, `ExtendingPollardForTRepresentableSums/Kneser/Kneser.lean` (537 Zeilen) und `MulStab.lean` (417 Zeilen), Kopf `a8c8de3accd525025d9c5c17c9018b8a0d6dd57e`, Apache-2.0, Lean `v4.36.0`, Mathlib `fc4f59e`. Die Datei stammt ursprünglich aus LeanCamCombi; dort ist sie am heutigen Kopf nicht mehr. Der Mathlib-Pull Request 18000 („Kneser's addition theorem“) ist geschlossen und nicht gemergt.
   - Mathlib selbst hat nur die schwache nicht-kommutative Fassung und Hamidoune–Freiman–Kneser in `Combinatorics/Additive/VerySmallDoubling.lean` sowie `ETransform.lean`.
2. **Lineare e-Transformation und linearer Cauchy–Davenport für Unterräume einer Körpererweiterung E/F.**
   - DeepMind `formal-papers-2024`, Eintrag arXiv:2406.19026 (Santonastaso, „Completely decomposable rank-metric codes“), https://github.com/google-deepmind/formal-papers-2024/tree/main/arxiv/2406.19026, Dateien `Papers/arxiv_2406_19026/SubspaceProduct.lean` (643 Zeilen; `finrank_eTransform_add`, `subspaceMul_eTransform_le`, `finrank_subspaceMul_ge_add_sub_one`, Stabilisator als Zwischenkörper `subspaceStabIntermediateField`), `BachocSerraZemorDescent.lean` (`linear_cauchy_davenport`), `BachocSerraZemor.lean` (`bachocSerraZemor_criticalPair_part1`).
   - Apache-2.0. `formalization.yaml`: `sorry_count: 0`, Axiome nur `propext`, `Classical.choice`, `Quot.sound`, Status „agent-reviewed“. Lean `v4.36.0`, PaperLib `73c76b4ba5589d4214cc55baeacc7d3984d29c86`, Tau Ceti `d91980b…`.
   - Einschränkung: Der Grad [E : F] ist prim, also ist der Stabilisator trivial. Das ist der Cauchy–Davenport-Fall, nicht Kneser mit Stabilisator.
3. **Linearer Cauchy–Davenport über einem vollen Konstantenkörper.**
   - `FunctionField.mul_finrank` in https://github.com/vaca22/riemann-roch-function-fields, `RiemannRoch/LinearKneser.lean` (228 Zeilen, Guanghao Li), Kopf `dbca5beed1da77e2ecd1eec207d0451fa57e8aa6`, Apache-2.0, Lean `v4.31.0`.
   - Der Dateikopf nennt es die Spezialisierung von Hou–Leung–Xiang, in der der Stabilisator-Schritt entfällt.
   - Dieselbe Datei liegt auch in `yuma-mizuno/markoff-modp`, `LeanPool/lean-pool` und `CBirkbeck/AINTLIB` (vendored). Lizenzen dort habe ich nur bei den ersten beiden Repos gesehen (Datei `LICENSE` vorhanden, nicht gelesen). Maßgeblich ist der Apache-Kopf der Datei.

**Abdeckung:** Satz 3.3 lebt in F^N mit komponentenweisem Produkt. Der Stabilisator ist dort eine Unteralgebra aus Idempotenten (Lemma 2.7/2.10), nicht ein Zwischenkörper. Keine der Vorlagen trifft dieses Setting. Übertragbar sind das Induktionsgerüst (Dyson-e-Transformation auf Unterräumen, `finrank`-Buchhaltung der Transformation) und für den Stabilisator-Schritt die Struktur des Gruppenbeweises. Lemma 2.7 (disjunkte Idempotente in einer Unteralgebra von F^N) finde ich nirgends.

**Ersparnis:** 100–300 Zeilen gegenüber den angesetzten 800–1 500 für Satz 3.3, vor allem bei der e-Transformation. Für Lemma 2.7 keine.

### 2.4 R13: Profil-Buchhaltung und Restlisten

Kein Fund. Die Restlisten hängen an den Filtern dieses Projekts. Fremdcode dafür ist nicht zu erwarten. Allgemeine Werkzeuge (endliche Aufzählung mit `decide`, `Finset`-Filter) liegen in Mathlib und werden im Repo schon benutzt.

### 2.5 Durchgesehen, ohne Beitrag zu R2, R3, R7, R13

- `fallnlove/mm325_proof` (Tsyganov u. a.): zwei Dateien, Lean `v4.19.0`, ohne Lizenzdatei. Kein Segre, kein Kneser.
- `tejasvi/rank333-f2` (Tomar): Apache-2.0. `KrullDim` taucht nur in Import-Zeilen auf. Kein Treffer zu Segre, Kneser oder determinantiellen Orten.
- arXiv:2610.01639 (Rudich–Rousseau): in den arXiv-Metadaten kein Repo-Link. Ein Folgeartikel derselben Autoren mit Tomar ist arXiv:2612.19539. Lean-Code dazu habe ich nicht gesucht.
- `AIV5/mmrank21`, Apache-2.0, `MMRank/NonsingularBilinear.lean`: `finrank_right_le_one_of_nonsingular_bilinear`. Über K̄ hat eine nullteilerfreie bilineare Abbildung T × U → V mit dim T = dim V ein höchstens eindimensionales U. Elementarer Beweis über Eigenvektoren. Das ist der Sonderfall dim U = 2 des bilinearen Segre-Satzes, etwa 60 Zeilen, und mit §2.1 überholt.
- `Myles-Li/matmul-4x4-rank-41` (MIT für Code): nur lineare Algebra (`common_zero_three`: drei Linearformen auf K⁴). Das Repo bindet Material aus diesem Repo ein.
- `NERV-WMY/segre-generic-ranks-lean`: generische Ränge über ℂ über Terracini-Spannräume, ohne Lizenzdatei. Kein Dimensionssatz.
- `erenup/segre-secant-cohen-macaulay` (MIT): Zertifikate zu Rechtsinversen, keine Dimensionstheorie.
- `google-deepmind/formal-conjectures`: `FormalConjectures/Arxiv/0805.3777/TensorRank.lean` nur Aussagen mit `sorry`. `FormalConjecturesForMathlib/AlgebraicGeometry/ProjectiveSpace.lean` nur die Definition des projektiven Raums.
- Palomar: Keine Einträge zu Segre-Dimension, linearem Kneser oder determinantiellen Orten. Treffer zu „Kneser“ betreffen den Kneser-Graphen (`jtraverso/kneser-lovasz`) oder Erdős-Probleme. Die Treffer zu Tensorrang sind zum großen Teil Einträge dieses Repos.

## 3. Folgerung für die Schätzung

Der Engpass, den `opus-machbarkeit-plus-eins-paket.md` §2.1 benennt, der bilineare Segre-Satz, liegt fertig in Lean vor: auf demselben Lean- und Mathlib-Stand wie dieses Repo und unter Apache-2.0. Damit sinkt das Risiko bei R2 (bilinear) und bei der Inzidenz in R8 deutlich, falls die Abhängigkeitsfrage aus §2.1 lösbar ist. Offen bleiben die trilineare Fassung für S1 (7) mit Vorlage, die Kodimension determinantieller Orte für R3 ohne Vorlage, Mirandola–Zémor Satz 3.3 und Lemma 2.7 im Setting F^N mit Vorlagen aus anderen Settings und die Restlisten (R13). Die Gesamtschätzung von 12 000–27 000 Zeilen verschiebt sich nach meiner Rechnung um 1 000–2 500 Zeilen nach unten. Ihre teuerste und unsicherste Stelle, R3, bleibt.

Ein billiger nächster Schritt wäre ein Probelauf: die Kette bis `exists_segre_eval_eq_zero_of_lt` gegen reines Mathlib `fc4f59e` ausdünnen und messen, wie viele Zeilen übrig bleiben. Das ist Lean-Arbeit und nicht Teil dieses Auftrags.

## 4. Offenlegung

- Ich habe keinen der Funde gebaut. Sorry- und Axiomfreiheit beruhen auf Textsuche über die Quelldateien und, bei arXiv:2406.19026, auf `formalization.yaml`. Für Tau Ceti habe ich den Import-Abschluss am Kopf von Tau Ceti durchsucht, nicht an der von PaperLib angehefteten Revision `d91980b`. Zwei Module dieses Abschlusses fehlen am Kopf (umbenannt oder verschoben). Am Kopf von Tau Ceti enthalten andere, nicht importierte Dateien `sorry`.
- Die Abdeckung habe ich aus den Aussagen und Dateiköpfen gelesen, nicht aus den Beweisen. Ob die Aussage in §2.1 genau zu der Fassung passt, die R2 und R8 brauchen (Koordinaten, Grad, Körper), muss bei einer Einbindung jemand am Wortlaut von S1 und AG §2.1 nachsehen.
- Die Zeilenersparnisse sind Schätzungen. Grundlage sind die Zahlen der Gesamtdarstellung und die Dateigrößen der Funde.
- Gelesen im Repo: `CLAUDE.md`, der Auftrag, `PROTOKOLL.md` (Gliederung, Abschnitt 11.3), Kopf von `STATUS.md` und Ende von `LOG.md`, `erkundung/story/opus-gesamtdarstellung-plus-zwei.md` (Tabelle, §§2.1, 3, 4), `erkundung/opus-machbarkeit-plus-eins-paket.md` §2, Stellen zu Mirandola–Zémor in `erkundung/format-npm/antigravity-stapleton-potential.md` und `opus-gegenlesung-stapleton-kdg.md`, `versuche/V-NPM-kneser-rest-gross-j.md`, `lean/lakefile.toml` und `lean/lean-toolchain`. Prüfvermerke und Archiv habe ich nicht gelesen.
- Ein Nichtfund ist kein Beleg, dass es nichts gibt. Die GitHub-Code-Suche erfasst nur Standardzweige und lieferte bei einer Anfrage einen Serverfehler („Hou Leung Kneser“).
- Kein Fremdmodell befragt, kein Subagent.
