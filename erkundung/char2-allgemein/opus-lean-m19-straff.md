Außerhalb der Stufen, ungeprüft, kein Status.

# R_F₂(⟨3,2,19⟩) ≥ 94 in Lean: die straffe Lage, Bausteine 1, 2 und 4 (generisch)

- **Autor:** Claude Code (Opus).
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-m19-straff.md`, Auftragsnummer `opus-lean-m19-straff`.
- **Lesestand:** `main` bei `492d74d` (Merge von #2001). Das ist der erste Commit auf `main` mit der Auftragsdatei; sie kam mit `3f5f1e4`. Gearbeitet habe ich an `492d74d`. Vor dem Bericht stand `origin/main` unverändert bei `492d74d`.
- **Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Sechs Rechenblöcke, jeder unter 30 Minuten:
  1. Toolchain und Mathlib-Cache;
  2. Bau des vorhandenen Pakets `paket-m19` in einer Arbeitskopie;
  3. `BinaryTightM19` und `BinaryFrameBeta`;
  4. `BinaryPointKernels`, erster Teil (ℓ-Auswertung, Fano-Punkte, Interpolation);
  5. `BinaryPointKernels`, zweiter Teil (Direktheit, kubische Zeile, Summe);
  6. der nachgestellte Workflow-Lauf.
- **Belegarten:**
  - *hergeleitet*: eigener Beweis, in Lean ausgeführt, oder eigene Rechnung in Prosa (dann ausdrücklich „nicht in Lean“);
  - *nachgerechnet*: eine fremde Herleitung (Dot), die ich in Lean nachgebaut habe;
  - *übernommen (Fundstelle)*: ein Lean-Satz des Hauptbaums, von `paket-lemma-f`, `paket-kopplungspreis` oder aus #1997, den ich benutze und nicht neu geprüft habe.
  - Alle Aussagen unten sind behauptet. Geprüft ist nichts. Der Lauf in GitHub Actions startet mit dem Pull Request.
- **Gelesen:**
  - `CLAUDE.md`, der Auftrag, die Liste unter `versuche/` mit `V-M19-LEAN-m19.md` und `V-KP-LEAN-kopplungspreis.md`. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Der Auftrag liegt außerhalb der Stufen und nennt nur einzelne Regeln.
  - Prosa: `opus-lean-m19.md` (ganz), `chatgpt-m19-f2-kopplungspreis-abschluss.md` (ganz), `opus-gegenlesung-m19-abschluss.md` (ganz), `chatgpt-f2-kopplungspreis-44-9.md` §§0–5, `moonshots/3213-fanokern/chatgpt-3213-modulprofil-13-5-ausschluss.md` §2.
  - Zur Gegenlesung #1998: `moonshots/claude/opus-gegenlesung-fable-randtyp.md`, Teil 1 §0–1 und Teil 2.
  - Lean: das Paket `paket-m19` und Teile von `paket-lemma-f` und `paket-kopplungspreis`. Dazu Ausschnitte des Hauptbaums: `SlopeFrame.lean` (`Moves`), `SlopeDimensions.lean`, `SlopeErrorSpace.lean` (`g`, `d`, `P`, `syzygy_dimension`), `SlopePairSpace.lean` (`USp`, `uS`, `qOm`, `uS_add_nu_le`, `qOm_le`), `SlopeQuadratic.lean` (`quadraticEval`, `HP2`, `a_mul_H_mem_J`), `SlopeFiberK52.lean` (`HP2_le_S`), `K327Defs.lean` (`Om`, `Yset`, `KOn`, `Kpp`, `J30`, `Theta`, `scaleAlg`), `FamBrent.lean` (`decomp_gen`), `YangN3Teil2.lean` (`changeBasis`).

# Teil 1

## 0. Kurzantwort

1. **Der Endsatz `94 ≤ tensorRank (ZMod 2) 3 2 19` steht nicht.** Es fehlen der binäre Abstieg (Baustein 3), der binäre Teil der Punktkerne und die augmentierten Zeilen (Baustein 5). §4 nennt den nächsten Schritt.
2. **Verschlankung (§1):**
   - (a) Eine reine Dimensionszeile schließt (2, 0, 0, 0, 3, 6) nicht aus. Die Zeile aus HP₃ ⊆ SP₁ gibt dort Gleichheit statt Widerspruch. Sie erzwingt aber H = ⊕_P H_P⁰, also Σ_P dim H_P⁰ = 6. Das ist neu und steht in Lean.
   - (b) Umgehen lässt sich die β-Erweiterung nicht, sie ist aber klein. Gebaut.
   - (c) `image_rank_six` braucht die binären Quadriken Q_ν und damit den vollen Abstieg. Ohne Abstieg lassen sich nur die generischen Vorbedingungen bauen; das ist geschehen.
3. **Bausteine:**

| Baustein | Ergebnis | Modul | Belegart |
|---|---|---|---|
| 1. Dimensionsanschluss | **steht** | `BinaryTightM19.lean` | nachgerechnet (Dot §2.1), Lean-Eingänge übernommen |
| 2. β-Erweiterung von `BinaryFrame` | **steht** | `BinaryFrameBeta.lean` | hergeleitet |
| 4. Punktkerne | **steht teilweise:** generischer Teil (Direktheit, Σ dim H_P⁰ = n). Der binäre Teil (K_P, `LocalImage`) hängt am Abstieg und steht nicht. | `BinaryPointKernels.lean` | Direktheit nachgerechnet (Dot §2.1), Summe hergeleitet |
| 3. binärer Abstieg | **steht nicht**, nicht begonnen | – | – |
| 5. augmentierte Zeilen | **steht nicht**; vorhanden ist nur `image_rank_six` aus #1997 | – | – |

4. **Achsen:** Der nachgestellte Workflow-Lauf meldet 407 Sätze in 13 Modulen, keiner mit einem Axiom außer `propext`, `Classical.choice` und `Quot.sound`. Auf die drei neuen Module entfallen 40, 32 und 59 Einträge, mitgezählt die von Lean erzeugten Hilfssätze (`eq_1`, `_proof_…`).

## 1. Die Verschlankungsprüfung

### (a) Schließt eine reine Dimensionszeile das straffe Profil aus? Nein.

**Die Zeile HP₃ ⊆ SP₁ auf Y (hergeleitet, in Lean als `sum_point_kernels_ge`).**
- Auf Y ist ℓ(t) = μ_t·P_t mit μ_t ≠ 0 und einem Fano-Punkt P_t (aus `FrobY`, übernommen).
- Für jeden Punkt P gibt es eine homogene Kubik δ_P mit δ_P(P′) = [P′ = P] an allen sieben Punkten. Für h ∈ H ist δ_P(ℓ)·h = μ_t³·[P_t = P]·h(t) auf Y, und δ_P(ℓ)·h liegt in HP₃ ⊆ K″.
- Die Abbildung (h_P)_P ↦ Σ_P δ_P(ℓ)·h_P von H⁷ nach K″, eingeschränkt auf Y, hat einen Kern in Π_P H_P⁰. Ihr Bild liegt in K″|_Y.
- Im straffen Fall ist K″ = S ⊕ F^Ω (Baustein 1), also K″|_Y = S|_Y mit Dimension ≤ dim S.
- Ergebnis: 7n ≤ Σ_P dim H_P⁰ + dim S.

**Zusammen mit der Direktheit (Dot §2.1, in Lean als `point_kernels_direct`):** Σ_P dim H_P⁰ ≤ n. Also 6n ≤ dim S. Im straffen Fall gilt dort Gleichheit (6·6 = 36). Die Zeile gibt keinen Widerspruch. Sie erzwingt aber:
- Σ_P dim H_P⁰ = n = 6;
- (h_P) ↦ Σ_P h_P ist ein Isomorphismus Π_P H_P⁰ → H, also H = ⊕_P H_P⁰ (`point_kernels_tight`).

Bisher hieß es, die Punktkerne seien direkt, über ihre Dimensionen sei nichts bekannt (Dot §2.2: „keine Mindestzahl … wird benötigt“; Gegenlesung 1.3). Für die generischen Kerne ist die Summe jetzt festgelegt. Für die binären K_P folgt daraus nichts, denn K_P ⊗ F ⊆ H_P⁰ kann echt sein.

**Die Zeile aus h* (hergeleitet, nicht in Lean).**
- h* = ρ − 3n + s = 21 − 18 + 0 = 3 misst den Teil von J³₀, den die Koszul-Bilder Δ(H³) nicht erreichen.
- Nach Dot §2.3 spannen die 18 Koszul-Erzeuger und die drei τ-Lifts J³₀ auf. Die drei τ-Lifts sind genau dieser Rest. Mit J = HP₁ ⊕ Fτ (Baustein 1) ist das stimmig.
- Ich sehe keine weitere Zeile aus h*.

**Warum eine reine Dimensionszeile wohl nicht reicht (vermutet).**
- Der Widerspruch ist 20 < 21. Er hängt daran, in welchem der sieben W_P jede Koordinate liegt, und an den binären η an den Ω-Stellen.
- Das Bildmodell erreicht Rang 20 bei j = 6 tatsächlich (Dots Tafel; Nachbau in `opus-gegenlesung-m19-abschluss.md` 1.5).
- Eine Zeile, die die Geradenstruktur nicht sieht, kann diesen Abstand von eins nicht treffen. Damit bleiben die Bausteine 3 bis 5 nötig.

### (b) Lässt sich die β-Erweiterung umgehen? Nein, aber sie ist klein.

- Der Rahmen ist `scaleAlg (changeBasis A S T)`. Seine β-Formen sind `A.beta t (T⁻¹ * Y)` (`changeBasis`, übernommen).
- Über `ZMod 2` sind die β-Koeffizienten von A binär (`binaryCoeffsBeta_zmod_two`, hergeleitet). Im Rahmen sind sie es nicht mehr, weil T generisch ist.
- Der Abstieg braucht die rechten Pfadabbildungen R_t in der Originalbasis. Das Prädikat muss sie also mit demselben T festhalten. Ein Weg ohne Prädikat müsste dieselbe Information anders mitführen; kürzer wird es dadurch nicht.
- Gebaut habe ich `BinaryFrameAB`. Es ist `BinaryFrame` mit β_t(Y) = Σ e_t(b,j)·(T⁻¹Y)_{bj} und binärem e. Dazu kommt die Rahmenbrücke bis `tight_m19_AB`.
- `paket-lemma-f` bleibt unverändert. Deshalb wiederhole ich die Beweise von `frame_gen_binary`, `binary_moving_frame`, `binary_profile` und `profile_m19` mit einer Komponente mehr. `profile_arith` ist privat und steht als Kopie `profile_arith'` im neuen Modul.

