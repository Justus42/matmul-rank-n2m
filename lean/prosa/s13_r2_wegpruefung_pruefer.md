# S13-R2-B: Wegprüfung der Datei `lean/prosa/s13_steigung_weg.md`

Prüfer-Bericht zu Auftrag S13-R2-B. Gegenstand ist `lean/prosa/s13_steigung_weg.md` auf `stufe13` beim Merge `a5bb874`. Die Datei ist bis zum Stand `ddfa791` von `stufe13`, auf dem gelesen wurde, unverändert (`git diff a5bb874 ddfa791 -- lean/prosa/s13_steigung_weg.md` ist leer). Die einzige Frage lautet: An welcher Stelle folgt ein Schritt nicht? Dieser Bericht setzt keinen Status.

## 1. Eingeblendete Einträge aus dem Projektgedächtnis

Mir waren beim Start zwei Gedächtnistexte eingeblendet. Ich gebe sie wörtlich wieder.

**(a) Der Index `MEMORY.md` des Projektgedächtnisses, ganz:**

```text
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

**(b) Nach dem ersten Befehl als „möglicherweise relevant“ eingeblendet, der Einzeleintrag `/channel_private/lean-yang-bounds.md`:**

```text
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

Keiner der beiden Texte enthält ein Urteil über die Wegdatei oder über einen ihrer Schritte. Eintrag (a) sagt, dass in Stufe 13 eine Anfrage an ein Fremdmodell zur Wegprüfung vorgesehen ist. Ein Ergebnis dieser Anfrage habe ich nicht gesehen. Ich habe keinen Gedächtniseintrag geschrieben.

## 2. Was ich gelesen habe und was nicht

Gelesen: Abschnitt 5 von `PROTOKOLL.md` auf `main`, `CLAUDE.md` (beim Start eingeblendet), die Wegdatei ganz und zum Nachschlagen Ausschnitte aus diesen Lean-Dateien auf `stufe13`: `lean/MatMulRank/ChallengeSlope40283.lean`, `lean/MatMulRank/SolutionSlope40283.lean`, `lean/YangBounds/SlopeKappa.lean`, `lean/YangBounds/SlopeQuadratic.lean`, `lean/YangBounds/SlopeBrentFixed.lean`, `lean/YangBounds/SlopeBrentMoving.lean`, `lean/YangBounds/SlopeTwentyOne.lean`, `lean/YangBounds/SlopeRestProfiles.lean`, `lean/YangBounds/SlopeDimensions.lean`, `lean/YangBounds/SlopeErrorSpace.lean`. Außerdem habe ich mit `grep` geprüft, dass jeder in der Wegdatei genannte Lean-Name als Deklaration unter `lean/YangBounds/` oder `lean/MatMulRank/` vorkommt. Alle genannten Deklarationsnamen kommen vor. Die nicht gefundenen Einträge der Suche sind Commit-Kennungen, Datei- und Namensraumnamen, `RatFunc` aus Mathlib und die Variable `hTwo`.

Nicht gelesen: nichts unter `erkundung/`, keine der in der Wegdatei, Abschnitt 5 und 6, genannten Quellen, nicht `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/` und keinen anderen Bericht unter `lean/prosa/`.

Offengelegte Spuren: Die Wegdatei selbst nennt in Abschnitt 5 Gegenlesungen anderer Leser (`chatgpt-gegenlesung-r43.md`, `claudecode-606-char2.md`) und deren Abweichungen von Lean. Ein Urteil über die Wegdatei steht dort nicht. Beim Abruf des Zweigs habe ich die Commit-Betreffe von `stufe13` gesehen, darunter „S13-R1-A: Bericht zur Portierung der Kette 402/83“ und die Liste der Dateien in `lean/prosa/` mit `s13_r1_portierung_bericht.md`. Den Bericht habe ich nicht geöffnet. Der Auftrag nennt kein erwünschtes Ergebnis.

Ich habe keinen Lean-Build ausgeführt. Ob die Lean-Aussagen gelten, ist nicht Gegenstand dieses Berichts. Geprüft ist, ob jeder Prosa-Schritt aus den vorher genannten Aussagen folgt, wobei die Tatsachen G1 bis G19 aus Abschnitt 2 der Wegdatei vorausgesetzt sind.

## 3. Ergebnis

