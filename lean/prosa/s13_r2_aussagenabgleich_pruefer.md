# S13-R2-A: Aussagen-Abgleich für `MatMulRank.rank_three_two_slope_402_83` (Prüfer)

Entwurf für einen Prüfvermerk. Den Status setzt nur der Orchestrator.

- Gegenstand: `lean/MatMulRank/ChallengeSlope40283.lean` auf dem Zweig `stufe13`
  (Spitze beim Lesen: `ddfa791a190a71ae1f0313ed0af36e320eea2e38`)
- SHA-256 der gelesenen Datei: `ed0adda2f33dad8216f2ed6f236bb2674fe2e24c53cd4494846ccd1021237d9f`.
  Das ist derselbe Wert, den der Comparator-Job 146216633473 für Commit
  `0cbfe3b6fc0435313e1ca53644398e90f062789d` ausgibt. Seit diesem Commit hat sich die Datei nicht geändert.
- Zu prüfende Aussage: Für jeden Körper K und jedes m gilt 402·m ≤ 83·R_K(⟨3,2,m⟩). Dabei ist R_K der
  Tensorrang des Multiplikationstensors für das Produkt einer (3×2)- mit einer (2×m)-Matrix.

## 1. Einblendungen aus dem Projektgedächtnis (wörtlich)

Zum Start der Sitzung war mir der Index `MEMORY.md` des Projektgedächtnisses eingeblendet. Wortlaut:

