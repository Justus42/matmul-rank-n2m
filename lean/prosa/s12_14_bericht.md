# Bericht S12-14: L-19 bis L-23 (Einschränkung auf Fasern, Linearität in λ, Büschel, Schlüssel)

> Dieser Bericht setzt keinen Status und enthält kein Prüfurteil. Den Status setzt nur der Orchestrator. Maßgeblich ist der Lauf in GitHub Actions auf dem Pull Request und auf `stufe12`.

- Auftrag: S12-14, Stufe 12, Runde 4, Rolle Formalisierer. Grundlage: `stufe12` bei `c47bc26`.
- Gelesen: `CLAUDE.md`; aus `PROTOKOLL.md` die Stellen zu Stufe 12 („Aussagen ändern“, „Prüfung“); das Ende von `LOG.md` (Runde 2 und Vergabe Runde 3); auf `stufe12` `lean/prosa/s12_328_bauplan.md` Abschnitte 1, 2, 6.3, 8, 11.2, 11.3 und `lean/prosa/s12_10_bericht.md` (Kopf, Abschnitte 1 und 2); `R328Einschr.lean`, `R328Buendel.lean`, `R328Defs.lean`, `R328D.lean`; Definitionen und Hilfssätze in `K327Defs.lean`, `K327SatzG.lean` (`satzG_mem_fiber`, `satzG_mem_Om`, `satzG_chi_of_mem`, `satzG_chi_of_not_mem`), `FamDefs.lean` (`V0`, `subP1`, `omega12`, `delta`, `cube`), `FamDelta.lean` (`delta_props`), `FamBasics.lean` (`scaled_basics_gen`, Kopf).
- Nicht gelesen: `STATUS.md`, die Hinweise der Wegprüfung (`pruefer/berichte/s12-08-wegpruefung.md`, `erkundung/s12-wegpruefung/openrouter/antwort-astra.md`), `erkundung/astra-erweiterung*/`, `erkundung/gemini-frage/`, `pruefvermerke/`, `archiv/`, `versuche/`. Den Hinweis zu (5.15) kenne ich nur aus dem Auftrag (siehe Abschnitt 4).
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt die Einzeleinträge `lean-upper-3x2x6`, `lean-yang-bounds`, `lean-build-cloud`, `git-regeln`. Benutzt habe ich daraus nur den Hinweis, die Toolchain aus den GitHub-Releases zu laden.
- Keine Subagenten, keine Fremdmodell-Anfrage, kein eigenes Axiom, kein `native_decide`. Nichts ins Projektgedächtnis geschrieben.

## 1. Ergebnis

Die fünf Sätze sind ohne `sorry` bewiesen, im unveränderten Wortlaut:

| Nr. | Satz | Datei | Schritt |
|---|---|---|---|
| L-19 | `R328.chi_Z_le` | `R328Einschr.lean` | (5.10) |
| L-20 | `R328.chi_V0_le` | `R328Einschr.lean` | (5.11) |
| L-21 | `R328.pencil` | `R328Buendel.lean` | (5.16) |
| L-22 | `R328.fl_linear` | `R328Einschr.lean` | (5.14) |
| L-23 | `R328.key_zero` | `R328Einschr.lean` | (5.17) |

**Lokaler Bau** (Lean 4.36.0 aus dem GitHub-Release von `leanprover/lean4`, Mathlib-Cache über `lake exe cache get`; `elan.lean-lang.org` war gesperrt, 403, ich habe elan deshalb nicht benutzt): `lake build YangBounds.R328Einschr YangBounds.R328Buendel` „Build completed successfully (3995 jobs)“. `#print axioms` gibt für alle fünf Sätze `[propext, Classical.choice, Quot.sound]`. Maßgeblich ist der Lauf in Actions; Lauf- und Jobnummer stehen in der Meldung an den Orchestrator.

## 2. Abweichungen vom Wortlaut

Keine. `git diff` gegen `c47bc26` entfernt in beiden Dateien nur die fünf Zeilen `sorry`; Satzköpfe und die Definition `det2` sind unverändert. Geändert sind außerdem die beiden Kopfkommentare der Dateien (Hinweis auf diesen Auftrag statt „carries a `sorry`“).

Eine Warnung bleibt: In L-19 wird die Voraussetzung `hs : Scaled alg` nicht benutzt (Linter `unusedVariables`). Ich habe sie im Wortlaut stehen lassen.

## 3. Beweise

Neue Hilfssätze, alle in meinen beiden Dateien:

- `R328Einschr.lean`, Abschnitt `Helpers`: `chi_mul_apply` ((χ_ξ·v)(t) ist v(t) auf der Faser, sonst 0), `chi_eq_zero_of_empty`, `alpha_eq_of_fiber` ((5.1): unter (FE) ist α_t auf einer Faser in Ω konstant), `ab_eq_of_fiber` (dasselbe für a_i, b_i), `mem_subP1` (Elemente von X + a_1·X + a_2·X).
- `R328Buendel.lean`: `quad_zero` (X²A − XB + C mit drei verschiedenen Nullstellen ist null), `det2_cramer` (det(p, q)·x = det(x, q)·p − det(x, p)·q in K²), `eq_zero_of_det2`, `det2_trans`.

