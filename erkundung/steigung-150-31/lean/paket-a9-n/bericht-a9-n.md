Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Paket N: Torusschranke für unabhängige Linearformen (Nr. 31 der Wegdatei, ohne Bézout)

## Auftrag und Rahmen

Gelesen habe ich nur `CLAUDE.md` und die Leseliste des Auftrags:

- `erkundung/char2-allgemein/claude/chatgpt-a9-nr31-ohne-bezout.md` ganz (§1 Herleitung, §2 Baufolge N1 bis N8);
- `erkundung/char2-allgemein/claude/pruefung-chatgpt-a9-nr31-ohne-bezout.md` ganz;
- aus `codex-astra-a9-lean-bauplan.md` Zeile 31 der Abgleichstabelle und Zeile „N“ der Pakettabelle;
- `3578b6e8-chatgpt-a9-wegdatei-starrheit.md` habe ich nicht eigens geöffnet. Nr. 28, 29 und 31 kenne ich nur aus den Zitaten in §0 und §1.5 des Weg-Dokuments und aus Bericht M;
- `paket-a9-m/bericht-a9-m.md` ganz, aus `RigidCubicsM.lean` und `RigidQuadricM.lean` die Köpfe und Beweise, die N benutzt (gezielt gelesen);
- aus den Paketen A bis L nichts außer der Modulliste `paket-a9-module.txt`.

`PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Es gab keine Subagenten und keine Fremdmodelle. Aus dem Projektgedächtnis war nichts eingeblendet.

Der Auftragstext brach bei „Bau: wie in Beri…“ ab. Den Abschnitt zur Abgabe habe ich also nicht gesehen. Ich bin wie in Bericht M verfahren: lokaler Bau, die neuen Dateien unter `paket-a9-n/`, ein Block `# Paket N` in der Modulliste. Committet und gepusht habe ich auf den Sitzungszweig. Einen Pull Request habe ich nicht geöffnet.

Die Pakete A bis M sind unverändert. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und die Workflows sind unverändert. An `paket-a9-module.txt` habe ich nur den Block `# Paket N` mit zwei Zeilen direkt hinter dem Block `# Paket M` eingefügt (Bauordnung: N nach M).

## Ergebnis in Kürze

Es gibt zwei neue Lean-Dateien, beide ohne `sorry`. Alle Köpfe schließen, auch der Endpunkt im Rahmen.

- `TorusCoreN.lean`: der skalare Kern N1 bis N7. Hauptsatz ist `torus_bound_affine`. Die Datei importiert nur Mathlib.
- `TorusBoundN.lean`: der Adapter N8 (`torus_bound`) an der tatsächlichen Schnittstelle `CubicData` aus M, dazu der Anschluss (`CubicData.dfc_card_le_three`, `defective_card_le_three`) und der Endpunkt `caseA_contradiction : CaseA alg M → DiagWitness M f → False`.

Eine Lücke in der Prosa von §1.3 und §1.4 habe ich nicht gefunden. Die Fallunterscheidung und die Zählung schließen in Lean so, wie die Prosa sie beschreibt. Schritte, die dort nur als Behauptung stehen, sind hier eigene Sätze (Abschnitt „Prosa und Lean“). Ein Eingang außerhalb von A bis M fehlt nicht.

## Dateien

| Datei | Zeilen | SHA-256 |
|---|---|---|
| `TorusCoreN.lean` | 299 | `7f862efae802d1b8adb0afef0c545b243ae270f3f1f60017070e020af9aa8269` |
| `TorusBoundN.lean` | 238 | `0fb07a485ee9c8d70cd6e96e926b02775c10aa811368045d17dd93eb8e628ed5` |

Importe:
- `TorusCoreN` importiert `Mathlib.Algebra.Polynomial.Roots`, `Mathlib.Algebra.Polynomial.Degree.Lemmas`, `Mathlib.Algebra.CharP.Defs`, `Mathlib.Tactic.LinearCombination` und `Mathlib.Tactic.FinCases`.
- `TorusBoundN` importiert `YangBounds.RigidQuadricM` (also transitiv A bis M) und `YangBounds.TorusCoreN`.

Beide Dateien beginnen wie A bis M mit `module` / `public import` / `@[expose] public section`. Namensraum ist `YangBounds.Rigid`.

## Die Sätze und ihre Köpfe

### Skalarer Kern, Datei `TorusCoreN.lean` (beliebiger Körper K)

