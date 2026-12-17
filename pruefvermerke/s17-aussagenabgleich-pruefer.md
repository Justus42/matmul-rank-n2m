# S17-03: Aussagen-Abgleich durch einen Prüfer

Auftrag: `erkundung/stufe17/s17-03-auftrag-pruefer-aussagen.md`.
Rolle: Prüfer nach Protokoll Abschnitt 4. Keine Fremdmodelle, keine Subagenten.

## Leseliste

1. `erkundung/stufe17/s17-03-auftrag-pruefer-aussagen.md` (der Auftrag selbst)
2. `CLAUDE.md`
3. `PROTOKOLL.md`, nur Abschnitt 5 (Zeilen 904 bis 958). Um den Abschnitt zu finden, habe ich die Liste der Überschriften von `PROTOKOLL.md` ausgegeben (nur die Titel der Abschnitte 1 bis 11, kein Text daraus).
4. `lean/MatMulRank/ChallengePlusOne.lean` im Stand von Commit `de3243397a61acbfdafc49cc6d29635982492a3f`, mit `git show` gelesen
5. `lean/MatMulRank/Definitions.lean` auf `main` (Stand `9d2daaa`)

Andere Dateien habe ich nicht gelesen. Für die eigene Ablage habe ich nur geprüft, ob der Ordner `pruefvermerke/` besteht und ob es die Zieldatei schon gibt (es gab sie nicht). Gelesen habe ich darin nichts.

## Eingangsprüfung

SHA-256 von `lean/MatMulRank/ChallengePlusOne.lean` im Stand `de32433`:
`948fe942150184bd5b6b5220ff8ea253e04165508137e85b69583ca9771300bc`. Das ist der geforderte Wert, also habe ich weitergemacht.

## Definitionsblock

Ich habe den Block von `-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS` aus beiden Dateien maschinell ausgeschnitten und mit `cmp` verglichen. Ergebnis: **zeichengleich**. Beide Blöcke haben 33 Zeilen und dieselbe SHA-256 `9adb1396197999ae47594f42cf24aace40d942f56286dbce8bd5d1d47f74ec8a`. Die Markierung kommt in der Lean-Datei genau einmal vor. Auch die Zeilen 1 bis 8 sind in beiden Dateien gleich: `module`, die vier `public import` aus Mathlib und `@[expose] public section`.

Inhalt des Blocks:
- `BilinearAlgorithm K n l m r`: `alpha k` ist eine K-lineare Form auf `n × l`-Matrizen, `beta k` eine K-lineare Form auf `l × m`-Matrizen, `coeff k` eine `n × m`-Matrix, für `k : Fin r`. Dazu kommt `A * B = ∑ k, (alpha k A * beta k B) • coeff k` für alle `A`, `B`. Das ist genau ein bilineares Verfahren der Länge `r` für das Produkt einer n×l- mit einer l×m-Matrix.
- `tensorRank K n l m = sInf {r | Nonempty (BilinearAlgorithm K n l m r)}`. Das ist die kleinste Länge, also R_K(⟨n,l,m⟩) mit der Reihenfolge der Argumente (n, l, m) = (Zeilen von A, innere Dimension, Spalten von B).

## Allgemeine Befunde zur Datei

