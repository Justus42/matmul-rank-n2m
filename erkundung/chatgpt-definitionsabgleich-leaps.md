Außerhalb der Stufen, ungeprüft, kein Status.

# Definitionsabgleich mit Leaps in Bounds

## Lesestand und Ergebnis

**übernommen (Quelle).** Abruf: 14. Dezember 2026. Beide Zweige `main` wurden vor dem Lesen auf folgende Commits aufgelöst; die Dateien wurden anschließend über diese festen Commits gelesen.

- Eigenes Repo `Justus42/matmul-rank-n2m`: [`fea2a9f836b16a5076ab779e0d1139c4fc04384b`](https://github.com/Justus42/matmul-rank-n2m/commit/fea2a9f836b16a5076ab779e0d1139c4fc04384b).
- Leaps in Bounds `daniel-munro/leaps-in-bounds`: [`ca50e0805a58db3c587b2341baa3305013004ddb`](https://github.com/daniel-munro/leaps-in-bounds/commit/ca50e0805a58db3c587b2341baa3305013004ddb).

**hergeleitet.** Ergebnis: Teilfrage 1 schließt mathematisch. Die beiden Definitionen erfassen über ℂ dieselben zulässigen Zerlegungslängen für dasselbe Format. Die Vertauschung der ersten beiden Formatdimensionen ist eine explizite Permutation der drei Tensorfaktoren mit Transposition ihrer Indexpaare. Daher kann Teilfrage 2 bearbeitet werden. Die Gleichheit der Begriffe ist keine definitorische Gleichheit im Sinne von Lean (`rfl`), sondern eine zu beweisende Äquivalenz.

**offen.** Der Brückensatz wurde nicht in Lean implementiert, elaboriert oder kompiliert. Die vorliegende Arbeit ist ein mathematischer Definitionsabgleich, keine Gegenlesung der Pappus-Beweise, keine Prüfung der gemeinsamen Mathlib-/Toolchain-Kompatibilität und keine Aussage über die Annahme eines Zertifikats durch Leaps in Bounds. Beide Repos blieben unverändert; keine Kontaktaufnahme oder Einreichung.

## 1. Tensor, Indexkonvention und Rangbegriff

### 1.1 Eigene Definition

**übernommen (Quelle [J1]).** `MatMulRank.BilinearAlgorithm K n l m r` besteht aus `alpha`, `beta`, `coeff` und `correct`. Die ersten beiden sind Familien von K-linearen Funktionalen auf Matrizen der Größen n×l und l×m, die dritte eine Familie von n×m-Matrizen. Die Korrektheitsbedingung ist für alle A und B

$$AB=\sum_{t\in\mathrm{Fin}(r)}\alpha_t(A)\beta_t(B)C_t.$$

`MatMulRank.tensorRank K n l m` ist `sInf {r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}`. Die Quelle nennt den Schulbuchalgorithmus der Länge n·l·m als Grund für Nichtleerheit der Menge.

### 1.2 Leaps-Definition

**übernommen (Quelle [L1]).** `LeapsInBounds.MatMulRank.IsDecomposition` benutzt die drei Koeffizientenfamilien

- `u : Fin r → Fin n → Fin m → ℂ`,
- `v : Fin r → Fin m → Fin p → ℂ`,
- `w : Fin r → Fin p → Fin n → ℂ`.

Die Kontraktionsgleichung in der Definition lautet mathematisch

$$\sum_t u_t(i,j)v_t(j',k)w_t(k',i')
=\begin{cases}1 & j=j',\ k=k',\ i'=i,\\0&\text{sonst}.\end{cases}$$

`HasDecomposition n m p r` quantifiziert existenziell über diese drei Familien. `LowerBound n m p a` bedeutet `∀ r, HasDecomposition n m p r → a ≤ r`. `UpperBound n m p a` bedeutet `∃ r ≤ a, HasDecomposition n m p r`. Leaps definiert hier also keine separate natürliche Rangzahl; die Schranken werden unmittelbar über Zerlegungslängen ausgedrückt.

### 1.3 Vergleich bei unverändertem Format

**hergeleitet.** Zur Vermeidung der Namenskollision sei das Format (n,l,m) in unserer Notation und (n,l,m) nach Ersetzung der Leaps-Variablennamen (n,m,p) durch (n,l,m). Sei E_{ij} die Matrixeinheit in der jeweils benötigten Matrixgröße. Aus einem eigenen Algorithmus der Länge r erhält man

$$u_t(i,j)=\alpha_t(E_{ij}),\qquad v_t(j',k)=\beta_t(E_{j'k}),\qquad w_t(k',i')=C_t(i',k').$$

Setzt man A=E_{ij} und B=E_{j'k} in `correct` ein und wertet die Matrixgleichung an (i',k') aus, so erhält man exakt die Leaps-Gleichung: Das Produkt der Matrixeinheiten besitzt dort den Wert 1 genau dann, wenn j=j', k=k' und i'=i. Die Umkehr der Indizes im dritten Faktor (k',i') ist somit beabsichtigt und kein Unterschied im Tensor.

**hergeleitet.** Umgekehrt definiert eine Leaps-Zerlegung die linearen Funktionale und Ausgabematrizen durch

$$\alpha_t(A)=\sum_{i,j}u_t(i,j)A_{ij},\qquad \beta_t(B)=\sum_{j',k}v_t(j',k)B_{j'k},\qquad C_t(i',k')=w_t(k',i').$$

Die ersten beiden Ausdrücke sind ℂ-linear (keine Konjugation). Entwicklung des bilinearen Ausdrucks in den Matrixeinheiten und Einsetzen der Leaps-Gleichung lassen genau die Koeffizienten der gewöhnlichen Matrixmultiplikation übrig. Damit gilt `correct` für alle A,B. Insbesondere gibt es für jedes r in beiden Definitionen genau dann eine Zerlegung, wenn es in der anderen eine gibt; es ist keine Verlängerung erforderlich.

**hergeleitet.** Beide Konventionen erlauben Nullterme: Keine Definition verlangt, dass jeder der drei Faktoren eines Terms von null verschieden ist. Das ist für die Minimierung unschädlich; ein Nullterm kann entfernt werden. Beide benutzen exakte algebraische Gleichungen, nicht Grenzwerte, Approximation, symmetrische Zerlegungen oder komplexe Konjugation. Unsere Ausgangsgröße ist beliebig über Körpern definiert, Leaps hier ausschließlich über ℂ. Spezialisierung auf ℂ ist deshalb notwendig und ausreichend.

**hergeleitet.** Die Menge der zulässigen Längen ist nichtleer (ein Term pro Tripel (i,j,k) für die Matrixmultiplikation); dies umfasst auch Nullformate mit der leeren Zerlegung. Jede solche Teilmenge von ℕ besitzt ein Minimum. Also ist die eigene `sInf`-Definition die kleinste zulässige Länge. `LowerBound n l m a` ist genau die Aussage, dass dieses Minimum mindestens a ist. Die Leaps-Definition ist nicht auf minimale Zerlegungen beschränkt, was den Rangbegriff aber nicht ändert. Eine vermeintliche Vakuosität von `LowerBound` oder die Konvention `sInf ∅ = 0` spielt hier keine Rolle.

### 1.4 Permutation: ⟨3,2,m⟩ zu ⟨2,3,m⟩

**hergeleitet.** Allgemein sei (u,v,w) eine Leaps-Zerlegung für (n,l,m). Definiere für das Format (l,n,m) die drei Familien

$$\widetilde u_t(x,y)=u_t(y,x),\qquad \widetilde v_t(y,z)=w_t(z,y),\qquad \widetilde w_t(z,x)=v_t(x,z).$$

Dabei laufen x über Fin l, y über Fin n und z über Fin m. Die neue Leaps-Gleichung hat die linke Seite

$$\sum_t u_t(y,x)w_t(z,y')v_t(x',z').$$

Wegen Kommutativität der komplexen Multiplikation ist dies die alte Leaps-Gleichung mit Indexbelegung (i,j,j',k,k',i')=(y,x,x',z',z,y'). Ihre Delta-Bedingung ist x=x', z'=z und y'=y, also genau die neue Bedingung y=y', z=z' und x'=x. Dieselbe Konstruktion mit vertauschten Dimensionen kehrt die Abbildung um. Sie ist längentreu. Weder ein zusätzlicher Term noch eine Körpererweiterung ist nötig.

**hergeleitet.** Folglich sind die zulässigen Längen für unseren Algorithmus des Formats (3,2,m) genau die Leaps-Längen für (2,3,m). Für m≥3 ist (2,3,m) nichtabsteigend sortiert, also die gewünschte Katalogform. Für m<3 gilt die mathematische Äquivalenz weiterhin, aber (2,3,m) ist nicht sortiert; solche Fälle sind nicht Teil des nachfolgenden sortierten Katalogschemas. Die Leaps-Definition selbst setzt keine Sortierung voraus. Zyklische Permutation der drei Faktoren ist ebenfalls längentreu (Rotation der drei Delta-Bedingungen); zusammen mit der beschriebenen Transposition ergibt das alle sechs Formatpermutationen. Für die verlangte Brücke genügt allein die Transposition der ersten beiden Dimensionen.

**hergeleitet.** Teilfrage 1: geschlossen. Kein Unterschied im Rangbegriff, keine verbleibende Indexabweichung. Die Abbruchregel greift nicht.

## 2. Brückensatz und Anwendung auf lower_all und rank_16

### 2.1 Vorgeschlagene Lean-Aussage

**hergeleitet.** Der folgende Brückensatz ist allgemein für die Vertauschung der ersten beiden Dimensionen formuliert. Die vollständig qualifizierten Namen stammen aus [J1] und [L1]. Es handelt sich bewusst nur um eine Theoremsignatur, nicht um eine kompilierbare Deklaration mit Beweisrumpf.

```lean
theorem leaps_lowerBound_swap_iff (n l m a : ℕ) :
    LeapsInBounds.MatMulRank.LowerBound l n m a ↔
      a ≤ MatMulRank.tensorRank ℂ n l m
```

**hergeleitet.** Beweisskizze (kein Lean-Beweis): Zunächst die längentreue Äquivalenz zwischen `HasDecomposition l n m r` und `Nonempty (MatMulRank.BilinearAlgorithm ℂ n l m r)` aus 1.3–1.4 formalisieren. Für die Hinrichtung den Leaps-LowerBound auf einen Algorithmus minimaler Länge anwenden (die Ranglänge ist wegen Nichtleerheit der Längenmenge erreicht). Für die Rückrichtung jede Leaps-Zerlegung in einen Algorithmus derselben Länge r umwandeln und die Ungleichung `tensorRank ℂ n l m ≤ r` mit der vorausgesetzten Ranguntergrenze kombinieren. Die eigentliche mathematische Arbeit ist der Transport der Koeffizienten; für das Infimum genügt die Ordnungstheorie von ℕ.

### 2.2 Zielaussagen in Leaps-Form

**übernommen (Quelle [J2], [J3]).** `MatMulRank.lower_all (K : Type u) [Field K] (m : ℕ)` hat die Aussage `165 * m ≤ 34 * tensorRank K 3 2 m`. `MatMulRank.rank_16 (K : Type u) [Field K]` hat die Aussage `tensorRank K 3 2 16 = 79`. Beide sind ohne zusätzliche Körperhypothese auf ℂ spezialisierbar.

**hergeleitet.** Aus `lower_all` folgt für natürliche Zahlen R und m aus 165m≤34R die ganzzahlige Untergrenze R≥⌈165m/34⌉=(165m+33)/34, wobei die letzte Division die natürliche Division ist. Der Summand 33 ist wichtig: Die bloße Division `165 * m / 34` wäre nur die Abrundung. Zusammen mit 2.1 erhält man folgende vorgeschlagene Zielsignaturen (m≥3 dient ausschließlich der sortierten Katalogform):

```lean
theorem leaps_lower_all (m : ℕ) (hm : 3 ≤ m) :
    LeapsInBounds.MatMulRank.LowerBound 2 3 m
      ((165 * m + 33) / 34)

theorem leaps_rank_16_lower :
    LeapsInBounds.MatMulRank.LowerBound 2 3 16 79
```

**hergeleitet.** Beweisskizze: Für `leaps_lower_all` spezialisiert man `MatMulRank.lower_all` auf ℂ, benutzt die aufgerundete natürliche Untergrenze und dann die Rückrichtung des Brückensatzes. Für `leaps_rank_16_lower` liefert die Gleichheit aus `MatMulRank.rank_16` direkt `79 ≤ tensorRank ℂ 3 2 16`; anschließend wieder die Rückrichtung. Die separate 79er-Aussage ist stärker als die aus `lower_all` bei m=16 folgende Untergrenze ⌈2640/34⌉=78. Leaps verwendet für einen einzelnen Katalogeintrag eine konkret instanziierte `LowerBound`-Aussage. Das allgemeine Schema ist dafür eine Vorlage, keine Aussage über das Einreichungsformat einer Familie. Der obere Teil der exakten Rangaussage ist nicht Gegenstand dieses Auftrags.

**übernommen (Quelle [J2], [J3]).** `ChallengePappus.lean` enthält die maßgeblichen Aussagen mit `sorry` und wiederholt die gemeinsamen Definitionen. `SolutionPappus.lean` importiert `MatMulRank.Definitions`, nicht `ChallengePappus`, und deklariert die gleichnamigen Sätze mit Beweisrümpfen. Eine spätere Brücke muss die Lösungsseite (`MatMulRank.SolutionPappus`) mit den Leaps-Definitionen zusammenführen, statt die `sorry`-Aussagen der Challenge als Beweisgrundlage zu benutzen. In diesem Auftrag wurden die beiden einschlägigen Lösungsdeklarationen gelesen, nicht ihre gesamte transitive Beweiskette geprüft.

**offen.** Lean-Elaboration und axiomatische Prüfung der Brücke, gemeinsamer Build-Kontext und gegebenenfalls nötige Importanpassungen bleiben einer späteren Formalisierung vorbehalten. Keine neue Lean-Datei, kein Beweis, keine Repo-Änderung und keine Einreichung.

## Quellen (festgeschriebene Lesestände)

**übernommen (Quelle).** [J1] [`lean/MatMulRank/Definitions.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/fea2a9f836b16a5076ab779e0d1139c4fc04384b/lean/MatMulRank/Definitions.lean), Deklarationen `BilinearAlgorithm`, `tensorRank`; Blob `4d6e3167f22264304f87d393e94587b2b7cbeca2`.

**übernommen (Quelle).** [J2] [`lean/MatMulRank/ChallengePappus.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/fea2a9f836b16a5076ab779e0d1139c4fc04384b/lean/MatMulRank/ChallengePappus.lean), gemeinsame Definitionen, `lower_all`, `rank_16`; Blob `43f490d63db8e5528eb4b1942a458a21bdb2d6f7`.

**übernommen (Quelle).** [J3] [`lean/MatMulRank/SolutionPappus.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/fea2a9f836b16a5076ab779e0d1139c4fc04384b/lean/MatMulRank/SolutionPappus.lean), Zeilen 1–90, insbesondere Importstruktur, `rank_16` und `lower_all`; Blob `752c7036dc84500bf3bbdef2f9a88e0ad2780fb7`.

**übernommen (Quelle).** [L1] [`formal/LeapsInBounds/Statements/MatMulRank.lean`](https://github.com/daniel-munro/leaps-in-bounds/blob/ca50e0805a58db3c587b2341baa3305013004ddb/formal/LeapsInBounds/Statements/MatMulRank.lean), `IsDecomposition`, `HasDecomposition`, `LowerBound`, `UpperBound`; Blob `c142b0a32ede8dd342201afbdbc30d0615d1603a`.
