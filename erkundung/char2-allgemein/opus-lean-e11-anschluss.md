Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-anschluss: E₁₁ in Lean an den Algorithmus anschließen

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-anschluss`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-anschluss.md`.
- **Lesestand:** `2d29169` („Begleitchat: Gegenlesung des Quadrikpreises, Lean-Teile und Büschelbericht aufnehmen, Folgeaufträge“). Das ist der erste Commit auf `main`, der den Auftrag enthält. Beim Beginn und beim Abschluss stand `main` auf `d03b1ee` (Merge von Pull Request #2005). Dieser Merge berührt keine Datei dieses Auftrags.
- **Verbrauch:** sieben von zwölf Rechenblöcken, jeder unter dreißig Minuten. Der längste Einzellauf dauerte 7 min 20 s (erster Bau der erweiterten Bauliste mit 48 Modulen).
  1. Werkzeugkette (Lean 4.36.0 aus den GitHub-Releases, ohne elan), Mathlib-Cache. Lesen von `BinaryFrameBeta.lean`, der Rahmenmodule, der Reduktionskette `paket-rahmenbruecke` → `paket-m11-rest`, von Astra §§5–6 und Dot §2.
  2. Schritt 1 als Rechnung auf Papier; Bauliste erweitert und gebaut.
  3. Teil A (Reduktion mit `BinaryFrameAB`) und Teil B (Pfade).
  4. Teil C (binärer Träger).
  5. Teil D (Astra §5.1, Absatz 2 ohne Festigkeit).
  6. `p_path`, `pair_zero` (erster Baustein der Festigkeit).
  7. Paketlauf wie in Actions, Bericht und Versuchsdatei.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:**
  - *hergeleitet*: von mir, in Lean;
  - *nachgerechnet*: Arithmetik mit `ring`, `field_simp`, `linear_combination`, `omega`, `norm_num`;
  - *übernommen*: aus einem vorhandenen Modul oder aus der Prosa, nicht neu hergeleitet.

  Alle Lean-Sätze unten bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

# Teil 1

## Schritt 1: Reicht `BinaryFrameAB`?

**Antwort: Ja, für die Binarität der rechten Formen.** An jeder Stelle, nicht nur an den Ω-Stellen, sind die rechten Pfade binäre Linearformen in denselben inneren Variablen wie die linken. Was fehlte, war die Führung der Reduktionskette mit `BinaryFrameAB`; sie steht jetzt (Teil A).

*Rechnung (in Lean hergeleitet, Teil B).* `BinaryFrameAB alg` liefert binäre c, e und invertierbare S, T mit

- α_t(X) = ν_t · Σ_{a,b} c_t(a,b) (S X T)_{ab},
- β_t(Y) = Σ_{b,j} e_t(b,j) (T⁻¹ Y)_{bj},

mit **derselben** Matrix T auf beiden Seiten. Im bewegten Rahmen (innerer Vektor (1, z)) setze s' = T₀₀ + z T₁₀, t' = T₀₁ + z T₁₁ und ℓ(c₀, c₁) = c₀ s' + c₁ t'. Dann gilt:

- linker Pfad: `shearedA alg i t` = ν_t · Σ_a S_{ai} · ℓ(c_t(a,0), c_t(a,1)) (`sheared_path`);
- rechter Pfad: `qVec M j t` = (det T)⁻¹ · ℓ(e_t(1,j), e_t(0,j)) (`q_path`, Charakteristik zwei);
- Zeile null: `pVec M j t` = (det T)⁻¹ · (e_t(0,j) T₁₁ − e_t(1,j) T₁₀), konstant in z (`p_path`).

Beide Pfade sind also binäre Formen in s', t' mit Labels aus {0, s', t', s'+t'} (`lfK_lab`). Der rechte Pfad hat zwei Besonderheiten: Die Zeilen von e erscheinen vertauscht (Zeile 1 vor Zeile 0), und alle rechten Werte tragen denselben Faktor (det T)⁻¹ ≠ 0. Das folgt aus B J₂ Bᵀ = det B · J₂ in Charakteristik zwei. Der Faktor ist für alle Stellen gleich. In Dots Gleichungen (3) geht er in die festen Skalare f, g ein.

Für einen binären rechten Funktional Λ (Dots J zum Träger j) gilt `carrier_label`: Σ_j Λ_j q_M(j) = (det T)⁻¹ · ℓ(Σ_j Λ_j e_t(1,j), Σ_j Λ_j e_t(0,j)), wieder eine binäre Form, weil eine Summe binärer Elemente in Charakteristik zwei binär ist (`sum_bin`). Die linken Labels in der äußeren Basis des Rahmens, Dots x, y, z', liefert `wv_label`.

*Was fehlte (und jetzt steht):*

1. `NoProfile11` quantifiziert über `BinaryFrame`. Ich habe `NoProfile11AB` definiert (gleiche Aussage über `BinaryFrameAB`) und die Kette `frame_gen_binary_of` → `binary_moving_frame_omega` → `binary_frame_omega` → `binary_rest_profile_omega` → `eleven_omega_rval` → `eleven_rank_of_noE11` mit einer Komponente mehr neu geführt, bis `eleven_rank_of_noE11AB`. Die Beweise folgen den vorhandenen; die vorhandenen Dateien bleiben unverändert. `NoProfile11 K P → NoProfile11AB K P` (`noProfile11AB_of_noProfile11`): Der Endsatz braucht jetzt nur noch die schwächere Aussage.
2. Die E₁₁-Module benutzen `E11Rahmen.IsFrame` (nur die α-Seite). `BinaryFrameAB` zerfällt definitionsgemäß in `IsFrame alg c S T ν` und die zwei β-Voraussetzungen `hβ`, `he`. Die vorhandenen Module lassen sich deshalb unverändert weiterbenutzen; die β-Voraussetzungen treten in den neuen Sätzen als zusätzliche Annahmen auf.

*Was `BinaryFrameAB` nicht liefert:* die Normalform C = (0,0,1), P = (1,1,0) in den äußeren Koordinaten und die Festigkeit der Abbildungen B₁, B₂ (Schritt 2). Das sind Aussagen über den Algorithmus, nicht über den Rahmen.

## Ergebnis je Schritt

| Schritt | Ergebnis | Lean | Beleg |
|---|---|---|---|
| 1a. Rechte Formen binär in denselben inneren Variablen | **steht** | `sheared_path`, `q_path`, `q_path'`, `p_path`, `carrier_label`, `wv_label` | hergeleitet |
| 1b. Reduktion `55 ≤ R_F₂(⟨3,2,11⟩)` aus `NoProfile11AB (ZMod 2) profileE11` | **steht** | `eleven_rank_of_noE11AB`, davor `frame_gen_binaryAB_of`, `binary_moving_frame_omega_AB`, `binary_frame_omega_AB`, `binary_rest_profile_omega_AB`, `eleven_omega_rval_AB` | hergeleitet; Beweisgang übernommen aus `paket-rahmenbruecke`, `paket-m11-rest` |
| 2a. Astra §5.1 Abs. 1: binärer Träger j mit Y-Träger nur an einem Punkt | **steht** (ohne Koordinaten C, P) | `exists_binary_carrier` | hergeleitet; Träger aus `E11Festigkeit.exists_fixed_carrier` übernommen |
| 2b. Astra §5.1 Abs. 2: T₁ + Pj ist in D, nicht null, auf Y nur auf der Geraden getragen, und der Raum solcher Abbildungen in D ist eindimensional | **steht**, für jede Gerade N mit N(p) ≠ 0 | `second_par`, mit `bMap`, `Dker_eq_zero_of_line`, `aH_mem_Dker`, `Lf_aT_on_Ys` | hergeleitet |
| 2c. Astra §5.1 Abs. 2: B₁, B₂ fest und binär; T₁ = Pj + fB₁, T₂ = Pj + gB₂ | **steht nicht.** Erster Baustein gebaut. | `pair_zero` | hergeleitet |
| 2d. Koordinaten C = (0,0,1), P = (1,1,0); Unabhängigkeit der fünf Formen | **steht nicht.** Nicht begonnen. | – | – |
| 3. Dot §2.1 am Algorithmus: Projektion (1), Ziele (2), dann `sec2_core` | **steht nicht.** Nicht begonnen; braucht 2c, 2d. | – | – |
| 4. u ≤ 1: Astra §6, `sec3_core`, Multiplizität, Schlussrechnung | **steht nicht.** Nicht begonnen. | – | – |
| 5. Endsatz | **steht nicht.** | – | – |

Die Reihenfolge des Auftrags erlaubte, Schritt 4 vorzuziehen. Ich habe es nicht getan: Für Schritt 4 gibt es im Paket noch keinen Annullator F, keinen Raum K = Z^⊥ und keine Paarung mit Z; das wären mehrere neue Module von Grund auf. Schritt 2 setzt dagegen unmittelbar auf `E11Festigkeit` und `E11Elf` auf.

## Zuordnung zu Astra §5.1

| Astras Text | Lean | Beleg |
|---|---|---|
| „Der Raum der Formen j auf W mit Y-Träger nur P ist eindimensional“; „wähle j binär“ | `exists_binary_carrier`: binäres Λ ≠ 0, `CarriedAt M S p (Σ_j Λ_j q_j)`. Binarität: `E11Festigkeit.exists_fixed_carrier` liefert ein Λ über k; das lineare Trägersystem `carrierSys` hat binäre Einträge (`he`) und daher eine Lösung ≠ 0 über F₂ (`exists_ne_zero_of_map` mit `E11RangEins.phi`); deren Bild ist ≠ 0 wegen der Unabhängigkeit der q_j (`E11Bridge.e11_data`) | hergeleitet |
| „T₁ + Pj auf Y nur auf X = 0 getragen“ | `bMap M S p N h f = a·h − X(p)⁻¹·ζ_p·f` mit f = X(ã)·h; `second_par`, dritter Teil (Verschwinden auf jedem Y_q mit N(q) ≠ 0) | hergeleitet |
| „Der Teilraum solcher Abbildungen in D ist höchstens eindimensional, denn er schneidet H trivial nach K35a und Injektivität auf Y“ | `Dker_eq_zero_of_line`; `second_par`, vierter Teil (jedes d ∈ D mit derselben Verschwindung ist μ·`bMap`) | hergeleitet |
| „die genannte Abbildung ist nicht null“ | `second_par`, zweiter Teil (aus `E11Festigkeit.carrier_not_mem_Dker`) | hergeleitet |
| „Er ist konstant“, „feste binäre Abbildungen B₁, B₂“ | fehlt (2c) | – |
| „Ebenso für Y = 0“ | `second_par` mit der zweiten Geraden N | hergeleitet |

## Paket und Bau

- **Modul.** Neu: `erkundung/char2-allgemein/lean/paket-e11-rang-drei/E11Anschluss.lean`, Modul `YangBounds.E11Anschluss`. Es importiert `YangBounds.E11EndtestDrei`, `YangBounds.BinaryFrameBeta` (`paket-m19`) und `YangBounds.M11Rest` (`paket-m11-rest`). Englische Kommentare, Kopfzeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- **Bauliste.** `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt`: ein Kommentarblock und 25 neue Zeilen. 24 davon zeigen auf **unveränderte** Dateien anderer Pakete (`paket-kopplungspreis`: 2, `paket-m19`: 6 einschließlich `BinaryFrameBeta.lean`, `paket-a10`: 4, `paket-m11`: 3, `paket-rahmenbruecke`: 3, `paket-k5-k7`: 2, `paket-k6-k7`: 2, `paket-m11-rest`: 2), die letzte auf `E11Anschluss.lean`. Keine Datei ist kopiert: Die Bauliste nennt Pfade unter `erkundung/`, und `stage` kopiert sie erst im Lauf nach `lean/YangBounds/`. Jede Datei steht damit nur einmal im Repo.
- **Workflow.** Unverändert. `stage` nimmt beliebige Pfade unter `erkundung/` an; der vorhandene Matrixeintrag `paket-e11-rang-drei` erfasst Bauliste und Paketordner. Eine Änderung an einer der fremden Dateien löst den Lauf über den Pfadfilter des Pakets allerdings nicht aus; das betrifft nur das automatische Anstoßen, nicht den Bau.
- Sonst ist nichts geändert: nichts unter `lean/`, nichts in `paket-lemma-f`, kein Workflow, kein vorhandenes Modul.

**Lokaler Lauf wie in Actions** (Lean 4.36.0, Mathlib-Cache aus `lake exe cache get`, Arbeitsverzeichnis `lean/`):

1. `stage`: 49 Dateien, alle `IDENTICAL, kept` oder `COPIED`, kein Konflikt.
2. `lake build $(cat modules.txt)`: Rückgabe 0, „Build completed successfully (18499 jobs).“ `E11Anschluss` baut ohne Warnung in etwa 10 s.
3. `sorry-check`: `SORRY-COUNT|0`, „no warning in the listed modules“.
4. `gen-axioms`, `lake env lean PaketAxioms.lean`: Rückgabe 0.
5. `axiom-report`: `AXIOM-SUMMARY|theorems=2778|nonstandard=0`.

Die kopierten Dateien unter `lean/YangBounds/` und `PaketAxioms.lean` habe ich nach dem Lauf gelöscht. Sie sind nicht im Commit. Ein Lauf in Actions steht aus.

## Achsenliste

Der Achsen-Scan erfasst 257 Einträge des Moduls `YangBounds.E11Anschluss`, Hilfssätze und erzeugte Gleichungen eingeschlossen. Alle sind `STANDARD`: Sie benutzen nur `propext`, `Classical.choice` und `Quot.sound` oder eine Teilmenge davon. Insbesondere:

| Satz | Achsen |
|---|---|
| `YangBounds.A10.eleven_rank_of_noE11AB` | propext, Classical.choice, Quot.sound |
| `YangBounds.A10.eleven_omega_rval_AB` | propext, Classical.choice, Quot.sound |
| `YangBounds.Slope.Binary.noProfile11AB_of_noProfile11` | propext, Classical.choice, Quot.sound |
| `YangBounds.Slope.Binary.frame_gen_binaryAB_of` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11Anschluss.q_path`, `p_path`, `sheared_path`, `carrier_label`, `pair_zero` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11Anschluss.exists_binary_carrier` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11Anschluss.second_par` | propext, Classical.choice, Quot.sound |

Insgesamt hat die Bauliste 2778 Sätze und 0 nichtstandardmäßige. Es gibt kein `sorryAx`, kein `Lean.ofReduceBool` und keine eigenen Axiome.

## Sätze im Wortlaut

Abkürzungen: `ι = algebraMap k (RatFunc k)`, `F = RatFunc k`, `pt = E11Quadrik.bpt F`, `ã = E11Rahmen.aT c S T`; `hβ`, `he` sind die β-Teile von `BinaryFrameAB`:

```lean
(hβ : ∀ (t : Fin r) (Y : Matrix (Fin 2) (Fin m) k),
  alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
(he : ∀ t b j, e t b j * e t b j = e t b j)
```

### Teil A: Reduktion

```lean
def NoProfile11AB (K : Type u) [Field K] (P : ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ) : Prop :=
  ∀ (alg : BilinearAlgorithm (RatFunc K) 3 2 11 54)
    (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 11 54),
    BinaryFrameAB alg → Moves alg M → Scaled M → FiberProp M →
      (v M, g M, d M, e M, hStar M, n M, s M) ≠ P

theorem noProfile11AB_of_noProfile11 {K : Type u} [Field K] {P : ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ}
    (h : NoProfile11 K P) : NoProfile11AB K P

theorem eleven_rank_of_noE11AB
    (hE : Slope.Binary.NoProfile11AB (ZMod 2) Slope.Binary.profileE11) :
    55 ≤ tensorRank (ZMod 2) 3 2 11
```

### Teil B: Pfade

```lean
theorem sheared_path (hα : ∀ t X, alg.alpha t X = ν t * ∑ a, ∑ b, c t a b * (S * X * T) a b)
    (hc : ∀ t a b, c t a b * c t a b = c t a b) (i : Fin 3) (t : Fin r) :
    Slope.shearedA alg i t =
      ι (ν t) * ∑ a, ι (S a i) * lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1) (lab (c t a 0) (c t a 1))

theorem q_path (h2 : (2 : k) = 0) (hT : T.det ≠ 0) (hβ) (he) (hm : Slope.Moves alg M)
    (j : Fin m) (t : Fin r) :
    qVec M j t = (ι T.det)⁻¹ * lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1) (lab (e t 1 j) (e t 0 j))

