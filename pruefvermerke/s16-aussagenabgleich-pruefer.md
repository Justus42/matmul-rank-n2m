# S16-03: Aussagen-Abgleich der Datei `ChallengePappus.lean` (Prüfer)

Auftrag: `erkundung/stufe16/s16-03-auftrag-pruefer-aussagen.md` auf `main`.
Geprüfter Gegenstand: `lean/MatMulRank/ChallengePappus.lean` im Stand von Commit
`be22c616ed00c109f37d3a317a8a116d26277156`.

Ich urteile hier nur über den Aussagen-Abgleich nach Protokoll 5.1 Nr. 3. Build, `sorry`-Freiheit
der Lösung, `#print axioms` und Actions waren nicht Teil des Auftrags und sind nicht geprüft.
Den Status setze ich nicht.

## Leseliste

1. `CLAUDE.md` (eingeblendet als Projektanweisung der Sitzung)
2. `erkundung/stufe16/s16-03-auftrag-pruefer-aussagen.md` auf `main` (der Auftrag selbst)
3. `PROTOKOLL.md` auf `main`, Abschnitt 5 (Zeilen 814–868)
4. `lean/MatMulRank/ChallengePappus.lean` im Stand `be22c616…`
5. `lean/MatMulRank/Definitions.lean` auf `main` (Stand `76d50f4`)

Nicht gelesen: `STATUS.md`, `LOG.md`, `archiv/`, die übrigen Dateien unter `erkundung/`, die
Lösungsdatei, andere Dateien unter `pruefvermerke/`. Den Zweig `begleitchat-aussagenabgleich`
habe ich nur geholt (`git fetch`) und nicht gelesen, weil der Auftrag auf `main` lag.

## Was mir eingeblendet wurde oder was ich nebenbei gesehen habe

- **Überschriften von `PROTOKOLL.md`:** Um Abschnitt 5 zu finden, habe ich mir alle Zeilen
  ausgeben lassen, die mit `#` beginnen. Dabei habe ich die Überschriften aller Abschnitte
  gesehen, auch die Titel der Stufen 0 bis 16, etwa „Stufe 15: Steigung 63/13 für ⟨3,2,m⟩ im
  Hauptbaum, gebündelt mit Yang + 1 ab m = 12“ und „Stufe 16: Verfahren unter 5m für ⟨3,2,m⟩ im
  Hauptbaum“. Den Text unter diesen Überschriften habe ich nicht gelesen. Ein Urteil zu den hier
  geprüften Sätzen steht in den Überschriften nicht.
- **Spuren in der geprüften Datei:** Ihr Kopfkommentar nennt `MatMulRank/ChallengeBundle6313.lean`
  und `MatMulRank/Challenge.lean` als Vorbilder. Diese Dateien habe ich nicht gelesen.
- **Sitzungskontext:** Der Systemkontext enthielt die Projektanweisung `CLAUDE.md` und allgemeine
  Werkzeughinweise. Ein Urteil oder ein erwünschtes Ergebnis zu diesen Sätzen war nicht darunter.
- Die Ausgabe von `git fetch` zeigte, dass `main` auf `76d50f4` vorgerückt war. Inhalte habe ich
  dabei nicht gesehen.

## Vorprüfungen

**Prüfsumme.** `git show be22c616…:lean/MatMulRank/ChallengePappus.lean | sha256sum` ergibt
`d4e7ece30c3afd5ee46348b7af9115152e5a39e401fd008f8e03546e68251bd8`. Das ist der Wert aus dem
Auftrag.

**Definitionsblock.** Ich habe den Block von `-- BEGIN SHARED DEFINITIONS` bis
`-- END SHARED DEFINITIONS` (Markerzeilen eingeschlossen) aus beiden Dateien ausgeschnitten und
mit `cmp` verglichen. Beide Blöcke sind byteweise gleich: je 33 Zeilen, SHA-256 beider
Ausschnitte `9adb1396197999ae47594f42cf24aace40d942f56286dbce8bd5d1d47f74ec8a`. Die vier Importe
aus `Definitions.lean` stehen in `ChallengePappus.lean` in derselben Reihenfolge. Danach kommt
ein fünfter Import, `Mathlib.Analysis.Subadditive`. Er liefert `ℝ`, `Filter.Tendsto` und `𝓝`.
Die geteilten Definitionen ändert er nicht.

