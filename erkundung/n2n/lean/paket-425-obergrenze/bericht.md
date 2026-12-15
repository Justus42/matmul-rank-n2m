Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zum Auftrag „Obergrenze R(⟨4,2,5⟩) ≤ 32 in Lean, Charakteristik ≠ 2“

Auftrag: `erkundung/n2n/auftrag-opus-lean-425-obergrenze.md`. Bearbeitet von Claude Code am 15.12.2026.

## 1. Lesestand

- Erster Commit auf `main`, der die Auftragsdatei enthält: `7f417edfdba959cb16034e83ca96a6ccca4d77e7` („Ablage Codex Buendelsatz, Auftraege Obergrenze und Antigravity, Stufe-17-Ergaenzung“).
- Der Zweig dieses Auftrags geht von `main` bei `ebc281efa9863015f10d32df10941c7522a48815` ab. Die Auftragsdatei ist dort unverändert.
- Gelesen habe ich `CLAUDE.md`, die Auftragsdatei und Abschnitt 11.3 von `PROTOKOLL.md` (Lizenzregel, zu Regel 10). Zum Nachschlagen habe ich außerdem gelesen:
  - `erkundung/claude-425-pruefung/bericht.md`, Kopf und §3a, dazu `check_32.py` und `lib425.py` dort;
  - `lean/YangBounds/Upper4x2x4.lean` als Vorbild, `lean/YangBounds/Basic.lean` (Signaturen), `lean/MatMulRank/Solution.lean` (Brücke `tensorRank_eq_yangBounds`);
  - `erkundung/n2n/lean/paket-425/C425End.lean`, `erkundung/n2n/lean/paket-buendel/BundleStatements.lean` und `BundleSolution.lean`;
  - `erkundung/n2n/lean/paket-425-module.txt`, `.github/workflows/erkundung-n2n.yml` und `.github/scripts/erkundung_pakete.py`, um den Bau nachzustellen;
  - `lit/LIZENZEN.md` sowie per `grep` die Stellen zu Lizenzangaben des FMM-Katalogs: `erkundung/s7-07-einordnung-gegenbeispiel.md` §2.1 und die Zeile zu S7-04 in `LOG.md`.
- `STATUS.md`, `versuche/` und `pruefvermerke/` habe ich nicht gelesen.

## 2. Ergebnis

Neue Dateien in `erkundung/n2n/lean/paket-425-obergrenze/`:

| Datei | Inhalt |
|---|---|
| `Upper4x2x5.lean` | Modul `YangBounds.Upper4x2x5`: Koeffiziententabellen, ganzzahlige Tensoridentität per `decide +kernel`, das Verfahren `algorithm K h2` und `YangBounds.Upper4x2x5.rank_four_two_five_le_32` über `YangBounds.tensorRank` |
| `Upper425Solution.lean` | Modul `YangBounds.Upper425Solution`: die beiden Zielsätze über `MatMulRank.tensorRank` |
| `scheme-2x4x5-r32.json` | das Verfahren als Daten, ⟨2,4,5⟩, exakte rationale Koeffizienten, mit Quelle und Lizenz (§3) |
| `generate.py` | Generator: Auslesen der Quelle, exakte Prüfung, Vergleich mit der Lille-Datei, Erzeugung der Lean-Tabellen |
| `check.out` | Ausgabe von `generate.py check` |
| `bericht.md` | dieser Bericht |

Angehängt habe ich nur an `erkundung/n2n/lean/paket-425-module.txt`, und zwar zwei Zeilen mit Kommentar: `Upper4x2x5.lean` und `Upper425Solution.lean`, in dieser Reihenfolge. Sonst habe ich keine Datei geändert, auch keinen Workflow.

Die Zielsätze in `Upper425Solution.lean` lauten wörtlich wie im Auftrag, im Namensraum `MatMulRank`:

```lean
theorem rank_four_two_five_le_32 (K : Type u) [Field K] (h2 : (2 : K) ≠ 0) :
    tensorRank K 4 2 5 ≤ 32
theorem rank_four_two_five_eq_32 (K : Type u) [Field K] (h2 : (2 : K) ≠ 0) :
    tensorRank K 4 2 5 = 32
```

`tensorRank` ist dabei `MatMulRank.tensorRank` aus `lean/MatMulRank/Definitions.lean`. Das ist die `sInf`-Definition, deren Block auch `BundleStatements.lean` zeichengleich enthält. Die Beweise gehen so:

- `≤ 32`: `rw [tensorRank_eq_yangBounds]`, dann `YangBounds.Upper4x2x5.rank_four_two_five_le_32 K h2`.
- `= 32`: `le_antisymm` aus `≤ 32` und, nach derselben Brücke, `YangBounds.C425.n425_rank_ge_final K` (`paket-425/C425End.lean`).

Ich baue keine neue Brücke.

## 3. Quelle und Lizenz (Regel 10, Protokoll 11.3)