**Ich finde keine Stelle, an der ein Schritt nicht folgt.** Jeder Schritt 1a bis 12c folgt aus den genannten Voraussetzungen (G1 bis G19, Rang-Nullität) und den vorher gezeigten Schritten. Alle Rechnungen habe ich nachgerechnet. An vier Stellen ist eine Begründung knapper als nötig, der fehlende Teilschluss folgt aber unmittelbar aus den genannten Tatsachen. Sie stehen in Abschnitt 5 dieses Berichts und sind keine Lücken.

## 4. Nachrechnung je Schritt

Bezeichnungen wie in der Wegdatei. Die Brent-Gleichungen für ⟨3,2,m⟩ lauten mit W(v) = Σ_t v(t)C_t: W(a_ip_k) = W(b_iq_k) = E_{ik}, W(a_iq_k) = W(b_ip_k) = 0. Daraus ergeben sich G2 und G5, was ich zur Kontrolle nachvollzogen habe.

**Schritt 1.** 1a: Kette G13, G15, G14, G16, folgt. 1b: Mit T = ((1, z), (0, 1)) ist (e_{i0}T) die Matrix mit Zeile i gleich (1, z), also α′(e_{i0}) = A_i + zB_i, und α′(e_{i1}) = B_i. T^{-1}e_{0k} = e_{0k} und T^{-1}e_{1k} = e_{1k} − z·e_{0k}, also p′ = p und q′ = q − zp. Unter (SC) ist A_0(z)(t) = 1 + zB_0(t) ≠ 0. Folgt. 1c: A_0(z)²c_i^M = A_0(z)B_i − A_i(z)B_0 = A_0B_i − A_iB_0, denn die z-Glieder heben sich weg. Die Gleichung gilt also in beiden Lesarten der Formel. Folgt.

**Schritt 2.** 2a ist die übliche Quotientenregel. 2b: Die Verschiebung z ↦ z + ε ist auf k[z] ein Ringhomomorphismus nach F[[ε]], Nenner gehen auf Einheiten. Die Koeffizientenregeln für D_1, D_2 folgen aus der Multiplikativität. D_2(1) = 0 und D_2(c) = 0 für c ∈ k, D_1(z) = 1, D_2(z) = 0. Folgt.

**Schritt 3.** 3a: u_B(j) = Σ_i (a_iπ(j_i) − b_ij_i) ∈ K′ und w_B(j) ∈ K′ nach G5. Weiter ist b_0u_B − w_B = Σ_i(−c_iπ(j_i) − b_0b_ij_i), und Σ_i c_ib_0j_i = Σ_i b_ib_0j_i − b_0²·syz(j) = Σ_i b_ib_0j_i. Das ergibt die G-Formel. Auf Y gilt c_0 = c_1 = c_2 = 0. Folgt.
3b: syz(j(h)) = 0, und Θ(j(h)) = c_λh lässt sich direkt ausrechnen. u_B(j(h)) = −u_λ(h) und w_B(j(h)) = −w_λ(h), dabei wird λ_0b_1 + λ_1b_2 = c_λ + a_λb_0 benutzt. G(F_λ(h)) = c_λ(π(h) + b_0h) wegen c_0 = 0. Folgt.
3c bis 3e: nachgerechnet, folgt. In 3d ist (c_λh)|_Ω = c_λh nach G10.
3f: Die erste Komponente −a_1h_1 − a_2h_2 liegt in J (3c), syz = 0, Θ = c_1h_1 + c_2h_2. Dann Z ∩ K′ = 0 und Θ injektiv (G6). Folgt.
3g: (i) ist Rang-Nullität von ψ auf V₀ mit ψ(V₀) ⊆ ψ(H). (ii) Beide Richtungen der Kernbeschreibung habe ich nachgeprüft: c_λ verschwindet außerhalb Ω, (π(h) + b_0h) verschwindet auf Ω, also ist das Produkt null. Folgt.

**Schritt 4.** 4a: D_1(A_i(z)) = B_i und D_1(Q(H)) = Q(Ḣ) − p(H), daraus D_1V(ξ) = F₁(ξ) + V(ξ̇). F₁(ξ) = A_0(z)·Σ(b_ij_i − a_iπ(j_i)) = −A_0(z)u_B(j). Weil A_0(z) punktweise nicht null ist, folgt u_B(j) = Σ a_iQ(ξ̇_i) ∈ S. Folgt.
4b: D_2(A_i(z)) = 0. D_2(Q(H)) = Q(D_2H) − p(D_1H), wegen D_2(zH_k) = D_1H_k + zD_2H_k. Die Summe der D_2-Leibnizterme ist V(ξ″) + F₁(ξ′) − Σ B_ip(ξ_i), nachgerechnet. Aus u_B(j) = 0 folgt V(ξ′) = 0, also j′ ∈ J³₀, und F₁(ξ′) = −A_0(z)u_B(j′). Daraus w_B(j) = Σ a_iQ(ξ″_i) − u_B(j′) ∈ S. Die Aussage w_B(j) ∈ U folgt aus 3a mit u_B = 0 und Y = Komplement von Ω (G10). Folgt.
4c: über 3b, folgt.