**Zeichen.** Ich habe alle Nicht-ASCII-Zeichen der Datei ausgelesen. Es gibt keine
Steuerzeichen, keine unsichtbaren Formatzeichen (Kategorie Cf), keine Tabulatoren und keine
Wagenrückläufe. In den Satzzeilen stehen nur `ℕ ℝ → ∃ ∧ ≠ ≤ 𝓝`. Ziffern und Operatoren sind ASCII.
Der Smul-Punkt `•` ist U+2022, die übliche Lean-Notation.

**Instanzen und Charakteristik.** Die einzige Instanz-Klammer in der Datei ist `[Field K]`, in
der Strukturdefinition, in `tensorRank` und in jedem der neun Sätze. Es gibt kein `[CharZero K]`,
kein `[CharP K p]`, kein `[Fact …]`, kein `[NeZero (2 : K)]`, kein `[Fintype K]`, kein
`[Infinite K]` und kein `[Nontrivial K]`. Außerdem fehlen `variable`, `instance`, `axiom`,
`attribute`, `set_option`, `notation` und `macro`. Die Bedingungen an `K` stehen
als explizite Hypothesen: `h : ∃ a : K, a ≠ 0 ∧ a ≠ 1` oder `h2 : (2 : K) ≠ 0`. In
`limit_bounds` stehen sie als Prämissen von Implikationen innerhalb der Aussage. Geöffnet werden
nur `Filter` und `Topology` (scoped). Dadurch bekommt kein Bezeichner eine andere Bedeutung.

**Definitionen und Format.** In `BilinearAlgorithm K n l m r` sind `alpha k` K-lineare Formen
auf `Matrix (Fin n) (Fin l) K`, `beta k` K-lineare Formen auf `Matrix (Fin l) (Fin m) K` und
`coeff k : Matrix (Fin n) (Fin m) K`. Für alle `A` und `B` gilt
`A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k`. Das ist ein bilineares Verfahren der
Länge `r` mit dem gewöhnlichen Matrixprodukt und dem eintragsweisen Skalarprodukt. Kommutative
Verfahren und Grenzrang sind nicht erfasst. `tensorRank K n l m` ist das `sInf` der Menge aller
`r`, für die ein solches Verfahren existiert. In allen neun Sätzen steht `tensorRank K 3 2 m`,
also `n = 3`, `l = 2`, `m`: eine 3×2- mal eine 2×m-Matrix. Das ist ⟨3,2,m⟩ im Sinne des Auftrags.

**`sInf ∅ = 0`.** Die Menge ist für jeden Körper und alle `n, l, m` nichtleer: Das Schulverfahren
hat `alpha_{(i,j,p)}(A) = A i j`, `beta_{(i,j,p)}(B) = B j p` und `coeff_{(i,j,p)}` gleich der
Matrixeinheit an der Stelle `(i, p)`. Es hat die Länge `n·l·m`. Deshalb ist `tensorRank` das
Minimum der Menge, und die Konvention für die leere Menge kommt nie zum Tragen. Wäre die Menge
leer, wären die oberen Schranken (Sätze 3 und 4, die oberen Hälften von 7 und 8) trivial wahr.
Weil sie nichtleer ist, kann das nicht eintreten.

Zum Kopfkommentar, Zeilen 64–66: Dort steht, eine leere Menge würde die unteren Schranken und
die exakten Werte falsch machen. Dass die oberen Schranken dann trivial wahr wären, steht dort
nicht. Das ändert an den Sätzen nichts, weil die Menge nichtleer ist. Ich halte es nur als
Lücke in der Prosa fest.

