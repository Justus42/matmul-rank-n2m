# S8-06: Aussagen-Abgleich von `MatMulRank.lower_bound_family`

Auftrag S8-06 des Orchestrators, Prüfer nach Protokoll Abschnitt 5.1 Punkt 3 (Aussagen-Abgleich).
Gegenstand: `lean/MatMulRank/ChallengeFamily.lean` am Commit
`a1fac2ef662b52809efb2211d2ccf8635d86fe43` (Zweig `stufe8`).

## 0. Eingeblendete Einträge des Projektgedächtnisses

Mir waren ohne mein Zutun eingeblendet:

- der Index `MEMORY.md` des Projektgedächtnisses (Projekt „Matrizen-Multiplikation“). Er nennt unter
  anderem Regeln von Stufe 8 (Ziel der Stufe: Lean-Beweis der unteren Schranke 24k + 11 für
  ⟨3,2,5k+2⟩, Sammelzweig `stufe8`, Budget, zwei Fremdmodell-Anfragen für den Aussagen-Abgleich des
  Endsatzes), Rechte des Orchestrators, freigegebene Domains, Hinweise zur Bridge. Er verweist auf
  die Einträge `verfahren-datenformat` und `lean-project-ci`, deren Inhalt mir nicht eingeblendet war.
- der Einzeleintrag `aussagen-abgleich-n3` (Hinweise zu Bridge und lokalem Lean-Bau mit `YangBounds`),
- der Einzeleintrag `gemini-bridge` (Bridge-Freigaben, Zeitlimit).

Keiner dieser Einträge enthält ein Urteil zu der hier geprüften Aussage. Ich habe nichts daraus
benutzt und nichts ins Projektgedächtnis geschrieben.

## 1. Was ich gelesen habe

- `CLAUDE.md` (Arbeitsstand `main`)
- `PROTOKOLL.md`, nur Abschnitt 5 (Zeilen 313 bis 367)
- `lean/MatMulRank/ChallengeFamily.lean` am Commit `a1fac2e…` (101 Zeilen, ganz)
- `lean/MatMulRank/Challenge327.lean` am selben Commit, nur die Kopfzeilen 1 bis 12 und den Block
  zwischen `-- BEGIN SHARED DEFINITIONS` und `-- END SHARED DEFINITIONS` (maschinell ausgeschnitten
  und verglichen)
- das Log des Actions-Jobs 141390674979 (Lauf 46277096118), über die GitHub-Schnittstelle abgeholt
  und darin gezielt gesucht

Sonst habe ich keine Datei des Repos geöffnet. Um den Commit zu erreichen, habe ich den Zweig
`stufe8` per `git fetch` geholt, aber nur die beiden genannten Dateien daraus gelesen.

## 2. Was ich nicht nachsehen konnte

- Den Quelltext von Mathlib am Stand `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` habe ich nicht
  geöffnet. Die Bedeutung von `sInf` auf `ℕ`, `Field`, `→ₗ[K]`, `Matrix`, `*` und `•` gebe ich nach
  der üblichen Mathlib-Bedeutung an (siehe 3.5). Dass die vier importierten Module unter diesen Namen
  existieren und die Datei damit übersetzt, belegt das Log.
- Einen eigenen lokalen Lean-Lauf habe ich nicht gemacht; maßgeblich ist der Actions-Lauf.
- Die Kommentare in der Datei nennen auch `MatMulRank/Challenge.lean` und `MatMulRank/Definitions.lean`.
  Diese Dateien stehen nicht auf meiner Positivliste; ich habe den Block nur mit `Challenge327.lean`
  verglichen.

## 3. Abgleich

### 3.1 Der Satz

```lean
theorem lower_bound_family (K : Type u) [Field K] (k : ℕ) (hk : 1 ≤ k) :
    24 * k + 11 ≤ tensorRank K 3 2 (5 * k + 2) := by
  sorry
```

im Namensraum `MatMulRank`, also voll `MatMulRank.lower_bound_family` (Zeilen 89 bis 101).

