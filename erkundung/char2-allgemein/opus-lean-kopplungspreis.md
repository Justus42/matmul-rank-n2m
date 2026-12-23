Außerhalb der Stufen, ungeprüft, kein Status.

# Steigung 44/9 über F₂ in Lean

- **Autor:** Claude Code (Opus).
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-kopplungspreis.md`, Auftragsnummer `opus-lean-kopplungspreis`.
- **Lesestand:** `main` bei `b3e8568ebe7497c8a967fd61eac70f27e40b17d7`, dem ersten Commit mit dem Auftrag. Gearbeitet habe ich an `241f9fc` (Merge von #1979). Vor dem Bericht habe ich gegen `origin/main` bei `7aea190` verglichen: `git diff b3e8568 7aea190` ist leer für `lean/`, `.github/`, `paket-lemma-f/`, den Auftrag, Dots Text und die Gegenlesung.
- **Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Drei Rechenblöcke, jeder unter 30 Minuten:
  1. Toolchain, Mathlib-Cache, Bau der Hauptbaum-Module und von `paket-lemma-f` in einer Arbeitskopie;
  2. die beiden neuen Module;
  3. der nachgestellte Workflow-Lauf (`stage`, `lake build`, `sorry-check`, `gen-axioms`, `axiom-report`).
- **Belegarten:**
  - *hergeleitet*: eigener Beweis in diesem Paket, in Lean ausgeführt;
  - *nachgerechnet*: eine fremde Herleitung, die ich in Lean nachgebaut habe;
  - *übernommen (Fundstelle)*: ein Lean-Satz des Hauptbaums oder von `paket-lemma-f`, den ich benutze und nicht neu geprüft habe.
  - Alle Aussagen unten sind behauptet. Geprüft ist nichts. Der Lauf in GitHub Actions läuft mit dem Pull Request an.
- **Gelesen:**
  - `CLAUDE.md`; die Liste unter `versuche/` mit `README.md`, `V-A10-LEAN-a10.md` und `V-E11B-LEAN-e11-bruecke.md`. Zum Kopplungspreis steht dort nichts.
  - Prosa: `chatgpt-f2-kopplungspreis-44-9.md` (ganz), `opus-gegenlesung-kopplungspreis.md` (ganz), `opus-lean-lemma-f.md` (ganz).
  - Lean, Paket: `paket-lemma-f/` (alle drei Dateien).
  - Lean, Hauptbaum: `SlopePairSpace.lean` (Kopf, Z. 150–200, 615–700), `SlopeDimensions.lean` (Z. 1–95), `SlopeErrorSpace.lean` (`g`, `d`, `syzygy_dimension`), `K327Defs.lean` (Z. 40–180), `SlopeFrame.lean` (Z. 20–80), `SlopeQuadratic.lean` (Z. 50–90), `FamBasics.lean` (`scaled_basics_gen`), `K327SatzG.lean` (`satzG_mem_Yset`, `satzG_mem_Om`), `FamDefs.lean` (`subP1`), `S8KppAnwendung.lean` (`f0N`), `K327Decomp.lean` (`decomp_aVec_zero`), `Basic.lean` (`tensorRank_attained`).

## Kurzantwort

1. **Das Ziel steht** (hergeleitet). `lower_bound_slope_44_9_zmod_two` gibt für jedes m
   `44 * m ≤ 9 * tensorRank (ZMod 2) 3 2 m`. `slope_44_9_zmod_two` sagt dasselbe für jedes Verfahren der Länge r über `ZMod 2`.
   - Es gibt kein `sorry` und keine Zusatzaxiome.
   - Über kleinere Breiten wird nichts vorausgesetzt.
   - Allgemeiner gilt es über jedem Körper mit 2 = 0 für Verfahren mit binären α-Koeffizienten (`binary_slope_length`).
2. **Die Fassung mit +1 steht auch** (hergeleitet). Für m ≥ 1 gilt `44 * m + 1 ≤ 9 * tensorRank (ZMod 2) 3 2 m`.
   - Sie war billig. Den Null-Defekt-Satz `six_n_le_S` gibt es schon in `paket-lemma-f`.
   - Der Weg ist Dots §5 ohne §§3–4, wie Opus' Gegenlesung 1.5 sagt.
3. **Der Weg folgt Teil 2 Punkt 1 der Gegenlesung.** Die vier Bausteine (a) bis (d) sind eigene Sätze. Der Schluss läuft über `uS_add_nu_le`, `qOm_le`, DIM1/DIM2 und `omega`.
   - *Abweichung:* ℛ ist mit den geänderten Werten ℓ = C·a gebildet statt mit a (§5). Die Dimensionsschranke ist dieselbe.
   - *Nicht nötig:* s = 0.
4. **Nicht formalisiert:** Dots §§3–4, also (NS) und (K+). Damit fehlen auch 9R ≥ 44m + 2 ab m = 20 und (B). §7 sagt, was dafür fehlt.

## 1. Paket und Build

| Datei | Inhalt |
|---|---|
| `lean/paket-kopplungspreis/BinaryRelationFrobenius.lean` | Bausteine (a), (b), (c) in allgemeiner Form, (d); `three_n_le_m_add_uS` |
| `lean/paket-kopplungspreis/BinarySlopeFortyFour.lean` | Baustein (c) im bewegten Rahmen (`frobY_of_moves`); `three_n_le_m_add_uS_of_moves`; die Endsätze mit und ohne +1 |

Alle Pfade liegen unter `erkundung/char2-allgemein/`.

- **Modulliste:** `erkundung/char2-allgemein/lean/paket-kopplungspreis-module.txt`, in Bauordnung. Die ersten drei Zeilen bauen `paket-lemma-f` unverändert mit.
- **Workflow:** In `.github/workflows/erkundung-n2n.yml` ist genau ein Matrixeintrag dazugekommen, `paket-kopplungspreis` mit `listdir: char2-allgemein/lean`, dazu die zwei zugehörigen Pfade unter `pull_request` und unter `push`. Sonst ist nichts geändert.
- **Unter `lean/`** ist nichts geändert. Gebaut habe ich in einer Arbeitskopie außerhalb des Repos.
- **In `paket-lemma-f/`** ist nichts geändert.

**Build-Ergebnis (lokal, Lean 4.36.0, Mathlib wie `lean/lake-manifest.json`).**
- Die Workflow-Schritte habe ich mit `.github/scripts/erkundung_pakete.py` in einer frischen Kopie von `lean/` nachgestellt. Die Kopie enthielt nur die fünf gelisteten Dateien.
- `stage`: alle fünf Dateien `COPIED`.
- `lake build YangBounds.BinaryLemmaF YangBounds.BinaryFrameBridge YangBounds.BinaryZeroD YangBounds.BinaryRelationFrobenius YangBounds.BinarySlopeFortyFour`: `Build completed successfully (5417 jobs)`.
- `sorry-check`: `SORRY-COUNT|0`.
- `axiom-report`: `AXIOM-SUMMARY|theorems=91|nonstandard=0`.
- Keine Warnung aus den beiden neuen Modulen.

Maßgeblich ist der Lauf in Actions (Protokoll §5.1.4).

**Toolchain.** `elan` lädt Lean von `release.lean-lang.org`; das ließ das Netz dieser Sitzung nicht zu. Ich habe das Archiv `lean-4.36.0-linux.tar.zst` von den GitHub-Releases von `leanprover/lean4` genommen und als Toolchain `leanprover/lean4:v4.36.0` eingehängt. `lean --version` meldet `4.36.0`, Commit `611c117bfaf7`.

Prüfsummen (sha256) der gebauten Fassung, nach dem letzten Build nicht mehr geändert:
- `paket-kopplungspreis/BinaryRelationFrobenius.lean`: `42d4bfe774db42a0eb087e97b18b498e2af6593e89cf356649379976297e7063`
- `paket-kopplungspreis/BinarySlopeFortyFour.lean`: `fe269e50d6279e018355f95eb718df10befb5863ccf5c05e5302a1b682ce9be9`
- `paket-kopplungspreis-module.txt`: `83720f52e7567d7d60c5266eae87547b286e4be8432e2aa3bc2595eddb4d7955`

## 2. Achsenliste

`#print axioms` gibt lokal (über `gen-axioms`) für jeden der 91 Sätze der fünf Module nur Teilmengen von {`propext`, `Classical.choice`, `Quot.sound`}.

