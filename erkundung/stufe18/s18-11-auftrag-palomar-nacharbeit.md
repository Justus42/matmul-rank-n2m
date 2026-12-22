# Auftrag S18-11: Nacharbeit nach Palomars automatischer Durchsicht

Stufe 18. Auftrag des Begleitchats vom 22.12.2026 auf Anweisung von Justus. Auftragsnummer `S18-11`. An: Claude Code, Opus 5.5, Effort high.

## Anlass

Justus hat `stufe18` bei Commit `6f2dd9929d565bb002b6d7248a71e795a0ed6cbe` bei Palomar eingereicht. Die mechanische Prüfung ist bestanden (Lauf 50849303401). Die automatische Durchsicht (`codex:gpt-6.2-sol`, 22.12.2026, 00:54 UTC) bietet keine Registrierung an. Sie verlangt eine korrigierte Einreichung und nennt zwei Punkte (sinngemäß, Wortlaut bei Justus):

1. **Herkunft der oberen Schranke.** Die Zusammenfassung in `project.description` sagt, die ganzzahligen Tabellen seien im Repo berechnet und nicht aus Hopcroft–Kerr übernommen. Die Quellennotiz zu Hopcroft–Kerr sagt, alle 30 Produkte seien im Repo bestimmt worden. Die Datendatei `verfahren/3x2x6-r30-hk71.json` sagt in ihrem Feld `origin` etwas anderes: Die drei Diagonalverfahren sind wörtlich aus Lacelle §7.1(i) übernommen. Nur die Produkte für die Zeilenpaare wurden durch eine eigene Suche gefunden. Gefordert: Lacelle für die übernommenen Verfahren nennen und die im Repo gefundenen Teile benennen.
2. **Nachprüfbarkeit der Literaturwache.** Die Neuheitsaussage stützt sich auf die Suchen vom 20. und 21.12.2026. Beim eingereichten Commit endet `lit/WACHE.md` aber mit dem Eintrag vom 17.12., und der Nachtrag vom 21.12. ist nur als Pfad „auf main“ genannt. Gefordert: beide Protokolle in den eingereichten Stand aufnehmen oder mit Commit fest verlinken.

Befund des Begleitchats, an `6f2dd992` und `origin/main` geprüft: Der Abschnitt „20.12.2026 (Stufe 18, Auftrag S18-02)“ von `lit/WACHE.md` kam mit `355607af` nur auf `main`. Dort ist `lit/WACHE.md` genau der Stand von `stufe18` plus 166 angehängte Zeilen. Insgesamt nennen `formalization.yaml` und `OVERVIEW.md` neun Pfade, die es beim eingereichten Commit nicht gibt, wohl aber auf `main`:

- `erkundung/stufe18/chatgpt-s18-literaturwache-nachtrag.md`
- `erkundung/stufe18/eintragstext-a9-fassung3.md`
- `erkundung/stufe18/redteam/antworten.md`
- `erkundung/stufe18/redteam/claude/redteam-fable.md`
- `erkundung/stufe18/redteam/gemini/redteam-helium.md`
- `erkundung/stufe18/redteam/openrouter/redteam-sol.md`
- `pruefvermerke/openrouter/s18-aussagenabgleich-sol.md`
- `pruefvermerke/s18-aussagenabgleich-pruefer.md`
- dazu der Abschnitt vom 20.12. in `lit/WACHE.md`

## Auftrag

Lies `CLAUDE.md`. Arbeite auf einem eigenen Zweig von `origin/stufe18`. Kopf ist `6f2dd992`; prüfe das und nenne den Kopf im Bericht.

