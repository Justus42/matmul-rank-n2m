Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex: Lean-Belege für die Eingänge des A₉-Rahmens

**Empfehlung:** GPT 6.2 Sol als Coding-Agent in Codex, Reasoning hoch. Das ist Nachschlagearbeit im Repo, kein Beweis. Astra nur, wenn Sol an Teilfrage 2 hängen bleibt.

## Rahmen

- Repo `Justus42/matmul-rank-n2m`, Zweig `main`. **Nichts ändern, nichts committen, kein Pull Request.** Kein Lean-Build, kein neuer Lean-Code. Deine Antwort ist ein Markdown-Text im Chat; Justus legt ihn ab.
- Lies von `CLAUDE.md` nur die Regeln 5, 6 und 11 (Status, Wortwahl, Sprache Deutsch). Nicht lesen: `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`.
- Die erste Zeile deiner Antwort lautet „Außerhalb der Stufen, ungeprüft, kein Status.“ Jeder Absatz trägt eine Marke: „übernommen (Quelle)“, „hergeleitet (Prosa)“ oder „offen“. Nie „bewiesen“ oder „gelöst“.
- Lesebasis (Prosa): `erkundung/char2-allgemein/claude/chatgpt-a9-lean-bruecke.md` §2.1, §2.2 und §2.5; `erkundung/char2-allgemein/claude/chatgpt-a9-uomega-budget.md` §1.5; `erkundung/char2-allgemein/claude/fable-gegenlesung-a9-lean-bruecke.md` (Abschnitte „Stelle 2“ und „Wichtigste Lücke“). Lean: alles unter `lean/YangBounds/` und `lean/MatMulRank/`, durchsuchen nach Bedarf.

## Ziel

Für jeden Eingang unten: Gibt es einen Lean-Satz, der ihn für die A₉-Instanz (⟨3,2,9⟩, r = 44, Charakteristik 2) liefert? Zitiere den Satzkopf wörtlich mit Datei und Zeile und gleiche jede Hypothese gegen die Instanz ab, so wie die Fable-Gegenlesung es für `split_operators` getan hat.

### Teilfrage 1: Eingänge der Brücke §2.1 und §2.2 (ii)

- dim K′ = 17, |Y| = 34, |Ω| = 10, U = 0, K″ = K′ ⊕ F^Ω (§2.1);
- die Basis a_i h_l von J (§2.2 (i));
- f(ω) = λ_ω n_ω^[2], also Σ b_i² f_i = 0 auf Ω (§2.2 (ii)), über `witness_kernel_diag` (`lean/YangBounds/SlopeSixteenCharTwoClose.lean:356`) und `brentQ_apply` (`lean/YangBounds/SlopeBrentFixed.lean:313`).

Bei `witness_kernel_diag` besonders: Was verlangt `Moves alg M` (`lean/YangBounds/SlopeFrame.lean:49`)? Gibt es einen Lean-Satz, der ein solches M für einen A₉-Algorithmus liefert, und unter welchen Hypothesen?

### Teilfrage 2: Konvention und Brent in (14A)

- Aus der Definition von `BilinearAlgorithm` (`lean/YangBounds/Basic.lean:45`) und dem Wörterbuch der Brücke: Ist der rechte Faktor des Summanden t bei rechter Eingabe (χ; βχ) gleich χ(p_t + βq_t), oder mit vertauschten Zeilen? Beides genügt dem Schluss; gefragt ist, welches gilt.
- Gilt die Brent-Identität für den bewegten Algorithmus M (Lean-Satz nennen), sodass ihre Auswertung bei beliebigen Eingaben X ∈ F^{3×2}, Y ∈ F^{2×9} erlaubt ist?

## Abbruchregel

Findest du für einen Eingang nach gezielter Suche keinen Lean-Beleg, schreibe „kein Lean-Beleg gefunden“ mit den Suchbegriffen und gehe zum nächsten Eingang. Keine Beweise, keine Ersatzherleitung. Hängt Teilfrage 1 länger als etwa eine Stunde, liefere den Zwischenstand und Teilfrage 2.

## Lieferform

Eine Tabelle je Teilfrage: Eingang | Lean-Satz (Datei:Zeile) | Satzkopf (wörtlich) | Hypothesen gegen die Instanz | „belegt“, „bedingt (welche Hypothese fehlt)“ oder „kein Lean-Beleg gefunden“. Danach höchstens fünf Sätze, welche Lücke übrig bleibt.