```
# Projekt: Matrizen-Multiplikation
- Repo: https://github.com/Justus42/matmul-rank-n2m (öffentlich, PROTOKOLL.md per raw.githubusercontent.com lesbar)
- Ziel: exakter Tensorrang von <n,2,m>. Regeln: PROTOKOLL.md und CLAUDE.md auf main, seit 06.12.2026 Version 0.15 (auf main gelesen).
- Person schreibt Deutsch.
- Dieses Gedächtnis wird jedem Thread automatisch eingeblendet. Deshalb steht hier bewusst nichts über Behauptungen, Beweise, Ansätze, Status, Zähler oder Rundenverlauf. Niemand schreibt so etwas hierher oder in Einzeleinträge, auch nicht kurz. Alles steht im Repo.
- Nur für den Orchestrator (Koordinator): Den Stand, die laufende Arbeitsrichtung und alle Entscheidungen von Justus im Wortlaut liest du aus LOG.md und STATUS.md auf main (raw.githubusercontent.com) und aus dem Projektchat, nicht aus diesem Gedächtnis. Lies beides, bevor du etwas vergibst. Die Fassungen bis Stufe 6 liegen unter archiv/ (nur bei Bedarf lesen, nie ändern).
- Justus am 25.11.2026: Koordinator ist der Orchestrator mit den Rechten aus Protokoll Abschnitt 11. Führt ohne Rückfragen an Justus. Grenzen 11.4 (Fassung 0.15): kein Budget verlängern, keine Abbruchregel aussetzen, PROTOKOLL.md/CLAUDE.md nicht ändern, nicht selbst beweisen/prüfen, nichts veröffentlichen, nicht über Stufe 13 hinaus weiterarbeiten, in Stufe 13 kein anderes Ziel als das dort genannte, bei keinem Register etwas einreichen. Anhalten und berichten (in fünf Sätzen), wenn eine Abbruchregel greift, das Fertig-Kriterium einer Stufe erfüllt oder das Budget erschöpft ist oder eine Regel geändert werden müsste.
- Protokoll 0.15, Stufe 13 (von Justus am 06.12.2026 um 19:00 UTC gestartet), Regeln in Abschnitt 3 und 6. Sammelzweig `stufe13` (PRs mit `lean/` oder Workflows dorthin, sonst `main`). `main` unter `lean/` und alles unter `erkundung/` unverändert; PRs der laufenden Erkundung nicht anfassen. Nichts unter `erkundung/` gilt als gegeben (auch Kettendateien, Paketberichte, Prosa, ChatGPT-Abgleiche, pruefung-*.md, lage-n2m.md). Fremdmodell: höchstens eine Anfrage an Astra (Wegprüfung) und bis zu zwei an Sol (Aussagen-Abgleich, zweite nur bei geänderter Aussagen-Datei). Runde 1 und 2 nur die fünf Tor-Punkte, Portierung zeichengleich. Kein README, keine Ergebnisseite, keine Einreichung; Merge `stufe13` nach `main` nur nach Freigabe von Justus; Bericht mit Verbrauch am Tor und am Ende. Justus am 06.12.2026: Abbruchregel 3 greift in Stufe 13 nur für Schranken zu ⟨3,2,m⟩ (Wortlaut im Logbuch).
- Auslegungsfragen: strengere Lesart nehmen, im Logbuch vermerken, weiterarbeiten; nur anhalten und fragen, wenn die strengere Lesart eine Spur oder die Stufe beenden würde. Justus ist nicht ständig erreichbar. Threads vergeben keine eigenen Subagenten (CLAUDE.md Regel 14), das in jeden Auftrag schreiben. Pull Requests von Justus zu Einträgen bei Registern ändert und mergt der Orchestrator nicht.
- Justus am 29.11.2026: Ist eine Domain gesperrt, steht das im Bericht, keine Umwege. Verweigert das Berechtigungssystem einer Umgebung eine Aktion (etwa einen Merge), nicht über einen anderen Thread umgehen, sondern Justus einmal pro Runde bitten (Protokoll 11.2). Für den Orchestrator: verweigerte Merges einer Runde sammeln, bis alle Aufträge der Runde geliefert sind, und erst dann einmal bitten.
- Justus am 29.11.2026: Künftig kein Abruf mit geänderter Kennung (Browser-Kennung, User-Agent) ohne seine Freigabe. Das gilt auch für ECCC. In jeden Auftrag an Literaturwachen schreiben.
- Justus am 26.11.2026: Kann ein Thread Lean, den Mathlib-Cache oder ein anderes Werkzeug nicht laden, die gesperrten Domains nennen, statt über Actions zu bauen. Die Freigabeliste ändert nur Justus selbst, neue Freigaben greifen erst in neu gestarteten Threads. Statt des Tags `lean-4.19` gilt der Zweig `lean-4.19`, er wird nie verändert.
- Justus am 25.11.2026: kein Zenodo-Release, kein arXiv, kein Kontakt nach außen, das entscheidet er getrennt. Im Repo heißt er „the repository owner“.
- Fremdmodell: GPT 6.2 Sol (openai/gpt-6.2-sol über OpenRouter in der Gemini-Bridge, high, batch). Die Bridge liest das Repo inzwischen selbst (`repo`, `files`, `prompt_file`, Antwort mit `save_to` auf einen Arbeitszweig in einen Ordner `openrouter`). Der Orchestrator stellt die Anfrage selbst und holt sie mit batch_job ab. Einsatz nur nach Protokoll 5.5 und nur, wenn die laufende Stufe es erlaubt. GPT 6.2 Astra ist laut Justus (29.11.2026) das stärkere Modell für Mathematik, Sol das günstigere.
- Vor jeder Vergabe an Prüfer oder unabhängige Sucher (Anweisung von Justus, 25.11.2026): Thread „Logbuch und Status nachführen“ (in Stufe 13: Thread „Stufe 13 vorbereiten und Sammelzweig anlegen“) den Index und alle Einzeleinträge des Gedächtnisses durchsehen lassen, ob dort etwas steht, das nicht hierher gehört, und auf seine Bestätigung warten.
- Aufträge an Prüfer (Anweisung von Justus, 25.11.2026): genaue Dateipfade und die Job-Nummer des Actions-Laufs statt Verzeichnis- und Lauflisten, vom Protokoll nur Abschnitt 5, kein Gedächtniseintrag, als Erstes die eingeblendeten Einträge melden, Status setzt nur der Orchestrator über das Logbuch. Unabhängige Sucher lesen nur CLAUDE.md und die Problemstellung. Dauern werden aus den Git-Zeitstempeln gemessen, nicht aus Angaben der Threads.
- Justus am 26.11.2026: Ein Sucher heißt in STATUS, LOG und Berichten nur „blind“, wenn ihm nichts aus dem Projektgedächtnis eingeblendet war. Sonst heißt er „unabhängiger Sucher (nicht blind)“.
- Koordinator kann nicht selbst mergen oder schreiben (kein GitHub-Zugriff, auch keine GitHub-API). Threads mergen eigene PRs in seinem Auftrag. GitHub lehnt Merges manchmal minutenlang mit Fehler 500 ab, Wiederholen mit Abstand hilft. Der Logbuch-Thread schreibt LOG.md, STATUS.md und pruefvermerke/ auf main, nach jeder Runde dorthin melden, mit Zahl der Subagenten, Dauer und Zahl der Fremdmodell-Anfragen.
- Protokoll Abschnitt 6: Aufträge einer Runde hängen nie voneinander ab, Rechenblöcke höchstens 30 Minuten auf 4 Kernen.
- Literaturwache (Abschnitt 7, auch openai/math und Register Palomar) zu Beginn jeder Sitzung. Wachen mit wörtlichem Suchprotokoll und Zwischen-Commits, damit die Zeiten aus Git ablesbar sind (Wunsch von Justus, 25.11.2026).
- Justus am 26.11.2026: Die Umgebung lässt jetzt arxiv.org samt Unterdomains, fmm.univ-lille.fr, eccc.weizmann.ac.il, zenodo.org, mathoverflow.net und api.semanticscholar.org durch. Literaturwachen lesen die Versionslisten von 2609.14393 und 2609.22054, die neuen Einträge in cs.CC und die FMM-Lille-Seite zu 2x3x7 direkt und halten fest, was erreichbar war. ECCC und www.mathnet.ru antworten ohne Browser-Kennung mit 403 (dann steht das im Bericht, siehe Regel zur Kennung), Semantic Scholar ist ohne Schlüssel gedrosselt. Am 29.11.2026 hat Justus auch die beiden Palomar-Domains, mathnet.ru und www.mathnet.ru freigegeben.
- Öffentlich als Ergebnis bezeichnen nur nach Freigabe durch Justus.
- Threads können stundenlang still stehen, ohne sich zu melden. Bei einem laufenden Thread ohne Meldung nachfragen.
- [[verfahren-datenformat]]: Datenformat der Verfahren
- [[lean-project-ci]]: Actions-Workflow für lean/ mit sorry- und Axiom-Bericht
```