Für diese Hauptsätze lautet die Ausgabe wörtlich `[propext, Classical.choice, Quot.sound]`:
- aus `BinaryRelationFrobenius`: `three_n_le_m_add_relKer`, `frobRel_mem_S`, `frobRel_mem_KOn`, `frobRel_injective`, `three_n_le_m_add_uS`;
- aus `BinarySlopeFortyFour`: `binary_rank_one_sq`, `frobY_of_moves`, `three_n_le_m_add_uS_of_moves`, `binary_slope_length`, `binary_slope_length_add_one`, `slope_44_9_zmod_two`, `slope_44_9_add_one_zmod_two`, `lower_bound_slope_44_9_zmod_two`, `lower_bound_slope_44_9_add_one_zmod_two`.

Die privaten Arithmetiklemmata `slope_arith` und `slope_arith_zero` brauchen nur `[propext, Quot.sound]`.

## 3. Die Sätze im Wortlaut

Namensraum `YangBounds.Slope.Binary`.
- `aVec`, `Om`, `KOn`, `subP1`, `jv`, `Scaled` stammen aus dem Hauptbaum.
- `S8.f0N M` ist H.
- `S4BedingterAusschluss.Jspace M` ist J.
- `Brent.USp M` ist U_S = S ∩ K′ ∩ F^Ω, und `Brent.uS M` ist seine Dimension.
- `FrobWitness`, `BinaryFrame`, `BinaryCoeffs`, `frobWitness_of_moves`, `binary_moving_frame` und `six_n_le_S` stammen aus `paket-lemma-f`.

