# S10-03: Prüfbericht zur Niederschrift über das Lemma zu V_0 und die Ungleichung für e

- Auftrag: S10-03, Stufe 10, Rolle Prüfer. Dieser Bericht setzt keinen Status.
- Gegenstand: `erkundung/s10-01-lemma-ungleichung.md` auf `main` am Commit `7f203ba` (im Folgenden „die Niederschrift“).
- Gelesen am Commit `7f203ba`: `CLAUDE.md`, `PROTOKOLL.md` nur Abschnitt 5, die Niederschrift und die dreizehn Lean-Dateien der Positivliste (`lean/YangBounds/Basic.lean`, `S4BedingterAusschluss.lean`, `YangN3Teil3.lean`, `K327Defs.lean`, `K327Decomp.lean`, `K327Fibers.lean`, `S8KppAnwendung.lean`, `FamDefs.lean`, `FamBasics.lean`, `FamBrent.lean`, `FamV0.lean`, `FamSatzG.lean`, `YangN4Haupt.lean`). Die Niederschrift nennt als ihre Grundlage `main` bei `feca2b7`; `git diff feca2b7 7f203ba -- lean/` ist leer, die Lean-Dateien sind an beiden Commits gleich.
- Kein Lean-Bau, keine Subagenten, kein Fremdmodell, kein Abruf aus dem Netz. Zwei eigene kleine Python-Programme (Anhang B), zusammen unter einer Minute Rechenzeit.

## 1. Eingeblendete Einträge aus dem Projektgedächtnis (CLAUDE.md Regel 12)

Eingeblendet waren der Index des Projektgedächtnisses und ein Einzeleintrag. Wörtlich:

**Index (`team/silo/MEMORY.md`):**

> # Projekt: Matrizen-Multiplikation
> - Repo: https://github.com/Justus42/matmul-rank-n2m (öffentlich, PROTOKOLL.md per raw.githubusercontent.com lesbar)
> - Ziel: exakter Tensorrang von &lt;n,2,m>. Regeln: PROTOKOLL.md und CLAUDE.md auf main, seit 30.11.2026 Version 0.12 (von Justus im Projektchat genannt).
> - Person schreibt Deutsch.
> - Dieses Gedächtnis wird jedem Thread automatisch eingeblendet. Deshalb steht hier bewusst nichts über Behauptungen, Beweise, Ansätze, Status, Zähler oder Rundenverlauf. Niemand schreibt so etwas hierher oder in Einzeleinträge, auch nicht kurz. Alles steht im Repo.
> - Nur für den Orchestrator (Koordinator): Den Stand, die laufende Arbeitsrichtung und alle Entscheidungen von Justus im Wortlaut liest du aus LOG.md und STATUS.md auf main (raw.githubusercontent.com) und aus dem Projektchat, nicht aus diesem Gedächtnis. Lies beides, bevor du etwas vergibst. Die Fassungen bis Stufe 6 liegen unter archiv/ (nur bei Bedarf lesen, nie ändern).
> - Justus am 25.11.2026: Koordinator ist der Orchestrator mit den Rechten aus Protokoll Abschnitt 11. Führt ohne Rückfragen an Justus. Grenzen 11.4 (Fassung 0.12): kein Budget verlängern, keine Abbruchregel aussetzen, PROTOKOLL.md/CLAUDE.md nicht ändern, nicht selbst beweisen/prüfen, nichts veröffentlichen, nicht über Stufe 10 hinaus weiterarbeiten, in Stufe 10 keine anderen Fragen als die dort genannten, bei keinem Register etwas einreichen. Anhalten und berichten (in fünf Sätzen), wenn eine Abbruchregel greift, das Fertig-Kriterium einer Stufe erfüllt oder das Budget erschöpft ist oder eine Regel geändert werden müsste.
> - Protokoll 0.12, Stufe 10 (von Justus am 30.11.2026 um 00:34 UTC gestartet), Regeln in Abschnitt 3 und 6: Erkundung, drei Runden, je bis zu 4 Subagenten, kein Fremdmodell, kein unabhängiger Sucher. Pull Requests gehen an `main`. Nichts unter `lean/` und kein Workflow ändert sich, README und `ergebnisse/` bleiben unverändert, Lean-Versuche liegen unter `erkundung/`. Vorgaben von Justus zur Stufe (Wortlaut im Projektchat und im Logbuch): Frage 1 samt Prüfer gehört in Runde 1; bei Frage 3 sieht keiner der zwei Subagenten den Bericht des anderen; aus `erkundung/astra-erweiterung/` und `erkundung/gemini-frage/` bekommen Prüfer nur, was ihr Auftrag nennt, ohne Urteile anderer Modelle; am dritten Eintrag bei Palomar ändert der Orchestrator nichts. Danach anhalten und berichten.
> - Auslegungsfragen: strengere Lesart nehmen, im Logbuch vermerken, weiterarbeiten; nur anhalten und fragen, wenn die strengere Lesart eine Spur oder die Stufe beenden würde. Justus ist nicht ständig erreichbar. Threads vergeben keine eigenen Subagenten (CLAUDE.md Regel 14), das in jeden Auftrag schreiben. Pull Requests von Justus zu Einträgen bei Registern ändert und mergt der Orchestrator nicht.
> - Justus am 29.11.2026: Ist eine Domain gesperrt, steht das im Bericht, keine Umwege. Verweigert das Berechtigungssystem einer Umgebung eine Aktion (etwa einen Merge), nicht über einen anderen Thread umgehen, sondern Justus einmal pro Runde bitten (Protokoll 11.2).
> - Justus am 29.11.2026: Künftig kein Abruf mit geänderter Kennung (Browser-Kennung, User-Agent) ohne seine Freigabe. Das gilt auch für ECCC. In jeden Auftrag an Literaturwachen schreiben.
> - Justus am 26.11.2026: Kann ein Thread Lean, den Mathlib-Cache oder ein anderes Werkzeug nicht laden, die gesperrten Domains nennen, statt über Actions zu bauen. Die Freigabeliste ändert nur Justus selbst, neue Freigaben greifen erst in neu gestarteten Threads. Statt des Tags `lean-4.19` gilt der Zweig `lean-4.19`, er wird nie verändert.
> - Justus am 25.11.2026: kein Zenodo-Release, kein arXiv, kein Kontakt nach außen, das entscheidet er getrennt. Im Repo heißt er „the repository owner“.
> - Fremdmodell: GPT 6.2 Sol (openai/gpt-6.2-sol über OpenRouter in der Gemini-Bridge, high, batch). Die Bridge liest das Repo inzwischen selbst (`repo`, `files`, `prompt_file`, Antwort mit `save_to` auf einen Arbeitszweig in einen Ordner `openrouter`). Der Orchestrator stellt die Anfrage selbst und holt sie mit batch_job ab. Einsatz nur nach Protokoll 5.5 und nur, wenn die laufende Stufe es erlaubt. GPT 6.2 Astra ist laut Justus (29.11.2026) das stärkere Modell für Mathematik, Sol das günstigere.
> - Vor jeder Vergabe an Prüfer oder unabhängige Sucher (Anweisung von Justus, 25.11.2026): Thread „Logbuch und Status nachführen“ den Index und alle Einzeleinträge des Gedächtnisses durchsehen lassen, ob dort etwas steht, das nicht hierher gehört, und auf seine Bestätigung warten.
> - Aufträge an Prüfer (Anweisung von Justus, 25.11.2026): genaue Dateipfade und die Job-Nummer des Actions-Laufs statt Verzeichnis- und Lauflisten, vom Protokoll nur Abschnitt 5, kein Gedächtniseintrag, als Erstes die eingeblendeten Einträge melden, Status setzt nur der Orchestrator über das Logbuch. Unabhängige Sucher lesen nur CLAUDE.md und die Problemstellung. Dauern werden aus den Git-Zeitstempeln gemessen, nicht aus Angaben der Threads.
> - Justus am 26.11.2026: Ein Sucher heißt in STATUS, LOG und Berichten nur „blind“, wenn ihm nichts aus dem Projektgedächtnis eingeblendet war. Sonst heißt er „unabhängiger Sucher (nicht blind)“.
> - Koordinator kann nicht selbst mergen oder schreiben (kein GitHub-Zugriff, auch keine GitHub-API). Threads mergen eigene PRs in seinem Auftrag. GitHub lehnt Merges manchmal minutenlang mit Fehler 500 ab, Wiederholen mit Abstand hilft. Thread „Logbuch und Status nachführen“ schreibt LOG.md, STATUS.md und pruefvermerke/ auf main, nach jeder Runde dorthin melden, mit Zahl der Subagenten, Dauer und Zahl der Fremdmodell-Anfragen.
> - Protokoll Abschnitt 6: Aufträge einer Runde hängen nie voneinander ab, Rechenblöcke höchstens 30 Minuten auf 4 Kernen.
> - Literaturwache (Abschnitt 7, auch openai/math und Register Palomar) zu Beginn jeder Sitzung. Wachen mit wörtlichem Suchprotokoll und Zwischen-Commits, damit die Zeiten aus Git ablesbar sind (Wunsch von Justus, 25.11.2026).
> - Justus am 26.11.2026: Die Umgebung lässt jetzt arxiv.org samt Unterdomains, fmm.univ-lille.fr, eccc.weizmann.ac.il, zenodo.org, mathoverflow.net und api.semanticscholar.org durch. Literaturwachen lesen die Versionslisten von 2609.14393 und 2609.22054, die neuen Einträge in cs.CC und die FMM-Lille-Seite zu 2x3x7 direkt und halten fest, was erreichbar war. ECCC und www.mathnet.ru antworten ohne Browser-Kennung mit 403 (dann steht das im Bericht, siehe Regel zur Kennung), Semantic Scholar ist ohne Schlüssel gedrosselt. Am 29.11.2026 hat Justus auch die beiden Palomar-Domains, mathnet.ru und www.mathnet.ru freigegeben.
> - Öffentlich als Ergebnis bezeichnen nur nach Freigabe durch Justus.
> - Threads können stundenlang still stehen, ohne sich zu melden. Bei einem laufenden Thread ohne Meldung nachfragen.
> - [[verfahren-datenformat]]: Datenformat der Verfahren
> - [[lean-project-ci]]: Actions-Workflow für lean/ mit sorry- und Axiom-Bericht