theorem p_path (hT : T.det ≠ 0) (hβ) (hm : Slope.Moves alg M) (j : Fin m) (t : Fin r) :
    pVec M j t = (ι T.det)⁻¹ * (ι (e t 0 j) * ι (T 1 1) - ι (e t 1 j) * ι (T 1 0))

theorem carrier_label (h2 : (2 : k) = 0) (hT : T.det ≠ 0) (hβ) (he) (hm : Slope.Moves alg M)
    {Λ : Fin m → k} (hΛ : ∀ j, Λ j * Λ j = Λ j) (t : Fin r) :
    ∑ j, ι (Λ j) * qVec M j t = (ι T.det)⁻¹ * lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1)
      (lab (∑ j, Λ j * e t 1 j) (∑ j, Λ j * e t 0 j))

theorem wv_label (hc : ∀ t a b, c t a b * c t a b = c t a b) (a : Fin 3) (t : Fin r) :
    E11Rahmen.wv c T a t = lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1) (lab (c t a 0) (c t a 1))

theorem pair_zero (h2 : (2 : k) = 0) (hT : T.det ≠ 0) (hβ) (he) (hm : Slope.Moves alg M)
    (v : Fin m → RatFunc k) (t : Fin r)
    (hq : ∑ j, v j * qVec M j t = 0) (hp : ∑ j, v j * pVec M j t = 0) :
    ∑ j, v j * ι (e t 1 j) = 0 ∧ ∑ j, v j * ι (e t 0 j) = 0
