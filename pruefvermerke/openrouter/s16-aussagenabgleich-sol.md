> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-sol
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 13.12.2026, 14:15
> - Batch: Auftrag openrouter:batch-1797166901-3Yg3pkAaeW6EzQAJlfCd, abgegeben 13.12.2026, 14:01, fertig 13.12.2026, 14:02
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 4.272 · Ausgabe 1.405 (davon Denken 516) · gesamt 5.677
> - Kosten laut OpenRouter: 0,01 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

**All nine statements are CONFIRMED.** This is a source-level check of the statements, not a proof of the claims; all nine proof bodies are `sorry`.

The shared definition block matches `Definitions.lean` character for character. At `n = 3`, `l = 2`, `BilinearAlgorithm` uses linear forms on \(3\times2\) and \(2\times m\) matrices and reconstructs their ordinary matrix product as a sum of products of those forms times fixed \(3\times m\) matrices. Thus `tensorRank K 3 2 m` is the intended \(R(m)\): the set of lengths is nonempty by the schoolbook algorithm, so its natural-number `sInf` is its least element.

The only typeclass binder is `[Field K]`, which supplies the field structure. Both extra field conditions—\(H\) and `(2 : K) ≠ 0`—are ordinary hypotheses or implication antecedents, not instances.

| Theorem | Verdict | Reason |
|---|---|---|
| `rank_16` | **CONFIRMED** | Over every field, \(R(16)=79\), with no extra hypothesis. |
| `ranks_13_to_15` | **CONFIRMED** | Under exactly \(H\), the conjunction gives \(R(13)=64\), \(R(14)=69\), and \(R(15)=74\). |
| `upper_floor16` | **CONFIRMED** | Over every field and for natural \(m\ge3\), the bound is \(R(m)\le 5m-\lfloor m/16\rfloor\). Division and subtraction are in `ℕ`; the subtraction does not truncate. |
| `upper_floor25` | **CONFIRMED** | Under exactly \(H\) and for natural \(m\ge3\), the bound is \(R(m)\le 5m-\lfloor(2m)/25\rfloor\). The product \(2m\) is formed before natural-number division, and the subtraction does not truncate. |
| `lower_all` | **CONFIRMED** | Over every field and for every natural \(m\), the inequality is \(165m\le34R(m)\). The \(m=0\) case is trivial. |
| `lower_ne_two` | **CONFIRMED** | Under exactly `(2 : K) ≠ 0`, the inequality is \(1626m\le335R(m)\) for every natural \(m\). The \(m=0\) case is trivial. |
| `rank_25_bounds` | **CONFIRMED** | Under exactly \(H\), both inclusive bounds \(122\le R(25)\le123\) are asserted. |
| `rank_99_bounds` | **CONFIRMED** | Under exactly \(H\), both inclusive bounds \(481\le R(99)\le486\) are asserted. |
| `limit_bounds` | **CONFIRMED** | Over every field, there is an \(L:\mathbb R\) with `Tendsto` of the real quotient \(R(m)/m\) from `atTop` on `ℕ` to `𝓝 L`. The bounds \(165/34\le L\le79/16\) are unconditional; \(1626/335\le L\) is conditional on `(2 : K) ≠ 0`, and \(L\le54/11\) on \(H\). All these quotients are real. At \(m=0\) the quotient is Lean’s real \(0/0=0\), which does not affect the limit. |

**Vacuity checks.** When an extra field condition fails, the corresponding hypothesis-dependent theorem imposes no bound on that field. In `limit_bounds`, only the corresponding conditional inequality is then vacuous; convergence and the two unconditional bounds still apply. If the algorithm-length set were empty, `sInf ∅ = 0` would make the upper-only bounds automatic at that input, but would falsify the positive exact ranks and positive lower bounds there. The schoolbook algorithm rules this out.
