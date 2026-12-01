# Bericht S12-05: Definitionen und die Bausteine (D1) bis (D4) in Lean

> Dieser Bericht setzt keinen Status und enthält kein Prüfurteil. Den Status setzt nur der Orchestrator. Maßgeblich ist der Lauf in GitHub Actions auf `stufe12` mit dem Axiom-Bericht.

- Auftrag: S12-05, Stufe 12, Runde 2, Punkt 3 des Tors, Auftrag A aus Abschnitt 15.2 des Bauplans `lean/prosa/s12_328_bauplan.md`. Rolle: Formalisierer.
- Grundlage: `stufe12` bei `cf4f875`; vor dem Pull Request `stufe12` bei `290762c` in den Zweig gemergt (gewöhnlicher Merge).
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitt 3 (Stufe 6 mit den Regeln „Aussagen ändern“ und „Lücken“, Stufe 12); `STATUS.md` (Abschnitt „Stand“); `LOG.md` (Einträge zur Stufe 12); `versuche/README.md` und die Dateiliste von `versuche/` (nichts zu ⟨3,2,8⟩ oder zum Raum D); `palomar/ANFORDERUNGEN.md` (Anfang); im Bauplan die Abschnitte 0 bis 4, 9, 15 bis 18. Aus `lean/`: `YangBounds/Fam3K3.lean` ganz (Vorlage), die Definitionen von `f0N`, `V0`, `Jspace`, `cVec`, `Scaled`, `onSet`, `KOn`, `jv`, `piv`, `kappa`, `Theta`, `decomp_W_Theta_eq_zero`, `famV0_f0N_le_J`; `Axioms.lean`; `.github/scripts/lean_report.py`.
- Nicht gelesen: `erkundung/astra-erweiterung-4/` und die übrigen Prosa-Dateien unter `erkundung/`, `pruefvermerke/`, `archiv/`.
- Eingeblendet waren der Index des Projektgedächtnisses und die Einzeleinträge `lean-yang-bounds`, `lean-build-cloud` und `git-regeln`. Benutzt habe ich aus `lean-build-cloud` den Hinweis, die Toolchain aus den GitHub-Releases zu laden.
- Keine Subagenten, kein Fremdmodell.

## 1. Ergebnis

Neue Dateien, beide im Namensraum `YangBounds.R328`:

| Datei | Inhalt | Zeilen | SHA-256 |
|---|---|---|---|
| `lean/YangBounds/R328Defs.lean` | `lVec`, `cLam`, `Gmap`, `Dsp`, `Usp`, `lVec_mul_mem_J` (mit Beweis), `piN`, `piNl`, `Fl`, `B0Sep` | 94 | `f828c12fbfe2c16b7d28aab3c52707ca7d353ca6af0ee8aa6185c747b6812145` |
| `lean/YangBounds/R328D.lean` | L-01 `d1`, L-02 `d2`, L-03 `d3`, L-04 `d4`, dazu Hilfssätze | 317 | `18ccd38d09ee9a18d6a4ca192ffc5f5af8a06d91c6ef439960b326e4fbfb2d2a` |

Kein `sorry`, kein eigenes Axiom, kein `native_decide`, keine Warnung in den beiden Dateien. Geändert außerdem: `lean/Axioms.lean` (eine `public import`-Zeile, ein eigener Block mit vier `#print axioms`-Zeilen) und `.github/scripts/lean_report.py` (ein Block mit vier Zeilen in `MAIN_THEOREMS`, damit der Bericht in Actions je Satz eine Zeile `AXIOM-RESULT` zeigt). Sonst keine Datei.

**Lokaler Lauf** (Lean 4.36.0 aus den GitHub-Releases von `leanprover/lean4`, Mathlib-Cache über `lake exe cache get`, beides ging ohne Sperre): `lake build` grün (4421 Jobs). `#print axioms` in einer Prüfdatei außerhalb des Repos:

```
'YangBounds.R328.d1' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.R328.d2' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.R328.d3' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.R328.d4' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Maßgeblich ist der Lauf in Actions; Lauf- und Jobnummern stehen in der Meldung an den Orchestrator und im Pull Request.

## 2. Wortlaut

Die vier Sätze stehen **wörtlich wie in Abschnitt 9.3** des Bauplans, mit denselben Voraussetzungen: `d1` und `d2` mit `hs : Scaled alg`, `d3` und `d4` ohne. Die Definitionen stehen wie in Abschnitt 9.2, mit einer Änderung nur der Form:

| Stelle | alt (Bauplan 9.2) | neu | Grund |
|---|---|---|---|
| `Dsp` | `def Dsp : Submodule K ((Fin r → K) × (Fin r → K)) := …` | `noncomputable def Dsp : …` (Rumpf gleich) | Lean verlangt `noncomputable`, weil `Yset` es ist; sonst baut die Datei nicht |
| `Usp` | `def Usp : Submodule K (Fin r → K) := …` | `noncomputable def Usp : …` (Rumpf gleich) | ebenso, wegen `Om` |

Der Inhalt ändert sich dadurch nicht. Keine Aussage wurde geändert.

## 3. Beweise und Abweichung von der Vorlage

Reihenfolge der Arbeit: Definitionen, dann (D1), (D2), (D4), (D3). Die vier Beweise entstanden in einem Zug; beim ersten Bau scheiterten nur `noncomputable` (Abschnitt 2) und ein Umschreibschritt in (D2) (Koordinaten `jv` statt der ausgeschriebenen Summe). Commits: Definitionen, dann `R328D.lean`, dann Axiom-Bericht; einzelne Commits je Satz gab es deshalb nicht.

- **(D1)** Abschrift der Schritte (6.1), (6.2) aus `Fam3.k3`: Ψ auf K′ × K′ ist surjektiv auf K^Y (mit (T4), (T6) und b_i = a_i·b_0 auf Y), dann Rangsatz für Ψ auf K^r × K^r und Dimensionsformel für E ⊓ ker Ψ. Die Abbildung auf K^r × K^r ist hier genau `(onSet Y).comp (Gmap alg)`, sodass `Dsp alg` definitionsgleich mit E ⊓ ker Ψ ist.
- **(D2)** Schritte (D2.2) bis (D2.4) des Bauplans: u = κ(ℓh) + λ_1(c_1h − a_1κ(h)) + λ_2(c_2h − a_2κ(h)) und s = b_0π(ℓh) − λ_1b_1π(h) − λ_2b_2π(h) liegen in K′ nach `brent_groups_gen` (Teile 7, 8, 10). Die Gleichung G(F_λ(h)) = c·(π(h) + b_0h) ist reine Algebra (`Gmap_Fl`, ohne (SC)); auf Y ist c_λ = 0.
- **(D3)** Reine Algebra ohne (SC): Mit π(ℓh) = π(w) (`piNl` und `piN` sind `piJ` auf demselben Element von J) folgt die Gleichung aus `Gmap_Fl` für h und w und `ring`. Die Aussage hängt an keiner Eigenschaft des Verfahrens außer der Linearität von π auf J; dass die Gegenprobe sie an keinem Vektor prüfen konnte, ist für den Lean-Beweis ohne Belang.
- **(D4)** (D4.1): Das Tripel (ℓh, −λ_1h, −λ_2h) liegt in J³, Θ davon ist −c_λ·h, also null; `decomp_W_Theta_eq_zero` gibt λ_1h = λ_2h = 0, und aus λ ≠ 0 folgt h = 0. (D4.2): c²h = 0 gibt (c(t)h(t))² = 0 je Stelle, also c·h = 0. Ohne (SC), ohne Bedingung an die Charakteristik.

Öffentliche Hilfssätze in `R328D.lean`: `piN_apply`, `piNl_apply`, `Fl_fst`, `Fl_snd`, `Gmap_apply`, `lVec_mul_b0_add_cLam`, `Gmap_Fl`, `f0N_mul_mem_J`. Sie sind keine Sätze des Gerüsts.

## 4. Lücken

Keine. Jeder Schritt aus Abschnitt 4 des Bauplans ist in Lean nachvollzogen; kein Wortlaut musste inhaltlich geändert werden.

## 5. Verbrauch

Keine Subagenten, keine Fremdmodell-Anfragen. Dauer aus Git: Beginn des Auftrags 16:13 UTC (Vergabe), Commits auf dem Zweig `claude/project-thread-s1l9xk` siehe `git log`.