```

Dabei ist `lfK s₀ s₁ t₀ t₁ l` die binäre Form mit Label `l < 4` in s' = s₀ + X s₁, t' = t₀ + X t₁ (aus `E11EndtestZwei`) und `lab c₀ c₁ = [c₀ ≠ 0] + 2·[c₁ ≠ 0]`.

### Teil C: binärer Träger (Astra §5.1, Abs. 1)

```lean
theorem exists_binary_carrier (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hβ) (he) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, …, Slope.s M) = Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    ∃ p : Fin 7, ∃ Λ : Fin 11 → k, (∀ j, Λ j * Λ j = Λ j) ∧
      (∑ j, ι (Λ j) • qVec M j) ≠ 0 ∧
      E11Festigkeit.CarriedAt M S p (∑ j, ι (Λ j) • qVec M j)
```

### Teil D: Astra §5.1, Abs. 2 ohne Festigkeit

```lean
def bMap (M) (S) (p : Fin 7) (N : Fin 3 → RatFunc k) (h f : Fin 54 → RatFunc k) :
    Fin 3 → Fin 54 → RatFunc k :=
  fun i => aVec M i * h - ((E11Quadrik.Lf N (pt p))⁻¹ * E11Festigkeit.zeta S p i) • f

theorem second_par (hF : E11Rahmen.IsFrame alg c S T ν) (hm) (hs) (hP) (hk) (hu)
    {p : Fin 7} {f : V} (hfJ : f ∈ Jspace M) (hf0 : f ≠ 0)
    (hcar : E11Festigkeit.CarriedAt M S p f) {N : Fin 3 → F}
    (hNp : E11Quadrik.Lf N (pt p) ≠ 0) {h : V} (hh : h ∈ Hᴱ)
    (hf : ∀ t, f t = E11Quadrik.Lf N (fun i => ã i t) * h t) :
    bMap M S p N h f ∈ E11Elf.Dtr M ∧ bMap M S p N h f ≠ 0 ∧
      (∀ q, E11Quadrik.Lf N (pt q) ≠ 0 → ∀ t ∈ E11Festigkeit.Ys M S q, ∀ i,
        bMap M S p N h f i t = 0) ∧
      ∀ d ∈ E11Elf.Dtr M,
        (∀ q, E11Quadrik.Lf N (pt q) ≠ 0 → ∀ t ∈ E11Festigkeit.Ys M S q, ∀ i, d i t = 0) →
          ∃ μ : F, d = μ • bMap M S p N h f