### 3.1 Definitionen (`BinaryRelationFrobenius.lean`)

`K` ist ein beliebiger Körper, `M : BilinearAlgorithm K 3 2 m r`, `C : Matrix (Fin 3) (Fin 3) K`.

```lean
def ellV (M) (C) (j : Fin 3) : Fin r → K := fun t => ∑ i, C j i * aVec M i t
def compH (M) (j : Fin 3) : (Fin 3 → S8.f0N M) →ₗ[K] (Fin r → K) :=
  (S8.f0N M).subtype.comp (LinearMap.proj j)
def relSum (M) (C) : (Fin 3 → S8.f0N M) →ₗ[K] (Fin r → K) :=
  ∑ j, (LinearMap.mulLeft K (ellV M C j)).comp (compH M j)
def relKer (M) (C) : Submodule K (Fin 3 → S8.f0N M) := LinearMap.ker (relSum M C)
def frobRel (M) (C) : (Fin 3 → S8.f0N M) →ₗ[K] (Fin r → K) :=
  ∑ j, (LinearMap.mulLeft K (ellV M C j * ellV M C j)).comp (compH M j)
def FrobY (M) (C) : Prop :=
  ∀ t, t ∉ Om M → ∃ μ : K, ∀ j, ellV M C j t * ellV M C j t = μ * ellV M C j t
```

Bedeutung:
- ℓ_j = Σ_i C_{ji} a_i;
- σ(h) = Σ_j ℓ_j h_j auf H³, und ℛ = ker σ;
- Q(h) = Σ_j ℓ_j² h_j;
- `FrobY`: Außerhalb von Ω gilt ℓ_j(t)² = μ_t·ℓ_j(t) für ein gemeinsames μ_t.

### 3.2 Die vier Bausteine

**(a)** (hergeleitet)
```lean
theorem three_n_le_m_add_relKer (hs : Scaled M) :
    3 * finrank K (S8.f0N M) ≤ m + finrank K (relKer M C)
```

**(b)** (hergeleitet)
```lean
theorem frobRel_mem_S (hs : Scaled M) (h : Fin 3 → S8.f0N M) :
    frobRel M C h ∈ subP1 M (S4BedingterAusschluss.Jspace M)
```

**(c), allgemeine Form** (hergeleitet)
```lean
theorem frobRel_mem_KOn (hY : FrobY M C) {h : Fin 3 → S8.f0N M} (hh : h ∈ relKer M C) :
    frobRel M C h ∈ KOn (Om M)
```

**(d)** (hergeleitet aus Lemma F, `diag_injective`)
```lean
theorem frobRel_injective (hTwo : (2 : K) = 0) (hs : Scaled M) (hw : FrobWitness M)
    (hC : C.det ≠ 0) : Function.Injective (frobRel M C)
```

**Zusammensetzung (a)–(d)** (hergeleitet)
```lean
theorem three_n_le_m_add_uS (hTwo : (2 : K) = 0) (hs : Scaled M) (hw : FrobWitness M)
    (hC : C.det ≠ 0) (hY : FrobY M C) :
    3 * finrank K (S8.f0N M) ≤ m + Brent.uS M
```

### 3.3 Baustein (c) im bewegten Rahmen (`BinarySlopeFortyFour.lean`)

`alg : BilinearAlgorithm k 3 2 m r`, `M : BilinearAlgorithm (RatFunc k) 3 2 m r`, `F = RatFunc k`.