Nach dem ersten Befehl blendete das System ungefragt zusätzlich den Einzeleintrag
`/channel_private/lean-yang-bounds.md` ein. Wortlaut:

```
---
name: lean-yang-bounds
description: S1-01 Lean-Projekt lean/ (yang_bounds) für Yang v3: Definitionen, Zielsätze; PR #15 gemergt
metadata:
  type: project
---

Stand 25.11.2026 (S1-01, Stufe 1 Runde 1, PR #15, Merge ed591d1):
- lean/ ist ein Lake-Projekt `yang_bounds`: Lean 4.19.0, mathlib c44e0c8, `mm325_lower_bound` = fallnlove/mm325_proof@759cf4a per Git-URL (keine Kopie). lake-manifest.json gepinnt.
- YangBounds/Basic.lean: `BilinearAlgorithm K n l m r`, `tensorRank` (Nat.find, Existenz bewiesen), `tensorRank_three_two_eq` (= matrixTensorRank der Abhängigkeit), `tpsr_lower_bound`.
- YangBounds/Statements.lean: Zielsätze (Stand im Repo nachlesen).
- Lokaler Build: mathlib aus Quellen ~15 min, dann ~1 min. Workflow (A-11) baut lean/ noch nicht, das ist ein späterer Auftrag.

Verwandt: [[lean-build-cloud]], [[mm325-lizenz]]
```

Weitere Gedächtniseinträge habe ich nicht aufgerufen. Ich habe nichts ins Gedächtnis geschrieben.

## 2. Offenlegung nach Protokoll 5.4