```

### Hilfssätze

`bin_cases`, `lab`, `lab_lt`, `lfK_apply`, `lfK_lab`, `alpha_unit`, `beta_unit`, `q_path'`, `sum_q_path`, `sum_bin`, `st_indep` (s', t' unabhängig über k), `carrierSys`, `carrierSys_map`, `carrierSys_mulVec`, `aH_mem_Dker`, `Lf_aT_on_Ys`, `Dker_eq_zero_of_line`; in Teil A die privaten Kopien `rb_rest_arith'`, `rb_rest_list'`. Hergeleitet.

## Nächster Schritt

In dieser Reihenfolge:

1. **Festigkeit von B (Schritt 2c).** Ziel: zu `second_par` ein binäres Γ : Fin 3 → Fin 11 → k und μ ≠ 0 mit `bMap M S p N h f = μ • d⁰`, d⁰_i = Σ_a ι(S_{ai}) • Σ_j ι(Γ_{aj}) • qVec M j. Weg:
   - Das Verschwinden von d⁰ auf Y_q (N(q) ≠ 0) und die Bedingung d⁰ ∈ D auf Y_q mit N(q) = 0 (Kreuzprodukt mit dem Punkt, `E11Festigkeit.eq_smul_of_crs3`) als lineares System `fixMat` in Γ schreiben; seine Einträge sind e_t(b,j), S, und die binären Punktkoordinaten, also binär.
   - Eine Lösung über F gibt `bMap` selbst: Ihre Komponenten liegen in J (`BinaryLemmaF.exists_jv`, `Jspace` als Spann der q_j), also bMap_i = Σ_j y_{ij} q_j mit y über F. `pair_zero` überführt das Verschwinden von Σ v q_M und Σ v p_M an einer Stelle in das Verschwinden der beiden binären Zeilensummen; `E11Festigkeit.pi_zero_of_zero` liefert das Verschwinden von p dort.
   - Dann wie in Teil C über `exists_ne_zero_of_map (E11RangEins.phi h2)` und `E11RangEins.bpt_map` eine binäre Lösung Γ ≠ 0; d⁰ ∈ D über `E11Elf.mem_Dtr_iff`, `E11Festigkeit.Ys_cover`, `E11Festigkeit.a_on_Ys`, `E11Quadrik.aT_on_Yc`; d⁰ ≠ 0 über die Unabhängigkeit der q_j; Schluss mit dem vierten Teil von `second_par`.