```lean
theorem binary_rank_one_sq {K : Type u} [Field K] (hTwo : (2 : K) = 0)
    (e : Fin 3 → Fin 2 → K) (he : ∀ a b, e a b * e a b = e a b) (g w : Fin 2 → K)
    (hw : w ≠ 0) (hker : ∀ a, e a 0 * w 0 + e a 1 * w 1 = 0) :
    ∃ γ : K, ∀ a, (e a 0 * g 0 + e a 1 * g 1) * (e a 0 * g 0 + e a 1 * g 1) =
      γ * (e a 0 * g 0 + e a 1 * g 1)

theorem frobY_of_moves (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M)
    (hs : Scaled M) : ∃ C : Matrix (Fin 3) (Fin 3) F, C.det ≠ 0 ∧ FrobY M C

theorem three_n_le_m_add_uS_of_moves (hTwo : (2 : F) = 0) (hb : BinaryFrame alg)
    (hm : Moves alg M) (hs : Scaled M) :
    3 * n M ≤ (m : ℤ) + Brent.uS M
```

`n M` ist dim H (`SlopeDimensions.lean`).

### 3.4 Endsätze

`K` ist ein beliebiger Körper.

```lean
theorem binary_slope_length (hTwo : (2 : K) = 0) {m r : ℕ}
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) : 44 * m ≤ 9 * r
theorem binary_slope_length_add_one (hTwo : (2 : K) = 0) {m r : ℕ} (hm1 : 1 ≤ m)
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) : 44 * m + 1 ≤ 9 * r

theorem slope_44_9_zmod_two {m r : ℕ} (alg : BilinearAlgorithm (ZMod 2) 3 2 m r) :
    44 * m ≤ 9 * r
theorem slope_44_9_add_one_zmod_two {m r : ℕ} (hm : 1 ≤ m)
    (alg : BilinearAlgorithm (ZMod 2) 3 2 m r) : 44 * m + 1 ≤ 9 * r

theorem lower_bound_slope_44_9_zmod_two (m : ℕ) :
    44 * m ≤ 9 * YangBounds.tensorRank (ZMod 2) 3 2 m
theorem lower_bound_slope_44_9_add_one_zmod_two {m : ℕ} (hm : 1 ≤ m) :
    44 * m + 1 ≤ 9 * YangBounds.tensorRank (ZMod 2) 3 2 m
```

- `BilinearAlgorithm K 3 2 m r` ist die Hauptbaum-Definition eines Verfahrens der Länge r für ⟨3,2,m⟩.
- `tensorRank` ist die kleinste solche Länge (`lean/YangBounds/Basic.lean`).
- `BinaryCoeffs` gilt über `ZMod 2` für jedes Verfahren (`binaryCoeffs_zmod_two`, aus `paket-lemma-f`).

## 4. Zuordnung zu Dots Schritten

Prosa: `chatgpt-f2-kopplungspreis-44-9.md`; die Bausteine nach `opus-gegenlesung-kopplungspreis.md`, Teil 2 Punkt 1.

