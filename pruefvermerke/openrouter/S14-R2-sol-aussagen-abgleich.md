> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-sol
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 07.12.2026, 09:35
> - Batch: Auftrag openrouter:batch-1796631900-CD84PAZ34dCZ3SQsG7T7, abgegeben 07.12.2026, 09:25, fertig 07.12.2026, 09:26
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 2.228 · Ausgabe 1.782 (davon Denken 927) · gesamt 4.010
> - Kosten laut OpenRouter: 0,01 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

- **Satz 1 — `MatMulRank.rank_three_two_yang_plus_one`: bestätigt.** Der Satz quantifiziert über einen beliebigen Körper `K` und ein `m : ℕ`. Die einzige zusätzliche Voraussetzung ist `hm : 12 ≤ m`. Die Konklusion `24 * m + 7 ≤ 5 * tensorRank K 3 2 m` ist genau die geforderte Ungleichung in `ℕ`. Für `m < 12` wird nichts behauptet.
- **Satz 2 — `MatMulRank.rank_three_two_slope_1647_340`: bestätigt.** Der Satz quantifiziert über einen beliebigen Körper `K` und jedes `m : ℕ`, ohne zusätzliche Voraussetzung. Die Konklusion `1647 * m ≤ 340 * tensorRank K 3 2 m` ist genau die geforderte Ungleichung in `ℕ`. Insbesondere ist `m = 0` eingeschlossen.

**Prüfung der gemeinsamen Definitionen:**

- **Tensor und Formate.** `alpha k` ist eine `K`-lineare Form auf `n × l`-Matrizen, `beta k` eine auf `l × m`-Matrizen, und `coeff k` ist eine feste `n × m`-Matrix. `correct` verlangt für *alle* Eingaben die Gleichheit mit dem gewöhnlichen Matrixprodukt, das über den gemeinsamen Index `Fin l` summiert. Jeder Summand liefert das Produkt zweier linearer Formen, multipliziert mit einer festen Ausgabematrix. Das ist genau eine Zerlegung des Matrixmultiplikationstensors in höchstens `r` Rang-eins-Terme. Nullterme sind zulässig, ändern aber die minimale Länge nicht. Mit `n = 3` und `l = 2` stimmen alle Formate mit der Wortfassung überein.
- **Minimum und Randfälle.** `Nonempty (BilinearAlgorithm K n l m r)` besagt, dass ein Algorithmus der Länge `r` existiert. Der Schulbuchalgorithmus liefert eine solche Länge: Für jedes Tripel `(i,j,k)` nimmt er die Koordinatenformen `A ↦ A i j` und `B ↦ B j k` sowie die Ausgabeeinheitsmatrix an Position `(i,k)`. Nach Umindizierung ergibt das `n * l * m` Terme. Die Längenmenge ist daher nicht leer, und ihr `sInf` in `ℕ` ist ihr tatsächlich angenommenes Minimum. Die Konvention für `sInf ∅` kommt nicht zum Tragen. Bei `m = 0` hat das Produkt keine Ausgabeeinträge, daher ist der Rang `0` und Satz 2 lautet wie beabsichtigt `0 ≤ 0`. Bei `m > 0` können Eingaben ein Produkt mit einem Eintrag `1` liefern; die leere Summe ist dann kein korrekter Algorithmus.
- **Quantoren, Universen und Charakteristik.** Beide Sätze sind universumspolymorph in `K : Type u`. Die einzige Instanzannahme an `K` ist `[Field K]`, auch in den gemeinsamen Definitionen. Matrixprodukt, lineare Formen, Skalarmultiplikation und endliche Summen setzen keine bestimmte Charakteristik voraus. Insbesondere sind Körper der Charakteristik `2` eingeschlossen.
- **Arithmetik.** `m` und `tensorRank K 3 2 m` haben Typ `ℕ`; damit werden alle Konstanten, Rechenoperationen und Vergleiche der Schranken in `ℕ` interpretiert, nicht in `K`. In den Satztypen gibt es weder Division mit Abrundung noch eine Reduktion der Konstanten modulo der Charakteristik.

**Abweichungen von der Wortfassung: keine** in den beiden Satztypen oder den verwendeten Definitionen. Die `sorry`-Beweise lassen die mathematische Gültigkeit der Schranken offen; bestätigt ist hier der Aussagen-Abgleich.
