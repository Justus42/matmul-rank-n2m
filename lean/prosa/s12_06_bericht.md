# Bericht S12-06: (E0) und Nebenfall dim V_0 = 0 in Lean

> Diese Datei setzt keinen Status und enthält kein Prüfurteil. Den Status setzt nur der Orchestrator. Maßgeblich ist der Lauf in GitHub Actions auf dem Zweig dieses Auftrags und nach dem Merge auf `stufe12`.

- Auftrag: S12-06, Stufe 12, Runde 2, Punkt 3 des Tors, Auftrag B aus Abschnitt 15.2 des Bauplans. Rolle: Formalisierer.
- Grundlage: `lean/prosa/s12_328_bauplan.md` auf `stufe12` (Kopf `cf4f875` beim Lesen, `290762c` beim Zusammenführen), Abschnitte 4, 5, 9.3, 9.4, 11, 15.2.
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitt 3 (Stufe 6 mit „Aussagen ändern“ und „Lücken“, Stufe 12); `STATUS.md` (Abschnitt „Stand“); `LOG.md` (Einträge zur Stufe 12); `versuche/README.md` und die Dateiliste von `versuche/` (keine Datei zu ⟨3,2,8⟩ oder zum Raum D); der Bauplan ganz bis auf die Abschnitte 6, 7, 11 bis 14 im Einzelnen; aus `lean/YangBounds/` ganz `Fam3K3.lean`, dazu Satzköpfe und Definitionen in `Fam3Spaces.lean`, `Fam3Kpp.lean`, `Fam3K1.lean`, `Fam3K2.lean`, `FamDefs.lean`, `FamBrent.lean`, `FamBasics.lean`, `S8KppAnwendung.lean`, `K327Decomp.lean`, `K327Defs.lean`; `palomar/ANFORDERUNGEN.md` (Liste der Anforderungen).
- Nicht gelesen: `erkundung/`, `archiv/`, `pruefvermerke/`.
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt drei Einzeleinträge (`yang-n3-prosa`, `lean-yang-bounds`, `git-regeln`). Benutzt habe ich daraus nichts.
- Keine Subagenten, kein Fremdmodell.

## 1. Ergebnis

Neue Datei `lean/YangBounds/R328E0.lean` (Namensraum `YangBounds.R328`) mit den beiden Sätzen aus Abschnitt 9.3 des Bauplans, **im Wortlaut des Bauplans, ohne Änderung**:

```lean
theorem e0 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hY : (Yset alg).card = 2 * finrank K (Kprime alg)) :
    3 * finrank K (f0N alg) ≤ m

theorem nebenfall_V0 (alg : BilinearAlgorithm K 3 2 8 39) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) (hV : finrank K (V0 alg) = 0) : False
```

Beide ohne `sorry`. Lokaler Bau (Lean 4.36.0, Mathlib aus dem Cache) und `#print axioms`:

```
'YangBounds.R328.e0' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.R328.nebenfall_V0' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Die Datei importiert nur Dateien, die schon auf `stufe12` liegen (`Fam3K1`, `Fam3K2`, `Fam3K3`, `Fam3Kpp`, `Fam3Spaces`), nicht `R328Defs.lean` oder `R328D.lean`. Keine eigenen Axiome, kein `native_decide`. Kopf mit `module`, `public import`, `@[expose] public section` wie die `Fam3*`-Dateien. Alle Hilfssätze und Hilfsdefinitionen sind `private`.

## 2. Beweisweg

Nach Abschnitt 5.1 des Bauplans, Schritte (E0.1) bis (E0.4). D, G und F_λ entstehen nur im Beweis, nach der Bauart von `Fam3.k3`:

| Hilfssatz (`private`) | Schritt | Inhalt |
|---|---|---|
| `psiY`, `dspE0` | – | Ψ(u, s) = (b_0·u − s)\|_Y auf K^r × K^r; D = (K′ × K′) ∩ ker Ψ |
| `dspE0_finrank` | (D1), (E0.1) | dim D + \|Y\| = 2·dim K′; Abschrift der Schritte `hrange` bis `hD` aus dem Beweis von `Fam3.k3` |
| `dspE0_eq_zero` | (E0.1) | aus \|Y\| = 2·dim K′: jedes (u, s) ∈ K′ × K′ mit (b_0u − s)\|_Y = 0 ist null |
| `piJ_u_mem_i`, `piJ_s_mem_i` | (D2.2), (D2.3) | `Fam3.piJ_u_mem` und `Fam3.piJ_s_mem` für a_i, b_i, c_i mit i = 1, 2 statt nur i = 1 |
| `e0_F_zero` | (D2.4), (E0.1), (E0.2) | für x, a_i·x ∈ J: π(a_ix) − a_iπ(x) + c_ix = 0 und c_i·(π(x) + b_0x) = 0 |
| `e0_triple` | (E0.2), (E0.3), (T7) | aus h_0 + a_1h_1 + a_2h_2 = 0 mit h_i ∈ f_0(N): c_1h_1 + c_2h_2 = 0 (auf Y wegen c_1 = c_2 = 0, außerhalb Y über π(h)(t) = −b_0(t)h(t)), das ist Θ(h_0, h_1, h_2), und `K327.decomp_W_Theta_eq_zero` gibt h_i = 0 |
| im Beweis von `e0` | (E0.4) | σ : f_0(N)³ → J, (h_0, h_1, h_2) ↦ h_0 + a_1h_1 + a_2h_2, injektiv; `S8.finrank_Jspace` |

Abweichung im Weg, nicht im Wortlaut: (E0.3) benutzt statt (T17) (`Fam.decomp_gen`, Teil 3) direkt Θ(h) = Σ b_i·h_i (`Theta_apply` in der Form von `decomp_W_Theta_eq_zero`) und setzt h_0 = −a_1h_1 − a_2h_2 ein; dann ist Θ(h) = c_1h_1 + c_2h_2 eine Rechnung mit `linear_combination`. Bei (E0.2) wird statt t ∈ Ω die Bedingung t ∉ Y benutzt; nach (T1) ist das dasselbe (`scaled_basics_gen`, Teil 5).

`nebenfall_V0` nach (N0.1) des Bauplans: `Fam3.spaces_fam3` und `Fam3.kpp_fam3` mit k = 1 geben dim K′ = 15 und die beiden Fälle; Teil 4 von `Fam3.k1` gibt den 𝒜-Modul K″, `Fam3.k2` gibt 78 ≤ 2·dim K″ + |Y|, `Fam3.k3` gibt dim V_0 + 2|Y| ≤ 60. Im Fall 1 widerspricht dim V_0 + 1 = 3 der Voraussetzung dim V_0 = 0. Im Fall 2 ist dim K″ = 24, also |Y| = 30 = 2·dim K′, und `e0` gibt 9 ≤ 8. Die Sätze der Stufe 11 sind für `BilinearAlgorithm K 3 2 (5 * 1 + 3) (24 * 1 + 15)` formuliert; Lean nimmt `alg : BilinearAlgorithm K 3 2 8 39` dort ohne Umweg an. Die Gleichungen werden vor `omega` mit ausgeschriebenem Typ neu angegeben, weil `omega` die Ausdrücke mit `5 * 1 + 3` und `8` sonst als verschiedene Atome liest.

## 3. Wortlaut, Lücken

- **Wortlautänderungen: keine.** Beide Sätze stehen zeichengleich wie in Abschnitt 9.3 des Bauplans.
- **Lücken: keine gefunden.** Jeder Schritt von (E0.1) bis (E0.4) und (N0.1) ist in Lean bewiesen.
- Hinweis: (E0) braucht die Voraussetzung (SC) (`hs`) für (T1), (T4) bis (T6) und den Rangsatz; (SN2) und (FE) braucht nur `nebenfall_V0`, über `spaces_fam3` und `k2`.

## 4. Geänderte Dateien

- `lean/YangBounds/R328E0.lean` (neu)
- `lean/Axioms.lean`: eine `public import`-Zeile und ein eigener Block mit zwei `#print axioms`-Zeilen (L-05, L-06)
- `.github/scripts/lean_report.py`: zwei Zeilen in `MAIN_THEOREMS` (L-05, L-06), damit der Axiom-Bericht in Actions beide Sätze einzeln nennt
- dieser Bericht

Keine andere Datei geändert. Läufe in Actions, Pull Request und Merge stehen in der Meldung an den Orchestrator und im Logbuch, nicht hier.

## 5. Werkzeug

Lean-Toolchain v4.36.0 als Release-Archiv von github.com geladen (die Abfrage von elan nach der neuesten eigenen Version scheiterte mit 403, die Toolchain selbst ließ sich laden), Mathlib-Cache von `cache.mathlib.org` vollständig. Keine gesperrte Domain hat die Arbeit aufgehalten.