Bezeichnungen wie in der Prosa: A = a + bT, B = d + fT, D = c + eT², E = cf + deT, Δ = ade + bcf. Die Charakteristik steht als Hypothese `h2 : (2 : K) = 0`, wie in `dependent_cubics` aus M. Die Fassung mit `[CharP K 2]` heißt `torus_bound_affine_charP`.

| Baustein | Satz | Inhalt |
|---|---|---|
| N1 | (keine eigenen Lemmata) | Jede Identität in Charakteristik zwei ist ein `linear_combination … + X * h2` mit ausgeschriebenem Koeffizienten X. |
| N2 | `card_le_natDegree_of_injOn` | `P ≠ 0`, g injektiv auf S, alle g i Nullstellen ⇒ `S.card ≤ P.natDegree` |
| N3 | `elimH`, `eval_elimH`, `natDegree_elimH_le`, `elim_identity_six`, `elimH_ne_zero` | H mit den Koeffizienten (5), Grad ≤ 3, Identität (6), `Δ ≠ 0 ⇒ H ≠ 0` |
| N4 | `chart_fiber`, `eval_elimH_eq_zero`, `regular_fiber_unique` | (3) D(t)u = tB(t); H(t) = 0 an jedem Punkt mit t ≠ 0; u ist auf einer Faser mit D(t) ≠ 0 eindeutig |
| N5 | `singular_parameter` | D(t₀) = 0, t₀ ≠ 0 ⇒ c = et₀², d = ft₀ (7) |
| N5, N6 | `elimJ`, `torus_bound_singular` | mit (7): (8), (9), die Quadrik Q (10), H = (T + t₀)²J und J(t₀) = f²A(t₀) (11), Schranke 2 + 1 |
| N7 | `torus_bound_affine`, `torus_bound_affine_charP` | Hauptsatz des Kerns |

```lean
theorem torus_bound_affine (h2 : (2 : K) = 0) {a b c d e f : K}
    (hΔ : a * d * e + b * c * f ≠ 0) {ι : Type v} (S : Finset ι) (u t : ι → K)
    (ht : ∀ i ∈ S, t i ≠ 0)
    (h₁ : ∀ i ∈ S, u i ^ 2 * (a + b * t i) = c * u i + d * t i)
    (h₂ : ∀ i ∈ S, c * u i + d * t i = t i ^ 2 * (e * u i + f))
    (hinj : ∀ i ∈ S, ∀ j ∈ S, u i = u j → t i = t j → i = j) : S.card ≤ 3
```

**Abweichungen vom Vorschlag in §2:**
- Statt `S : Finset (K × K)` nimmt der Kern eine indizierte Familie (u i, t i) mit der Injektivitätsbedingung `hinj`. `Finset (K × K)` ist der Spezialfall ι = K × K mit u = `Prod.fst`, t = `Prod.snd`. Der Adapter braucht dann kein Bild und keinen Rücktransport der Kardinalität.
- Die Nichtnullbedingung u ≠ 0 ist nicht verlangt, nur t ≠ 0. Die Prosa sagt selbst, dass u ≠ 0 die Zahl nur verkleinern kann.
- N1 ist kein eigenes Lemma. `ring` kennt 2 = 0 nicht. Jede Rechnung ist daher eine `linear_combination` mit einem Vielfachen von `h2`. Die Koeffizienten habe ich mit einem kleinen sympy-Skript über ℤ bestimmt (Rest der Kombination, durch zwei geteilt). Lean prüft jede Kombination selbst; das Skript ist keine Quelle des Beweises und liegt nicht im Repo.
- `torus_bound_singular` nimmt (7) als Hypothesen `hc : c = e * t₀ ^ 2`, `hd : d = f * t₀` und setzt sie mit `subst` ein. `H(t) = 0` wird vorher an jedem Punkt aus den unsubstituierten Gleichungen gewonnen.
- Die Faktorisierung (11) steht wie empfohlen nur als skalare Identität `eval (elimH …) x = (x + t₀)² · eval J x`, nicht als Polynomgleichheit.
- Kein `field_simp`, keine Division im Kern.

### Adapter und Anschluss, Datei `TorusBoundN.lean`

Generischer Teil, beliebiger Körper K:

