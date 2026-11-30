# Bericht S11-04: Satz (K) und (K1) bis (K3) in Lean

> Dieser Bericht setzt keinen Status und enthält kein Prüfurteil. Den Status setzt nur der Orchestrator. Maßgeblich ist der Lauf in GitHub Actions (Protokoll 5.1).

- Auftrag: S11-04, Stufe 11, Runde 2, Punkt 3 des Tors. Rolle: Formalisierer (Lean-Auftrag).
- Grundlage: `PROTOKOLL.md` Version 0.13 (Abschnitt 3, Stufe 11, mit den Regeln „Aussagen ändern“ und „Lücken“ der Stufe 6), Bauplan `lean/prosa/s11_familie3_bauplan.md` auf `stufe11` (Merge `920e678`), Abschnitte 4.2 bis 4.5, 5, 6, 7, 8.2 und 11.2.
- Gelesen: `CLAUDE.md`, `PROTOKOLL.md` (Abschnitte 3 zu den Stufen 6 und 11, 5), `STATUS.md`, `LOG.md` (Einträge zur Stufe 11), Dateiliste von `versuche/` (nichts zu (K), V_0 oder ⟨3,2,5k+3⟩), der Bauplan ganz, `palomar/ANFORDERUNGEN.md` (Kopf), die benutzten Lean-Dateien unter `lean/YangBounds/` (`FamDefs`, `FamBasics`, `FamBrent`, `FamGM`, `FamSatzG`, `K327Defs`, `K327Decomp`, `K327Fibers`, `K327SatzG`, `S8KppAnwendung`, `S4BedingterAusschluss`, jeweils die benutzten Sätze), `lean/Axioms.lean`, `.github/scripts/lean_report.py`.
- Nicht gelesen: die Prosa der Fremdmodelle unter `erkundung/`, `pruefvermerke/`, `archiv/`.
- Eingeblendet waren der Index des Projektgedächtnisses und vier Einzeleinträge (`lean-yang-bounds`, `lean-upper-3x2x6`, `lean-build-cloud`, `git-regeln`). Benutzt habe ich daraus nur den Hinweis, dass `lake exe cache get` früher gesperrt war; das hat sich nicht bestätigt (siehe unten).
- Keine Subagenten, keine Fremdmodell-Anfrage. Nichts ins Projektgedächtnis geschrieben.

## 1. Ergebnis je Satz

Alle vier Sätze stehen ohne `sorry`, ohne eigenes Axiom und ohne `native_decide` im Namensraum `YangBounds.Fam3`. Lokaler Bau (Lean 4.36.0, Mathlib wie `lake-manifest.json`) grün; `#print axioms` lokal:

| Nr. | Lean-Name | Datei | Axiome (lokal) |
|---|---|---|---|
| D-01 | `YangBounds.Fam3.k1` | `lean/YangBounds/Fam3K1.lean` | `propext`, `Classical.choice`, `Quot.sound` |
| D-02 | `YangBounds.Fam3.k2` | `lean/YangBounds/Fam3K2.lean` | `propext`, `Classical.choice`, `Quot.sound` |
| D-03 | `YangBounds.Fam3.k3` | `lean/YangBounds/Fam3K3.lean` | `propext`, `Classical.choice`, `Quot.sound` |
| D-04 | `YangBounds.Fam3.satzK` | `lean/YangBounds/Fam3SatzK.lean` | `propext`, `Classical.choice`, `Quot.sound` |

Lauf- und Jobnummern in GitHub Actions: Abschnitt 5.

## 2. Wortlaut

**Keine Wortlautänderung.** Die Köpfe der vier Sätze sind zeichengleich mit Abschnitt 6.2 des Bauplans (Kontext nach 6.1: `variable {K : Type u} [Field K]`, `open S4BedingterAusschluss K327 Fam Module`, `open S8 (f0N)`). Der Wortlaut von `satzK` ist der des Protokolls (Stufe 11, „Der allgemeine Satz (K)“): für jeden Körper `K`, alle `m`, `r` und jedes Verfahren `alg : BilinearAlgorithm K 3 2 m r` mit (SC) (`hs : Scaled alg`) und (FE) (`hf : FiberProp alg`) folgt aus `finrank K (Kpp alg) = finrank K (Kprime alg) + finrank K (J30 alg)` die Ungleichung `finrank K (V0 alg) + 12 * m ≤ 4 * finrank K (Kpp alg)`. Zur Lesart von V_0 als J-Form `Fam.V0` siehe Bauplan 6.4.

