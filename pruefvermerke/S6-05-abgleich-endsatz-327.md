Auftrag S6-05 · Datum: 29.11.2026 · geprüfter Commit: f1b1fab076b81833b230eee59a2d360adf66a879 · Actions-Job: 141285084416

---

**Bericht S6-05 (Prüfer, Aussagen-Abgleich nach Protokoll 5.1 Punkt 3)**

Urteil vorab: Die Lean-Aussage ist die genannte Aussage. Lokal bauen konnte ich die Datei nicht, weil der Mathlib-Cache gesperrt ist. Den Bau belege ich aus dem Actions-Job.

## 1. Eingeblendete Gedächtniseinträge (wörtlich)

**a) Index `team/silo/MEMORY.md`**, beim Start eingeblendet:

> # Projekt: Matrizen-Multiplikation
> - Repo: https://github.com/Justus42/matmul-rank-n2m (öffentlich, PROTOKOLL.md per raw.githubusercontent.com lesbar)
> - Ziel: exakter Tensorrang von <n,2,m> (4×2×4, 3×2×7, 4×2×5; Lean für 3×2×6). Regeln: PROTOKOLL.md und CLAUDE.md auf main, seit 29.11.2026 Version 0.8 (von Justus, Commit 45a9c02, von ihm im Projektchat bestätigt).
> - Person schreibt Deutsch.
> - Dieses Gedächtnis wird jedem Thread automatisch eingeblendet. Deshalb steht hier bewusst nichts über Behauptungen, Beweise, Ansätze, Status, Zähler oder Rundenverlauf. Niemand schreibt so etwas hierher oder in Einzeleinträge, auch nicht kurz. Alles steht im Repo.
> - Nur für den Orchestrator (Koordinator): Den Stand, die laufende Arbeitsrichtung und alle Entscheidungen von Justus im Wortlaut liest du aus LOG.md und STATUS.md auf main (raw.githubusercontent.com) und aus dem Projektchat, nicht aus diesem Gedächtnis. Lies beides, bevor du etwas vergibst.
> - Justus am 25.11.2026: Koordinator ist der Orchestrator mit den Rechten aus Protokoll Abschnitt 11. Führt ohne Rückfragen an Justus. Grenzen 11.4 (Fassung 0.8): kein Budget verlängern, keine Abbruchregel aussetzen, PROTOKOLL.md/CLAUDE.md nicht ändern, nicht selbst beweisen/prüfen, nichts veröffentlichen, nicht über Stufe 6 hinaus weiterarbeiten, in Stufe 6 kein neuer Beweisangriff, bei keinem Register etwas einreichen. Anhalten und berichten (in fünf Sätzen), wenn eine Abbruchregel greift, das Fertig-Kriterium einer Stufe erfüllt ist oder eine Regel geändert werden müsste.
> - Protokoll 0.8, Stufe 6 (von Justus am 29.11.2026 um 08:21 UTC gestartet), Formalisierung zu 3×2×7 in Lean, Sammelzweig `stufe6` für alle PRs, die `lean/` oder Workflows ändern: Budget 12 Runden mit je bis zu 6 Subagenten, höchstens 2 Fremdmodell-Anfragen (nur Aussagen-Abgleich des Endsatzes). Kein unabhängiger Sucher in Stufe 6. Was laufen darf, steht in Abschnitt 3, vor jeder Runde dort nachlesen. Auslegungsfragen: strengere Lesart nehmen, im Logbuch vermerken, weiterarbeiten; nur anhalten und fragen, wenn die strengere Lesart eine Spur oder die Stufe beenden würde. Justus ist nicht ständig erreichbar. `ergebnisse/` bleibt unverändert, die README nennt nur den Stand. Threads vergeben keine eigenen Subagenten (CLAUDE.md Regel 14), das in jeden Auftrag schreiben.
> - Justus am 26.11.2026: Kann ein Thread Lean, den Mathlib-Cache oder ein anderes Werkzeug nicht laden, die gesperrten Domains nennen, statt über Actions zu bauen. Die Freigabeliste ändert nur Justus selbst, neue Freigaben greifen erst in neu gestarteten Threads. Statt des Tags `lean-4.19` gilt der Zweig `lean-4.19`, er wird nie verändert.
> - Justus am 25.11.2026: kein Zenodo-Release, kein arXiv, kein Kontakt nach außen, das entscheidet er getrennt. Im Repo heißt er „the repository owner“.
> - Fremdmodell: GPT 6.2 Sol (openai/gpt-6.2-sol über OpenRouter in der Gemini-Bridge, high, batch), die Bridge kann das Repo nicht lesen (Repo dort nicht freigegeben), Texte wörtlich im Auftrag mitgeben. Der Orchestrator stellt die Anfrage selbst und holt sie mit batch_job ab. Gemini hat die Ausgabengrenze erreicht. Einsatz nur nach Protokoll 5.5.
> - Vor jeder Vergabe an Prüfer oder unabhängige Sucher (Anweisung von Justus, 25.11.2026): Thread „Logbuch und Status nachführen“ den Index und alle Einzeleinträge des Gedächtnisses durchsehen lassen, ob dort etwas steht, das nicht hierher gehört, und auf seine Bestätigung warten.
> - Aufträge an Prüfer (Anweisung von Justus, 25.11.2026): genaue Dateipfade und die Job-Nummer des Actions-Laufs statt Verzeichnis- und Lauflisten, vom Protokoll nur Abschnitt 5, kein Gedächtniseintrag, als Erstes die eingeblendeten Einträge melden, Status setzt nur der Orchestrator über das Logbuch. Unabhängige Sucher lesen nur CLAUDE.md und die Problemstellung. Dauern werden aus den Git-Zeitstempeln gemessen, nicht aus Angaben der Threads.
> - Justus am 26.11.2026: Ein Sucher heißt in STATUS, LOG und Berichten nur „blind“, wenn ihm nichts aus dem Projektgedächtnis eingeblendet war. Sonst heißt er „unabhängiger Sucher (nicht blind)“.
> - Koordinator kann nicht selbst mergen oder schreiben (kein GitHub-Zugriff, auch keine GitHub-API). Threads mergen eigene PRs in seinem Auftrag. GitHub lehnt Merges manchmal minutenlang mit Fehler 500 ab, Wiederholen mit Abstand hilft. Thread „Logbuch und Status nachführen“ schreibt LOG.md, STATUS.md und pruefvermerke/ direkt auf main, nach jeder Runde dorthin melden, mit Zahl der Subagenten, Dauer und Zahl der Fremdmodell-Anfragen.
> - Protokoll Abschnitt 6: Aufträge einer Runde hängen nie voneinander ab, Rechenblöcke höchstens 30 Minuten auf 4 Kernen.
> - Literaturwache (Abschnitt 7, auch openai/math und Register Palomar) zu Beginn jeder Sitzung. Wachen mit wörtlichem Suchprotokoll und Zwischen-Commits, damit die Zeiten aus Git ablesbar sind (Wunsch von Justus, 25.11.2026).
> - Justus am 26.11.2026: Die Umgebung lässt jetzt arxiv.org samt Unterdomains, fmm.univ-lille.fr, eccc.weizmann.ac.il, zenodo.org, mathoverflow.net und api.semanticscholar.org durch. Literaturwachen lesen die Versionslisten von 2609.14393 und 2609.22054, die neuen Einträge in cs.CC und die FMM-Lille-Seite zu 2x3x7 direkt und halten fest, was erreichbar war. ECCC antwortet nur mit Browser-Kennung, Semantic Scholar ist ohne Schlüssel gedrosselt.
> - Öffentlich als Ergebnis bezeichnen nur nach Freigabe durch Justus.
> - Threads können stundenlang still stehen, ohne sich zu melden. Bei einem laufenden Thread ohne Meldung nachfragen.
> - [[verfahren-datenformat]]: Datenformat der Verfahren
> - [[lean-project-ci]]: Actions-Workflow für lean/ mit sorry- und Axiom-Bericht

