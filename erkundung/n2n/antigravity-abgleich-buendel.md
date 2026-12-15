Außerhalb der Stufen, ungeprüft, kein Status.

# Zweiter Aussagen-Abgleich für Yang + 1 (Antigravity)

**Ergebnis: bestanden.**

Beide Lean-Aussagen — `MatMulRank.yang_plus_one_all` in `erkundung/n2n/lean/paket-buendel/BundleStatements.lean` und `MatMulRank.yang_plus_one_symmetric` in `erkundung/n2n/lean/paket-buendel-astra/BundleSymmetric.lean` — formulieren genau die beanspruchten mathematischen Untergrenzen für den Tensorrang $R_K(\langle n, 2, m \rangle)$ über einem beliebigen Körper $K$, ohne Abschwächung, ohne leere Lesart, ohne abschneidende $\mathbb{N}$-Subtraktion und ohne versteckte Zusatzbedingungen an $K$. Beide Schreibweisen der symmetrischen Schranke sind algebraisch identisch.

**Lesestand:** `main` auf Commit `ebc281efa9863015f10d32df10941c7522a48815` (`ebc281e`).
**Gelesene Dateien (streng nach „Lies nur“):**
- `erkundung/n2n/lean/paket-buendel/BundleStatements.lean`
- `erkundung/n2n/lean/paket-buendel-astra/BundleSymmetric.lean`
- `lean/MatMulRank/Definitions.lean`

**Prüfgrenze:** Ein Durchgang, kein Lean-Build. Geprüft wird ausschließlich der Aussagen-Abgleich (nicht die Beweise: `BundleStatements.lean` ist eine Statement-Datei mit `sorry`, und `BundleSymmetric.lean` importiert `MatMulRank.tensorRank` sowie `MatMulRank.yang_plus_one_all` über `YangBounds.BundleSolution`, das gemäß „Lies nur“ nicht gelesen wurde; der Abgleich setzt voraus, dass `YangBounds.BundleSolution` exakt die Definition `MatMulRank.tensorRank` aus `lean/MatMulRank/Definitions.lean` verwendet).

---

## 1. Abgleich der gemeinsamen Definitionen (`BilinearAlgorithm`, `tensorRank`)

### 1.1 Übereinstimmung zwischen `BundleStatements.lean` und `Definitions.lean`
- Die Importe in `BundleStatements.lean` (Z. 1–9) und `lean/MatMulRank/Definitions.lean` (Z. 1–8) sind identisch (`module`, `Mathlib.Algebra.Field.Defs`, `Mathlib.Algebra.Module.LinearMap.Defs`, `Mathlib.Data.Matrix.Mul`, `Mathlib.Order.Lattice.Nat`, `@[expose] public section`).
- Der Definitionsblock zwischen `BEGIN SHARED DEFINITIONS` und `END SHARED DEFINITIONS` (`BundleStatements.lean` Z. 59–91 vs. `Definitions.lean` Z. 26–58) ist zeichengetreu identisch.

### 1.2 Format und Reihenfolge der Faktoren in `BilinearAlgorithm`
```lean
structure BilinearAlgorithm (K : Type u) [Field K] (n l m r : ℕ) where
  alpha : Fin r → (Matrix (Fin n) (Fin l) K →ₗ[K] K)
  beta : Fin r → (Matrix (Fin l) (Fin m) K →ₗ[K] K)
  coeff : Fin r → Matrix (Fin n) (Fin m) K
  correct : ∀ (A : Matrix (Fin n) (Fin l) K) (B : Matrix (Fin l) (Fin m) K),
    A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k
```
- **Dimensionen und Reihenfolge:** `(n l m r : ℕ)` bezeichnet die Multiplikation einer $(n \times l)$-Matrix `A` mit einer $(l \times m)$-Matrix `B` zu einer $(n \times m)$-Matrix `A * B` (das gewöhnliche Mathlib-Matrixprodukt aus `Mathlib.Data.Matrix.Mul`, kein Hadamard-Produkt).
- **Faktoren:** Für jedes `k : Fin r` ist `alpha k` eine $K$-Linearform auf $K^{n \times l}$, `beta k` eine $K$-Linearform auf $K^{l \times m}$ und `coeff k` eine feste $(n \times m)$-Matrix über $K$. Die Gleichung `A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k` ist exakt eine Zerlegung des Matrixmultiplikationstensors $\langle n, l, m \rangle \in (K^{n \times l})^* \otimes_K (K^{l \times m})^* \otimes_K K^{n \times m}$ in eine Summe von $r$ Rang-1-Tensoren (bilineare / nicht-kommutative Komplexität, keine Vermischung von Einträgen aus `A` und `B`).
- **Einsetzung in beiden Sätzen:** Beide Sätze verwenden `tensorRank K n 2 m`, also $l = 2$ als innere Dimension und $n, m$ als äußere Dimensionen: exakt $\langle n, 2, m \rangle$.