**Schritt 5.** 5a folgt. 5b: Mit k′ = r − 3m und dim S = 3m − ρ ist v + g + 2d + 2e + h* = 5k′ − 9m = 5r − 24m. Für DIM2 sind auf der rechten Seite die Koeffizienten von k′, m, ρ, ℓ, n alle null und der von s ist 5. Beides ist nachgerechnet und folgt. 5c folgt (e ≥ 0 ist G8 umgeschrieben, h* ≥ 0 ist 3n ≤ ρ + s).

**Schritt 6.** 6a: Für w mit Zeilen y_i von W(w) ist W(Θ(j)) = Σ y_{ik}W(b_iq_k) = W(w), also w − Θ(j) ∈ K′. Θ(j) − b_0Ξ(w) = Σ c_ij_i, und c_ij ∈ K″ nach G6, denn a_ib_0 − a_0b_i = −c_i. Es gelten ker Ξ = K′ ⊕ Z und Ξ(K″) = S ∩ L₀. Folgt (siehe Abschnitt 5, Anmerkung 1).
6b folgt.
6c: Die erste Schranke folgt aus G4 und G7. Für die zweite gilt a_λc_i − c_λa_i = Σ_l λ_l(a_lb_i − a_ib_l), eine Kombination der Minoren aus G6 mit konstanten Koeffizienten. Für i = 0 ist es −c_λ, ebenfalls eine solche Kombination. Die dritte Schranke folgt mit dem Komplement G. Für die vierte siehe Abschnitt 5, Anmerkung 2. Folgt.
6d: c_λπ(h) ∈ K″ wegen c_iπ(h) = b_iπ(h) − a_i(b_0π(h)), mit G5 und G4. Folgt.
6e folgt.
6f: X = u_λ(H_λ) ⊆ S, P(b_0X) ⊆ P(c_λK′) nach 6d, dann 6b mit C = P(c_λK′) und 6c. Folgt.
6g: X_λ ⊇ u_λ(H_λ) und X_λ ⊇ W_λ. Die Y-Einschränkung hat auf X_λ einen Rang von mindestens ν, und ihr Kern auf X_λ enthält W_λ. Folgt.
6h: Rang-Nullität der ersten Projektion auf dem Bild von F_λ, mit Kern w_λ(ker u_λ). Folgt.

**Schritt 7.** 7a entspricht `GoodDirection` (`YB/SlopeQuadratic.lean`, Zeile 580): (i) c_λ ≠ 0 auf Ω, (ii) R(e_i) ≤ R(λ), (iii) Y-Rang von u_{e_i} auf H ≤ Y-Rang von u_λ auf H.
7b: Für ω ∈ Ω sind c_1(ω), c_2(ω) nicht beide null (G10), also gibt es höchstens ein schlechtes t. u_{(1,t)} = u_{e_1} + t·u_{e_2} auf H, weil u_λ linear in λ ist. Minorenargument: Ein von null verschiedener Minor von f, und ebenso von g, gibt ein von null verschiedenes Polynom in t, dessen konstanter Koeffizient beziehungsweise Leitkoeffizient nicht null ist. Endlich viele Ausnahmen, k ist unendlich. Folgt.
7c: Die Y-Ränge auf T und V₀ sind höchstens die auf H. Nach (iii) sind diese höchstens der Y-Rang von u_λ auf H, und der ist höchstens ν(λ), denn u_λ auf H ist die Einschränkung von u_λ auf H_λ. Folgt.

**Schritt 8.** B + R = rk F_λ|_H ≤ rk F_λ = ε + σ ≤ (g + 2d) + (g + 2d − ν). Die Voraussetzungen von 3g(ii), 6f, 6g und 6h liegen vor. Folgt.

**Schritt 9.** κ ist die Dimension von (ψ(H) + C_T)/C_T. Nach 3e liegt c_ih für h ∈ T in ψ(H) + u_i(T)|_Ω, denn a_ih ∈ H für h ∈ V₀. Folgt.

