# S13-R3-B: Aussagen-Abgleich durch einen Prüfer

Gegenstand: Satz `MatMulRank.rank_three_two_slope_402_83` in `lean/MatMulRank/ChallengeSlope40283.lean`, Zweig `stufe13`.

## 1. Offenlegung vorab (Abschnitt 5.4)

**Eingeblendete Inhalte.** Beim Start wurden mir ohne Anforderung eingeblendet:

1. Der vollständige Index des Projektgedächtnisses (MEMORY.md). Er beginnt mit „# Projekt: Matrizen-Multiplikation“ und enthält Projektregeln und datierte Anweisungen von Justus zu Merges, Domains, Fremdmodellen (GPT 6.2 Sol und Astra), Literaturwachen, Prüferaufträgen und Bezeichnungen. Er endet mit den Verweisen „[[verfahren-datenformat]]: Datenformat der Verfahren“ und „[[lean-project-ci]]: Actions-Workflow für lean/ mit sorry- und Axiom-Bericht“. Er enthält nach meiner Lesung keine Aussagen über Behauptungen, Beweise, Status oder Prüfurteile. Einzeldokumente des Gedächtnisses habe ich nicht geöffnet.
2. Die Datei `CLAUDE.md` des Repos, von der Umgebung automatisch eingeblendet, obwohl die Positivliste sie ausschließt. Sie sagt, dass Stufe 13 eine Lean-Kette „zur Steigungsschranke“ in den Hauptbaum überführt und den Endsatz nach 5.1 prüft.

**Wissen über ein erwünschtes Ergebnis.** Aus `CLAUDE.md` wusste ich, dass der Satz zum Ziel der laufenden Stufe gehört. Ein Urteil zur Frage, ob die Formalisierung die Aussage trifft, habe ich vor meinem Urteil nicht gesehen. Was von meinem Urteil abhängt, war mir über diesen allgemeinen Hinweis hinaus nicht bekannt.

**Spuren beim Abgleich mit dem Actions-Lauf.** Im Protokoll von Job 146216633473 standen die Namen anderer Challenge-Dateien und Sätze dieses Laufs sowie die Zeile `COMPARATOR-SUMMARY|slope|...|OK`. Das ist ein Ergebnis des Comparators (Lösung gegen Challenge), kein Urteil über den Aussagen-Abgleich. Ich lege es offen.

## 2. Was ich gelesen habe

- Abschnitt 5 von `PROTOKOLL.md` auf `main`.
- `lean/MatMulRank/ChallengeSlope40283.lean` auf `stufe13` (letzte Änderung in Commit `8ce6c878`).
- Kopf und Zusammenfassung von Job 146216633473 (Lauf 47692024763, Zweig `stufe13`, Commit `0cbfe3b6`, Ergebnis success). Der SHA-256 der Datei im Lauf ist `ed0adda2…d9f` und stimmt mit der Datei auf `0cbfe3b6` überein. Zwischen `0cbfe3b6` und dem aktuellen Stand von `stufe13` (`049cf8cf`) ist die Datei unverändert.

## 3. Abgleich

Aussage in Worten: „Für jeden Körper K und jede natürliche Zahl m gilt 402·m ≤ 83·R_K(<3,2,m>), wobei R_K(<3,2,m>) der Tensorrang über K des Tensors der Multiplikation einer 3×2-Matrix mit einer 2×m-Matrix ist.“

Lean:

```lean
theorem rank_three_two_slope_402_83 (K : Type u) [Field K] (m : ℕ) :
    402 * m ≤ 83 * tensorRank K 3 2 m
```

**Quantoren.** `K : Type u` mit `[Field K]` in beliebigem Universum und `m : ℕ` sind allquantifiziert, ohne weitere Voraussetzung. Mathlibs `Field` ist ein kommutativer Körper. Charakteristik und Endlichkeit sind nicht eingeschränkt. Das entspricht „jeder Körper“ und „jede natürliche Zahl“.