Ein Verfahren der Länge `r` lässt sich mit einem Nullprodukt auf die Länge `r + 1` auffüllen.
Deshalb ist die Menge nach oben abgeschlossen, und `tensorRank ≤ b` bedeutet genau, dass es ein
Verfahren der Länge `b` gibt. Keiner der Sätze ist leer: Jeder hat für jeden Körper, der die
Hypothesen erfüllt, einen echten Inhalt. Zur Erfüllbarkeit der Hypothesen: `∃ a, a ≠ 0 ∧ a ≠ 1`
gilt für jeden Körper außer 𝔽₂. `(2 : K) ≠ 0` gilt für jeden Körper, dessen Charakteristik
nicht 2 ist.

## Urteile je Satz

### 1. `rank_16`: bestätigt

`theorem rank_16 (K : Type u) [Field K] : tensorRank K 3 2 16 = 79`

Der Satz hat keine Hypothese außer `[Field K]` und gilt damit für jeden Körper. Er sagt
R(16) = 79. Die Zahlen 16 und 79 stimmen mit dem Auftrag überein.

### 2. `ranks_13_to_15`: bestätigt

`(K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :`
`tensorRank K 3 2 13 = 64 ∧ tensorRank K 3 2 14 = 69 ∧ tensorRank K 3 2 15 = 74`

H steht als explizite Hypothese `h` und ist genau „K hat ein Element außer 0 und 1“. Die
Aussage ist die Konjunktion der drei Gleichungen. Die Paare (13, 64), (14, 69) und (15, 74)
stimmen.

### 3. `upper_floor16`: bestätigt

`(K : Type u) [Field K] (m : ℕ) (hm : 3 ≤ m) : tensorRank K 3 2 m ≤ 5 * m - m / 16`

Der Satz hat keine Bedingung an K und gilt für jedes `m` mit `3 ≤ m`. Alle Terme liegen in `ℕ`,
weil `m : ℕ` und `tensorRank … : ℕ`. Nach Lean-Vorrang (`*` und `/` binden mit 70, `-` mit 65)
lautet die rechte Seite `(5 * m) - (m / 16)`. Die Division in `ℕ` rundet ab, also ist
`m / 16 = ⌊m/16⌋`. Wegen `⌊m/16⌋ ≤ m ≤ 5m` schneidet die Subtraktion nicht ab, und die rechte
Seite ist genau `5m − ⌊m/16⌋`.

### 4. `upper_floor25`: bestätigt

`(K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) (m : ℕ) (hm : 3 ≤ m) :`
`tensorRank K 3 2 m ≤ 5 * m - (2 * m) / 25`

H steht als Hypothese, `m ≥ 3` ebenfalls. Die rechte Seite ist `(5m) - ⌊2m/25⌋` in `ℕ`. Die
Klammer `(2 * m)` sorgt dafür, dass `2m` vor der Division gebildet wird; ohne sie hätte Lean
wegen der Linksassoziativität dasselbe gelesen. Wegen `⌊2m/25⌋ ≤ 5m` schneidet die Subtraktion
nicht ab. Die Zahlen 5, 2 und 25 stimmen.

### 5. `lower_all`: bestätigt

`(K : Type u) [Field K] (m : ℕ) : 165 * m ≤ 34 * tensorRank K 3 2 m`

Der Satz gilt für jeden Körper und jedes `m : ℕ`, auch `m = 0`. Er ist ganzzahlig formuliert,
ohne Division. Die Zahlen 165 und 34 stehen an den richtigen Seiten, also 165m ≤ 34R(m).

### 6. `lower_ne_two`: bestätigt

`(K : Type u) [Field K] (h2 : (2 : K) ≠ 0) (m : ℕ) : 1626 * m ≤ 335 * tensorRank K 3 2 m`

Die Hypothese `(2 : K) ≠ 0` ist genau „2 ≠ 0 in K“, also Charakteristik ungleich 2. Sie steht
als Hypothese, nicht als Instanz. Der Satz gilt für jedes `m`. Die Zahlen 1626 und 335 stehen
an den richtigen Seiten.

### 7. `rank_25_bounds`: bestätigt

`(K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :`
`122 ≤ tensorRank K 3 2 25 ∧ tensorRank K 3 2 25 ≤ 123`