- **Zeichen:** In der Datei kommen nur die folgenden Zeichen außerhalb von ASCII vor: × α β • ₗ ℕ → ∀ ∅ ∈ ∑ − ≠ ≤ ≥ ⟨ ⟩. Es gibt keine Tabs und keine CR. In den Zeilen mit den Sätzen stehen außerhalb von ASCII nur `ℕ` (U+2115), `≤` (U+2264) und `≠` (U+2260). Das Minus in den Sätzen ist das ASCII-Zeichen `-`. Das Zeichen U+2212 steht nur in Doc-Kommentaren.
- **Keine versteckten Deklarationen:** Außer dem Definitionsblock und den fünf Sätzen gibt es kein `instance`, `notation`, `macro`, `axiom`, `variable`, `attribute`, `set_option` und kein lokales `open`. Das einzige `open scoped BigOperators` steht im Definitionsblock und endet mit dessen `end MatMulRank`. Nichts deutet also `≤`, `-`, `+` oder `*` um.
- **Charakteristik:** Keiner der fünf Sätze hat eine Instanz außer `[Field K]`. Es gibt kein `CharZero`, `CharP`, `Fact`, `Fintype`, `DecidableEq` und keine Annahme `ringChar`. Die einzige Bedingung an K ist `(h2 : (2 : K) ≠ 0)` in Satz 5. Sie ist eine explizite Hypothese, keine Instanz. `K : Type u` ist universenpolymorph, die Sätze gelten also für jeden Körper.
- **`sInf ∅ = 0`:** Die Mengen sind nie leer, denn das Schulverfahren hat die Länge n·l·m. Damit ist `tensorRank` das Minimum. Wäre eine Menge leer, so wäre `tensorRank = 0`. Dann wären die Untergrenzen der Sätze 1 bis 4 falsch, weil ihre linke Seite unter den Hypothesen positiv ist, und Satz 5 wäre ebenfalls falsch (0 ≠ 32). Über diese Konvention wird also keine Aussage leer oder trivial wahr.
- **`sorry`:** Alle fünf Sätze enden mit `sorry`. Das passt zu einer Aussagen-Datei. Der Beweis ist nicht Gegenstand dieses Abgleichs.
- **Erfüllbarkeit der Hypothesen:** Jede Hypothesenmenge ist erfüllbar, zum Beispiel K = ℚ, n = m = 4, p = 3, für Satz 4 m = 5. Leer wahr ist also keiner der Sätze.
- **Lesart von `-` über ℕ:** `+` und `-` sind in Lean beide `infixl 65`, `*` ist `infixl 70`. Ein Ausdruck `a * b + c - d` wird daher als `((a * b) + c) - d` gelesen.

## Urteile je Satz

### 1. `yang_plus_one_all`: **bestätigt**

Lean (Zeilen 97 und 98):
`theorem yang_plus_one_all (K : Type u) [Field K] (n m : ℕ) (hn : 4 ≤ n) (hm : n ≤ m) : (n + 2) * m + n - 2 ≤ tensorRank K n 2 m`

- Format: `tensorRank K n 2 m` ist R_K(⟨n,2,m⟩), also n×2 mal 2×m. Die Reihenfolge stimmt.
- Körper: beliebig, nur `[Field K]`.
- Hypothesen: `4 ≤ n` und `n ≤ m`, also 4 ≤ n ≤ m. Es gibt keine weitere.
- Zahlen: `(n + 2) * m + n - 2` wird als `((n + 2)·m + n) − 2` gelesen. Wegen n ≥ 4 ist `(n + 2)·m + n ≥ 2`. Die abgeschnittene Subtraktion ist hier also die gewöhnliche, und der Wert ist (n + 2)m + n − 2, wie behauptet.
- Leer oder trivial: nein. Die linke Seite ist mindestens 6·4 + 2 = 26 > 0.

### 2. `stapleton_plus_one_all`: **bestätigt**

Lean (Zeilen 103 bis 105):
`theorem stapleton_plus_one_all (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 3 ≤ p) (hm : n ≤ m) : (n + p) * m + n - 1 ≤ tensorRank K n p m`

- Format: `tensorRank K n p m` ist R_K(⟨n,p,m⟩). Die Reihenfolge stimmt.
- Körper: beliebig.
- Hypothesen: 4 ≤ n, p ≥ 3, n ≤ m. Genau die behaupteten.
- Zahlen: `((n + p)·m + n) − 1`. Weil die Summe mindestens 4 ist, ist das gewöhnliche Subtraktion und gleich (n + p)m + n − 1.
- Leer oder trivial: nein, die linke Seite ist mindestens 7·4 + 3 = 31 > 0.

### 3. `plus_one_bundle`: **bestätigt**

Lean (Zeilen 111 bis 113):
`theorem plus_one_bundle (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 2 ≤ p) (hm : n ≤ m) : (n + p) * m + n - 2 + (if 3 ≤ p then 1 else 0) ≤ tensorRank K n p m`

- Format: R_K(⟨n,p,m⟩). Die Reihenfolge stimmt.
- Körper: beliebig.
- Hypothesen: 4 ≤ n, p ≥ 2, n ≤ m. Genau die behaupteten.
- Zahlen und `-`: Gelesen wird `(((n + p)·m + n) − 2) + ite`. Die Subtraktion wirkt nur auf `(n + p)·m + n` und nicht auf den Zusatz. Weil `(n + p)·m + n ≥ 4`, ist sie die gewöhnliche.
- Lesart von `if … then 1 else 0`: `if 3 ≤ p then 1 else 0` ist ein Wert in ℕ. Entschieden wird mit der üblichen Instanz für `≤` auf ℕ. Der Wert ist 1 für p ≥ 3 und 0 sonst, also genau [p ≥ 3]. Die Klammerung um das `if` ist gesetzt, und das `if` ist ein Summand der linken Seite.
- Für p = 2 ergibt sich (n + 2)m + n − 2, für p ≥ 3 ergibt sich (n + p)m + n − 1. Das stimmt mit den Sätzen 1 und 2 überein.
- Leer oder trivial: nein.