**Teil A: Schnappschuss vollständig machen.**
- Übernimm die acht genannten Dateien byte-gleich von `origin/main` und nenne den Commit im Bericht. Übernimm `lit/WACHE.md` ebenfalls von `origin/main`. Prüfe vorher, dass der Unterschied zu `stufe18` nur aus angehängten Zeilen besteht.
- Ändere keine Datei unter `lean/` außer den in Teil B genannten. Ändere keine Lean-Datei und keinen Workflow.
- Prüfe danach mit einem Skript, dass jeder Repo-Pfad, den `lean/palomarRankNine/formalization.yaml` oder `lean/palomarRankNine/OVERVIEW.md` nennt, im neuen Stand existiert. Nenne Liste und Ergebnis im Bericht.

**Teil B: Text in `lean/palomarRankNine/formalization.yaml` und, wo nötig, `OVERVIEW.md`.**
- Formuliere jede Stelle, die die Herkunft der oberen Schranke beschreibt, so, dass sie genau mit dem Feld `origin` von `verfahren/3x2x6-r30-hk71.json` übereinstimmt:
  - Die drei Diagonalverfahren je Block, je zwei Produkte, sind wörtlich aus Lacelles Wiedergabe der Hopcroft–Kerr-Konstruktion übernommen (arXiv:2606.13408v3, Section 7.1(i)). Das sind 12 der 30 Produkte.
  - Die drei Produkte je Zeilenpaar (Hopcroft–Kerr Lemma 2, 18 der 30 Produkte) wurden im Repo durch eine erschöpfende Suche über Linearformen mit Koeffizienten −1, 0, 1 gefunden.
  - Die Ergänzungsmatrix wurde im Repo gewählt, die Ausgabekoeffizienten wurden exakt über Q gelöst.
  - Der Block für ⟨3,2,3⟩ sind die ersten 15 Produkte.
  - Betroffen sind mindestens der Satz in der Zusammenfassung („its integer tables were computed here, not copied from their paper“), der Satz zur oberen Schranke unter METHODS und die `note` der Quelle Hopcroft–Kerr. Suche nach weiteren Stellen, auch in `automation`, `review` und `OVERVIEW.md`. Keine Aussage darf mehr nahelegen, alle Produkte seien im Repo bestimmt worden.
- Lege für Lacelle einen eigenen Eintrag unter `sources` an. Titel, Autor und Kennung nimm aus der Datendatei und dem vorhandenen YAML-Text; erfinde nichts. Den Wert für `relationship` wählst du nach dem v0.4-Schema. Die `note` nennt §7.1(i) und die übernommenen Diagonalverfahren.
- Ersetze „on main“ bei den in Teil A übernommenen Pfaden: Die Dateien liegen jetzt im eingereichten Stand. Lass die Daten 20. und 21.12. der Literaturwache stehen.
- Passe den Kopfkommentar an. Er nennt S18-11 und sagt, dass Zusammenfassung und Quellennotiz in diesen Punkten von Fassung 3 des Eintragstexts abweichen und warum.
- `project.description` darf höchstens 10 000 Zeichen haben (bisher 9 993). Kürze dafür an anderer Stelle, ohne den mathematischen Gehalt, die Einschränkungen der Literaturwache oder die Angaben zur Beteiligung von KI und Menschen zu ändern. Nenne im Bericht, was du gekürzt hast.

Prüfe danach mit einem Skript:
- Die YAML-Datei lässt sich laden.
- `project.description` hat höchstens 10 000 Zeichen.
- Jede `role` hat höchstens 200 Zeichen.
- Die Pflichtfelder des v0.4-Schemas sind da (wie in S18-10).

## Lieferung

- Bericht `lean/prosa/s18_11_palomar_nacharbeit.md`: alter und neuer Wortlaut jeder geänderten Stelle, die Pfadprüfung, die Längen, der Kopf von `stufe18` und der Commit von `main`, von dem die Dateien stammen.
- Eigener Zweig von `stufe18`, Pull Request an `stufe18`. Titel: `S18-11: Herkunft der oberen Schranke und Protokolle der Literaturwache im Eintrag` (ohne Ziffern außer der Auftragsnummer).
- Commit mit `git commit -F <datei>`. Kein Force-Push.
- Nichts einreichen. Die neue Einreichung macht Justus selbst, mit dem Kopf von `stufe18` nach dem Merge.

