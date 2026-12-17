# Anfrage S17-04 (Stufe 17): Aussagen-Abgleich durch GPT 6.2 Sol (Batch über die Bridge)

Diese Anfrage geht erst nach ausdrücklicher Freigabe durch Justus raus.

## Einstellungen

- Werkzeug `ask_openrouter`, Modell `openai/gpt-6.2-sol`, hohe Denkstufe, `batch: true`.
- Dateien:
  - `lean/MatMulRank/ChallengePlusOne.lean` mit `ref` `de3243397a61acbfdafc49cc6d29635982492a3f` (SHA-256 `948fe942…00bc`);
  - `lean/MatMulRank/Definitions.lean` auf `main`.

Wie im Protokoll vorgesehen, gehen weder Herkunft noch Vorgeschichte noch andere Urteile mit.

## Text der Anfrage

You are reviewing a Lean 4 statement file. Read only the two attached files.

Below are five intended mathematical statements. For EACH of the five theorems in `ChallengePlusOne.lean`, decide separately whether the Lean statement says exactly the intended statement. Check:

- the matrix format and the order of the dimensions;
- the field;
- the hypotheses;
- every number;
- natural-number subtraction;
- the reading of `if … then 1 else 0`.

Also check two things:
- that no condition on the field appears as a typeclass instance;
- that the shared definition block equals the one in `Definitions.lean`.

Point out any way in which a statement could be vacuous, trivially true or read differently than intended, for example via `sInf ∅ = 0` or truncated subtraction. Answer per theorem with CONFIRMED or NOT CONFIRMED and a short reason.

Notation: K is a field. R_K(⟨n,p,m⟩) is the tensor rank of multiplying an n×p matrix by a p×m matrix over K: bilinear algorithms, minimal number of products. Every condition on K is a hypothesis of the theorem.

1. yang_plus_one_all: every field K, all natural numbers n, m with 4 ≤ n ≤ m: (n+2)m + n − 2 ≤ R_K(⟨n,2,m⟩).
2. stapleton_plus_one_all: every field K, all n, p, m with 4 ≤ n ≤ m and p ≥ 3: (n+p)m + n − 1 ≤ R_K(⟨n,p,m⟩).
3. plus_one_bundle: every field K, all n, p, m with 4 ≤ n ≤ m and p ≥ 2: (n+p)m + n − 2 + [p ≥ 3] ≤ R_K(⟨n,p,m⟩), where [p ≥ 3] is 1 if p ≥ 3 and 0 otherwise.
4. three_three_plus_one_ge_five: every field K, every m ≥ 5: 6m + 2 ≤ R_K(⟨3,3,m⟩).
5. rank_four_two_five_eq_32: every field K with 2 ≠ 0 in K: R_K(⟨4,2,5⟩) = 32.

## Ablage

Die Antwort legt der Begleitchat wörtlich als `pruefvermerke/s17-aussagenabgleich-sol.md` ab, mit Modell, Zeit, Kosten und Anfrage-ID.