## 3. Beweise und Abweichungen vom Gang der Prosa

- **D-01** folgt den Schritten (4.1) bis (4.5). Hilfssatz `Fam3.k1_theta_identity` ist (4.1), bewiesen mit `linear_combination b_l · (Syzygie)`. (4.2) aus `Fam.decomp_gen` Teil 7, (4.3) aus Teilen 4 und 5, Dimension über `Submodule.finrank_sup_add_finrank_inf_eq` und Injektivität von Θ auf J³_0 (`LinearMap.domRestrict`).
- **D-02** ist der Beweis von `Fam.satzG_G0_G3_fam` mit `Fin r` statt `Fin (24 * k + 10)`; die Zahl 9k + 4 ist durch r − dim K″ ersetzt (ohne Subtraktion: Σ|T_ξ| = Σd_ξ + Σ(|T_ξ| − d_ξ)), die 𝒜-Modul-Eigenschaft ist Voraussetzung, K^r = K″ + b_0·K′ kommt aus `Fam.decomp_gen` Teil 1. Schritte (5.1) bis (5.5).
- **D-03** folgt (6.1) bis (6.8) mit zwei Abweichungen in der Form, nicht im Inhalt:
  1. π auf J ist die lineare Abbildung `Fam3.piJ` (Koordinaten in der Basis q_k über `LinearEquiv.ofInjective`, wie Bauplan Abschnitt 7, Hinweis 1). `Fam3.piJ_u_mem` und `Fam3.piJ_s_mem` sind (6.3).
  2. D steht nicht als Kern einer Abbildung auf K′ × K′, sondern als `(K′ × K′) ⊓ ker Ψ` in K^r × K^r mit Ψ(u, s) = (b_0·u − s)|_Y. Grund: In dieser Mathlib-Fassung findet die Typklassensuche `Module.Free` für Unterräume eines Produkts von Unterraum-Typen nicht; der Umweg vermeidet solche Typen. Die Dimension kommt aus Ψ(K′ × K′) = K^Y (Schritt (6.1)), K′ × K′ + ker Ψ = K^r × K^r und der Formel für Summe und Schnitt: dim D = 2·dim K′ − |Y|. Φ : V_0 → D × D ist injektiv über die Gleichung c²·v = c·u(v) + a·(b·u(v) − s(v)) − (b·u(a·v) − s(a·v)) aus (6.5) und (6.6) mit `K327.decomp_W_Theta_eq_zero`.
- **D-04** ist (K.1) bis (K.4): `k1` Teil (iii), `k2`, `k3`, `K327.decomp_finrank_Kprime`, `omega`.

## 4. Lücken

**Keine.** Jeder Schritt der Abschnitte 4.2 bis 4.5 des Bauplans ließ sich wie beschrieben in Lean führen; keine Aussage musste geändert werden. (K3) braucht nur (SC), (K2) zusätzlich (FE) und die 𝒜-Modul-Eigenschaft, wie im Bauplan.

## 5. Bau

- Lokal: Toolchain `v4.36.0` von `github.com/leanprover/lean4/releases` geladen (elan nicht benutzt; `github.com/leanprover/elan/releases/latest` antwortet mit 403, `releases.lean-lang.org` war nicht erreichbar). Der Mathlib-Cache kam mit `lake exe cache get` von `cache.mathlib.org` (9117 Dateien), danach `lake build` der neuen Module grün. `lakecache.blob.core.windows.net` war nicht erreichbar, wurde aber nicht gebraucht.
- GitHub Actions: siehe Pull Request; Lauf- und Jobnummern meldet der Thread dem Orchestrator nach dem grünen Lauf auf dem Pull Request und auf `stufe11`.

## 6. Dateien und Verbrauch

- Neu: `lean/YangBounds/Fam3K1.lean`, `Fam3K2.lean`, `Fam3K3.lean`, `Fam3SatzK.lean`, dieser Bericht.
- Geändert: `lean/Axioms.lean` (Import `YangBounds.Fam3SatzK`, vier Zeilen `#print axioms`), `.github/scripts/lean_report.py` (Liste `SKELETON_FAMILY3` mit vier Zeilen und Summenzeile `SKELETON <3,2,5k+3>`). Bestehende Zeilen unverändert. Keine andere Datei geändert, insbesondere keine Datei zu B-034, B-035, B-036.
- Zeiten: aus den Git-Zeitstempeln des Zweigs `claude/project-thread-fqksyo` (Basis `stufe11` bei `920e678`).
