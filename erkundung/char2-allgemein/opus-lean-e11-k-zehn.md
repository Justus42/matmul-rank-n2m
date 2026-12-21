Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-k-zehn: der Fall k = 10 von E₁₁ in Lean, Schritt 4 und Rückführung auf die Rang-13-Aussage

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-k-zehn`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-k-zehn.md`.
- **Lesestand:** `e7b79f9` (Merge von Pull Request #1881). Das ist der erste Commit auf der Erstelternlinie von `main`, der den Auftrag enthält. Hinzugefügt wurde er in `8b0bdff`.
- **Verbrauch:** acht Rechenblöcke, jeder unter dreißig Minuten:
  1. Werkzeugkette (Lean 4.36.0 aus dem GitHub-Release, `elan toolchain link`) und Mathlib-Cache;
  2. Bau der Kette von `paket-e11-kubik` samt gebrauchter Hauptbaum-Module;
  3. erste Fassung von `E11KZehn` (Paare in U, Fehlertripel, Θ-Schluss), drei Übersetzungsläufe;
  4. Syzygien in S³ als Kreuzprodukte;
  5. T ⊆ (HP₁)³ und der Schritt von (HP₂)³ nach (HP₁)³;
  6. binäre Punkte auf Y;
  7. Paketlauf wie in Actions mit `sorry`-Prüfung und Achsen-Scan;
  8. Kontrolllauf nach einer Änderung am Modulkommentar.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:** *hergeleitet* (von mir, in Lean oder von Hand), *nachgerechnet* (reine Arithmetik in Lean mit `omega`), *übernommen* (aus der genannten Quelle, nicht neu hergeleitet). Alle Lean-Sätze unten sind hergeleitet und bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Kurzfassung

Ein neues Paket `paket-e11-k-zehn` mit einem Modul `E11KZehn.lean` (596 Zeilen). Es baut über die Bauliste die zwölf unveränderten Dateien von `paket-e11-kubik` mit.

Der Fall (k, L, u) = (10, 18, 2) ist **nicht vollständig** ausgeschlossen. Erreicht ist (hergeleitet, in Lean):

1. **Schritt 4, bedingt auf eine Eingangsaussage.** Aus der Aussage `SyzU` (jede a-Syzygie in U³ ist null) folgt der Ausschluss: Die Fehlertripel verschwinden, also π(aᵢh) = −bᵢh auf Ω, also gibt es keine lineare Relation auf H, Widerspruch zu k = 10 (`k10_excluded`).
2. **Die Rückführung dieser Eingangsaussage auf Astras Rang-13-Aussage.** Dazu gehören ℓ₀ = 0 (`ell_eq_zero`), jede a-Syzygie in S³ ist a × j (`syz_S_eq_cross`) und T = a × H³ ⊆ (HP₁)³. Aus a × j ∈ (HP₂)³ folgt j ∈ (HP₁)³ (`mem_HP1_of_cross`).
3. **Der Anfang von Schritt 1:** Auf Y ist a(t) ein binärer Punkt mit a₀ = 1 (`a_binary_on_Y`).

Der Endsatz lautet: Für binäre Koeffizienten folgt aus der Rang-13-Aussage `CrossY` im Fall k = 10, dass nur (k, L) = (11, 21) bleibt (`e11_k11_of_crossY`). `CrossY` selbst ist offen; das sind Astras §3, zweiter und dritter Absatz (Schritte 1 bis 3). §4 ist nicht begonnen.

## Paket und Bau

Paket `erkundung/char2-allgemein/lean/paket-e11-k-zehn/`, Modulliste `erkundung/char2-allgemein/lean/paket-e11-k-zehn-module.txt`.

| Modul | Inhalt | importiert | Zeilen |
|---|---|---|---:|
| `E11KZehn.lean` | Syzygien als Kreuzprodukte, Paare in U bei ℓ = 0, Fehlertripel, p(h) = −bh auf Ω, keine lineare Relation, binäre Punkte auf Y, E₁₁-Folgerungen | `YangBounds.E11Kubik`, `YangBounds.SlopeTwentyOne` | 596 |

Die Bauliste nennt dreizehn Dateien. Zwölf davon sind unveränderte Dateien vorhandener Pakete:
- `paket-e11`: `MovingSpaces`, `MovingFormal`, `MovingBudget`;
- `paket-lemma-f`: `BinaryLemmaF`, `BinaryFrameBridge`, `BinaryZeroD`;
- `paket-kubik`: `BinaryKubik`;
- `paket-f2-rest`: `BinaryRestProfiles`;
- `paket-m11`: `M11Reduce`;
- `paket-e11-bruecke`: `E11Cubic`, `E11Bridge`;
- `paket-e11-kubik`: `E11Kubik`.

Neu ist nur `E11KZehn.lean`. `SlopeTwentyOne` ist ein Hauptbaum-Modul unter `lean/YangBounds/`.

**Workflow:** In `.github/workflows/erkundung-n2n.yml` steht genau ein neuer Matrixeintrag `paket-e11-k-zehn` (Liste `char2-allgemein/lean`). Dazu kommen die Pfade `erkundung/char2-allgemein/lean/paket-e11-k-zehn-module.txt` und `erkundung/char2-allgemein/lean/paket-e11-k-zehn/**`, je unter `pull_request` und unter `push`. Sonst ist an Workflows nichts geändert. Unter `lean/` und in den vorhandenen Paketen ist nichts geändert.

**Build-Ergebnis (lokal, Schritt für Schritt wie der Workflow):**
- Werkzeugkette: Lean 4.36.0 aus dem GitHub-Release, mit `elan toolchain link` eingebunden. Mathlib aus `lean/lake-manifest.json`, Cache über `lake exe cache get`.
- `erkundung_pakete.py stage`: dreizehn Dateien kopiert.
- `lake build` der dreizehn Module: „Build completed successfully (18427 jobs)“. `E11KZehn` baut ohne Warnungen.
- `erkundung_pakete.py sorry-check`: `SORRY-COUNT|0`.
- Die kopierten Dateien unter `lean/YangBounds/` habe ich danach gelöscht.

Den Lauf in Actions sehe ich erst am Pull Request.

**Achsenliste:** Achsen-Scan des Workflows (`gen-axioms`, `lake env lean`, `axiom-report`) über die dreizehn Module: `AXIOM-SUMMARY|theorems=588|nonstandard=0`. Auf `E11KZehn` entfallen 41 Sätze, mitgezählt die automatisch erzeugten Hilfssätze. Jeder benannte Satz hängt genau an `propext`, `Classical.choice` und `Quot.sound`. Einige automatisch erzeugte `simp`-Hilfssätze hängen nur an `propext`. Es gibt kein `sorryAx`, keine eigenen Axiome und kein `native_decide`.

## Sätze im Wortlaut

Belegart: hergeleitet (Lean), wenn nicht anders vermerkt. Namensraum `YangBounds.E11KZehn`. `Dsp`, `Usp`, `Gmap` stammen aus `R328`. `uOnH`, `wOnH`, `piA1`, `piA2`, `mixSyz`, `brentU`, `brentQ`, `ell` stammen aus `Slope.Brent`. `H M` steht für `S8.f0N M`, `V` für `Fin r → K`.

### Syzygien als Kreuzprodukte (allgemein)

`K` ein Körper, `A` eine endlichdimensionale kommutative `K`-Algebra, `a : Fin 3 → A`.

```lean
theorem finrank_ker_cross_le (h0 : a 0 = 1) (J : Submodule K A) :
    finrank K ↥(piU 3 J ⊓ LinearMap.ker (MovingFrame.cross K a)) ≤ finrank K (Hsp a J)
theorem map_cross_eq (h0 : a 0 = 1) (J : Submodule K A)
    (hdim : finrank K (Tsp a (mulP1 a J)) + finrank K (Hsp a J) ≤ 3 * finrank K J) :
    (piU 3 J).map (MovingFrame.cross K a) = Tsp a (mulP1 a J)
```

### Paare und Fehlertripel (fester Rahmen, beliebige Charakteristik)

`M : BilinearAlgorithm K 3 2 m r`.

```lean
theorem fst_Y_zero (hℓ : Slope.Brent.ell M = 0) {p : V × V} (hp : p ∈ Dsp M) :
    onSet (Yset M) p.1 = 0
theorem pair_mem_U (hs : Scaled M) (hℓ : Slope.Brent.ell M = 0) {p : V × V}
    (hp : p ∈ Dsp M) : p.1 ∈ Usp M ∧ p.2 ∈ Usp M

def SyzU : Prop :=
  ∀ s : Fin 3 → V, (∀ i, s i ∈ Usp M) → ∑ i, aVec M i * s i = 0 → s = 0

theorem uOnH_e1 (h : H M) :
    uOnH M ![1, 0] h = piA1 M h - aVec M 1 * R328.piN M h + cVec M 1 * (h : V)
theorem uOnH_e2 (h : H M) :
    uOnH M ![0, 1] h = piA2 M h - aVec M 2 * R328.piN M h + cVec M 2 * (h : V)
theorem wOnH_e1 (h : H M) :
    wOnH M ![1, 0] h = bVec M 0 * piA1 M h - (aVec M 1 * bVec M 0 + cVec M 1) * R328.piN M h
theorem wOnH_e2 (h : H M) :
    wOnH M ![0, 1] h = bVec M 0 * piA2 M h - (aVec M 2 * bVec M 0 + cVec M 2) * R328.piN M h
theorem dir_pair_mem (hs : Scaled M) (l : Fin 2 → K) (h : H M) :
    (uOnH M l h, wOnH M l h) ∈ Dsp M
theorem errors_zero (hs : Scaled M) (hℓ : Slope.Brent.ell M = 0) (hU : SyzU M) (h : H M) :
    uOnH M ![1, 0] h = 0 ∧ uOnH M ![0, 1] h = 0 ∧
      wOnH M ![1, 0] h = 0 ∧ wOnH M ![0, 1] h = 0
theorem c_ne_zero_on_Om (hs : Scaled M) {t : Fin r} (ht : t ∈ Om M) :
    cVec M 1 t ≠ 0 ∨ cVec M 2 t ≠ 0
theorem delta_zero_on_Om (hs : Scaled M) (hℓ : Slope.Brent.ell M = 0) (hU : SyzU M) (h : H M)
    {t : Fin r} (ht : t ∈ Om M) :
    R328.piN M h t + bVec M 0 t * (h : V) t = 0 ∧
      piA1 M h t + bVec M 1 t * (h : V) t = 0 ∧
      piA2 M h t + bVec M 2 t * (h : V) t = 0
theorem relation_zero (hs : Scaled M)
    (hδ : ∀ h : H M, ∀ t ∈ Om M, R328.piN M h t + bVec M 0 t * (h : V) t = 0 ∧
      piA1 M h t + bVec M 1 t * (h : V) t = 0 ∧ piA2 M h t + bVec M 2 t * (h : V) t = 0)
    {j : Fin 3 → V} (hj : ∀ i, j i ∈ H M) (hsum : j 0 + aVec M 1 * j 1 + aVec M 2 * j 2 = 0) :
    j = 0
```

### Punkte auf Y (bewegter Rahmen)

`alg : BilinearAlgorithm k 3 2 m r`, `M : BilinearAlgorithm (RatFunc k) 3 2 m r`.

```lean
theorem idem_cases (hbin : ∀ x : k, x * x = x) (x : k) : x = 0 ∨ x = 1
theorem a_binary_on_Y (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    {t : Fin r} (ht : t ∈ Yset M) (i : Fin 3) :
    ∃ e : k, e * e = e ∧ aVec M i t = algebraMap k (RatFunc k) e
```

### E₁₁

`alg : BilinearAlgorithm k 3 2 11 54`, `M : BilinearAlgorithm (RatFunc k) 3 2 11 54`. `HP₁ᴱ`, `HP₂ᴱ` sind wie in `E11Kubik` die `mulP1`-Iterierten von `Hsp (aVec M) (Jspace M)`. `hP` steht für die Profilhypothese aus `NoProfile11`.

```lean
theorem ell_eq_zero (hs : Scaled M) (hP : …) (hu : Slope.Brent.uDim M = 2) :
    Slope.Brent.ell M = 0

def CrossU : Prop :=
  ∀ j ∈ piU 3 (Jspace M), (∀ i, MovingFrame.cross (RatFunc k) (aVec M) j i ∈ Usp M) →
    MovingFrame.cross (RatFunc k) (aVec M) j = 0
theorem syz_S_eq_cross (hm : Slope.Moves alg M) (hs : Scaled M) (hP : …) :
    (piU 3 (Jspace M)).map (MovingFrame.cross (RatFunc k) (aVec M)) =
      Tsp (aVec M) (mulP1 (aVec M) (Jspace M))
theorem syzU_of_crossU (hm : Slope.Moves alg M) (hs : Scaled M) (hP : …) (hC : CrossU M) :
    SyzU M

theorem Tsp_le_HP1 (hm : Slope.Moves alg M) (hs : Scaled M) (hP : …) :
    Tsp (aVec M) (Jspace M) ≤ piU 3 HP₁ᴱ
theorem mem_HP1_of_cross (hm : Slope.Moves alg M) (hs : Scaled M) (hP : …)
    {j : Fin 3 → Fin 54 → RatFunc k} (hj : j ∈ piU 3 (Jspace M))
    (h1 : MovingFrame.cross (RatFunc k) (aVec M) j 1 ∈ HP₂ᴱ)
    (h2 : MovingFrame.cross (RatFunc k) (aVec M) j 2 ∈ HP₂ᴱ) : j ∈ piU 3 HP₁ᴱ

def CrossY : Prop :=
  ∀ j ∈ piU 3 HP₁ᴱ, (∀ i, onSet (Yset M) (MovingFrame.cross (RatFunc k) (aVec M) j i) = 0) →
    MovingFrame.cross (RatFunc k) (aVec M) j = 0
theorem crossU_of_crossY (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : …) (hk : finrank (RatFunc k) HP₁ᴱ = 10) (hL : finrank (RatFunc k) HP₂ᴱ = 18)
    (hu : Slope.Brent.uDim M = 2) (hY : CrossY M) : CrossU M

theorem k10_excluded (hm : Slope.Moves alg M) (hs : Scaled M) (hP : …)
    (hk : finrank (RatFunc k) HP₁ᴱ = 10) (hu : Slope.Brent.uDim M = 2) (hU : SyzU M) : False
theorem e11_k11_of_syzU (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : …)
    (hU : finrank (RatFunc k) HP₁ᴱ = 10 → finrank (RatFunc k) HP₂ᴱ = 18 →
      Slope.Brent.uDim M = 2 → SyzU M) :
    finrank (RatFunc k) HP₁ᴱ = 11 ∧ finrank (RatFunc k) HP₂ᴱ = 21
theorem e11_k11_of_crossU …  -- dieselbe Aussage mit CrossU M statt SyzU M
theorem e11_k11_of_crossY …  -- dieselbe Aussage mit CrossY M statt SyzU M
```

`CrossY` und `SyzU` sind als Voraussetzungen benannt, nicht bewiesen.

## Zuordnung zu den Prosaschritten

Quelle der Gliederung (übernommen als Gliederung, nicht als gegeben): `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §3 und mein Abschnitt „Nächster Abschnitt“ in `opus-lean-e11-kubik.md`. Die Schritte 1 bis 4 sind die dort genannten.

| Prosa | Lean | Belegart / Abweichung |
|---|---|---|
| §3, vierter Absatz: „Für h∈H setze p(h)=(π(aᵢh))ᵢ. Die beiden Fehlertripel u(h)=a×p(h)+(a×b)h, w(h)=b×p(h) liegen komponentenweise in S nach Brent … und bilden Paare wie in §2.“ | `dir_pair_mem`, `uOnH_e1`, `uOnH_e2`, `wOnH_e1`, `wOnH_e2`; für die nullte Komponente `brent_pair_mem` und `brentU_mix`, `brentQ_mix` (Hauptbaum, übernommen) | hergeleitet. Im Hauptbaum heißen die Komponenten u_λ(h), w_λ(h) für λ = (1,0), (0,1) (`uOnH`, `wOnH`) und das Brent-Paar der gemischten Syzygie (0, a₂h, −a₁h). Mit δᵢ(h) = π(aᵢh) + bᵢh gilt a × δ = (m, −u₂, u₁) und b × δ = (q, −w₂, w₁). Das Vorzeichen δ = p + bh ist das für beliebige Charakteristik. Über F₂ ist es Astras p − bh. |
| ebd.: „Weil ℓ₀=0, liegen beide in U³.“ | `ell_eq_zero`, `fst_Y_zero`, `pair_mem_U` | hergeleitet. ℓ ist im Hauptbaum dim M_Y mit M_Y = {f ∈ K′_Y : b₀f ∈ C_Y}, und `ell_eq` gibt ℓ = g + d + q − u. Mit g = 0, d = 1, q ≤ 1 (`qOm_le`) und u = 2 folgt ℓ = 0 (nachgerechnet, `omega`). Ein Paar (x, y) ∈ D hat x_Y ∈ M_Y, also x_Y = 0, dann y_Y = b₀x_Y = 0. Beide liegen in K′ ∩ F^Ω = U. |
| ebd.: „Für u(h) gilt a·u(h)=0. Jede solche Syzygie in S³ ist a×j für j∈J³. Der Bildrang ist 3m−4 (Kern aH), gleich 3 dim S−dim C.“ | `finrank_ker_cross_le`, `map_cross_eq`, `syz_S_eq_cross` | hergeleitet. Der Kern von a× auf J³ bettet über j ↦ j₀ in H ein, da ein Kerntripel j₀·a ist. Arithmetik 29 + 4 ≤ 33 nachgerechnet (dim S = 21, dim C = 34, dim J = 11, dim H = 4 aus `e11_data`). |
| ebd.: „Liegt a×j in (HP₂)³, so gehört j schon zu (HP₁)³. Sonst hätten … höchstens eine unabhängige Projektion.“ | `Tsp_le_HP1`, `mem_HP1_of_cross` | hergeleitet, mit kürzerem Schluss als bei Astra. Bei E₁₁ ist T = a × H³: beide haben Dimension zwölf, und a× ist injektiv auf H³. Also liegt T in (HP₁)³, und die Projektion von T modulo HP₁ ist null (Astra: höchstens eins). Aus (a×j)₂ = j₁ − a₁j₀ = Σ aₗxₗ mit x ∈ (HP₁)³ entsteht die Relation (j₁ − x₀, −j₀ − x₁, −x₂) ∈ T. Daraus folgen j₀, j₁ ∈ HP₁, aus der ersten Komponente ebenso j₂. Die nullte Komponente wird nicht gebraucht. |
| ebd.: „Damit verschwindet u(h) nach dem vorigen Absatz. Aus a·w(h)=b·u(h) folgt ebenso w(h)=0.“ | `CrossY`, `crossU_of_crossY`, `syzU_of_crossU`, `errors_zero` | hergeleitet **bis auf `CrossY`**. „Der vorige Absatz“ ist Astras Rang-13-Aussage, in Lean die benannte Voraussetzung `CrossY`. U ⊆ HP₂ stammt aus `e11_k10_sharp` (Paket `paket-e11-kubik`). Die Identität a·(b × δ) = −b·(a × δ) steht als `linear_combination` im Beweis von `errors_zero`. |
| §3, fünfter Absatz: „Auf Ω folgt p(h)=b h, da die Differenz parallel zu a und zu b ist.“ | `c_ne_zero_on_Om`, `delta_zero_on_Om` | hergeleitet. Aus u₁ = u₂ = 0 folgt δᵢ = aᵢδ₀. Aus w₁ = w₂ = 0 folgt dann cᵢδ₀ = 0 (i = 1, 2), und auf Ω ist (c₁, c₂) ≠ 0. |
| ebd.: „Für jede lineare Relation a·j=0 mit j∈H³ ergibt Anwendung von π damit b·j=0 auf Ω, auf Y gilt dies ohnehin. Die Injektivität von Θ auf T verbietet die Relation. Das schließt k=10 aus.“ | `relation_zero`, `k10_excluded` | hergeleitet. π ist linear auf J (`piJ`), also gilt Σπ(aᵢjᵢ) = 0, und auf Ω ist das −Θ(j). Auf Y ist bᵢ = aᵢb₀. Mit Θ injektiv auf T (`decomp_gen`, Hauptbaum, übernommen) folgt T ∩ H³ = 0, also dim HP₁ = 12 (`finrank_Tsp`) gegen k = 10. Der Schluss braucht k = 10 nur über u = 2 (ℓ = 0) und über `SyzU`. |
| §3, zweiter Absatz, Anfang: die sieben binären Punkte P | `a_binary_on_Y` | hergeleitet. Abweichung: Siehe den Befund unten. |
| §3, zweiter Absatz ab „Kubiken trennen die sieben Punkte“, dritter Absatz (Rang-13-Rechnung) | — | **nicht formalisiert**. Inhalt der Voraussetzung `CrossY`. |
| §§4–6 | — | **nicht begonnen** (der erste Absatz von §4 steht als `e11_frame_k11` in `paket-e11-bruecke`). |

**Zur Reihenfolge:** Der Auftrag nennt die Schritte 1 bis 4 in dieser Reihenfolge. Ich habe Schritt 4 zuerst gebaut, weil er den ganzen Ausschluss auf eine einzige Aussage zurückführt. Diese Aussage lässt sich über die Sätze oben bis auf Astras Rang-13-Aussage verkürzen. Die Schritte 1 bis 3 haben damit ein genaues Ziel: `CrossY M` im Fall (10, 18, 2).

## Befund zu den Punkten auf Y (hergeleitet)

`a_binary_on_Y`: Im Lean-Rahmen `Slope.Moves` ist aᵢ(t) = (Aᵢ + zBᵢ)/(A₀ + zB₀), und `Moves.a0_ne_zero` verlangt A₀ + zB₀ ≠ 0 an jeder Stelle. An einer Rang-eins-Stelle sind die binären Spalten A_t und B_t parallel. Daraus folgt bᵢA₀ = aᵢB₀ über k. Also ist a(t) selbst ein binärer Vektor (ohne z) mit a₀ = 1.

Auf Y treten im Lean-Rahmen daher nur die **vier** Punkte (1, x, y) mit x, y ∈ {0, 1} auf, nicht sieben. Die drei Punkte mit erster Koordinate null sind durch `a0_ne_zero` ausgeschlossen. Astra rechnet mit sieben Punkten „bis auf gemeinsamen Basiswechsel“ (§2) und „nach Rücknahme der Skalierungen“ (§3). Ob Astras Zählung Σ dim D_P = 16 und die Aussage über die Quadriken im Lean-Rahmen mit vier Punkten unverändert gelten oder angepasst werden müssen, habe ich nicht geprüft. Für die Formalisierung ist der Rahmen mit vier Punkten einfacher: Auf Y gilt aᵢ² = aᵢ. Ein Monom hängt dort also nur von seinem Träger ab, und schon P₂ trennt die vier Punkte (1, a₁, a₂, a₁a₂).

## Nächster Abschnitt (genau benannt)

Zu beweisen ist `CrossY M` im Fall (k, L, u) = (10, 18, 2). Dann folgt mit `e11_k11_of_crossY` und `e11_cases_F2` über F₂: (k, L) = (11, 21). Die Aussage lautet: Für j ∈ (HP₁)³ mit (a × j)_Y = 0 gilt a × j = 0. Vorhanden sind `e11_k10_sharp` ((HP₂)_Y = (HP₃)_Y, Dimension 16, HP₂ ∩ F^Ω = U, HP₃ ∩ F^Ω = λ⁻¹Z₄) und `a_binary_on_Y`. In dieser Reihenfolge:

1. **Punktzerlegung auf Y im Vier-Punkte-Rahmen.** Für jeden der vier Punkte P = (1, x, y) die Stellenmenge Y_P (Hauptbaum `fiber`, `chi`) und D_P = Spann der Auswertungen von H auf Y_P. Zu zeigen ist (HP₂)_Y = ⊕_P (H)_{Y_P}, also Σ dim D_P = 16. Werkzeug: Auf Y gilt aᵢ² = aᵢ, und die Indikatoren der vier Punkte sind Polynome vom Grad ≤ 2 in a (chi-Indikatoren als P₂-Ausdrücke).
2. **Lokale Rangverluste von R₁, R₂.** T ∩ H³ hat Dimension zwei (k = 10). Die Bilder der beiden Relationen an den Punkten P und die Rangverlust-Summe b = 2 sind wie bei Astra zu übertragen. Das Widerspruchsargument über Q₁R₁ + Q₂R₂ ist an die vier Punkte anzupassen. Statt der drei Fano-Kubiken dient λ⁻¹Z₄ = HP₃ ∩ F^Ω (`e11_k10_sharp`), mit Injektivität `normalMap_injOn`.
3. **Die Rang-13-Rechnung** für j ∈ (HP₁)³ als lineare Matrix in a auf den vier H-Koordinaten: eine endliche Rangrechnung über F₂ (`decide`), danach Skalarerweiterung. Mit vier statt sieben Punkten ändert sich die Testmenge der Paare (P, h). Rang und Kern sind neu nachzurechnen.

Danach §4 ab dem zweiten Absatz (u = 2 bei k = 11), §5 und §6.

## Technisches

- **Vorzeichen.** Der Hauptbaum hat ψ(h) = (π(h) + b₀h)|_Ω und u_λ = π(ℓh) − ℓπ(h) + c_λh. Mit δᵢ = π(aᵢh) + bᵢh werden alle Identitäten charakteristikfrei; über F₂ ist das Astras p − bh. In `linear_combination` mit Hypothesen der Form `0 = E` sind die Koeffizienten zu negieren.
- **`onSet_mul`** (Hauptbaum, `SlopeSixteen`): `onSet X (b * v) = b * onSet X v`, in Vorwärtsrichtung umschreiben.
- **Mehrdeutiges `cross_apply`:** Wie in `E11Kubik` ist `MovingFrame.cross_apply` auszuschreiben. Mathlib hat `_root_.cross_apply` für `crossProduct`.
- **`LinearMap.mem_ker`** greift auf `Tsp`-Mitgliedschaft nicht per `rw`, weil das Ziel als Koerzion von `ker` erscheint. Abhilfe ist `change lin K a s = 0`.
- `field_simp` benutzt Ungleichungen aus dem Kontext (`hne` in `a_binary_on_Y`); die Hilfsaussage nicht löschen, obwohl sie unbenutzt aussieht.

## Dateien dieses Auftrags

- `erkundung/char2-allgemein/lean/paket-e11-k-zehn/E11KZehn.lean`
- `erkundung/char2-allgemein/lean/paket-e11-k-zehn-module.txt`
- `.github/workflows/erkundung-n2n.yml` (ein Matrixeintrag samt Pfaden)
- `versuche/V-E11Z-LEAN-e11-k-zehn.md`
- dieser Bericht

## Gelesen

- `CLAUDE.md`;
- `versuche/` nach Titel, ganz gelesen `V-E11L-LEAN-e11-raeume.md`, `V-E11B-LEAN-e11-bruecke.md`, `V-E11K-LEAN-e11-kubik.md` und `README.md`;
- der Auftrag und `opus-lean-e11-kubik.md`;
- `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §§1–4;
- `paket-e11-kubik/E11Kubik.lean` (ganz), aus `paket-e11-bruecke` `E11Cubic.lean` (Kreuzprodukt) und `E11Bridge.lean` (`e11_data`, `J30_eq`), aus `paket-e11/MovingSpaces.lean` die Definitionen und Satzköpfe;
- im Hauptbaum die benutzten Definitionen und Sätze aus `K327Defs.lean`, `R328Defs.lean`, `R328D.lean`, `Fam3K3.lean` (`piJ`), `FamBrent.lean` (`decomp_gen`), `FamBasics.lean`, `SlopeFrame.lean` (`Moves`), `SlopeBrentFixed.lean` (`brentU`, `brentQ`, `brent_pair_mem`, `directional_d2`), `SlopeBrentMoving.lean`, `SlopeQuadratic.lean` (`psi`, `uOnH`), `SlopePairSpace.lean` (`uOnH_eq`, `wOnH_eq`, `mixSyz`, `brentU_mix`, `brentQ_mix`, `qOm_le`), `SlopeRestProfiles.lean`, `SlopeTwentyOne.lean`, `SlopeSixteen.lean` (`MY`, `ell`, `ell_eq`, `onSet_mul`);
- `.github/workflows/erkundung-n2n.yml`; `.github/scripts/erkundung_pakete.py` (benutzt).

`PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen; der Auftrag liegt außerhalb der Stufen.