- Keiner der eingeblendeten Texte enthält ein Urteil zu diesem Satz oder zu seiner Aussage.
- Was erwünscht ist und was von meinem Urteil abhängt, ist mir bekannt. Der Index oben und `CLAUDE.md` nennen als
  Gegenstand von Stufe 13 die Kette zu 402·m ≤ 83·R_K(⟨3,2,m⟩). Sie sagen auch, dass der
  Aussagen-Abgleich zu den Punkten des Tors nach Runde 2 gehört. `CLAUDE.md` muss jede Sitzung lesen.
  Ob das die Prüfung nach 5.4 ungültig macht, entscheidet der Orchestrator.
- Spuren aus dem Lauf: Das Protokoll von Job 146216633473 nennt Modulnamen wie `YangBounds/Slope*.lean`.
  Das Protokoll von Job 146216454314 nennt Schrittnamen mit Auftragsnummern (S5-08 bis S13-R1-A).
  Urteile anderer Leser stehen darin nicht.
- Gelesen habe ich nur Abschnitt 5 von `PROTOKOLL.md` (auf `main`), `CLAUDE.md` (Pflicht für jede Sitzung), die
  Gegenstandsdatei, `lean/comparatorSlope40283.json` und die Protokolle der beiden genannten Jobs. Nichts
  unter `erkundung/`, `lean/prosa/`, `pruefvermerke/`, `STATUS.md`, `LOG.md` oder `archiv/` habe ich gelesen,
  auch nicht die Lösungsdatei.

## 3. Was die Datei aussagt

```lean
structure BilinearAlgorithm (K : Type u) [Field K] (n l m r : ℕ) where
  alpha : Fin r → (Matrix (Fin n) (Fin l) K →ₗ[K] K)
  beta : Fin r → (Matrix (Fin l) (Fin m) K →ₗ[K] K)
  coeff : Fin r → Matrix (Fin n) (Fin m) K
  correct : ∀ (A : Matrix (Fin n) (Fin l) K) (B : Matrix (Fin l) (Fin m) K),
    A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k

noncomputable def tensorRank (K : Type u) [Field K] (n l m : ℕ) : ℕ :=
  sInf {r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}

theorem rank_three_two_slope_402_83 (K : Type u) [Field K] (m : ℕ) :
    402 * m ≤ 83 * tensorRank K 3 2 m
```

### 3.1 Format und Indizes

- `tensorRank K 3 2 m` heißt n = 3, l = 2, m = m. Damit ist A eine (3×2)-Matrix
  (`Matrix (Fin 3) (Fin 2) K`), B eine (2×m)-Matrix und A·B eine (3×m)-Matrix. Das ist das Format ⟨3,2,m⟩ aus der Frage.
- `A * B` ist das gewöhnliche Mathlib-Matrixprodukt, also (A·B)ᵢⱼ = Σₜ Aᵢₜ Bₜⱼ über `Fin 2`. Die Datei
  definiert kein eigenes `*`, keine eigene Notation, keine lokale Instanz und kein `open` außer
  `BigOperators`. Die Importe sind nur Mathlib-Module.
- Auch ohne diese genaue Zuordnung ließe sich das Format nicht vertauschen: Die Rangwerte von ⟨3,2,m⟩
  sind unter Permutation der drei Formate gleich. Die Datei trifft das Format aber ohnehin wörtlich.

### 3.2 Rangbegriff

- Ein Element von `BilinearAlgorithm K 3 2 m r` besteht aus r K-linearen Formen αₖ auf K^{3×2}, r K-linearen
  Formen βₖ auf K^{2×m} und r Matrizen Cₖ ∈ K^{3×m}. Für alle A, B gilt A·B = Σₖ αₖ(A)βₖ(B)Cₖ.
- Bilineare Abbildungen V × W → U entsprechen bei endlicher Dimension kanonisch Tensoren in V* ⊗ W* ⊗ U.
  Die Identität oben sagt also, dass der Multiplikationstensor gleich Σₖ αₖ ⊗ βₖ ⊗ Cₖ ist, einer Summe
  von r Tensoren vom Rang höchstens 1. Umgekehrt liefert jede Zerlegung in r Rang-1-Tensoren
  u ⊗ v ⊗ w ein solches Element. Es gibt also genau dann ein Element der Länge r, wenn der Tensorrang
  über K höchstens r ist.
