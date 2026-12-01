Außerhalb der Stufen, ungeprüft, kein Status.

# Polynomidentitäten und Derivation des Parameters

Paket A ist vollständig. S-03 konstruiert die Derivation auf `RatFunc k` über jedem Körper. S-04 verwendet eine übergebene Derivation `D` mit `D RatFunc.X = 1`. Die Charakteristikannahme `(2 : F) ≠ 0` steht ausdrücklich in S-01. Die Datei enthält kein `sorry`, kein `native_decide` und keine neuen Axiome.

## Aussagen

| Aussage | Lean-Name in `YangBounds.Slope` | Stand |
|---|---|---|
| S-01 | `eq_zero_of_quadratic_jet` | fertig ohne `sorry` |
| S-02 | `linear_form_chain_zero` | fertig ohne `sorry` |
| S-04 | `differentiate_evaluated_relation` | fertig ohne `sorry` |
| S-03 | `exists_parameter_derivation` | fertig ohne `sorry` |

- **S-01.** Der Beweiskörper aus `QuadraticJet.lean` wurde bytegleich übernommen. Die Deklaration steht jetzt in `YangBounds.Slope` und nennt den Körper `F`. Der Taylor-Koeffizient vom Grad zwei verschwindet, weil das Produkt aus diesem Koeffizienten und zwei null ist und zwei im Körper ungleich null ist.
- **S-02.** Für `b = 0` eliminiert der Beweis `V`. Bei `U ≠ 0` hätte `aff c d ^ 2 * U` mindestens Grad zwei, während `aff a b ^ 2 * W` höchstens Grad eins hat. Für `b ≠ 0` folgt aus der Determinantenannahme, dass `aff c d` an `x = −a/b` nicht verschwindet. Die beiden Relationen ergeben `U.eval x = V.eval x = 0`. Nach Kürzen von `X − C x` in der ersten Relation verschwindet auch der Quotient von `U` bei `x`. Damit teilt `(X − C x)²` das Polynom `U`, das Grad höchstens eins hat.
- **S-04.** `relationPolynomial M Y` ist die im Bauplan mit `P Y` bezeichnete Summe. `jet z j p` gibt den Wert der `j`-ten gewöhnlichen Ableitung von `p` bei `z`. `Derivation.map_aeval` und die Leibnizregel geben die Formel für Jetordnung null. Die formale Ableitung wirkt auf die Familie `M`, während jedes `C (Y i)` konstant ist. Dieselbe Rechnung mit der Familie der Ableitungen von `M i` liefert Jetordnung eins.
- **S-03.** Bei der Suche im gepinnten Mathlib-Quelltext fand ich keine fertige Derivation auf `RatFunc k`, die `RatFunc.X` auf eins abbildet. Der Beweis verwendet `RatFunc.liftOn'` für die Quotientenregel `(p′q − pq′)/q²`. Die Invarianz unter `(p,q) ↦ (ap,aq)` folgt durch Ausmultiplizieren und Kürzen mit den Nichtnullannahmen an `a` und `q`. `RatFunc.liftOn'_div` und `RatFunc.induction_on` reduzieren Additivität und Leibnizregel auf Polynomvertreter mit nichtverschwindendem Nenner. Für die Einbettung von Polynomen setzt der Beweis den Nenner auf eins. Dadurch folgen die Konstanteneigenschaft, die `k`-Linearität und `D RatFunc.X = 1` aus der gewöhnlichen Polynomableitung.

## Endgültige Signaturen

Die folgenden Signaturen stammen aus `#check` hinter dem Dateitext über `lake env lean --stdin` (Exitcode `0`). In S-01 hat `2` den Typ `F`. In S-03 hat der Existenzbinder `D` den Typ `Derivation k (RatFunc k) (RatFunc k)`.

```text
YangBounds.Slope.aff.{u} {F : Type u} [Field F] (a b : F) : Polynomial F
YangBounds.Slope.jet.{u} {F : Type u} [Field F] (z : F) : ℕ → Polynomial F → F
YangBounds.Slope.eq_zero_of_quadratic_jet.{u} {F : Type u} [Field F] (hTwo : 2 ≠ 0) (p : Polynomial F) (z : F)
  (hd : p.natDegree ≤ 2) (h₀ : Polynomial.eval z p = 0) (h₁ : Polynomial.eval z (Polynomial.derivative p) = 0)
  (h₂ : Polynomial.eval z (Polynomial.derivative (Polynomial.derivative p)) = 0) : p = 0
YangBounds.Slope.linear_form_chain_zero.{u} {F : Type u} [Field F] (a b c d : F) (U V W : Polynomial F)
  (hU : U.natDegree ≤ 1) (hW : W.natDegree ≤ 1) (hdet : a * d - c * b ≠ 0) :
  YangBounds.Slope.aff a b * V = YangBounds.Slope.aff c d * U →
    YangBounds.Slope.aff a b * W = YangBounds.Slope.aff c d * V → U = 0
YangBounds.Slope.relationPolynomial.{u, v} {k : Type u} [Field k] {I : Type v} [Fintype I] (M : I → Polynomial k)
  (Y : I → RatFunc k) : Polynomial (RatFunc k)
YangBounds.Slope.differentiate_evaluated_relation.{u, v} {k : Type u} [Field k] {I : Type v} [Fintype I]
  (D : Derivation k (RatFunc k) (RatFunc k)) (hz : D RatFunc.X = 1) (M : I → Polynomial k) (Y : I → RatFunc k)
  (j : Fin 2) :
  D (YangBounds.Slope.jet RatFunc.X (↑j) (YangBounds.Slope.relationPolynomial M Y)) =
    YangBounds.Slope.jet RatFunc.X (↑j + 1) (YangBounds.Slope.relationPolynomial M Y) +
      YangBounds.Slope.jet RatFunc.X (↑j) (YangBounds.Slope.relationPolynomial M fun i => D (Y i))
YangBounds.Slope.exists_parameter_derivation.{u} (k : Type u) [Field k] : ∃ D, D RatFunc.X = 1
```

## Lean-Lauf

- Grundlage war `main` bei `265237a9f0158ed58fda85ade947f38a78db1f60`.
- `lake env lean --version` meldete `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`.
- Mathlib war auf `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` ausgecheckt. Die Revision entspricht `lean/lake-manifest.json`.

Befehl für die endgültige Datei aus `lean/` (Exitcode `0`, Ausgabe ausschließlich von `#print axioms`).

```sh
lake env lean ../erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean
```

```text
'YangBounds.Slope.eq_zero_of_quadratic_jet' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.linear_form_chain_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.differentiate_evaluated_relation' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.exists_parameter_derivation' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Gelesene Grundlagen

Abschnitte 3 und 6 sowie Abschnitt 5, Punkte 1 bis 4, des Bauplans. Dazu die Taylor-Probe und der Modulkopf von Paket D. [Bauplan](../bauplan.md) · [Taylor-Probe](../QuadraticJet.lean) · [Modulmuster](../paket-d/SlopeErrorSpace.lean)

## Nicht ausgeführt

- Vollständiger Projektbau, GitHub-Actions-Prüflauf dieser Datei, Comparator, unabhängiger Aussagen-Abgleich und Zweitlauf mit `leanchecker`.
- Separater Lauf der unveränderten `QuadraticJet.lean` und Läufe an konkreten Körpern.
- Einbindung von Paket A in die übrigen Pakete oder in die Steigungsschranke für den Tensorrang.
