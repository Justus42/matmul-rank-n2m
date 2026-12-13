# Anfrage S16-04 (Stufe 16): Aussagen-Abgleich durch GPT 6.2 Sol (Batch über die Bridge)

Diese Anfrage geht erst nach ausdrücklicher Freigabe durch Justus raus.

Einstellungen:

- Werkzeug `ask_openrouter`, Modell `openai/gpt-6.2-sol`, hohe Denkstufe, `batch: true`;
- Datei `lean/MatMulRank/ChallengePappus.lean` mit `ref` `be22c616ed00c109f37d3a317a8a116d26277156` (SHA-256 `d4e7ece3…51bd8`);
- dazu `lean/MatMulRank/Definitions.lean` auf `main`.

Wie im Protokoll vorgesehen, gehen weder Herkunft noch Vorgeschichte noch andere Urteile mit.

## Text der Anfrage

You are reviewing a Lean 4 statement file. Read only the two attached files.

Below are nine intended mathematical statements. For EACH of the nine theorems in `ChallengePappus.lean`, decide separately whether the Lean statement says exactly the intended statement. Check:

- the matrix format;
- the field;
- the hypotheses;
- every number;
- natural-number subtraction and division;
- the limit with `Tendsto`.

Also check two things: that no condition on the field appears as a typeclass instance, and that the shared definition block equals the one in `Definitions.lean`. Point out any way in which a statement could be vacuous, trivially true or read differently than intended, for example via `sInf ∅ = 0`. Answer per theorem with CONFIRMED or NOT CONFIRMED and a short reason.

Notation:

- K is a field.
- R(m) is the tensor rank of ⟨3,2,m⟩ matrix multiplication over K: a 3×2 matrix times a 2×m matrix, bilinear algorithms, minimal number of products.
- H means "K has an element other than 0 and 1".

1. rank_16: every field: R(16) = 79.
2. ranks_13_to_15: under H: R(13) = 64, R(14) = 69, R(15) = 74.
3. upper_floor16: every field, every m ≥ 3: R(m) ≤ 5m − ⌊m/16⌋.
4. upper_floor25: under H, every m ≥ 3: R(m) ≤ 5m − ⌊2m/25⌋.
5. lower_all: every field, every m: 165m ≤ 34·R(m).
6. lower_ne_two: if 2 ≠ 0 in K, every m: 1626m ≤ 335·R(m).
7. rank_25_bounds: under H: 122 ≤ R(25) ≤ 123.
8. rank_99_bounds: under H: 481 ≤ R(99) ≤ 486.
9. limit_bounds: every field: R(m)/m converges to some L with 165/34 ≤ L ≤ 79/16; moreover 1626/335 ≤ L if 2 ≠ 0 in K, and L ≤ 54/11 under H.
