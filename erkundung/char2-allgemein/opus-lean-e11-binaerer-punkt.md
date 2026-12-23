Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-binaerer-punkt: E₁₁ im Fall (11, 21), Rang drei mit binärem Nullpunkt in Lean

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-binaerer-punkt`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-binaerer-punkt.md`.
- **Lesestand:** `0018700` („Ablage zu straffen Typen, Lean-Rangfall und Frobenius im Rahmen“). Das ist der erste Commit auf `main`, der den Auftrag enthält. Beim Start stand `main` auf `cc7f29f` (Merge von Pull Request #1969).
- **Verbrauch:** drei von zwölf Rechenblöcken, jeder unter dreißig Minuten.
  1. Werkzeugkette (Lean 4.36.0 aus den GitHub-Releases, `elan toolchain link`), Mathlib-Cache, Bau der neunzehn Module der vorhandenen Bauliste, Lesen von Astra §§2–4, des Vorberichts und der Rahmenpakete.
  2. Analyse des binären Falls, dann die Algebra: Teilerschluss in k[z] (`cubic_coeffs`, `lin_sq_zero`, `deg_neg_one`), Vektoren senkrecht zu P (`perp_basis`, `mem_span_of_perp`), lokales Modell (`aT_raw`, `cross_raw`, `Lf_aT`).
  3. Hauptsatz (`rank_three_binary_false_of_const`, `rank_three_false_of_const`), Paketlauf wie in Actions, Bericht und Versuchsdatei.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:**
  - *hergeleitet*: von mir, in Lean oder von Hand;
  - *nachgerechnet*: Arithmetik in Lean mit `ring`, `linear_combination`, `fin_cases`/`simp`;
  - *übernommen*: aus der genannten Quelle, nicht neu hergeleitet.

  Alle Lean-Sätze unten bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis in Kürze

Die Lean-Sätze stehen im Rahmen der vorhandenen Pakete, also mit `E11Rahmen.IsFrame alg c S T ν`, `Slope.Moves alg M`, `Scaled M` und dem Profil `profileE11`, bei `dim HP₁ = 11` und `u = 2`. Sie gelten für jeden Grundkörper `k` mit `(2 : k) = 0` und F = `RatFunc k`. Alles ist hergeleitet und ungeprüft.

1. **Lokales Modell an jeder Stelle (hergeleitet).** Für jede Stelle t, nicht nur an Ω, gilt
   ã × b̃ = det T · ℓ(t)⁻² · (p′ × q′),
   wobei p′, q′ die beiden Spalten der binären Koeffizientenmatrix c_t sind, also die Rohgerade an t (`cross_raw`). Dazu ã(t) = (g₀ p′ + g₁ q′)/ℓ mit g_b = T₀b + z T₁b (`aT_raw`). Eine konstante Linearform u ∈ k³ gibt u · ã(t) = (α₀ + z α₁)/ℓ mit (α₀, α₁) = T · (u·p′, u·q′) (`Lf_aT`).
2. **Teilerschluss (hergeleitet, Arithmetik nachgerechnet).** Sind A = a₀ + z a₁ und B = b₀ + z b₁ unabhängige lineare Polynome über k und gelten A h = ℓ μ L₁, B h′ = ℓ μ L₃ mit linearen L₁, L₃ sowie B h = A h′, dann ist h = 0 (`deg_neg_one`). Das ist der Schritt „Faktor vom Grad −1 null“: Aus L₁ B² = L₃ A² folgt L₁ = 0 (`lin_sq_zero`), über den Koeffizientenvergleich eines kubischen Polynoms (`cubic_coeffs`).
3. **Binärer Nullpunkt, bedingt (hergeleitet).** Ist N symmetrisch, hat x ↦ N x Rang drei, ist N eine **feste** Matrix im Sinn von `IsConstMat` und gibt es x, y unabhängig mit N x, N y ∈ a·H, dann folgt ein Widerspruch (`rank_three_binary_false_of_const`). Zusammen mit dem nichtbinären Fall aus `paket-e11-rang-drei` folgt: Ein festes symmetrisches N mit Spalten in D hat nicht Rang drei (`rank_three_false_of_const`).
4. **Was fehlt.** Die Annahme `IsConstMat` ist Astras Schritt 2(b) („feste rechte Räume W_P“) und daraus §4 Abs. 3 („feste symmetrische Matrix M von linearen Formen auf W“). Sie ist nicht hergeleitet. Ein Ersatz, der ohne sie auskommt, ist mir nicht gelungen (siehe „Abweichungen“). Damit steht Rang drei **nicht** ganz, und ich habe Astra §5 (Rang eins) nach der Vorgabe des Auftrags nicht begonnen.

## Paket und Bau

- **Modul.** `erkundung/char2-allgemein/lean/paket-e11-rang-drei/E11BinaerPunkt.lean` (neu, 464 Zeilen, Modul `YangBounds.E11BinaerPunkt`, importiert `YangBounds.E11RangDrei`, englische Kommentare, Kopfzeile „Außerhalb der Stufen, ungeprüft, kein Status.“).
- **Bauliste.** `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt`: eine neue letzte Zeile mit dem Pfad des Moduls, dazu ein angepasster Kommentarkopf (er nennt jetzt je Modul des Pakets Auftrag und Bericht).
- **Workflow.** Unverändert. Der vorhandene Matrixeintrag `paket-e11-rang-drei` erfasst den Paketordner und die Bauliste schon über seine Pfadfilter.
- Sonst ist nichts unter `lean/`, nichts an Workflows und nichts an vorhandenen Modulen geändert. `E11RangDrei.lean` ist unverändert; kein vorhandener Satz ist abgeschwächt.

**Lokaler Lauf wie in Actions** (Lean 4.36.0, Mathlib-Cache aus `lake exe cache get`, Arbeitsverzeichnis `lean/`):

1. `python3 ../.github/scripts/erkundung_pakete.py stage …/paket-e11-rang-drei-module.txt .. modules.txt`: zwanzig Dateien, alle `IDENTICAL, kept` oder `COPIED`.
2. `lake build $(cat modules.txt)`: Rückgabe 0, „Build completed successfully (18441 jobs).“ Das neue Modul baut ohne Warnung.
3. `sorry-check`: `SORRY-COUNT|0`, „no warning in the listed modules“.
4. `gen-axioms`, `lake env lean PaketAxioms.lean`: Rückgabe 0.
5. `axiom-report`: `AXIOM-SUMMARY|theorems=1076|nonstandard=0`.

Die kopierten Dateien unter `lean/YangBounds/` und `PaketAxioms.lean` habe ich nach dem Lauf gelöscht. Sie sind nicht im Commit.

## Achsenliste

Der Achsen-Scan erfasst 24 Sätze des Moduls `YangBounds.E11BinaerPunkt`, Hilfssätze eingeschlossen. Alle sind `STANDARD`: Sie benutzen nur `propext`, `Classical.choice` und `Quot.sound` oder eine Teilmenge davon. Insgesamt hat die Bauliste 1076 Sätze und 0 nichtstandardmäßige. Es gibt kein `sorryAx` und keine eigenen Axiome.

Benannte Sätze und Definitionen des Moduls:

`IsConstMat LinZ Lf_aT Lf_comm Lf_crs3_self SF_mulVec_map aT_raw binet bpt_map cross_raw crs3_crs3 crs3_map cubic_coeffs deg_neg_one entry_LinZ lin_sq_zero mem_LinZ mem_span_of_perp nRaw perp_basis rank_three_binary_false_of_const rank_three_false_of_const sum_Dker`

## Sätze im Wortlaut

Notation im Modul: `F` = `RatFunc k`, `V` = `Fin 54 → RatFunc k`, `ι` = `algebraMap k (RatFunc k)`, `ã` = `E11Rahmen.aT c S T`, `HP₁ᴱ` = `mulP1 (aVec M) (Hsp (aVec M) (Jspace M))`.

### Teilerschluss in k[z]

```lean
theorem cubic_coeffs {c₀ c₁ c₂ c₃ : k}
    (h : ι c₀ + Slope.z k * ι c₁ + Slope.z k ^ 2 * ι c₂ + Slope.z k ^ 3 * ι c₃ = 0) :
    c₀ = 0 ∧ c₁ = 0 ∧ c₂ = 0 ∧ c₃ = 0

theorem lin_sq_zero (h2 : (2 : k) = 0) {a₀ a₁ b₀ b₁ l₀ l₁ m₀ m₁ : k}
    (hD : a₀ * b₁ - a₁ * b₀ ≠ 0)
    (h : (ι l₀ + Slope.z k * ι l₁) * (ι b₀ + Slope.z k * ι b₁) ^ 2 =
      (ι m₀ + Slope.z k * ι m₁) * (ι a₀ + Slope.z k * ι a₁) ^ 2) :
    l₀ = 0 ∧ l₁ = 0

theorem deg_neg_one (h2 : (2 : k) = 0) {a₀ a₁ b₀ b₁ l₀ l₁ m₀ m₁ : k}
    (hD : a₀ * b₁ - a₁ * b₀ ≠ 0) {ℓ μ h h' : F}
    (hA : (ι a₀ + Slope.z k * ι a₁) * h = ℓ * (μ * (ι l₀ + Slope.z k * ι l₁)))
    (hB : (ι b₀ + Slope.z k * ι b₁) * h' = ℓ * (μ * (ι m₀ + Slope.z k * ι m₁)))
    (hrel : (ι b₀ + Slope.z k * ι b₁) * h = (ι a₀ + Slope.z k * ι a₁) * h') : h = 0
```

### Vektoren senkrecht zu einem Punkt (über jedem Körper K)

```lean
theorem Lf_comm (u v : Fin 3 → K) : E11Quadrik.Lf u v = E11Quadrik.Lf v u

theorem crs3_crs3 (P u v : Fin 3 → K) :
    crs3 (crs3 P u) (crs3 P v) = E11Quadrik.Lf P (crs3 u v) • P

theorem Lf_crs3_self (P u : Fin 3 → K) : E11Quadrik.Lf (crs3 P u) P = 0

theorem perp_basis {P : Fin 3 → K} (hP : P ≠ 0) :
    ∃ u v : Fin 3 → K, E11Quadrik.Lf u P = 0 ∧ E11Quadrik.Lf v P = 0 ∧
      ∃ lam : K, lam ≠ 0 ∧ crs3 u v = lam • P

theorem mem_span_of_perp {u v w : Fin 3 → K} {i : Fin 3} (hi : crs3 u v i ≠ 0)
    (hw : E11Quadrik.Lf (crs3 u v) w = 0) :
    w = ((crs3 u v i)⁻¹ * crs3 w v i) • u + ((crs3 u v i)⁻¹ * crs3 u w i) • v
```

### Lineare Polynome in z

```lean
def LinZ : Submodule k (RatFunc k) := Submodule.span k {1, Slope.z k}

theorem mem_LinZ {f : RatFunc k} :
    f ∈ LinZ k ↔ ∃ l₀ l₁ : k,
      f = algebraMap k (RatFunc k) l₀ + Slope.z k * algebraMap k (RatFunc k) l₁
```

### Lokales Modell im Rahmen

```lean
def nRaw (c : Fin 54 → Fin 3 → Fin 2 → k) (t : Fin 54) : Fin 3 → k :=
  crs3 (fun a => c t a 0) (fun a => c t a 1)

theorem aT_raw (a : Fin 3) (t : Fin 54) :
    ã a t = (ι (c t a 0) * Slope.Binary.gRow T 0 + ι (c t a 1) * Slope.Binary.gRow T 1) *
      (E11Rahmen.ell c S T t)⁻¹

theorem cross_raw (i : Fin 3) (t : Fin 54) :
    MovingFrame.cross F ã (E11Rahmen.bT c S T) i t =
      ι T.det * ((E11Rahmen.ell c S T t)⁻¹ ^ 2 * ι (nRaw c t i))

theorem Lf_aT (u : Fin 3 → k) (t : Fin 54) :
    E11Quadrik.Lf (fun i => ι (u i)) (fun a => ã a t) =
      (ι (E11Quadrik.Lf u (fun a => c t a 0) * T 0 0 + E11Quadrik.Lf u (fun a => c t a 1) * T 0 1) +
        Slope.z k * ι (E11Quadrik.Lf u (fun a => c t a 0) * T 1 0 +
          E11Quadrik.Lf u (fun a => c t a 1) * T 1 1)) * (E11Rahmen.ell c S T t)⁻¹

theorem binet (u v p q : Fin 3 → k) :
    E11Quadrik.Lf u p * E11Quadrik.Lf v q - E11Quadrik.Lf u q * E11Quadrik.Lf v p =
      E11Quadrik.Lf (crs3 u v) (crs3 p q)

theorem bpt_map (p : Fin 7) : E11Quadrik.bpt F p = fun a => ι (E11Quadrik.bpt k p a)

theorem SF_mulVec_map (w : Fin 3 → k) :
    E11Rahmen.SF S *ᵥ (fun i => ι (w i)) = fun i => ι ((S *ᵥ w) i)

theorem crs3_map (u v : Fin 3 → k) :
    crs3 (fun i => ι (u i)) (fun i => ι (v i)) = fun i => ι (crs3 u v i)

theorem sum_Dker {g : Fin 3 → V} (h0 : aVec M 0 = 1) (hg : ∀ l, g l = aVec M l * g 0)
    (w : Fin 3 → F) (t : Fin 54) :
    ∑ l, w l * g l t = E11Quadrik.Lf w (fun i => aVec M i t) * g 0 t
```

### Feste Matrix

```lean
def IsConstMat (N : Fin 3 → Fin 3 → V) : Prop :=
  ∃ μ : F, ∃ Λ : Fin 3 → Fin 3 → Fin 11 → k, ∀ a b, N a b = μ • ∑ j, ι (Λ a b j) • qVec M j

theorem entry_LinZ (hm : Slope.Moves alg M) {Λ : Fin 11 → k} (t : Fin 54) :
    (∑ j, ι (Λ j) • qVec M j) t ∈ LinZ k
```

`IsConstMat M N` heißt: Jeder Eintrag von N ist ein gemeinsamer Skalar μ ∈ F mal einer festen k-Kombination der Beta-Vektoren der ersten Zeile, also an der Stelle t gleich μ · Λ(q_t − z p_t) (`Moves.q_eq`). Das ist meine Lesart von Astras „fester Matrix von linearen Formen auf W“, mit einem gemeinsamen Faktor aus F, weil Astra die Matrix nur bis auf Skalierung festlegt.

### Hauptsätze

```lean
theorem rank_three_binary_false_of_const (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hsym : ∀ k l, N l k = N k l) (hc : IsConstMat M N)
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3)
    {x y : Fin 3 → F} (hxy : crs3 x y ≠ 0)
    (hx : Fintype.linearCombination F N x ∈ E11Elf.Dker M)
    (hy : Fintype.linearCombination F N y ∈ E11Elf.Dker M) : False

theorem rank_three_false_of_const (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hN : ∀ l, N l ∈ E11Elf.Dtr M) (hsym : ∀ k l, N l k = N k l)
    (hc : IsConstMat M N)
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3) : False
```

**Beweisgang von `rank_three_binary_false_of_const` (hergeleitet).**

1. Nach `E11RangDrei.rank_three_binary_point` ist x̃ × ỹ ein Vielfaches ≠ 0 eines binären Punkts P = `bpt k p₀`.
2. `perp_basis` gibt u, v ∈ k³ mit u·P = v·P = 0 und u × v = lam·P, lam ≠ 0. Setze x′ = S⁻¹u, y′ = S⁻¹v (konstante Vektoren). Ihre Rahmenbilder sind u, v.
3. x′ und y′ liegen im Urbild: Das Urbild von a·H unter x ↦ N x ist ein Unterraum (`E11Elf.mem_Dker_iff`). u, v sind senkrecht zu x̃ × ỹ, also nach `mem_span_of_perp` Kombinationen von x̃, ỹ. Die Injektivität von SF (`E11Rahmen.isUnit_det_SF`) holt das zurück.
4. `E11RangDrei.exists_omega_place` (mit d = P) gibt eine Stelle t ∉ Y mit P · (ã × b̃)(t) ≠ 0 und h_{x′}(t) ≠ 0. Nach `cross_raw` heißt das P · (p′ × q′) ≠ 0: Die Rohgerade an t geht nicht durch P.
5. Die Diagonaleinträge: x′ᵀN x′ = Σ_l x′_l (N x′)_l(t) = (x′·a)(t) · h_{x′}(t) (`sum_Dker`), und x′·a = u·ã (Rahmentransport). Nach `Lf_aT` ist u·ã = A/ℓ mit A linear in z. Ebenso y′ᵀN y′ = (B/ℓ) h_{y′}(t).
6. Nach `IsConstMat` und `entry_LinZ` sind beide Diagonaleinträge μ mal einem linearen Polynom in z.
7. `E11Elf.sym_pair` gibt (y′·a) h_{x′} = (x′·a) h_{y′}, also B h_{x′} = A h_{y′}.
8. A und B sind unabhängig: Ihre Determinante ist nach `binet` gleich lam · (P · (p′ × q′)) · det T ≠ 0.
9. `deg_neg_one` gibt h_{x′}(t) = 0, im Widerspruch zu Schritt 4.

## Zuordnung zu den Prosaschritten

Quelle: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §2 und §4, Abs. 1 bis 3 und 8, sowie der „Nächste Schritt“ in `erkundung/char2-allgemein/opus-lean-e11-rang-drei.md`.

| Prosaschritt | Lean | Belegart |
|---|---|---|
| §2: „a×b proportional zur binären Normalen N_t mal λ⁻²“; Auftrag (1): (ã×b̃)(t) Vielfaches ≠ 0 der binären Normalen der Rohgeraden | `nRaw`, `cross_raw` (an jeder Stelle, Faktor det T · ℓ⁻²) | hergeleitet, nachgerechnet (`fin_cases`, `simp`, `ring`); `E11Rahmen.aT`, `bT`, `wv`, `qv`, `ell` übernommen |
| §2: „X = A_t(1,z)ᵀ“, der linke Wert linear in den inneren Variablen | `aT_raw`, `Lf_aT` | hergeleitet; `Slope.Binary.gRow` übernommen aus `paket-lemma-f` |
| §4 Abs. 8: „Ist d binär, sind x,y fest wählbar“ | `perp_basis`, `mem_span_of_perp`, im Beweis von `rank_three_binary_false_of_const` die Schritte 2 und 3 | hergeleitet. Ohne „Urbild genau zweidimensional“: Zwei konstante Vektoren senkrecht zu P liegen im Urbild, weil das Urbild x̃ und ỹ enthält und ein Unterraum ist. |
| §4 Abs. 8: „Auf einer Ω-Stelle mit Rohgerade nicht durch d ist M … c A(s,t)(A(s,t)\|_{d⊥})ᵀ“ | Schritte 5 bis 8 des Beweisgangs: `sum_Dker`, `Lf_aT`, `entry_LinZ`, `binet`, dazu `E11Elf.sym_pair` | hergeleitet. Ich benutze nur die beiden Diagonaleinträge zu x′, y′ und die Symmetrie, nicht die ganze Matrixform. |
| §4 Abs. 8: „Die drei quadratischen Produkte haben keinen gemeinsamen Teiler, also muss der rationale homogene Faktor c vom Grad −1 null sein. Damit trägt h_x auf Ω nur auf Geraden durch d“ | `cubic_coeffs`, `lin_sq_zero`, `deg_neg_one` | hergeleitet; die Koeffizienten von `lin_sq_zero` nachgerechnet mit `linear_combination` |
| §4 Abs. 8: „im Widerspruch zur Unabhängigkeit der zwölf Normalenspalten“ | `E11RangDrei.exists_omega_place` | übernommen aus `paket-e11-rang-drei` |
| §4 Abs. 8 und 9 zusammen: Rang drei unmöglich | `rank_three_binary_false_of_const`, `rank_three_false_of_const` (beide mit `IsConstMat`) | hergeleitet; `E11RangDrei.rank_three_binary`, `rank_three_binary_point`, `bpt_ne_zero`, `Lf_mulVec` übernommen |
| §4 Abs. 3: „Es gibt eine nichtverschwindende feste symmetrische Matrix M von linearen Formen auf W mit Spalten in D“ | `IsConstMat` als **Annahme** | nicht hergeleitet |
| Schritt 2(b), feste rechte Räume W_P (§4 Abs. 1) | nicht formalisiert | – |
| §4 Abs. 8: „Die Urbildmenge ist genau zweidimensional wegen Eindeutigkeit von R“ | nicht formalisiert; für den Schluss oben nicht gebraucht | – |
| §5 (Rang eins) | nicht begonnen, weil Rang drei nur bedingt steht | – |

## Abweichungen und Grenzen

- **Konstanz als Annahme.** Der Teilerschluss braucht, dass die Einträge von N an der Stelle t die Form μ · (linear in z) mit einem gemeinsamen μ haben. Das ist genau die Festigkeit von N. Ohne sie gibt es punktweise keinen Widerspruch: An einer einzelnen Stelle lassen sich h_{x′}(t), h_{y′}(t) mit B h_{x′} = A h_{y′} beliebig ≠ 0 wählen. Die Annahme ist deshalb nicht bloß bequem, sondern trägt den Schluss.
- **Kein Ersatz über lokale Kerne.** Im nichtbinären Fall trägt die Zählung über lokale Kerne (`E11RangDrei.core`, `count_quad`). Im binären Fall verschwindet rr_P am Nullpunkt selbst, und die Zählung über die übrigen sechs Punkte reicht nicht für einen Widerspruch. Diesen Weg habe ich nach einer Rechnung von Hand verworfen (hergeleitet, nicht in Lean).
- **„Urbild genau zweidimensional“ nicht nötig.** Astra braucht es, um x, y fest zu wählen. Im Beweis oben genügt, dass das Urbild ein Unterraum ist, der x̃ und ỹ enthält.
- **Vorhandene Sätze unverändert.** Nichts in `E11RangDrei.lean` oder anderen Paketen ist geändert oder abgeschwächt.

## Nächster Schritt (genau benannt)

Der binäre Nullpunkt ist bis auf die Festigkeit von N geschlossen. Es fehlt:

1. **Schritt 2(b): feste rechte Räume W_P.** Zu zeigen ist, dass D (`E11Elf.Dtr M`) eine Basis aus festen Matrizen hat, also aus Tripeln, deren Einträge feste k-Kombinationen der Beta-Vektoren sind, bis auf gemeinsame Skalare.
   - Astra führt das über Brent: Die Koeffizienten von (s a + t b) ⊗ (s q + t p) liegen in S. In Charakteristik zwei gibt das a_i q_k, b_i p_k und a_i p_k − b_i q_k in S. Dazu die Zerlegung von V_Y nach den drei Gruppen mit gleicher linker Kernrichtung (§4 Abs. 1).
   - Mögliches Werkzeug: Lemma F aus `erkundung/char2-allgemein/chatgpt-zweiter-rahmen-frobenius.md` (Frobenius im Rahmen). Ich habe es nicht benutzt und nicht geprüft, ob es hier greift.
   - Ziel in Lean: Aus `E11Elf.Dtr M` und den Rahmendaten folgt, dass D über k definiert ist. Dann gibt eine Fassung von `E11Elf.exists_sym` über k (der vorhandene Satz liefert N nur über F, ohne Festigkeit) eine nichtverschwindende symmetrische Matrix N mit Spalten in D und `IsConstMat M N`.
2. **Fallunterscheidung nach dem Rang** für dieses N:
   - Rang zwei: `E11Elf.rank_ne_two`.
   - Rang drei: `rank_three_false_of_const` aus diesem Modul.
   - Rang eins: Astra §5 mit `E11Elf.rank_one` als Eingang.
3. Danach Astra §6 (u ≤ 1).

## Technisches

- **`λ` ist reserviert.** Als Bezeichner geht `lam`.
- **`n i₀⁻¹`** wird als `n (i₀⁻¹)` gelesen. Richtig ist `(n i₀)⁻¹`.
- **`set` und Muster.** Nach `set φ := Fintype.linearCombination F N` passt `rw` auf entfaltete Summen nicht mehr. `change ∑ a, x' a * φ x' a t = _ at hl` hilft.
- **Gemeinsame Kürzung durch ℓ.** Die Form X · Y = ℓ · (X · ℓ⁻¹ · Y) als eigenes `have hcancel` (mit `ℓ ≠ 0` aus `E11Rahmen.ell_ne`) erspart `field_simp` in großen Kontexten.
- **Implizite Argumente bei `deg_neg_one`.** Sie lassen sich aus den Zielen nicht ableiten. Ich gebe `l₀ l₁ m₀ m₁ ℓ μ h'` ausdrücklich an.
- **`RatFunc.C` gegen `algebraMap`.** Beim Einbetten von Polynomen braucht `simp` das Lemma `RatFunc.algebraMap_eq_C`.
- **Werkzeugkette.** `release.lean-lang.org` ist im Netz dieser Umgebung gesperrt. Lean 4.36.0 kommt aus den GitHub-Releases (`.tar.zst`, mit Python `zstandard` entpackt), dann `elan toolchain link leanprover/lean4:v4.36.0 …`.
- **Kopien unter `lean/YangBounds/`.** Wie im Vorbericht: vor einem neuen Paketlauf und vor dem Commit löschen.

## Dateien

- `erkundung/char2-allgemein/lean/paket-e11-rang-drei/E11BinaerPunkt.lean` (neu)
- `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt` (eine Zeile neu, Kommentarkopf angepasst)
- `erkundung/char2-allgemein/opus-lean-e11-binaerer-punkt.md` (dieser Bericht)
- `versuche/V-E11P-LEAN-e11-binaerer-punkt.md` (neu)

## Gelesen

- `CLAUDE.md`, `PROTOKOLL.md` (Gliederung, Abschnitt 5), Ausschnitte aus `STATUS.md` und `LOG.md`;
- der Auftrag;
- `versuche/V-E11*.md`, besonders `V-E11T-LEAN-e11-rang-drei.md`;
- `erkundung/char2-allgemein/opus-lean-e11-rang-drei.md` (ganz);
- `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §§1–5;
- Ausschnitte aus `erkundung/char2-allgemein/chatgpt-zweiter-rahmen-frobenius.md`;
- die Lean-Dateien der Bauliste, soweit benutzt: `E11RangDrei`, `E11Elf`, `E11Rahmen`, `E11Quadrik`, `BinaryFrameBridge`, `E11Bridge`;
- aus `lean/YangBounds` die Dateien `SlopeFrame.lean` (`z`, `qCoeff`, `pCoeff`, `Moves`) und `E11Cubic.lean` (`cross`, `cross_apply`), nur gelesen;
- das Skript `.github/scripts/erkundung_pakete.py` und der Workflow `erkundung-n2n.yml`, nur gelesen.