### 3.2 Format

`BilinearAlgorithm K n l m r` hat `alpha k : Matrix (Fin n) (Fin l) K →ₗ[K] K`,
`beta k : Matrix (Fin l) (Fin m) K →ₗ[K] K`, `coeff k : Matrix (Fin n) (Fin m) K` und die Bedingung
`A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k` für alle `A : Matrix (Fin n) (Fin l) K`,
`B : Matrix (Fin l) (Fin m) K`. `Matrix (Fin n) (Fin l) K` ist in Mathlib die Matrix mit Zeilenindex
`Fin n` und Spaltenindex `Fin l`, also n×l. `tensorRank K n l m` setzt dieselbe Reihenfolge fort.

Bei `tensorRank K 3 2 (5 * k + 2)` ist daher n = 3, l = 2, m = 5k + 2: Produkt einer 3×2-Matrix mit
einer 2×(5k+2)-Matrix. Das ist ⟨3,2,5k+2⟩ im Sinn der Behauptung (n×p mal p×m mit p = 2). Übereinstimmung.

### 3.3 Körper

`(K : Type u) [Field K]` ist ein allquantifizierter Parameter, universenpolymorph (`universe u`).
Der Satz gilt damit für jeden Körper in jedem Universum, ohne Voraussetzung an Charakteristik,
Endlichkeit oder algebraische Abgeschlossenheit. `Field` ist in Mathlib der kommutative Körper.
Weitere Instanzen oder Voraussetzungen an `K` gibt es nicht. Übereinstimmung.

### 3.4 Zahl, Quantor und Voraussetzung an k

`(k : ℕ) (hk : 1 ≤ k)`: allquantifiziert über natürliche Zahlen mit k ≥ 1. Ziel
`24 * k + 11 ≤ tensorRank K 3 2 (5 * k + 2)` in `ℕ`; keine Subtraktion, keine Division, keine
Typumwandlung. Für k = 1 ergibt sich `35 ≤ tensorRank K 3 2 7`. Übereinstimmung mit „mindestens 24k + 11“.

### 3.5 Definition von `tensorRank`

`tensorRank K n l m := sInf {r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}`.

- Ein `BilinearAlgorithm` der Länge r ist genau eine Zerlegung des Matrixmultiplikationstensors in r
  Tensoren vom Rang höchstens eins (α_k ⊗ β_k ⊗ C_k), mit K-linearen Formen und Koeffizienten aus K.
  Die Bedingung verlangt die Gleichheit für alle Matrizen A, B, also als bilineare Abbildung, nicht
  nur an einzelnen Punkten. Das ist das übliche bilineare (nichtkommutative) Verfahren; die
  kleinste Länge ist der übliche Tensorrang.
- `*` zwischen `Matrix (Fin n) (Fin l) K` und `Matrix (Fin l) (Fin m) K` ist das gewöhnliche
  Mathlib-Matrixprodukt (`Mathlib.Data.Matrix.Mul`), `•` die eintragsweise Skalarmultiplikation.
- `sInf` auf `ℕ` ist in Mathlib für eine nichtleere Menge ihr kleinstes Element und für die leere
  Menge 0. Für nichtleere Menge heißt `24k+11 ≤ sInf S`: jedes Verfahren hat Länge ≥ 24k + 11; genau
  die behauptete untere Schranke. Wäre die Menge leer, wäre `sInf = 0` und die Aussage
  `24k+11 ≤ 0` falsch. Die Konvention kann die Aussage also nicht leer wahr machen; sie würde sie
  höchstens unbeweisbar machen. Damit ist der Randfall unschädlich für den Abgleich. (Die Menge ist
  nicht leer, das Schulverfahren hat Länge n·l·m; das ist für den Abgleich nicht nötig.)
- `≤` im Zieltyp ist die gewöhnliche Ordnung auf `ℕ`.

Übereinstimmung mit dem üblichen Tensorrang.

### 3.6 Block der gemeinsamen Definitionen

