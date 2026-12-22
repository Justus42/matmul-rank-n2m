Außerhalb der Stufen, ungeprüft, kein Status.

# S18-07: Red-Team-Lesung, Leser Claude Fable

Antwort auf den englischen „Text der Anfrage“ aus `erkundung/stufe18/s18-07-auftrag-redteam.md`. Zitate und Ersatztexte stehen englisch, weil die gelesenen Texte englisch sind. Die Schweregrade sind die der Anfrage: blocking, should fix, minor.

## 0. Offenlegung

- **Rolle.** Prüfer im Sinne von `CLAUDE.md` Regel 1, eine Claude-Code-Sitzung, laut Auftrag der Leser „Claude Fable“.
- **Gelesen.** `CLAUDE.md` (wurde der Sitzung eingeblendet), aus `PROTOKOLL.md` nur Abschnitt 5, die Auftragsdatei auf `main` und die fünf Dateien am Commit `3cd27a04f9de68ae5753d6f437bbe7e503349e3f` des Zweigs `redteam18-lesestand`. Um Abschnitt 5 zu finden, habe ich die Zeilen der Hauptüberschriften von `PROTOKOLL.md` gesehen (nur die Titel der Abschnitte 1 bis 11). Sonst habe ich keine Datei des Repos geöffnet. Für Zweig und Pull Request habe ich nur Dateinamen abgefragt (kein Verzeichnis `erkundung/stufe18/redteam/` auf `main`, keine Pull-Request-Vorlage).
- **Projektgedächtnis.** Mir wurde nichts aus einem Projektgedächtnis eingeblendet. Die Sitzung hat kein Gedächtnisverzeichnis.
- **Spuren früherer Urteile.** Die zu lesenden Dateien selbst nennen ein früheres Urteil zum Aussagen-Abgleich: `formalization.yaml` (`review.notes`, „STATEMENT CHECK … confirmed it“) und der Eintragstext (I.5, „Both confirmed it“). Ich habe das vor meiner Antwort auf Frage 2 gelesen; es ließ sich nicht vermeiden, weil es in den Dateien der Positivliste steht. Die Auftragsdatei nennt außerdem, dass Sol in S18-05 den Aussagen-Abgleich gelesen hat, ohne dessen Ergebnis. Ein erwünschtes Ergebnis dieser Lesung wurde mir nicht mitgeteilt.
- **Nähe zu den Autoren.** `formalization.yaml` führt „Claude Fable (Anthropic, claude-fable-5-2)“ als Mitwirkenden (Beweisentwurf der Reduktion auf Fall A, Gegenlesungen). Diese Sitzung hat davon keine Erinnerung und keinen Verlauf, gehört aber laut Auftrag zur selben Modellreihe. Das berührt Fund F1-01.
- **Werkzeuge.** Kein Lean-Build, kein Netz, keine Subagenten, keine Fremdmodelle. Gerechnet habe ich nur: SHA-256 und Zeilenzahl der Challenge-Datei, das Einlesen der YAML-Datei, die Länge von `project.description` und die Arithmetik der zitierten Schranken.
- **Wissen außerhalb der fünf Dateien.** An zwei Stellen (F3-01, F3-06) nenne ich eine Erinnerung an die Literatur. Sie ist dort als solche markiert und muss an der Quelle nachgesehen werden.

## 1. Was ich an den fünf Dateien nachgerechnet habe

Diese Punkte ergaben keinen Fund.

- Die Challenge-Datei am Lesestand hat 95 Zeilen und den SHA-256-Wert `138f0a641819f5a5d28b9e368e58586fff84a1773bf8c5bd49d6c905f8c8ca63`, wie in `review.notes` angegeben.
- Der Satz in `SolutionRankNine.lean` (Zeilen 45 und 46) ist zeichengleich mit dem Satz in `ChallengeRankNine.lean` (Zeilen 91 und 92), im selben Namensraum, mit derselben Universumsvariable.
- Der in `OVERVIEW.md` zitierte Beweis ist zeichengleich mit den Zeilen 47 bis 49 der Solution-Datei. Die Zeilenanker `#L91`, `#L45` und `#L78` treffen am Lesestand die genannten Stellen.
- Format und Reihenfolge: `tensorRank K 3 2 9` heißt nach der Definition `A : 3 × 2`, `B : 2 × 9`, Ergebnis `3 × 9`. Titel, YAML-Name, Übersicht und Eintragstext sagen dasselbe („3×2 by 2×9“).
- Körper: `(K : Type u) [Field K]`, keine weitere Annahme. „every field, with no condition on the characteristic“ deckt sich damit.
- Zahlen: ⌈(24·9 + 2)/5⌉ = 44. ⌈(3·3·9 + 9)/2⌉ = 45, allgemein 5m für ⟨3,2,m⟩ mit m ≥ 3. Bläsers Formel aus der YAML-Datei gibt 31, 38 und 38 für die zulässigen Orientierungen, also höchstens 38. ⌈7·9/2⌉ + 9 = 41. 35 + 6 = 41 und 40 + 3 = 43. 63·9/13 aufgerundet ist 44. Bei m = 16 geben 5m − ⌊m/16⌋ = 79 und ⌈(24·16 + 7)/5⌉ = 79. Bei m = 13, 14, 15 geben 5m − 1 und ⌈(24m + 7)/5⌉ beide 64, 69, 74. Die Zahl der Brent-Gleichungen ist 6·18·27 = 2916, 6·12·18 = 1296 und 6·6·9 = 324.
- `project.description` hat 7312 Zeichen und enthält außer „ä“ nur ASCII, wie der Kopfkommentar sagt.

## 2. Frage 1: Wo sagen Eintragstext, Übersicht oder Metadaten mehr oder anderes als der Lean-Satz?

