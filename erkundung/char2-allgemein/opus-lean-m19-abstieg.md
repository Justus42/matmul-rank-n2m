Außerhalb der Stufen, ungeprüft, kein Status.

# R_F₂(⟨3,2,19⟩) ≥ 94 in Lean: der binäre Abstieg von H (Baustein 3, Punkte 1 bis 3)

- **Autor:** Claude Code (Opus).
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-m19-abstieg.md`, Auftragsnummer `opus-lean-m19-abstieg`.
- **Lesestand:** `2d29169` (`2d2916918e62f3f8237895652245a28e53f5851d`). Das ist der erste Commit auf `main` mit der Auftragsdatei. Gearbeitet habe ich an `d03b1ee` (Merge von #2005), der `2d29169` enthält. Vor dem Bericht stand `origin/main` bei `0558e8a` (#2006). Der Unterschied betrifft keine Datei dieses Auftrags.
- **Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Neun Rechenblöcke, jeder unter 30 Minuten:
  1. Toolchain, Mathlib-Cache und Bau des vorhandenen Pakets `paket-m19`;
  2. `BinaryDescentRank` (Rang unter Körpererweiterung);
  3. Teil A von `BinaryDescentM19` (Fehlertripel und π-Identitäten in der straffen Lage);
  4. Teil C, Grundlagen (System 𝓜, Rahmenrechnung);
  5. Teil C, Abstieg (`descent_iff`);
  6. Teil C, Isomorphie und binäre Basis;
  7. Teil B (binäre Rahmendaten aus `BinaryFrameAB`);
  8. Endsatz `binary_descent_m19` und Linter-Warnungen;
  9. der nachgestellte Workflow-Lauf.
- **Belegarten:**
  - *hergeleitet*: eigener Beweis, in Lean ausgeführt, oder eigene Rechnung in Prosa (dann ausdrücklich „nicht in Lean“);
  - *nachgerechnet*: eine fremde Herleitung, die ich in Lean nachgebaut habe;
  - *übernommen (Fundstelle)*: ein Lean-Satz des Hauptbaums oder eines Erkundungspakets, den ich benutze und nicht neu geprüft habe.
  - Alle Aussagen unten sind behauptet. Geprüft ist nichts. Der Lauf in GitHub Actions startet mit dem Pull Request.
- **Gelesen:**
  - `CLAUDE.md`, der Auftrag, unter `versuche/` die Einträge `V-M19-LEAN-m19.md` und `V-M19S-LEAN-m19-straff.md`. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Der Auftrag liegt außerhalb der Stufen.
  - Prosa: `opus-lean-m19-straff.md` (ganz, Plan §4), `opus-lean-m19.md`, `chatgpt-m19-f2-kopplungspreis-abschluss.md` §2, `moonshots/3213-fanokern/chatgpt-3213-modulprofil-13-5-ausschluss.md` §2, der Auftrag `auftrag-opus-lean-e11-anschluss.md` (für Hinweis 2).
  - Lean: das Paket `paket-m19` (alle Module), `paket-kopplungspreis/BinarySlopeFortyFour.lean` (`frobY_of_moves`), `paket-lemma-f/BinaryFrameBridge.lean`, dazu die benutzten Definitionen des Hauptbaums (`Fam3.jL`, `Fam3.piJ`, `R328.piN`, `R328.piNl`, `S8.f0N`, `Om`, `Yset`, `Brent.a_mul_H_mem_J`, `syzA`, `brentU`, `brentQ`).

# Teil 1

## 0. Kurzantwort

1. **Der Endsatz `94 ≤ tensorRank (ZMod 2) 3 2 19` steht nicht.** Es steht der erste, größere Teil des binären Abstiegs (Baustein 3, Punkte 1 bis 3 aus `opus-lean-m19-straff.md` §4). Es fehlen das τ-System (Punkt 4), der binäre Teil der Punktkerne (Punkt 5) und die augmentierten Zeilen (Baustein 5). §4 nennt den nächsten Schritt.
2. **Neuer Endsatz dieses Auftrags, `binary_descent_m19`.** Jeder binäre Algorithmus für ⟨3,2,19⟩ der Länge ≤ 93 liefert die straffe Lage aus `tight_m19_AB` mit binären Rahmendaten D und den π-Identitäten auf Ω und Y. Dazu liefert er sechs binäre Lösungen B₀, …, B₅ des Systems 𝓜, deren Bilder h(B_ν) eine Basis von H sind.
3. **Hinweis 2 (Rang unter Körpererweiterung): ja.** Der Abstieg lässt sich genau so schreiben. Den Satz habe ich allgemein gebaut (`BinaryDescentRank.lean`, nur Mathlib): Für eine Matrix A über k und eine Körpererweiterung L/k gilt dim_L ker(A_L) = dim_k ker A, und ker(A_L) hat eine k-Basis. Er ist für `opus-lean-e11-anschluss` ohne Änderung verwendbar.
4. **Hinweis 1 (K_P ⊗ F = H_P⁰): offen, und er streicht die Wand nicht ganz.** Die Gleichheit ist gleichwertig damit, dass π(h) auf Y_P für jedes h ∈ H_P⁰ verschwindet. Das habe ich weder gezeigt noch widerlegt. Auch wenn sie gilt, fällt nur die Komplementkoordinate weg. Eine Wand kann dann noch innerhalb eines Punktblocks entstehen, wenn dort `indep` verletzt ist. §1 führt das aus.
5. **Bausteine:**

| Baustein (Plan §4) | Ergebnis | Modul | Belegart |
|---|---|---|---|
| Rang unter Körpererweiterung (Hinweis 2) | **steht** | `BinaryDescentRank.lean` | hergeleitet; Mathlib-Eingang `linearIndependent_algebraMap_comp_iff` übernommen |
| 3.1 binäre Rahmendaten (c_t, e_t, u, w, λ_t) | **steht** | `BinaryDescentM19.lean`, Teil B (`frameData_of_moves`) | hergeleitet; `BinaryFrameAB` aus #2003 übernommen |
| 3.2 System 𝓜 über `ZMod 2` | **steht** | Teil C (`sysMat`) | hergeleitet, nach 13.5 §2 |
| 3.3 𝓜 ⊗ F ≅ H, binäre Basis, dim 6 | **steht** | Teil A und C (`descent_iff`, `binary_basis_H`), Endsatz `binary_descent_m19` | hergeleitet; `tight_m19_AB`, `Fam3.jL_injective`, `Brent.a_mul_H_mem_J` übernommen |
| binäres η auf Ω | **steht** | Teil C (`eta_omega`) | hergeleitet |
| 3.4 τ-System (1), Eichung ≅ HP₁ | **steht nicht**, nicht begonnen | – | – |
| 3.5 binärer Teil der Punktkerne (K_P, `LocalImage`) | **steht nicht**, nicht begonnen | – | – |
| 5. augmentierte Zeilen, `no_tight_m19` | **steht nicht**; vorhanden ist nur `image_rank_six` aus #1997 | – | – |

6. **Achsen:** Der nachgestellte Workflow-Lauf meldet 504 Sätze in 15 Modulen, keiner mit einem Axiom außer `propext`, `Classical.choice` und `Quot.sound`. Auf die zwei neuen Module entfallen 20 (`BinaryDescentRank`) und 77 (`BinaryDescentM19`) Einträge, mitgezählt die von Lean erzeugten Hilfssätze. Die 407 Einträge der 13 vorhandenen Module sind unverändert.

## 1. Die beiden Hinweise des Auftrags

### Hinweis 1: Gilt K_P ⊗ F = H_P⁰?

Hergeleitet, nicht in Lean. Bezeichnungen wie in `BinaryDescentM19.lean`.

- K_P sei wie im Plan {B ∈ 𝓜 : ρ_t(B) = 0 für t ∈ Y_P}. Auf Y hat c_t Rang 1 (`c_minor_Y`), also c_t = γ ε_tᵀ. Das System erzwingt G_t(B) = γ ρ_t(B)ᵀ.
- Aus `jv_row_mul` und `piv_row_mul` folgt dann: q(B_i)(t)·δ und p(B_i)(t)·δ sind γ_i mal einer festen Kombination von ρ_t(B) mit u bzw. w. Wegen δ ≠ 0 gilt ρ_t(B) = 0 genau dann, wenn q(B_i)(t) = 0 und p(B_i)(t) = 0 für alle i.
- Mit q(B_i) = ℓ_i h und der π-Identität auf Y (`pi_Y_tight`, π(a_i h) = a_i π(h)) heißt das: h(t) = 0 und π(h)(t) = 0.
- Die Bedingung ρ_t = 0 auf Y_P ist wieder ein lineares System mit binären Koeffizienten. Nach dem Rangsatz ist daher K_P ⊗ F ≅ {h ∈ H : h = 0 und π(h) = 0 auf Y_P} ⊆ H_P⁰.
- **Also: K_P ⊗ F = H_P⁰ genau dann, wenn π(h) auf Y_P für jedes h ∈ H_P⁰ verschwindet.** Eine Zeile, die das erzwingt, kenne ich nicht. Gezeigt oder widerlegt habe ich es nicht.
- **Folge für die Wand.** Gilt die Gleichheit, so ist H = ⊕_P K_P ⊗ F (`point_kernels_tight`). Eine angepasste Basis hat dann nur lokale Koordinaten, die Komplementkoordinate fällt weg.
  - `LocalImage` verlangt für lokale Koordinaten zusätzlich `indep`: Die Werte cross(P, v_i(P)) sind für die Koordinaten am Punkt P linear unabhängig.
  - Ist `indep` in einem Block verletzt, so verschwindet eine Kombination auch an P selbst. Diese Koordinate ist an keinem Punkt lokal und hat Wandform.
  - `wall` und `wall_unique` fallen also nur zusammen mit einem Beweis von `indep` weg. Diesen Beweis habe ich nicht. In der Bildreduktion von Baustein 5 bleiben beide deshalb vorerst nötig.

### Hinweis 2: Abstieg als Rang unter Körpererweiterung

Ja. So ist er gebaut:

- `BinaryDescentRank.lean` (allgemein, k ⊆ L Körper, A : Matrix κ ι k, ι endlich):
  - `finrank_ker_map`: dim_L ker(A_L) = dim_k ker A;
  - `ker_map_eq_span`: ker(A_L) wird von den Bildern von ker A aufgespannt;
  - `exists_basis_ker_map`: Es gibt v₁, …, v_d mit A v_j = 0, d = dim_k ker A, die über k und über L linear unabhängig sind und ker(A_L) aufspannen.
  - Der Beweis geht über `finrank_span_map` (eine k-unabhängige Familie bleibt über L unabhängig, Mathlib `linearIndependent_algebraMap_comp_iff`) und eine Rangungleichung für das Spaltenbild.
- H selbst ist kein Kern einer binären Matrix: Die Rahmendaten u, w, λ_t und C sind generisch. Binär ist erst das System 𝓜 in den Unbekannten Y ∈ (F¹⁹)³ mit Y_i = q⁻¹(ℓ_i h).
  - `descent_iff` zeigt: Y löst 𝓜 über F genau dann, wenn h(Y) ∈ H und q(Y_i) = ℓ_i h(Y).
  - Die Abbildung Y ↦ h(Y) ist auf den Lösungen injektiv und trifft ganz H.
  - Danach ist der Abstieg Buchführung (`binary_basis_H`).
- Für `opus-lean-e11-anschluss`: `BinaryDescentRank.lean` hängt nur an Mathlib und steht im Namensraum `YangBounds.Descent`. Er lässt sich ohne Änderung in eine andere Bauliste aufnehmen.

## 2. Die Module

### 2.1 `BinaryDescentRank.lean` (hergeleitet)

| Satz | Aussage |
|---|---|
| `bc`, `bc_injective`, `mulVec_bc` | Koeffizientenweise Einbettung k^ι → L^ι; sie vertauscht mit A |
| `linearIndependent_bc` | k-unabhängig ⇔ L-unabhängig nach Einbettung |
| `finrank_span_map` | dim_L span_L(W) = dim_k W |
| `finrank_range_le_map` | dim_L Bild(A_L) ≤ dim_k Bild(A) |
| `finrank_ker_map`, `ker_map_eq_span`, `exists_basis_ker_map` | wie in §1 |

### 2.2 `BinaryDescentM19.lean`

**Teil A (hergeleitet; Eingänge aus `paket-m19` und dem Hauptbaum übernommen).** In der Lage `BinaryFrame`, `Moves`, `Scaled`, g = d = 0, Charakteristik 2:
- `tight_errors`: ν(direction i) = 0, und beide Fehlertripel der Koszul-Syzygien verschwinden.
- `pi_omega_tight`: Auf Ω gilt π(h) = b₀h, π(a₁h) = b₁h und π(a₂h) = b₂h. Die Vorzeichen fallen in Charakteristik 2 weg.
- `pi_Y_tight`: Auf Y gilt π(a_i h) = a_i π(h).

**Teil B (hergeleitet).** `frameData_of_moves`: Aus `BinaryFrameAB alg` und `Moves alg M` folgt mit C = adj(Sᵀ) eine Struktur `FrameData M C`:
- u = T₀ + zT₁, w = T₁, δ = u₀w₁ + u₁w₀ ≠ 0;
- ℓ(t) = λ_t c_t u und ℓᵇ(t) = λ_t c_t w mit binärem c_t und λ_t ≠ 0;
- q_k(t)·δ = e_t(0,k)u₁ + e_t(1,k)u₀ und p_k(t)·δ = e_t(0,k)w₁ + e_t(1,k)w₀ mit binärem e_t.

Die Bits liest `toBit` aus den idempotenten Einträgen von `BinaryFrameAB`.

**Teil C (hergeleitet, allgemein über F mit `Algebra (ZMod 2) F`).**
- `sysMat D`: das System 𝓜 über `ZMod 2`, mit G_t(Y)_{ib} = Σ_k e_t(b,k) Y_{ik} und einer Zeile je t und je Paar von Einträgen:
  - auf Ω: G_{ib} D_{i'b'} − G_{i'b'} D_{ib}, mit D_{ib} = c_t(i, 1 − b);
  - auf Y: G_{ib} c_{i'b'} − G_{i'b} c_{ib'}.
  Der Plan schrieb 𝓜 mit Hilfsunbekannten η_t und ρ_t. Ich habe sie durch 2×2-Minoren ersetzt, damit 𝓜 ein reiner Kern wird.
- `G_eq`, `G_formula`: die Inversionsidentität G_{ib} = p_i u_b + q_i w_b, mit Faktor λ_t δ.
- `prop_of_sys` und `sys_of_prop`: die beiden Richtungen der Übersetzung. Die zweite benutzt die π-Identitäten `PiOmega` und `PiY`.
- `descent_iff`, `hOf_injective`, `hOf_surjective`, `binary_basis_H`: H hat eine Basis h(B_ν) mit binären B_ν ∈ ker 𝓜, und ihre Anzahl ist dim H. Die B_ν sind nach Bau (`exists_basis_ker_map`) eine F₂-Basis von 𝓜, also dim_{F₂} 𝓜 = dim H.
- `eta_omega`: Für binäres B ∈ 𝓜 und t ∈ Ω ist h(B)(t)·λ_t δ das Bild eines Bits η_t(B).

**Endsatz (hergeleitet aus den Teilen und `tight_m19_AB`).**

```lean
theorem binary_descent_m19 {r : ℕ} (hr : r ≤ 93) (alg0 : BilinearAlgorithm (ZMod 2) 3 2 19 r) :
    ∃ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 19 93)
      (M : BilinearAlgorithm F2 3 2 19 93) (C : Matrix (Fin 3) (Fin 3) F2) (D : FrameData M C),
      BinaryFrameAB alg ∧ Moves alg M ∧ Scaled M ∧ g M = 0 ∧ d M = 0 ∧ C.det ≠ 0 ∧
      PiOmega M ∧ PiY M ∧ finrank F2 (S8.f0N M) = 6 ∧
      ∃ B : Fin 6 → Fin 3 × Fin 19 → ZMod 2, (∀ ν, (sysMat D).mulVec (B ν) = 0) ∧
        LinearIndependent F2 (fun ν => hOf M C (Descent.bc (B ν))) ∧
        Submodule.span F2 (Set.range fun ν => hOf M C (Descent.bc (B ν))) = S8.f0N M