### 1.3 Definition von `tensorRank` (keine leere Lesart)
```lean
noncomputable def tensorRank (K : Type u) [Field K] (n l m : ℕ) : ℕ :=
  sInf {r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}
```
- **Nichtleerheit:** Für jeden Körper $K$ und alle $n, l, m \in \mathbb{N}$ liefert der Schulalgorithmus einen expliziten `BilinearAlgorithm K n l m (n * l * m)` (für jedes Tripel $(i, p, j) \in \mathrm{Fin}\, n \times \mathrm{Fin}\, l \times \mathrm{Fin}\, m$: Projektionen $A \mapsto A_{i,p}$ und $B \mapsto B_{p,j}$ als $K$-Linearformen sowie die Standardbasismatrix $E_{i,j}$). Die Trägermenge ist daher stets nichtleer, und `sInf` auf `ℕ` ist exakt ihr kleinstes Element — also der exakte Tensorrang $R_K(\langle n, l, m \rangle)$.
- **Richtung bei hypothetischer Leere:** Selbst die Mathlib-Konvention `sInf ∅ = 0` kann keine der beiden Untergrenzen trivial wahr machen: Bei leerer Menge wäre `tensorRank K n 2 m = 0`, was für $n, m \ge 4$ beide Aussagen falsch machen würde ($26 \le 0$ bzw. $28 \le 2$). Eine leere Lesart ist doppelt ausgeschlossen.

---

## 2. Prüfung der beiden Sätze

### 2.1 `yang_plus_one_all` (`BundleStatements.lean`, Z. 99–100)
```lean
theorem yang_plus_one_all (K : Type u) [Field K] (n m : ℕ) (hn : 4 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + n - 2 ≤ tensorRank K n 2 m
```
- **Hypothesen:** `4 ≤ n` und `n ≤ m` entsprechen exakt $4 \le n \le m$ für $n, m \in \mathbb{N}$.
- **Klammerung und natürliche Subtraktion:** In Lean 4 bindet `*` stärker als `+` und `-`; `+` und `-` sind linksassoziativ. Die linke Seite lautet also `(((n + 2) * m) + n) - 2`. Unter $4 \le n \le m$ gilt $(n + 2)m + n \ge 6 \cdot 4 + 4 = 28 \ge 2$ (schon $n \ge 4 > 2$ reicht). Die abgeschnittene $\mathbb{N}$-Subtraktion schneidet daher niemals ab und stimmt exakt mit der ganzzahligen Subtraktion überein.
- **Ergebnis:** Die Lean-Aussage ist äquivalent zu
  $$R_K(\langle n, 2, m \rangle) \ge (n + 2)m + n - 2 \qquad (\forall\, K \text{ Körper},\; \forall\, 4 \le n \le m).$$

### 2.2 `yang_plus_one_symmetric` (`BundleSymmetric.lean`, Z. 26–27)
```lean
theorem yang_plus_one_symmetric (K : Type u) [Field K] (n m : ℕ) (hn : 4 ≤ n) (hm : 4 ≤ m) :
    n * m + n + m + max n m ≤ tensorRank K n 2 m + 2
```
- **Hypothesen:** `4 ≤ n` und `4 ≤ m` entsprechen exakt $n, m \ge 4$ ohne Ordnungsannahme zwischen $n$ und $m$.
- **Keine natürliche Subtraktion:** Die Konstante `2` steht additiv auf der rechten Seite (`+ 2`), sodass gar keine Subtraktion auf `ℕ` vorkommt. Da über $\mathbb{Z}$ (und wegen $n m + n + m + \max(n,m) \ge 28 \ge 2$ auch über $\mathbb{N}$) gilt:
  $$n m + n + m + \max(n, m) \le R + 2 \iff R \ge n m + n + m + \max(n, m) - 2,$$
  sind beide Ungleichungsformen strikt äquivalent.
