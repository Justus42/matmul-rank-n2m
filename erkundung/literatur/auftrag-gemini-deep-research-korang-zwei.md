Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Gemini Deep Research: Eigenwertklassen und Rangkosten in Büscheln und quadratischen Matrixpolynomen

Ein einziger Prompt (Deep Research). Ergebnis als PDF; Justus legt es unter `erkundung/literatur/gemini-korang-zwei.pdf` ab, der Begleitchat schreibt eine Notiz dazu.

Zweck: Vorbild oder Werkzeug für ein Lemma, das bei A₉ gesättigte Spektralklassen mit Korang ≥ 2 ausschließt (`char2-allgemein/claude/chatgpt-a9-profile.md`, Lesenotiz daneben). Die Beschreibung im Prompt ist eine Vereinfachung; maßgeblich sind die Quellen im Repo.

## Prompt

```
Research question (mathematics: algebraic complexity theory, linear algebra). Please write a literature report in German, with exact references (authors, title, year, journal or arXiv number, theorem numbers).

Context: We prove lower bounds for the tensor rank of the matrix multiplication tensor <3,2,m> over arbitrary fields, including characteristic 2. In one case of our argument a hypothetical short bilinear algorithm produces the following linear-algebra structure, over an arbitrary field F of characteristic 2:
- two linear operators T, N on a space V of dimension 17, and the quadratic matrix polynomial M(x) = x^2 I + x T + N (equivalently a companion linearization on V ⊕ V);
- a surjective linear map π: V → W, dim W = 9;
- for each eigenvalue β of M, the multiplicity m_β = dim ker M(β) and a "corank" δ_β = 9 − dim π(M(β)V);
- the counts satisfy Σ δ_β = 11, m_β ≥ 3 δ_β, and Σ (m_β − 3 δ_β) = 1;
- for an eigenvalue with m_β = 3 δ_β ("saturated class"), m_β rank-one product forms P_s ⊗ ℓ_s (P_s ∈ F^3, ℓ_s a linear form on a δ_β-dimensional space H_β) form a basis of F^3 ⊗ H_β, and they come from an identity of the shape u ⊗ χ = Σ_s P_s(u) ℓ_s(χ) Γ_s.
For δ_β = 1 we have a detailed normal form (three non-collinear points). We want to show that saturated classes with δ_β ≥ 2 cannot occur, or find what such a class must look like.

Please search for results that could serve as a model or tool:
1. Rank of pairs of bilinear forms and of 3-slice tensors via Kronecker / Weierstrass canonical forms (Ja'Ja' 1979 and later work, Grigoriev, Sumi–Miyazaki–Sakata, and others), especially how non-simple eigenvalues or large geometric multiplicity increase the rank, and what is known over small fields or in characteristic 2.
2. Tensor rank or bilinear complexity of matrix polynomials and quadratic eigenvalue problems (companion linearizations), and lower bounds where each eigenvalue class has a fixed "cost" per corank.
3. Structure, uniqueness or classification of optimal (minimal-rank) decompositions of small tensors such as <1,2,3>, <2,2,1>, <3,2,1> or F^3 ⊗ F^2 (de Groote, Burichenko, isotropy groups, varieties of optimal algorithms), in particular when the rank-one terms must come from points of a fixed curve or satisfy Frobenius-type conditions in characteristic 2.
4. Any lower-bound proof for <n,2,m> or <2,2,m> (Hopcroft–Kerr 1971, Bläser, Ja'Ja'–Takche 1985, Shitov 2026, Yang 2026, Tsyganov et al. 2026) that groups the summands of an algorithm by eigenvalues of an operator pencil and charges each group by its corank.

For each relevant result: exact statement, hypotheses on the field (algebraically closed? large enough? characteristic?), and how close it is to the structure above. Say clearly if nothing close was found. Do not invent references; mark anything you could not verify in the original.
```