## Nachtrag des Begleitchats (22.12.2026, nach Durchsicht von Pull Request 1904)

Der Begleitchat hat Pull Request 1904 geprüft:
- Die elf übernommenen Dateien sind byte-gleich mit `main`. Die Übernahme von `pruefer/zweitpruefung-s18/` ist richtig.
- Alle 35 genannten Pfade sind vorhanden.
- Beschreibung 9 985 Zeichen, längste Rolle 189 Zeichen.
- Keine `.lean`-Datei, kein Workflow und keine Comparator-Konfiguration weicht von `9a61d1eb` ab. Der Bau ist grün.
- Der Wortlaut zu Lacelle stimmt mit dem Feld `origin` überein.

Zwei Folgefehler sind vor dem Merge zu beheben, auf demselben Zweig und im selben Pull Request:

1. **Fassung 3 im Schnappschuss widerspricht dem neuen Text.** `eintragstext-a9-fassung3.md` liegt jetzt im eingereichten Stand. Ihr Abstract sagt weiter „its integer tables were computed here, not copied from their paper“, also genau den Satz, den Palomar beanstandet hat. `project.description` verweist für Einzelheiten auf ihren Abschnitt I.3. Lege deshalb `erkundung/stufe18/eintragstext-a9-fassung4.md` an:
   - Inhalt ist Fassung 3. Geändert werden nur der Satz im Abstract, der Absatz zur oberen Schranke in I.3 und die Zeile zur oberen Schranke in I.6. Jede dieser Stellen bekommt denselben Inhalt wie die neue YAML, in der Schreibweise des Eintragstexts.
   - Am Ende steht ein Abschnitt „Fassung 4“ mit diesen Änderungen und dem Grund (Palomars automatische Durchsicht vom 22.12.2026).
   - Fassung 3 bleibt unverändert.
   - `formalization.yaml` nennt danach Fassung 4 als maßgeblichen Text, in Kopfkommentar und `project.description`. Der Kopfkommentar spricht dann nicht mehr von einer Abweichung.
2. **Eine Red-Team-Korrektur ist beim Kürzen verloren gegangen.** Nr. 5 in `erkundung/stufe18/redteam/antworten.md` hat in METHODS eingeführt, dass Yangs Schranke im Repo formalisiert ist und nicht vorausgesetzt wird. S18-11 hat das gestrichen. Die Notiz der Quelle Yang nennt nur Normalform und Lemmata. Setze das in kurzer Form wieder ein, etwa „Yang's bound (formalized here, not assumed)“. Kürze dafür an anderer Stelle.
   - Gleiche danach jede Kürzung von S18-11 und dieses Nachtrags mit der Liste Nr. 1 bis 38 in `antworten.md` ab.
   - Keine Kürzung darf eine dort als korrigiert oder übernommen geführte Stelle rückgängig machen.
   - Nenne im Bericht je Kürzung die berührte Nummer, oder „keine“.

Achte auf diese Folgestellen:
- Der Satz in `OVERVIEW.md` zu S18-11 sagt bisher „add files outside `lean/` that `formalization.yaml` names, unchanged from `main`“.
- Der Satz in `review.notes` sagt bisher „took over, unchanged from the branch main, files outside lean/“.
- Beide müssen Fassung 4 als neue Datei nennen, die nicht von `main` stammt.

Danach alle Prüfungen erneut: YAML lädt, `project.description` hat höchstens 10 000 Zeichen und ist ASCII außer „Bläser“, jede Rolle hat höchstens 200 Zeichen, alle genannten Pfade sind vorhanden, keine `.lean`-Datei, kein Workflow und keine Comparator-Konfiguration weicht von `9a61d1eb` ab. Ergänze den Bericht `lean/prosa/s18_11_palomar_nacharbeit.md` um einen Abschnitt „Nachtrag“. Kein Force-Push.