### 4. `three_three_plus_one_ge_five`: **bestätigt**

Lean (Zeilen 118 und 119):
`theorem three_three_plus_one_ge_five (K : Type u) [Field K] (m : ℕ) (hm : 5 ≤ m) : 6 * m + 2 ≤ tensorRank K 3 3 m`

- Format: `tensorRank K 3 3 m` ist R_K(⟨3,3,m⟩), also 3×3 mal 3×m.
- Körper: beliebig.
- Hypothese: m ≥ 5. Genau die behauptete.
- Zahlen: 6m + 2. Es gibt keine Subtraktion.
- Leer oder trivial: nein, die linke Seite ist mindestens 32.

### 5. `rank_four_two_five_eq_32`: **bestätigt**

Lean (Zeilen 124 und 125):
`theorem rank_four_two_five_eq_32 (K : Type u) [Field K] (h2 : (2 : K) ≠ 0) : tensorRank K 4 2 5 = 32`

- Format: `tensorRank K 4 2 5` ist R_K(⟨4,2,5⟩), also 4×2 mal 2×5. Die Reihenfolge stimmt.
- Körper: jeder Körper mit 2 ≠ 0. Die Bedingung steht als explizite Hypothese `h2 : (2 : K) ≠ 0` da, nicht als Instanz. `(2 : K)` ist das Numeral 2 in K.
- Zahlen: Behauptet wird eine Gleichheit mit 32, also Ober- und Untergrenze zugleich.
- Leer oder trivial: nein. Die Hypothese ist erfüllbar, etwa mit K = ℚ. Wegen `sInf ∅ = 0` würde eine leere Menge die Aussage falsch machen, nicht wahr.

## Zusammenfassung

| Satz | Urteil |
| --- | --- |
| `yang_plus_one_all` | bestätigt |
| `stapleton_plus_one_all` | bestätigt |
| `plus_one_bundle` | bestätigt |
| `three_three_plus_one_ge_five` | bestätigt |
| `rank_four_two_five_eq_32` | bestätigt |

Der Definitionsblock ist zeichengleich mit `lean/MatMulRank/Definitions.lean`. Nirgends steht eine Annahme an die Charakteristik als Instanz. Keine der Aussagen ist leer oder trivial wahr.

Den Status setzt Justus.

## Eingeblendetes und Spuren

- `CLAUDE.md` wurde mir als Projektanweisung eingeblendet. Dazu kamen die E-Mail-Adresse des Nutzers als Kontext der Sitzung und Angaben zum Sitzungszweig. Ein Prüfurteil, ein Befund oder ein Zwischenstand zu diesen Sätzen war nicht dabei. Ein Projektgedächtnis wurde mir nicht eingeblendet.
- `CLAUDE.md` beschreibt die Stufen 13 bis 17 in allgemeinen Worten (Portierung, Aussagen-Datei, Lösungsdatei). Ein Urteil zu diesen Sätzen steht darin nicht.
- Die Doc-Kommentare der Lean-Datei enthalten Spuren. Sie nennen `MatMulRank/ChallengePappus.lean`, `PlusOneFamilyStatements.lean` aus `erkundung/stufe17-vorbereitung/lean/paket-plus-eins/` und `MatMulRank/SolutionPlusOne.lean`. Ihre Tabelle der Aussagen stimmt mit dem Auftrag überein. Für mein Urteil habe ich nur den Lean-Code der Sätze herangezogen, nicht die Kommentare. Keine der genannten Dateien habe ich gelesen.
- Aus `git` habe ich gesehen: Der jüngste Commit auf `main` ist „Merge pull request #1442 from Justus42/begleitchat-stufe17-runde1“, und es gibt die Zweignamen `main` und `claude/kind-franklin-cie7l8`. Ein Urteil enthält das nicht.
- Ein erwünschtes Ergebnis wurde mir nicht genannt.

## Verbrauch

Ein Agent (dieser), keine Subagenten, keine Fremdmodell-Anfragen. Einen Lean-Build habe ich nicht ausgeführt, er gehört nicht zum Auftrag.
