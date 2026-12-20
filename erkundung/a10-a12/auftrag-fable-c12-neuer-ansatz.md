Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Fable, Effort high): C₁₂ über F₂, ein neuer Ansatz

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält (erkundung/a10-a12/auftrag-fable-c12-neuer-ansatz.md); nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders die Notizen zu C₁₂. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `fable-c12-neuer-ansatz`.

## Lage

Über F₂ ist R(⟨3,2,m⟩) = 5m für m = 10 und 11 hergeleitet und gegengelesen; für m = 12 ist C₁₂ = (4,0,1,0,1,4,0) das einzige offene Profil (Liste in deinem `fable-beweisarchitektur.md` §7). C₁₂ ist bisher Fall für Fall eingeengt worden; die Berichte in zeitlicher Reihenfolge:
- Astra `codex-astra-e11-c12-f2.md` §§6–7 (Zweige (k_H, L) ∈ {(11,20), (11,21), (12,23)});
- Opus `opus-c12-resttest.md`;
- Dot `chatgpt-c12-f2-e11-hebel.md`;
- Helium `antigravity-c12-reste.md` (acht offene Zeilen);
- Opus `opus-moonshot-c12.md` (Lemma B: der Fall „H binär“ fällt in drei Resten);
- Dot `chatgpt-c12-lemma-b.md` (bei e = 1 fallen zwei von fünf Bahnen; e = 0 ohne Ausschluss).

Alle bisherigen Werkzeuge sind lokal: Rahmen, Fano-Punkte, Produktraumtests, Relationstests. Sie greifen bei den Resten nicht mehr. Offen sind „H nicht über F₂ definiert“ in den drei Resten mit u = 2 und die vier Reste mit ℓ₀ > 0, an denen kein binärer Raum 𝒟 existiert.

Bekannt ist auch: E₁₁ ist mit derselben Maschine gefallen (Astra, Dot, Astras E.6-Nachtrag `codex-astra-e11-u2-luecke.md`, von Opus gegengelesen). Über F₄ realisiert sich verwandtes Material (Dots Kontrollrechnungen im Dreizehner), ein Argument muss also F₂-spezifisch sein.

## Frage

Gibt es einen globalen oder strukturellen Weg, C₁₂ über F₂ auszuschließen, der nicht über die bisherige Restliste geht? Du hast freie Hand beim Ansatz. Denkbar sind etwa eine Verbindung zu deinem straffen Rahmen aus der Beweisarchitektur (Wörterbuch, Zählidentität, Einsetzen mit R_F₂(⟨3,2,11⟩) = 55), eine Invariante, die H unabhängig von seiner Definiertheit über F₂ erfasst, oder ein Schluss, der die Reste mit ℓ₀ > 0 und mit u = 2 zugleich behandelt.

Kontrolle: Benenne die Stelle, an der dein Argument F₂ braucht. Ein Argument, das ebenso über F₄ oder F₂(z) ginge, ist verdächtig.

Wenn kein Weg trägt, ist eine genaue Beschreibung, warum die naheliegenden globalen Ansätze scheitern, ebenfalls ein Ergebnis.

## Lieferung

- Ein Bericht `erkundung/a10-a12/fable-c12-neuer-ansatz.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Programme mit `run.sh` und allen Logdateien in `erkundung/a10-a12/fable-c12-neuer-ansatz/`.
- Gescheiterte Ansätze legst du in `versuche/` ab.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Zahlwörter.