- **Gleichheit der beiden Schreibweisen:** Sei $a = \min(n, m)$ und $b = \max(n, m)$. Für alle $n, m \in \mathbb{N}$ gilt $a b = n m$, $a + b = n + m$ und $b = \max(n, m)$, also:
  $$(a + 2)b + a - 2 = a b + 2 b + a - 2 = a b + (a + b) + b - 2 = n m + n + m + \max(n, m) - 2.$$
  Fallweise Kontrolle:
  - Für $n \le m$ ($a = n$, $b = m$): $(n + 2)m + n - 2 = n m + 2 m + n - 2 = n m + n + m + m - 2$.
  - Für $m \le n$ ($a = m$, $b = n$): $(m + 2)n + m - 2 = n m + 2 n + m - 2 = n m + n + m + n - 2$.
  Beide Schreibweisen sind damit für alle $n, m \in \mathbb{N}$ exakt gleich; insbesondere steht der größere Faktor $b = \max(n, m)$ mit Koeffizient $2$ (nicht das schwächere $\min(n, m)$).

---

## 3. Körperbedingungen und Umgebung

- Beide Sätze quantifizieren über `(K : Type u) [Field K]` mit freiem Universum `u` und ohne weitere Typklassen oder `variable`-Deklarationen im Abschnitt.
- Es gibt keine Einschränkung auf Charakteristik (`CharZero`, `char ≠ 2` o. ä.), keine Endlichkeits- oder Unendlichkeitsannahme (gilt über $\mathbb{F}_2$ ebenso wie über $\mathbb{Q}, \mathbb{R}, \mathbb{C}$), keine algebraische Abgeschlossenheit und nicht einmal `[DecidableEq K]`.
- `Field` in Mathlib (`Mathlib.Algebra.Field.Defs`) bezeichnet genau einen kommutativen Körper mit $0 \neq 1$.

---

## 4. Zahlenwerte für $(n, m) \in \{(4,4), (4,5), (5,4), (6,9)\}$

| $(n, m)$ | $a = \min(n,m)$, $b = \max(n,m)$ | `yang_plus_one_all`: $(n+2)m + n - 2$ | `yang_plus_one_symmetric` (Lean-Form): $nm + n + m + \max(n,m) \le R + 2$ | `yang_plus_one_symmetric` ($(a,b)$-Form): $(a+2)b + a - 2$ | Untergrenze für $R_K(\langle n,2,m \rangle)$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $(4, 4)$ | $a = 4, b = 4$ | $(4+2)\cdot 4 + 4 - 2 = 26$ | $16 + 4 + 4 + 4 = 28 \le R + 2 \iff R \ge 26$ | $(4+2)\cdot 4 + 4 - 2 = 26$ | $\ge 26$ |
| $(4, 5)$ | $a = 4, b = 5$ | $(4+2)\cdot 5 + 4 - 2 = 32$ | $20 + 4 + 5 + 5 = 34 \le R + 2 \iff R \ge 32$ | $(4+2)\cdot 5 + 4 - 2 = 32$ | $\ge 32$ |
| $(5, 4)$ | $a = 4, b = 5$ | *nicht anwendbar* ($5 \le 4$ falsch) | $20 + 5 + 4 + 5 = 34 \le R + 2 \iff R \ge 32$ | $(4+2)\cdot 5 + 4 - 2 = 32$ | $\ge 32$ |
| $(6, 9)$ | $a = 6, b = 9$ | $(6+2)\cdot 9 + 6 - 2 = 76$ | $54 + 6 + 9 + 9 = 78 \le R + 2 \iff R \ge 76$ | $(6+2)\cdot 9 + 6 - 2 = 76$ | $\ge 76$ |

Anmerkung zu $(5, 4)$: Eine ungeprüfte Auswertung der unsymmetrischen Formel $(n+2)m + n - 2$ an $(5,4)$ ergäbe nur $7 \cdot 4 + 5 - 2 = 31$; `yang_plus_one_all` schließt diesen Fall durch `hm : n ≤ m` korrekt aus, während `yang_plus_one_symmetric` durch `+ max n m` die volle Schranke $32$ (gleich $(4, 5)$) liefert.
