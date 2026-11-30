# S11-07: Probe D-14, zweiter Beweis der Aussage von `Fam.kern_fam` aus Satz (K)

- Auftrag: S11-07, Stufe 11, Runde 3 (Lean-Auftrag: Probe nach PROTOKOLL.md Abschnitt 3, Stufe 11, Absatz „Nach dem Tor“)
- Grundlage: Bauplan `lean/prosa/s11_familie3_bauplan.md`, Abschnitt 12 und Abschnitt 8.2, Zeile D-14
- Ausgangsstand: `stufe11` bei `8301e74`
- Die Probe ändert keinen Status. Dieser Bericht setzt keinen Status.

## 1. Geänderte Dateien

| Datei | Änderung |
|---|---|
| `lean/YangBounds/Fam3Probe.lean` | neu: Satz `YangBounds.Fam3.kern_fam_via_K` (D-14) |
| `lean/Axioms.lean` | ein `public import YangBounds.Fam3Probe` und eine Zeile `#print axioms YangBounds.Fam3.kern_fam_via_K -- D-14` |
| `.github/scripts/lean_report.py` | eine Zeile in `MAIN_THEOREMS` für D-14 (eigener Eintrag, die Liste `SKELETON_FAMILY3` bleibt unverändert) |
| `lean/prosa/s11_07_probe.md` | dieser Bericht |

Keine andere Datei ist geändert. Die Dateien zu B-036 (`Fam*.lean` der Stufe 8, `MatMulRank/ChallengeFamily.lean`, `MatMulRank/SolutionFamily.lean`, `MatMulRank/FamilyCheck.lean`, `lean/comparatorFamily.json`, `lean/palomarFamily/`) und alle übrigen vorhandenen Lean-Dateien sind unverändert.

## 2. Aussage

```lean
theorem kern_fam_via_K (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) : False
```

im Namensraum `YangBounds.Fam3`, mit `variable {K : Type u} [Field K]` und denselben Öffnungen wie `FamKern.lean` (`open S4BedingterAusschluss K327 Module`, `open S8 (f0N)`; dazu `Fam`, damit die Namen ohne Präfix gleich aufgelöst werden). Binder, Typen und Schluss stimmen Zeichen für Zeichen mit `Fam.kern_fam` (`lean/YangBounds/FamKern.lean`, Zeilen 30 bis 32) überein; nur der Name ist neu, wie Abschnitt 12 des Bauplans ihn nennt.

## 3. Beweis

Wie im Bauplan, Abschnitt 12, Schritte 1 bis 3:

1. `Fam.kpp_fam k hk alg hs h2`: dim K″ = 15k + 6. `Fam.spaces_fam k hk alg hs h2`: dim K′ = 9k + 4, dim V_0 + 2 = 3k, dim J³_0 = 6k + 2.
2. Daraus dim K″ = dim K′ + dim J³_0 (`omega`), die Voraussetzung von Satz (K).
3. `Fam3.satzK alg hs hf hK`: dim V_0 + 12·(5k + 2) ≤ 4·dim K″ = 60k + 24, also dim V_0 = 0. Mit dim V_0 + 2 = 3k und k ≥ 1 ist das ein Widerspruch (`omega`).

Kein Schritt ist offen geblieben; ich habe keinen mathematischen Befund.

## 4. Welche vorhandenen Sätze der Beweis benutzt

Unmittelbar im Beweis benutzt:

| Satz | Datei | Rolle |
|---|---|---|
| `YangBounds.Fam3.satzK` (D-04, Satz (K)) | `Fam3SatzK.lean` | Schritt 3 |
| `YangBounds.Fam.kpp_fam` (F-14 der Stufe 8, dim K″ = 15k + 6) | `FamGM.lean` | Schritt 1 |
| `YangBounds.Fam.spaces_fam` (Räume der Stufe 8: dim K′, dim V_0, dim J³_0) | `FamRestfall.lean` | Schritt 1 |

Sonst nur die Taktik `omega`. Kein `sorry`, kein eigenes Axiom, kein `native_decide`.

Mittelbar (über die Beweise dieser drei Sätze, laut Quelltext auf `8301e74`): `Fam.kpp_fam` benutzt `S8.kpp_dim_bound_alg` (die Dimensionsschranke (★)), `Fam.decomp_gen` und `Fam.spaces_fam`; `Fam.spaces_fam` benutzt `Fam.restfall_fam` (Restfall), `Fam.scaled_basics_gen`, `Fam.spaces_gen` und `Fam.decomp_gen`; `Fam3.satzK` benutzt `Fam3.k1`, `Fam3.k2`, `Fam3.k3` und `K327.decomp_finrank_Kprime`. Das sind die im Bauplan, Abschnitt 12, erlaubten Sätze der Stufe 8 (Restfall, Räume, Dimensionsschranke).