### (c) Braucht `image_rank_six` den vollen Abstieg? Ja.

- `LocalImage` spricht über Wertetabellen binärer Vektorquadriken V3 → V3. `E v N` spricht über binäre Koeffizienten η ∈ F₂^j.
- Beides gibt es erst nach dem Abstieg: die binäre Basis B_ν von 𝓜, die binären Q_ν als Lösung des Systems (1) in 13.5 §2 und die binären η_t(B) an den Ω-Stellen.
- Die Punktkerne in generischer Form (H_P⁰ über F) liefern keine binären Quadriken. Sie sind nur die Vorbedingung dafür, dass die binären K_P direkt summieren (K_P ⊗ F ⊆ H_P⁰).
- Ohne Abstieg lassen sich also genau diese Vorbedingungen bauen. Das habe ich getan (Baustein 4, generischer Teil).

## 2. Die Bausteine in Lean

Namensraum `YangBounds.Slope.Binary`, Verzeichnis `erkundung/char2-allgemein/lean/paket-m19/`. `S` ist `subP1 M (Jspace M)`, `H` ist `S8.f0N M`.

### 2.1 Baustein 1: `BinaryTightM19.lean` (nachgerechnet nach Dot §2.1)

```lean
theorem tight_quadratic (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M) (hd : d M = 0)
    (hTwo : (2 : F) = 0) (hw : FrobWitness M) (hS : (finrank F S : ℤ) = 6 * n M) :
    HP2 M = S ∧ Function.Injective (quadraticEval M (S8.f0N M).subtype)

theorem tight_linear ... :
    Function.Injective (linEval (M := M)) ∧ (finrank F (subP1 M H) : ℤ) = 3 * n M ∧
      subP1 M H ≤ Jspace M ∧ (finrank F (Jspace M) : ℤ) - finrank F (subP1 M H) = m - 3 * n M

theorem tight_omega (hm : Moves alg M) (hs : Scaled M) (hg : g M = 0) (hd : d M = 0) :
    (Om M).card = finrank F (J30 M) ∧ (Om M).card + finrank F S = 3 * m ∧
      (J30 M).map (Theta M) = KOn (Om M) ∧ Disjoint S (KOn (Om M)) ∧
      Kpp M = S ⊔ KOn (Om M)
```