**b) Einzeleinträge**, nach meinem ersten Werkzeugaufruf ungefragt eingeblendet:

`aussagen-abgleich-n3.md` (description: „Praxis-Hinweise zu Bridge und lokalem Lean-Bau für Teilziele“):
> - Bridge-Hinweis: Das Repo matmul-rank-n2m ist in der Bridge NICHT freigegeben (`repo`/`files` scheitern). Dateien wörtlich in `prompt` einfügen. Batch war nach ~1 min fertig.
> - Lean lokal: Toolchain über GitHub-Release; eine Prüfdatei braucht `import YangBounds.Statements` (YangBounds.olean wird bei Teilziel nicht gebaut).
> Verwandt: [[lean-build-cloud]]

`gemini-bridge.md` (description: „Gemini Bridge fürs Fremdmodell-Gegenlesen: Repo-Freigabe fehlt für matmul-rank-n2m und fallnlove, Zeitlimit 60 s“):
> Stand 25.11.2026 (A-03):
> - `ask_gemini` mit `repo`/`files` geht nur für freigegebene Repos. Justus42/matmul-rank-n2m und fallnlove/mm325_proof sind **nicht** freigegeben. Inhalte deshalb wörtlich in `prompt` einfügen (Auszüge, Beweise weglassen).
> - Das MCP-Werkzeug bricht nach 60 s ab (Ergebnis unbekannt). Mit Denkstufe high und ca. 12 KB Eingabe: Zeitüberschreitung. Mit Denkstufe low und `max_output_tokens` 8000: Antwort in Ordnung (~0,03 $).
> - Für Unabhängigkeit nach Protokoll 4/5.1: dem Fremdmodell kein eigenes Urteil zeigen, offene Fragen mit JA/NEIN/TEILWEISE stellen.
> Verwandt: [[git-regeln]]