**Nicht benutzt:** `Fam.kern_fam`, `Fam.satzG_G0_G3_fam` (Satz G), `Fam.G4'_fam` ((G4′)) und `Fam.local_fam` ((G21′)). `Fam3Probe.lean` importiert `YangBounds.Fam3SatzK` und `YangBounds.FamGM`. Die transitive Hülle dieser Importe innerhalb des Projekts (mit einem Skript aus den `import`-Zeilen ausgerechnet) enthält `FamKern`, `FamSatzG`, `FamG4`, `FamLocal` und `FamOperators` nicht. Diese vier Sätze sind beim Elaborieren von `Fam3Probe.lean` also gar nicht sichtbar und können nicht benutzt sein.

Hinweis zur Einordnung: `Fam3.k2` hängt nach Abschnitt 8.2 des Bauplans an Hilfssätzen aus `K327SatzG.lean` (Satz G der Stufe 6 für ⟨3,2,7⟩, allgemeine Hilfssätze wie `satzG_finrank_kOn`); `K327SatzG` liegt deshalb in der Importhülle. Das ist nicht die Strecke nach K″ der Stufe 8, die der Auftrag ausschließt.

## 5. Axiom-Bericht

Neue Zeile in `lean/Axioms.lean`: `#print axioms YangBounds.Fam3.kern_fam_via_K -- D-14`, dazu der Eintrag in `MAIN_THEOREMS` in `.github/scripts/lean_report.py`. Lauf, Job und ausgegebene Axiome stehen im Pull Request und in der Meldung an den Orchestrator; maßgeblich ist der Lauf in GitHub Actions.

## 6. Lokaler Bau

Lean 4.36.0 (Commit `611c117`) über das Archiv aus den GitHub-Releases von `leanprover/lean4`, eingebunden mit `elan toolchain link`, weil `elan` die Toolchain sonst nicht selbst holt. Mathlib-Cache über `lake exe cache get` von `cache.mathlib.org` (9.117 Dateien, Exit-Code 0). Keine gesperrte Domain.

- `lake build YangBounds.Fam3Probe`: `Build completed successfully (3997 jobs)`, 47 s Wanduhr. Keine Warnung und kein Fehler in `Fam3Probe.lean`; Warnungen nur aus vorhandenen Dateien (Linter `unusedSimpArgs`, etwa in `FamBasics.lean`).
- Eine Prüfdatei außerhalb des Repos (nicht eingecheckt) mit `import YangBounds.Fam3Probe` gab aus:
  - `'YangBounds.Fam3.kern_fam_via_K' depends on axioms: [propext, Classical.choice, Quot.sound]`
  - In der transitiven Hülle der Konstanten, die der Beweis benutzt: `Fam3.satzK`, `Fam.kpp_fam`, `Fam.spaces_fam`, `Fam.restfall_fam`, `S8.kpp_dim_bound_alg` kommen vor; `Fam.kern_fam`, `Fam.satzG_G0_G3_fam`, `Fam.G4'_fam`, `Fam.local_fam` kommen nicht vor und sind in der Umgebung der Prüfdatei gar nicht vorhanden.

## 7. Ergebnis der Läufe

GitHub Actions, Workflow `lean-project.yml` (Job „Build lean/ and report axioms“) auf dem Kopf `ec3b494` des Pull Requests 294: Lauf 46387067779, Job 141740036291, Ergebnis success. Aus dem Protokoll des Jobs:

- `SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log` (die Warnungen zu `sorry` in den Aussagen-Dateien `MatMulRank/Challenge*.lean` sind dort vorgesehen und werden vom Bericht nicht gezählt)
- `'YangBounds.Fam3.kern_fam_via_K' depends on axioms: [propext, Classical.choice, Quot.sound]`, Zeile `[STANDARD] YangBounds.Fam3.kern_fam_via_K`
- `SKELETON <3,2,5k+2> (F-01 to F-25): 0 with sorryAx, 25 without sorryAx (STANDARD)` und `SKELETON <3,2,5k+3> (D-01 to D-04): 0 with sorryAx, 4 without sorryAx (STANDARD)`, wie vor der Änderung

Der Bericht wurde danach nur um diesen Abschnitt ergänzt; der Lauf auf dem neuen Kopf steht im Pull Request.

## 8. Was die Probe zeigt

Wie Abschnitt 12 des Bauplans: Satz (K) in seinem Lean-Wortlaut ist mit dem Satz zu B-036 verträglich und ersetzt dort die Glieder 8 bis 10 des Wegs der Stufe 8. Die Probe kann Satz (K) nicht widerlegen. Sie hätte einen falschen Wortlaut von (K) (etwa eine andere Zahl als 12m oder vertauschte Seiten) abgefangen. Sie ändert keinen Status.

## 9. Verbrauch

Ein Thread, keine Subagenten, keine Fremdmodell-Anfrage. Dauern aus den Git-Zeitstempeln.
