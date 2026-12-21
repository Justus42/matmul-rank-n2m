Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-m11-rest: m = 11 über F₂ in Lean, A₁₁ (K6/K7 mit Astras Ausnahmefall)

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-m11-rest`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-m11-rest.md`.
- **Lesestand:** `ed41cd5` (Merge von Pull Request #1861), der erste Commit auf der Erstelternlinie von `main`, der den Auftrag enthält (hinzugefügt in `e952ce6`).
- **Verbrauch:** fünf Rechenblöcke, jeder unter dreißig Minuten (Werkzeugkette und Mathlib-Cache; Bau der zwanzig Vorgängermodule; `M11Defect` mit sieben Übersetzungsläufen; `M11Rest` mit sieben Übersetzungsläufen; abschließender Paketlauf wie in Actions mit `sorry`-Prüfung und Achsen-Scan, nach dem Entfernen eines ungenutzten Hilfssatzes wiederholt). Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:** *hergeleitet* (von mir, in Lean oder von Hand), *nachgerechnet* (`decide +kernel`), *übernommen* (aus der genannten Quelle, nicht neu hergeleitet). Alle Lean-Sätze unten sind hergeleitet und bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Kurzfassung

Das Ziel **55 ≤ tensorRank (ZMod 2) 3 2 11 ohne Zusatzannahme ist nicht erreicht.** Erreicht ist der Teil A₁₁: In Lean, ohne `sorry` und nur mit `propext`, `Classical.choice`, `Quot.sound`, gilt

```lean
theorem eleven_not_A11 (alg : BilinearAlgorithm (ZMod 2) 3 2 11 54)
    (h12 : Fintype.card (OmegaT alg) = 12) : False

theorem eleven_rank_of_noE11 (hE : Slope.Binary.NoProfile11 (ZMod 2) Slope.Binary.profileE11) :
    55 ≤ tensorRank (ZMod 2) 3 2 11
```

Die einzige verbleibende Voraussetzung ist also der Ausschluss des Profils E₁₁ an der Länge 54. Astras Ausnahmefall r = (9,6,6) ist mitbewiesen. Die Schranke e_c ≤ 1 kommt dabei aus einer neuen allgemeinen Defektschranke **3e_c + 2w_c ≤ 2r_c** (`three_mul_add_le`), nicht aus Astras Spaltenargument. E₁₁ habe ich nicht formalisiert; der Abschnitt „Offenes Ziel“ benennt, was fehlt.

## Paket und Bau

Paket `erkundung/char2-allgemein/lean/paket-m11-rest/`, Modulliste `erkundung/char2-allgemein/lean/paket-m11-rest-module.txt`: die zwanzig Module der Liste `paket-k6-k7-module.txt`, dann die beiden neuen.

| Modul | Inhalt | importiert | Zeilen |
|---|---|---|---:|
| `M11Defect.lean` | ⊕_P G_P, Kontraktionsabbildung Φ, Defektschranke 3e + 2w ≤ 2r | `YangBounds.K7Rel` | 297 |
| `M11Rest.lean` | S2, S1 und R1 mit Defekten bei m = 11, `PointS1` im direkten Fall, Kern K_c einer Farbe, Ausnahmefall, Endsätze | `YangBounds.M11Defect` | 447 |

**Workflow:** In `.github/workflows/erkundung-n2n.yml` steht genau ein neuer Matrixeintrag `paket-m11-rest` (Liste `char2-allgemein/lean`). Dazu kommen die beiden Pfade `erkundung/char2-allgemein/lean/paket-m11-rest-module.txt` und `erkundung/char2-allgemein/lean/paket-m11-rest/**` unter `pull_request` und unter `push`. Sonst ist an Workflows nichts geändert. Unter `lean/` und in den vorhandenen Paketen ist nichts geändert.

**Build-Ergebnis (lokal, Schritt für Schritt wie der Workflow):** Lean 4.36.0 (Werkzeugkette aus dem GitHub-Release, mit `elan toolchain link` eingebunden), Mathlib aus `lean/lake-manifest.json`, Cache über `lake exe cache get`. `erkundung_pakete.py stage` über die Modulliste: alle zweiundzwanzig Dateien kopiert bzw. identisch. `lake build` der zweiundzwanzig Module: „Build completed successfully (18445 jobs)“. `erkundung_pakete.py sorry-check`: `SORRY-COUNT|0`. In den beiden neuen Modulen keine Warnungen. Die kopierten Dateien unter `lean/YangBounds/` habe ich danach gelöscht. Den Lauf in Actions sehe ich erst am Pull Request.

**Achsenliste:** Achsen-Scan des Workflows (`gen-axioms`, `lake env lean`, `axiom-report`) über alle zweiundzwanzig Module: `AXIOM-SUMMARY|theorems=1226|nonstandard=0`. Davon neu: 31 Sätze in `M11Defect`, 47 in `M11Rest`, mitgezählt die automatisch erzeugten Hilfssätze. Jeder Satz hängt höchstens an `propext`, `Classical.choice` und `Quot.sound`; `eleven_not_A11`, `eleven_rank_of_noE11` und `three_mul_add_le` hängen an allen drei. Kein `sorryAx`, keine eigenen Axiome, kein `native_decide`. Endliche Fakten mit `decide +kernel`: `lines_two_pts` (zwei Punkte liegen zusammen auf höchstens fünf Geraden); dazu die Koordinaten `decode 1, …, decode 6` mit `decide`.

## Sätze im Wortlaut

Alle im Namensraum `YangBounds.A10`. Belegart jeweils: hergeleitet (Lean); `lines_two_pts` zusätzlich nachgerechnet.

### `M11Defect.lean`

Für eine Familie `G : Fin 8 → Submodule (ZMod 2) (Fin m → ZMod 2)` ist `Dsum G` die äußere direkte Summe ⊕_P G_P (eine Definition mit eigenen Instanzen, siehe „Technisches“), `sumT G` die Abbildung (w_P) ↦ Σ_P P ⊗ w_P und `sumW G` die Abbildung (w_P) ↦ Σ_P w_P. Mit `Sof`, `Wof`, `Fall` aus `K6Direct.lean` sind r = dim `Sof (Fall G)`, w = dim `Wof (Fall G)` und e = dim `ker (sumT G)` Fables r_c, w_c, e_c.

```lean
theorem range_sumT : LinearMap.range (sumT G) = Sof (Fall G)
theorem range_sumW : LinearMap.range (sumW G) = Wof (Fall G)
theorem finrank_Dsum : finrank (ZMod 2) (Dsum G) = ∑ P, finrank (ZMod 2) (G P)
theorem finrank_Dsum_eq_S :
    finrank (ZMod 2) (Dsum G) =
      finrank (ZMod 2) (Sof (Fall G)) + finrank (ZMod 2) (LinearMap.ker (sumT G))
theorem finrank_Dsum_eq_W :
    finrank (ZMod 2) (Dsum G) =
      finrank (ZMod 2) (Wof (Fall G)) + finrank (ZMod 2) (LinearMap.ker (sumW G))

theorem contr_rel {z : Dsum G} (hz : z ∈ LinearMap.ker (sumT G)) (i : Fin 3) :
    ∑ P, decode P i • (z P : Fin m → ZMod 2) = 0

theorem eq_zero_of_two (hS2 : S2 G) (hG0 : G 0 = ⊥) {z : Dsum G}
    (hz : z ∈ LinearMap.ker (sumT G)) {P Q : Fin 8} (hPQ : P ≠ Q) (hP : P ≠ 0) (hQ : Q ≠ 0)
    (h1 : z P = 0) (h2 : z Q = 0) : z = 0

noncomputable def PhiC : (Fin 3 → ↥(LinearMap.ker (sumT G))) →ₗ[ZMod 2] Dsum G
theorem PhiC_apply (ξ : Fin 3 → ↥(LinearMap.ker (sumT G))) (P : Fin 8) :
    PhiC G ξ P = ∑ i, decode P i • ((ξ i : Dsum G) P)
theorem range_PhiC_le : LinearMap.range (PhiC G) ≤ LinearMap.ker (sumW G)

theorem two_mul_finrank_ker_PhiC_le (hS2 : S2 G) (hG0 : G 0 = ⊥) :
    2 * finrank (ZMod 2) (LinearMap.ker (PhiC G)) ≤
      finrank (ZMod 2) (LinearMap.ker (sumT G))

theorem three_mul_add_le (hS2 : S2 G) (hG0 : G 0 = ⊥) :
    3 * finrank (ZMod 2) (LinearMap.ker (sumT G)) + 2 * finrank (ZMod 2) (Wof (Fall G)) ≤
      2 * finrank (ZMod 2) (Sof (Fall G))
```

Dazu `dsingle`, `dsingle_same`, `dsingle_ne`, `sumT_apply`, `sumW_apply`, `dsum_zero_apply`, `ker_PhiC_eqs`, `ev_zero_injective`, `ev_one_injective` und `ev_disjoint`.

### `M11Rest.lean`

```lean
theorem lines_two_pts : ∀ P Q : Fin 8,
    (univ.filter fun n : Fin 7 => OnL n P ∨ OnL n Q).card ≤ 5

theorem three_points {Ω : Type*} [DecidableEq Ω] {fr : Ω → Fin 3 → Fin 8}
    (hv : ∀ t, Valid (fr t)) {T : Finset Ω} (hT : 6 ≤ (lines fr T).card) (c : Fin 3) :
    ∃ t₁ ∈ T, ∃ t₂ ∈ T, ∃ t₃ ∈ T, fr t₁ c ≠ fr t₂ c ∧ fr t₁ c ≠ fr t₃ c ∧ fr t₂ c ≠ fr t₃ c

theorem eleven_S2 (h12 : Fintype.card (OmegaT alg) = 12) (c : Fin 3) : S2 (Gc alg c)

theorem eleven_sum_S_le (h12 : Fintype.card (OmegaT alg) = 12)
    (U : Submodule (ZMod 2) (Fin 11 → ZMod 2)) (hU : U ≠ ⊥)
    (hW : ∀ c, Wof (Fall (Gc alg c)) ≤ U) :
    finrank (ZMod 2) (Sof (Fall (Gc alg 0))) + finrank (ZMod 2) (Sof (Fall (Gc alg 1))) +
      finrank (ZMod 2) (Sof (Fall (Gc alg 2))) + 1 ≤ 2 * finrank (ZMod 2) U

theorem eleven_sum_S (h12 : Fintype.card (OmegaT alg) = 12) :
    finrank (ZMod 2) (Sof (Fall (Gc alg 0))) + finrank (ZMod 2) (Sof (Fall (Gc alg 1))) +
      finrank (ZMod 2) (Sof (Fall (Gc alg 2))) ≤ 21

theorem eleven_b_bound (h12 : Fintype.card (OmegaT alg) = 12)
    (hRne : ∀ t c, rval alg t c ≠ 0) :
    2 ≤ finrank (ZMod 2) (LinearMap.ker (psi (frameOf alg) (rval alg) univ)) +
      (finrank (ZMod 2) (LinearMap.ker (sumT (Gc alg 0))) +
        finrank (ZMod 2) (LinearMap.ker (sumT (Gc alg 1))) +
          finrank (ZMod 2) (LinearMap.ker (sumT (Gc alg 2))))

theorem eleven_pointS1_of_direct (h12 : Fintype.card (OmegaT alg) = 12)
    (hdir : ∀ c, finrank (ZMod 2) (LinearMap.ker (sumT (Gc alg c))) = 0) :
    PointS1 (frameOf alg) (rval alg)

theorem psiC_surjective (c : Fin 3) : Function.Surjective (psiC alg c)

theorem finrank_Kc (h12 : Fintype.card (OmegaT alg) = 12) (c : Fin 3) :
    finrank (ZMod 2) (LinearMap.ker (psiC alg c)) + (finrank (ZMod 2) (Sof (Fall (Gc alg c))) +
      finrank (ZMod 2) (LinearMap.ker (sumT (Gc alg c)))) = 12

theorem piece_mem {T : Finset (OmegaT alg)} (hT : IsRel (frameOf alg) (rval alg) T) (c : Fin 3)
    (P : Fin 8) : piece alg T c P ∈ LinearMap.ker (psiC alg c)

theorem three_le_finrank_Kc {T : Finset (OmegaT alg)} (hT : IsRel (frameOf alg) (rval alg) T)
    (c : Fin 3) {t₁ t₂ t₃ : OmegaT alg} (h₁ : t₁ ∈ T) (h₂ : t₂ ∈ T) (h₃ : t₃ ∈ T)
    (h12 : frameOf alg t₁ c ≠ frameOf alg t₂ c) (h13 : frameOf alg t₁ c ≠ frameOf alg t₃ c)
    (h23 : frameOf alg t₂ c ≠ frameOf alg t₃ c) :
    3 ≤ finrank (ZMod 2) (LinearMap.ker (psiC alg c))

theorem defect_arith (r w e : Fin 3 → ℕ) (hA : ∀ c, 12 + r c ≤ 3 * w c)
    (hD : ∀ c, 3 * e c + 2 * w c ≤ 2 * r c) (hC : r 0 + r 1 + r 2 ≤ 21) :
    e 0 + e 1 + e 2 ≤ 1 ∧ ∀ c, 1 ≤ e c → r c + e c = 10

theorem eleven_not_A11 (h12 : Fintype.card (OmegaT alg) = 12) : False

theorem eleven_rank_of_noE11 (hE : Slope.Binary.NoProfile11 (ZMod 2) Slope.Binary.profileE11) :
    55 ≤ tensorRank (ZMod 2) 3 2 11
```

Hier ist `alg : BilinearAlgorithm (ZMod 2) 3 2 11 54`. `psiC alg c` ist die Abbildung F₂^Ω → ⊕_P G_{P,c} (die Farbe c von `psi` aus `A10Lower.lean`), `piece alg T c P` die Indikatorfunktion von {t ∈ T : P_{t,c} = P}. Dazu `Wrow_mono`, `Gloc_univ`, `sum_finrank_Gloc`, `mem_Gloc_univ`, `Wof_le_range_sigma`, `projC` und `psiC_coe`.

## Zuordnung zu den Prosaschritten

Quelle der Schritte: `erkundung/a10-a12/fable-beweisarchitektur.md` §§4–5 und `erkundung/a10-a12/codex-astra-a11-a12-f2.md` §3 (letzter Absatz) und §4 (letzter Absatz), übernommen als Gliederung, nicht als gegeben.

| Prosa | Lean | Belegart / Abweichung |
|---|---|---|
| Fable §3, S2 bei m = 11 | `eleven_S2` | hergeleitet aus `eleven_s1` (`paket-k5-k7`) mit `ten_rank_ge_50` (`paket-k6-k7`) und dim U′ = 1; Beweis wie `ten_S2`. |
| Fable §4, Σ r_c ≤ 2m − 1 | `eleven_sum_S_le`, `eleven_sum_S` | hergeleitet aus `eleven_s1`, für U′ = X und für jedes U′ ⊇ Σ_c W_c. |
| Fable §4, Lemma P, und Astra §3, e_c ≤ 1 im Ausnahmefall | `three_mul_add_le` | hergeleitet, **neuer Weg.** Kontraktion: Für ξ ∈ Z³ ist Φ(ξ)_P = Σ_i P_i ξ_{i,P}. Φ bildet nach K = ker(⊕G_P → W) ab, dim K = r + e − w. Liegt ξ im Kern von Φ, so verschwindet die Relation Σ_i P_i ξ_i im Punkt P. Mit Lemma Q (`lemQ`, `paket-k6-k7`) sind ξ ↦ ξ_1 und ξ ↦ ξ_2 auf ker Φ injektiv, und ihre Bilder schneiden sich nur in 0 (nur die Gleichungen an den Punkten 1 bis 6 werden gebraucht). Also 2 dim ker Φ ≤ e und 3e ≤ dim K + dim ker Φ; das gibt 3e + 2w ≤ 2r. Für e ≥ 1 folgt r − w ≥ 2 (Lemma P); bei r − w ≤ 2 folgt e ≤ 1. Astras Spaltenargument (Markierungen, Punkte modulo P) ist damit nicht benutzt. |
| Fable §4, Astras Ungleichung | `card_add_finrank_S_le` (`paket-k6-k7`) | übernommen aus dem Vorgängerpaket (dort hergeleitet). |
| Fable §4, Zahlenrechnung „r = (9,6,6)“ | `defect_arith` | hergeleitet (`omega`). Aus 12 + r_c ≤ 3w_c, 3e_c + 2w_c ≤ 2r_c und Σ r_c ≤ 21 folgt: höchstens eine Farbe hat einen Defekt, dort e_c = 1 und r_c = 9. |
| Fable §5, Lemma R1 | `eleven_b_bound` | hergeleitet, **mit Defekten:** b + Σ_c e_c ≥ 2. Statt der Abschätzung von dim(V₀ ∩ F₂³ ⊗ X′) steht S1 für U′ = X′ (Bild der Summation σ); das gibt Σ_c r_c + 1 ≤ 2 dim X′ und Σ_{P,c} dim G_{P,c} = Σ_c (r_c + e_c). Ohne Defekt ist das b ≥ 2; im Ausnahmefall b ≥ 1. |
| Fable §4, Punktdirektheit ⇒ `PointS1` | `eleven_pointS1_of_direct` | hergeleitet, Beweis wie `ten_pointS1` mit `eleven_s1`. |
| Fable §§5–6, Schluss im direkten Fall | `eleven_not_A11`, erster Zweig | hergeleitet aus `not_openA11` (`paket-m11`) mit `eleven_lines` (`paket-k5-k7`), `rightVal_ne_zero_of_card_le` (`paket-rahmenbruecke`) und zwei Relationen aus b ≥ 2. |
| Astra §4 letzter Absatz, Fable §4 „Ausnahmefall“ | `eleven_not_A11`, zweiter Zweig, mit `three_points`, `finrank_Kc`, `piece_mem`, `three_le_finrank_Kc` | hergeleitet. Eine Relation ≠ 0 enthält eine minimale (`exists_minRel`); sie trifft mindestens sechs Geraden (`eleven_lines`), also in der Farbe c mindestens drei Punkte (`three_points`, mit `lines_two_pts`). Ihre Stücke an diesen Punkten liegen im Kern K_c von F₂^Ω → ⊕_P G_{P,c} und sind unabhängig, also dim K_c ≥ 3. Weil F₂^Ω → ⊕_P G_{P,c} surjektiv ist (`psiC_surjective`), ist dim K_c = 12 − (r_c + e_c) = 2. |
| Rahmenbrücke, Profil A₁₁ ⇒ \|Ω\| = 12 | `eleven_omega_rval` (`paket-rahmenbruecke`) | übernommen aus dem Vorgängerpaket. |
| Endsatz bis auf E₁₁ | `eleven_rank_of_noE11` | hergeleitet aus `eleven_omega_rval`, `eleven_not_A11`, `binary_eleven_rank_ge_54` und `tensorRank_attained`. |

## Offenes Ziel

**In Lean offen ist genau:**

```lean
Slope.Binary.NoProfile11 (ZMod 2) Slope.Binary.profileE11
```

(`M11Reduce.lean`, `paket-m11`). Damit gibt `eleven_rank_of_noE11` das Ziel `55 ≤ tensorRank (ZMod 2) 3 2 11`.

**Woran es hängt.** Die E₁₁-Kette (`erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md` §§1–5 mit `codex-astra-e11-c12-f2.md` und `codex-astra-e11-u2-luecke.md`) arbeitet im bewegten Rahmen über RatFunc(RatFunc F₂) und setzt Rahmenaussagen voraus, die in den Paketen und im Hauptbaum nicht stehen. Dazu gehören J = HP₁ und S = JP₁ = ker Γ mit dim S = 2m − 1, C = SP₁ mit dim C = 3m + 1, H mit dim H = 4, K35a, die Injektivität von Θ auf T und q_Ω ≤ 1 (Astra §1, übernommen aus Restprofile §0 und §3, Defektreduktion §§2–3, Opus §1). Weiter fehlen Astras Kubikbudget mit der Reduktion auf (k_H, L, u, d_Ω, q_Ω) = (11, 21, 1, 1, 1) (Astra §§2, 4, 6, 7) und ChatGPTs vier Schritte: Fano-Quadrik, erste Fehlersyzygie, drei binäre Rechtsformen und die ⟨2,2,3⟩-Projektion mit dem Test der 216 Tripel. Im Hauptbaum gibt es dazu nur Bausteine (`Jspace`, `Kprime` in `S4BedingterAusschluss.lean`, `subP1` in `FamDefs.lean`). Für die nach dem Auftrag gegengelesenen Rahmeneingänge (E₁₁-Hebel §3 in `opus-c12-eingaenge.md`) bräuchte man nur Dimensionsschranken. Sie setzen aber dieselben Räume J, S, C, H voraus.

Ein mathematisches Hindernis habe ich nicht gefunden. Grund des Abbruchs: Aufwand. Die E₁₁-Kette braucht zuerst eine Formalisierung der Räume HP_i des bewegten Rahmens samt ihrer Dimensionen. Das ist mehr, als in die übrigen fünf Rechenblöcke passt. Begonnen habe ich E₁₁ nicht; Teildateien dazu gibt es nicht.

## Technisches

- Ist `Dsum G` als `abbrev` für `∀ P, ↥(G P)` gesetzt, so scheitern `LinearMap.finrank_range_add_finrank_ker` und verwandte Sätze für Abbildungen, deren Definitionsbereich ein Unterraum von `Dsum G` ist. Die Unifikation zwischen `Pi.addCommMonoid` und `AddCommGroup.toAddCommMonoid` schlägt fehl. Abhilfe: `def Dsum` mit eigenen Instanzen `AddCommGroup`, `Module (ZMod 2)` und `FiniteDimensional`.
- Über `ZMod 2` wählt Lean für Untermoduln die Instanz `AddSubgroupClass.instZModModule` statt `Submodule.module`. In `M11Defect.lean` sind deshalb `AddSubgroupClass.instZModModule` und `AddSubgroupClass.instZModSMul` innerhalb des Abschnitts abgeschaltet.
- `Pi.single` auf `Dsum G` braucht das explizite Argument `(M := fun Q => ↥(G Q))` (Hilfsdefinition `dsingle`).

## Dateien dieses Auftrags

- `erkundung/char2-allgemein/lean/paket-m11-rest/M11Defect.lean`
- `erkundung/char2-allgemein/lean/paket-m11-rest/M11Rest.lean`
- `erkundung/char2-allgemein/lean/paket-m11-rest-module.txt`
- `.github/workflows/erkundung-n2n.yml` (ein Matrixeintrag samt Pfaden)
- `versuche/V-M11R-LEAN-m11-rest.md`
- dieser Bericht

## Gelesen

`CLAUDE.md`; `versuche/` nach Titel, ganz `V-M11-LEAN-m11.md`, `V-K67-LEAN-k6-k7.md`, `V-K57-LEAN-k5-k7.md`, `V-RB-LEAN-rahmenbruecke.md` (Technisches); der Auftrag; `opus-lean-m11.md`; `opus-lean-k6-k7.md`; `erkundung/a10-a12/fable-beweisarchitektur.md` §4; `erkundung/a10-a12/codex-astra-a11-a12-f2.md` §§3–4; `erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md` §§1–4 (Anfang); `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §§1–3 (Anfang); die Lean-Dateien der Vorgängerpakete in den benutzten Teilen; `.github/workflows/erkundung-n2n.yml`; `.github/scripts/erkundung_pakete.py` (benutzt). `codex-astra-e11-u2-luecke.md` und `opus-c12-eingaenge.md` habe ich nicht gelesen.