- Die Formen sind `→ₗ[K]`, also K-linear. Es sind keine nur additiven oder semilinearen Abbildungen, und die Koeffizienten
  liegen in K und nicht in einer Erweiterung. Damit misst der Begriff den Rang über K selbst und nicht
  den Grenzrang oder den Rang über dem algebraischen Abschluss.
- `tensorRank` ist `sInf` der Menge solcher r in ℕ. Die Menge ist nicht leer, denn der Schulalgorithmus
  hat Länge 3·2·m. In ℕ ist `sInf` einer nicht leeren Menge ihr kleinstes Element, also genau
  R_K(⟨3,2,m⟩). Die Konvention `sInf ∅ = 0` könnte dem Satz ohnehin nicht helfen: Mit dem Wert 0 wäre die
  Ungleichung für m ≥ 1 falsch. Ein zu kleiner Rangwert macht die Aussage nur stärker, nicht leer.
- Der Fall r = 0 (`Fin 0`, leere Summe) ist sauber abgedeckt.

### 3.3 Quantoren und Körper

- Der Satz gilt für alle Universen u, jeden Typ `K : Type u` mit beliebiger `Field`-Instanz und jedes
  `m : ℕ`. Das schließt endliche Körper und Charakteristik 2 und 3 ein. Es gibt keine Zusatzannahme an K
  oder m: keine Charakteristik, keine Mächtigkeit, keine Untergrenze für m.
- In der Gegenstandsdatei ist der Satz ein `sorry`-Platzhalter. Das ist bei der Aufgabendatei des
  Comparators so vorgesehen. Gegenstand des Abgleichs ist nur die Aussage.

### 3.4 Arithmetik und Randfälle

- `402 * m ≤ 83 * tensorRank K 3 2 m` ist eine Ungleichung in ℕ ohne Subtraktion und Division, also
  ohne Abschneiden. Sie ist äquivalent zu R ≥ (402/83)·m in ℚ und damit genau zu „402·m ≤ 83·R_K(⟨3,2,m⟩)“.
- m = 0: Beide Seiten sind 0 (R_K(⟨3,2,0⟩) = 0, die leere Zerlegung reicht). Der Satz ist dort richtig
  und trivial, wie auch die Aussage in Worten.
- m = 1: Der Satz verlangt R ≥ 5 (402/83 ≈ 4,84). Das passt zum Format ⟨3,2,1⟩ mit Rang 6.
  Ein Widerspruch zur Aussage in Worten entsteht hier nicht, die Aussage ist ja dieselbe.

### 3.5 Bezug zu den Läufen

- Job 146216633473 (Comparator, Commit `0cbfe3b6…`) führt das Paar `MatMulRank.ChallengeSlope40283` /
  `MatMulRank.SolutionSlope40283` mit dem Satznamen `MatMulRank.rank_three_two_slope_402_83` und den
  erlaubten Axiomen `propext`, `Quot.sound`, `Classical.choice`. Lauf A und Lauf B enden beide mit
  „Your solution is okay!“, dazu je „nanoda kernel accepts the solution“ und „Lean default kernel accepts the solution“.
  Laut Comparator hat der Satz der Lösung also genau die Aussage oben.
- Job 146216454314 (Bau, gleicher Commit) endet erfolgreich, mit dem Schritt „Shared definitions of all
  statement files and Solution are identical“. Ob der Bau ohne `sorry` in der Lösung durchläuft, gehört
  nicht zum Aussagen-Abgleich und wurde hier nicht gewertet.

## 4. Urteil

**bestätigt.** Der Satz `MatMulRank.rank_three_two_slope_402_83` sagt mit den Definitionen der Datei genau:
Für jeden Körper K und jedes m ∈ ℕ gilt 402·m ≤ 83·R_K(⟨3,2,m⟩). Dabei ist R_K der Tensorrang über K
des Multiplikationstensors für (3×2)·(2×m). Format, Körper und Zahl stimmen, und weder Quantoren noch
Indizes noch Randfälle weichen ab.

Vorbehalt zur Gültigkeit nach 5.4: siehe Abschnitt 2. Ich wusste, welches Ergebnis erwünscht ist.