| Satz | Inhalt |
|---|---|
| `det_ne_zero_of_linearIndependent` | `LinearIndependent K Lf → (Matrix.of Lf).det ≠ 0` |
| `delta_ne_zero` | mit `Lf i i = 0`: `Lf 0 1 * Lf 1 2 * Lf 2 0 + Lf 0 2 * Lf 1 0 * Lf 2 1 ≠ 0`, also (1) |
| `chart_equations` | aus x = x₁(u, 1, t) und f₀ + f₁ = 0, f₀ + f₂ = 0 die Gleichungen (2) |
| `chart_eq_smul` | gleiche Kartenkoordinaten ⇒ `x = (x 1 / y 1) • y` |
| `torus_bound_of_coeff` | N8 nur mit `Lf i i = 0` und Unabhängigkeit |
| `torus_bound`, `torus_bound_charP` | N8 an `CubicData` |
| `RootBasis.rootCrd_nonprop` | nichtproportionale Vektoren haben nichtproportionale Koordinaten |
| `CubicData.dfc_card_le_three` | Anschluss: `dfc.card ≤ 3`, sobald die `nrm t` (t ∈ dfc) paarweise nichtproportional sind |
| `CubicData.false_of_independent` | dasselbe gegen `5 ≤ dfc.card` |

```lean
theorem torus_bound (h2 : (2 : K) = 0) {ι : Type v} {m μ Lf : Fin 3 → Fin 3 → K}
    {nrm : ι → Fin 3 → K} {Om exc reg dfc : Finset ι}
    (h : CubicData m μ Lf nrm Om exc reg dfc) (hi : LinearIndependent K Lf) {κ : Type w}
    (S : Finset κ) (p : κ → Fin 3 → K) (htor : ∀ s ∈ S, ∀ i, p s i ≠ 0)
    (h01 : ∀ s ∈ S, fCub Lf 0 (p s) + fCub Lf 1 (p s) = 0)
    (h02 : ∀ s ∈ S, fCub Lf 0 (p s) + fCub Lf 2 (p s) = 0)
    (hnp : ∀ s ∈ S, ∀ s' ∈ S, s ≠ s' → ∀ c : K, p s ≠ c • p s') : S.card ≤ 3
```

Rahmenteil (`[CharP k 2]`, E = `AlgebraicClosure (RatFunc k)`):

```lean
theorem defective_card_le_three (hA : CaseA alg M) (hf : DiagWitness M f)
    {m μ Lf : Fin 3 → Fin 3 → E} {exc reg dfc : Finset (Fin 44)}
    (h : CubicData m μ Lf (fun t => liftV (normal M t)) (Om M) exc reg dfc)
    (hi : LinearIndependent E Lf) : dfc.card ≤ 3

theorem caseA_contradiction (hA : CaseA alg M) (hf : DiagWitness M f) : False
```

**Abweichungen vom Bauplan-Kopf und von N8 in §2:**
- Der Bauplan-Kopf hat `s : Finset ProjPoint` und `CommonTorusZero f p`. Hier sind projektive Punkte Vertreter `p s : Fin 3 → K` einer Familie über einer endlichen Indexmenge, wie in M. „Verschieden“ heißt paarweise nichtproportional (`p s ≠ c • p s'`). Der Torus ist `∀ i, p s i ≠ 0`. Die gemeinsame Nullstelle ist ausgeschrieben: f₀ + f₁ = 0 und f₀ + f₂ = 0 mit `fCub` aus M. Quotiententypen kommen nicht vor.
- Indizes 0, 1, 2 statt 1, 2, 3. Die Karte normiert die mittlere Koordinate (`x 1`), wie die Prosa x₂ = 1. Die Koeffizienten sind a = `Lf 0 1`, b = `Lf 0 2`, c = `Lf 1 0`, d = `Lf 1 2`, e = `Lf 2 0`, f = `Lf 2 1`.
- Benutzt werden nur die Torusbedingungen an `x 1` und `x 2` (Normierung und t ≠ 0). Die Bedingung an `x 0` steht im Kopf, wird aber nicht gebraucht.
- Die Nichtnullbedingung kommt über die Determinante. Der Weg ist `Matrix.linearIndependent_row_iff_isUnit` (in der gepinnten Mathlib der neue Name; `linearIndependent_rows_iff_isUnit` ist dort ein veralteter Alias), dann `Matrix.isUnit_iff_isUnit_det` und `Matrix.det_fin_three`. Der Rückfallweg aus §2 war nicht nötig.
- Charakteristik: Kopf mit `h2 : (2 : K) = 0`, dazu `torus_bound_charP` mit `[CharP K 2]`. Im Rahmen genügt `two_eq_zero_closure` aus M; eine Instanz `CharP E 2` braucht N nicht.