2. **Koordinaten (2d).** Aus `E11RangEins.exists_normal_form` C = (0,0,1), P = (1,1,0) und die beiden Geraden X = 0, Y = 0 als N; die erste bzw. zweite Koordinate von B₁ bzw. B₂ ist null. Unabhängigkeit der fünf Formen j, B₁₂, B₁₃, B₂₁, B₂₃ über die drei Prüforte (P, X = 0 außerhalb C, Y = 0 außerhalb C).
3. **Dot §2.1 (Schritt 3).** An jeder Ω-Stelle mit `carrier_label`, `wv_label` und Schritt 1 die Gleichungen (3) in Labelform, also `h1`, `h2` von `sec2_core`; Projektion (1) als lineare Abbildung; Ziele (2) im Bild der Ω-Produkte. Das schließt u = 2.
4. **u ≤ 1 (Schritt 4)** wie im Bericht `opus-lean-e11-endtests.md`, „Nächster Schritt“, Punkte 4–5.
5. **Endsatz.** `NoProfile11AB (ZMod 2) profileE11` aus u = 2 und u ≤ 1, dann `eleven_rank_of_noE11AB`.

## Technisches

- `BinaryFrameAB` liefert dieselben Daten wie `IsFrame` plus `hβ`, `he`. Ein Umbau der vorhandenen E₁₁-Module ist deshalb nicht nötig.
- Die Inverse von T: `Matrix.inv_def`, `Matrix.adjugate_fin_two`, `Ring.inverse_eq_inv'`, dann `field_simp` und `linear_combination … * h2'` mit h2' : (2 : RatFunc k) = 0.
- `if_true` ist veraltet; `ite_true` geht.
- `*ᵥ` braucht `open scoped Matrix`.
- `k[X]` ist ohne `open Polynomial` keine Schreibweise; `Polynomial k` geht.
- Lean 4.36.0 direkt aus dem Release-Archiv (zstd über `zstandard`), ohne elan, weil `release.lean-lang.org` gesperrt ist.

