> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-sol
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 29.11.2026, 16:31
> - Batch: Auftrag openrouter:batch-1795966126-wye5N8Ohira8d0qDxLpZ, abgegeben 29.11.2026, 16:28, fertig 29.11.2026, 16:29
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 1.950 · Ausgabe 1.747 (davon Denken 817) · gesamt 3.697
> - Kosten laut OpenRouter: 0,01 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

`MatMulRank.lower_bound_family` behauptet: Für jeden Typ `K : Type u` mit einer Instanz `[Field K]` und jedes `k : ℕ` mit `1 ≤ k` ist die kleinste Länge eines bilinearen Verfahrens für das Produkt einer \(3\times2\)-Matrix mit einer \(2\times(5k+2)\)-Matrix über \(K\) mindestens \(24k+11\).

- **Format.** Die Argumente von `tensorRank K n l m` sind in dieser Reihenfolge die Zeilenzahl der ersten Matrix, die gemeinsame innere Dimension und die Spaltenzahl der zweiten Matrix. Die Eingabeformate sind also \(n\times l\) und \(l\times m\), das Ausgabeformat ist \(n\times m\). `tensorRank K 3 2 (5 * k + 2)` entspricht genau \(\langle 3,2,5k+2\rangle\) in der Wortaussage.
- **Körper und Universen.** `K` ist ein beliebiger Trägertyp, und `[Field K]` ist ein Typklassenparameter, der eine Körperstruktur auf `K` vorgibt. Mathlibs `Field` bezeichnet einen kommutativen, nichttrivialen Körper. Es gibt keine zusätzliche Annahme an Charakteristik, Kardinalität oder algebraische Abgeschlossenheit. Der Satz ist universumspolymorph: Er kann auf jeder Universumsstufe `u` instanziiert werden, nicht nur in `Type 0`. Das ist kein Quantor über Universumsstufen innerhalb der Lean-Aussage, sondern ein Universumsparameter des Satzes.
- **Schranke und Quantor.** `k : ℕ` ist beliebig, und `hk : 1 ≤ k` ist genau die Voraussetzung \(k\ge 1\); für \(k=0\) wird nichts behauptet. `24 * k + 11` ist genau \(24k+11\). Beide Seiten von `≤` sind natürliche Zahlen, und `≤` ist die gewöhnliche Ordnung auf \(\mathbb N\). Für \(k=1\) lautet die Schranke beispielsweise \(35\le R_K(\langle3,2,7\rangle)\).
- **Tensorrang.** `Nonempty (BilinearAlgorithm K n l m r)` besagt, dass ein Verfahren der Länge \(r\) existiert. Seine Korrektheitsbedingung stellt \(AB\) für alle Eingaben als Summe von \(r\) Termen \(\alpha_i(A)\beta_i(B)C_i\) dar. Da die Matrixräume endlichdimensional sind, entspricht dies einer Zerlegung des Matrixmultiplikationstensors in einfache Tensoren \(\alpha_i\otimes\beta_i\otimes C_i\). Die Lean-Definition lässt Nullsummanden zu; diese kann man streichen. Daher ist die minimale Länge dieselbe wie bei einer Zerlegung in Tensoren von **genau** Rang \(1\).
- **Infimum und Randfälle.** `tensorRank` ist das `sInf` der Menge der möglichen Längen in \(\mathbb N\). Diese Menge ist nie leer: Das gewöhnliche komponentenweise Verfahren liefert eine Länge \(nlm\), mit der leeren Summe, wenn eine Dimension null ist. Für eine nichtleere Teilmenge von \(\mathbb N\) ist das Infimum ihr kleinstes Element, also eine tatsächlich erreichbare Länge. Mathlibs Konvention `sInf ∅ = 0` greift hier nicht. Wäre die Menge hypothetisch leer, würde die positive Untergrenze durch diese Konvention falsch, nicht automatisch wahr.
- **Importe.** Die vier expliziten Importe sind ausschließlich Mathlib-Module: `Mathlib.Algebra.Field.Defs`, `Mathlib.Algebra.Module.LinearMap.Defs`, `Mathlib.Data.Matrix.Mul` und `Mathlib.Order.Lattice.Nat`. Die Datei importiert direkt weder eine andere Projektdatei noch eine weitere Bibliothek; transitive Abhängigkeiten von Mathlib sind davon zu unterscheiden.

Es gibt keine inhaltliche Abweichung zwischen der Lean-Aussage und der Wortaussage. Das `sorry` lässt den Beweis offen, ändert aber nicht die Aussage.

Abgleich: stimmt überein