**Lille-Katalog.** Die Datei `https://fmm.univ-lille.fr/2x4x5_tensor.mpl.bz2` habe ich am 15.12.2026 geladen. Ihr SHA-256 ist `f9cb044f9666ea5e9a27662e4d826bb931ab9eacfccaa4fc8665cc9fbd1707c3`. Das ist dieselbe Summe wie in `erkundung/claude-425-pruefung/bericht.md` §3a. Der Katalog gibt keine Lizenz an; so steht es auch in `erkundung/s7-07-einordnung-gegenbeispiel.md` §2.1 und im LOG-Eintrag zu S7-04. Nach 11.3, zweite Regel, kopiere ich die Datei deshalb nicht ins Repo. Sie wird nur zur Laufzeit geholt und mit ihrer Prüfsumme genannt.

**Lizenzierte Quelle desselben Verfahrens.** Der Katalog nennt als Herkunft AlphaEvolve (Novikov u. a., arXiv:2506.13131). Die Autoren veröffentlichen die Zerlegung selbst:

- Repo `github.com/google-deepmind/alphaevolve_results`, Commit `4226acbf237ff9ad10ba7673a2af127a2d8a5971` (HEAD am 15.12.2026);
- Datei `mathematical_results.ipynb` (SHA-256 `2cce2543e48c89aa3e91614272a698a0147dd2548ea11cf92f1292b7435d38ff`), Abschnitt „Rank-32 decomposition of <2,4,5> over 0.5*Z“, Variable `decomposition_245`;
- Lizenz laut Kopf des Notebooks und `README.md`: „Copyright 2025 Google DeepMind Technologies Limited. All software is licensed under the Apache License, Version 2.0 … All other materials are licensed under the Creative Commons Attribution 4.0 International License (CC-BY).“ Die `LICENSE`-Datei des Repos ist Apache 2.0. Ich habe sie gelesen.

`generate.py check` zeigt (`check.out`), dass die 32 Triaden der DeepMind-Daten und der Lille-Datei **identisch** sind: dieselbe Reihenfolge, dieselben Koeffizienten. Ich habe sie als rationale Matrizen in der gemeinsamen Spurkonvention verglichen. Die Lille-Datei ist also eine Abschrift der DeepMind-Daten.

**Was im Repo liegt.** `scheme-2x4x5-r32.json` ist eine Abschrift von `decomposition_245`. Ich habe die float32-Felder in exakte Brüche umgeschrieben und je Produkt zusammengefasst, sonst nichts geändert. Quelle, Commit, Notebook-Prüfsumme, Urheberhinweis, Lizenz und Änderungsvermerk stehen in der Datei selbst. Dieselben Angaben stehen im Kopf von `Upper4x2x5.lean` und hier. Das erfüllt die Namensnennung nach CC-BY 4.0 und den Hinweis nach Apache 2.0. Ausgelesen habe ich das Notebook mit `ast.literal_eval`, ohne es auszuführen.

**Offen, für Orchestrator oder Justus:**

1. Nach 11.3 gehört zu jeder Übernahme eine Zeile in `lit/LIZENZEN.md`. Der Auftrag verbietet mir, andere Dateien zu ändern. Deshalb fehlt die Zeile noch. Vorschlag: `github.com/google-deepmind/alphaevolve_results | 4226acbf237ff9ad10ba7673a2af127a2d8a5971 | Apache-2.0 (Software) / CC-BY-4.0 (übrige Materialien), README und LICENSE gelesen | übernehmen mit Quelle und Lizenzhinweis; übernommen: Zerlegung decomposition_245 als Daten in erkundung/n2n/lean/paket-425-obergrenze/ | festgestellt am 15.12.2026`.
2. 11.3 nennt als Beispiele Apache 2.0, MIT und BSD für Code. Die Daten stehen in einer Code-Zelle des Notebooks. Damit fallen sie unter Apache 2.0 oder unter CC-BY 4.0; beides ist eine klare offene Lizenz. Falls CC-BY 4.0 für Daten nicht als „klare offene Lizenz“ gelten soll, müssten JSON-Datei und Tabellen wieder heraus. Dann wäre auch der Auftrag in dieser Form nicht ausführbar, denn die Lean-Tabellen sind selbst eine Abschrift der Daten.

## 4. Umrechnung ⟨2,4,5⟩ → ⟨4,2,5⟩

Die Quelle schreibt das Verfahren als Trilinearform

  tr(X Y Z) = Σₜ ⟨Uₜ, X⟩ ⟨Vₜ, Y⟩ ⟨Wₜ, Z⟩,  X: 2×4, Y: 4×5, Z: 5×2,

mit Uₜ[i][j] = F1[4i+j, t], Vₜ[j][k] = F2[5j+k, t] und Wₜ[k][i] = F3[2k+i, t] (Notebook-Konvention). Die Lille-Datei benutzt dieselbe Konvention.

Es gilt tr(XYZ) = tr(Zᵀ Yᵀ Xᵀ) = tr(Xᵀ Zᵀ Yᵀ). Mit X' = Xᵀ (4×2), Y' = Zᵀ (2×5) und Z' = Yᵀ (5×4) entsteht eine Zerlegung von ⟨4,2,5⟩ mit denselben 32 Termen. Als bilineares Verfahren C = A B mit A: 4×2 und B: 2×5 heißt das:

- u r i j = U_r[j][i] (Form auf A),
- v r p q = W_r[q][p] (Form auf B),
- w r s t = V_r[s][t] (Koeffizient von C[s][t]).

Das entspricht der Umrechnung in `erkundung/claude-425-pruefung/bericht.md` §3a (X = Aᵀ, Y = Cᵀ, Z = Bᵀ in der dortigen Bezeichnung). `generate.py check` prüft exakt über ℚ alle 1600 Koeffizientengleichungen, vor und nach der Umrechnung. Ergebnis: kein Defekt.

**Ganzzahlige Form.** Die Koeffizienten der Quelle liegen in {0, ±1/2, ±1, ±2}. Jeden Term skaliere ich mit Zweierpotenzen. Dabei werden alle drei Faktoren ganzzahlig, und jeder Term trägt den Gesamtfaktor 2³ = 8; den Überschuss bekommt jeweils `w`. Die Lean-Tabellen haben Einträge in {0, ±1, ±2} für `u` und `v` und in {0, ±1, ±2, ±4, ±8} für `w`. Die ganzzahlige Identität lautet

  Σ_r u r i j · v r p q · w r s t = 8 · [i = s ∧ j = p ∧ q = t].

`generate.py lean` prüft sie vor der Ausgabe in Python. In Lean prüft sie `decide +kernel`. Im Körper ist dann `coeff r = 8⁻¹ · w r`. Dafür wird (8 : K) = 2³ ≠ 0 aus `h2` gebraucht; das ist die einzige Stelle, an der die Charakteristik eingeht.

Die Tabellen in `Upper4x2x5.lean` sind zeichengleich mit der Ausgabe von `python3 -I generate.py lean scheme-2x4x5-r32.json`. Das habe ich mit `diff` geprüft; ausgenommen sind nur die drei Doc-Kommentare vor `def u`, `def v` und `def w`. Der SHA-256 der Datendatei steht im Kopf der Lean-Datei: `0cf6a9cb56216e221938bde7a1be8e52a8453339a0ccbfd902c22c9734f7d0fa`.

## 5. Bau und Laufzeit

Den Bau habe ich lokal nachgestellt, genau wie `.github/workflows/erkundung-n2n.yml` es für `paket-425` macht:

- Toolchain `leanprover/lean4:v4.36.0` und Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` per `lake exe cache get`; `lake-manifest.json`, `lakefile.toml` und `lean-toolchain` blieben unverändert.
- `erkundung_pakete.py stage` mit der ergänzten Liste: 47 Module, kein Namenskonflikt.
- `lake build` der 47 Module: Exit 0.
- `sorry-check`: `SORRY-COUNT|0`.
- `gen-axioms` und `axiom-report`: `AXIOM-SUMMARY|theorems=1324|nonstandard=0`.

Die Kopien unter `lean/YangBounds/` waren nur lokal und sind nicht committet.

Laufzeit auf 4 Kernen:

| Schritt | Zeit |
|---|---|
| `YangBounds.Upper4x2x5` allein, mit Kernel-Check der 1600 Indextupel × 32 Produkte | 11–12 s |
| `YangBounds.Upper425Solution` mit der ganzen Kette von `paket-425` ab Mathlib-Cache | 128 s |
| Axiomabfrage | 4 s |

Der Lauf in GitHub Actions steht beim Abschluss dieses Berichts noch aus. Er wird durch die Änderung an `paket-425-module.txt` im Pull Request ausgelöst.

## 6. `#print axioms`

Aus dem lokalen Bau, in den Dateien selbst ausgegeben:

```
'YangBounds.Upper4x2x5.tensor_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Upper4x2x5.rank_four_two_five_le_32' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_four_two_five_le_32' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_four_two_five_eq_32' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Kein `sorry`, kein `native_decide`, keine eigenen Axiome (`grep` auf `sorry`, `native_decide` und `^axiom` findet nur Kommentarzeilen). `Lean.ofReduceBool` taucht nicht auf.

## 7. Grenzen

- Die Sätze gelten nur für (2 : K) ≠ 0. Für Charakteristik 2 ist das Verfahren nicht definiert. Ob es dort eines mit 32 Produkten gibt, habe ich nicht untersucht (vgl. §3a des Prüfberichts).
- `rank_four_two_five_eq_32` erbt die Untergrenze `n425_rank_ge_final` mit der ganzen Kette von `paket-425`. Diese Kette ist ungeprüft.
- Eine Aussagen-Datei nur mit Mathlib-Importen (wie `BundleStatements.lean`) und eine Comparator-Konfiguration verlangt der Auftrag nicht; ich habe keine angelegt.
- Die Zeile in `lit/LIZENZEN.md` fehlt (§3, Punkt 1).

## 8. Verbrauch

Keine Subagenten, keine Fremdmodell-Anfragen. Etwa eine Sitzungsstunde, davon rund 10 Minuten für die Einrichtung von Lean und den Mathlib-Cache. Netzabrufe: Lille-Katalog (eine Datei), GitHub (Notebook, README, LICENSE, `git ls-remote`), Lean- und elan-Releases, Mathlib-Cache.