```

Hier ist F2 = `RatFunc (RatFunc (ZMod 2))`.

## 3. Build

**Lokal, Lean 4.36.0, Mathlib wie `lean/lake-manifest.json`.** Die Workflow-Schritte habe ich mit `.github/scripts/erkundung_pakete.py` nachgestellt:
- `stage` in einer frischen Kopie des Arbeitsbaums: alle 15 Dateien `COPIED`.
- `lake build` der 15 Module: `Build completed successfully (18419 jobs)`.
- `sorry-check`: `SORRY-COUNT|0`.
- `gen-axioms`, `axiom-report`: `AXIOM-SUMMARY|theorems=504|nonstandard=0`.
- Keine Warnung aus den zwei neuen Modulen.

**Geändert:**
- neu: `BinaryDescentRank.lean` und `BinaryDescentM19.lean` in `paket-m19/`;
- in `paket-m19-module.txt` zwei Zeilen und zwei Kommentarzeilen am Ende.

Der Workflow, `lean/`, `paket-lemma-f` und die übrigen Module von `paket-m19` sind unverändert.

| Datei | sha256 |
|---|---|
| `BinaryDescentRank.lean` | `653e3399843eae2004d4a630caf879382aa89a25e7796685577978cabba10011` |
| `BinaryDescentM19.lean` | `b9205c6b0a62fccc2d3bfecddfa1c4981afae02d5d04fbf9589664794acaf84f` |
| `paket-m19-module.txt` | `0614d7a2a0da7d687db6e9f57aecfde477807d4db5df95bc8261fede3e6161f3` |

Maßgeblich ist der Lauf in Actions (Protokoll §5.1.4).

## 4. Was fehlt, und der nächste Schritt genau

Der Endsatz folgt wie in `opus-lean-m19.md` §6 aus `no_tight_m19`. Ausgangspunkt für alles Weitere ist `binary_descent_m19`.

**Schritt 1 (nächster Schritt): das τ-System als binäres System.**
- Unbekannte (y, Q₀, …, Q₅): y ∈ F¹⁹ und Q_ν quadratisch in den Koordinaten. Gleichungen wie System (1) aus 13.5 §2, mit den B_ν aus `binary_descent_m19` als Koeffizienten. Diese sind binär, also ist das ganze System binär.
- Die Abbildung (y, Q) ↦ q(y) zeigen, mit Bild J. Der Kern ist die Eichung Q_ν = X·ℓ_ν und entspricht HP₁; die Dimensionen 18 und 19 stehen schon (`tight_linear`). Bauart wie `descent_iff`: zwei Richtungen der Übersetzung, dann `exists_basis_ker_map`.
- Ergebnis: ein binärer Vertreter τ außerhalb der Eichung, also binäre Q_ν^τ.

**Schritt 2: binärer Teil der Punktkerne.**
- K_P als Kern von `sysMat D` zusammen mit den Zeilen ρ_t = 0 für t ∈ Y_P. ρ_t ist durch die Einträge G_t(B) gegeben (§1).
- K_P ⊗ F ⊆ `HP0 P` mit `descent_iff` und `pi_Y_tight`. Daraus folgt Direktheit (`point_kernels_direct`).
- Für `LocalImage`:
  - Die Y-Zeile von (1), gekreuzt mit P, gibt `loc`.
  - Die Fano-Parität gibt `parity` (`ev_parity`).
  - `indep` gilt nicht von selbst (§1). Man wählt die Basis in jedem Block so, dass die Werte an P unabhängig sind. Kombinationen, die an P verschwinden, wandern zu den Wandkoordinaten.
  - `wall` und `wall_unique` kommen aus dem Komplement von ⊕ K_P und diesen Kombinationen. Nach Plan §4 folgt `wall_unique` aus dim 𝓜 = 6: Zwei Wandquadriken wären modulo Eichung abhängig. Die Zählung dafür steht noch nicht.
- Die Wertetabellen sind ν ↦ (U ↦ Q_ν(U)) auf F₂³. Sie sind binär nach Schritt 1.

**Schritt 3: Baustein 5, augmentierte Zeilen.**
- Die 21 Ω-Zeilen (N ⊗ η_t ; bℓ(a) + bil(Q^η)(b,a)) mit η_t aus `eta_omega` stehen in der Prüfzeilenmenge. Nach `tight_omega` (Θ injektiv auf J³₀, Θ(J³₀) = F^Ω) verlangen sie über F Rang 21.
- Diese Zeilen sind binär. Nach `finrank_ker_map` ist ihr Rang über F₂ derselbe wie über F.
- Mit der Bildreduktion „+3(6 − j)“ und `image_rank_six` folgt Rang ≤ 20, also der Widerspruch `no_tight_m19`.

Ein mathematisches Hindernis habe ich nicht gesehen. Schritt 1 ist nach meiner Schätzung etwa so groß wie Teil C dieses Auftrags. Schritt 3 ist der größte.

# Teil 2: Was sich ergibt

Alle drei Punkte sind **vermutet**.

1. **Hinweis 1 hängt an einer einzigen Zeile.** K_P ⊗ F = H_P⁰ ist gleichwertig mit π(h) = 0 auf Y_P für h ∈ H_P⁰ (§1). Ein Ansatzpunkt: Auf Y gilt π(a_i h) = a_i π(h), also liegt π(h) auf Y_P in einem Raum, der wie H_P⁰ aussieht. Eine Zählung analog zu `point_kernels_tight`, angewandt auf π(H), könnte die Gleichheit erzwingen. Gilt sie und dazu `indep`, so fallen Komplementkoordinate und Wand weg, und `image_rank_le` wird nur mit w = 0 gebraucht.
2. **Das Muster „generische Daten, binäres System“ trägt auch das τ-System und die Prüfzeilen.** `descent_iff` und `binary_basis_H` haben dieselbe Form wie das, was Schritte 1 und 3 brauchen. Ein allgemeiner Satz der Form „ist V ⊆ F^n das Bild des Kerns einer binären Matrix unter einer injektiven F-linearen Abbildung, so hat V eine Basis aus Bildern binärer Vektoren“ würde die Buchführung in allen drei Schritten teilen. Er folgt direkt aus `exists_basis_ker_map`.
3. **Der Rahmen von Teil B ist nicht an m = 19 gebunden.** `frameData_of_moves`, `descent_iff` und `binary_basis_H` sind für beliebiges m und r formuliert. Nur `binary_descent_m19` benutzt m = 19. Für die nächste straffe Breite m = 38 (`opus-lean-m19-straff.md` Teil 2, Punkt 3) liegt der Abstieg damit schon vor, sobald das straffe Profil dort steht.

Außerhalb der Stufen, ungeprüft, kein Status.