**Indizes.** `tensorRank K 3 2 m` setzt in `BilinearAlgorithm K n l m r` die Werte n = 3, l = 2 und m ein. Dort ist `A : Matrix (Fin 3) (Fin 2) K`, `B : Matrix (Fin 2) (Fin m) K` und `A * B` das gewöhnliche Matrixprodukt mit Werten in 3×m-Matrizen. Das ist die Multiplikation einer 3×2- mit einer 2×m-Matrix, also <3,2,m>, in der richtigen Reihenfolge.

**Definition des Rangs.** Ein `BilinearAlgorithm` der Länge r besteht aus K-linearen Formen `alpha k` auf den 3×2-Matrizen, K-linearen Formen `beta k` auf den 2×m-Matrizen und festen 3×m-Matrizen `coeff k` mit `A * B = ∑ k, (alpha k A * beta k B) • coeff k` für alle A, B. Das ist eine Zerlegung der Bilinearabbildung (A, B) ↦ AB in r Produkte von Linearformen mit festem Ergebnisvektor, also genau eine Zerlegung des Tensors <3,2,m> in r Rang-1-Tensoren aus V₁* ⊗ V₂* ⊗ W. Der Rang dieser Bilinearabbildung ist der übliche Tensorrang von <3,2,m> über K (die Identifikation von Bilinearabbildung und Tensor ist kanonisch, der Rang ändert sich dabei nicht). `tensorRank` ist das Infimum der Längen r, für die ein solcher Algorithmus existiert. Die Menge ist nie leer, denn der Schulalgorithmus hat Länge 3·2·m. Für eine nichtleere Teilmenge von ℕ ist `sInf` das Minimum, also der kleinste r. Die Konvention `sInf ∅ = 0` greift daher nie, und der Satz kann nicht über einen Leerfall trivial werden.

**Zahlen und Arithmetik.** `402 * m ≤ 83 * tensorRank …` ist eine Ungleichung in ℕ. Es kommen nur Multiplikation und ≤ vor, keine abgeschnittene Subtraktion und keine ganzzahlige Division. Die Zahlen 402 und 83 stehen auf der richtigen Seite: links der Faktor von m, rechts der Faktor des Rangs. Das entspricht 402·m ≤ 83·R_K(<3,2,m>).

**Randfälle.** Für m = 0 sind die 2×0- und 3×0-Matrizenräume null. Der Algorithmus der Länge 0 erfüllt die Gleichung (beide Seiten sind die leere Matrix), also ist der Rang 0, und die Aussage lautet 0 ≤ 0. Das stimmt mit der Aussage in Worten überein, die für m = 0 ebenfalls 0 ≤ 0 sagt. Weitere Randfälle (kleine m, Körper der Charakteristik 2 oder 3, endliche Körper) sind durch die Allquantifizierung abgedeckt und werden nicht ausgeschlossen.

**Weitere Punkte.** Die Datei importiert nur Mathlib-Grundlagen und definiert `BilinearAlgorithm` und `tensorRank` selbst. Es gibt keine weiteren Annahmen, Instanzen oder Axiome in der Datei, die die Aussage verändern. Der Beweis ist in dieser Challenge-Datei `sorry`. Das ist für die Challenge-Seite des Comparators vorgesehen und betrifft nicht die Frage, welche Aussage formalisiert ist. Ob der Beweis in der Lösungsdatei vollständig ist, gehört nicht zu diesem Auftrag.

## 4. Urteil

**bestätigt.** Der Satz `MatMulRank.rank_three_two_slope_402_83` formalisiert mit den Definitionen der Datei genau die Aussage „Für jeden Körper K und jede natürliche Zahl m gilt 402·m ≤ 83·R_K(<3,2,m>)“, mit R_K(<3,2,m>) als Tensorrang über K des Tensors der Multiplikation einer 3×2- mit einer 2×m-Matrix. Format, Körper und Zahlen stimmen.

Den Status setzt der Orchestrator.