Die Zeilen von `-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS` (je 33 Zeilen, Zeilen
55 bis 87 in `ChallengeFamily.lean`) sind in beiden Dateien byte-gleich: `cmp` ohne Unterschied,
SHA-256 beider Ausschnitte `9adb1396197999ae47594f42cf24aace40d942f56286dbce8bd5d1d47f74ec8a`.
Auch die Kopfzeilen 1 bis 8 (`module`, die vier `public import`, `@[expose] public section`) stimmen
in beiden Dateien überein.

### 3.7 Importe

```
module
public import Mathlib.Algebra.Field.Defs
public import Mathlib.Algebra.Module.LinearMap.Defs
public import Mathlib.Data.Matrix.Mul
public import Mathlib.Order.Lattice.Nat
```

Nur Mathlib-Module (dazu implizit der Lean-Kern). Kein Import aus dem Projekt. Außer
`open scoped BigOperators` gibt es kein `open`, keine `set_option`, keine lokale Instanz, keine eigene
Notation, kein `axiom` und keine weitere Definition außerhalb des gemeinsamen Blocks.

### 3.8 Actions-Lauf

Das Log von Job 141390674979 zeigt: ausgecheckt wurde `a1fac2ef662b52809efb2211d2ccf8635d86fe43`
(Zweig `stufe8`), Lean `v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
`Built MatMulRank.ChallengeFamily` mit genau einer Warnung,
`MatMulRank/ChallengeFamily.lean:97:8: declaration uses 'sorry'` (das absichtlich offene Beweisloch),
`Build completed successfully (4349 jobs).` Der Satz wird also mit genau dieser Formulierung von Lean
angenommen. Ob er wahr oder bewiesen ist, war nicht meine Frage.

## 4. Abweichungen und Hinweise

Abweichungen der Lean-Aussage von der behaupteten Aussage: keine.

Hinweise ohne Einfluss auf die Aussage:

- Der Markierungskommentar in Zeile 55 lautet
  „identical in MatMulRank/Challenge.lean and MatMulRank/Definitions.lean“, der Kopfkommentar
  (Zeilen 14 bis 15) dagegen „the block of `MatMulRank/Challenge.lean` and of
  `MatMulRank/Challenge327.lean`“. Beides sind Kommentare; die Gleichheit mit `Challenge327.lean`
  habe ich bestätigt, die mit den anderen beiden Dateien nicht geprüft.
- `universe u` wird in Zeile 91 im zweiten `namespace MatMulRank` erneut erklärt; das ist zulässig
  (der Lauf übersetzt die Datei ohne weitere Warnung) und ändert die Aussage nicht.

## 5. Spuren anderer Urteile

Ein Urteil eines anderen Prüfers oder eines Fremdmodells zu dieser Aussage ist mir nicht begegnet.
Offenzulegen sind: der Abschnitt „Limitations of the statement“ im Kopfkommentar der Datei selbst
(Argument des Verfassers zur `sInf`-Konvention, kein Prüfurteil); im Log die Berichtsteile des
Workflows zu anderen Sätzen (Axiom-Liste, Gerüst ⟨3,2,7⟩), die `lower_bound_family` nicht nennen;
und der unter 0 genannte Index des Projektgedächtnisses, der erwähnt, dass für den Endsatz von
Stufe 8 auch ein Fremdmodell einen Aussagen-Abgleich machen soll, ohne ein Ergebnis zu nennen.

## 6. Urteil

**bestätigt.** Der Lean-Satz `MatMulRank.lower_bound_family` in
`lean/MatMulRank/ChallengeFamily.lean` am Commit `a1fac2ef662b52809efb2211d2ccf8635d86fe43` ist die
Aussage „Für jeden Körper K und jede natürliche Zahl k ≥ 1 ist der Tensorrang der Matrixmultiplikation
⟨3,2,5k+2⟩ über K mindestens 24k + 11“ (Format, Körper und Zahl stimmen). Den Status setzt der
Orchestrator.