| Dots Schritt | Lean | Beleg |
|---|---|---|
| §1 Rahmen: binäres Verfahren, generische Erweiterung, bewegter Rahmen, Lemma F | `binary_moving_frame`, `frobWitness_of_moves` | übernommen (`paket-lemma-f`) |
| §1 (1): n = 3k + g + d + e aus DIM1/DIM2 | `slope_arith` (privat, `omega`) mit `slope_dimension_identities` und v = n − s | hergeleitet; Hauptbaum-Sätze übernommen |
| §2 ℛ, ρ_H = 3n − k_H, k_H ≤ m | (a) `three_n_le_m_add_relKer`: Bild von σ in J (`ellV_mul_mem_J`), `finrank_Jspace`, Rangsatz | hergeleitet |
| §2 Schritt 1: Q(R) ∈ JP₁ = S | (b) `frobRel_mem_S`: ℓ_j²h_j = ℓ_j·(ℓ_j h_j) mit ℓ_j h_j ∈ J | hergeleitet |
| §2 Schritt 1, Fortsetzung: S ⊆ K′ | `syzygy_dimension` (erste Komponente) in `three_n_le_m_add_uS` | übernommen (Hauptbaum) |
| §2 Schritt 2: auf Y ist a = λP mit binärem P, also Σ a_i² h_i = λ Σ a_i h_i = 0 | (c) `frobRel_mem_KOn` (allgemein) und `frobY_of_moves` mit `binary_rank_one_sq` | hergeleitet |
| §2 „jede Stelle liegt in Y oder Ω“ | `scaled_basics_gen` (Rang 1 oder 2), dort auch Rang 1 ⇔ c₁ = c₂ = 0 | übernommen (Hauptbaum) |
| §2 Schritt 3: Injektivität über Lemma F, Quadrat der Koeffizientenmatrix | (d) `frobRel_injective` mit `diag_injective`, det(C^{[2]}) = det(C)² | hergeleitet; `diag_injective` übernommen |
| §2 (2): ρ_H ≤ u_S | `three_n_le_m_add_uS`: Q eingeschränkt auf ℛ, mit Werten in `USp`, injektiv | hergeleitet |
| §2 u_S + ν ≤ d + q, q ≤ g + d, ν ≥ 0 | `Brent.uS_add_nu_le` mit der Richtung `![1, 0]`, `Brent.qOm_le` | übernommen (Hauptbaum) |
| §2 (K) und 9r ≥ 44m | `slope_arith` (`omega`), dann r′ ≤ r aus der Nullformen-Streichung | hergeleitet |
| §5 d = 0: 6n ≤ dim S, also 2m ≥ 19k | `six_n_le_S`, `decomp_finrank_Kprime`, g = dim K′ − dim S; `slope_arith_zero` | `six_n_le_S` übernommen (`paket-lemma-f`); Rest hergeleitet |
| §5 d > 0: m ≥ 9k + 1 | zweite Komponente von `slope_arith` (aus (K): m ≥ 9k + 2g + d + 3e) | hergeleitet |
| §5 9R ≥ 44m + 1 für m ≥ 1 | `binary_slope_length_add_one`, `lower_bound_slope_44_9_add_one_zmod_two` | hergeleitet |
| §3 (NS), §4 (K+), §5 „+2 ab m = 20“, (B) | — | nicht formalisiert (§7) |

## 5. Abweichungen von der Prosa im Weg, nicht in der Aussage

**ℛ mit den geänderten Werten** (hergeleitet).
- Dot bildet ℛ mit den Werten a in der binären Außenbasis. Opus schlägt R ↦ Σ_j a_j²·(Bh)_j mit einer konstanten Matrix B vor.
- Ich setze ℓ = C·a mit C = adj(Sᵀ) und bilde ℛ = {h ∈ H³ : Σ_j ℓ_j h_j = 0} direkt mit ℓ. Dabei ist S die Matrix aus `BinaryFrame`.
- Für invertierbares C ist dieser Raum zum ursprünglichen ℛ isomorph: Σ_j ℓ_j h′_j = Σ_i a_i h_i mit h = Cᵀh′. Gebraucht wird aber nur dim ℛ ≥ 3n − m. Die gilt direkt, weil ℓ_j H ⊆ J.
- Damit entfällt jede Umrechnung der h-Koordinaten. Q ist einfach h ↦ Σ_j ℓ_j² h_j.

**Die binäre Außenbasis ohne Inverse und ohne Normierung** (hergeleitet).
- Aus `BinaryFrame` und `Moves` folgt A₀(t)·a(t) = ν_t·Sᵀ·L(t) mit L_a(t) = Σ_b c_t(a,b) g_b. Hier ist g die erste Zeile von G = [[1, z], [0, 1]]·T (`gRow`).
- Mit C = adj(Sᵀ) gilt ℓ(t) = λ_t·L(t) mit λ_t = ν_t·det(Sᵀ)/A₀(t).
- Der Faktor λ_t hängt von t ab. Das stört nicht: (c) verlangt nur ℓ_j(t)² = μ_t·ℓ_j(t) für jedes t einzeln, und dann ist μ_t = λ_t·γ_t.

**Das Verschwinden auf Y über einen Kernvektor statt über den Rang von c_t** (hergeleitet).
- Außerhalb von Ω gibt der Hauptbaum c₁ = c₂ = 0, also b = b₀·a (`scaled_basics_gen`).
- Im Rahmen heißt das c_t·w = 0 mit w = T₁ − b₀·g, wobei T₁ die zweite Zeile von T ist. Dazu wird `Sᵀ` gekürzt (`Matrix.eq_zero_of_mulVec_eq_zero`).
- Es ist w ≠ 0. Sonst wäre g₀T₁₁ − g₁T₁₀ = 0, und dieser Ausdruck ist det T.
- `binary_rank_one_sq` macht die Fallunterscheidung aus der Gegenlesung, 1.2 Punkt 2 und Teil 2 (c):
  - w₀ = 0: die zweite Spalte von c_t ist null, γ = g₀;
  - w₁ = 0: die erste Spalte ist null, γ = g₁;
  - sonst sind beide Spalten gleich, γ = g₀ + g₁.
