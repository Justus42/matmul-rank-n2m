Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-kubik: Teil (c) des Kubikbudgets, u ≤ 2 und der Gleichheitsfall k = 10 in Lean

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-kubik`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-kubik.md`.
- **Lesestand:** `3003149` (Merge von Pull Request #1877). Das ist der erste Commit auf der Erstelternlinie von `main`, der den Auftrag enthält. Hinzugefügt wurde er in `f3d5b05`.
- **Verbrauch:** sechs Rechenblöcke, jeder unter dreißig Minuten:
  1. Werkzeugkette (Lean 4.36.0 aus dem GitHub-Release, `elan toolchain link`) und Mathlib-Cache;
  2. Bau der Kette von `paket-e11-bruecke` samt gebrauchter Hauptbaum-Module;
  3. `E11Kubik` mit mehreren Übersetzungsläufen;
  4. Fehlersuche an `part_c` (Zeitüberschreitung bei der Instanzsuche), dazu `e11_k10_sharp`;
  5. Paketlauf wie in Actions mit `sorry`-Prüfung und Achsen-Scan;
  6. Kontrolllauf nach einer Änderung am Modulkommentar.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:** *hergeleitet* (von mir, in Lean oder von Hand), *nachgerechnet* (reine Arithmetik in Lean mit `omega`), *übernommen* (aus der genannten Quelle, nicht neu hergeleitet). Alle Lean-Sätze unten sind hergeleitet und bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Kurzfassung

Ein neues Paket `paket-e11-kubik` mit einem Modul `E11Kubik.lean`. Es baut über die Bauliste die elf unveränderten Dateien von `paket-e11-bruecke` mit (dort neun aus älteren Paketen, zwei aus `paket-e11-bruecke`).

Erreicht (hergeleitet, in Lean):

1. **Teil (c)** (`part_c`). Für binäre Koeffizienten (`∀ x : k, x * x = x`, also k = F₂) gilt im E₁₁-Rahmen
   dim HP₂ + 12 ≤ dim HP₃ + u, mit u = `uDim M` = dim(K′ ∩ F^Ω) = dim(S ∩ F^Ω).
   Das ist Astras dim HP₃ ≥ L − u + 12.
2. **u ≤ 2** (`u_le_two`), ohne binäre Voraussetzung, aus zwei Hauptbaum-Sätzen.
3. **Die zwei Fälle** (`e11_cases`, über F₂ `e11_cases_F2`): (k, L) = (11, 21) oder (k, L, u) = (10, 18, 2).
4. **Astra §3, erster Absatz** (`e11_k10_sharp`): Im Fall (10, 18, 2) gilt überall Gleichheit: dim HP₃ = 28, HP₂ ∩ F^Ω = U (also U ⊆ HP₂), HP₃ ∩ F^Ω = λ⁻¹Z₄, (HP₂)_Y = (HP₃)_Y mit Dimension 16.

Nicht erreicht: der Rest von §3 (Ausschluss k = 10), §§4–6 über den ersten Absatz von §4 hinaus (der steht schon als `e11_frame_k11`), ChatGPTs vier Schritte. Der nächste Abschnitt ist unten genau benannt.

## Paket und Bau

Paket `erkundung/char2-allgemein/lean/paket-e11-kubik/`, Modulliste `erkundung/char2-allgemein/lean/paket-e11-kubik-module.txt`.

| Modul | Inhalt | importiert | Zeilen |
|---|---|---|---:|
| `E11Kubik.lean` | Zählung über eine Einschränkung, binäre Normalenidentität im bewegten Rahmen, Normalenabbildung und Z₄, Teil (c), u ≤ 2, die zwei Fälle, Gleichheitsfall k = 10 | `YangBounds.E11Bridge`, `YangBounds.SlopeSixteen`, `YangBounds.SlopePairSpace` | 399 |

Die Bauliste nennt zwölf Dateien. Elf davon sind unveränderte Dateien vorhandener Pakete:
- `paket-e11`: `MovingSpaces`, `MovingFormal`, `MovingBudget`;
- `paket-lemma-f`: `BinaryLemmaF`, `BinaryFrameBridge`, `BinaryZeroD`;
- `paket-kubik`: `BinaryKubik`;
- `paket-f2-rest`: `BinaryRestProfiles`;
- `paket-m11`: `M11Reduce`;
- `paket-e11-bruecke`: `E11Cubic`, `E11Bridge`.

Neu ist nur `E11Kubik.lean`. `SlopeSixteen` und `SlopePairSpace` sind Hauptbaum-Module unter `lean/YangBounds/`.

**Workflow:** In `.github/workflows/erkundung-n2n.yml` steht genau ein neuer Matrixeintrag `paket-e11-kubik` (Liste `char2-allgemein/lean`). Dazu kommen die Pfade `erkundung/char2-allgemein/lean/paket-e11-kubik-module.txt` und `erkundung/char2-allgemein/lean/paket-e11-kubik/**`, je unter `pull_request` und unter `push`. Sonst ist an Workflows nichts geändert. Unter `lean/` und in den vorhandenen Paketen ist nichts geändert.

**Build-Ergebnis (lokal, Schritt für Schritt wie der Workflow):**
- Werkzeugkette: Lean 4.36.0 aus dem GitHub-Release, mit `elan toolchain link` eingebunden. Mathlib aus `lean/lake-manifest.json`, Cache über `lake exe cache get`.
- `erkundung_pakete.py stage`: zwölf Dateien kopiert.
- `lake build` der zwölf Module: „Build completed successfully (18425 jobs)“. `E11Kubik` baut ohne Warnungen.
- `erkundung_pakete.py sorry-check`: `SORRY-COUNT|0`.
- Die kopierten Dateien unter `lean/YangBounds/` habe ich danach gelöscht.

Den Lauf in Actions sehe ich erst am Pull Request.

**Achsenliste:** Achsen-Scan des Workflows (`gen-axioms`, `lake env lean`, `axiom-report`) über die zwölf Module: `AXIOM-SUMMARY|theorems=547|nonstandard=0`. Auf `E11Kubik` entfallen 39 Sätze, mitgezählt die automatisch erzeugten Hilfssätze. Jeder Satz hängt höchstens an `propext`, `Classical.choice` und `Quot.sound`; `binary_pair` hängt nur an `propext` und `Quot.sound`, alle anderen benannten Sätze an allen drei. Es gibt kein `sorryAx`, keine eigenen Axiome und kein `native_decide`. `zmod_two_idem` benutzt `decide`.

## Sätze im Wortlaut

Belegart: hergeleitet (Lean), wenn nicht anders vermerkt. Namensraum `YangBounds.E11Kubik`.

### Zählung über eine Einschränkung (allgemein)

`K` ein Körper, `V`, `W` Vektorräume über `K`.

```lean
theorem dim_add_le_of_restrict [FiniteDimensional K V] (ρ : V →ₗ[K] W)
    {X X' Z U : Submodule K V} (hXX : X ≤ X') (hZ : Z ≤ X' ⊓ LinearMap.ker ρ)
    (hU : X ⊓ LinearMap.ker ρ ≤ U) :
    finrank K X + finrank K Z ≤ finrank K X' + finrank K U
theorem restrict_eq_of_dim_eq [FiniteDimensional K V] (ρ : V →ₗ[K] W)
    {X X' Z U : Submodule K V} (hXX : X ≤ X') (hZ : Z ≤ X' ⊓ LinearMap.ker ρ)
    (hU : X ⊓ LinearMap.ker ρ ≤ U)
    (heq : finrank K X + finrank K Z = finrank K X' + finrank K U) :
    X ⊓ LinearMap.ker ρ = U ∧ Z = X' ⊓ LinearMap.ker ρ ∧ X.map ρ = X'.map ρ
```

### Bewegter Rahmen

`alg : BilinearAlgorithm k 3 2 m r`, `M : BilinearAlgorithm (RatFunc k) 3 2 m r`, `F = RatFunc k`. `cross` ist das Kreuzprodukt aus `E11Cubic` (`MovingFrame.cross`).

```lean
def sq (a : Fin 3 → Fin r → F) : Fin 3 → Fin r → F := fun i => a i * a i
def lamInv (alg : BilinearAlgorithm k 3 2 m r) : Fin r → F :=
  fun t => (Slope.shearedA alg 0 t)⁻¹

theorem two_eq_zero_of_idem (hbin : ∀ x : k, x * x = x) : (2 : F) = 0
theorem z_mul_one_add_z_ne_zero : Slope.z k * (1 + Slope.z k) ≠ 0
theorem binary_pair {R : Type*} [CommRing R] (h2 : (2 : R) = 0) {p₁ q₁ p₂ q₂ : R}
    (hp₁ : p₁ * p₁ = p₁) (hq₁ : q₁ * q₁ = q₁) (hp₂ : p₂ * p₂ = p₂) (hq₂ : q₂ * q₂ = q₂) (z : R) :
    (p₁ + z * q₁) * ((p₂ + z * q₂) * (p₂ + z * q₂)) -
        (p₂ + z * q₂) * ((p₁ + z * q₁) * (p₁ + z * q₁)) =
      z * (1 + z) * ((p₁ + z * q₁) * q₂ - (p₂ + z * q₂) * q₁)
theorem normal_component {Fd : Type*} [Field Fd] (h2 : (2 : Fd) = 0) {p₁ q₁ p₂ q₂ : Fd}
    (hp₁ : p₁ * p₁ = p₁) (hq₁ : q₁ * q₁ = q₁) (hp₂ : p₂ * p₂ = p₂) (hq₂ : q₂ * q₂ = q₂)
    (z l : Fd) :
    z * (1 + z) * (l⁻¹ * ((p₁ + z * q₁) / l * (q₂ / l) - (p₂ + z * q₂) / l * (q₁ / l))) =
      (p₁ + z * q₁) / l * ((p₂ + z * q₂) / l * ((p₂ + z * q₂) / l)) -
        (p₂ + z * q₂) / l * ((p₁ + z * q₁) / l * ((p₁ + z * q₁) / l))
theorem normal_cubic_identity (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (i : Fin 3) :
    (Slope.z k * (1 + Slope.z k)) • (lamInv alg * cross F (aVec M) (bVec M) i) =
      cross F (aVec M) (sq (aVec M)) i
theorem cross_ab_on_Y (hs : Scaled M) {t : Fin r} (ht : t ∈ Yset M) (i : Fin 3) :
    cross F (aVec M) (bVec M) i t = 0
theorem theta_cross (h : Fin 3 → Fin r → F) :
    Theta M (cross F (aVec M) h) = -∑ i, cross F (aVec M) (bVec M) i * h i

def normalMap (alg : BilinearAlgorithm k 3 2 m r) (M : BilinearAlgorithm F 3 2 m r) :
    (Fin 3 → Fin r → F) →ₗ[F] (Fin r → F)
  -- h ↦ Σᵢ lamInv alg * (a × b)ᵢ * hᵢ
theorem normalMap_apply (h : Fin 3 → Fin r → F) :
    normalMap alg M h = ∑ i, lamInv alg * cross F (aVec M) (bVec M) i * h i
def Z4 (alg : BilinearAlgorithm k 3 2 m r) : Submodule F (Fin r → F) :=
  (piU 3 (Hsp (aVec M) (Jspace M))).map (normalMap alg M)

theorem Z4_le_HP3 (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) :
    Z4 M alg ≤ HP (aVec M) (Hsp (aVec M) (Jspace M)) 3
theorem Z4_le_ker (hs : Scaled M) : Z4 M alg ≤ LinearMap.ker (onSet (Yset M))
theorem normalMap_injOn (hm : Slope.Moves alg M) (hs : Scaled M)
    (hV : Hsp (aVec M) (Hsp (aVec M) (Jspace M)) = ⊥) {h : Fin 3 → Fin r → F}
    (hh : h ∈ piU 3 (Hsp (aVec M) (Jspace M))) (h0 : normalMap alg M h = 0) : h = 0
theorem finrank_Z4 (hm : Slope.Moves alg M) (hs : Scaled M)
    (hV : Hsp (aVec M) (Hsp (aVec M) (Jspace M)) = ⊥)
    [FiniteDimensional F (Hsp (aVec M) (Jspace M))] :
    finrank F (Z4 M alg) = 3 * finrank F (Hsp (aVec M) (Jspace M))
theorem ker_onSet_Y_le (hs : Scaled M) :
    LinearMap.ker (onSet (Yset M)) ≤ KOn (K := F) (Om M)
```

### E₁₁

`alg : BilinearAlgorithm k 3 2 11 54`, `M : BilinearAlgorithm (RatFunc k) 3 2 11 54`. `HP₁ᴱ`, `HP₂ᴱ`, `HP₃ᴱ` sind wie in `E11Bridge` die `mulP1`-Iterierten von `Hsp (aVec M) (Jspace M)` (lokale Notation). `hP` steht für die Hypothese
`(Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) = Slope.Binary.profileE11`, genau die Form aus `NoProfile11`.

```lean
theorem part_c (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M) (hP : …) :
    finrank (RatFunc k) HP₂ᴱ + 12 ≤ finrank (RatFunc k) HP₃ᴱ + Slope.Brent.uDim M
theorem u_le_two (hs : Scaled M) (hP : …) :
    Slope.Brent.uDim M ≤ 2
theorem e11_cases (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M) (hP : …) :
    (finrank (RatFunc k) HP₁ᴱ = 11 ∧ finrank (RatFunc k) HP₂ᴱ = 21) ∨
      (finrank (RatFunc k) HP₁ᴱ = 10 ∧ finrank (RatFunc k) HP₂ᴱ = 18 ∧
        Slope.Brent.uDim M = 2)
theorem e11_k10_sharp (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : …) (hk : finrank (RatFunc k) HP₁ᴱ = 10) (hL : finrank (RatFunc k) HP₂ᴱ = 18)
    (hu : Slope.Brent.uDim M = 2) :
    finrank (RatFunc k) HP₃ᴱ = 28 ∧
      HP₂ᴱ ⊓ LinearMap.ker (onSet (Yset M)) = R328.Usp M ∧
      Z4 M alg = HP₃ᴱ ⊓ LinearMap.ker (onSet (Yset M)) ∧
      HP₂ᴱ.map (onSet (Yset M)) = HP₃ᴱ.map (onSet (Yset M)) ∧
      finrank (RatFunc k) (HP₂ᴱ.map (onSet (Yset M))) = 16
theorem zmod_two_idem : ∀ x : ZMod 2, x * x = x
theorem e11_cases_F2 {alg : BilinearAlgorithm (ZMod 2) 3 2 11 54}
    {M : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54} (hm : Slope.Moves alg M)
    (hs : Scaled M) (hP : …) :
    -- die Aussage von e11_cases über F₂, ohne die Voraussetzung hbin
```

`Slope.Brent.uDim M` ist im Hauptbaum `finrank (R328.Usp M)` mit `R328.Usp M = Kprime M ⊓ KOn (Om M)`. Bei g = 0 ist `Kprime M = S` (`e11_data`), also u = dim(S ∩ F^Ω) wie bei Astra.

## Zuordnung zu den Prosaschritten

Quelle der Gliederung (übernommen als Gliederung, nicht als gegeben): `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §§2–3 und mein Abschnitt „Nächster Abschnitt“ in `opus-lean-e11-bruecke.md`.

| Prosa | Lean | Belegart / Abweichung |
|---|---|---|
| §2, zweiter Absatz: a = X/λ, a × b proportional zur binären Normalen mal λ⁻² | `normal_cubic_identity` mit `binary_pair`, `normal_component` | hergeleitet. In Lean gibt `Moves` die Koordinaten direkt: aᵢ = (Aᵢ + zBᵢ)/λ, bᵢ = Bᵢ/λ mit λ = `shearedA alg 0`. Ein Basiswechsel ist nicht nötig. Die Identität z(1+z)·λ⁻¹(a×b) = a × a^[2] fasst Astras zwei Schritte (Proportionalität und (p′+zq′)×(p′+zq′)^[2] = z(1+z)(p′×q′)) in einen. Sie steht komponentenweise; `binary_normal` aus `E11Cubic` habe ich nicht benutzt. |
| §2: λ⁻¹Z₄ ⊆ HP₃ | `Z4_le_HP3` | hergeleitet. a × a^[2] ist eine homogene Kubik in a, mal h ∈ H also in HP₃. Der Faktor (z(1+z))⁻¹ ist ein Skalar ≠ 0 (`z_mul_one_add_z_ne_zero`). |
| §2: die zwölf Spalten (a×b)ᵢH haben Rang zwölf | `normalMap_injOn`, `finrank_Z4` | hergeleitet. Begründung wie bei Astra: a× ist injektiv auf H³ (`cross_injective`), das Bild liegt in T = J³₀, und Θ ist injektiv auf T (Hauptbaum `decomp_gen`, Teil 4). Verbindung: Θ(a × h) = −Σ(a×b)ᵢhᵢ (`theta_cross`). Die Multiplikation mit λ⁻¹ ändert den Rang nicht, weil λ an keiner Stelle verschwindet (`Moves.a0_ne_zero`). |
| §2: die Kubiken verschwinden auf Y | `cross_ab_on_Y`, `Z4_le_ker` | hergeleitet. Auf Y gilt c₁ = c₂ = 0 (Hauptbaum `scaled_basics_gen`), also b = b₀a und a × b = 0. |
| §2: zwölf zusätzliche Dimensionen über dem Rang der Einschränkung auf Y, also dim HP₃ ≥ L − u + 12 | `dim_add_le_of_restrict`, `ker_onSet_Y_le`, `part_c` | hergeleitet. X = HP₂ ⊆ X′ = HP₃ (a₀ = 1), Z = λ⁻¹Z₄ ⊆ HP₃ ∩ ker ρ_Y, HP₂ ∩ ker ρ_Y ⊆ S ∩ F^Ω = U (HP₂ ⊆ JP₁ = S, und Vektoren mit Nullen auf Y tragen auf Ω). Die Injektivität HP₂ → (HP₂)_Y modulo U ist genau `hU`. Die binäre Voraussetzung geht nur über `Z4_le_HP3` ein. |
| §2, erster Absatz: u ≤ 2 | `u_le_two` | hergeleitet, anders als bei Astra. Astra zählt ℓ₀ = dΩ + qΩ − u ≥ 0. In Lean: u ≤ d + q (Hauptbaum `uDim_le_d_add_q`, bei g = 0) und q ≤ g + d (Hauptbaum `qOm_le`, im bewegten Rahmen), mit g = 0 und d = 1 aus dem Profil. Hier ist q = `qDim M` = dim((F^Ω + C)/C), Astras qΩ. Der Hauptbaum-Satz `ell_eq` (ℓ = g + d + q − u) ist Astras ℓ₀-Zählung. |
| §2 (e) mit (c) und u ≤ 2: Tabelle für E₁₁ | `e11_cases`, `e11_cases_F2` | hergeleitet, Arithmetik nachgerechnet (`e11_cubic` und `budget_table_e11` aus `paket-e11-bruecke`). Ergebnis wie Astras Tabelle: (11, 21) oder (10, 18) mit u = 2. |
| §3, erster Absatz: „Hier herrscht durchgehend Gleichheit, also U ⊆ HP₂, dim HP₃ = 28 und dim(HP₂)_Y = dim(HP₃)_Y = 16“ | `restrict_eq_of_dim_eq`, `e11_k10_sharp` | hergeleitet. Aus (d) folgt dim HP₃ ≤ 70 − 6 − 36 = 28, aus (c) dim HP₃ ≥ 18 − 2 + 12 = 28. Gleichheit in der Zählung gibt HP₂ ∩ F^Ω = U, HP₃ ∩ F^Ω = λ⁻¹Z₄ und (HP₂)_Y = (HP₃)_Y, Dimension 18 − 2 = 16. Die beiden mittleren Gleichungen sind etwas mehr als Astra ausspricht. |
| §3 ab „Für jeden der sieben binären Punkte P …“ bis „Das schließt k = 10 aus“ | — | **nicht formalisiert**. |
| §§4–6 | — | **nicht formalisiert**, bis auf den ersten Absatz von §4 (`e11_frame_k11` in `paket-e11-bruecke`). |

**Zur Voraussetzung `hbin`:** In einem Körper erzwingt ∀ x, x·x = x schon k = F₂. Die Voraussetzung steht so, weil sie genau das ist, was die Rechnung braucht (2 = 0 folgt daraus, `two_eq_zero_of_idem`). `NoProfile11` ist ohnehin über `ZMod 2` gestellt; `e11_cases_F2` zeigt die Anwendung ohne Zusatzannahme.

## Nächster Abschnitt (genau benannt)

Mit `e11_cases_F2` bleiben zwei Fälle. Für (11, 21) gibt `e11_frame_k11` den Eingang zu §4. Für den Ausschluss von (10, 18, 2), Astra §3 nach dem ersten Absatz, braucht es in dieser Reihenfolge:

1. **Punktzerlegung von H auf Y.** Die sieben binären Punkte P, die Räume D_P ⊆ F⁴ (Spann der Auswertungszeilen einer H-Basis an P) und die Aussagen Σ dim D_P = 16, ⋂ D_P = 0. Grundlage: `e11_k10_sharp` ((HP₂)_Y = (HP₃)_Y mit Dimension 16), dazu zwei endliche Rechnungen über F₂. Erstens trennen die Kubiken die sieben Punkte, also ist die Teilmengenmatrix der quadratfreien Monome invertierbar. Zweitens haben die Quadriken als einzige Zeilenrelation die Summe aller sieben Zeilen. Beides ist mit `decide` über F₂ machbar. Das Anknüpfen an den Hauptbaum braucht die Faser- und Punktdefinitionen (`fiber`, `aPoint`, `FiberProp`) auf Y.
2. **Lokale Rangverluste der beiden linearen H-Relationen R₁, R₂** (bei k = 10 ist dim Rel₁ = 2): Summe der Verluste b = 2, mit dem Widerspruchsargument über Q₁R₁ + Q₂R₂ und der Injektivität auf den zwölf Kubiken (`normalMap_injOn`).
3. **Die Rang-13-Rechnung** (§3, dritter Absatz): Für j ∈ (HP₁)³ mit (a×j)_Y = 0 folgt a×j = 0. Das ist eine endliche Rangrechnung über F₂ (18 Koeffizienten, Rang 13, Fünferkern), danach Skalarerweiterung.
4. **Die Fehlertripel u(h), w(h)** und p(h) = bh auf Ω, dann der Schluss mit der Injektivität von Θ auf T. Im Hauptbaum gibt es dazu `R328.piN`, `Slope.Brent.psi` und `HE` (SlopeQuadratic), daran wäre anzuknüpfen.

Danach §4 ab dem zweiten Absatz (u = 2 bei k = 11), §5 mit der Rechnung aus `test.py` (`exceptional`, `project`) und §6.

## Technisches

- **Instanzsuche bei `FiniteDimensional` auf Untermoduln von `Fin 54 → RatFunc k`.** Ein Hilfssatz mit `[FiniteDimensional K X']` und `[FiniteDimensional K U]` für Untermoduln lief im E₁₁-Rahmen in eine Zeitüberschreitung (`whnf`). Abhilfe: den Hilfssatz mit `[FiniteDimensional K V]` für den Umgebungsraum stellen und `K`, `V`, `W` beim Aufruf explizit angeben.
- **Namenskonflikt `cross_apply`.** Mathlib hat `_root_.cross_apply` (für `crossProduct`). Beim Öffnen von `MovingFrame` ist der Name mehrdeutig; ich schreibe `MovingFrame.cross_apply` aus.
- **Präzedenz von `•`.** `a * b • c` liest Lean als `a * (b • c)`. Den Skalar klammern.
- **Normalenidentität als Skalarlemma.** Die komponentenweise Identität geht am schnellsten über ein Lemma in einem kommutativen Ring (`binary_pair`, ein `linear_combination` mit den vier Idempotenzgleichungen und 2 = 0) und eine `calc`-Kette mit `ring` für die Nenner. `field_simp` auf dem ganzen Ziel gibt schwer vorhersehbare Normalformen.
- `RatFunc.algebraMap_X` und `IsFractionRing.injective` geben 1 + z ≠ 0.

## Dateien dieses Auftrags

- `erkundung/char2-allgemein/lean/paket-e11-kubik/E11Kubik.lean`
- `erkundung/char2-allgemein/lean/paket-e11-kubik-module.txt`
- `.github/workflows/erkundung-n2n.yml` (ein Matrixeintrag samt Pfaden)
- `versuche/V-E11K-LEAN-e11-kubik.md`
- dieser Bericht

## Gelesen

- `CLAUDE.md`;
- `versuche/` nach Titel, ganz gelesen `V-E11L-LEAN-e11-raeume.md` und `V-E11B-LEAN-e11-bruecke.md`;
- der Auftrag und `opus-lean-e11-bruecke.md`;
- `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §§1–8;
- in den Paketen `paket-e11-bruecke` (ganz) und aus `paket-e11/MovingSpaces.lean` die Definitionen und Satzköpfe;
- im Hauptbaum die benutzten Definitionen und Sätze aus `K327Defs.lean`, `S4BedingterAusschluss.lean`, `FamBasics.lean`, `FamBrent.lean` (`decomp_gen`), `SlopeFrame.lean`, `SlopeQuadratic.lean`, `SlopeSixteen.lean` (`uDim`, `qDim`, `uDim_le_d_add_q`, `ell_eq`), `SlopePairSpace.lean` (`qOm`, `qOm_le`), `SlopeErrorSpace.lean` und `SlopeDimensions.lean` (Profilgrößen), `R328Defs.lean` (`Usp`);
- `.github/workflows/erkundung-n2n.yml`; `.github/scripts/erkundung_pakete.py` (benutzt).

`PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen; der Auftrag liegt außerhalb der Stufen.