## Dateien

- `erkundung/char2-allgemein/opus-lean-e11-anschluss.md` (dieser Bericht)
- `erkundung/char2-allgemein/lean/paket-e11-rang-drei/E11Anschluss.lean`
- `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt` (geändert)
- `versuche/V-E11I-LEAN-e11-anschluss.md`

# Teil 2: Was sich ergibt

1. **Vermutet:** Die β-Lücke aus #2004 war keine mathematische, sondern eine der Buchführung. Mit `BinaryFrameAB` sind die rechten Pfade an allen Stellen binäre Formen in s', t', bis auf die Vertauschung der Zeilen und den gemeinsamen Faktor (det T)⁻¹. Der Faktor ist für alle Stellen gleich und lässt sich in Dots f, g aufnehmen; die Vertauschung ist eine Umbenennung der Labels. Für `sec2_core` sollte daher keine weitere Rahmenerweiterung nötig sein.
2. **Vermutet:** Die Festigkeit von B₁, B₂ (Schritt 2c) ist der letzte Baustein von Astra §5.1, der noch Lineare Algebra über zwei Körpern braucht. Mit `second_par` ist sie auf ein binäres lineares System und dessen Lösbarkeit über F₂ zurückgeführt, nach demselben Muster wie `exists_binary_carrier`. Der Aufwand liegt vermutlich bei ein bis zwei Rechenblöcken.
3. **Vermutet:** Der Zweig u ≤ 1 ist der größere offene Teil. Für ihn fehlen im Paket der Annullator F, der Raum K = Z^⊥ und die Paarung mit Z vollständig; `sec3_core` steht zwar, aber zwischen Algorithmus und rohen Rahmen liegt noch Astras ganzer §6.
