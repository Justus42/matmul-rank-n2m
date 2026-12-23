Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-dot-schluss: E₁₁ in Lean, der Fall u = 1 und der Satz 55

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-dot-schluss`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-dot-schluss.md`.
- **Lesestand:** `02379ef` (02379efdd83d181b22631bf39f13b5c9bc75fd18). Das ist der erste Commit auf `main`, der den Auftrag enthält. Beim Beginn stand `main` auf `d5351f2` (Merge von Pull Request #2019). Mein Zweig setzt dort auf. Beim Abschluss stand `main` auf `b4c7935`. Die Commits dazwischen berühren keine Datei dieses Auftrags.
- **Verbrauch:** fünf von zwölf Rechenblöcken, jeder unter dreißig Minuten.
  1. Werkzeugkette (Lean 4.36.0), Mathlib-Cache, Bau der Bauliste mit 51 Modulen. Gelesen: Auftrag, Vorbericht `opus-lean-e11-u-eins.md`, Dot `erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md` §§3–5 und die benutzten Module. Wegwahl.
  2. Datenlemma `syz_data`, Tabelle `wtab`, Zerlegung der Relation (`split_rel`, `split_H`), ebene Lemmata (`par_of_quad`).
  3. Rahmenlemmata, kubische Hebung (`cubic_zero`), Werte der ersten Tripel auf Y (`T_on_Y`, `pi_comb`, `pi_par`, `pi_perp`), binäres Funktional (`bin_functional`).
  4. Hauptsatz `u_one_false`, `noE11U1`, `eleven_rank`.
  5. Paketlauf wie in Actions, Achsenliste, Bericht, Versuchsdatei.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:**
  - *hergeleitet*: von mir, in Lean;
  - *nachgerechnet*: endliche Prüfungen mit `decide`, Arithmetik mit `ring`, `field_simp`, `linear_combination`; die Tabelle `wtab` habe ich vorher mit einem kurzen Python-Skript erzeugt, Lean prüft sie mit `decide`;
  - *übernommen*: aus einem vorhandenen Modul des Pakets oder aus Dots Prosa, nicht neu hergeleitet.

  Alle Lean-Sätze unten bauen ohne `sorry` und ohne `native_decide`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

# Teil 1

## Ergebnis

**Der Endsatz steht in Lean, ohne `sorry`.** Behauptet, ungeprüft:

```lean
theorem YangBounds.E11DotSchluss.eleven_rank : 55 ≤ tensorRank (ZMod 2) 3 2 11
```

Er entsteht als `E11UEins.eleven_rank_of_noU1 noE11U1`. Dabei ist

```lean
theorem YangBounds.E11DotSchluss.noE11U1 : E11UEins.NoE11U1
```

der Ausschluss des Restfalls (k_H, L, u) = (11, 21, 1) aus dem Vorbericht.

Eine Lücke in Dots Prosa habe ich nicht gefunden. Mein Weg weicht aber an zwei Stellen von Dots Weg ab, siehe „Wegwahl“. An beiden Stellen braucht er weniger, als Dot herleitet.

## Annahmen, die der Endsatz noch trägt

Die Lean-Aussage hat keine Hypothesen. Sie trägt:

1. die Definitionen `YangBounds.BilinearAlgorithm` und `YangBounds.tensorRank` aus `lean/YangBounds/Basic.lean` auf `main`, unverändert;
2. die 52 Module der Bauliste `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt` und alles, was sie aus `lean/` importieren. Die Module unter `erkundung/` sind ungeprüft. Der Endsatz ist nur so gut wie die Aussagen, die er von dort übernimmt, insbesondere:
   - `A10.eleven_rank_of_noE11AB` (Rückführung auf das Profil E₁₁ mit binären Faktoren),
   - `E11UEins.eleven_rank_of_noU1` (Rückführung auf u = 1),
   - `E11Schluss.dot_targets` und `E11EndtestZwei.sec2_core` (die ⟨2,2,3⟩-Projektion mit endlicher Prüfung);
3. die Achsen `propext`, `Classical.choice` und `Quot.sound`, sonst keine.

## Wegwahl

Dots §§3–5 und mein Lean-Weg stimmen in den Objekten überein: dieselbe binäre Gerade X durch den Kernpunkt, dieselbe zweite Form Y, dieselben drei rechten Datenformen j = (X+Y)T₁, k = (X+Y)T₂, i = XT₁ = YT₂ und dieselbe Projektion auf ⟨2,2,3⟩. Abweichungen:

- **Keine Lokalisierung an einem einzigen P₀.** Dot braucht P₀, um die Eindeutigkeit der ersten Fehlersyzygie auf Y auszuwerten. Ich werte klassenweise aus. Auf jeder Y-Klasse mit X(P) = 1 folgt f = 0 direkt aus der ersten Syzygie, weil U₀ auf Y verschwindet (`hfA`). Auf jeder Klasse mit X(P) = 0 gilt X(p(h)) = 0 (`pi_perp`). Das umfasst Dots Aussagen für P₀ und für die Punkte außerhalb von P₀. Die Dimensionsrechnung dim ℒ = 2 und die a-Invarianz von ℒ_Y entfallen.
- **Normalform ohne die formale Gleichung 𝒬 = YR + X(X+Y)e₁.** Ich zerlege die Relation selbst: Mit einer Tabelle (`wtab`) über die 7 · 7 Punktpaare schreibt sich ρy = X(y)·ρw₁ + Y(y)·ρw₂ für einen binären Punkt Y außerhalb von X. Ausgewertet auf H gibt das X(ã)H₁ + Y(ã)H₂ = 0 mit H₁, H₂ ∈ H, beide ungleich null (`split_H`). Daraus folgen U' = X(ã)(X+Y)(ã)H₁ ∈ U, U₀ = l·U' und f = D(ã)(X+Y)(ã)H₁ mit D ∦ X. Das ist genau Dots Normalform.
- **Schritt 4 mit dem vorhandenen Endtest.** Die ⟨2,2,3⟩-Projektion samt endlicher Prüfung steht schon im Paket: `E11Schluss.dot_targets` und `E11EndtestZwei.sec2_core` (beide mit `decide`, aus dem Fall u = 2, #2012). Sie verlangen zwei binäre äußere Formen n₁, n₂ mit n₁ + n₂ ≠ 0, drei unabhängige binäre Rechtsformen und zwei stellenweise Gleichungen mit Skalaren f, g ≠ 0. Hier sind f = κ_J/κ_B und g = κ_J/κ_C, die Quotienten der drei Rechtsformskalare. Die drei Skalare müssen dabei nicht übereinstimmen, wie Dot betont. Eine neue Prüfung der 216 Tripel war nicht nötig. Sie steckt in `sec2_core` in anderer Form: Zeilen mit Etiketten statt Tripel splitbarer Quadriken.

## Ergebnis je Schritt

Bezeichnungen wie in den Vorberichten: F = RatFunc k, ã = `E11Rahmen.aT c S T`, H = Hᴱ, U = `R328.Usp M`, pt q = `E11Quadrik.bpt F q`, Y_p = `E11Festigkeit.Ys M S p`, X = pt q′ (Kerngerade aus `first_syzygy_line`), Y = pt (wtab q q′).1.

| Schritt | Ergebnis | Lean | Beleg |
|---|---|---|---|
| 0. Daten aus `first_syzygy_line`, zusätzlich die Spannaussage: jedes g ∈ K′ mit Y-Teil in M_Y ist d₁U₀ + e₁f | **steht** | `syz_data` | hergeleitet; Beweis von `E11UEins.first_syzygy_line` übernommen und um die Spannaussage erweitert. `E11UEins` selbst ist unverändert. |
| 1. Lokalisierung an P₀ (Dot §3 Abs. 1, Sätze 2–3) | **nicht nötig**, ersetzt durch klassenweise Auswertung | `hfA`, `pi_par`, `pi_perp`, `cls` | hergeleitet |
| 2a. Zerlegung der Relation, zweite binäre Form Y | **steht** | `wtab`, `wtab_spec`, `split_rel`, `split_H`, `lf_ann` | Tabelle nachgerechnet (`decide`), Rest hergeleitet |
| 2b. Normalform U₀ = l·X(ã)(X+Y)(ã)H₁, f = D(ã)(X+Y)(ã)H₁, D ∦ X, ε = e₀X (Dot §3 Abs. 2) | **steht** | in `u_one_false`; `cases4`, `no_lf_ann`, `frame_mul_mem`, `pt_add_ne` | hergeleitet; `pt_add_ne` nachgerechnet (`decide`) |
| 2c. Eindeutigkeit: jedes erste Tripel ist d·U₀ + e′·f mit e′ ∥ X (Dot §3 Abs. 2) | **steht** | `huniq` in `u_one_false`; `cubic_zero`, `par_of_quad`, `dot_a`, `dot_aT` | hergeleitet; Rel₃ = P₂R aus `E11Elf.e11_rel` übernommen |
| 2d. Folgen auf Y: p(h) ∥ a, wo f = U₀ = 0; X(p(h)) = 0 auf Klassen mit X(P) = 0 | **steht** | `T_on_Y`, `pi_comb`, `pi_par`, `pi_perp`, `hrep` | hergeleitet |
| 3. Drei Rechtsformen j, k, i, jede ein Skalar mal eine binäre Form, linear unabhängig (Dot §4) | **steht** | `bin_functional`, drei Anwendungen in `u_one_false`, Unabhängigkeit dort | hergeleitet; Muster aus `E11Schluss.u_two_false`, `E11Schluss.split_three`, `E11Elf.eq_zero_of_onY` übernommen |
| 4. ⟨2,2,3⟩-Projektion, endliche Prüfung (Dot §5) | **steht** | Schluss von `u_one_false` | übernommen: `E11Schluss.dot_targets`, `E11EndtestZwei.sec2_core` (darin `check_ok`, `dot_table_ok`, `decide`) |
| 5. `NoE11U1` und Endsatz | **steht** | `u_ne_one_AB`, `noE11U1`, `eleven_rank` | hergeleitet; `E11UEins.eleven_rank_of_noU1` übernommen |

## Der Gang

1. **Zerlegung (`split_H`).** Aus `first_syzygy_line`: Die Relation ρ hat Rang zwei und den Kern pt q. Die Linearform ε der ersten Syzygie ist parallel zu X = pt q′ mit X·pt q = 0. Für jedes solche Paar liefert die Tabelle `wtab` einen binären Punkt Y ≠ X und Punkte w₁, w₂ mit ρy = X(y)ρw₁ + Y(y)ρw₂ für alle y (`split_rel`; die Identität der Elementarmatrizen prüft `wtab_spec` mit `decide`). Auf H ausgewertet: X(ã)H₁ + Y(ã)H₂ = 0, wobei H₁ = Σ wⱼhⱼ und H₂ in H liegen. Beide sind ungleich null, sonst stürbe H unter einer Linearform (`lf_ann`).
2. **Werte auf Y (`cases4`).** Auf Y_p ist ã(t) = μ·pt p mit μ ≠ 0. Die Werte X(pt p), Y(pt p) liegen in {0, 1} (`bin01`). In allen vier Fällen gilt stellenweise X(X+Y)H₁ = 0 und die drei paarweisen Produkte von XH₁, (X+Y)H₁, (X+Y)H₂ verschwinden.
3. **Normalform.** U′ = X(ã)(X+Y)(ã)H₁ liegt in S und verschwindet auf Y, also in U. Es ist ungleich null (`no_lf_ann`). Wegen u = 1 ist U₀ = l·U′. Aus ε ∥ X folgt ε = e₀X. Die erste Syzygie δ(ã)U₀ + e₀X(ã)f = 0 gibt nach Kürzen von X(ã) (`no_lf_ann`): f = D(ã)(X+Y)(ã)H₁ mit D = −(l/e₀)δ. D ∦ X folgt aus δ ∦ ε.
4. **Eindeutigkeit (`huniq`).** Für g ∈ H ist jede Komponente des ersten Tripels d_i U₀ + e′_i f (Spannaussage aus `syz_data`). Die Summenidentität Σ aᵢ · Tripelᵢ = 0 wird zu (l·d′(ã)X(ã) + e″(ã)D(ã))·(X+Y)(ã)·H₁ = 0. `cubic_zero` hebt das zu einer Identität von Polynomen (Rel₃ = P₂R, Rang zwei der Relation, w ≠ 0). `par_of_quad` (X ≠ 0, D ∦ X, unendlicher Körper) gibt e″ ∥ X, also e′ = λ·x mit x = X·Pᴿ⁻¹.
5. **Folgen auf Y (`hrep`).** Auf Klassen mit X(P) = 1 ist f = 0 (`hfA`), und mit U₀ = 0 ist p(h) ∥ a (`pi_par`). Auf Klassen mit X(P) = 0 ist X(p(h)) = 0 (`pi_perp`). Hat eine Datenform die Gestalt z = L(ã)g mit g ∈ H, und gilt auf der Klasse L(P) = 0 bei X(P) = 1, oder L = X bei X(P) = 0, so verschwinden z und πz dort.
6. **Drei Rechtsformen (`bin_functional`).** z_J = XH₁ = YH₂, z_B = (X+Y)H₁ = Y(H₁+H₂), z_C = (X+Y)H₂ = X(H₁+H₂). Für jede wähle ich die Klassenmenge, auf der sie verschwinden muss, und eine passende Darstellung aus Schritt 5:

   | Form | verschwindet auf | Darstellung je Klasse |
   |---|---|---|
   | z_J (Dots i) | X(P) ≠ Y(P) | (X, H₁) bei X(P) = 0; (Y, H₂) bei Y(P) = 0 |
   | z_B (Dots j) | X(P) = 1 | (Y, H₁+H₂) bei Y(P) = 0; (X+Y, H₁) bei Y(P) = 1 |
   | z_C (Dots k) | Y(P) = 1 | (X, H₁+H₂) bei X(P) = 0; (X+Y, H₂) bei X(P) = 1 |

   `bin_functional` gibt je eine binäre Rechtsform l und κ ≠ 0 mit Σ lⱼqⱼ = κz. Das ist Dots K35a-Schluss. Die binären rechten Zeilen (`he`, `hβ` aus `BinaryFrameAB`) gehen hier ein. Unabhängigkeit: Aus Σ g_s l_s = 0 folgt Σ g_s κ_s z_s = 0. Mit den Produkten aus Schritt 2 zerfällt das auf Y in drei Gleichungen (`E11Schluss.split_three`). Dann gibt `E11Elf.eq_zero_of_onY` g = 0.
7. **Schluss.** n₁, n₂ sind die binären Vektoren von X und Y über k. `E11Schluss.lab_form` übersetzt X(ã), Y(ã) in Etiketten der linken Zeilen, `E11Anschluss.carrier_label` die Rechtsformen in Etiketten der rechten Zeilen. Die stellenweisen Gleichungen X·(κ_J/κ_B)·z_B = (X+Y)·z_J und Y·(κ_J/κ_C)·z_C = (X+Y)·z_J sind die Hypothesen h1, h2 von `sec2_core`. `dot_targets` liefert die drei Zielrichtungen im Spann, `sec2_core` den Widerspruch.

## Sätze im Wortlaut

Abkürzungen: `F = RatFunc k`, `Hᴱ = Hsp (aVec M) (Jspace M)`, `HP₁ᴱ = mulP1 (aVec M) Hᴱ`.

```lean
theorem u_one_false (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hβ : ∀ (t : Fin 54) (Y : Matrix (Fin 2) (Fin 11) k),
      alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
    (he : ∀ t b j, e t b j * e t b j = e t b j)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 1) :
    False

theorem u_ne_one_AB {k : Type u} [Field k] (h2 : (2 : k) = 0)
    {alg : BilinearAlgorithm k 3 2 11 54} {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
    (hb : Slope.Binary.BinaryFrameAB alg) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank (RatFunc k)
      (MovingFrame.mulP1 (aVec M) (MovingFrame.Hsp (aVec M) (Jspace M))) = 11) :
    Slope.Brent.uDim M ≠ 1

theorem noE11U1 : E11UEins.NoE11U1

theorem eleven_rank : 55 ≤ tensorRank (ZMod 2) 3 2 11
```

Hilfssätze, die für sich stehen:

```lean
theorem par_of_quad [Infinite K] {X D γ α : Fin 3 → K} (hX : X ≠ 0)
    (hD : ∀ c : K, D ≠ c • X)
    (h : ∀ y, (α ⬝ᵥ y) * (X ⬝ᵥ y) + (γ ⬝ᵥ y) * (D ⬝ᵥ y) = 0) : ∃ c : K, γ = c • X

theorem wtab_spec : ∀ q q' : Fin 7, b₂ q' ⬝ᵥ b₂ q = 0 →
    (wtab q q').1 ≠ q' ∧ ∀ l m : Fin 3, (if l = m then 1 else 0) =
      b₂ (wtab q q').2.1 l * b₂ q' m + b₂ (wtab q q').2.2.1 l * b₂ (wtab q q').1 m +
        b₂ q l * b₂ (wtab q q').2.2.2 m

theorem bin_functional ... (Pc : Fin 7 → Prop) (hL : L ≠ 0)
    (hLc : ∀ p, ¬ Pc p → L ⬝ᵥ pt p = 0) (hz : ∑ j, ψ j • qVec M j = z) (hz0 : z ≠ 0)
    (hvan : ∀ p, Pc p → ∀ t ∈ E11Festigkeit.Ys M S p, z t = 0 ∧ ∑ j, ψ j * pVec M j t = 0) :
    ∃ (l : Fin 11 → k) (κ : F), (∀ j, l j * l j = l j) ∧ κ ≠ 0 ∧
      ∀ t, ∑ j, ι (l j) * qVec M j t = κ * z t
```

(`b₂ = E11Quadrik.bpt (ZMod 2)`. Der volle Kopf von `bin_functional` mit allen Rahmenannahmen steht in der Datei.)

## Dateien

- Neues Modul `erkundung/char2-allgemein/lean/paket-e11-rang-drei/E11DotSchluss.lean` (`YangBounds.E11DotSchluss`, importiert `YangBounds.E11UEins`, 1336 Zeilen).
- Bauliste `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt`: eine Zeile `char2-allgemein/lean/paket-e11-rang-drei/E11DotSchluss.lean` am Ende. Sonst unverändert.
- Nicht geändert: der Workflow, `lean/` auf `main`, `paket-lemma-f`, `E11UEins.lean` und alle anderen Module der Bauliste.

## Lokaler Paketlauf

Wie im Workflow, mit `.github/scripts/erkundung_pakete.py`:

- `stage`: 52 Module kopiert, keine Abweichung.
- `lake build` der 52 Module: erfolgreich. `YangBounds.E11DotSchluss` baut in 25 s, ohne Warnung.
- `sorry-check`: `SORRY-COUNT|0`.
- `gen-axioms` und `axiom-report`: Exit 0, `AXIOM-SUMMARY|theorems=2953|nonstandard=0`.
- `native_decide` kommt im neuen Modul nicht vor (geprüft mit `grep`).

Die Kopien unter `lean/YangBounds/` habe ich danach gelöscht. Den Lauf in Actions habe ich nicht abgewartet.

## Achsenliste

Der Achsen-Scan erfasst 44 Einträge des Moduls `YangBounds.E11DotSchluss`, Hilfssätze und erzeugte Gleichungen eingeschlossen. Alle sind `STANDARD`: 35 benutzen `propext`, `Classical.choice` und `Quot.sound`, sieben nur `propext`, einer `propext` und `Quot.sound`, einer keine Achse. Insbesondere:

| Satz | Achsen |
|---|---|
| `YangBounds.E11DotSchluss.eleven_rank` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11DotSchluss.noE11U1` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11DotSchluss.u_ne_one_AB` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11DotSchluss.u_one_false` | propext, Classical.choice, Quot.sound |

Im ganzen Paket (2953 Sätze) benutzt kein Satz eine andere Achse.

# Teil 2: Was sich ergibt

1. *Vermutet:* Für eine Portierung in den Hauptbaum `lean/` genügt es, die 52 Module der Bauliste zeichengleich nach `lean/YangBounds/` zu kopieren und `eleven_rank` in eine Aussagen-Datei zu stellen. Kein Modul kollidiert beim Staging mit einer Datei unter `lean/` (`stage` meldet nur `COPIED`). Davor wäre zu klären, ob dieselbe Lean- und Mathlib-Fassung gilt. Der Bau dauert lokal unter einer Minute, wenn die Hauptbaum-Module schon gebaut sind. Eine Prüfung nach 5.1 müsste dann vor allem die übernommenen Sätze der Kette tragen: `A10.eleven_rank_of_noE11AB`, `E11UEins.eleven_rank_of_noU1`, `sec2_core`.
2. *Vermutet:* Dots Lokalisierung an P₀ und die formale Normalform von 𝒬 sind für den Ausschluss nicht nötig. Die klassenweise Auswertung über die sieben binären Punkte reicht, und mit ihr wird der Schluss für u = 1 strukturgleich mit dem Fall u = 2 (`E11Schluss.u_two_false`). Beide Fälle münden in denselben Endtest `sec2_core`.
3. *Vermutet:* `bin_functional` und `par_of_quad` sind von E₁₁ kaum abhängig. Für andere Profile mit binärem Rahmen und eindimensionalem U könnten sie den K35a-Schluss und die Eindeutigkeit der ersten Fehlersyzygie unverändert tragen.
