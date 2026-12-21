Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-bruecke: Brücke von paket-e11 zum Hauptbaum und Astras Kubikbudget in Lean

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-bruecke`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-bruecke.md`.
- **Lesestand:** `b41250b` (Merge von Pull Request #1872). Das ist der erste Commit auf der Erstelternlinie von `main`, der den Auftrag enthält. Hinzugefügt wurde er in `6178c49`.
- **Verbrauch:** fünf Rechenblöcke, jeder unter dreißig Minuten:
  1. Werkzeugkette und Mathlib-Cache;
  2. Bau der gebrauchten Hauptbaum-Module;
  3. `E11Cubic` mit mehreren Übersetzungsläufen;
  4. `E11Bridge` mit mehreren Übersetzungsläufen;
  5. Paketlauf wie in Actions mit `sorry`-Prüfung und Achsen-Scan.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:** *hergeleitet* (von mir, in Lean oder von Hand), *nachgerechnet* (reine Arithmetik in Lean mit `omega`), *übernommen* (aus der genannten Quelle, nicht neu hergeleitet). Alle Lean-Sätze unten sind hergeleitet und bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Kurzfassung

Ein neues Paket `paket-e11-bruecke` mit zwei Modulen. Es importiert `paket-e11` und, über die Bauliste, die unveränderten Dateien aus `paket-lemma-f`, `paket-kubik`, `paket-f2-rest` und `M11Reduce.lean` aus `paket-m11`. Die Paketmechanik trägt das: Die Bauliste nennt diese Dateien mit ihren Quellpfaden, kopiert wird byte-gleich.

Erreicht (hergeleitet, in Lean):

1. **Brücke.** Für jeden skalierten Algorithmus `M` (`aVec M 0 = 1`) sind die abstrakten Räume aus `paket-e11` mit A = F^r und a = `aVec M` die Rahmenräume des Hauptbaums:
   - `Fam.subP1 M X = mulP1 a X`;
   - `S8.f0N M = Hsp a J`;
   - `Fam.V0 M = Hsp a H`;
   - `Slope.Brent.HP2 M = HP a H 2`;
   - `K327.J30 M = Tsp a J`.

   Bei g = 0 gilt außerdem `K327.Kprime M = J·P₁` (S = K′) und `K327.Kpp M = S·P₁` (C = K″).
2. **Rahmendaten für E₁₁** (`e11_data`). Für einen skalierten bewegten Rahmen mit Profil E₁₁ bei m = 11 und Länge 54 gelten in Lean:
   - dim J = 11, dim S = 21, dim C = 34, dim H = 4, dim T = 12;
   - kein h ≠ 0 in H mit P₁h ⊆ H;
   - K35a.

   Die Dimensionen folgen aus dem Profil (g = 0, d = 1, n = 4, s = 0) mit den Hauptbaum-Sätzen `decomp_finrank_Kprime`, `syzygy_dimension` und `finrank_Jspace`. K35a folgt aus `degree_one_independent`.
3. **Astras Kubikbudget** (§2), Teile (a), (b), (d) und (e). Abstrakt in `E11Cubic`, im E₁₁-Rahmen in `e11_cubic`. Von (c) ist nur die binäre Normalenidentität formalisiert. Die Ungleichung L − u + 12 ≤ dim HP₃ geht in (e) als Voraussetzung ein.
4. **Fall k = 11** (`e11_frame_k11`). Im Rahmen des Hauptbaums gilt die Aussage von `e11_frame` (Astra §4, erster Absatz), sobald dim HP₁ = 11.

Nicht erreicht:
- (c) λ⁻¹Z₄ ⊆ HP₃ und die zwölf Dimensionen über dem Rang der Einschränkung auf Y;
- u ≤ 2 (Astra §2, erster Absatz);
- §§3–7 und ChatGPTs vier Schritte.

Der nächste Abschnitt ist unten genau benannt.

## Paket und Bau

Paket `erkundung/char2-allgemein/lean/paket-e11-bruecke/`, Modulliste `erkundung/char2-allgemein/lean/paket-e11-bruecke-module.txt`.

| Modul | Inhalt | importiert | Zeilen |
|---|---|---|---:|
| `E11Cubic.lean` | Kreuzprodukt auf H³, Schranken für t, Kubikbudget (d), Normalenidentität, Tabelle (e) | `YangBounds.MovingBudget` | 342 |
| `E11Bridge.lean` | Brückensätze, `e11_data`, `e11_cubic`, `e11_frame_k11` | `YangBounds.E11Cubic`, `YangBounds.SlopeGrowth`, `YangBounds.SlopeQuadratic`, `YangBounds.M11Reduce` | 322 |

Die Bauliste nennt elf Dateien. Neun davon sind unveränderte Dateien vorhandener Pakete:
- `paket-e11`: `MovingSpaces`, `MovingFormal`, `MovingBudget`;
- `paket-lemma-f`: `BinaryLemmaF`, `BinaryFrameBridge`, `BinaryZeroD`;
- `paket-kubik`: `BinaryKubik`;
- `paket-f2-rest`: `BinaryRestProfiles`;
- `paket-m11`: `M11Reduce`.

Neu sind nur die zwei Dateien dieses Pakets.

**Workflow:** In `.github/workflows/erkundung-n2n.yml` steht genau ein neuer Matrixeintrag `paket-e11-bruecke` (Liste `char2-allgemein/lean`). Dazu kommen die Pfade `erkundung/char2-allgemein/lean/paket-e11-bruecke-module.txt` und `erkundung/char2-allgemein/lean/paket-e11-bruecke/**`, je unter `pull_request` und unter `push`. Sonst ist an Workflows nichts geändert. Unter `lean/` und in den vorhandenen Paketen ist nichts geändert.

**Build-Ergebnis (lokal, Schritt für Schritt wie der Workflow):**
- Werkzeugkette: Lean 4.36.0 aus dem GitHub-Release, mit `elan toolchain link` eingebunden. Mathlib aus `lean/lake-manifest.json`, Cache über `lake exe cache get`.
- `erkundung_pakete.py stage`: elf Dateien kopiert.
- `lake build` der elf Module: „Build completed successfully (18423 jobs)“. Die beiden neuen Module bauen ohne Warnungen.
- `erkundung_pakete.py sorry-check`: `SORRY-COUNT|0`.
- Die kopierten Dateien unter `lean/YangBounds/` habe ich danach gelöscht.

Den Lauf in Actions sehe ich erst am Pull Request.

**Achsenliste:** Achsen-Scan des Workflows (`gen-axioms`, `lake env lean`, `axiom-report`) über die elf Module: `AXIOM-SUMMARY|theorems=508|nonstandard=0`. Auf die neuen Module entfallen 28 Sätze (`E11Cubic`) und 31 Sätze (`E11Bridge`), mitgezählt die automatisch erzeugten Hilfssätze. Jeder Satz hängt höchstens an `propext`, `Classical.choice` und `Quot.sound`. Alle Hauptsätze hängen an allen drei. Es gibt kein `sorryAx`, keine eigenen Axiome und kein `native_decide`.

## Sätze im Wortlaut

Belegart: hergeleitet (Lean), wenn nicht anders vermerkt.

### `E11Cubic.lean` (Namensraum `YangBounds.MovingFrame`)

Gemeinsame Variablen wie in `paket-e11`: `K` ein Körper, `A` eine kommutative `K`-Algebra, `a : Fin 3 → A`.

```lean
def cross (a : Fin 3 → A) : (Fin 3 → A) →ₗ[K] (Fin 3 → A)
  -- h ↦ ![a 1 * h 2 - a 2 * h 1, a 2 * h 0 - a 0 * h 2, a 0 * h 1 - a 1 * h 0]
def modVec (n : ℕ) (X : Submodule K A) : (Fin n → A) →ₗ[K] (Fin n → A ⧸ X)

theorem lin_cross (h : Fin 3 → A) : lin K a (cross K a h) = 0
theorem cross_mem_Tsp {H : Submodule K A} {h : Fin 3 → A} (hh : h ∈ piU 3 H) :
    cross K a h ∈ Tsp a (mulP1 a H)
theorem cross_injective (h0 : a 0 = 1) {H : Submodule K A} (hV : Hsp a H = ⊥)
    {h : Fin 3 → A} (hh : h ∈ piU 3 H) (hc : cross K a h = 0) : h = 0
theorem finrank_cross_le (h0 : a 0 = 1) {H : Submodule K A} [FiniteDimensional K H]
    (hV : Hsp a H = ⊥) : 3 * finrank K H ≤ finrank K (Tsp a (mulP1 a H))
theorem Tsp_mono {X J : Submodule K A} (h : X ≤ J) : Tsp a X ≤ Tsp a J
theorem t_bounds (h0 : a 0 = 1) {H J : Submodule K A} [FiniteDimensional K J]
    (hHJ : mulP1 a H ≤ J) (hV : Hsp a H = ⊥) :
    3 * finrank K H + finrank K (HP a H 2) ≤ 3 * finrank K (HP a H 1) ∧
      3 * finrank K (HP a H 1) ≤ finrank K (Tsp a J) + finrank K (HP a H 2)
theorem rel2_eq_koszul (h0 : a 0 = 1) {J : Submodule K A} [FiniteDimensional K J]
    (heq : finrank K (mulP1 a (mulP1 a J)) + 3 * finrank K J =
      3 * finrank K (mulP1 a J) + finrank K (Hsp a J)) :
    (T3 a J).map (koszul K) = piU 6 J ⊓ LinearMap.ker (eval2 K a)
theorem cubic_budget (h0 : a 0 = 1) {X W J : Submodule K A} [FiniteDimensional K J]
    (hXW : X ⊓ W = ⊥) (hJ : X ⊔ W = J)
    (heq : finrank K (mulP1 a (mulP1 a J)) + 3 * finrank K J =
      3 * finrank K (mulP1 a J) + finrank K (Hsp a J)) :
    finrank K (mulP1 a (mulP1 a X)) + 6 * finrank K W + 3 * finrank K (Tsp a X) ≤
      finrank K (mulP1 a (mulP1 a J)) + 3 * finrank K (Tsp a J)
theorem exists_compl_in {X J : Submodule K A} (h : X ≤ J) :
    ∃ W : Submodule K A, X ⊓ W = ⊥ ∧ X ⊔ W = J
theorem cubic_budget_frame (h0 : a 0 = 1) {J : Submodule K A} [FiniteDimensional K J] {m : ℕ}
    (dJ : finrank K J = m) (dS : finrank K (mulP1 a J) = 2 * m - 1)
    (dC : finrank K (mulP1 a (mulP1 a J)) = 3 * m + 1) (dH : finrank K (Hsp a J) = 4)
    (hm : 1 ≤ m) :
    finrank K (HP a (Hsp a J) 3) + 6 * (m - finrank K (HP a (Hsp a J) 1)) +
        3 * (3 * finrank K (HP a (Hsp a J) 1) - finrank K (HP a (Hsp a J) 2)) ≤
      (3 * m + 1) + 3 * (m + 1)
theorem binary_normal {R : Type*} [CommRing R] (h2 : (2 : R) = 0) (p q : Fin 3 → R)
    (hp : ∀ i, p i * p i = p i) (hq : ∀ i, q i * q i = q i) (z : R) :
    let v : Fin 3 → R := fun i => p i + z * q i
    let w : Fin 3 → R := fun i => v i * v i
    (![v 1 * w 2 - v 2 * w 1, v 2 * w 0 - v 0 * w 2, v 0 * w 1 - v 1 * w 0] : Fin 3 → R) =
      fun i => z * (1 + z) *
        (![p 1 * q 2 - p 2 * q 1, p 2 * q 0 - p 0 * q 2, p 0 * q 1 - p 1 * q 0] : Fin 3 → R) i
theorem budget_table_e11 {k L c3 u : ℕ} (hk : k ≤ 11) (hL : L ≤ 21) (_hkL : k = 11 → L = 21)
    (hb1 : 12 + L ≤ 3 * k) (hb2 : 3 * k ≤ 12 + L)
    (hd : c3 + 6 * (11 - k) + 3 * (3 * k - L) ≤ 34 + 36) (hc : L + 12 ≤ c3 + u) (hu : u ≤ 2) :
    (k = 11 ∧ L = 21) ∨ (k = 10 ∧ L = 18 ∧ u = 2)
```

Dazu `cross_apply`, `modVec_apply`, `modVec_eq_zero`. `budget_table_e11` ist reine Arithmetik (nachgerechnet, `omega`).

### `E11Bridge.lean` (Namensraum `YangBounds.E11Bridge`)

Allgemeiner Teil: `F` ein Körper, `M : BilinearAlgorithm F 3 2 m r`.

```lean
theorem subP1_eq (hs : Scaled M) (X : Submodule F (Fin r → F)) :
    subP1 M X = mulP1 (aVec M) X
theorem hsp_eq (hs : Scaled M) (X : Submodule F (Fin r → F)) :
    X ⊓ X.comap (LinearMap.mulLeft F (aVec M 1)) ⊓ X.comap (LinearMap.mulLeft F (aVec M 2)) =
      Hsp (aVec M) X
theorem f0N_eq (hs : Scaled M) : S8.f0N M = Hsp (aVec M) (Jspace M)
theorem V0_eq (hs : Scaled M) : V0 M = Hsp (aVec M) (S8.f0N M)
theorem HP2_eq (hs : Scaled M) : Slope.Brent.HP2 M = HP (aVec M) (S8.f0N M) 2
theorem J30_eq (hs : Scaled M) : J30 M = Tsp (aVec M) (Jspace M)
theorem Kprime_eq (hs : Scaled M) (hg : Slope.g M = 0) :
    Kprime M = mulP1 (aVec M) (Jspace M)
theorem Kpp_eq (hs : Scaled M) (hg : Slope.g M = 0) :
    Kpp M = mulP1 (aVec M) (mulP1 (aVec M) (Jspace M))
```

Bewegter Rahmen: `alg : BilinearAlgorithm k 3 2 m r`, `M : BilinearAlgorithm (RatFunc k) 3 2 m r`.

```lean
theorem mulP1_single_eq {F : Type u} [Field F] {r : ℕ} {a : Fin 3 → Fin r → F} (h0 : a 0 = 1)
    (j : Fin r → F) :
    mulP1 a (F ∙ j) = Submodule.span F (Set.range ![j, a 1 * j, a 2 * j])
theorem k35a (hm : Slope.Moves alg M) (hs : Scaled M) : K35a (aVec M) (Jspace M)
```

E₁₁: `alg : BilinearAlgorithm k 3 2 11 54`, `M : BilinearAlgorithm (RatFunc k) 3 2 11 54`. Die Abkürzungen `Hᴱ`, `HP₁ᴱ`, `HP₂ᴱ` und `HP₃ᴱ` stehen für `Hsp (aVec M) (Jspace M)` und dessen `mulP1`-Iterierte (lokale Notation).

```lean
theorem profile_components
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    Slope.g M = 0 ∧ Slope.d M = 1 ∧ Slope.n M = 4 ∧ Slope.s M = 0

theorem e11_data (hm : Slope.Moves alg M) (hs : Scaled M) (hP : … = Slope.Binary.profileE11) :
    aVec M 0 = 1 ∧
      Kprime M = mulP1 (aVec M) (Jspace M) ∧
      Kpp M = mulP1 (aVec M) (mulP1 (aVec M) (Jspace M)) ∧
      S8.f0N M = Hsp (aVec M) (Jspace M) ∧
      Slope.Brent.HP2 M = HP (aVec M) (Hsp (aVec M) (Jspace M)) 2 ∧
      J30 M = Tsp (aVec M) (Jspace M) ∧
      finrank (RatFunc k) (Jspace M) = 11 ∧
      finrank (RatFunc k) (mulP1 (aVec M) (Jspace M)) = 21 ∧
      finrank (RatFunc k) (mulP1 (aVec M) (mulP1 (aVec M) (Jspace M))) = 34 ∧
      finrank (RatFunc k) (Hsp (aVec M) (Jspace M)) = 4 ∧
      finrank (RatFunc k) (Tsp (aVec M) (Jspace M)) = 12 ∧
      Hsp (aVec M) (Hsp (aVec M) (Jspace M)) = ⊥ ∧
      K35a (aVec M) (Jspace M)

theorem e11_cubic (hm : Slope.Moves alg M) (hs : Scaled M) (hP : … = Slope.Binary.profileE11) :
    12 ≤ finrank (RatFunc k) (Tsp (aVec M) HP₁ᴱ) ∧
      3 * finrank (RatFunc k) HP₁ᴱ = 12 + finrank (RatFunc k) HP₂ᴱ ∧
      finrank (RatFunc k) HP₁ᴱ ≤ 11 ∧ finrank (RatFunc k) HP₂ᴱ ≤ 21 ∧
      (finrank (RatFunc k) HP₁ᴱ = 11 → finrank (RatFunc k) HP₂ᴱ = 21) ∧
      finrank (RatFunc k) HP₃ᴱ + 6 * (11 - finrank (RatFunc k) HP₁ᴱ) +
          3 * (3 * finrank (RatFunc k) HP₁ᴱ - finrank (RatFunc k) HP₂ᴱ) ≤ 34 + 36 ∧
      ∀ u : ℕ, u ≤ 2 →
        finrank (RatFunc k) HP₂ᴱ + 12 ≤ finrank (RatFunc k) HP₃ᴱ + u →
        (finrank (RatFunc k) HP₁ᴱ = 11 ∧ finrank (RatFunc k) HP₂ᴱ = 21) ∨
          (finrank (RatFunc k) HP₁ᴱ = 10 ∧ finrank (RatFunc k) HP₂ᴱ = 18 ∧ u = 2)

theorem e11_frame_k11 (hm : Slope.Moves alg M) (hs : Scaled M) (hP : … = Slope.Binary.profileE11)
    (h : Fin 4 → Fin 54 → RatFunc k) (hb : LinearIndependent (RatFunc k) h)
    (hspan : Submodule.span (RatFunc k) (Set.range h) = Hsp (aVec M) (Jspace M))
    (hk : finrank (RatFunc k) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 11) :
    ∃ R ∈ MovingFrame.Rel (RatFunc k) (aVec M) h 1, R ≠ 0 ∧ MovingFrame.RankTwo R ∧
      MovingFrame.Rel (RatFunc k) (aVec M) h 1 =
        (MovingFrame.Pdeg (RatFunc k) 0).map (MovingFrame.byVec 4 R) ∧
      MovingFrame.Rel (RatFunc k) (aVec M) h 2 =
        (MovingFrame.Pdeg (RatFunc k) 1).map (MovingFrame.byVec 4 R) ∧
      MovingFrame.Rel (RatFunc k) (aVec M) h 3 =
        (MovingFrame.Pdeg (RatFunc k) 2).map (MovingFrame.byVec 4 R) ∧
      ∀ D : MvPolynomial (Fin 3) (RatFunc k), D.IsHomogeneous 1 → D ≠ 0 →
        ∀ x ∈ mulP1 (aVec M) (Jspace M), aeval (aVec M) D * x = 0 → x = 0
```

Das ausgelassene `…` ist jeweils `(Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M)`. Genau diese Hypothesenform kommt in `NoProfile11` (`M11Reduce.lean`) vor, zusammen mit `Moves alg M` und `Scaled M`.

## Zuordnung zu den Prosaschritten

Quelle der Gliederung (übernommen als Gliederung, nicht als gegeben): `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §§1–2 und mein Abschnitt „Nächster Abschnitt“ in `opus-lean-e11.md`.

| Prosa | Lean | Belegart / Abweichung |
|---|---|---|
| Nächster Abschnitt 1: `Fam.subP1 = mulP1`, J = `Jspace`, `Hsp a J = S8.f0N`, `HP2 = HP a H 2` | `subP1_eq`, `f0N_eq`, `HP2_eq` | hergeleitet. Voraussetzung ist nur `Scaled M` (a₀ = 1). Dazu `V0_eq` (V₀ = Hsp a H) und `J30_eq` (J³₀ = T). |
| Astra §1: S = JP₁ = ker Γ, C = SP₁ | `Kprime_eq`, `Kpp_eq` | hergeleitet für K′ (Kern von W, im Hauptbaum der Raum zu ker Γ) und K″. Voraussetzung ist g = 0, also K′ = S. Die Gleichheit K′ = ker Γ in Astras Sprechweise ist die Hauptbaum-Definition `Kprime = ker Wmap`. |
| Astra §1: dim S = 2m − 1, dim C = 3m + 1, dim H = 4 | `e11_data` | hergeleitet für E₁₁ (m = 11, r = 54) aus dem Profil: g = 0 und `decomp_finrank_Kprime` geben dim S = 54 − 33 = 21. Mit d = 1 und `syzygy_dimension` folgt dim C = 21 + 12 + 1 = 34. Aus n = 4 folgt dim H = 4. Allgemein in m steht nichts davon: Die Werte hängen am Profil. |
| Astra §1: K35a | `k35a` | hergeleitet aus `Slope.Brent.degree_one_independent` (Hauptbaum, „K35a“). Neu ist nur die Übersetzung in die Form `K35a` des Pakets, über dim P₁ = 3 und `HP_single_eq_map`. Gilt für jeden bewegten Rahmen. |
| Astra §1: kein h ≠ 0 in H mit P₁h ⊆ H | `e11_data` (`Hsp a H = ⊥`) | hergeleitet aus s = 0 im Profil mit `V0_eq`. |
| Astra §2: ρ = dim T = m + 1 | `e11_data` (`dim T = 12`) | hergeleitet, `J30_eq` mit `syzygy_dimension`. |
| Astra §2 (a): a× auf H³ hat Kern null, Bild in T | `cross_injective`, `cross_mem_Tsp`, `finrank_cross_le` | hergeleitet. Das Bild liegt sogar in T(HP₁), wie es (b) braucht. Ein Kerntripel ist a·h₀ mit P₁h₀ ⊆ H. |
| Astra §2 (b): 0 ≤ t = 3k − L − 12 ≤ m − 11 | `t_bounds`; im Rahmen `e11_cubic` (3k = 12 + L) | hergeleitet. dim T(HP₁) = 3k − L über `finrank_Tsp`. Untere Schranke aus (a), obere aus T(HP₁) ⊆ T(J). Bei m = 11 folgt t = 0. |
| Astra §2 (c): (p′ + zq′) × (p′ + zq′)^[2] = z(1+z)(p′ × q′) | `binary_normal` | hergeleitet für binäre Spalten (x² = x) über einem Ring mit 2 = 0. |
| Astra §2 (c): λ⁻¹Z₄ ⊆ HP₃, zwölf Dimensionen über dem Rang auf Y, also dim HP₃ ≥ L − u + 12 | — | **nicht formalisiert**. In `e11_cubic` und `budget_table_e11` ist das eine Voraussetzung. |
| Astra §2 (d): Die formalen quadratischen Relationen von J werden von T·P₁ erzeugt | `rel2_eq_koszul` | hergeleitet unter Gleichheit in der Koszul-Schranke. Bei E₁₁ gilt sie: 34 + 33 = 63 + 4. Das bestätigt die Bemerkung in `opus-lean-e11.md`. |
| Astra §2 (d): Projektion auf ein G-dimensionales Komplement, 3m + 1 ≥ dim HP₃ + 6G − 3(m − 11 − t) | `cubic_budget`, `cubic_budget_frame`; im Rahmen `e11_cubic` | hergeleitet. Die Projektion ist als Reduktion modulo X = HP₁ gefasst (`modVec`), das Komplement als W mit X ⊕ W = J (`exists_compl_in`). Relationen in T(X) tragen nichts bei, daher der Faktor 3(dim T(J) − dim T(X)). Ganzzahlig umgestellt: dim HP₃ + 6G + 3(3k − L) ≤ (3m + 1) + 3(m + 1). |
| Astra §2 (e): Tabelle, Programmteil `budgets`, m = 11 | `budget_table_e11`; im Rahmen `e11_cubic` | nachgerechnet (`omega`). Eingänge: k ≤ 11, L ≤ 21, L = 21 bei k = 11, (b), (d), dazu die Voraussetzungen aus (c) und u ≤ 2. Ergebnis wie Astras Tabelle für E₁₁: (11, 21) mit beliebigem u ≤ 2 oder (10, 18) mit u = 2. Den Lauf von `test.py` habe ich nicht wiederholt. |
| Astra §4 erster Absatz (k = 11) | `e11_frame_k11` | hergeleitet: `e11_frame` aus `paket-e11` mit den Rahmendaten aus `e11_data`. Eine Basis h von H ist Voraussetzung. Sie existiert wegen dim H = 4, gewählt wird sie hier nicht. |

## Nächster Abschnitt (genau benannt)

1. **(c) im Rahmen:** dim HP₃ ≥ L − u + 12, mit u = dim(S ∩ F^Ω). Dazu gehören drei Stücke.
   - Die binären Außenkoordinaten X = A_t(1, z)ᵀ und die Normalisierung λ (`Moves`: a_i = shearedA_i / shearedA_0). Daraus folgt, dass a × b proportional zur binären Normalen mal λ⁻² ist.
   - λ⁻¹Z₄ ⊆ HP₃ mit `binary_normal`, angewandt auf die binären Koeffizienten von `alg` (`BinaryCoeffs` aus `paket-lemma-f`).
   - Die Kubiken verschwinden auf Y. Zusammen mit dem Rang zwölf aus (a) gibt das zwölf Dimensionen über dem Rang der Einschränkung auf Y. Dafür braucht es dim (HP₂)_Y ≥ L − u, also die Injektivität HP₂ → (HP₂)_Y modulo U.
2. **u ≤ 2** (Astra §2, erster Absatz): ℓ₀ = dΩ + qΩ − u ≥ 0 mit dΩ, qΩ ≤ 1. Im Hauptbaum gibt es `R328.Usp = Kprime ⊓ KOn Om`, die Ω/Y-Zerlegung aus `scaled_basics_gen` und `Slope.Brent.qY`. Daran wäre anzuknüpfen.
3. Mit 1 und 2 folgt aus `e11_cubic`: (k, L) = (11, 21) oder (k, L, u) = (10, 18, 2). Danach kommen §3 (k = 10 entfällt), §§4–6 bis (11, 21, 1, 1, 1) und ChatGPTs vier Schritte. Der Fall k = 11 hat mit `e11_frame_k11` seinen Eingang.

## Technisches

- **Paketmechanik.** Ein Paket kann Dateien anderer Pakete über die Bauliste mitbauen. `stage` akzeptiert byte-gleiche Dateien. `M11Reduce.lean` (für `profileE11` und `NoProfile11`) braucht die Kette `BinaryLemmaF` → `BinaryFrameBridge` → `BinaryZeroD` → `BinaryKubik` → `BinaryRestProfiles`.
- **`rw` mit Zahlen im Typ.** Bei `M : BilinearAlgorithm _ 3 2 11 54` trifft `rw [← dJ]` mit `dJ : finrank … = 11` auch die 11 im Typ von `M`, und das Motiv ist dann nicht typkorrekt. Abhilfe: `have := …; omega`.
- **`omega` und definitorisch gleiche Terme.** `HP a H 2` und `mulP1 a (mulP1 a H)` sind für `omega` verschiedene Atome. `let` im Satzkopf erzeugt weitere Varianten. Abhilfe: Gleichungen `finrank (HP a H i) = finrank (…) := rfl` als Hypothesen mitgeben und `let` im Satzkopf vermeiden (hier lokale Notation).
- `set` ersetzt nur in Hypothesen, die schon da sind. Spätere `have` brauchen ein `change`.
- `HP_single_eq_map` braucht `(K := …)` explizit, weil `Algebra ?K (Fin r → F)` sonst stecken bleibt.

## Dateien dieses Auftrags

- `erkundung/char2-allgemein/lean/paket-e11-bruecke/E11Cubic.lean`
- `erkundung/char2-allgemein/lean/paket-e11-bruecke/E11Bridge.lean`
- `erkundung/char2-allgemein/lean/paket-e11-bruecke-module.txt`
- `.github/workflows/erkundung-n2n.yml` (ein Matrixeintrag samt Pfaden)
- `versuche/V-E11B-LEAN-e11-bruecke.md`
- dieser Bericht

## Gelesen

- `CLAUDE.md`;
- `versuche/` nach Titel, ganz gelesen `V-E11L-LEAN-e11-raeume.md`, `V-M11R-LEAN-m11-rest.md` und `V-RB-LEAN-rahmenbruecke.md`;
- der Auftrag und `opus-lean-e11.md`;
- `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §§1–6 und `codex-astra-e11-c12-f2/test.py` (Funktion `budgets`);
- im Hauptbaum `S4BedingterAusschluss.lean`, `FamDefs.lean`, `S8KppAnwendung.lean`, `SlopeQuadratic.lean`, `SlopeDimensions.lean`, `SlopeErrorSpace.lean`, `SlopeGrowth.lean` und `SlopeFrame.lean` (jeweils die benutzten Definitionen und Sätze);
- in den Paketen `paket-e11` (ganz) und `paket-m11/M11Reduce.lean`;
- `.github/workflows/erkundung-n2n.yml`; `.github/scripts/erkundung_pakete.py` (benutzt).

`PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen; der Auftrag liegt außerhalb der Stufen.