### Anschluss und Endpunkt

Weg zu `caseA_contradiction`:
1. `outer_cubics_independent_exists hA hf` (M) gibt m, μ, Lf mit `CubicData … (Om M) (excSet hA hf) (regSet hA hf) (defSet hA hf)` und `LinearIndependent E Lf`.
2. `defective_card_le_three` wendet `torus_bound` auf S = dfc und x_t = `rootCrd μ (liftV (normal M t))` an:
   - Torus: `CubicData.crd_ne_zero`;
   - Gleichungen: `def_val` gibt fᵢ(x_t) = c für alle i, also f₀ + f₁ = f₀ + f₂ = 2c = 0;
   - Verschiedenheit: `liftV_normal_nonprop` (M) für t ≠ t' in Ω (über `dfc_sub`), übertragen auf die Koordinaten mit `RootBasis.rootCrd_nonprop`.
3. `card_dfc` gibt 5 ≤ |dfc|, zusammen mit |dfc| ≤ 3 ein Widerspruch (`omega`).

**Abweichung:** Der Auftrag nennt `rootCrd_normal_nonprop`. Dieser Satz aus M gilt nur für das konkrete `rootMu hA hf E₁ E₂ k₀`. `outer_cubics_independent_exists` liefert μ dagegen existenziell. Deshalb habe ich die Übertragung allgemein bewiesen (`RootBasis.rootCrd_nonprop`, aus `RootBasis.eq_zero_of_rootCrd`, derselbe Schluss wie in M) und stütze mich auf `liftV_normal_nonprop`. Damit braucht der Endpunkt keine Wahl von E₁, E₂, k₀.

Eingänge aus A bis M: `outer_cubics_independent_exists`, `two_eq_zero_closure`, `liftV_normal_nonprop`, die Struktur `CubicData` mit `coeff_self`, `def_val`, `dfc_sub`, `card_dfc`, `basis`, dazu `CubicData.crd_ne_zero`, `RootBasis.eq_zero_of_rootCrd`, `fCub`, `rootCrd`, `liftV`. Ein Eingang von außerhalb fehlt nicht.

Für Paket O: `caseA_contradiction` hat die impliziten Argumente `{k : Type u} [Field k] {alg} {M} {f}` und die Instanz `[CharP k 2]`. Zu setzen bleiben nur die Quantoren und die Charakteristik-Instanz.

## Prosa und Lean

Lean ist hier die erste unabhängige Kontrolle der Fallunterscheidung und der Zählung in §1.3 und §1.4. Eine Lücke habe ich nicht gefunden. Folgende Schritte stehen in der Prosa nur knapp und sind hier eigene Sätze oder ausdrückliche Schritte:

- „Ein nichtnulliges Polynom vom Grad n hat höchstens n Wurzeln“ zusammen mit der Injektivität: `card_le_natDegree_of_injOn` (N2), dreimal benutzt (H, Q, J).
- Der Fall D(t) = 0, B(t) ≠ 0 (§1.3, „liefert überhaupt keinen Toruspunkt“) ist kein eigener Fall. `singular_parameter` zeigt direkt, dass ein Punkt mit D(t₀) = 0 und t₀ ≠ 0 schon B(t₀) = 0 erzwingt.
- „D(t) = 0 ist äquivalent zu t = t₀“: Lean braucht nur die Richtung D(t) = 0 ⇒ t = t₀, über (9), e ≠ 0 und `pow_eq_zero_iff`.
- „Für jeden regulären Punkt ist t + t₀ ≠ 0“: aus D(t) = e(t + t₀)² ≠ 0.
- Die Zerlegung S = Ssing ∪ Sreg: `Finset.card_filter_add_card_filter_not`.
- In (11) wird H(t) = 0 vor dem Einsetzen von (7) gewonnen. Danach gilt die Faktorisierung als skalare Identität.

Unverändert aus der Prosa übernommen und in Lean nachgerechnet sind (3), (4) über t²H(t) = 0 mit anschließendem Kürzen, die Koeffizienten (5), die Identität (6), (7), (8), (9), (10), (11) und J(t₀) = f²A(t₀). Die Lesenotiz hatte (3) bis (6), (8) und (11) schon mit sympy bestätigt; die Fallunterscheidung und die Zählung waren dort offen.

