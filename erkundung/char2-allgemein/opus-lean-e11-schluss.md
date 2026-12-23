Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-schluss: E₁₁ in Lean, der Fall u = 2

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-schluss`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-schluss.md`.
- **Lesestand:** `15fea31` („Begleitchat: Gegenlesung zum Restprofil, Lean-Fortschritt und Dot-Bericht aufnehmen, Folgeaufträge“). Das ist der erste Commit auf `main`, der den Auftrag enthält. Beim Beginn und beim Abschluss stand `main` auf `8423b78` (Merge von Pull Request #2011).
- **Verbrauch:** fünf von zwölf Rechenblöcken, jeder unter dreißig Minuten. Der längste Einzellauf dauerte 10 min 35 s: der erste Bau der vorhandenen Bauliste mit 49 Modulen.
  1. Werkzeugkette (Lean 4.36.0 aus den GitHub-Releases, ohne elan), Mathlib-Cache, Bau der vorhandenen Bauliste. Gelesen: Vorbericht, Dot §2, Astra §§4–6 und die benutzten Module.
  2. Teil A (Dot §2.1 über dem Grundkörper).
  3. Teil B (Festigkeit einer Koordinate von B, Schritt 2c).
  4. Teil C (Unabhängigkeit, Schritt 2d) und Teil D (Gleichungen (3), Satz für u = 2).
  5. Paketlauf wie in Actions, Bericht und Versuchsdatei.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:**
  - *hergeleitet*: von mir, in Lean;
  - *nachgerechnet*: Arithmetik mit `ring`, `field_simp`, `linear_combination`, `decide`;
  - *übernommen*: aus einem vorhandenen Modul oder aus der Prosa, nicht neu hergeleitet.

  Alle Lean-Sätze unten bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

# Teil 1

## Ergebnis

**Der Endsatz `R_F₂(⟨3,2,11⟩) ≥ 55` steht nicht.** Es steht der Fall u = 2 als eigener Satz:

> Im Profil E₁₁ mit k_H = dim HP₁ = 11 hat kein Rahmen mit binären linken und rechten Faktoren u = 2, über jedem Körper der Charakteristik zwei (`u_two_false`, `u_ne_two_AB`). In der Lage von `NoProfile11AB (ZMod 2) profileE11` gilt das mit `noE11AB_u_two`.

Wie der Auftrag es vorsieht, habe ich zuerst u = 2 abgeschlossen. Den Zweig u ≤ 1 habe ich nicht begonnen. Warum, steht unter „Nächster Schritt“.

## Ergebnis je Schritt

| Schritt | Ergebnis | Lean | Beleg |
|---|---|---|---|
| 2c. Astra §5.1 Abs. 2: „Er ist konstant“. B fest und binär | **steht** | `fix_coord` (mit `fixMat`, `fixMat_map`, `fixMat_mulVec`, `sum_q_rows`, `qVec_indep`, `zeta_eq`) | hergeleitet; Lösbarkeit über F₂ nach dem Muster von `exists_binary_carrier` übernommen |
| 2d. Unabhängigkeit der rechten Formen | **steht**, für Dots drei Formen J, B, C | `indep_three`, `comb_rel`, `split_three`; im Satz `u_two_false` als `hli` | hergeleitet |
| 2d'. Koordinaten C = (0,0,1), P = (1,1,0) | **entfällt**, siehe unten | – | – |
| 3. Dot §2.1 am Algorithmus: Projektion (1), Ziele (2) | **steht**, über dem Grundkörper k | `frame_brent`, `brent_scalar`, `brent_proj`, `exists_dual`, `exists_dual_form`, `dot_targets` | hergeleitet |
| 3'. Gleichungen (3) an jeder Stelle, dann `sec2_core` | **steht** | `lab_form`, `u_two_false` | hergeleitet; `sec2_core`, `carrier_label`, `lf_xor` übernommen |
| u = 2 als Satz | **steht** | `u_two_false`, `u_ne_two_AB`, `noE11AB_u_two` | hergeleitet |
| 4. u ≤ 1: Astra §6, `sec3_core`, Multiplizität, Schlussrechnung | **steht nicht.** Nicht begonnen. | – | – |
| 5. Endsatz über `NoProfile11AB (ZMod 2) profileE11` und `eleven_rank_of_noE11AB` | **steht nicht.** Es fehlen Schritt 4 und die Fallunterscheidung nach k_H für `BinaryFrameAB` (siehe „Nächster Schritt“, Punkt 2). | – | – |

`BinaryDescentRank.lean` aus #2008 habe ich nicht gebraucht und daher nicht in die Bauliste aufgenommen.

## Der Gang für u = 2

Bezeichnungen wie im Vorbericht: F = RatFunc k, ã = aT c S T die Rahmenkoordinaten, q_j die rechten Pfade, ℓ_t der gemeinsame Nenner von ã, s' = T₀₀ + zT₁₀, t' = T₀₁ + zT₁₁, und `lfK l` die binäre Form mit Label l in s', t'.

1. **Träger und Normalform** (übernommen: `exists_binary_carrier`, `E11RangEins.normal_form`). Es gibt einen binären Träger f = Σ Λ_j q_j ≠ 0 an einem Punkt p. Dazu gibt es Geraden N₁ = C × q₂ und N₂ = C × q₃ mit N₁ × N₂ ≠ 0 und N₁(p), N₂(p) ≠ 0 sowie h₁, h₂ ∈ H mit f = N₁(ã)h₁ = N₂(ã)h₂. Die Geraden sind Bilder binärer Vektoren (`crs3_map'`, `bpt_map`), also N₁(p) = N₂(p) = 1.
2. **Festigkeit (2c, `fix_coord`).** Für jede binäre Gerade N mit N(p) ≠ 0 und f = N(ã)h gibt es ein binäres Γ : Fin 3 → Fin 11 → F₂ und ein μ ≠ 0 mit
   Σ_j Γ_{aj} q_j = μ · (ã_a h − u_{p,a} f) für jedes a.
   - Die Komponenten von B̃ = ã h − u_p f liegen in J, also B̃_a = Σ_j Γˢ_{aj} q_j mit Γˢ über F.
   - Das lineare System `fixMat` hat binäre Einträge (Punktkoordinaten und e) und die Lösung Γˢ ≠ 0. Es verlangt:
     - auf Y_q mit N(q) ≠ 0: Verschwinden der beiden Zeilensummen (`pair_zero`, `pi_zero_of_zero`);
     - auf Y_q mit N(q) = 0: Parallelität zu u_q (Kreuzprodukt).
   - Eine binäre Lösung x ≠ 0 kommt aus `exists_ne_zero_of_map`. Ihr G = Σ x q liefert d = Sᵀ G ∈ D (`mem_Dtr_iff`, `cross_eval`, `crs3_mulVec`), das auf den Y_q mit N(q) ≠ 0 verschwindet.
   - Der vierte Teil von `second_par` gibt d = μ · B. Rückgerechnet heißt das G = μ B̃, und μ ≠ 0 folgt aus der Unabhängigkeit der q_j.
3. **Zusammenziehen (`comb_rel`).** Sei λ_B = Σ_a N₂,a Γ¹_{a·} und λ_C = Σ_a N₁,a Γ²_{a·}. Beide sind binär über k. Mit N₂(p) = 1, f = N₁(ã)h₁ und 2 = 0 folgt
   Σ_j λ_B,j q_j = μ₁ (N₁ + N₂)(ã) h₁ und Σ_j λ_C,j q_j = μ₂ (N₁ + N₂)(ã) h₂.
4. **Unabhängigkeit (2d, `indep_three`).** Die drei Funktionen f, N₃(ã)h₁ und N₃(ã)h₂ (N₃ = N₁ + N₂) haben auf Y paarweise Produkt null:
   - Auf Y_p ist N₃(ã) = s⁻¹(1 + 1) = 0.
   - Auf Y_q mit q ≠ p ist f = 0, also N₁(ã)h₁ = N₂(ã)h₂ = 0. Daraus folgt N₃²h₁h₂ = 0 in Charakteristik zwei.

   Aus a f + b P + d Q = 0 folgt deshalb jeder Summand einzeln null auf Y (`split_three`). Ein Element von J, das auf Y verschwindet, ist null (`eq_zero_of_onY`). Für f widerspricht das f ≠ 0. Für P und Q widerspricht es `indep_frame` mit h_i ≠ 0 und N₃ ≠ 0. Also sind Λ, λ_B, λ_C über k unabhängig.
5. **Dot §2.1 (`dot_targets`).** Die Brent-Gleichungen im Rahmen lauten Σ_t ν_t c_t(a,b) e_t(b',j) (S C_t) = δ_{bb'} E_{aj} (`frame_brent`). Zusammengezogen mit ε ⊗ ω, mit einer linken Form n und einem rechten Funktional λ ergibt das (`brent_proj`)
   Σ_t w_t · (Σ_a n_a c_t(a,b)) · (Σ_j λ_j e_t(b',j)) = δ_{bb'} (n·ε)(λ·ω).
   Mit dualen ω zu den unabhängigen λ_J, λ_B, λ_C (`exists_dual`) und ε mit n·ε = 1 (`exists_dual_form`) liegen die drei Ziele 0x006, 0x060, 0x600 im Spann der projizierten Zeilen aller 54 Terme. Die projizierte Zeile ist dabei `vecK (row x y J B C)` mit den Labels der binären Zeilensummen (`vecK_row`, `bv_lab`).
6. **Gleichungen (3) an jeder Stelle.** Es gilt N(ã_t) = lfK(x_t)/ℓ_t mit dem Label x_t = lab(Σ_a n_a c_t(a,0), Σ_a n_a c_t(a,1)) (`lab_form`), und Σ_j λ_j q_j(t) = (det T)⁻¹ lfK(J_t) (`carrier_label`). Aus Punkt 3 und f = N₁(ã)h₁ folgt dann für jedes t
   lfK(x_t) · μ₁⁻¹ · lfK(B_t) = lfK(x_t ⊕ y_t) · lfK(J_t),
   und ebenso mit y, μ₂, C. Mit `lf_xor` ist lfK(x ⊕ y) = lfK(x) + lfK(y). Das sind `h1` und `h2` von `sec2_core` mit f = μ₁⁻¹, g = μ₂⁻¹ und L = k. Zusammen mit `ht` aus Punkt 5 liefert `sec2_core` den Widerspruch.

**Warum die Koordinaten C = (0,0,1), P = (1,1,0) entfallen.** Dots Beweis normiert die Koordinaten so, dass B₁ und B₂ je eine Koordinate verlieren und die fünf Formen j, B₁₂, B₁₃, B₂₁, B₂₃ entstehen. Am Algorithmus reicht weniger: Die beiden Kontraktionen λ_B = N₂ · Γ¹ und λ_C = N₁ · Γ² sind schon die Formen, die in Dots Gleichungen (3) als B und C stehen. Die Labels x, y kommen aus N₁, N₂ in der äußeren Basis des Rahmens. Die Gleichungen (3) gelten an **allen** 54 Stellen, auch auf Y; `sec2_core` braucht keine Einschränkung auf Ω. Deshalb ist auch das Verschwinden der Y-Beiträge in der Projektion nicht nötig.

## Sätze im Wortlaut

Abkürzungen: `ι = algebraMap k (RatFunc k)`, `F = RatFunc k`, `pt = E11Quadrik.bpt F`, `ã = E11Rahmen.aT c S T`, `φ = E11RangEins.phi (E11Rahmen.two_eq_zero_F h2)`. `hβ` und `he` sind die β-Teile von `BinaryFrameAB`:

```lean
(hβ : ∀ (t : Fin r) (Y : Matrix (Fin 2) (Fin m) k),
  alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
(he : ∀ t b j, e t b j * e t b j = e t b j)
```

### Der Satz für u = 2

```lean
theorem u_two_false (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν) (hβ) (he)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    False

theorem u_ne_two_AB {k : Type u} [Field k] (h2 : (2 : k) = 0)
    {alg : BilinearAlgorithm k 3 2 11 54} {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
    (hb : Slope.Binary.BinaryFrameAB alg) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : … = Slope.Binary.profileE11)
    (hk : finrank (RatFunc k)
      (MovingFrame.mulP1 (aVec M) (MovingFrame.Hsp (aVec M) (Jspace M))) = 11) :
    Slope.Brent.uDim M ≠ 2

theorem noE11AB_u_two (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54)
    (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 11 54)
    (hb : Slope.Binary.BinaryFrameAB alg) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : … = Slope.Binary.profileE11)
    (hk : finrank (RatFunc (RatFunc (ZMod 2)))
      (MovingFrame.mulP1 (aVec M) (MovingFrame.Hsp (aVec M) (Jspace M))) = 11) :
    Slope.Brent.uDim M ≠ 2
```

Hier ist `HP₁ᴱ = MovingFrame.mulP1 (aVec M) (Hsp (aVec M) (Jspace M))`. Die Annahmen von `noE11AB_u_two` sind die von `NoProfile11AB (ZMod 2) profileE11` ohne `FiberProp`, dazu k_H = 11.

### Teil A: Dot §2.1

```lean
theorem frame_brent (hα) (hβ) (hS : S.det ≠ 0) (hT : T.det ≠ 0)
    (a : Fin 3) (b b' : Fin 2) (j : Fin m) :
    ∑ t, (ν t * c t a b * e t b' j) • (S * alg.coeff t) =
      if b = b' then unitMatrix a j else 0

theorem brent_proj (hα) (hβ) (hS) (hT) (ε : Fin 3 → k) (ω : Fin m → k)
    (n : Fin 3 → k) (l : Fin m → k) (b b' : Fin 2) :
    ∑ t, wt alg S ν ε ω t * (Lv c n t b * Rv e l t b') =
      if b = b' then (∑ a, n a * ε a) * (∑ j, l j * ω j) else 0

theorem dot_targets (h2 : (2 : k) = 0) (hα) (hβ) (hS) (hT)
    (hc : ∀ t a b, c t a b * c t a b = c t a b) (he)
    {n₁ n₂ : Fin 3 → k} (hn₁ : ∀ a, n₁ a * n₁ a = n₁ a) (hn₂ : ∀ a, n₂ a * n₂ a = n₂ a)
    (h1 : n₁ ≠ 0) (h2' : n₂ ≠ 0) (h12 : n₁ + n₂ ≠ 0)
    {lJ lB lC : Fin m → k} (hJ : ∀ j, lJ j * lJ j = lJ j) (hB : ∀ j, lB j * lB j = lB j)
    (hC : ∀ j, lC j * lC j = lC j) (hli : LinearIndependent k ![lJ, lB, lC]) :
    ∀ d ∈ [0x006, 0x060, 0x600], (vecK d : Fin 12 → k) ∈ Submodule.span k (Set.range fun t =>
      (vecK (row (lab (Lv c n₁ t 0) (Lv c n₁ t 1)) (lab (Lv c n₂ t 0) (Lv c n₂ t 1))
        (lab (Rv e lJ t 1) (Rv e lJ t 0)) (lab (Rv e lB t 1) (Rv e lB t 0))
        (lab (Rv e lC t 1) (Rv e lC t 0))) : Fin 12 → k))
```

mit `Lv c n t b = Σ_a n a * c t a b`, `Rv e l t b = Σ_j l j * e t b j` und `wt alg S ν ε ω t = ν t * Σ_{a', j'} ε a' * (S * alg.coeff t) a' j' * ω j'`.

### Teil B: Festigkeit (2c)

```lean
theorem fix_coord (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν) (hβ) (he)
    (hm) (hs) (hP) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {p : Fin 7} {f : V} (hfJ : f ∈ Jspace M) (hf0 : f ≠ 0)
    (hcar : E11Festigkeit.CarriedAt M S p f) {N : Fin 3 → ZMod 2}
    (hNp : E11Quadrik.Lf N (E11Quadrik.bpt (ZMod 2) p) ≠ 0) {h : V} (hh : h ∈ Hᴱ)
    (hf : ∀ t, f t = E11Quadrik.Lf (fun i => φ (N i)) (fun i => ã i t) * h t) :
    ∃ Γ : Fin 3 → Fin 11 → ZMod 2, ∃ μ : F, μ ≠ 0 ∧ ∀ a t,
      ∑ j, φ (Γ a j) * qVec M j t = μ * (ã a t * h t - pt p a * f t)
```

### Teil C: Zusammenziehen und Unabhängigkeit (2d)

```lean
theorem comb_rel (h2 : (2 : k) = 0) {p : Fin 7} {Γ : Fin 3 → Fin 11 → ZMod 2} {μ : F}
    {h f : V} {N N' : Fin 3 → ZMod 2}
    (hΓ : ∀ a t, ∑ j, φ (Γ a j) * qVec M j t = μ * (ã a t * h t - pt p a * f t))
    (hp' : E11Quadrik.Lf (fun i => φ (N' i)) (pt p) = 1)
    (hf : ∀ t, f t = E11Quadrik.Lf (fun i => φ (N i)) (fun i => ã i t) * h t) (t : Fin 54) :
    ∑ j, ι (E11RangEins.phi h2 (∑ a, N' a * Γ a j)) * qVec M j t =
      μ * ((E11Quadrik.Lf (fun i => φ (N i)) (fun i => ã i t) +
        E11Quadrik.Lf (fun i => φ (N' i)) (fun i => ã i t)) * h t)

theorem indep_three (h2) (hF) (hm) (hs) (hP) {p : Fin 7} {f : V} (hfJ : f ∈ Jspace M)
    (hf0 : f ≠ 0) (hcar : E11Festigkeit.CarriedAt M S p f) {N₁ N₂ : Fin 3 → F}
    (h12 : E11Elf.crs3 N₁ N₂ ≠ 0) (hp₁ : E11Quadrik.Lf N₁ (pt p) = 1)
    (hp₂ : E11Quadrik.Lf N₂ (pt p) = 1) {h₁ h₂ : V} (hh₁ : h₁ ∈ Hᴱ) (hh₂ : h₂ ∈ Hᴱ)
    (hf₁ : ∀ t, f t = E11Quadrik.Lf N₁ (fun i => ã i t) * h₁ t)
    (hf₂ : ∀ t, f t = E11Quadrik.Lf N₂ (fun i => ã i t) * h₂ t)
    {P Q : V} (hPJ : P ∈ Jspace M) (hQJ : Q ∈ Jspace M)
    (hP' : ∀ t, P t = (E11Quadrik.Lf N₁ (fun i => ã i t) + E11Quadrik.Lf N₂ (fun i => ã i t)) * h₁ t)
    (hQ' : ∀ t, Q t = (E11Quadrik.Lf N₁ (fun i => ã i t) + E11Quadrik.Lf N₂ (fun i => ã i t)) * h₂ t)
    {a b d : F} (hsum : ∀ t, a * f t + b * P t + d * Q t = 0) : a = 0 ∧ b = 0 ∧ d = 0
```

### Teil D: Labels

```lean
theorem lab_form (h2 : (2 : k) = 0) (hc : ∀ t a b, c t a b * c t a b = c t a b)
    {n : Fin 3 → k} (hn : ∀ a, n a * n a = n a) (t : Fin 54) :
    E11Quadrik.Lf (fun i => ι (n i)) (fun i => ã i t) =
      E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1)
        (E11Anschluss.lab (Lv c n t 0) (Lv c n t 1)) / E11Rahmen.ell c S T t
```

### Hilfssätze

Hergeleitet sind außerdem:
- `sum_unit32`, `sum_unit2m`, `brent_scalar`, `Lv_add`, `Lv_bin`, `Rv_bin`;
- `bv`, `vecK_apply`, `bv_mul_bits`, `bv_row`, `vecK_row`, `bv_lab`, `bv_xor`;
- `crsM`, `crs3_eq_sum`, `crsM_map`;
- `zeta_eq`, `bin_one`, `crs3_rows`, `crs3_smul_left`, `Lf_map`, `Lf_pt`;
- `phi_comm` (ι ∘ φ_k = φ_F, aus `RingHom.ext_zmod`), `phi_bin`, `crs3_of_sum`.

## Paket und Bau

- **Modul.** Neu ist `erkundung/char2-allgemein/lean/paket-e11-rang-drei/E11Schluss.lean`, Modul `YangBounds.E11Schluss`, 1201 Zeilen.
  - Es importiert nur `YangBounds.E11Anschluss`.
  - Die Kommentare sind englisch, die Kopfzeile lautet „Außerhalb der Stufen, ungeprüft, kein Status.“
  - Das Modul baut ohne Warnung.
- **Bauliste.** In `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt` kommen zwei Kommentarzeilen (Auftrag, Bericht) und die Zeile `char2-allgemein/lean/paket-e11-rang-drei/E11Schluss.lean` am Ende hinzu. Sonst ist dort nichts geändert.
- **Workflow.** Unverändert. Der vorhandene Matrixeintrag `paket-e11-rang-drei` erfasst Bauliste und Paketordner.
- Sonst ist nichts geändert: nichts unter `lean/`, nichts in `paket-lemma-f`, kein Workflow, kein vorhandenes Modul.

**Lokaler Lauf wie in Actions** (Lean 4.36.0, Mathlib-Cache aus `lake exe cache get`, Arbeitsverzeichnis `lean/`):

1. `stage`: 50 Dateien, alle `IDENTICAL, kept` (sie lagen aus dem ersten Lauf schon da), kein Konflikt.
2. `lake build $(cat modules.txt)`: Rückgabe 0.
3. `sorry-check`: `SORRY-COUNT|0`, „no warning in the listed modules“.
4. `gen-axioms`, `lake env lean PaketAxioms.lean`: Rückgabe 0.
5. `axiom-report`: `AXIOM-SUMMARY|theorems=2836|nonstandard=0`.

Die kopierten Dateien unter `lean/YangBounds/` und `PaketAxioms.lean` habe ich nach dem Lauf gelöscht. Sie sind nicht im Commit. Ein Lauf in Actions steht aus.

## Achsenliste

Der Achsen-Scan erfasst 58 Einträge des Moduls `YangBounds.E11Schluss`, Hilfssätze und erzeugte Gleichungen eingeschlossen. Alle sind `STANDARD`: Sie benutzen nur `propext`, `Classical.choice` und `Quot.sound` oder eine Teilmenge davon. Insbesondere:

| Satz | Achsen |
|---|---|
| `YangBounds.E11Schluss.u_two_false` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11Schluss.u_ne_two_AB` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11Schluss.noE11AB_u_two` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11Schluss.fix_coord` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11Schluss.indep_three`, `comb_rel`, `lab_form` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11Schluss.dot_targets`, `frame_brent`, `brent_proj` | propext, Classical.choice, Quot.sound |

Insgesamt hat die Bauliste 2836 Sätze, keiner davon nichtstandardmäßig. Es gibt kein `sorryAx`, kein `Lean.ofReduceBool` und keine eigenen Axiome.

## Nächster Schritt

In dieser Reihenfolge:

1. **u ≤ 1 (Astra §6).** Diesen Zweig habe ich nicht begonnen, weil er im verbleibenden Rahmen nicht abzuschließen war. Im Paket fehlen für ihn:
   - die ersten Fehlertripel und der Raum ℒ mit d_Ω = q_Ω = 1;
   - der Annullator F von C ∩ F^Ω;
   - der Raum K = Z^⊥ mit dim K = u + 2;
   - die Paarung mit Z und der Schluss „Spalten N ⊗ (1, X) abhängig“.

   Danach folgen `sec3_aug` (u = 0) und `sec3_core` (u = 1) mit τ = X (`bpE_X_ne_zero`) und den rohen Rahmen der Ω-Stellen. Dann kommen die Multiplizität (höchstens sieben Ω-Stellen auf der Fano-Geraden) und die Rechnung aus `erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md`.

   Astra schreibt selbst in §7: „Offen ist die gleichzeitige Realisierung der Zeilen auf dieser Geraden …“. Vor einem Lean-Auftrag sollte deshalb feststehen, dass die Prosa diesen Zweig wirklich schließt.
2. **Fallunterscheidung nach k_H für `BinaryFrameAB`.** Mehrere Annahmen des Satzes für u = 2 sind im Endsatz noch nicht verfügbar.
   - **k_H = 11.** Der Satz nimmt k_H = 11 an. Die vorhandene Unterscheidung `E11Kubik.e11_cases` verlangt aber `hbin : ∀ x : k, x * x = x`. Sie dient nur in `normal_cubic_identity` der Binarität von `Acoeff` und `Bcoeff`. In `NoProfile11AB (ZMod 2)` ist k = RatFunc (ZMod 2), und `hbin` gilt dort nicht. Bei einem `BinaryFrameAB` sind c und e binär, `Acoeff` und `Bcoeff` aber nur bis auf S, T und ν.
     - Gebraucht wird `part_c` oder `normal_cubic_identity` in Rahmenkoordinaten. Vermutlich geht das über die Kovarianz des Kreuzprodukts unter S (`E11RangDrei.crs3_mulVec`). Alternativ müsste die Reduktionskette einen Algorithmus über F₂ selbst liefern.
   - **k_H = 10.** `k10_excluded` braucht zusätzlich `SyzU`, über `CrossU` oder `CrossY`.
3. **Endsatz.** Aus u = 2 (`u_ne_two_AB`), u ≤ 1 und Punkt 2 folgt `NoProfile11AB (ZMod 2) profileE11`, dann `eleven_rank_of_noE11AB`.

## Technisches

- `RingHom.ext_zmod` vergleicht die beiden Wege ZMod 2 → RatFunc k (über k und direkt). Damit lassen sich binäre Vektoren über F₂ in k-Funktionale und F-Werte zugleich übersetzen (`phi_comm`).
- Lokale Schreibweisen, die eine Hypothese wie `h2` aus dem Beweiskontext benutzen, brauchen `set_option hygiene false in local notation …`.
- In `linear_combination` führten Koeffizienten mit `_` zu falschen Unifikationen; explizite Koeffizienten gehen.
- `if_pos` und `if_neg` sind veraltet; `ite_eq_left` und `ite_eq_right` gehen auch als Umschreibung mit Hypothese.
- In `brent_proj` blieb `simp only [Finset.sum_mul_sum, …]` mit einer steckenden Typklasse hängen; schrittweises `rw` mit `Finset.sum_congr` geht.
- Bei `S⁻¹ * unitMatrix a b * T⁻¹` griff eine `CStarMatrix`-Multiplikation; ein `set U : Matrix (Fin 3) (Fin 2) k := unitMatrix a b` vorab behebt das.
- Lean 4.36.0 direkt aus dem Release-Archiv, ohne elan.

## Dateien

- `erkundung/char2-allgemein/opus-lean-e11-schluss.md` (dieser Bericht)
- `erkundung/char2-allgemein/lean/paket-e11-rang-drei/E11Schluss.lean`
- `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt` (geändert)
- `versuche/V-E11J-LEAN-e11-schluss.md`

# Teil 2: Was sich ergibt

1. **Vermutet:** Astra §5.1 und Dot §2 lassen sich am Algorithmus ohne Koordinatennormierung führen. Die Kontraktionen N₂ · Γ¹ und N₁ · Γ² ersetzen die fünf Formen. Dots Gleichungen (3) gelten an allen 54 Stellen, nicht nur auf Ω. Für die Projektion muss daher nichts über die Y-Stellen gezeigt werden. Die Sonderfallrechnung `check_ok` trägt so über die ganze Länge.
2. **Vermutet:** Nach dem Fall u = 2 liegt die Hauptlast des Endsatzes nicht mehr in Astra §5, sondern in zwei Stücken. Das erste ist Astra §6 (u ≤ 1), dessen Prosa nach §7 selbst eine offene Realisierungsfrage nennt. Das zweite ist die Fallunterscheidung nach k_H für Rahmen über RatFunc (ZMod 2), wo die vorhandenen Sätze `hbin` verlangen.
3. **Vermutet:** `hbin` in `E11Kubik` ist eine Annahme der Buchführung, keine der Mathematik. Die binäre Normalenidentität z(1+z) λ⁻¹ (a × b) = a × a^[2] sollte für einen `BinaryFrameAB` in Rahmenkoordinaten gelten, weil dort c binär ist und S, T nur linear transformieren. Bestätigt ist das nicht.