Der Lean-Satz sagt genau: für jeden Körper `K` ist das Infimum der Längen bilinearer Algorithmen für ⟨3,2,9⟩ gleich 45. Titel, Zusammenfassung, I.2 und der Abschnitt „The statement“ der Übersicht geben das ohne Abweichung wieder. Die Funde betreffen Zusätze.

**F1-01. Offene Platzhalter und falscher dritter Leser in den Metadaten.** Schwere: blocking, solange der Platzhalter steht.
- Zitate (`formalization.yaml`): `- "TO FILL (red team: Gemini 4 Helium, Claude Fable, GPT Astra)"` und „RED TEAM. TO FILL after the red-team readings (Gemini 4 Helium, Claude Fable, GPT Astra).“
- Problem: Ein Platzhalter in `review.reviewers` und `review.notes` darf nicht eingereicht werden. Die Auftragsdatei nennt als dritten Leser GPT 6.2 Sol, nicht GPT Astra. Die Red-Team-Leser haben die importierten Beweise nicht gelesen und gehören deshalb nicht ohne Zusatz in eine Liste von „reviewers“. Zwei der drei Leser sind nicht unabhängig von den Mitwirkenden: Claude Fable steht als Mitwirkender am Beweisentwurf, Sol als Leser des Aussagen-Abgleichs und, laut YAML ohne Versionsangabe, als Modell hinter Lean-Beweisen.
- Ersatz: „RED TEAM. Three AI readers (Gemini 4 Helium, Claude Fable, GPT 6.2 Sol) read the statement file, the solution file, this metadata, the overview and the entry text, but not the imported proofs; Claude Fable and Sol also appear above as contributor and as statement checker. Their findings and the responses are in erkundung/stufe18/redteam/.“

**F1-02. Herkunft der Tabellen der oberen Schranke.** Schwere: should fix.
- Zitate: „The upper bound 45 is the classical construction of Hopcroft and Kerr (1971).“ (Zusammenfassung, ebenso `project.description`) und „Upper bound: Hopcroft and Kerr's decompositions of <3,2,6> with 30 products and of <3,2,3> with 15 products on disjoint column blocks“ (`project.description`).
- Problem: Dieselbe YAML-Datei sagt unter `sources`: „No file or table of that work is copied: following their construction, the 30 products were determined in this repository“. Nach I.4 wurde die Arbeit von 1971 nur als Verlags-Abstract gelesen. Die Zerlegungen sind also nach eigener Angabe nicht „Hopcroft and Kerr's decompositions“, sondern im Repo nach ihrer Konstruktion bestimmt. Außerdem ist eine Schranke keine Konstruktion.
- Ersatz: „The upper bound 45 comes from an algorithm with 45 products built after the construction of Hopcroft and Kerr (1971); its integer tables were computed in this repository, not copied from their paper.“

**F1-03. Aussagen in I.7, die über den Lean-Satz dieses Eintrags hinausgehen.** Schwere: should fix.
- Zitat: „It does for 3 ≤ m ≤ 9 (m = 7, 8 and 9 from this repository: PALOMAR-2026-11-29-000120, PALOMAR-2026-12-03-000032 and this entry) and fails over every field for every m ≥ 16 […] For 13 ≤ m ≤ 15 it fails over every field with at least three elements, where the same entry gives the ranks 64, 69 and 74. The cases 10 ≤ m ≤ 12 are open.“ (ebenso `project.description`, OPEN QUESTIONS)
- Problem: (a) Für m = 3 bis 6 fehlt die Quelle. Aus den im Text genannten Schranken folgt der Wert (Yang gibt 15, 20, 25, 30, Hopcroft und Kerr geben 5m), aber der Text sagt es nicht. (b) Für m = 13 bis 15 über dem Körper mit zwei Elementen sagt der Text nichts; die Liste der offenen Fälle nennt nur 10 bis 12. (c) Alles außer m = 9 stammt aus anderen Einträgen und ist aus den fünf Dateien nicht abgleichbar; der Text stellt es ohne diesen Hinweis als Tatsache hin.
- Ersatz: „By Yang's bound and the Hopcroft–Kerr construction it does for 3 ≤ m ≤ 6, and by registry entries of this repository for m = 7, 8 and 9; by PALOMAR-2026-12-16-000056 it fails for every m ≥ 16 over every field and for 13 ≤ m ≤ 15 over every field with at least three elements. Open are 10 ≤ m ≤ 12 over every field and 13 ≤ m ≤ 15 over F₂.“ (Den letzten Halbsatz nur, wenn der Fall über F₂ wirklich offen ist; sonst die Quelle nennen.)

**F1-04. Aussagen-Abgleich ohne den Hinweis auf gleiche Modelle.** Schwere: should fix.
- Zitat (I.5): „Two AI readers compared the Lean statement with its intended meaning, independently and without the project history: a fresh Claude Code session in a reviewer role (Claude Opus 5.5) and GPT 6.2 Sol (OpenAI). Both confirmed it.“
- Problem: `review.notes` ergänzt: „The Claude Code reviewer is the same model as the authoring sessions of most Lean files“. Im Eintragstext fehlt das. Für Sol fehlt der Hinweis überall, obwohl die YAML-Datei sagt, das Projektlogbuch nenne „Sol, without version“ als Codex-Modell hinter den Lean-Beweisen für 2 ≠ 0 und für die obere Schranke.
- Ersatz (anfügen): „Both readers share a model name with authoring sessions: Claude Opus 5.5 wrote most Lean files, and the project log names Sol, without version, as the Codex model behind the Lean proofs for 2 ≠ 0 and for the upper bound. Both read in fresh sessions without the project history.“