Bibliotheksnamen aus §2.1, gegen die gepinnte Mathlib geprüft und benutzt: `Polynomial.mem_roots`, `Polynomial.card_roots'`, `Multiset.toFinset_card_le`, `Finset.card_le_card_of_injOn`, `Finset.card_filter_add_card_filter_not`, `Matrix.det_fin_three`. Dazu: `Polynomial.natDegree_cubic_le`, `Polynomial.natDegree_quadratic`, `Polynomial.natDegree_linear_le`, `Matrix.linearIndependent_row_iff_isUnit`, `Matrix.isUnit_iff_isUnit_det`. Nicht gebraucht habe ich `Polynomial.natDegree_le_iff_coeff_eq_zero` und `Polynomial.card_le_degree_of_subset_roots`.

## Bau

Die Umgebung ist dieselbe wie in Bericht M:
- `elan` über `elan-init.sh`;
- `lean-4.36.0-linux.tar.zst` von GitHub, mit Python-`zstandard` entpackt, mit `elan toolchain link` verknüpft;
- `elan override set` auf `lean/`, nach den Läufen mit `elan override unset` wieder entfernt;
- `lake exe cache get`.

Für die Läufe habe ich die Dateien der Modulliste bis einschließlich Paket M nach `lean/YangBounds/` kopiert, ohne die Pappus-Blöcke (36 Dateien), dazu die beiden neuen Dateien. Die beiden neuen Kopien habe ich mit `cmp` gegen die Quellen geprüft, ohne Abweichung.

**Lauf 1.** `lake build YangBounds.RigidQuadricM` baute die Abhängigkeitskette frisch: Exit 0, `Build completed successfully (18449 jobs)`, Wandzeit 9 min 12 s.

**Lauf 2.** Vorher habe ich die Bauprodukte von `TorusCoreN` und `TorusBoundN` gelöscht. Dann `lake build YangBounds.TorusCoreN` und danach `lake build YangBounds.TorusBoundN`. Die Abhängigkeiten wurden aus Lauf 1 abgespielt.

| Modul | Wandzeit des Aufrufs (Modulzeit laut lake) | Ergebnis |
|---|---|---|
| `TorusCoreN` | 4 s (2,5 s) | Exit 0, `Build completed successfully (3007 jobs)` |
| `TorusBoundN` | 11 s (3,9 s) | Exit 0, `Build completed successfully (18453 jobs)` |

In beiden N-Modulen gab es keine Warnung und keinen Fehler. Vor dem Commit habe ich nach `sorry`, `admit`, `native_decide`, `axiom` (außer `#print axioms`) und `maxHeartbeats` gesucht, in beiden Dateien ohne Treffer.

Danach habe ich alle Kopien und ihre Bauprodukte unter `lean/.lake/build` entfernt. `git status` zeigt unter `lean/` nichts. `git diff --exit-code lean/` ist leer. Die Bauläufe liefen lokal, nicht in Actions.

## Axiomausgabe

Jeder neue Satz hat am Dateiende eine Zeile `#print axioms`, zusammen 24 Zeilen (12 je Datei). Alle 24 Ausgaben stützen sich höchstens auf `propext`, `Classical.choice` und `Quot.sound`. Die Sätze `elim_identity_six`, `chart_fiber` und `regular_fiber_unique` kommen ohne `Classical.choice` aus. Darunter sind:

```
'YangBounds.Rigid.torus_bound_affine' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.torus_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.defective_card_le_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.caseA_contradiction' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Grenzen

- Alles hier ist ungeprüft und hat keinen Status. Ein erfolgreicher Bau sagt nichts darüber, ob die Lean-Aussagen die Prosa und die Wegdatei treu wiedergeben. Insbesondere hängt die Bedeutung von `caseA_contradiction` an den Definitionen `CaseA`, `DiagWitness` und `CubicData` aus A bis M, die ich nicht nachgeprüft habe.
- Die Bauläufe liefen lokal, nicht in Actions. Actions habe ich nicht beobachtet.
- Der Auftragstext war abgeschnitten (siehe oben). Falls die Abgabe anders vorgesehen war, sind Commit und Zweig entsprechend anzupassen.
- An Paket O habe ich nicht gearbeitet.
