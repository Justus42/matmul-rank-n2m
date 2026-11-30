> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-sol
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 30.11.2026, 10:06
> - Batch: Auftrag openrouter:batch-1796029198-yVh8zNFSIRmjhRSBGoD0, abgegeben 30.11.2026, 09:59, fertig 30.11.2026, 10:01
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 1.973 · Ausgabe 1.516 (davon Denken 727) · gesamt 3.489
> - Kosten laut OpenRouter: < 0,01 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

Der Lean-Satz formuliert genau die behauptete Untergrenze. Das `sorry` betrifft den Beweis, nicht den Inhalt des Satzes.

1. **Dimensionen und Reihenfolge.** In `BilinearAlgorithm K n l m r` hat `A` den Typ `Matrix (Fin n) (Fin l) K`, also \(n\) Zeilen und \(l\) Spalten. `B` hat entsprechend \(l\) Zeilen und \(m\) Spalten. Die Ergebnismatrix und jede Koeffizientenmatrix `coeff` haben das Format \(n\times m\). `A * B` ist das gewöhnliche Matrixprodukt, bei dem über den gemeinsamen Index in `Fin l` summiert wird. `tensorRank K 3 2 (5 * k + 3)` setzt damit die Dimensionen in der richtigen Reihenfolge ein.

2. **Körper und Universen.** `(K : Type u) [Field K]` steht für einen beliebigen Typ mit Körperstruktur. Der Satz ist universumspolymorph: `u` ist nicht auf eine bestimmte Universumsstufe festgelegt. Es gibt keine zusätzliche Annahme über Charakteristik, Endlichkeit oder algebraische Abgeschlossenheit von \(K\).

3. **Zulässige Zerlegungen.** Für jeden Index in `Fin r` gibt es eine \(K\)-lineare Form `alpha` in den Einträgen von `A`, eine \(K\)-lineare Form `beta` in den Einträgen von `B` und eine feste Matrix `coeff`. In `correct` wird das Produkt der beiden Skalarwerte mittels `•` mit dieser Matrix multipliziert. Die Summe muss **für alle** `A` und `B` gleich `A * B` sein. Damit ist genau die beschriebene Zerlegung gemeint. Nullsummanden sind erlaubt; sie ändern die kleinste mögliche Länge nicht.

4. **Minimum und leere Menge.** `Nonempty (BilinearAlgorithm K n l m r)` besagt genau, dass es eine solche Zerlegung der Länge \(r\) gibt. `tensorRank` nimmt mit `sInf` das Infimum der Menge dieser natürlichen Zahlen. Die Menge ist nicht leer: Die Schulbuchzerlegung verwendet für jedes Tripel \((i,j,t)\) den Term \(A_{ij}B_{jt}E_{it}\), wobei \(E_{it}\) die feste Matrixeinheit ist. Das ergibt eine Zerlegung der Länge \(n l m\). Somit ist das Infimum tatsächlich das **kleinste Element** der Menge. Mathlibs Konvention `sInf ∅ = 0` greift hier nicht. Würde sie greifen, wäre die positive Untergrenze falsch, nicht automatisch erfüllt. `noncomputable` betrifft nur die Berechenbarkeit der Definition, nicht ihren Wert.

5. **Zahlen, Voraussetzung und Richtung.** `k : ℕ` und `hk : 2 ≤ k` entsprechen genau \(k\ge 2\); für \(k=0,1\) macht der Satz keine Aussage. `5 * k + 3` ist die Spaltenzahl und `24 * k + 16` die Untergrenze, jeweils in \(\mathbb N\). Die Richtung `24 * k + 16 ≤ tensorRank …` bedeutet „der Rang ist mindestens \(24k+16\)“, nicht „höchstens“. Eine weitere Voraussetzung oder Abschwächung enthält der Satzkopf nicht.

**Urteil: stimmt überein.** Der Satz verwendet dieselben Körper und Dimensionen, minimiert über genau die beschriebenen bilinearen Zerlegungen und behauptet unter derselben Voraussetzung dieselbe Untergrenze.