**F1-05. Yangs Schranke ist im Repo formalisiert, der Eintragstext sagt es nicht.** Schwere: should fix (Unterbehauptung mit Folgen für das Verständnis).
- Zitat (I.3): „Yang's bound then gives at least 44 products, so a shorter algorithm has exactly 44.“
- Problem: Wer nur den Eintragstext liest, kann meinen, der Lean-Beweis setze den Satz eines Preprints voraus. Nach der YAML-Datei („Yang's normalisation and lemmas are formalised in this repository“) und der Übersicht (`YangN3.yang_theorem_one_proof`) ist er im Lean-Baum enthalten. Aus den fünf Dateien kann ich das nicht selbst abgleichen.
- Ersatz: „Yang's bound, which is formalized in this repository (`YangN3.yang_theorem_one_proof` in `lean/YangBounds/YangN3.lean`) and not assumed, then gives at least 44 products, so a shorter algorithm has exactly 44.“

**F1-06. „one-line overview“.** Schwere: minor.
- Zitat (I.2, ebenso `project.description`): „A one-line overview with a link to the proof and the lemmas that carry it is in `lean/palomarRankNine/OVERVIEW.md`.“
- Problem: Die Übersicht hat 61 Zeilen, eine Tabelle und sechs erläuternde Absätze.
- Ersatz: „An overview of the statement, with links to the proof and to the lemmas that carry it, is in `lean/palomarRankNine/OVERVIEW.md`.“

**F1-07. Aufzählung der Systeme, die „produced“ haben.** Schwere: minor.
- Zitat (I.6, ebenso `project.description`): „The mathematical arguments and all Lean proofs of this entry were produced by AI systems: Claude (Opus 5.5 in Claude Code; Fable 5.2), OpenAI ChatGPT (exact model version not verified), GPT 6.2 Astra and GPT Sol (OpenAI, in Codex) and Gemini 4 Neon.“
- Problem: Nach den Stichpunkten darunter und nach `sources[0].contributors` hat Gemini 4 Neon nur gegengelesen und GPT 6.2 Astra nur einen Lean-Plan geschrieben. „GPT Sol (OpenAI, in Codex)“ klingt sicherer als die YAML-Angabe „the research log names the model Sol, without version“.
- Ersatz: „The mathematical arguments and all Lean proofs of this entry were produced by AI systems: Claude (Opus 5.5 in Claude Code; Fable 5.2), OpenAI ChatGPT (exact model version not verified) and OpenAI Codex (the project log names the model Sol, without version), with a Lean plan by GPT 6.2 Astra. Gemini 4 Neon and Claude Fable 5.2 cross-read the rigidity argument.“

**F1-08. „fifteen steps“ gegen „fifteen packages“.** Schwere: minor.
- Zitate: „formalized in fifteen steps:“ (I.3) mit fünf Stichpunkten; „of the exclusion of case A in characteristic 2 in fifteen steps (paket-a9-a to paket-a9-o) and of the combination“ (`contributors`); „the fifteen packages that exclude case A in characteristic 2 and combine the cases (paket-a9-a to paket-a9-o)“ (`automation`).
- Problem: Nach Übersicht und Solution-Datei liegt die Zusammenführung `rank_3_2_9_all` in `RankNineAllO.lean`, also im fünfzehnten Paket. Einmal zählen die fünfzehn den Ausschluss allein, einmal Ausschluss und Zusammenführung. Der Leser kann fünfzehn Schritte nicht auf fünf Stichpunkte abbilden.
- Ersatz: „…by a rigidity argument (`YangBounds.noCaseA_charTwo`), formalized in fifteen Lean packages, the last of which also contains the combination of the two cases. The five items below group them:“

**F1-09. „Independent replay“.** Schwere: minor.
- Zitat (I.5): „**Independent replay.** `leanchecker`, the kernel replay tool shipped with the Lean toolchain, replays all 293 modules of the Lean project, with `--fresh` on the solution module.“
- Problem: Ein Werkzeug aus derselben Toolchain ist nach der eigenen Beschreibung keine unabhängige Implementierung. Die unabhängige ist nach dem Text NanoDa im Comparator. Was `leanchecker` genau tut, ist aus den fünf Dateien nicht abgleichbar.
- Ersatz: „**Kernel replay.** `leanchecker`, the replay tool shipped with the Lean toolchain, replays all 293 modules of the Lean project, with `--fresh` on the solution module; the independent kernel used for this entry is NanoDa (Comparator).“

**F1-10. Andere Orientierungen.** Schwere: minor.
- Zitat (I.1): „Tensor rank is invariant under permuting the three dimensions of the format, so the result also gives R_K(⟨2,3,9⟩) = R_K(⟨9,2,3⟩) = 45 and the other orientations. These standard facts are not part of the registered statement.“
- Problem: Das geht über den Lean-Satz hinaus. Der Vorbehalt steht da, aber nicht, ob die Symmetrie irgendwo im Repo formalisiert ist.
- Ersatz: „By the standard symmetry of tensor rank under permutations of the format, which is not formalized in this entry, the same value holds for ⟨2,3,9⟩, ⟨9,2,3⟩ and the other orientations. Only ⟨3,2,9⟩ is registered.“

**F1-11. „are not used“ beschreibt den Geltungsbereich als Methode.** Schwere: minor.
- Zitat (I.1, ebenso `project.description`): „Border rank, symmetric rank and non-bilinear algorithms are not used.“
- Problem: Gemeint ist, worüber der Satz nichts sagt (so die Challenge-Datei: „not border rank, not symmetric rank and not commutative algorithms“). „Not used“ liest sich als Aussage über den Beweis.
- Ersatz: „The statement says nothing about border rank, symmetric rank or non-bilinear (for example commutative) algorithms.“

**F1-12. Buchstaben.** Schwere: minor.
- Zitate: „R_K(⟨n,p,m⟩)“ und „`MatMulRank.tensorRank K n p m`“ (I.1) gegen „R(⟨p,2,n⟩) ≤ ⌈(3pn + max(p,n))/2⌉, which is 45 at (p,n) = (3,9)“ (I.4).
- Problem: `p` ist erst die innere, dann eine äußere Dimension, und `n` wechselt die Seite. Die Lean-Datei schreibt `n l m`. In der Übersicht steht `n = 3` zusätzlich als Profilparameter.
- Ersatz: „Hopcroft and Kerr (SIAM J. Appl. Math. 20, 1971) give R(⟨a,2,b⟩) ≤ ⌈(3ab + max(a,b))/2⌉, which is 45 at (a,b) = (3,9); they conjecture optimality.“

**F1-13. Vorgriff auf den Einreichungs-Commit in der Übersicht.** Schwere: minor.
- Zitat (`OVERVIEW.md`): „Later commits of task S18-06 change only `formalization.yaml`, this overview and reports under `lean/prosa/`, no `.lean` file, so the links and line numbers also hold at the submission commit.“
- Problem: Der Einreichungs-Commit existiert noch nicht, und nach dieser Runde folgen Commits, die nicht zu S18-06 gehören. Der Satz sagt etwas über die Zukunft. Am Lesestand treffen die drei Anker, die ich abgleichen konnte.
- Ersatz: „The `.lean` files are to be compared with this commit before submission; if they are unchanged, the links and line numbers also hold at the submission commit.“

**F1-14. Mögliches Versehen in der Übersicht.** Schwere: minor, aus den fünf Dateien nicht entscheidbar.
- Zitat (`OVERVIEW.md`): „constructs a diagonal witness (this step uses `(2 : RatFunc k) = 0`)“
- Problem: `noCaseA_charTwo` ist für einen Körper `k` der Charakteristik 2 formuliert. Wird es wie in „Combination“ auf `RatFunc K` angewandt, hieße `RatFunc k` der Körper `RatFunc (RatFunc K)`. Entweder geht das Argument tatsächlich noch einmal zu rationalen Funktionen über, dann sollte das dastehen, oder gemeint ist `(2 : k) = 0`.
- Ersatz: „constructs a diagonal witness (this step uses that `k` has characteristic 2)“

**F1-15. Verweis ohne Pfad und „adds one“.** Schwere: minor.
- Zitate (`formalization.yaml`): „Details are in the entry text, section I.3.“ und „The compared theorem adds one.“
- Problem: Wer `project.description` im Register liest, weiß nicht, wo „the entry text“ liegt. Der verglichene Satz ist eine Gleichheit; nur seine untere Hälfte liegt bei m = 9 um eins über Yangs Schranke.
- Ersatz: „Details are in section I.3 of erkundung/stufe18/eintragstext-a9-fassung2.md in the repository.“ und „At m = 9 the lower-bound half of the compared theorem exceeds this bound by one.“

## 3. Frage 2: Ist der Lean-Satz leer, trivial wahr oder leicht anders zu lesen?

**Leer oder trivial: kein Fund.** Begründung aus der Challenge-Datei:

- `BilinearAlgorithm K n l m r` verlangt `K`-lineare Formen `alpha k`, `beta k` und feste Matrizen `coeff k` mit `A * B = ∑ k, (alpha k A * beta k B) • coeff k` für alle `A`, `B`. Das ist genau eine Zerlegung des Matrixmultiplikationstensors in `r` Tensoren vom Rang eins. Die Linearität steht im Typ `→ₗ[K]`; wären `alpha`, `beta` beliebige Funktionen, wäre der Begriff wertlos, das ist hier nicht so.
- `tensorRank` ist `sInf` einer Menge natürlicher Zahlen. Aus `sInf S = 45` folgt in ℕ, dass `S` nicht leer ist (sonst wäre der Wert 0), dass 45 in `S` liegt und dass kein kleineres Element in `S` liegt. Der Satz sagt also beides: Es gibt einen Algorithmus der Länge 45, und es gibt keinen kürzeren. Die Konvention `sInf ∅ = 0` kann ihn nicht wahr machen.
- Die Annahme ist nur `[Field K]`; ein Körper ist nicht trivial. Es gibt keine versteckte Hypothese, keine Instanz-Annahme und keinen Existenzquantor, der die Aussage entleeren könnte.
- Ich habe nicht gebaut. Dass die Datei elaboriert und dass `A * B` das Matrixprodukt von Mathlib ist, entnehme ich dem Quelltext und den in der YAML-Datei genannten Läufen.

**Anders lesbar: drei Hinweise, kein Änderungsbedarf an den Lean-Dateien.**

**F2-01. Die Solution-Datei spricht über die Definitionen einer anderen Datei.** Schwere: minor (Hinweis).
- Zitat (`SolutionRankNine.lean`): „The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from `MatMulRank/Definitions.lean`, whose block of shared definitions is character for character the block of `MatMulRank/ChallengeRankNine.lean`.“
- Problem: Dass der in der Solution gezeigte Satz derselbe ist wie der der Challenge, hängt an dieser Gleichheit und am Comparator. `MatMulRank/Definitions.lean` gehört nicht zu den fünf Dateien; ich kann es nicht abgleichen. Der Kommentar in Zeile 51 der Challenge nennt als gleiche Dateien `MatMulRank/Challenge.lean` und `MatMulRank/Definitions.lean`, der Kopftext „the other statement files“.
- Ersatz (für I.5, „Comparator“): „The Solution takes its definitions from `MatMulRank/Definitions.lean`; that they agree with the definitions in the Challenge file is checked by the Comparator and by a text comparison in CI.“

**F2-02. Prosa im Kommentar der Definition.** Schwere: minor (Hinweis).
- Zitat (`ChallengeRankNine.lean`): „The set is never empty (the schoolbook algorithm has length `n * l * m`), so the infimum is its least element; Mathlib's convention `sInf ∅ = 0` is never used.“
- Problem: Das steht als Prosa in der Aussagen-Datei, ohne Lemma in dieser Datei. Für den registrierten Satz ist es unschädlich, weil 45 ≠ 0 die Nichtleere erzwingt. Eine Änderung der Datei würde den Hash und den Aussagen-Abgleich ungültig machen; ich empfehle keine.
- Ersatz: keiner nötig. Falls der Eintragstext es erwähnen soll: „For the registered statement the convention `sInf ∅ = 0` cannot matter, because the value 45 is not 0.“

**F2-03. Naheliegende Fehllesungen.** Schwere: minor (Hinweis).
- Zitat: „`tensorRank K 3 2 9 = 45`“
- Problem: (a) „3 2 9“ kann als Tensorformat 3 × 2 × 9 oder in anderer Reihenfolge gelesen werden; wegen der Symmetrie des Rangs ändert das die Zahl nicht, aber diese Symmetrie ist nicht Teil des Satzes (F1-10). (b) „45“ ist die Zahl der Produkte bilinearer Algorithmen, nicht die kleinste Zahl von Multiplikationen beliebiger, etwa kommutativer Verfahren, und nicht der Grenzrang. (c) „every field“ schließt Schiefkörper und kommutative Ringe nicht ein. Die Challenge-Datei nennt (b) unter „Limitations“, der Eintragstext nur unscharf (F1-11).
- Ersatz (I.1): „Here 2 is the inner dimension: a 3 × 2 matrix is multiplied by a 2 × 9 matrix. The count is the number of products of a bilinear algorithm over a commutative field.“

## 4. Frage 3: Ist die Neuheitsaussage richtig formuliert?

**Stellen, an denen der Text Neuheit oder das Fehlen gleich starker Ergebnisse aussagt:**

1. Zusammenfassung: „The contribution is the lower bound 45. The strongest lower bound we found in the literature for this format is 44 […] to our knowledge, not proved. This rests on a literature check of 20 December 2026 with the limitations stated in Section I.4.“
2. I.4: „found no prior result that proves R_K(⟨3,2,9⟩) ≥ 45, over every field or over any particular field. […] It cannot exclude results outside the sources it examined.“ und „We found no bound of 45 in any source examined.“
3. `sources[0]`: `type: original-proof` mit „The classification original-proof is a statement of provenance, not a consequence of the Lean verification.“
4. I.7: „m = 7, 8 and 9 from this repository“.

Die Stellen 1 bis 3 sind durchweg als Ergebnis einer datierten Suche mit genannten Grenzen formuliert („we found“, „to our knowledge“, „found no“). Eine unbedingte Neuheitsaussage („new“, „first“, „unknown“) habe ich in keiner der fünf Dateien gefunden. Ob die Suche stimmt, ist aus den fünf Dateien nicht abgleichbar; `lit/WACHE.md` gehört nicht dazu. Die Funde betreffen, was die Formulierung trägt.

**F3-01. „expected under the Hopcroft–Kerr conjecture“.** Schwere: should fix.
- Zitat (Zusammenfassung, ebenso `project.description`): „equality at m = 9 was expected under the Hopcroft–Kerr conjecture but, to our knowledge, not proved.“
- Problem: Nach I.7 desselben Texts ist der Wert von Hopcroft und Kerr für jedes m ≥ 16 über jedem Körper nicht optimal. Die Vermutung trifft in ihrer allgemeinen Form also nach den eigenen Einträgen nicht zu, und die Zusammenfassung verschweigt das. Die Fundstelle der Vermutung ist nicht angegeben; nach I.4 wurde die Arbeit von 1971 nur als Abstract gelesen. Nach meiner Erinnerung, nicht aus den fünf Dateien, nennt dieses Abstract die Optimalität für p = 1, 2 und für p = 3, n = 3, aber keine Vermutung; die Stelle sollte also im Bericht von 1969 belegt werden.
- Ersatz: „The value 45 is the Hopcroft–Kerr value 5m at m = 9. Hopcroft and Kerr conjectured that their construction is optimal ([location in TR 69-44]); this fails for m ≥ 16 (PALOMAR-2026-12-16-000056), and to our knowledge optimality at m = 9 had not been proved.“

**F3-02. Die untersuchten Quellen sind im Eintrag nicht benannt.** Schwere: should fix.
- Zitat (I.4): „It cannot exclude results outside the sources it examined.“
- Problem: Die Reichweite von „found no prior result“ hängt an der Liste der Quellen und an der Art der Suche (Suchwörter, Datenbanken, Zitationsketten). Der Eintrag verweist nur auf `lit/WACHE.md`. Der Leser des Registers kann nicht beurteilen, wie weit die Aussage trägt.
- Ersatz: „The sources examined are those of Section I.8 and the searches recorded in `lit/WACHE.md` (search terms, databases and dates are listed there). The check cannot exclude results outside them.“

**F3-03. Nazarov, Stapleton und „Bläser's papers“ ohne Nachweis.** Schwere: should fix.
- Zitate: „Bläser's papers and Hopcroft–Kerr 1971 were read only as publisher abstracts […]; formulas from Nazarov were taken at second hand.“ (I.4) und „exceeding the general bounds of Yang and Stapleton by one“ (I.8, Titel eines früheren Eintrags).
- Problem: Nazarov steht weder in I.8 noch unter `sources`, und keine Schranke von Nazarov wird für ⟨3,2,9⟩ ausgewertet. „Bläser's papers“ steht im Plural, zitiert ist eine Arbeit. Stapleton hat nach dem Titel des eigenen früheren Eintrags allgemeine Schranken; I.4 sagt nicht, was sie für ⟨3,2,9⟩ geben. Eine Neuheitsaussage „in any source examined“ braucht für jede genannte Quelle den Wert bei diesem Format.
- Ersatz: „Nazarov ([reference]) and Stapleton ([reference]) give at most [value] and [value] for this format in any orientation; Nazarov's formula was taken at second hand. Bläser (1999) and Hopcroft–Kerr (1971) were read only as publisher abstracts (the 1969 technical report in the original scan).“

**F3-04. Ivanov nur über F₂ ausgewertet.** Schwere: should fix.
- Zitate: „Over F₂, Ivanov (PALOMAR-2026-12-19-000146) gives 43.“ (I.4) und „For finite fields; over GF(2) it gives R(<3,2,9>) >= 43.“ (`sources`)
- Problem: Die Aussage „or over any particular field“ verlangt, dass Ivanov über keinem der behandelten endlichen Körper 45 erreicht. Der Text nennt nur den Wert über F₂.
- Ersatz: „Ivanov (PALOMAR-2026-12-19-000146) treats finite fields; for ⟨3,2,9⟩ the entry gives 43 over F₂ and no bound of 45 over any other field it treats.“ (Nur nach Nachsehen in der Quelle.)

**F3-05. Frühere eigene Einträge: zwei unbenannt, einer mit „by one“.** Schwere: minor.
- Zitat (I.4): „This holds for all eight earlier entries (PALOMAR-2026-11-26-000064 to PALOMAR-2026-12-19-000180): two of them concern other formats […] and the slope bounds give 44.“
- Problem: Die zwei Einträge „other formats“ sind nicht genannt. Der jüngste Eintrag heißt „exceeding the general bounds of Yang and Stapleton by one“; ohne Zusatz fragt sich der Leser, ob das ⟨3,2,m⟩ einschließt. Von den Steigungsschranken gilt bei m = 9 unmittelbar nur 63m ≤ 13R (die andere hat m ≥ 12). Die Zahlen selbst gehen auf (Abschnitt 1).
- Ersatz: „Two of them concern other formats (⟨4,2,4⟩ in PALOMAR-2026-11-26-000064 and the rectangular formats of PALOMAR-2026-12-19-000180, none of which is ⟨3,2,m⟩); the bound 63m ≤ 13R gives 44 at m = 9.“ (Den Klammerinhalt an den Einträgen nachsehen.)

**F3-06. Zuschreibung von R(⟨2,2,m⟩) = ⌈7m/2⌉ und fehlender Körper.** Schwere: minor.
- Zitat (I.4): „Shitov's R(⟨2,2,m⟩) = ⌈7m/2⌉ with one substitution step gives 41.“
- Problem: Der Körper fehlt, während der Eintrag sonst auf „every field“ achtet. „One substitution step“ ist nicht erklärt (32 + 9). Die Zuschreibung allein an ein Preprint von 2026 ist aus den fünf Dateien nicht abgleichbar; nach meiner Erinnerung, nicht aus den Dateien, geht der Wert über F₂ auf Hopcroft und Kerr zurück, und es gibt spätere Arbeiten von Alekseev zu diesem Format. Für die Neuheit ist die Stelle unerheblich, weil 41 unter 44 liegt.
- Ersatz: „R(⟨2,2,m⟩) = ⌈7m/2⌉ (Shitov's preprint, over [fields as stated there]; earlier partial results should be cited) gives 32 at m = 9, and one substitution step adds 9, which gives 41.“

**F3-07. Datum der Suche.** Schwere: minor.
- Zitat (Zusammenfassung): „This rests on a literature check of 20 December 2026 with the limitations stated in Section I.4.“
- Problem: Drei der zitierten Quellen sind aus den letzten vier Monaten, eine vom Vortag der Suche. Eine Suche, die Tage vor der Einreichung endet, trägt die Aussage am Einreichungstag nicht mehr sicher.
- Ersatz: „This rests on a literature check of [date of submission] with the limitations stated in Section I.4.“ (Nach Wiederholung der Suche am Einreichungstag.)

**F3-08. „from this repository“ für m = 7 und m = 8.** Schwere: minor.
- Zitat (I.7): „m = 7, 8 and 9 from this repository“
- Problem: Das ist eine Zuschreibung ohne die Einschränkung, die I.4 für m = 9 macht. Sie ist aus den fünf Dateien nicht abgleichbar.
- Ersatz: in F1-03 enthalten („by registry entries of this repository“ statt einer Prioritätsaussage).

## 5. Frage 4: Was würde ein kritischer Gutachter sonst einwenden?

**F4-01. Kein lesbarer Beweis, Fachwörter ohne Erklärung.** Schwere: should fix.
- Zitat (I.3): „Such an algorithm is brought into Yang's scaled normal form with the fibre property and then into a moving frame, a generic change of bases over K(t).“ Dazu ohne Erklärung: „defect“, „profile“, „diagonal witness“, „normals“, „row model“, „exceptional lines“, „outer blocks“, „torus“.
- Problem: Der Abschnitt ist eine Stichwortliste. Ein Gutachter kann die Mathematik daran nicht beurteilen, und `sources[0]` sagt über die Prosa im Repo: „prose and Lean files there have no review status“. Der Text sagt zwar „Lean checks the proofs, not this summary“, aber nicht, dass es keinen zusammenhängenden, gelesenen Prosa-Beweis gibt.
- Ersatz (an den Anfang von I.3): „No self-contained prose proof accompanies this entry; the terms used below are defined only in the Lean sources and in unreviewed working notes of the repository. The outline is an orientation, not a proof.“

**F4-02. „defective lines“ und „defective normals“.** Schwere: should fix.
- Zitate (I.3): „which gives three outer blocks and at least five defective lines“ und „fewer than the at least five defective normals“; in `project.description`: „(three outer blocks, at least five defective lines)“.
- Problem: Der Schlusswiderspruch vergleicht „at most three common zeros“ mit „at least five“ Objekten, die im Satz davor anders heißen. So ist der letzte Schritt nicht nachvollziehbar.
- Ersatz: „the geometry of the two exceptional lines, which gives three outer blocks and at least five defective normals;“ (oder umgekehrt, je nachdem, was die Lean-Quelle sagt, mit einem Halbsatz, wie Linien und Normalen zusammenhängen).

**F4-03. Der Anfang des Beweises der unteren Schranke ist zweimal verschieden beschrieben.** Schwere: minor.
- Zitate (I.3): „The lower bound starts from a decomposition of length 44 and derives a contradiction“ und „Yang's bound then gives at least 44 products, so a shorter algorithm has exactly 44.“
- Problem: Der Beweis beginnt nach dem zweiten Satz mit einem Algorithmus mit weniger als 45 Produkten über K, nicht mit Länge 44; Länge 44 ist erst das Ergebnis nach Übergang zu K(t), Streichen und Yangs Schranke.
- Ersatz: „The lower bound assumes an algorithm with fewer than 45 products, reduces it over K(t) to one with exactly 44 products by Yang's bound, and derives a contradiction; no finite-field enumeration is used.“

**F4-04. Warum K(t) erlaubt ist, steht nicht da.** Schwere: minor.
- Zitat (I.3): „The proof passes to the field of rational functions K(t) and drops the products with zero left form.“
- Problem: Dass eine untere Schranke über K(t) eine über K gibt und wozu der Übergang dient, fehlt. Die Übersicht sagt immerhin „(an infinite field)“.
- Ersatz: „The proof passes to the field of rational functions K(t), which is infinite and over which an algorithm over K stays an algorithm of the same length, and drops the products with zero left form.“

**F4-05. Wo 2 ≠ 0 eingeht.** Schwere: minor, aus den fünf Dateien nicht entscheidbar.
- Zitate: „The hypothesis 2 ≠ 0 enters through second derivatives, in the kernel inequality and in the quadratic bound.“ (I.3) gegen „excludes both with the quadratic bound `zero_d_quadratic_bound`, which needs `(2 : RatFunc K) ≠ 0`“ (`OVERVIEW.md`).
- Problem: Der Eintragstext nennt zwei Stellen, die Übersicht eine. Beide Texte sagen zugleich, dieselbe Kette laufe ohne die Annahme bis auf ein Profil durch.
- Ersatz (Übersicht): „…excludes both with the quadratic bound `zero_d_quadratic_bound`. The hypothesis `(2 : RatFunc K) ≠ 0` is used there and in [name of the lemma with the kernel inequality].“

**F4-06. „We prove“ bei der angegebenen Urheberschaft.** Schwere: minor.
- Zitat (Zusammenfassung): „We prove in Lean 4 with Mathlib that R_K(⟨3,2,9⟩) = 45 for every field K“
- Problem: Zwei Sätze später steht, dass kein Mensch die Argumente geschrieben oder gelesen hat, und `authors` nennt eine Person. Wer „we“ ist, bleibt offen.
- Ersatz: „This entry registers a Lean 4 proof, with Mathlib, that R_K(⟨3,2,9⟩) = 45 for every field K, with no condition on the characteristic.“

**F4-07. Projektinterne Wörter in öffentlichen Texten.** Schwere: minor.
- Zitate: „the file lies in the main Lean tree since stage 16“, „coordinated the stage-18 tasks“ (I.6); „Task S18-06 (stage 18).“ (`OVERVIEW.md`); „(task S18-01; …)“ (`review.notes`).
- Problem: Stufen- und Auftragsnummern sind für Leser des Registers nicht erklärt.
- Ersatz: „A Claude companion session (Claude Opus 5.5, in the Claude app) drafted this text and coordinated the tasks of the project's final phase for this entry (called stage 18 in the repository).“

**F4-08. Literaturangaben unvollständig.** Schwere: minor.
- Zitate (I.8): „M. Bläser, Lower bounds for the multiplicative complexity of matrix multiplication, Comput. Complexity 8 (1999).“ und „Lille catalogue of fast matrix multiplication algorithms, fmm.univ-lille.fr, entry 2×3×9.“
- Problem: Seiten fehlen bei Bläser; beim Katalog fehlen Urheber und Abrufdatum, die die YAML-Datei hat („A. Sedoglavic“, „accessed December 2026“). Nazarov und Stapleton fehlen ganz (F3-03).
- Ersatz: „A. Sedoglavic, Collection of fast matrix multiplication algorithms, fmm.univ-lille.fr, entry 2×3×9 (accessed December 2026).“

**F4-09. Rechtliche Schlussfolgerung in den Metadaten.** Schwere: minor.
- Zitat (`sources`, Hopcroft und Kerr): „so no licence applies“
- Problem: Das ist ein rechtliches Urteil in einem Feld für Herkunft.
- Ersatz: „No file or table of that work is copied; following their construction, the 30 products were determined in this repository (origin field of the data file).“

**F4-10. Herkunft der wiederverwendeten Module.** Schwere: minor.
- Zitat (I.6): „It builds on modules of the earlier entries of this repository.“
- Problem: „all Lean proofs of this entry were produced by AI systems“ wird nach Beweisteilen belegt, für die übernommenen Module (darunter die Formalisierung von Yangs Satz) aber nicht.
- Ersatz: „It builds on modules of the earlier entries of this repository, whose provenance is documented in those entries.“

**Unterbehauptung.** Außer F1-05 sehe ich eine Stelle: Nach der Übersicht hängt der Fall `(2 : K) ≠ 0` nicht am langen Starrheitsargument. Der Eintragstext könnte das in einem Satz sagen („For fields with 2 ≠ 0 the lower bound does not use the rigidity argument.“). Schwere: minor.

**Überbehauptung beim Beweisweg:** außer F1-02, F1-07 und F1-09 kein Fund. Die Abschnitte I.3 und I.5 tragen die nötigen Vorbehalte („Lean checks the proofs, not this summary“; „the statement and proof files alone do not establish them“).

## 6. Aus den fünf Dateien nicht abgleichbar

Ich habe diese Angaben gelesen, kann sie aber nicht bestätigen und nicht bestreiten:

- alle Angaben zu Läufen, Commits und Laufnummern, zum Axiombericht, zum Comparator, zu NanoDa, `leanchecker`, zur Sonde über `ZMod 2`, `ZMod 3`, `ZMod 5`, zur Zahl der Module, Dateien und Zeilen und zu den Hashwerten der portierten Dateien;
- den Inhalt aller Lean-Dateien außer Challenge und Solution, also jede Aussage über den Beweisweg in I.3 und in der Übersicht, einschließlich der Tabelle der Lemmata und ihrer Zeilenanker außerhalb der zwei Dateien;
- dass der Definitionsblock von `MatMulRank/Definitions.lean` mit dem der Challenge übereinstimmt;
- das zweite Prüfprogramm und die Datei `verfahren/3x2x6-r30-hk71.json`, die Aussage „All coefficients lie in {−1, 0, 1}“;
- jede Literaturangabe: Yangs Satz und seine Voraussetzung m ≥ 3, die Formel und die Vermutung von Hopcroft und Kerr, Bläsers Formel, Shitov, Ivanov, den Katalog aus Lille, den Inhalt von `lit/WACHE.md`;
- den Inhalt der acht früheren Einträge und alle Werte in I.7 außer m = 9;
- alle Angaben zur Herkunft nach Modellen und Sitzungen und den Satz, kein Mensch habe die Argumente geschrieben oder gelesen.

## 7. Übersicht der Funde

| Fund | Stelle | Schwere |
|---|---|---|
| F1-01 | YAML, `review`: Platzhalter, dritter Leser | blocking |
| F1-02 | Zusammenfassung, `project.description`: Herkunft der Tabellen | should fix |
| F1-03 | I.7: Werte außerhalb dieses Eintrags, m = 3 bis 6, F₂ bei 13 bis 15 | should fix |
| F1-04 | I.5: Aussagen-Abgleich, gleiche Modelle | should fix |
| F1-05 | I.3: Yangs Schranke ist formalisiert | should fix |
| F1-06 | I.2: „one-line overview“ | minor |
| F1-07 | I.6: Aufzählung der Systeme | minor |
| F1-08 | I.3, YAML: fünfzehn Schritte oder Pakete | minor |
| F1-09 | I.5: „Independent replay“ | minor |
| F1-10 | I.1: andere Orientierungen | minor |
| F1-11 | I.1: „are not used“ | minor |
| F1-12 | I.1, I.4, Übersicht: Buchstaben | minor |
| F1-13 | Übersicht: Einreichungs-Commit | minor |
| F1-14 | Übersicht: `(2 : RatFunc k) = 0` | minor |
| F1-15 | YAML: Verweis ohne Pfad, „adds one“ | minor |
| F2-01 | Solution: Definitionen aus anderer Datei | minor |
| F2-02 | Challenge: Prosa zur Nichtleere | minor |
| F2-03 | Satz: naheliegende Fehllesungen | minor |
| F3-01 | Zusammenfassung: Vermutung von Hopcroft und Kerr | should fix |
| F3-02 | I.4: untersuchte Quellen nicht benannt | should fix |
| F3-03 | I.4, I.8: Nazarov, Stapleton, Bläser | should fix |
| F3-04 | I.4: Ivanov nur über F₂ | should fix |
| F3-05 | I.4: frühere eigene Einträge | minor |
| F3-06 | I.4: Zuschreibung ⌈7m/2⌉, Körper | minor |
| F3-07 | Zusammenfassung: Datum der Suche | minor |
| F3-08 | I.7: „from this repository“ | minor |
| F4-01 | I.3: kein lesbarer Beweis, Fachwörter | should fix |
| F4-02 | I.3: „lines“ und „normals“ | should fix |
| F4-03 | I.3: Anfang des Beweises | minor |
| F4-04 | I.3: Übergang zu K(t) | minor |
| F4-05 | I.3, Übersicht: wo 2 ≠ 0 eingeht | minor |
| F4-06 | Zusammenfassung: „We prove“ | minor |
| F4-07 | I.6, Übersicht, YAML: interne Wörter | minor |
| F4-08 | I.8: Literaturangaben | minor |
| F4-09 | YAML: „so no licence applies“ | minor |
| F4-10 | I.6: Herkunft der übernommenen Module | minor |

Kategorien ohne Fund: Der Lean-Satz ist weder leer noch trivial wahr (Abschnitt 3). Format, Reihenfolge der Dimensionen, Körperannahme und die Zahl 45 stimmen in allen fünf Dateien überein (Abschnitt 1). Eine unbedingte Neuheitsaussage steht in keiner der fünf Dateien (Abschnitt 4).