**L-19 (5.10).** Ist die Faser leer, ist χ_ξ = 0. Sonst sei t_0 in der Faser. Nach `alpha_eq_of_fiber` sind a_i, b_i, also auch c_i und ω_12 auf der Faser gleich ihrem Wert in t_0. Für y ∈ D_N = V_0 + a_1V_0 + a_2V_0 (Voraussetzung `hN`) ist y = v_0 + a_1v_1 + a_2v_2, und v := v_0 + a_1(t_0)v_1 + a_2(t_0)v_2 ∈ V_0 stimmt auf der Faser mit y überein. Ein Element von Z ist nach `hJ` gleich Θ(δ(h)) mit h ∈ D_N³, nach `Fam.delta_props` gleich −(c_1h_0 + c_2h_1 + ω_12h_2); mit den eben gewählten v_i für h_i ist −(c_1(t_0)v_0 + c_2(t_0)v_1 + ω_12(t_0)v_2) ∈ V_0 das gesuchte Urbild. Die Gleichheit nach Multiplikation mit χ_ξ wird Stelle für Stelle gezeigt.

**L-20 (5.11).** Leere Faser wie oben. Sonst t_0 in der Faser, t_0 ∈ Ω, also Rang α_{t_0} = 2, und nach `scaled_basics_gen` (T1) ist (c_1(t_0), c_2(t_0)) ≠ (0, 0). Wähle λ = (1, 0) oder (0, 1) mit c_λ(t_0) ≠ 0. Für v ∈ V_0 liegen v und ℓ·v in D_N; nach (D2) und `hD` liegen u, s, u′, s′ in U. Das Urbild ist (c_0²)⁻¹·(c_0u + ℓ_0(b_0u − s) − (b_0u′ − s′)) mit den Werten c_0, ℓ_0, b_0 in t_0; auf der Faser folgt die Gleichheit aus (D3) Stelle für Stelle (`field_simp`, `linear_combination`).

**L-21 (5.16).** Wie im Bauplan: `quad_zero` gibt (i) det(R v, R w) = 0, (ii) det(S v, S w) = 0, (iii) det(R v, S w) + det(S v, R w) = 0. Fallunterscheidung: R = 0 (dann λ = (q_1, −q_0) für einen Wert q ≠ 0 von S, oder λ = (1, 0) bei S = 0); sonst p = R v_0 ≠ 0; S = 0 (λ = (p_1, −p_0)); sonst q = S w_0 ≠ 0; det(p, q) = 0 (λ = (p_1, −p_0), mit `det2_trans` für S); sonst (A2) mit f(v) = det(R v, q). Auf ker f ist R v = 0 nach `eq_zero_of_det2` (mit (i) für v, v_0), dann S v = 0 nach (iii) für v, v_0 und (ii) für v, w_0. Abweichend vom Bauplan arbeitet der Beweis nicht mit Zerlegungen R = f·p, S = g·q, sondern direkt mit Determinanten in K²; das Ergebnis ist dasselbe.

**L-22 (5.14).** h ↦ π(ℓ_λ·h) ist linear in λ (`piNl_apply`, `map_smul`, `map_add`, dann Gleichheit der Argumente in J); beide Komponenten von F_λ werden danach Stelle für Stelle mit `ring` verglichen.

**L-23 (5.17).** (D3) mit F_λ(h) = F_λ(w) = 0 gibt c²·h = 0, (D4) gibt h = 0.

## 4. Lücken und Hinweise

Keine Lücke gefunden. Zum Hinweis der Wegprüfung, in (5.15) sei die Linearität von F_{e_i} in h nicht begründet (aus dem Auftrag, die Berichte selbst habe ich nicht gelesen): In Lean ist `Fl alg l` nach Definition eine lineare Abbildung `↥(f0N alg) →ₗ[K] …` (`R328Defs.lean`), aus π auf J (`Fam3.piJ`, linear) und Multiplikationen zusammengesetzt. L-22 betrifft die Linearität in λ, nicht in h; (5.15) selbst gehört zu L-26 und ist nicht Teil dieses Auftrags.

## 5. Dateien

| Datei | SHA-256 (vor dem Commit) |
|---|---|
| `lean/YangBounds/R328Einschr.lean` | `6d3d22fd184f18b8e1b99545e17dbc8cd378ea8b099b1f4e6e629365786dc7e2` |
| `lean/YangBounds/R328Buendel.lean` | `023de6adaabae0f7cb5bbab48ce0b4ce3ef5d1d80810e1cec756292fc2fe323b` |
| `lean/prosa/s12_14_bericht.md` | dieser Bericht |

Keine anderen Dateien geändert.
