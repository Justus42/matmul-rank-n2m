Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gerüst einer Beweisfassung R(⟨4,2,m⟩) ≥ 6m + 3 für m ≥ 8, mit Blick auf Vereinfachungen

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15).

## Hintergrund

Die Aussage R(⟨4,2,m⟩) ≥ 6m + 3 für alle m ≥ 8 über jedem Körper ist in Prosa hergeleitet und gegengelesen. Bei m = 8 ist sie exakt. Der Beweis verteilt sich aber auf rund dreißig Berichte mit Reparaturen aus den Gegenlesungen. Die wichtigsten Stränge sind:

- die Lean-Grundlage 6m + 2 (`N4Small.lean`, `N4Large.lean`);
- die Familie (`chatgpt-familie-4m-einheitlich.md`), die Restlisten für m = 11 bis 15 (`chatgpt-4211-rest.md` bis `chatgpt-4215-letztes-profil.md`) und m = 10 (`opus-kette-4210-63.md`);
- die Pakete A8 und A9, die Restberichte von Opus und Antigravity und der Astra-Bericht `codex-astra-rest-4m.md`;
- alle Gegenlesungen dazu, besonders ihre Reparaturen.

Das Werkzeugregister `erkundung/werkzeugregister.md`, Abschnitt A, und die Landkarte (Abschnitt zur Viererfamilie) geben eine Übersicht.

Lean kommt erst, wenn die Geschichte stabil ist. Diese Fassung soll deshalb zweierlei leisten: den Beweis an einer Stelle zusammenhalten und zeigen, wo er kürzer werden kann.

## Aufgabe (nur das Gerüst, nicht die volle Ausformulierung)

1. **Satz und Aufbau.** Formuliere den Satz und gib eine Gliederung des Beweises in Abschnitte. Fallunterscheidungen gehören in eine Tabelle: Länge 6m + 2, Normalform, Profile, Schlupf, Zustände, Restfälle je m.
2. **Lemmaverzeichnis.** Gib jedes benutzte Lemma genau einmal an, in der allgemeinsten bewiesenen Form, mit Voraussetzungen. Nenne dazu die Quelle mit Abschnitt, alle Gegenlesungen mit Urteil und die eingearbeitete Reparatur. Vermerke, wer das Lemma gelesen hat. Markiere Lemmata, die bisher nur ein Claude-Modell gelesen hat.
3. **Abhängigkeitsgraph.** Welches Lemma braucht welches, und welcher Restfall braucht welche Lemmata? Gib ihn als Liste oder als Mermaid-Diagramm an.
4. **Vereinfachungen.** Prüfe gezielt, wo die neueren Werkzeuge ältere Fallunterscheidungen ersetzen könnten. Beispiele für solche Werkzeuge sind Wurzel-Starrheit, die Hülle, SPEC-t/SJ, das Zähllemma und das Lemma zur Zusatzzeile. Ältere Fallunterscheidungen sind etwa die Konduktorketten bei m = 10 bis 15 oder die Sättigungsmuster. Weitere Kandidaten:
   - ein einheitliches Argument statt Fallarbeit je m;
   - überflüssige Lemmata;
   - Schritte, die sich vertauschen lassen.

   Kennzeichne jeden Vorschlag als vermutet oder, falls du ihn schon durchgerechnet hast, als hergeleitet. Schätze ab, was er an Länge spart.
5. **Lesebedarf.** Welche Glieder müssten vor einer Abnahme noch außerhalb von Claude gelesen werden?

Die volle Ausformulierung des Beweises ist ein späterer Auftrag. Sie richtet sich nach dem Gerüst und nach den Vereinfachungen, die sich bewähren.

## Form

Bericht `erkundung/n2n/opus-beweisfassung-4m-geruest.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Rechnen ist erlaubt, je Block höchstens 30 Minuten.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