- In allen drei Fällen gilt L_a² = γ·L_a. Dabei wird nur c² = c und 2 = 0 benutzt.

**s = 0 wird nicht benutzt** (hergeleitet). Die Arithmetik braucht nur DIM1, DIM2 mit v = n − s, wie die Gegenlesung 1.1 sagt. `binary_moving_frame` liefert `V0 M = ⊥` zwar mit, der Beweis verwendet es aber nicht.

**Richtung ν.** `uS_add_nu_le` gilt für jede Richtung l. Ich nehme l = (1, 0); gebraucht wird nur ν ≥ 0.

## 6. Die Fassung mit +1

- **Hergeleitet** (`binary_slope_length_add_one`). Aus `slope_arith` folgt im Fall d ≥ 1: m ≥ 9k + 2g + d + 3e ≥ 9k + 1.
- **Fall d = 0:**
  - `six_n_le_S` (übernommen, `paket-lemma-f`) gibt 6n ≤ dim S.
  - Mit dim S = r′ − 3m − g (`decomp_finrank_Kprime` und die Definition von g) und n = 3k + g + e folgt 19k + 7g + 6e ≤ 2m.
  - Bei m ≥ 1 gibt das 9k ≤ m − 1 (`slope_arith_zero`, `omega`).
- **Zusatz:** Zusätzlich gebraucht werden nur `FiberProp M` und `frobWitness_of_moves`. Beides liefert `binary_moving_frame` schon.
- **Grenze:** Bei m = 0 gilt die Fassung mit +1 nicht (R = 0). Daher steht dort die Voraussetzung `1 ≤ m`.

## 7. Offen und nächster Schritt

- **9R ≥ 44m + 2 für m ≥ 20 und (B)** sind nicht formalisiert. Dafür fehlt Dots (K+) aus §4, also ρ_H < dΩ + q bei g = 0 und ρ_H > 0. Der genaue nächste Schritt hat zwei Teile.
  1. **(NS) aus §3:** Die Multiplikation F_ℛ ⊗ P₁ → HP₃ ist injektiv.
     - In Lean wäre das ein Satz über `frobRel` und die Fano-Kubiken a × a^{[2]}.
     - Gebraucht werden: der Kern der Kubikauswertung an F₂³ ∖ 0; die Injektivität von h ↦ Σ(a × b)_i h_i über Θ∘Δ, mit s = 0 (`binary_V0_eq_bot`); die Symmetrie und das Alternieren der Matrix M mit Lemma F.
     - Lean-Anschluss: `frobRel` und `relKer` aus diesem Paket. Die Kubikauswertung ist in `paket-e11-kubik` oder `paket-a10` vielleicht schon teilweise vorhanden; das habe ich nicht geprüft.
  2. **(K+) aus §4:**
     - die Ω-Identität dim M_{Y,0} = g + dΩ + q − u mit dΩ als neuer Lean-Größe;
     - die Fehlertripel E, E′ über `brentU`/`brentQ` und `brent_pair_mem`;
     - die Θ-Injektivität auf J³₀.
- **Gemeinsamer F₂-Eintrag bei Palomar.** Dafür müssten `paket-lemma-f` und dieses Paket in den Hauptbaum portiert werden, und der Aussagen-Abgleich nach §5.1.3 steht aus. Dabei wäre insbesondere zu prüfen:
  - `tensorRank (ZMod 2) 3 2 m` ist der Rang von ⟨3,2,m⟩ über F₂;
  - `slope_44_9_zmod_two` quantifiziert über alle m und r ohne weitere Voraussetzung.
- **Allgemeinere Klasse** (Gegenlesung, Teil 2 Punkt 2). `binary_slope_length` gilt über jedem Körper mit 2 = 0 für Verfahren mit binären α-Koeffizienten in der Standardbasis. Die weitere Klasse „binär bis auf einen gemeinsamen Basiswechsel“ ist nicht ausgeschrieben.
- **Eintrag in `versuche/`:** `versuche/V-KP-LEAN-kopplungspreis.md`. Er hält fest, was nicht formalisiert ist, und die technischen Hinweise.
