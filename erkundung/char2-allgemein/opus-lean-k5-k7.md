Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-k5-k7: Lemma S, S1 und (L) in Lean

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-k5-k7`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-k5-k7.md`.
- **Lesestand:** `dd4ae0072dd73c9b3d0bc7b6578dff3398a04899` (Merge von Pull Request #1851), der erste Commit auf der Erstelternlinie von `main`, der den Auftrag enthält (hinzugefügt in `fa12ca9`).
- **Verbrauch:** sieben Rechenblöcke, jeder unter dreißig Minuten (Werkzeugkette und Cache; Bau der sechzehn Vorgängermodule; Suche der Testabbildungen ψ und `K7Lines`; Nacharbeit `K7Lines`; `K5Restrict`; Nacharbeit `K5Restrict`; abschließender Paketlauf mit Achsen-Scan). Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:** *hergeleitet* (von mir, in Lean oder von Hand), *nachgerechnet* (Programm oder `decide +kernel`), *übernommen* (aus der genannten Quelle, nicht neu hergeleitet). Alle Lean-Sätze unten sind hergeleitet und bauen ohne `sorry`; geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Kurzfassung

Das Ziel **50 ≤ tensorRank (ZMod 2) 3 2 10** ohne Zusatzannahme ist **nicht erreicht**. Abbruch nach der Abbruchregel des Auftrags mit benanntem offenem Ziel.

Erreicht ist der Teil, der auch für A₁₁ gebraucht wird:

1. **(L), erster Teil von `RestA10`:** Bei m = 10 trifft jede inklusionsminimale Relation mindestens sechs Geraden, ohne Voraussetzung (`ten_lines`). Bei m = 11 dasselbe für |Ω| = 12 (`eleven_lines`). Damit ist `RestA10 alg ↔ RestA10' alg` (`restA10_iff`), wo `RestA10'` nur noch `PointS1` und zwei verschiedene nichtleere Relationen verlangt.
2. **Lemma S (K5)** für jede Einschränkung B′ ↦ B′L mit L S = 1 (`lemmaS`), dazu (T1) (`mem_Vsp_of_tight`) und **S1 ohne Punktdirektheit** in der Form Σ_c dim(D_c ∩ F₂³ ⊗ U) + 1 ≤ 2 dim U für jeden Teilraum U ≠ 0, bei m = 10 ohne Voraussetzung (`ten_s1`), bei m = 11 unter 50 ≤ R(⟨3,2,10⟩) und |Ω| = 12 (`eleven_s1`).

Offen bleiben K6 (Punktdirektheit e_c = 0) und K7 R1 (b ≥ 2), also die Aussage `∀ alg, RestA10' alg` (Abschnitt „Offenes Ziel“).

## Paket und Bau

Paket `erkundung/char2-allgemein/lean/paket-k5-k7/`, Modulliste `erkundung/char2-allgemein/lean/paket-k5-k7-module.txt` (die sechzehn Module der Liste `paket-rahmenbruecke-module.txt`, dann die beiden neuen):

| Modul | Inhalt | importiert |
|---|---|---|
| `K7Lines.lean` | Testformen, Testabbildungen ψ_A, ψ_B, abstraktes (L) (`six_le_lines`), konkretes (L) im straffen Fall, `ten_lines`, `eleven_lines`, `RestA10'`, `ten_rank_of_rest'`, `eleven_rank_of_rest'` | `YangBounds.RBBridge` |
| `K5Restrict.lean` | Weglassen abhängiger Produkte, Einschränkung, Lemma S, (T1), S1, `ten_s1`, `eleven_s1` | `YangBounds.K7Lines` |

Workflow: In `.github/workflows/erkundung-n2n.yml` steht genau ein neuer Matrixeintrag `paket-k5-k7` (Liste `char2-allgemein/lean`) samt den beiden Pfaden `erkundung/char2-allgemein/lean/paket-k5-k7-module.txt` und `erkundung/char2-allgemein/lean/paket-k5-k7/**` unter `pull_request` und `push`. Sonst ist an Workflows nichts geändert. Unter `lean/` und in den vorhandenen Paketen ist nichts geändert.

**Build-Ergebnis (lokal, wie der Workflow):** Lean 4.36.0, Mathlib aus `lean/lake-manifest.json`, Cache über `lake exe cache get`. `erkundung_pakete.py stage` über die Modulliste (alle achtzehn Dateien nach `lean/YangBounds/`), `lake build` der achtzehn Module: „Build completed successfully (18437 jobs)“. `erkundung_pakete.py sorry-check`: `SORRY-COUNT|0`. Warnungen nur von Lintern (ungenutzte `simp`-Argumente, veraltetes `Set.mem_setOf_eq`, ungenutzte Abschnittsvariable). Die kopierten Dateien unter `lean/YangBounds/` habe ich danach gelöscht. Den Lauf in Actions sehe ich erst am Pull Request.

**Achsenliste:** Achsen-Scan des Workflows (`gen-axioms`, `lake env lean`, `axiom-report`) über alle achtzehn Module: `AXIOM-SUMMARY|theorems=1044|nonstandard=0`. Davon neu: `K7Lines` 51, `K5Restrict` 59 Sätze (mitgezählt die automatisch erzeugten Hilfssätze). Jeder Satz hängt höchstens an `propext`, `Classical.choice`, `Quot.sound`; die Hauptsätze `ten_lines`, `eleven_lines`, `six_le_lines`, `six_le_lines_of_tight`, `restA10_iff`, `ten_rank_of_rest'`, `eleven_rank_of_rest'`, `rank_add_finrank_relSp_le`, `lemmaS`, `exists_LS`, `mem_Vsp_of_tight`, `s1_of_tight`, `s1_of_tight'`, `five_mul_le_rank`, `ten_s1`, `eleven_s1` an allen drei. Kein `sorryAx`, keine eigenen Axiome, kein `native_decide`. Die endlichen Fakten über die Fano-Ebene und die Testabbildungen stehen mit `decide +kernel`.

## Sätze im Wortlaut

Alle im Namensraum `YangBounds.A10`. Belegart jeweils: hergeleitet (Lean); die mit `decide +kernel` geführten zusätzlich nachgerechnet.

### `K7Lines.lean`

```lean
theorem six_le_lines (𝓑 : Set (TestForm X)) (hv : ∀ t, Valid (fr t))
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0)
    (hdiag : ∀ b ∈ 𝓑, ∀ t c, b.f (fr t c) (R t c) = 0)
    (hind : ∀ S : Finset Ω, (∀ b ∈ 𝓑, ∑ t ∈ S, b.f (fr t 0) (R t 1) = 0) → S = ∅)
    {T : Finset Ω} (hT : IsRel fr R T) (hne : T.Nonempty) : 6 ≤ (lines fr T).card

theorem testSet_indep (hI : IndepProducts alg) (h : Fintype.card (OmegaT alg) + r ≤ 6 * m) :
    ∀ S : Finset (OmegaT alg),
      (∀ b ∈ testSet alg, ∑ t ∈ S, b.f (frameOf alg t 0) (rval alg t 1) = 0) → S = ∅

theorem six_le_lines_of_tight (hI : IndepProducts alg)
    (h : Fintype.card (OmegaT alg) + r ≤ 6 * m) {T : Finset (OmegaT alg)}
    (hT : IsRel (frameOf alg) (rval alg) T) (hne : T.Nonempty) :
    6 ≤ (lines (frameOf alg) T).card

theorem ten_lines (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) :
    ∀ T, IsMinRel (frameOf alg) (rval alg) T → 6 ≤ (lines (frameOf alg) T).card

theorem eleven_lines (alg : BilinearAlgorithm (ZMod 2) 3 2 11 54)
    (h12 : Fintype.card (OmegaT alg) = 12) :
    ∀ T, IsMinRel (frameOf alg) (rval alg) T → 6 ≤ (lines (frameOf alg) T).card

def RestA10' {m r : ℕ} (alg : BilinearAlgorithm (ZMod 2) 3 2 m r) : Prop :=
  PointS1 (frameOf alg) (rval alg) ∧
    ∃ T₁ T₂ : Finset (OmegaT alg), IsRel (frameOf alg) (rval alg) T₁ ∧
      IsRel (frameOf alg) (rval alg) T₂ ∧ T₁.Nonempty ∧ T₂.Nonempty ∧ T₁ ≠ T₂

theorem restA10_iff (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) :
    RestA10 alg ↔ RestA10' alg

theorem ten_rank_of_rest' (hRest : ∀ alg : BilinearAlgorithm (ZMod 2) 3 2 10 49, RestA10' alg) :
    50 ≤ tensorRank (ZMod 2) 3 2 10

theorem eleven_rank_of_rest' (hE : Slope.Binary.NoProfile11 (ZMod 2) Slope.Binary.profileE11)
    (hRest : ∀ alg : BilinearAlgorithm (ZMod 2) 3 2 11 54, RestA10' alg) :
    55 ≤ tensorRank (ZMod 2) 3 2 11
```

Endliche Hilfssätze (nachgerechnet, `decide +kernel`): `meet_lines` (ein Punkt auf der dritten Geraden durch den Schnittpunkt zweier Geraden liegt auf einer der drei), `good_A` (ψ_A = (Q ↦ U) sieht auf jeder Stelle, deren Gerade keine der beiden fehlenden ist, die Klasse genau dann, wenn ihre Gerade die dritte durch den Schnittpunkt ist), `good_B` (ψ_B(P₀) sieht auf jeder Stelle, deren Gerade P₀ nicht enthält, die Klasse), `qtab_ne_zero`, `decode_encode`, `decode_xor`.

### `K5Restrict.lean`

```lean
theorem rank_add_finrank_relSp_le :
    ∀ {r : ℕ} (alg : BilinearAlgorithm K n l m r),
      tensorRank K n l m + finrank K (relSp alg) ≤ r

theorem lemmaS (L : Matrix (Fin m') (Fin m) (ZMod 2)) (S : Matrix (Fin m) (Fin m') (ZMod 2))
    (hLS : L * S = 1) :
    finrank (ZMod 2) (Vsp alg ⊓ W3 (LinearMap.ker L.mulVecLin) : Submodule _ _) +
      3 * finrank (ZMod 2) (LinearMap.ker L.mulVecLin) + tensorRank (ZMod 2) 3 2 m' ≤ r

theorem exists_LS (U : Submodule (ZMod 2) (Fin m → ZMod 2)) :
    ∃ (L : Matrix (Fin (m - finrank (ZMod 2) U)) (Fin m) (ZMod 2))
      (S : Matrix (Fin m) (Fin (m - finrank (ZMod 2) U)) (ZMod 2)),
      L * S = 1 ∧ LinearMap.ker L.mulVecLin = U

theorem mem_Vsp_of_tight (hI : IndepProducts alg)
    (h : Fintype.card (OmegaT alg) + r ≤ 6 * m) (w : Fin 3 → E m)
    (hw : ∀ c, w c ∈ Dsp alg c) : w ∈ Vsp alg

theorem s1_of_tight' (hI : IndepProducts alg) (h : Fintype.card (OmegaT alg) + r ≤ 6 * m)
    (U : Submodule (ZMod 2) (Fin m → ZMod 2)) :
    ∑ c, finrank (ZMod 2) (Dsp alg c ⊓ Wrow U : Submodule _ _) + 3 * finrank (ZMod 2) U +
      tensorRank (ZMod 2) 3 2 (m - finrank (ZMod 2) U) ≤ r

theorem five_mul_le_rank {k : ℕ} (hk : k ≤ 9) : 5 * k ≤ tensorRank (ZMod 2) 3 2 k

theorem ten_s1 (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49)
    (U : Submodule (ZMod 2) (Fin 10 → ZMod 2)) (hU : U ≠ ⊥) :
    ∑ c, finrank (ZMod 2) (Dsp alg c ⊓ Wrow U : Submodule _ _) + 1 ≤
      2 * finrank (ZMod 2) U

theorem eleven_s1 (h50 : 50 ≤ tensorRank (ZMod 2) 3 2 10)
    (alg : BilinearAlgorithm (ZMod 2) 3 2 11 54) (h12 : Fintype.card (OmegaT alg) = 12)
    (U : Submodule (ZMod 2) (Fin 11 → ZMod 2)) (hU : U ≠ ⊥) :
    ∑ c, finrank (ZMod 2) (Dsp alg c ⊓ Wrow U : Submodule _ _) + 1 ≤
      2 * finrank (ZMod 2) U
```

Dazu die Bausteine `relSp` (Relationen unter den Produkten), `dropAlg` (ein abhängiges Produkt weglassen), `restrictAlg` (B′ ↦ B′L, C_t S), `Wrow U` (= F₂³ ⊗ U), `W3 U`, `brent_unit`, `bmat_restrict`, `mem_relSp_restrict`, `Wt_mem_relSp`, `corr`, `sub_Wt_mem`, `rowEmb`.

## Zuordnung zu den Prosaschritten

Quelle der Schritte: `erkundung/a10-a12/fable-beweisarchitektur.md` (übernommen als Gliederung, nicht als gegeben).

| Prosa | Lean | Belegart / Abweichung |
|---|---|---|
| §3 Lemma S (Einschränkung auf U′, Rang der Produkte modulo U′) | `restrictAlg`, `sub_Wt_mem`, `lemmaS`, `exists_LS` | hergeleitet. Statt „Rang modulo U′ = r − 3j − dim(V ∩ (F₂³ ⊗ U′)³)“ als Gleichung nur die Ungleichung: Die Weglass-Schranke `rank_add_finrank_relSp_le` und die Einbettung von F₂³ ⊗ U′ und V ∩ (F₂³ ⊗ U′)³ in die Relationen des eingeschränkten Verfahrens. |
| §2 (T1) im straffen Fall | `mem_Vsp_of_tight` | hergeleitet, aus `rahmenbruecke` und der Dimensionszählung von RBCount. |
| §3 S1 | `s1_of_tight`, `s1_of_tight'`, `ten_s1`, `eleven_s1` | hergeleitet. S1 steht für die Farbräume D_c ∩ F₂³ ⊗ U, nicht für die Punkträume G′_{P,c}; das ist die Form vor der Punktdirektheit. Die Werte R(⟨3,2,k⟩) ≥ 5k für k ≤ 9 kommen aus `binary_length_ge_five_mul` (Paket `paket-f2-rest`, übernommen als Lean-Satz, nicht neu hergeleitet). Bei m = 11 und dim U = 1 braucht man R(⟨3,2,10⟩) ≥ 50; das ist Voraussetzung `h50`. |
| §5 Lemma R2 (L) | `six_le_lines`, `testSet_indep`, `six_le_lines_of_tight`, `ten_lines`, `eleven_lines` | hergeleitet. **Abweichung:** Astras Quadrikenargument (übernommen in der Prosa) ist durch Testabbildungen ersetzt, siehe unten. **Stärker als nötig:** (L) gilt für jede nichtleere Relation, nicht nur für minimale. |
| §4 K6 Lemma H, Lemma P, P1 | — | offen. |
| §5 R1 (b ≥ 2) | — | offen. |
| §5 R3 (S), §6 Satz 2 | Paket `paket-a10` | schon vorhanden (`opus-lean-a10`), unverändert. |

**Zu (L), Beweisweg (hergeleitet).** Für N ⊥ V₀ ist (P, w) ↦ decode(P)ᵀ N w eine Testform b mit b(P + Q, w) = b(P, w) + b(Q, w), die auf jeder Stelle auf der Diagonale verschwindet (`qf_perp`, `testSet_diag`). Nach (T2) aus der Zählung (ν: V₀^⊥ → F₂^{Ω′} injektiv und die Dimensionen stimmen) trennen diese Formen die Klassen (`testSet_indep`). Für eine Punktabbildung ψ wertet man Σ_{t∈T} Σ_c b(ψ(P_{t,c}), R_t(c)) aus. Sie ist null, weil T eine Relation ist (`sum_test_eq_zero`). Auf einer Stelle, deren Rahmen die endliche Bedingung `Good ψ e_t` erfüllt, ist der Summand e_t mal die Klasse der Stelle (`term_test`). Fehlen zwei Geraden, so zeigt ψ_A, dass die Stellen auf der dritten Geraden durch den Schnittpunkt eine Relation der Klassen bilden, also fehlen alle drei (mit `meet_lines`). Dann ist ein Punkt P₀ auf keiner getroffenen Geraden, und ψ_B(P₀) zeigt, dass alle Klassen von T zu null summieren; Widerspruch. Die beiden Tabellen ψ_A, ψ_B habe ich mit einem Python-Programm (Gauß-Elimination über F₂, Notizen außerhalb des Repos) gefunden; dass sie passen, prüft Lean (`good_A`, `good_B`). Eine einzige Abbildung ψ für alle Fälle gibt es nicht (nachgerechnet, dasselbe Programm).

## Offenes Ziel

Genau die Lean-Aussage

```lean
∀ alg : BilinearAlgorithm (ZMod 2) 3 2 10 49, RestA10' alg
```

Mit `ten_rank_of_rest'` folgt daraus 50 ≤ tensorRank (ZMod 2) 3 2 10. Für m = 11 dasselbe bei Länge 54 mit `eleven_rank_of_rest'` und `NoProfile11 (ZMod 2) profileE11`.

Was dafür fehlt, nach der Prosa:

1. **`PointS1` (K6).** Lemma H (sieben Werte mit Σ_P P w_Pᵀ = 0 sind affin), Lemma P (e_c ≥ 1 ⇒ r_c − w_c ≥ 2), Astras Ungleichung r_c − w_c ≤ ⌊(2r_c − m − 1)/3⌋ (übernommen in der Prosa) und daraus e_c = 0 bei m = 10. Mit e_c = 0 ist Σ_P P ⊗ G′_{P,c} ⊆ D_c ∩ F₂³ ⊗ U direkt, also Σ_P dim G′_{P,c} ≤ dim(D_c ∩ F₂³ ⊗ U), und `ten_s1` gibt `PointS1`.
2. **Zwei verschiedene nichtleere Relationen (R1).** b ≥ 2 aus e_c = 0 und der Zählung in §5; zwei unabhängige Elemente von Λ sind zwei verschiedene nichtleere Relationen.

Bei m = 11 kommt der Ausnahmefall r = (9,6,6) hinzu (Prosa §4, dort übernommen).

## Dateien dieses Auftrags

- `erkundung/char2-allgemein/lean/paket-k5-k7/K7Lines.lean`
- `erkundung/char2-allgemein/lean/paket-k5-k7/K5Restrict.lean`
- `erkundung/char2-allgemein/lean/paket-k5-k7-module.txt`
- `.github/workflows/erkundung-n2n.yml` (ein Matrixeintrag)
- `versuche/V-K57-LEAN-k5-k7.md`
- dieser Bericht
