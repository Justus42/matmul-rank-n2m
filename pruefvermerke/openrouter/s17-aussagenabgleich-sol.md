# S17-04: Aussagen-Abgleich durch GPT 6.2 Sol (Stufe 17)

Anfrage wörtlich nach `erkundung/stufe17/s17-04-anfrage-sol-aussagen.md`, freigegeben von Justus am 17.12.2026 um 09:06 MEZ. Abgeschickt und abgeholt vom Begleitchat über die Bridge, Antwort unten wörtlich.

- Modell: `openai/gpt-6.2-sol`, Betreiber OpenAI (laut OpenRouter), Denkstufe high, Batch.
- Auftrag: `openrouter:batch-1797494785-VRG0Da2TERogdfjWaoKM`, abgegeben 17.12.2026, 09:06, fertig 09:07 MEZ. Kennung `mb-2.10.2-high-32000`.
- Eingelesen: `lean/MatMulRank/ChallengePlusOne.lean` (5 828 Zeichen) und `lean/MatMulRank/Definitions.lean` (2 720 Zeichen), beide mit `ref` `de3243397a61acbfdafc49cc6d29635982492a3f`. SHA-256 der Aussagen-Datei dort: `948fe942150184bd5b6b5220ff8ea253e04165508137e85b69583ca9771300bc`. `Definitions.lean` ist dort gleich wie auf `main` (vom Begleitchat mit `git diff` nachgesehen).
- Tokens: Eingabe 3 561, Ausgabe 856 (davon Denken 233). Kosten laut OpenRouter unter 0,01 US-$. `finish_reason: stop`.

## Antwort (wörtlich)

All five Lean statements match the intended statements. This confirms their wording, not their proofs; all five proof bodies are `sorry`.

| Theorem | Verdict | Reason |
|---|---|---|
| `yang_plus_one_all` | **CONFIRMED** | For every field, `4 ≤ n` and `n ≤ m` give exactly the intended range. The bound is `(n + 2) * m + n - 2` for format `⟨n, 2, m⟩`. The subtraction is on naturals and does not truncate because the quantity before `- 2` is at least `n ≥ 4`. |
| `stapleton_plus_one_all` | **CONFIRMED** | For every field, the hypotheses are exactly `4 ≤ n`, `n ≤ m`, and `3 ≤ p`. The bound is `(n + p) * m + n - 1` for format `⟨n, p, m⟩`. The natural-number subtraction does not truncate. |
| `plus_one_bundle` | **CONFIRMED** | For every field, the hypotheses are exactly `4 ≤ n`, `n ≤ m`, and `2 ≤ p`. For format `⟨n, p, m⟩`, Lean subtracts `2` from `(n + p) * m + n` without truncation, then adds the natural number `1` if `3 ≤ p` and `0` otherwise. In the allowed range, the `0` case is exactly `p = 2`. |
| `three_three_plus_one_ge_five` | **CONFIRMED** | For every field and natural `m` with `5 ≤ m`, the bound is exactly `6 * m + 2` for format `⟨3, 3, m⟩`. |
| `rank_four_two_five_eq_32` | **CONFIRMED** | The statement is exactly `tensorRank K 4 2 5 = 32`. The field restriction `(2 : K) ≠ 0` is an ordinary hypothesis, not a typeclass instance. |

The shared definition blocks are character-for-character identical. They use dimensions in the order `(n, l, m)`: an `n × l` matrix times an `l × m` matrix, producing an `n × m` matrix. `[Field K]` supplies the field structure in each theorem; no **additional** condition on the field is encoded as a typeclass instance.

There is no vacuity from the hypotheses, which are satisfiable, or from `sInf`: the schoolbook algorithm gives a length `n * l * m`, so the set of lengths is nonempty and its infimum is its least element. Even if the set were empty, `sInf ∅ = 0` would make the four positive lower bounds and the equality to `32` false, not trivially true.