**Einzeleintrag (`yang-n3-prosa`), eingeblendet während der Arbeit:**

> name: yang-n3-prosa
> description: S1-02 Prosa zu Yang v3 Satz 1 (n=3) liegt in lean/prosa/yang_n3.md, PR #13
> type: project
>
> Auftrag S1-02 (Stufe 1, Runde 1): `lean/prosa/yang_n3.md` (PR #13, Merge d003ed0).
>
> **How to apply:** Für Formalisierer diese Datei als Vorlage nennen.

Keiner der Einträge enthält ein Urteil über die Niederschrift. Benutzt habe ich aus ihnen nichts für die Prüfung. Ich habe nichts ins Projektgedächtnis geschrieben.

## 2. Offenlegung von Spuren und Verweisen

- **Selbsteinschätzung der Niederschrift.** Die Niederschrift selbst enthält in Abschnitt 0 und 6.1 die Einschätzung ihres Verfassers („Jeder Schritt … folgt“, „kein Gegenbeispiel“) und in 6.2 eine Gegenprobe. Das habe ich gelesen, bevor ich geurteilt habe, weil es im Gegenstand steht. Es ist die Einschätzung des Verfassers, kein Prüfurteil eines anderen.
- **Commit-Betreff.** Der Betreff von `7f203ba` lautet „Merge pull request #269: S10-01 Niederschrift Lemma über V_0 und Ungleichung“. Den Pull Request selbst habe ich nicht geöffnet.
- **Dateinamen.** Beim Anlegen des Zweigs habe ich die Namensliste von `erkundung/` gesehen (unter anderem `s10-01/`, `s10-02-literatur.md`, `astra-erweiterung/`, `gemini-frage/`). Geöffnet habe ich keine dieser Dateien.
- **Verweise der Niederschrift auf gesperrte Dateien, nicht geöffnet:** `STATUS.md`, `LOG.md`, `versuche/README.md`, `lean/prosa/s8_familie_bauplan.md`, `lean/prosa/s5_327_kette.md` (K-23 zur „anderen“ Zahl e), `erkundung/astra-erweiterung/lemma-zur-pruefung.md`, `erkundung/astra-erweiterung/openrouter/antwort.md`, `antwort-2.md`, `erkundung/astra-erweiterung/auftrag-2.md`, `erkundung/gemini-frage/`, `archiv/`, `pruefvermerke/`, `erkundung/s10-01/gegenprobe.py` und `gegenprobe-ausgabe.txt`, `verfahren/*.json`, `lean/YangBounds/S8KppDimBound.lean`, `lean/YangBounds/K327CaseE2*.lean`, `K327CaseE3*.lean`.
- **Verweise in Lean-Kommentaren, nicht geöffnet:** `behauptungen/B-021.md`, `lean/prosa/s4_327_spurA_r2_bau.md`, `lean/prosa/s6_327_bauplan.md`, `lean/prosa/yang_n3.md`, `lean/prosa/yang_n4.md`, `lean/prosa/s8_familie_bauplan.md`.
- **Importe außerhalb der Liste**, nicht geöffnet: `YangN3Teil1`, `YangN3Teil2`, `K327Basics`, `K327Spaces`, `K327Brent`, `S8KppDimBound`, `FamDelta`, `FamRestfall`, `K327VectorW`, `FamGM`, `K327SatzG`, `YangN4Lemma13` (nur als Kommentar). Für einen Wortlaut gebraucht hätte ich nur `lean/YangBounds/S8KppDimBound.lean` (siehe Befund 9).

## 3. Ergebnis in Kürze

- **Mathematik, n = 3.** Jeder Schritt G1 bis G7, A1 bis A9, A-Z1, A-Z2 und B1 bis B8 folgt aus dem, was davor steht und was er nennt. Ich habe alle Rechnungen von Hand nachgerechnet. Eine Stelle ist ungenau begründet, aber richtig: G3 (i) folgt aus dem Beweis von G3 (v), nicht aus seinem Wortlaut (Befund 1).
- **Mathematik, allgemeines n.** Für jeden Schritt ist gesagt, was sich ändert. Mit diesen Änderungen folgt jeder Schritt. Die Aussagen (A_n) und (B_n) in 5.2 sind genau die, die die Schritte tragen.
- **Aussagen am Ende.** Voraussetzungen, Format und Zahlen von Lemma (A), Ungleichung (B), (A_n) und (B_n) passen zu den Schritten. (A) braucht nur (SC), (B) braucht (SC) und (FE), (SN2) kommt nicht vor.
- **Lean, n = 3.** Alle genannten Deklarationen gibt es in der genannten Datei. Ihr Wortlaut sagt das Zugeschriebene, mit kleinen Ungenauigkeiten bei G2, G5, `cVec` und den Voraussetzungen von `Fam.satzG_G0_G3_fam` (Befunde 2 bis 5). Wo „fehlt“ steht, fehlt es in den Dateien der Positivliste.
- **Lean, allgemeines n (Abschnitt 5.4): stimmt nicht.** `YangN4Haupt.lean` enthält für `BilinearAlgorithm K (d + 1) 2 m r` die Sätze `YangN4Haupt.G2` (W surjektiv), `YangN4Haupt.G3` (`finrank K (LinearMap.ker (W alg)) + (d + 1) * m = r`), `YangN4Haupt.φ_mem_ker`, `YangN4Haupt.J_le_ker`, `YangN4Haupt.finrank_J` und `YangN4Haupt.φ0_injective`. Das sind Gegenstücke zu G3 (ii) und Teilen von G3 (i), G3 (iii) und G5 für allgemeines n. K′ liegt dort als `LinearMap.ker (W alg)` vor. Die Sätze „fehlt jedes Gegenstück der Schritte G1 bis G7“ und „Ein Gegenstück zu … K′ … fehlt dort“ treffen also nicht zu (Befund 6).
- **Eigene Gegenrechnung.** Über GF(2), GF(3), GF(5), GF(7) habe ich etwa 17 000 Verfahren für ⟨n,2,m⟩ mit n = 2, 3, 4 und m = 1, 2, 3 gerechnet, darunter mehr als 11 000 mit dim V_0 > 0. Ich habe keinen Verstoß gegen dim V_0 ≤ 2e, dim V_1 ≤ 2e oder dim D = e gefunden, und keinen gegen e ≤ 2δ + 2η in den etwa 1 700 Fällen mit (FE). Gleichheit dim V_0 = 2e kam nicht vor (Anhang B).

## 4. Tabelle Schritt für Schritt

„Folgt“: ob der Schritt aus dem folgt, was davor steht und was er nennt. „Lean“: ob das genannte Gegenstück in der Datei steht und das Zugeschriebene sagt; „fehlt“ heißt, dass die Niederschrift „fehlt“ angibt und ich das in den Dateien der Positivliste so vorgefunden habe.

### 4.1 Grundtatsachen (n = 3)

| Schritt | Folgt | Lean | Bemerkung |
|---|---|---|---|
| G1 | folgt | stimmt | `Fam.scaled_basics_gen` Teile 4, 5 und `Fam.basics_aVec_zero` wörtlich wie angegeben, mit Voraussetzung `Scaled alg` |
| G2 | folgt | stimmt teilweise | `W_bq` stimmt. `Fam.brent_groups_gen` Teil 3 sagt nur `a_i·p_k − b_i·q_k ∈ K′`, nicht W(a_i·p_k) = e_{ik}. Die Gleichung selbst ist `S4BedingterAusschluss.W_ap`, das die Niederschrift nicht nennt (Befund 2) |
| G3 (i) | folgt, Begründung ungenau | stimmt | Befund 1. `S8.qVec_linearIndependent` (ohne (SC)) und `S8.finrank_Jspace` wörtlich |
| G3 (ii) | folgt | stimmt | `K327.decomp_W_surjective`, `K327.decomp_finrank_Kprime` für allgemeine m, r, ohne (SC) |
| G3 (iii) | folgt | stimmt | `Fam.brent_groups_gen` Teil 6; `aVec_mul_mem_Kprime` (ohne (SC)) |
| G3 (iv) | folgt | stimmt | `Fam.brent_groups_gen` Teil 5 und `K327.decomp_Kprime_sup_span` wörtlich |
| G3 (v) | folgt | stimmt | `K327.decomp_W_Theta_eq_zero` wörtlich; Teil 4 von `Fam.brent_groups_gen` ist die gleichwertige Unabhängigkeit modulo K′ |
| G4 | folgt | stimmt | `Fam.brent_groups_gen` Teile 7 bis 10 wörtlich, in Koordinaten y (die Niederschrift sagt das in Abweichung 4) |
| G5 | folgt | stimmt, Injektivität nur mittelbar | `Fam.spaces_gen` Teile 4, 5, 6 und `Fam.basics_phi_eq'` wörtlich. Teil 6 sagt Dimensionstreue, nicht Injektivität (Befund 3) |
| G6 | folgt | fehlt | keine Aussage über Σ_t rk α_t in den Dateien |
| G7 | folgt | keine Zeile | Die Tabelle 2.4 hat keine Zeile für G7; Gegenstück steht nur bei B3 (`K327.fiber_decomposition`, `K327.interpolation`). Beide gibt es, sie decken G7 für n = 3 ab (Befund 7) |

### 4.2 Lemma (A), n = 3

| Schritt | Folgt | Lean | Bemerkung |
|---|---|---|---|
| A1 | folgt | fehlt | Bild enthält K′\|_Y und (b_0·a_i·j)\|_Y = (b_i·j)\|_Y; mit (D) ganz K^Y |
| A2 | folgt | fehlt | dim D = 2p − \|Y\| = e nach Rangsatz und G6; daraus auch e ≥ 0 |
| A3 | folgt | fehlt | Definition; π auf h und a·h anwendbar, weil h ∈ D_1 |
| A4 | folgt | fehlt (Zutaten stimmen) | u(h) = κ(a·h) + (c·h − a·κ(h)) nachgerechnet; Teile 7, 8, 10 von `Fam.brent_groups_gen` sind die Zutaten |
| A5 | folgt | fehlt | b·u − s = (b_1 − a·b)·π(h) + b·c·h = c·(π(h) + b·h) nachgerechnet |
| A6 | folgt | fehlt (Zutaten stimmen) | Summe nachgerechnet: c²·v. `Fam.famV0_V0_le_f0N` und `Fam.famV0_subP1_le` stehen in `FamV0.lean` wörtlich |
| A7 | folgt | fehlt | dim(Λ(D) + G(D)) ≤ 2·dim D |
| A8 | folgt | fehlt (Zutaten stimmen) | G3 (v) mit (a·h, −h, 0); `Fam.decomp_gen` Teile 3, 4 wörtlich |
| A9 | folgt | fehlt | im Körper folgt aus c(t)²v(t) = 0 schon c(t)v(t) = 0 |
| A-Z1 | folgt | fehlt | A6 und A9 brauchen nur v, a·v ∈ D_1; V_0 ⊆ V_1 |
| A-Z2 | folgt | fehlt | b_ℓ = ℓ·b_0 + c_ℓ; A8 mit (ℓ·h, −λ_1·h, −λ_2·h) und G3 (v) |
| Lemma (A) | folgt aus A1 bis A9 | fehlt | Voraussetzung nur (SC); 2e ≤ 3e, weil e ≥ 0 nach A2 |

### 4.3 Ungleichung (B), n = 3

| Schritt | Folgt | Lean | Bemerkung |
|---|---|---|---|
| B1 | folgt | stimmt | `Fam.decomp_gen` Teil 1 wörtlich |
| B2 | folgt | fehlt (Begriff stimmt) | `K327.IsAModule` wörtlich wie angegeben; M nicht definiert |
| B3 | folgt | stimmt | `K327.fiber_decomposition` Teile 3 bis 6 wörtlich, für jeden Unterraum mit `hM` |
| B4 | folgt | fehlt (Sonderfall stimmt, Voraussetzungen unvollständig genannt) | Befund 5 |
| B5 | folgt | fehlt (Sonderfall stimmt) | `Fam.satzG_G0_G3_fam` Teile 1, 2 wörtlich |
| B6 | folgt | fehlt | b_0·M_ξ = β·M_ξ ⊆ M_ξ, also K^{T_ξ} = M_ξ |
| B7 | folgt | fehlt | Fasern zerlegen {1, …, r}; Fasern in Ω tragen 0, Fasern in Y höchstens \|T_ξ\|/2 |
| B8 | folgt | fehlt | 2r − \|Y\| ≤ 2·dim M aus B7; e + 6m = 2r − \|Y\| nach G6, G3 (ii) |
| Ungleichung (B) | folgt aus B1 bis B8 | fehlt | Voraussetzungen (SC) und (FE); die Gleichwertigkeit mit 2r − \|Y\| ≤ 2·dim M braucht G6 und damit (SC), das ist vorausgesetzt |

### 4.4 Definitionen (Abschnitt 1.3 und 4)

| Begriff | Lean laut Niederschrift | Befund |
|---|---|---|
| Verfahren | `BilinearAlgorithm` (`Basic.lean`) | stimmt; Felder und `correct` wörtlich |
| rk α_t | `coeffMat` (`K327Defs.lean`) | stimmt; `coeffMat α = Matrix.of fun i j => α (unitMatrix i j)` |
| (SC) | `K327.Scaled` | stimmt, nur n = 3 |
| (FE) | `K327.FiberProp` | stimmt; Wortlaut gleich 1.2 |
| a_i, b_i, p_k, q_k, c_i | `aVec`, `bVec`, `pVec`, `qVec`, `cVec` | stimmt; „`cVec alg 0 = 0` ist mit erklärt“ gilt nur unter (SC) (Befund 4) |
| W, K′ | `Wmap`, `Kprime` | stimmt |
| J | `Jspace`; `YangN3Teil3.J`; `Fam.basics_J_eq` | stimmt; die Gleichheit braucht `Scaled alg` |
| U, f_i | `YangN3Teil3.f`, `emb`, `φ` | stimmt; `f alg i = prodMap alg (e32 i 0)`, also f_i(x)(t) = α_t(e_{i0})·β_t(x) |
| N, Ŝ | `YangN3Teil3.N` (= `ker H`), `YangN3Teil3.Ssub` | stimmt; Unterräume von `Fin m → K` |
| D_N | `S8.f0N` | stimmt wörtlich |
| V_0 | `Fam.V0` | stimmt wörtlich |
| D_1, V_1 | fehlt | fehlt |
| π, κ | `K327.piv`, `K327.kappa`, `K327.jv` | stimmt, in Koordinaten. Nicht erwähnt: `YangN3Teil3.π` ist eine andere Abbildung (die Quotientenabbildung nach K^r ⧸ J) (Befund 8) |
| Y, Ω | `K327.Yset`, `K327.Om` | stimmt |
| e | fehlt | fehlt in den Dateien der Liste; Abweichung 1 (anderes e in `K327CaseE2*`, `K327CaseE3*`, `s5_327_kette.md`) konnte ich nicht nachsehen (Befund 9) |
| K″ | `K327.Kpp` | stimmt wörtlich |
| δ (Zahl) | fehlt; `Fam.delta` ist eine lineare Abbildung | stimmt; Wortlaut von `Fam.delta` wie in Abweichung 2 |
| 𝒜, f·v | `S4BedingterAusschluss.ev` | stimmt |
| 𝒜-Modul | `K327.IsAModule` | stimmt |
| M, η | fehlt | fehlt |
| ξ(t), T_ξ, χ_ξ | `K327.aPoint`, `K327.fiber`, `K327.chi`, `pointOf`, `fiberSet`, `fiberInd` | stimmt; `chi` ist der Indikatorvektor |
| K^X | `K327.KOn` | stimmt |
| J³_0, Θ | `K327.J30`, `K327.Theta` | stimmt |
| D, F, G, Λ, u, s | fehlt | fehlt |

### 4.5 Allgemeines n (Abschnitt 5)

| Schritt | Änderung genannt | Folgt mit der Änderung | Lean (5.4) |
|---|---|---|---|
| G1 | ja | folgt (zwei Spalten, erste ≠ 0) | „fehlt“ trifft zu (`YangN4Haupt.G1` ist eine andere Aussage: ℬ injektiv) |
| G2 | ja | folgt | „fehlt“ trifft zu für die Vektorform; `YangN4Haupt.W_mul` ist die Matrixform |
| G3 | ja | folgt | **stimmt nicht**: (ii) ist `YangN4Haupt.G2`, `YangN4Haupt.G3`; (iii) in f-Form `YangN4Haupt.φ_mem_ker`, `J_le_ker`; (i) in φ-Form unter (SN1) `YangN4Haupt.finrank_J` (Befund 6) |
| G4 | ja | folgt | fehlt |
| G5 | ja | folgt | **stimmt nicht** für die Injektivität: `YangN4Haupt.G5`, `YangN4Haupt.φ0_injective` unter (SN1); D_N^{(n)}, V_0^{(n)} fehlen |
| G6 | ja | folgt | fehlt |
| G7 | ja | folgt (trennende Koordinate in K^{n−1}) | fehlt |
| A1, A2 | ja | folgt | fehlt |
| A3 bis A7 | ja („wörtlich“) | folgt; nur a_1, b_0, b_1, c_1 und G4 | fehlt |
| A8 | ja | folgt (G3 (v) mit n Summanden) | fehlt |
| A9 | ja | folgt; V_0^{(n)} ⊆ D_N^{(n)} ⊆ D_1 und a_1·V_0^{(n)} ⊆ D_1 | fehlt |
| A-Z1, A-Z2 | ja | folgt | fehlt |
| B1 | ja | folgt; (C′) für alle i ≥ 1 | fehlt |
| B2 bis B7 | ja | folgt | fehlt |
| B8 | ja | folgt | fehlt |
| (A_n), (B_n) | – | Wortlaut passt zu den Schritten | fehlt |

Die Bemerkung in 5.3, kein Schritt brauche n ≥ 3 und die Rechnungen gingen auch für n = 2, folgt ebenso; meine Gegenrechnung hat n = 2 mitgerechnet, ohne Verstoß.

## 5. Befunde im Einzelnen

**Befund 1 (G3 (i), Begründung).** Die Niederschrift schreibt „(i) folgt aus (v) mit j_1 = j_2 = 0“. Der Wortlaut von (v) schließt auf j_0 = j_1 = j_2 = 0 als Vektoren. Ist Σ_k y_k q_k = 0, dann ist j_0 schon der Nullvektor, und (v) sagt nichts über die y_k. Was gebraucht wird, steht im Beweis von (v): W(b_0·Σ_k y_k q_k) = Σ_k y_k e_{0k}, also y_k = 0. Der Beweis von (v) benutzt (i) nicht, es gibt also keinen Zirkel. Die Folgerung stimmt, nur ihre Begründung zitiert den Wortlaut statt des Arguments. Lean geht genau so vor (`S8.qVec_linearIndependent`).

**Befund 2 (G2, Lean).** Die Zeile G2 der Tabelle 2.4 ordnet „die übrigen drei Gleichungen“ den Teilen 1 bis 3 von `Fam.brent_groups_gen` zu. Teile 1 und 2 sagen W(a_i·q_k) = 0 und W(b_i·p_k) = 0 (als Zugehörigkeit zu K′). Teil 3 sagt nur `aVec alg i * pVec alg k - bVec alg i * qVec alg k ∈ Kprime alg`, also W(a_i·p_k) = W(b_i·q_k), nicht = e_{ik}. Zusammen mit `W_bq` folgt die Gleichung. Die Gleichung selbst steht als `S4BedingterAusschluss.W_ap` (`Wmap alg (aVec alg i * pVec alg k) = unitMatrix i k`), das die Niederschrift nicht nennt.

**Befund 3 (G5, Lean).** Für „f_0 ist auf U injektiv“ nennt die Niederschrift `Fam.spaces_gen` Teil 6, also `finrank K (p.map (YangN3Teil3.φ alg 0)) = finrank K p` für alle p. Das ist Dimensionstreue; die Injektivität folgt daraus mit p = K·y, steht dort aber nicht wörtlich. Wörtlich steht sie in `YangN3Teil3.φ0_injective (h1 : SN1 alg)` mit (SN1) aus `Fam.scaled_basics_gen` Teil 1.

**Befund 4 (`cVec alg 0`).** Abschnitt 4 sagt: „`cVec alg 0 = 0` ist mit erklärt“. Nach der Definition ist `cVec alg 0 = bVec alg 0 - aVec alg 0 * bVec alg 0`. Das ist 0 nur unter (SC). Für die Niederschrift folgenlos, weil sie überall (SC) voraussetzt.

**Befund 5 (B4, Voraussetzungen des Sonderfalls).** Für `Fam.satzG_G0_G3_fam` nennt die Niederschrift „nur m = 5k + 2, r = 24k + 10, mit (SN2)“. Der Satz verlangt außerdem `hk : 1 ≤ k`, `hs : Scaled alg` und `hf : FiberProp alg`. Die zitierten Teile stimmen wörtlich. Die Gleichung dort ist |T_ξ| = 2·dim(χ_ξ·K″) für Fasern in Y, also mit K″ statt M und mit Gleichheit; die Niederschrift sagt das („mit M = K″“).

**Befund 6 (Abschnitt 5.4, Lean für allgemeines n).** Die Niederschrift schreibt: „Für n ≥ 4 fehlt jedes Gegenstück der Schritte G1 bis G7“ und „Ein Gegenstück zu (SC), (FE), …, K′, K″, … fehlt dort“. In `YangN4Haupt.lean` (Namensraum `YangBounds.YangN4Haupt`, für `alg : BilinearAlgorithm K (d + 1) 2 m r` mit beliebigem d, m, r) stehen aber:
- `theorem G2 : Function.Surjective (W alg)` und `theorem G3 : finrank K (LinearMap.ker (W alg)) + (d + 1) * m = r`. Das ist G3 (ii) für n = d + 1, ohne (SC); K′ ist dort `LinearMap.ker (W alg)`.
- `theorem φ_mem_ker (i : Fin (d + 1)) (y : Fin m → K) : φ alg i y ∈ LinearMap.ker (W alg)` und `theorem J_le_ker : J alg ≤ LinearMap.ker (W alg)`. Das ist f_i(U) ⊆ K′, unter (SC) also J ⊆ K′ und a_i·J ⊆ K′, G3 (iii) in der f-Form.
- `theorem finrank_J (h1 : SN1 alg) : finrank K (J alg) = m`, `theorem G5 (h1 : SN1 alg) : Function.Injective (fv alg 0)` und `theorem φ0_injective (h1 : SN1 alg)`. Das sind G3 (i) und die Injektivität aus G5 in der φ-Form, unter (SN1) statt (SC).

Die Aufzählung der Grundbegriffe in 5.4 nennt `W` und `J`, aber nicht diese Sätze. Die Zuordnung „fehlt“ für G3 (ii) und für Teile von G3 (i), (iii) und G5 ist deshalb unzutreffend. Für G1, G2 (Vektorform), G4, G6, G7, alle A- und B-Schritte, (SC), (FE), c_i, K″, D_N^{(n)}, V_0^{(n)}, e_n, δ_n, η_n und M_n habe ich in `YangN4Haupt.lean` kein Gegenstück gefunden. Hinweis zur Verwechslung: `YangN4Haupt.G1` (ℬ injektiv) und `YangN4Haupt.G5` tragen dieselben Kürzel wie G1 und G5 der Niederschrift, sagen aber anderes.

**Befund 7 (G7 ohne eigene Zeile).** Tabelle 2.4 führt G1 bis G6, aber nicht G7. Das Gegenstück steht nur in Tabelle 3.3 bei B3 (`K327.fiber_decomposition`, `K327.interpolation`). Beide gibt es in `K327Fibers.lean`. Teil 1 von `fiber_decomposition` (`fiberInd a₁ a₂ ξ * v ∈ M`) und Teil 3 (`M.map (mulLeft (fiberInd …)) = M ⊓ KOn (fiberSet …)`) decken G7 ab, Teile 4 bis 6 die Zerlegung und die Dimensionssumme. Das ist eine Lücke der Tabelle, keine der Mathematik.

**Befund 8 (Namensgleichheit π).** `YangN3Teil3.π` ist die Quotientenabbildung `(Fin r → K) →ₗ[K] (Fin r → K) ⧸ J alg`, also nicht π aus 1.3. Die Niederschrift nennt die Namensgleichheit bei κ (`S8.kappa`), nicht bei π. Ebenso heißt `YangN4Haupt.π` die Quotientenabbildung.

**Befund 9 (nicht nachprüfbare Abweichungen).** Abweichung 1 („anderes e“ in `lean/prosa/s5_327_kette.md` K-23 und in `K327CaseE2*`, `K327CaseE3*`) und die Aussage, `S8.kappa` in `lean/YangBounds/S8KppDimBound.lean` sei eine andere Abbildung, konnte ich nicht nachsehen, weil die Dateien nicht auf der Positivliste stehen. Mittelbar bestätigt nur `FamDefs.lean`, Kopfkommentar: „`S8.kappa` would clash with `K327.kappa`“. Für den Wortlaut von `S8.kappa` bräuchte ich `lean/YangBounds/S8KppDimBound.lean`.

**Befund 10 (Kleinigkeit der Schreibweise).** In 1.3 laufen p_k, q_k über k = 1, …, m, die Zeilenindizes i über 0, 1, 2, und in G2 steht e_{0k}. Das ist eine gemischte Zählung, ohne Folgen; Abschnitt 4 sagt, dass Lean ab 0 zählt.

Weitere Fehler in den Schritten habe ich nicht gefunden.

## 6. Eigene Gegenrechnung

Zwei eigene Programme, Anhang B, Python 3, exakte Arithmetik in GF(p). Sie sind ohne Kenntnis des Programms `erkundung/s10-01/gegenprobe.py` geschrieben, das ich nicht geöffnet habe.

- `probe.py`: Schulverfahren für ⟨n,2,m⟩, dazu zufällige sich aufhebende Paare und Aufspaltungen, dann eine zufällige Umformung A ↦ SAT, B ↦ T⁻¹B, C ↦ S⁻¹C und Skalieren auf (SC). Fälle, in denen nach der Umformung ein α_t(e_00) = 0 ist, werden verworfen.
- `probe2.py`: dasselbe Schulverfahren, aber (SC) wird hergestellt, indem jedes α_t mit α_t(e_00) = 0 durch α_t + e_00* ersetzt und das Produkt (e_00*, β_t, −C_t) angehängt wird. Davor eine Umformung, die (SC) erhält (erste Spalte von S gleich e_0, T = [[1,0],[*,*]]). So entstehen viele Verfahren mit dim V_0 > 0.
- Nachgerechnet je Verfahren: die Brent-Gleichungen, dim J = m, dim K′ = r − nm, e, dim D (direkt als Kern von Ψ), dim D_N^{(n)}, dim V_0^{(n)}, dim V_1, δ, η, (FE).

| Lauf | Startwerte | Verfahren | davon mit (FE) | davon dim V_0 > 0 | Verstöße |
|---|---|---|---|---|---|
| `probe.py` | 1, 2, 21, 22 | 2 450 | 1 681 | 0 | 0 |
| `probe2.py` | 3, 11, 12, 13 | 15 000 | 3 | 11 773 | 0 |

„Verstoß“ heißt: dim V_0 > 2e, dim V_1 > 2e, dim D ≠ e, oder (FE) und e > 2δ + 2η. Der größte Quotient dim V_0 / (2e) war 1/8, etwa bei p = 3, n = 2, m = 1, r = 7, e = 4, dim V_0 = 1. Gleichheit in (A) ist nicht vorgekommen. Für (B) sind die Fälle mit (FE) fast nur solche mit V_0 = 0; das berührt (B) nicht, weil V_0 dort nicht vorkommt. Die Rechnung ist eine Probe an Beispielen, kein Beweis.

## 7. Was ich nicht nachsehen konnte

- Den Lean-Bau: nicht ausgeführt, nicht verlangt. Ob die genannten Deklarationen bauen, habe ich nicht nachgesehen; ich habe nur ihren Wortlaut gelesen. Eine Textsuche nach `sorry` in den dreizehn Dateien der Liste findet das Wort nur in Kommentaren (etwa „Both proofs are `sorry` in the skeleton“ in den Köpfen von `FamBrent.lean` und `FamBasics.lean`, die auf spätere Beweise verweisen), nicht im Code. Was die importierten Dateien außerhalb der Liste enthalten, habe ich nicht nachgesehen.
- Die Dateien und Verweise aus Abschnitt 2 (gesperrt oder nicht auf der Liste), insbesondere `lean/YangBounds/S8KppDimBound.lean` (Befund 9), `K327CaseE2*`, `K327CaseE3*`, `lean/prosa/s5_327_kette.md`.
- Ob die Gedankengänge mit den Quellen übereinstimmen, aus denen die Niederschrift sie nach eigener Angabe hat (`erkundung/astra-erweiterung/openrouter/antwort.md`, `antwort-2.md`): gesperrt.
- Die Gegenprobe der Niederschrift (Abschnitt 6.2) und ihre Zahlen: Programm und Ausgabe gesperrt, gespeicherte Verfahren unter `verfahren/` nicht auf der Liste.
- Ob D_N^{(n)} und V_0^{(n)} mit Objekten aus Yangs Beweis für n = 4 übereinstimmen: das untersucht auch die Niederschrift nicht.

## 8. Verbrauch

Ein Thread, keine Subagenten, kein Fremdmodell, kein Lean-Bau, kein Netzabruf. Rechenzeit der eigenen Programme zusammen unter einer Minute. Beginn und Ende stehen in den Git-Zeitstempeln des Zweigs `claude/project-thread-zy1ubq`.

## Anhang A: Nachgerechnete Umformungen (Auszug)

- A4: π(a·h) − a·π(h) + c·h = [κ(a·h) + b·a·h] − [a·κ(h) + a·b·h] + c·h = κ(a·h) + (c·h − a·κ(h)).
- A5: b·u − s = b·π(a·h) − a·b·π(h) + b·c·h − b·π(a·h) + b_1·π(h) = c·π(h) + b·c·h.
- A6: c·u(v) + a·G(F(v)) − G(F(a·v)) = [c·π(a·v) − a·c·π(v) + c²·v] + [a·c·π(v) + a·b·c·v] − [c·π(a·v) + b·c·a·v] = c²·v.
- A8: b_0·(a·h) + b_1·(−h) = (a·b_0 − b_1)·h = −c·h.
- B1: b_i·j = c_i·j + b_0·(a_i·j), c_i·j ∈ a_i·κ(j) + K′ ⊆ K″.
- B8: e = 2r − 6m − |Y| ≤ 2·dim M − 6m = 2(dim K″ − 3m) + 2(dim M − dim K″).

## Anhang B: Programme

`probe.py` (Startwert und Zahl der Versuche als Argumente):

```python
# Independent check of Lemma (A_n) and inequality (B_n) over GF(p), exact arithmetic.
import random, sys
def rref_basis(rows, p):
    M=[list(r) for r in rows]; piv=[]; out=[]
    for r in M:
        r=[x%p for x in r]
        for (c,b) in zip(piv,out):
            if r[c]:
                f=r[c]; r=[(x-f*y)%p for x,y in zip(r,b)]
        nz=[i for i,x in enumerate(r) if x]
        if nz:
            c=nz[0]; inv=pow(r[c],p-2,p); r=[x*inv%p for x in r]
            for i,b in enumerate(out):
                if b[c]:
                    f=b[c]; out[i]=[(x-f*y)%p for x,y in zip(b,r)]
            piv.append(c); out.append(r)
    return out
def rank(rows,p): return len(rref_basis(rows,p))
def nullspace(rows, ncols, p):
    B=rref_basis(rows,p); piv=[next(i for i,x in enumerate(b) if x) for b in B]
    free=[c for c in range(ncols) if c not in piv]; res=[]
    for f in free:
        x=[0]*ncols; x[f]=1
        for b,c in zip(B,piv): x[c]=(-b[f])%p
        res.append(x)
    return res
def mul(u,v,p): return [(a*b)%p for a,b in zip(u,v)]
def preimage_in_span(basis_param, maps, targets, r, p):
    # {g in span(basis_param) : maps[i]*g in span(targets[i]) for all i}
    cons=[]
    for a,T in zip(maps,targets):
        ann=nullspace(T, r, p) if T else [[1 if i==j else 0 for i in range(r)] for j in range(r)]
        for w in ann:
            cons.append([sum(w[t]*a[t]*P[t] for t in range(r))%p for P in basis_param])
    ys=nullspace(cons,len(basis_param),p) if cons else [[1 if i==j else 0 for i in range(len(basis_param))] for j in range(len(basis_param))]
    return rref_basis([[sum(y[j]*basis_param[j][t] for j in range(len(basis_param)))%p for t in range(r)] for y in ys],p)
def check(n,m,alg,p):
    r=len(alg)
    for i in range(n):
      for j in range(2):
        for k in range(2):
          for l in range(m):
            S=[[0]*m for _ in range(n)]
            for (A,B,C) in alg:
                c=A[i][j]*B[k][l]%p
                if c:
                    for x in range(n):
                        for y in range(m): S[x][y]=(S[x][y]+c*C[x][y])%p
            for x in range(n):
                for y in range(m):
                    if S[x][y]!=((1 if (j==k and x==i and y==l) else 0)): return None
    assert all(A[0][0]==1 for A,B,C in alg)
    a=[[A[i][0] for A,B,C in alg] for i in range(n)]
    b=[[A[i][1] for A,B,C in alg] for i in range(n)]
    q=[[B[1][k] for A,B,C in alg] for k in range(m)]
    Wrows=[[C[x][y] for A,B,C in alg] for x in range(n) for y in range(m)]
    Kp=nullspace(Wrows,r,p); dimK=len(Kp)
    rk=[rank([A[i] for i in range(n)] ,p) for A,B,C in alg]
    Y=[t for t in range(r) if rk[t]==1]
    e=sum(rk)-2*n*m
    J=rref_basis(q,p)
    assert len(J)==m and dimK==r-n*m
    DN=preimage_in_span(J,[a[i] for i in range(1,n)],[J]*(n-1),r,p)
    V0=preimage_in_span(DN,[a[i] for i in range(1,n)],[DN]*(n-1),r,p)
    D1=preimage_in_span(J,[a[1]],[J],r,p)
    V1=preimage_in_span(D1,[a[1]],[D1],r,p)
    cons=[[b[0][t]*u[t]%p for u in Kp]+[(-s[t])%p for s in Kp] for t in Y]
    dimD=2*dimK-rank(cons,p)
    Kpp=rref_basis(Kp+[mul(a[i],u,p) for i in range(1,n) for u in Kp],p)
    M=list(Kpp)
    while True:
        M2=rref_basis(M+[mul(a[i],u,p) for i in range(1,n) for u in M],p)
        if len(M2)==len(M): break
        M=M2
    delta=len(Kpp)-n*m; eta=len(M)-len(Kpp)
    xi=[tuple(a[i][t] for i in range(1,n)) for t in range(r)]
    FE=all(not(xi[t]==xi[s]) or alg[t][0]==alg[s][0] or (rk[t]==1 and rk[s]==1) for t in range(r) for s in range(r) if t!=s)
    return dict(r=r,e=e,dimD=dimD,DN=len(DN),V0=len(V0),V1=len(V1),delta=delta,eta=eta,FE=FE,Y=len(Y),M=len(M))
def randmat(a,b,p): return [[random.randrange(p) for _ in range(b)] for _ in range(a)]
def matmul(X,Y,p): return [[sum(X[i][k]*Y[k][j] for k in range(len(Y)))%p for j in range(len(Y[0]))] for i in range(len(X))]
def inv(X,p):
    n=len(X); A=[row[:]+[1 if i==j else 0 for j in range(n)] for i,row in enumerate(X)]
    for c in range(n):
        pr=next((i for i in range(c,n) if A[i][c]%p),None)
        if pr is None: return None
        A[c],A[pr]=A[pr],A[c]; iv=pow(A[c][c],p-2,p); A[c]=[x*iv%p for x in A[c]]
        for i in range(n):
            if i!=c and A[i][c]:
                f=A[i][c]; A[i]=[(x-f*y)%p for x,y in zip(A[i],A[c])]
    return [row[n:] for row in A]
def rgl(n,p):
    while True:
        X=randmat(n,n,p); Xi=inv(X,p)
        if Xi: return X,Xi
def build(n,m,p,extra,splits):
    alg=[]
    for i in range(n):
        for j in range(2):
            for k in range(m):
                F=[[0]*2 for _ in range(n)];F[i][j]=1
                G=[[0]*m for _ in range(2)];G[j][k]=1
                C=[[0]*m for _ in range(n)];C[i][k]=1
                alg.append([F,G,C])
    for _ in range(extra):
        F=randmat(n,2,p);G=randmat(2,m,p);C=randmat(n,m,p)
        alg.append([F,G,C]); alg.append([F,G,[[(-x)%p for x in row] for row in C]])
    for _ in range(splits):
        t=random.randrange(len(alg)); F,G,C=alg[t]; g=randmat(n,2,p)
        alg[t]=[[[ (x+y)%p for x,y in zip(r1,r2)] for r1,r2 in zip(F,g)],G,C]
        alg.append([[[(-x)%p for x in row] for row in g],G,C])
    # alpha'(A)=alpha(S A T): F' = S^T F T^T ; beta'(B)=beta(T^-1 B): G'=(T^-1)^T G ; C'=S^-1 C
    S,Si=rgl(n,p);T,Ti=rgl(2,p)
    tr=lambda X:[list(r) for r in zip(*X)]
    out=[]
    for F,G,C in alg:
        F2=matmul(matmul(tr(S),F,p),tr(T),p); G2=matmul(tr(Ti),G,p); C2=matmul(Si,C,p)
        if F2[0][0]==0: return None
        s=F2[0][0]; si=pow(s,p-2,p)
        out.append(([[x*si%p for x in row] for row in F2],G2,[[x*s%p for x in row] for row in C2]))
    return out
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
stats=dict(rows=0,viol=0,V0pos=0,tight=0,FE=0)
for trial in range(int(sys.argv[2]) if len(sys.argv)>2 else 200):
    p=random.choice([2,3,5,7]); n=random.choice([2,3,3,4]); m=random.choice([1,2,3])
    alg=build(n,m,p,random.randrange(0,3),random.randrange(0,4))
    if alg is None: continue
    R=check(n,m,alg,p)
    if R is None: print("BRENT FAIL"); continue
    stats['rows']+=1
    bad = R['V0']>2*R['e'] or R['V1']>2*R['e'] or R['dimD']!=R['e'] or (R['FE'] and R['e']>2*R['delta']+2*R['eta'])
    if R['FE']: stats['FE']+=1
    if R['V0']>0: stats['V0pos']+=1
    if R['V1']>0 and R['V1']==2*R['e']: stats['tight']+=1
    if bad: stats['viol']+=1; print("VIOL",p,n,m,R)
print(stats)
```

`probe2.py` übernimmt alle Funktionen aus `probe.py` bis vor `random.seed(` und ersetzt nur den Aufbau:

```python
import random, sys
exec(open('probe.py').read().split("random.seed(")[0])
def scfix(alg,n,m,p):
    out=[]
    for F,G,C in alg:
        c=F[0][0]%p
        if c==0:
            F2=[row[:] for row in F]; F2[0][0]=1
            E=[[0]*2 for _ in range(n)]; E[0][0]=1
            out.append((F2,G,C)); out.append((E,G,[[(-x)%p for x in row] for row in C]))
        else:
            ci=pow(c,p-2,p)
            out.append(([[x*ci%p for x in row] for row in F],G,[[x*c%p for x in row] for row in C]))
    return out
def build2(n,m,p,extra,splits,transform):
    alg=[]
    for i in range(n):
        for j in range(2):
            for k in range(m):
                F=[[0]*2 for _ in range(n)];F[i][j]=1
                G=[[0]*m for _ in range(2)];G[j][k]=1
                C=[[0]*m for _ in range(n)];C[i][k]=1
                alg.append([F,G,C])
    for _ in range(extra):
        F=randmat(n,2,p);G=randmat(2,m,p);C=randmat(n,m,p)
        alg.append([F,G,C]); alg.append([F,G,[[(-x)%p for x in row] for row in C]])
    for _ in range(splits):
        t=random.randrange(len(alg)); F,G,C=alg[t]; g=randmat(n,2,p)
        alg[t]=[[[ (x+y)%p for x,y in zip(r1,r2)] for r1,r2 in zip(F,g)],G,C]
        alg.append([[[(-x)%p for x in row] for row in g],G,C])
    if transform:
        while True:
            S=randmat(n,n,p)
            for i in range(n): S[i][0]=1 if i==0 else 0
            Si=inv(S,p)
            if Si: break
        while True:
            T=[[1,0],[random.randrange(p),random.randrange(p)]]; Ti=inv(T,p)
            if Ti: break
        tr=lambda X:[list(r) for r in zip(*X)]
        alg=[(matmul(matmul(tr(S),F,p),tr(T),p),matmul(tr(Ti),G,p),matmul(Si,C,p)) for F,G,C in alg]
    return scfix(alg,n,m,p)
random.seed(int(sys.argv[1]))
stats=dict(rows=0,viol=0,V0pos=0,V1tight=0,V0tight=0,FE=0,FEV0pos=0)
best=None
for trial in range(int(sys.argv[2])):
    p=random.choice([2,3,5]); n=random.choice([2,3,3,4]); m=random.choice([1,2,3])
    alg=build2(n,m,p,random.randrange(0,2),random.randrange(0,3),random.random()<0.7)
    R=check(n,m,alg,p)
    if R is None: print("BRENT FAIL"); continue
    stats['rows']+=1
    bad = R['V0']>2*R['e'] or R['V1']>2*R['e'] or R['dimD']!=R['e'] or (R['FE'] and R['e']>2*R['delta']+2*R['eta'])
    if R['FE']: stats['FE']+=1
    if R['V0']>0: stats['V0pos']+=1
    if R['V0']>0 and R['FE']: stats['FEV0pos']+=1
    if R['V1']>0 and R['V1']==2*R['e']: stats['V1tight']+=1
    if R['V0']>0 and R['V0']==2*R['e']: stats['V0tight']+=1
    if R['V0']>0:
        ratio=R['V0']/max(1,2*R['e'])
        if best is None or ratio>best[0]: best=(ratio,p,n,m,R)
    if bad: stats['viol']+=1; print("VIOL",p,n,m,R)
print(stats); print("max dimV0/(2e):",best)
```

Aufrufe: `python3 -I probe.py 1 300`, `… 2 4000`, `… 21 8000`, `… 22 8000`; `python3 -I probe2.py 3 3000`, `… 11 4000`, `… 12 4000`, `… 13 4000`. Ausgabe je Lauf: keine Zeile `VIOL`, keine Zeile `BRENT FAIL`.
