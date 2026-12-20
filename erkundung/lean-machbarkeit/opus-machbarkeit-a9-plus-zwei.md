Außerhalb der Stufen, kein Status.

# Lean-Machbarkeit für A₉ und Stapleton + 2

Autor: Claude Code (Opus)

Auftrag: `erkundung/lean-machbarkeit/auftrag-opus-machbarkeit-a9-plus-zwei.md`. Lesestand: `main` bei `62c6217` (Merge von Pull Request #1670), dazu der Sammelzweig `stufe17` bei `8b2ee02`. Ich habe keinen neuen Lean-Code geschrieben und nichts unter `lean/` geändert.

## Kurztabelle

| Gegenstand | Machbar? | Aufwand | Größtes Risiko |
|---|---|---|---|
| A. R(⟨3,2,9⟩) = 45 über jedem Körper | ja. Das Paket baut heute lokal gegen `lean/` auf `main`, ohne `sorry` und nur mit den drei Standard-Axiomen. | 31 Dateien zeichengleich portieren (13 469 Zeilen), dazu 4 neue Dateien mit etwa 200 bis 300 Zeilen. Ablauf wie in Stufe 17: **4 bis 6 Claude-Code-Sitzungen**, dazu die üblichen Fremdmodell-Anfragen (Sol, Red-Team). | Kein Bau-Risiko. Offen ist, ob der Inhalt trägt: Die Kette A bis N (die Fallanalyse von Profil A in Charakteristik 2) hat in der Prosa keinen Status. Lean prüft nur, dass die Lean-Sätze aus ihren Definitionen folgen. Dazu kommt ein Namenskonflikt zwischen `RankNineAllO.lean` und der Aussagen-Datei, wenn sie denselben Satznamen benutzen (§A.4). |
| B. Stapleton + 2: (n+p)m + n ≤ R(⟨n,p,m⟩), n ≥ 4, p ≥ 3, m ≥ n | ja, aber als echte Formalisierung, nicht als Portierung. Der S1-Rahmen aus B-044 trägt. Etwa zwei Drittel des neuen Wegs fehlen in Lean. | Etwa **4 350 bis 9 700 neue Zeilen**. Das sind **etwa 6 bis 19 Formalisierungssitzungen** und 4 bis 6 Sitzungen für den Stufenablauf, zusammen **etwa 10 bis 25**, Mitte bei 15. | Die lineare Rangschicht (Q1)/(Q2) mit der Kneser-Kette und die Kanalzerlegung (CH)/(KZ). Beide haben viele neue Objekte und keine Lean-Vorlage. Zusätzlich fehlt in Lean die Vertauschung von äußerer und innerer Dimension, die der Fall p > n braucht (§B.1). |

---

## A. R(⟨3,2,9⟩) = 45 über jedem Körper

### A.1 Importkette

**gerechnet.** Ein Python-Skript hat die `import`-Zeilen ab `RankNineAllO.lean` transitiv verfolgt. `YangBounds.X` habe ich zuerst unter `lean/YangBounds/` gesucht, dann in der Bauliste `erkundung/steigung-150-31/lean/paket-a9-module.txt`, `MatMulRank.X` unter `lean/MatMulRank/`. Mathlib und Lean-Kern habe ich nicht verfolgt. Ergebnis: 129 Module, davon 98 aus dem Hauptbaum (96 aus `YangBounds`, dazu `MatMulRank.Definitions` und `MatMulRank.Solution`) und 31 aus `erkundung/`.

| Paket unter `erkundung/steigung-150-31/lean/` | Dateien (Zeilen) |
|---|---|
| `paket-5` | `SmallRanks` (98) |
| `paket-7` | `SmallRanksNine` (119) |
| `paket-11` | `NineShortAnyChar` (117) |
| `paket-a9-a` | `RigidFrameA` (386) |
| `paket-a9-b` | `RigidWitnessB` (577) |
| `paket-a9-c` | `RigidNormalC` (775) |
| `paket-a9-d` | `RigidRowD` (838), `RigidBlockD` (654) |
| `paket-a9-e` | `RigidCubicE` (259), `RigidContractE` (421), `RigidLiftE` (178) |
| `paket-a9-f2` | `RigidQuotF2` (498) |
| `paket-a9-g` | `RigidIncidenceG` (541), `RigidQuarticG` (1 140), `RigidDefectG` (359) |
| `paket-a9-h` | `RigidG0H` (475) |
| `paket-a9-i` | `RigidRanksI` (493), `RigidSingularI` (537), `RigidSupportI` (364) |
| `paket-a9-j` | `RigidLineJ` (326), `RigidCountJ` (173), `RigidMeetJ` (302) |
| `paket-a9-k` | `RigidSliceK` (761), `RigidOrbitK` (223) |
| `paket-a9-l` | `RigidPlanesL` (929), `RigidOuterL` (395) |
| `paket-a9-m` | `RigidCubicsM` (690), `RigidQuadricM` (244) |
| `paket-a9-n` | `TorusCoreN` (299), `TorusBoundN` (238) |
| `paket-a9-o` | `RankNineAllO` (60) |

Zusammen 31 Dateien mit 13 469 Zeilen. Die größte Datei hat 1 140 Zeilen, liegt also weit unter der Palomar-Grenze von 10 000 physischen Zeilen. Alle 31 Dateien beginnen mit `module`. (gerechnet)

Die Obergrenze `Upper3x2x9.rank_three_two_nine_le_45` und ihr Vorgänger `Upper3x2x6` liegen schon auf `main` unter `lean/YangBounds/`. Laut `lean/prosa/s16_abhaengigkeiten.md` (Zeile 177) hängen die Sätze 3, 4 und 9 von Stufe 16 von `Upper3x2x9.lean` ab. (übernommen, `s16_abhaengigkeiten.md`)

**gerechnet.** Kein Dateiname der 31 kommt unter `lean/YangBounds/` auf `main` vor, und keiner unter den 70 Dateien, die `stufe17` gegenüber `main` unter `lean/` hinzufügt. `stufe17` ändert unter `lean/` keine vorhandene Datei, es fügt nur hinzu. Die Portierung kollidiert also weder mit `main` noch mit einem späteren Merge von `stufe17`.

### A.2 Baut das Paket gegen `main`?

**gerechnet (lokal).** Ich habe `lean/` von `main` (`62c6217`) in einen Wegwerfordner kopiert und die 31 Dateien nach `lean/YangBounds/` gelegt. Auch hier gab es keinen Konflikt. Die Toolchain v4.36.0 habe ich als Release von GitHub geladen und mit `elan toolchain link` verknüpft. `lake exe cache get` gab Exit 0. `lake build YangBounds.RankNineAllO` gab:

- `Build completed successfully (18507 jobs)`, Exit 0, Wandzeit 7 min 30 s einschließlich des Cache-Abrufs;
- keine Warnung `declaration uses 'sorry'`;
- keine Warnung aus einer der 31 Dateien (die 151 Warnungen im Protokoll stammen aus älteren Dateien des Hauptbaums);
- über alle 1 124 `#print axioms`-Ausgaben des Baus nur `propext`, `Classical.choice` und `Quot.sound`. Für die drei Sätze in `RankNineAllO.lean`:

```
'YangBounds.noCaseA_charTwo' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.rank_3_2_9_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_nine_eq_all' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Das Repo habe ich dabei nicht angefasst (`git status` danach leer).

**übernommen (GitHub Actions).** Der Workflow `erkundung-pakete.yml` lief zuletzt am 14.12.2026 auf `main` bei `742d44e` mit `success` (Lauf 49256030648). Seit diesem Commit hat sich unter `lean/` und `erkundung/steigung-150-31/lean/` nichts geändert (`git diff --stat 742d44e HEAD` ist leer). (gerechnet)

### A.3 `sorry`, Axiome, Charakteristik

- **`sorry`, `admit`, `native_decide`, `axiom`, `maxHeartbeats`:** Eine Textsuche in allen 31 Dateien fand keinen Treffer. `set_option` kommt nur als `linter.unusedSimpArgs false` vor. (gerechnet)
- **Axiome:** nur die drei Standard-Axiome, siehe A.2. (gerechnet)
- **Charakteristik:** Der Endsatz `MatMulRank.rank_three_two_nine_eq_all (K : Type u) [Field K] : tensorRank K 3 2 9 = 45` hat keine Körperbedingung. Innen wird nach `(2 : K) = 0` unterschieden. Bei 2 ≠ 0 greift `rank_3_2_9` (Paket 7). Bei 2 = 0 greift `rank_3_2_9_of_noCaseA` (Paket 11) mit `noCaseA_charTwo (RatFunc K)`. Die Instanz `[CharP k 2]` steht nur als Variable in den Rigid-Dateien. Sie wird im Beweis aus `2 = 0` erzeugt (`CharTwo.of_one_ne_zero_of_two_eq_zero`) und an den Funktionenkörper weitergereicht. In der Aussage steht sie nicht. Die Probe über `ZMod 2`, `ZMod 3` und `ZMod 5` ist damit ein reines Einsetzen. (hergeleitet, aus `RankNineAllO.lean`)

### A.4 Was portiert und was neu geschrieben wird (Muster der Stufen 16 und 17)

**Zeichengleich nach `lean/YangBounds/`:** die 31 Dateien aus A.1, ohne Kürzung und ohne Umbenennung, mit SHA-256 im Start-Eintrag und einem Vergleichsschritt im Workflow. Die Dateiliste des Programms aus A.1 lässt sich wiederverwenden. (hergeleitet)

**Neu:**

1. `lean/MatMulRank/ChallengeRankNine.lean` (Name frei): der gemeinsame Definitionsblock zeichengleich und ein Satz `tensorRank K 3 2 9 = 45` für jeden Körper mit `sorry`. Etwa 60 bis 80 Zeilen. Der Rest der Datei ist der kopierte Block.
2. `lean/MatMulRank/SolutionRankNine.lean`: importiert `YangBounds.RankNineAllO` (und damit `MatMulRank.Solution` für die Brücke). Etwa 30 bis 60 Zeilen.
3. `lean/comparatorRankNine.json`: ein Satzname, die drei erlaubten Axiome, wie `comparatorPappus.json`.
4. `lean/palomarRankNine/formalization.yaml` und, falls wie in Stufe 17, `OVERVIEW.md`. Den Eintragstext gibt es noch nicht.

Dazu kommen der Eintrag in die Schleife von `comparator.yml`, der Dateivergleich, der Zweitlauf und die Probe, wie in Stufe 17. Ein neues Verfahren gibt es nicht. Die Obergrenze 45 kommt aus `Upper3x2x9` auf `main`. Ob für die Zerlegung hinter `Upper3x2x6` schon ein zweites Prüfprogramm nach 5.2 gelaufen ist, habe ich nicht nachgesehen. Das ist **offen**. Wenn nicht, kommt eine kleine Sitzung hinzu.

**Zwei Stolpersteine.** (hergeleitet)

- **Satzname.** `RankNineAllO.lean` deklariert selbst schon `MatMulRank.rank_three_two_nine_eq_all`. Nach dem Muster von Stufe 17 deklariert die Lösungsdatei die Namen der Aussagen-Datei neu. Benutzt die Aussagen-Datei denselben Namen, kann die Lösungsdatei `RankNineAllO` nicht importieren und den Satz zugleich neu deklarieren. Also bekommt der Satz in der Aussagen-Datei einen eigenen Namen, etwa `rank_three_two_nine_eq_45_all`, und die Lösung ist ein Einzeiler. Die Alternative wäre, die Lösung nur über den Import zu liefern. Das weicht vom Muster ab und müsste der Comparator erst zulassen. **offen**, wie der Comparator den zweiten Weg behandelt. Ich habe es nicht ausprobiert.
- **`#print axioms` am Dateiende.** `RankNineAllO.lean` und die Rigid-Dateien enden mit `#print axioms`-Zeilen. Das tun auch Dateien, die schon auf `main` liegen (zum Beispiel `Upper3x2x9.lean`). Es ist also kein neues Problem.

### A.5 Aufwand

**hergeleitet (Schätzung).** Stufe 17 hat bis zu B-044 4 von 12 Claude-Code-Sitzungen verbraucht (Portierung von 62 Dateien, zweites Prüfprogramm, Prüfer, Literaturwache). Danach kamen Schlusslauf, Red-Team und Nacharbeit. (übernommen, `STATUS.md` Zeile 9) Für A fällt das zweite Prüfprogramm wahrscheinlich weg (A.4), und es gibt nur eine Aussage. Daher:

| Schritt | Sitzungen |
|---|---|
| Portierung mit Dateiliste, Aussagen- und Lösungsdatei, Comparator-Konfiguration, Workflow | 1 |
| Aussagen-Abgleich durch einen Prüfer (dazu eine Sol-Anfrage) | 1 |
| Literaturwache mit Zusatzfrage (ist R(⟨3,2,9⟩) = 45 oder eine Schranke 45 ≤ R irgendwo bekannt?) | 1 |
| Schlusslauf, Abhängigkeitsliste, `formalization.yaml`, Übersicht | 1 |
| Nacharbeit nach dem Red-Team | 0 bis 1 |
| zweites Prüfprogramm für die 45er-Zerlegung, falls nicht schon geschehen | 0 bis 1 |

Zusammen **4 bis 6 Sitzungen**. Die Lean-Arbeit selbst ist klein. Der Aufwand steckt im Ablauf. Der lokale Bau dauert mit Cache unter zehn Minuten.

**Einordnung.** Ein einzelner exakter Wert ist ein kleiner Eintrag. `erkundung/stufe17-protokollentwurf.md` Zeile 148 sah A₉ als Baustein der ⟨3,2,m⟩-Familie vor (übernommen). Möglich ist also auch eine Bündelung mit einem späteren ⟨3,2,m⟩-Eintrag, etwa mit A₁₀/A₁₁, falls diese kommen. Die Portierung bliebe dieselbe.

---

## B. Stapleton + 2

Schreibweise wie in der Quelle: d = n − 1, a = p − 1, Länge r = (n+p)m + d, ρ = d + u, l = d + u + q, j = m + w, B_* = l − aw.

Der Prosaweg besteht aus drei Dateien: A = `erkundung/story/chatgpt-dg-aufrufe.md` (die Quelle im Auftrag), Q = `chatgpt-plus-zwei-quotient.md` §1 ((Q1)/(Q2)) und Dot = `chatgpt-block-ohne-kneser.md` ((BLOCK) ohne Kneser). Nach `opus-kneser-und-lean-schaetzung.md` §4 trägt A allein nicht. A setzt (BLOCK) voraus, und Dot liefert es. (übernommen) Die Gegenlesungen in PR 1572 (`opus-gegenlesung-plus-zwei-ohne-geometrie.md`) und PR 1573 (`antigravity-gegenlesung-plus-zwei-ohne-geometrie.md`) fanden keine Lücke, nur Reparaturen in der Darstellung. (übernommen, Kopftabellen gelesen)

Eine Lean-Schätzung für genau diesen Weg gibt es schon: `erkundung/story/opus-kneser-und-lean-schaetzung.md` Teil 2, Bausteine N0 bis N10, 4 000 bis 9 500 Zeilen. Ich übernehme ihre Gliederung. In zwei Punkten habe ich nachgesehen, was sie offenließ, und korrigiere sie (N0 und N1′).

### B.1 Welche Schritte sind in Lean abgedeckt, welche fehlen?

Lean-Bestand: `lean/YangBounds/PlusOne*` auf `stufe17`. Die Dateien sind zeichengleich mit `erkundung/format-npm/lean/paket-stapleton/` (übernommen, Stufe-17-Portierung). Gelesen habe ich die Dateiköpfe und die Satzköpfe.

| Schritt des Prosawegs | Lean (Datei, Satz) | Stand |
|---|---|---|
| Generischer Punkt, Normalform (SN1), (SN2), gewichtete Quadriken | `PlusOneGeneric` (`genAlg`, `genSN1`, `genSN2`, `quadPolar_genAlg`), `PlusOneNormal`, `PlusOneQuadric` (`quadric_injective`, S1 §5.1, jede Charakteristik) | vorhanden |
| S1 (1): ρ ≥ d; ρ ≤ l | `PlusOneFrame.lemma14`, `PlusOneExclusion.rkComb_le_rkL` | vorhanden |
| Stern (2) | `PlusOneExclusion.star_budget` (über `Lemma13Prime`) | vorhanden, unabhängig von e |
| (3), (4), (5), B_* ≥ 0, (6) | `PlusOneDual`: `mul_budget_num`, `dual_budget_num`, `dual_inclusion`, `dual_rest_nonneg`, `master_inequality` | vorhanden, **für jedes e** formuliert (`hr : r = (d+1+(a+1))·m + e`, keine Schranke an e) |
| (9) | `PlusOneQuadric.polar_return_gen`, `polar_zero_gen` | vorhanden |
| (10) und ihr Gleichheitsfall | `PlusOneBarrier.kernel_bound` (`s + 2d ≤ am + 1` bei s ≥ 2), `PlusOneSlice.kernel_equality`, `returns_span` | vorhanden, unabhängig von e |
| l ≤ m + e | nicht als eigener Satz, folgt aus `AJ_le_ker`, `finrank_ker_W` und `finrank_P` | wenige Zeilen |
| Ausschluss kürzerer Längen e ≤ d − 1 (B-044) | `PlusOneLast.gen_exclusion` | vorhanden |
| Abschluss: Nullprodukte entfernen, Auffüllen, Übergang zu `tensorRank` | `PlusOneEnd` (`pad`, `bound_algorithm`) | vorhanden für e ≤ d − 1, auf e ≤ d anzupassen, klein |
| (KZ) 1–5, (CH), (CH-w), (CH*), daraus (C) und Δ ≤ σ ≤ d − 1 | – | **fehlt** (N2) |
| Stab(G), Blockprojektoren, (SÄT), j_ν ≥ d_ν | Teile in `ThreeThreeLemmaA` (`ind_invariant`, `lemma_A_iSup`, `lemma_A_indep`) und `PlusOneDual` (`Dv`, `Gsp`, `Dv_le_Gsp`) | **teilweise** (N3) |
| lokales Wachstumslemma, (BLOCK), Präfixprüfung | Vorlagen: `ThreeThreeLemmaA` (`extend`, `finrank_extend`, `mem_of_sum_mem_extend`), extern `SubspaceProduct.lean` (DeepMind, Apache-2.0, Lizenzfrage nach 11.3) | **fehlt**, Vorlagen da (N4, N5) |
| (Q1), Hadamard-Schritt, (Q2), Kette σ ≥ d − l/a | – | **fehlt** (N6) |
| (RT) allgemein, (RI), aψ ≤ j, k_ν ≥ 1 | Brent-Gleichung im Rahmen, sonst nichts | **fehlt** (N7) |
| Profilarithmetik: (E), u = 0, Schluss l ≥ d + (a−1)j gegen j > q, A §4.1, A §4.2 mit u ≤ 2, Rand m = q = 4 | Vorbild `arith_general`, `arith_twelve` | **fehlt** (N8), Muster vorhanden |
| u = 3 bei d = 3, a = 2: Kanäle, §5.2 im Kanal, Einzelkanal bei m = 4 | `quadric_injective`, `kernel_bound` als Bausteine | **teilweise** (N9) |
| p > n: B-044 in der Orientierung (p, n, m) bzw. (m, n, p) | nur `tensorRank_transpose` (⟨n,p,m⟩ ↔ ⟨m,p,n⟩, `PlusOneConsequences`, Erkundung) und `tensorRank_swap_two` (nur p = 2) | **fehlt**: Vertauschung von äußerer und innerer Dimension |

Belegarten der Tabelle: Die Zeilen „vorhanden“ habe ich an Satzköpfen und Dateiköpfen nachgesehen, nicht an Beweisen (übernommen, Lean-Dateien). Die Zuordnung zu den Prosaschritten ist hergeleitet. „fehlt“ heißt: Eine Textsuche nach Kneser, (KZ), (CH), (BLOCK), (RT), (RI), Stabilisator sowie nach `cyclic` und `perm` in den Satznamen fand in `lean/` auf `stufe17` und in den Lean-Dateien unter `erkundung/` nichts Passendes. (gerechnet)

**Zwei Korrekturen an der früheren Schätzung.** (hergeleitet)

1. **N1′ (Länge e = d) ist kleiner als geschätzt.** Die frühere Schätzung ließ offen, ob die S1-Sätze auf e = d − 1 festgelegt sind. Das sind sie nicht. Eine Schranke `e + 1 ≤ d` tragen nur `e_eq_rho_eq`, `general_exclusion`, `gen_general_exclusion` und `gen_exclusion`, also gerade die Teile, die der neue Weg nicht braucht. Bleiben: l ≤ m + e als Satz, das Auffüllen auf e ≤ d und die Anbindung an `genAlg`. Statt 300–800 eher **100–300 Zeilen**.
2. **N0 (Umorientierung p > n) ist größer als geschätzt.** Für p > n braucht der Weg R(⟨n,p,m⟩) = R(⟨p,n,m⟩) bzw. = R(⟨m,n,p⟩). Mit Transposition allein kommt man nicht dahin. Man braucht die zyklische Symmetrie (Brent-Gleichungen über die Spurform). In Lean gibt es sie weder auf `main` noch auf `stufe17` noch unter `erkundung/`. `stapleton_plus_one_symmetric` vertauscht nur n und m. Statt 50–150 eher **350–850 Zeilen**: 300–700 für die Symmetrie, der Rest wie bisher. Es geht auch ohne: Man beschränkt den Lean-Satz zunächst auf 3 ≤ p ≤ n ≤ m. Das spart den Baustein, deckt aber den Bereich des Auftrags nicht ganz.

**Neue Summe.** Die Tabellenzeilen der früheren Schätzung ergeben 3 950–8 700 Zeilen, mit Verbindungsarbeit 4 250–9 500 (dort auf 4 000–9 500 gerundet). N1′ wird um 200–500 kleiner, N0 um 300–700 größer. Das gibt etwa **4 350 bis 9 700 Zeilen**. (gerechnet aus den Tabellenzeilen)

### B.2 Wo liegt der größte Formalisierungsaufwand?

**hergeleitet.** Ich folge hier der früheren Schätzung (übernommen, `opus-kneser-und-lean-schaetzung.md` §5) und ergänze zwei Gründe.

1. **N6, die lineare Rangschicht (700–1 400 Zeilen).** Sie braucht die Objekte N_ν = ker(x ↦ q_x|_{I_ν}), Y_x, die Einschränkung von M auf x ⊗ Y_x^a und auf N ⊗ U und das Verschwinden von R^{⊕a} dort. Dazu kommt Neons Kette in anderer Schreibweise. Keines dieser Objekte gibt es im Rahmen. `dual_inclusion` (S1 (5)) ist der nächste Anknüpfungspunkt. Ergänzung: Die Kette σ ≥ d − l/a läuft über eine Fallunterscheidung zwischen (Q1) und (Q2) mit einer Auswahl von Blöcken (Präfix). Dafür braucht man die Blöcke aus N3 bis N5 als `Finset`-Objekte mit Summenbilanzen. N6 kann also erst nach N3 bis N5 abgeschlossen werden.
2. **N2, die Kanalzerlegung (KZ)/(CH) (700–1 400 Zeilen).** Viele Objekte (B^i, P^i, D^i, F^i_x) und ein x mit maximalem Rang in allen Kanälen zugleich. Das ist ein eigener Polynomschluss am generischen Punkt, wie `genSN1`. Ohne (C) schließt kein Fall. Ergänzung: Die Rundung H(q) = ⌈q/2⌉ bei d = 3 und die rationalen Koeffizienten in (C) und (E) zwingen in Lean zu einer doppelten Fassung über ℕ, wie bei `twelve` („in doubled form“). Das ist Fleißarbeit, aber fehleranfällig in den Grenzfällen.

An dritter Stelle stehen N7 (Trägerschicht (RT)/(RI), 500–1 000 Zeilen) und N4 (Wachstumslemma). Für N4 gibt es Vorlagen. Bei einer Übernahme aus `SubspaceProduct.lean` entscheidet die Lizenzregel 11.3. Das entscheide ich nicht.

**offen.** Wie lang N6 und N2 wirklich werden, entscheidet sich erst beim Schreiben der ersten Objekte. Die Spanne ist hier breit, weil die Prosa knapp ist (Q §1 auf einer Seite).

### B.3 Eigene Einreichung oder Ergänzung zu B-044?

**hergeleitet (Empfehlung).**

- **Inhaltlich ist es eine Fortsetzung von B-044.** Der neue Satz ersetzt Satz 2 von B-044 für p ≥ 3 vollständig, (n+p)m + n statt (n+p)m + n − 1. Er nutzt denselben Rahmen, denselben generischen Punkt und B-044 selbst für die kürzeren Längen. Er braucht B-044 als Lean-Abhängigkeit, nicht nur als Vorbild.
- **Als Palomar-Eintrag ist er ein eigener Eintrag.** Die neue Aussage ist stärker als die registrierte oder zu registrierende. Sie kann einen Eintrag nicht nachträglich erweitern, ohne dessen Aussagen-Datei zu ändern. Der saubere Weg ist eine neue Aussagen-Datei mit dem Plus-zwei-Satz und einem Verweis auf den Plus-eins-Eintrag. Lag B-044 bei Beginn der Arbeit noch nicht bei Palomar, könnte man auch den Plus-eins-Eintrag vor der Einreichung umbauen. Laut `STATUS.md` (17.12.2026) war B-044 „nicht eingereicht“. Den heutigen Stand habe ich nicht nachgesehen (**offen**).
- **Lohnt es sich?** Die Schranke ist zwei über Stapletons Anspruch (n+p)m + n − 2 und eins über B-044. Die Literaturwache von Stufe 17 nennt Peng–Wu als stärker bei ⟨4,3,4⟩ und ⟨4,4,4⟩ (übernommen, `STATUS.md` Zeile 9). Neu wäre der Satz also nicht im ganzen Bereich. Der Aufwand liegt bei dem Ein- bis Zweifachen von B-044. Wenn sich der Prosaweg in N2 und N6 so durchziehen lässt, wie er geschrieben ist, lohnt sich das als zweite, größere Einreichung. Als Zwischenschritt mit wenig Risiko empfehle ich zuerst N2 allein: die Kanalzerlegung und (C) mit Δ ≤ σ ≤ d − 1 als Lean-Satz in der Erkundung. Das ist ein Viertel des Weges und zeigt, wie teuer die Objekte wirklich sind.

### B.4 Aufwand in Sitzungen

**hergeleitet (Schätzung).** Vergleichsgröße: Das Paket `paket-stapleton` (Stapleton + 1, rund 4 900 Zeilen) entstand in fünf Etappen E1/E2, E3, E4, E5, E6, je eine Sitzung (übernommen, Abschnittsköpfe in `paket-stapleton/bericht.md`). Das sind im Mittel etwa 1 000 Zeilen je Sitzung. Davon war aber ein großer Teil kopiert (E1/E2: rund 900 von 1 700 Zeilen; E3: rund 1 100 von 1 600; übernommen, ebenda). Für Plus zwei ist fast alles neu. Ich rechne mit 500 bis 900 neuen Zeilen je Sitzung.

| Teil | Zeilen | Sitzungen |
|---|---|---|
| N1′, N0 (mit Symmetrie), N10 | 650–1 650 | 1–3 |
| N2 (KZ)/(CH)/(C) | 700–1 400 | 1–3 |
| N3, N4, N5 Blöcke, Wachstumslemma, (BLOCK) | 900–2 050 | 1–4 |
| N6 (Q1)/(Q2), Kette | 700–1 400 | 1–3 |
| N7 (RT)/(RI) | 500–1 000 | 1–2 |
| N8, N9 Profile, Kanalfall | 600–1 400 | 1–3 |
| Verbindungsarbeit | 300–800 | 0–1 |
| **Formalisierung zusammen** | **4 350–9 700** | **6–19** |
| Stufenablauf wie in Stufe 17 (Portierung, Prüfer, Literaturwache, Schlusslauf, Nacharbeit) | – | 4–6 |
| **Gesamt** | | **10–25**, Mitte etwa 15 |

(gerechnet aus den Tabellenzeilen; die Tabellenzeilen selbst hergeleitet)

Ein Budget von 12 Sitzungen wie in Stufe 17 reicht damit nur am unteren Rand der Spanne. Realistisch ist eine Erkundungsphase in Etappen wie bei `paket-stapleton` mit einem Tor nach N2. Danach folgt eine Stufe für Portierung und Prüfung.

**Risiken.** (hergeleitet)

- Prosa: A, Q und Dot haben je ein oder zwei Leser. Dot hat einen Leser vom selben Modell wie den ersten Leser von A und Q. Die Formalisierung kann Lücken in der Prosa aufdecken. Das kostet Sitzungen, die in der Spanne nicht stehen.
- N2 und N6 enthalten Schritte vom Typ „ein x, das endlich viele offene Bedingungen zugleich erfüllt“. In der Prosa ist das je eine Zeile, in Lean je ein eigener Polynomschluss am generischen Punkt.
- Die Symmetrie für p > n ist mathematisch Standard. In der Form `BilinearAlgorithm` aus `Definitions.lean` muss sie aber erst gebaut werden.

---

## Gelesen, Offenlegung, Verbrauch

**Gelesen.** `CLAUDE.md` (eingeblendet), der Auftrag. Aus `PROTOKOLL.md` die Abschnitte zu den Stufen 16 und 17, aus `STATUS.md` die Kopfzeilen und die Zeilen zu Stufe 17, B-044 und ⟨3,2,9⟩ (per Textsuche). `LOG.md`, `pruefvermerke/` und `archiv/` habe ich nicht gelesen. Für A: `RankNineAllO.lean` ganz, `bericht-a9-o.md` ganz, `paket-a9-module.txt` (Kopf), `.github/scripts/erkundung_pakete.py` (Kopf), die Importzeilen aller 129 Module (durch das Skript), `lean/YangBounds/Upper3x2x9.lean` (Kopf), `lean/prosa/s16_abhaengigkeiten.md` (Textsuche), `comparatorPappus.json`, auf `stufe17` `SolutionPlusOne.lean` (Kopf), `comparatorPlusOne.json`, `palomarPlusOne/formalization.yaml` (Kopf) und `OVERVIEW.md`. Für B: `chatgpt-dg-aufrufe.md` ganz, `opus-kneser-und-lean-schaetzung.md` Teile 1 und 2 ganz, die Kopftabellen der beiden Gegenlesungen aus PR 1572 und 1573, `opus-gesamtdarstellung-plus-zwei.md` (Textsuche zur Umorientierung), die Dateiköpfe aller `PlusOne*.lean` in `paket-stapleton` und deren Satzköpfe (`grep`), `PlusOneConsequences.lean` und `BundleSymmetric.lean` (Kopf), die Abschnittsköpfe von `paket-stapleton/bericht.md`. Q und Dot habe ich nicht selbst gelesen. Ihren Inhalt kenne ich aus A und aus der früheren Schätzung. `versuche/` habe ich nach A₉ und Plus zwei durchsucht. Zwei Einträge betreffen den Inhalt: `V-C4-a9-koeffizientenspann.md` (ein Prosa-Teilweg bei A₉) und `V-NPM-kneser-rest-gross-j.md` (ein älterer Prosaweg zu Plus zwei über Kneser und Segre). Keiner betrifft Lean.

**Offenlegung.** Die frühere Lean-Schätzung und eine der beiden Gegenlesungen stammen vom selben Modell wie ich. Ihre Zeilenspannen habe ich übernommen und als übernommen gekennzeichnet. Ihre Urteile habe ich nicht als Beleg verwendet. Aus dem Projektgedächtnis war nichts eingeblendet.

**Verbrauch.** Eine Claude-Code-Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Ein lokaler Bau (7 min 30 s) in einem Wegwerfordner im Scratchpad. Im Repo liegt davon nichts.