**Schritt 10.** ρ ist wohldefiniert, weil 3f die Injektivität auf T × T gibt. Die sieben Abbildungen haben die angegebenen Rangschranken: C1 bis C3 über κ (V₀ ⊆ H, a_ih ∈ H), C4 bis C7 über 7c, C6 und C7 als Verkettung mit u_i|_Y auf T. Zu den Punkten 1 bis 4: Ausmultiplizieren ergibt c_1(x′ − a_1x + h) + c_2(y′ − a_1y) = u_1(h). Weil u_1(h)|_Y = 0 und Y das Komplement von Ω ist, gilt u_1(h)|_Ω = u_1(h) ∈ K′ (3c). Die Klammern liegen in H, also y′ = a_1y nach 3f. Weiter ψ(a_1y) = ψ(y′) = 0 wegen y′ ∈ T ⊆ E. Mit 3e und C6 folgt c_1y = u_1(y) ∈ K′, also y = 0 nach 3f mit (y, 0). Richtung 2 verläuft ebenso, mit (0, x). Dann ist ψ(h) = 0, also h ∈ T. Folgt.

**Schritt 11.** 11a: Aus s ≤ t + 3κ + 4ν und 3κ ≤ 3B + 3·dim EE − 6t folgt s ≤ 3B + 3·dim EE − 5t + 4ν. Mit −5t ≤ 5B − 5s folgt 6s ≤ 8B + 3·dim EE + 4ν ≤ 8B + 6R + 4ν, und mit 8B ≤ 16g + 32d − 8ν − 8R folgt 6s ≤ 16g + 32d − 4ν − 2R. Die Halbierung ist eine Division einer ganzzahligen Ungleichung durch 2 und unproblematisch. Folgt.
11b: Aus 3·DIM2 und 5·C8 folgt 9m ≤ 24x + 10g + 35d − 45e − 15h* − 10ν − 5R. Verdoppelt und mit 70d = 35x − 35v − 35g − 70e − 35h* ergibt sich genau die angegebene Ungleichung. Nachgerechnet, folgt.
11c: Es gilt v, g, e, h* ≥ 0 (5c) und ν, R ≥ 0. Daraus 18m ≤ 415r − 1992m, also 2010m ≤ 415r und, durch 5 geteilt, 402m ≤ 83r. Das gute λ = (1, t) mit t ∈ F = k(z) gibt es nach 7b, angewandt auf den unendlichen Körper F selbst. Das entspricht `slope_402_83_moving`, das `exists_good_direction M (k := F)` benutzt. Folgt.

**Schritt 12.** 12a: Aus r′ ≤ r folgt 83r′ ≤ 83r. Folgt. 12b und 12c folgen. Der Endsatz in `MR/ChallengeSlope40283.lean` (Rang als sInf über die Längen von Verfahren mit `A * B = ∑ (alpha k A * beta k B) • coeff k`) und `MR/SolutionSlope40283.lean` (`rw [tensorRank_eq_yangBounds]`, dann `YangBounds.lower_bound_slope_402_83`) entsprechen 12b und 12c.

## 5. Knappe Begründungen (keine Lücken)

1. **6a, „K′ ⊕ Z ⊆ K″“.** Die Inklusion Z ⊆ K″ wird nicht begründet. Sie folgt aus G6: Für j ∈ J³₀ gilt Θ(j) = c_1j_1 + c_2j_2, und c_ij_l ∈ K″ nach der Minorenaussage von G6 mit l = 0.
2. **6c, letzter Teil.** „P(c_λa_ip_k) liegt in P(a_λK″), weil b_ip_k ∈ K′ (G5)“ braucht zusätzlich G4. Ausgeschrieben: c_λa_ip_k = a_λc_ip_k − Σ_l λ_l(a_lb_i − a_ib_l)p_k. Es gilt c_ip_k = b_ip_k − a_i(b_0p_k) ∈ K′ + a_iK′ ⊆ K″ und (a_lb_i − a_ib_l)p_k = a_l(b_ip_k) − a_i(b_lp_k) ∈ K″, jeweils mit G5 und G4. Also P(c_λa_ip_k) = P(a_λ·c_ip_k) ∈ P(a_λK″).
3. **3b, Θ(j(h)) = c_λh.** Die Datei beruft sich auf G6. Die Gleichung ergibt sich auch direkt aus der Definition von Θ und c_λ, das ändert nichts.
4. **7b, Bezeichnung.** In 7b steht K für den Körper des Verfahrens M und k für den Körper der Parameter. Sonst steht K für den Körper des Endsatzes und k für K(w). Die Zuordnung in 11c (k := F, K := F) ist eindeutig und stimmt mit Lean überein.

## 6. Verbrauch

Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Build.