- `six_n_le_HP2` ist das Budget aus dem Beweis von `six_n_le_S` (übernommen, `paket-lemma-f`), vor dem Schritt HP₂ ⊆ S. Mit dim (H ⊗ P₂) = 6n und dim S = 6n folgen HP₂ = S und die Injektivität.
- `linEval` ist x ↦ x₀ + a₁x₁ + a₂x₂, also die quadratische Auswertung von (x₀, x₁, x₂, 0, 0, 0). Daraus folgen Injektivität und dim HP₁ = 3n. HP₁ ⊆ J kommt aus `a_mul_H_mem_J` (übernommen).
- In `tight_omega`:
  - q = 0 aus `qOm_le` gibt F^Ω ⊆ K″;
  - u_S = 0 aus `uS_add_nu_le` gibt S ∩ F^Ω = 0;
  - Θ ist auf J³₀ injektiv mit Bild in F^Ω (`decomp_gen`, übernommen; c₁ = c₂ = 0 außerhalb Ω aus `scaled_basics_gen`);
  - mit dim K″ = dim S + dim J³₀ (d = g = 0) folgt |Ω| = dim J³₀.
- `tight_m19`: Für jedes binäre Verfahren der Länge ≤ 93 gibt es den Rahmen aus `profile_m19` (übernommen, #1997), und zusätzlich gilt:
  - HP₂ = S, quadratische und lineare Auswertung injektiv;
  - dim HP₁ = 18, HP₁ ⊆ J, dim J = 19;
  - |Ω| = dim J³₀ = 21, |Y| = 72;
  - Θ(J³₀) = F^Ω, S ∩ F^Ω = 0 und K″ = S ⊔ F^Ω.

Nicht in Lean steht der kubische Kern der Dimension 3 mit den Kreuzkubiken X_iQ_j + X_jQ_i (Dot §2.1, zweiter Absatz). Nach der Gegenlesung 1.2 trägt er den Ausschluss nicht, deshalb habe ich ihn ausgelassen.

### 2.2 Baustein 2: `BinaryFrameBeta.lean` (hergeleitet)

```lean
def BinaryFrameAB (alg : BilinearAlgorithm k 3 2 m r) : Prop :=
  ∃ (c : Fin r → Fin 3 → Fin 2 → k) (S : Matrix (Fin 3) (Fin 3) k)
    (T : Matrix (Fin 2) (Fin 2) k) (ν : Fin r → k) (e : Fin r → Fin 2 → Fin m → k),
    (∀ t a b, c t a b * c t a b = c t a b) ∧ S.det ≠ 0 ∧ T.det ≠ 0 ∧
      (∀ t X, alg.alpha t X = ν t * ∑ a, ∑ b, c t a b * (S * X * T) a b) ∧
      (∀ t b j, e t b j * e t b j = e t b j) ∧
      ∀ t Y, alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j

theorem tight_m19_AB {r : ℕ} (hr : r ≤ 93) (alg0 : BilinearAlgorithm (ZMod 2) 3 2 19 r) :
    ∃ alg M, BinaryFrameAB alg ∧ Moves alg M ∧ ... -- alle Aussagen von tight_m19
```

- `BinaryCoeffsBeta` mit `_zmod_two`, `_baseChange` und `_removeZeroAlpha`, wie für α in `paket-lemma-f`.
- `binaryFrameAB_scaleAlg_changeBasis` ist `binaryFrame_scaleAlg_changeBasis` (übernommen) zuzüglich der β-Seite; `form_expand_beta` zerlegt eine Linearform auf 2 × m-Matrizen.
- `BinaryFrameAB.binaryFrame` vergisst die β-Seite. So gelten alle Sätze über `BinaryFrame` weiter.

### 2.3 Baustein 4, generischer Teil: `BinaryPointKernels.lean`

Rahmen: ein skaliertes Verfahren M über einem Körper K, ein invertierbares C mit `FrobY M C` (aus `frobY_of_moves`, übernommen), ℓ = C·a. Die Fano-Punkte sind `Fin 7` mit Booleschen Trägern (`pts`). `Ypt P` sind die Stellen außerhalb Ω mit Punkt P, `HP0 P = {h ∈ H : h = 0 auf Ypt P}` ist H_P⁰.

```lean
theorem range_quadEvalL (hs : Scaled M) (hC : C.det ≠ 0) :
    LinearMap.range (quadEvalL M C) = HP2 M

theorem point_kernels_direct (hs : Scaled M) (hC : C.det ≠ 0) (hY : FrobY M C)
    (hTwo : (2 : K) = 0) (hinj : Function.Injective (quadEvalL M C))
    (hdisj : Disjoint (HP2 M) (KOn (Om M)))
    (h : Fin 7 → H) (hker : ∀ P, (h P : V) ∈ HP0 M C P) (hsum : ∑ P, (h P : V) = 0) :
    h = 0

theorem sum_point_kernels_ge (hs : Scaled M) (hC : C.det ≠ 0) (hY : FrobY M C)
    (hTwo : (2 : K) = 0) (hKpp : Kpp M = subP1 M (Jspace M) ⊔ KOn (Om M)) :
    7 * finrank K H ≤ ∑ P, finrank K (HP0 M C P) + finrank K (subP1 M (Jspace M))

theorem point_kernels_m19 {r : ℕ} (hr : r ≤ 93) (alg0 : BilinearAlgorithm (ZMod 2) 3 2 19 r) :
    ∃ alg M C, BinaryFrameAB alg ∧ Moves alg M ∧ Scaled M ∧ n M = 6 ∧ C.det ≠ 0 ∧
      FrobY M C ∧ Function.Injective (quadEvalL M C) ∧
      ∑ P, finrank _ (HP0 M C P) = 6 ∧
      Function.Injective (sumMap M C) ∧ LinearMap.range (sumMap M C) = S8.f0N M
```

- **ℓ-Auswertung.** `quadEvalL` ist die quadratische Auswertung in ℓ. Ihr Bild ist HP₂ (`range_quadEvalL`): Die Monome in ℓ und in a gehen mit C und C⁻¹ ineinander über. Bei dim HP₂ = 6n ist sie injektiv (`quadEvalL_injective`). So rechnet man an binären Punkten, ohne Sym²(C) zu invertieren.
- **Punkte.** `ell_off_Omega`: Außerhalb Ω ist ℓ(t) = μ_t·P_t mit μ_t ≠ 0, aus `FrobY` und a₀ = 1.
- **Direktheit** (nachgerechnet nach Dot §2.1, letzter Absatz; Gegenlesung 1.2, Schritt 5):
  - `interp` baut aus einer Paritätsfamilie (h_P) die Quadrik mit Wert h_P am Punkt P (`interp_value`, sieben Fälle in Charakteristik 2).
  - Ihre ℓ-Auswertung verschwindet auf Y, liegt also in HP₂ ∩ F^Ω = 0.
  - Mit der Injektivität sind alle h_P null.
- **Kubische Zeile** (hergeleitet; §1 (a)):
  - `cubW Q` ist das homogenisierte Monom zum Träger von Q, δ_P = Σ_{Q ⊇ P} m_Q.
  - `moebius_parity` (mit `decide`) zeigt Σ_{P ⊆ Q ⊆ P′} 1 ≡ [P = P′] mod 2.
  - `cubPsi_mem_Kpp` zeigt δ_P(ℓ)·h ∈ K″, über H → J → S → K″ (übernommen: `a_mul_H_mem_J`, `syzygy_dimension`).
  - Rangsatz für die Einschränkung auf Y.
- **Straffe Lage** (`point_kernels_tight`): Aus beiden folgt Σ_P dim H_P⁰ = n. Die Summenabbildung ist injektiv mit Bild H.

## 3. Build

**Lokal, Lean 4.36.0, Mathlib wie `lean/lake-manifest.json`.** Die Workflow-Schritte habe ich mit `.github/scripts/erkundung_pakete.py` nachgestellt:
- `stage` in einer frischen Kopie des Arbeitsbaums: alle 13 Dateien `COPIED`.
- `lake build` der 13 Module: `Build completed successfully (18415 jobs)`.
- `sorry-check`: `SORRY-COUNT|0`.
- `gen-axioms`, `axiom-report`: `AXIOM-SUMMARY|theorems=407|nonstandard=0`.
- Keine Warnung aus den drei neuen Modulen.

**Geändert:**
- neu: `BinaryTightM19.lean`, `BinaryFrameBeta.lean`, `BinaryPointKernels.lean` in `paket-m19/`;
- drei Zeilen und zwei Kommentarzeilen in `paket-m19-module.txt`.

Der Workflow, `lean/` und die übrigen Pakete sind unverändert, ebenso die fünf Module aus #1997.

| Datei | sha256 |
|---|---|
| `BinaryTightM19.lean` | `b93e3b729e345e32b6f34e0d2e1e8536591490c766449a78e0d6634234697043` |
| `BinaryFrameBeta.lean` | `a847c88e308802160174ccfd24f7a9ff52fc5d2ae6d1112edd36727242288844` |
| `BinaryPointKernels.lean` | `125496e3b998847246f5080738e746cc89c997b8c6e0b799ae8adcb28608142b` |
| `paket-m19-module.txt` | `decfa1a44e5f1eb2d1e6274ac7d72ecc16ccbef79bb051b9ee540665da135d2e` |

Maßgeblich ist der Lauf in Actions (Protokoll §5.1.4).

## 4. Was fehlt, und der nächste Schritt genau

Der Endsatz folgt wie in `opus-lean-m19.md` §6 aus `no_tight_m19`. Für `no_tight_m19` fehlen noch:

**Baustein 3, binärer Abstieg (nächster Schritt).** Ein neues Modul `BinaryDescentM19.lean` über `ZMod 2`, mit dem Rahmen aus `tight_m19_AB` oder `point_kernels_m19`. Die Bezeichnungen folgen 13.5 §2.
1. Aus `BinaryFrameAB` die binären Pfadabbildungen L_t (aus c_t, mit S) und R_t (aus e_t, mit T⁻¹ und der Vertauschung der inneren Richtungen) als Matrizen über `ZMod 2` lesen.
2. 𝓜 ⊆ (Fin 3 → Fin 19 → ZMod 2) als F₂-Untermodul definieren:
   - an Ω: B R_t(x) = η_t(B)·L_t(x);
   - an Y: B R_t(x) = P_t·ρ_t(B)(x).
3. Die Abbildung B ↦ h_B ∈ H definieren und zeigen, dass 𝓜 ⊗ F → H bijektiv ist.
   - Injektiv: über die Injektivität von q (`Fam3.jL_injective`).
   - Surjektiv: das ist der eigentliche Abstieg. Die H definierenden Bedingungen sind in den Koordinaten von B Polynomidentitäten mit binären Koeffizienten.
   - Ergebnis: dim_{F₂} 𝓜 = 6.
4. Das zweite System (1) mit Unbekannten (y, Q_ν) über F₂ definieren und zeigen, dass es über F zu J isomorph ist.
   - Die Eichungen Q_ν = Xℓ_ν entsprechen HP₁; Dimensionen 18 und 19 stehen schon (`tight_linear`).
   - Einen binären Vertreter außerhalb der Eichung wählen.
5. **Binärer Teil von Baustein 4:**
   - K_P = {B ∈ 𝓜 : ρ_t(B) = 0 auf Y_P}. Es gilt K_P ⊗ F ⊆ `HP0 P`, also summieren die K_P direkt (`point_kernels_direct`).
   - Die Y-Zeile von (1), gekreuzt mit P, gibt in einer angepassten Basis `LocalImage` für die Wertetabellen der Q_ν. `wall_unique` folgt aus dim 𝓜 = 6.

**Baustein 5, augmentierte Zeilen.**
- Die 21 Ω-Zeilen (N ⊗ η_t ; bℓ(a) + bil(Q^η)(b,a)) liegen in der Prüfzeilenmenge.
- Θ ist injektiv auf J³₀ und Θ(J³₀) = F^Ω (`tight_omega`). Deshalb verlangen sie Rang 21.
- Die Bildreduktion „+3(6 − j)“ und die Schranke ∑_N dim E_N ≥ Zeilenrang je Gerade fehlen noch. Mit `image_rank_six` ergibt das ≤ 20, also den Widerspruch.

Einen mathematischen Grund, warum 3 bis 5 nicht gehen sollten, habe ich nicht gesehen. Der Umfang bleibt groß; nach meiner Schätzung ist 3 weiterhin mindestens so groß wie das Paket aus #1997.

# Teil 2: Was sich ergibt

Alle drei Punkte sind **vermutet**.

1. **H = ⊕_P H_P⁰ könnte den endlichen Test verkleinern.**
   - In der straffen Lage ist die Summe der generischen Punktkerne jetzt festgelegt (Lean, `point_kernels_tight`).
   - Wenn im Abstieg zusätzlich K_P ⊗ F = H_P⁰ gilt (die binären Kerne füllen die generischen), dann ist Σ_P dim K_P = 6. Es gäbe dann keine Komplementkoordinate, also keine Wand, und j = 6 mit lauter lokalen Koordinaten.
   - `wall`, `wall_unique` und der Fall W₀ ⊆ B fielen in Baustein 5 weg. `image_rank_le` würde nur mit w = 0 gebraucht.
   - Ob K_P ⊗ F = H_P⁰ gilt, habe ich nicht geprüft. Generische Lösungen der Y-Bedingung können echt größer sein als die simultanen binären Kerne.
2. **Der Abstieg könnte kleiner sein als geschätzt.**
   - Sein Kern ist: „Der F-Lösungsraum eines linearen Systems mit F₂-Koeffizienten hat eine F₂-Basis“, also die Invarianz des Rangs unter Körpererweiterung. Einen fertigen Satz dazu habe ich in `Mathlib/LinearAlgebra/Matrix/Rank.lean` nicht gefunden. Er ließe sich über reduzierte Zeilenstufenform oder einen nichtverschwindenden Minor herleiten; ich habe nicht weiter gesucht.
   - Gelingt es, H und das System (1) direkt als solche Lösungsräume zu schreiben, schrumpft Baustein 3 auf Buchführung über die Koordinaten von B und die Polynomidentitäten in X.
3. **Die kubische Zeile gibt für andere straffe Lagen dasselbe.** Jede Lage mit d = 0, S ∩ F^Ω = 0 und dim S = 6n hat H = ⊕_P H_P⁰. Mit `point_kernels_tight` liegt das allgemein vor, nicht nur für m = 19. Die nächste straffe Breite ist m = 38 (`opus-gegenlesung-m19-abschluss.md` Teil 2, Punkt 1).

Außerhalb der Stufen, ungeprüft, kein Status.