`lean-upper-3x2x6.md` (description: „S1-12: Lean-Datei Upper3x2x6.lean (R(3x2x6) ≤ 30), PR #24; Technik decide +kernel für explizite Verfahren“):
> S1-12, 25.11.2026: `lean/YangBounds/Upper3x2x6.lean`, PR #24 (Merge edb6814).
> - Satz `YangBounds.Upper3x2x6.hopcroft_kerr_three_two_six (K) [Field K] : tensorRank K 3 2 6 ≤ 30`, typgleich (rfl) mit der Aussage in Statements.lean. Einsetzen: `import YangBounds.Upper3x2x6`, dann `Upper3x2x6.hopcroft_kerr_three_two_six K`.
> - Technik: Tensoridentität über ℤ (`∑ r, u*v*w = [i=s ∧ j=p ∧ q=t]`) mit `decide +kernel` (14 s, kein Zusatzaxiom), dann allgemeiner Übertrag in den Körper. Direktes simp/ring über Matrixliterale mit 30 Produkten läuft in Heartbeat-Timeouts (versuche/V-S1-12-simp-matrixliterale.md).
> **How to apply:** Für weitere explizite Verfahren dasselbe Muster nehmen. Verwandt: [[lean-yang-bounds]], [[hk-verfahren-a10]], [[lean-build-cloud]]

`lean-build-cloud.md` (description: „Lean/mathlib in der Cloud-Sitzung bauen: releases.lean-lang.org und mathlib-Cache gesperrt, Umweg über GitHub-Releases und Bau aus Quellen“):
> Stand 25.11.2026 (A-02):
> - elan-Installer geht, aber Toolchain-Download über releases.lean-lang.org ist per Proxy gesperrt (403). Umweg: `https://github.com/leanprover/lean4/releases/download/v4.19.0/lean-4.19.0-linux.tar.zst` laden (kein zstd-Binary: mit `pip install zstandard` + Python entpacken), dann `elan toolchain link leanprover/lean4:v4.19.0 <dir>`.
> - `lake exe cache get` scheitert: lakecache.blob.core.windows.net gesperrt (403). mathlib muss aus Quellen gebaut werden, in Blöcken ≤30 min (`timeout 1800 lake build`, inkrementell).
> - Nicht `lake update` benutzen (schreibt lake-manifest.json um); `lake build` holt die Pakete aus dem Manifest.
> - In GitHub Actions ist der mathlib-Cache erreichbar (~2,5 min pro Lauf). Workflows: `.github/workflows/lean-build.yml` (A-11, PR #9) und `lean-project.yml` (S1-14).
> Verwandt: [[mm325-lizenz]], [[lean-project-ci]]

`git-regeln.md` (description: „Seit Protokoll 0.2 (25.11.2026) committen Threads ihre Zieldatei ohne Rückfrage, PR mit Auftragsnummer, Rückfragen an Orchestrator“):
> Ab Protokoll 0.2 (Abschnitt 11): Threads committen ihre Zieldatei ohne Rückfrage, pushen auf den eigenen Zweig und öffnen einen PR, dessen Titel mit der Auftragsnummer beginnt (z. B. "A-01: ..."). Nur die Dateien des Auftrags ändern, STATUS.md/LOG.md pflegt der Orchestrator. Rückfragen an den Orchestrator (Koordinator), nicht an Justus. Der Orchestrator merged.
> **Why:** Justus will, dass das Projekt ohne Rückfragen an ihn läuft (testweise).
> **How to apply:** Vor jeder Arbeit CLAUDE.md und PROTOKOLL.md von origin/main neu lesen, weil Justus Regeln ändern kann.

Ich habe nichts ins Gedächtnis geschrieben.

## 2. Was ich gelesen habe

1. `CLAUDE.md` (lokaler Klon von main, beim Start eingeblendet).
2. `PROTOKOLL.md` auf `origin/main`: Abschnitt 5 (Zeilen 246 bis 300). Um den Abschnitt zu finden, habe ich die Liste der Überschriften ausgegeben. Dabei habe ich die Titel aller Abschnitte gesehen, aber keinen Text außerhalb von Abschnitt 5 gelesen.
3. `lean/MatMulRank/Challenge327.lean` mit `git show f1b1fab076b81833b230eee59a2d360adf66a879:…`, nach `git fetch origin stufe6`.
4. Das Log des Jobs 141285084416 über das GitHub-MCP, nämlich die letzten 1100 Zeilen. Ich habe darin nach `Challenge327`, `sorry` und den Schrittgrenzen gesucht und die Zeilen 160 bis 240 sowie den Schluss gelesen.
5. Mathlib-Definitionen habe ich aus meiner Kenntnis herangezogen. Nachschlagen im Quelltext war mangels Lean-Umgebung nicht möglich.

**Bau:** Lokal war er nicht möglich. Gesperrt sind `releases.lean-lang.org` (Proxy 403) und `lakecache.blob.core.windows.net` (Proxy 403, also kein Mathlib-Cache). Erreichbar war nur das Toolchain-Archiv auf github.com. Mathlib aus den Quellen zu bauen, sprengt einen Rechenblock von 30 Minuten. Auch der direkte Log-Download von `productionresultssa8.blob.core.windows.net` ist gesperrt (403). Deshalb gibt es von mir kein eigenes `#check`.

Belege aus dem Job (Toolchain `leanprover/lean4:v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`):
```
commit: f1b1fab076b81833b230eee59a2d360adf66a879
Build completed successfully (4275 jobs).
SORRY: 1 declaration(s) with 'declaration uses sorry' in the build log
  lean/MatMulRank/Challenge327.lean:95
SORRY: 1 'sorry' token(s) in the sources outside comments
  lean/MatMulRank/Challenge327.lean:96
##[warning]declaration uses sorry: lean/MatMulRank/Challenge327.lean:95
```
Zeile 95 der Datei ist `theorem rank_three_two_seven_eq_35 (K : Type u) [Field K] : tensorRank K 3 2 7 = 35 := by`. Die Datei wurde also elaboriert, und der Satz hat diesen Typ. Das `sorry` in Zeile 96 ist das vorgesehene Loch.

## 3. Die Punkte im Einzelnen

**Format (n, l, m).** `BilinearAlgorithm K n l m r` nimmt `A : Matrix (Fin n) (Fin l) K` und `B : Matrix (Fin l) (Fin m) K`, und es gilt `A * B : Matrix (Fin n) (Fin m) K`. Mit `tensorRank K 3 2 7` ist n = 3, l = 2 und m = 7. Gemeint ist also eine 3×2-Matrix mal eine 2×7-Matrix, wie in der Aussage verlangt, und das ist ⟨3,2,7⟩ in der üblichen Schreibweise ⟨n,l,m⟩. Nebenbei: Der Rang ist unter Vertauschung des Formats invariant. Ein Vertauschungsfehler hätte die Zahl also ohnehin nicht geändert, es liegt aber keiner vor.

**Körper.** Der Satz lautet `(K : Type u) [Field K]`. Es gibt keine weitere Typklassen-Annahme, also nichts über Charakteristik, Endlichkeit, algebraische Abgeschlossenheit oder `DecidableEq` und kein `Fintype K`. Der Satz ist universumspolymorph (`universe u`, im zweiten Namensraumblock neu deklariert, was zulässig ist), gilt also für Körper in jedem Universum. Der Wert ist eine natürliche Zahl, und `Nonempty` liegt in `Prop`. Damit gibt es kein Universumsproblem. Alle übrigen Instanzen sind die kanonischen, die Mathlib aus `[Field K]` ableitet: `Module K (Matrix …)` über die Pi-Struktur, `Fintype (Fin l)` für das Matrixprodukt und das skalare `•` auf Matrizen.

**Zahl.** `= 35` ist ein Literal in ℕ, und die Aussage ist eine Gleichheit, keine bloße Schranke.

**`BilinearAlgorithm`.** Die Struktur verlangt r K-lineare Formen `alpha k` auf den n×l-Matrizen (`→ₗ[K] K`, also linear über K selbst und nicht über einem Erweiterungskörper), r K-lineare Formen `beta k` auf den l×m-Matrizen und r Matrizen `coeff k` über K, und es soll für alle A und B gelten: `A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k`. Das ist genau eine Zerlegung des Matrixmultiplikationstensors in r Tensoren vom Rang 1, denn zwei bilineare Abbildungen sind genau dann gleich, wenn ihre Tensoren gleich sind. Gleichwertig ist ein bilineares nichtkommutatives Verfahren mit r Multiplikationen: Jedes Produkt verknüpft eine Linearform nur in den Einträgen von A mit einer Linearform nur in den Einträgen von B.
- *Nicht zu schwach:* Die Formen sind linear und nicht bloß affin oder beliebige Funktionen. Gemischte Formen in A und B, wie sie kommutative oder quadratische Verfahren erlauben, sind ausgeschlossen. Die Koeffizienten liegen in K.
- *Nicht zu stark:* Es gibt keine Zusatzbedingung wie Faktoren ungleich null, Ganzzahligkeit oder Symmetrie.
- *Fall r = 0:* `Fin 0` macht die Summe leer, also 0, und verlangt `A * B = 0` für alle A und B. Für 3×2 mal 2×7 ist das falsch (etwa A = E₁₁, B = E₁₁). Die Länge 0 liegt also nicht in der Menge, und es entsteht kein Sonderfall. Andere `Fin 0`-Fälle treten nicht auf, weil 3, 2 und 7 positiv sind.

**`tensorRank` und Konventionen.** Definiert ist `tensorRank K n l m = sInf {r | Nonempty (BilinearAlgorithm K n l m r)}`, das Infimum auf ℕ (`Nat.instInfSet`). Für eine nichtleere Menge ist das ihr kleinstes Element, für die leere Menge 0. Aus `sInf S = 35` folgt deshalb, dass S nicht leer ist, denn sonst wäre der Wert 0. Also gilt 35 ∈ S, und kein r < 35 liegt in S. Umgekehrt folgt `sInf S = 35` aus diesen beiden Tatsachen. Die Lean-Aussage bedeutet also genau: Es gibt ein Verfahren der Länge 35, und es gibt keines der Länge 34 oder weniger. Die Konvention `sInf ∅ = 0` kann die Aussage nicht leer machen, sie würde sie falsch machen. Das stimmt mit dem Kommentar überein. Die Menge ist auch wirklich nicht leer, denn das Schulverfahren mit n·l·m = 42 Produkten gehört dazu.
- *Instanzen:* `A * B` ist Mathlibs Matrixprodukt (`HMul` auf `Matrix` mit `Fintype` des mittleren Index), nicht das Hadamard-Produkt, das in Mathlib `⊙` heißt. `alpha k A * beta k B` ist die Multiplikation in K. `∑ k : Fin r` läuft über `Finset.univ`.
- Die Modul-Syntax (`module`, `public import`, `@[expose] public section`) ändert die Bedeutung nicht. `@[expose]` macht die Definitionsrümpfe sichtbar. `noncomputable` ist für `sInf` erwartbar, und `open scoped BigOperators` wirkt nicht.

**Kommentare gegen Lean-Text.**
- Die Kopfzeile „for every field K (no assumption on the characteristic, finiteness or algebraic closedness), R_K(⟨3,2,7⟩) = 35“ stimmt.
- „In words: … can be multiplied … with 35 multiplications, but not by one with 34 or fewer“ stimmt nach der Überlegung zu `sInf` oben.
- Die Docstrings von `BilinearAlgorithm`, `tensorRank` und dem Satz stimmen mit dem Code überein, auch „schoolbook algorithm has length n * l * m“.
- Die Bemerkung zu `sInf ∅ = 0` stimmt.
- Die Arithmetik zu Hopcroft und Kerr stimmt: ⌈(63 + 7)/2⌉ = 35. Die Literaturzuschreibung ist nur Kommentar und nicht Teil der Lean-Aussage, ich habe sie nicht nachgeprüft.
- *Nicht prüfbar innerhalb der Positivliste:* die Angabe, der Block der gemeinsamen Definitionen sei „character for character“ derselbe wie in `MatMulRank/Challenge.lean` (und laut Markierung in `MatMulRank/Definitionen.lean`), und die Angabe „in the format of the Palomar registry“. Beides berührt die Aussage dieser Datei nicht, weil die Definitionen hier vollständig im Text stehen.

## 4. Urteil

Die Lean-Aussage ist die genannte Aussage.

## 5. Offengelegte Spuren

- **Eingeblendete Einzeleinträge, siehe 1b.** Vor allem `lean-upper-3x2x6.md` nennt eine Zusage zu 3×2×6 (≤ 30) samt PR #24 und Technik. `aussagen-abgleich-n3.md` trägt im Namen den Hinweis auf frühere Aussagen-Abgleiche, enthält aber kein Urteil.
- **Actions-Log:** Der Axiom-Bericht im Job listet zahlreiche Satznamen mit Kurzbeschreibungen, darunter „Upper bound <3,2,7> <= 35, explicit algorithm B-020 (Upper3x2x7.lean)“, „S4-07-D <3,2,7>, length 34: setting of S4-07-C with (INJ5) is impossible (S4BedingterAusschluss.lean)“, „Rank <4,2,4> = 26, every field (Gleich444.lean)“ und „Palomar Solution: Challenge tensorRank = project tensorRank (MatMulRank/Solution.lean)“, außerdem die Importliste aller `YangBounds`-Module. Der Sorry-Bericht nennt ein „INTENDED“-Loch in `MatMulRank/Challenge.lean:94–95`. Das sind Bauausgaben, keine Prüfurteile zu dieser Aussage, und ich habe darauf nicht aufgebaut.
- **Verzeichnisliste:** Ein `ls lean/` hat mir die Namen `Axioms.lean, MatMulRank, NACHBAU.md, README.md, YangBounds, YangBounds.lean, Zweitlauf, comparator.json, formalization.yaml, lake-manifest.json` gezeigt. Gelesen habe ich keine dieser Dateien.
- **Zweige:** `git branch -a` zeigte `main` und nach dem Fetch `stufe6`. Die Git-Historie habe ich nicht angesehen.
- **Inhalt aus CLAUDE.md:** Die Datei beschreibt Stufe 6 als Formalisierung der unteren Schranke 35 für 3×2×7. Damit kannte ich die Zahl, um die es geht. Ein Urteil über diese Aussage habe ich nicht gesehen.
- `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`, `lean/prosa/`, die übrigen Lean-Dateien und die Pull Requests habe ich nicht gelesen.

Ich habe keine Subagenten vergeben, kein Fremdmodell befragt, keine Datei im Repo angelegt und keinen Status gesetzt.