H steht als Hypothese. Die Aussage ist 122 ≤ R(25) ≤ 123. Die Zahlen 25, 122 und 123 stimmen.

### 8. `rank_99_bounds`: bestätigt

`(K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :`
`481 ≤ tensorRank K 3 2 99 ∧ tensorRank K 3 2 99 ≤ 486`

H steht als Hypothese. Die Aussage ist 481 ≤ R(99) ≤ 486. Die Zahlen 99, 481 und 486 stimmen.

### 9. `limit_bounds`: bestätigt

```
theorem limit_bounds (K : Type u) [Field K] :
    ∃ L : ℝ, Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 L) ∧
      (165 : ℝ) / 34 ≤ L ∧ L ≤ (79 : ℝ) / 16 ∧
      ((2 : K) ≠ 0 → (1626 : ℝ) / 335 ≤ L) ∧
      ((∃ a : K, a ≠ 0 ∧ a ≠ 1) → L ≤ (54 : ℝ) / 11)
```

- **Folge:** `(tensorRank K 3 2 m : ℝ) / m`. Die Typzuschreibung wandelt R(m) nach `ℝ`. Lean
  wandelt dann auch `m` nach `ℝ`, und `/` ist reelle Division. Die Zahl wird also nicht erst in
  `ℕ` geteilt und dann umgewandelt. Bei `m = 0` ergibt sich `0/0 = 0`. Das ändert einen Grenzwert
  entlang `atTop` nicht.
- **Konvergenz:** `Tendsto … atTop (𝓝 L)` mit `atTop` auf `ℕ` und dem Umgebungsfilter von `L`
  in `ℝ` ist die gewöhnliche Konvergenz der Folge gegen `L`. `ℝ` ist hausdorffsch, und `atTop`
  auf `ℕ` ist nicht trivial. Deshalb ist `L` eindeutig, und „es gibt ein `L` mit Konvergenz und
  Schranken“ heißt dasselbe wie „die Folge konvergiert, und ihr Grenzwert erfüllt die
  Schranken“.
- **Schranken:** `(165 : ℝ) / 34`, `(79 : ℝ) / 16`, `(1626 : ℝ) / 335` und `(54 : ℝ) / 11` sind
  reelle Quotienten. Der Nenner wird jeweils nach `ℝ` gelesen, es gibt keine Division in `ℕ`.
  Die Ungleichungen gehen in die richtige Richtung: 165/34 ≤ L ≤ 79/16, 1626/335 ≤ L und
  L ≤ 54/11.
- **Hypothesen:** Die unbedingten Schranken gelten für jeden Körper. Die Zusätze stehen als
  Implikationen mit den Prämissen `(2 : K) ≠ 0` und `∃ a : K, a ≠ 0 ∧ a ≠ 1` und beziehen sich
  auf dasselbe `L`. Das entspricht „Ist 2 ≠ 0 in K, gilt zusätzlich …“ und „Unter H gilt
  zusätzlich …“. Eine Instanz kommt nicht vor.
- **Nicht leer:** Die vier Schranken widersprechen einander nicht:
  165/34 ≈ 4,8529 < 1626/335 ≈ 4,8537 < 54/11 ≈ 4,9091 < 79/16 = 4,9375. Trivial wahr ist der
  Satz nicht, weil `Tendsto` echte Konvergenz verlangt.

## Ergebnis

Alle neun Sätze bestätigt: `rank_16`, `ranks_13_to_15`, `upper_floor16`, `upper_floor25`,
`lower_all`, `lower_ne_two`, `rank_25_bounds`, `rank_99_bounds`, `limit_bounds`. Der
Definitionsblock ist zeichengleich mit dem in `Definitions.lean`. Keine Annahme an die
Charakteristik oder an den Körper steht als Instanz. Keiner der Sätze ist über `sInf ∅ = 0` oder
auf andere Weise leer. Eine Lücke in der Prosa des Kopfkommentars, ohne Folgen für die Sätze, ist
oben unter „`sInf ∅ = 0`“ vermerkt.

Weder Fremdmodelle noch Subagenten wurden eingesetzt.
