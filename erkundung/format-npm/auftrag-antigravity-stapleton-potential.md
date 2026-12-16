Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Neon, Reasoning hoch): Wie viel ist bei ⟨n,p,m⟩ mit p ≥ 3 noch zu holen?

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies zuerst `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11) und `versuche/`.

## Stand

Alle Dateien liegen unter `erkundung/format-npm/`.

- **Stapleton + 1:** R(⟨n,p,m⟩) ≥ (n+p)m + n − 1 für n ≥ 4, p ≥ 3, m ≥ 4 und (p−1)m ≥ n−1 (`chatgpt-stapleton-plus-eins.md`). Gegengelesen haben es Opus und Antigravity. Die Literaturwache steht in `chatgpt-literaturwache-stapleton-plus-eins.md`.
- **Stapleton + 2 in einer Teilfamilie:** (n+p)m + n gilt für m ≥ n ≥ 6 mit ⌊(n−1)/2⌋ + 3 ≤ p ≤ n und für n = p = 5 (`chatgpt-stapleton-plus-zwei.md`, gelesen von Opus). Die neuen Werkzeuge dort heißen Lemma DG (determinantieller Mehrschnitt) und Q-out (äußerer quadratischer Preis). Sie greifen nicht bei kleinem p, besonders nicht bei p = 3, und auch nicht bei n = p = 4.
- Das Werkzeugregister `erkundung/werkzeugregister.md`, Abschnitt B, sammelt, was von ⟨n,2,m⟩ auf kleinste Dimension 3 übertragbar ist und was nicht.

## Ziel

Das ist eine **Einschätzung des Potentials**, kein Beweisauftrag. Beantworte:

1. **Wo genau scheitern DG und Q-out bei kleinem p?** Nenne die Ungleichung, die kippt, und wie weit sie verfehlt wird, für p = 3, p = 4 und n = p = 4.
2. **Zwei Ansätze für die Lücke.** Versuche höchstens zwei Ansätze, Stapleton + 2 auf einen größeren Bereich auszudehnen. Ein Teilerfolg reicht, zum Beispiel ein weiterer Streifen in p. Ein sauber begründeter Befund „so geht es nicht“ ist ebenso wertvoll.
3. **Gibt es mehr als +2?** Deutet etwas darauf hin, dass die Konstante weiter wachsen könnte, oder sogar die Steigung über n + p hinaus? Oder sprechen bekannte Obergrenzen dagegen, etwa aus dem Lille-Katalog oder Flip-Graph-Funde für kleine Formate?
4. **Literatur.** Was ist seit Stapleton zu allgemeinen Untergrenzen für ⟨n,p,m⟩ bekannt? Nenne nur Quellen, die du wirklich findest, mit Link. Ist (n+p)m + n in der Teilfamilie schon bekannt?
5. **Urteil.** Wie viel Potential siehst du, gering, mittel oder hoch, für ein Ergebnis, das über das Vorhandene hinausgeht? Was wäre der lohnendste nächste Auftrag?

## Regeln

Kennzeichne jede Aussage als hergeleitet, übernommen (mit Quelle), vermutet oder offen. Gescheiterte Ansätze kommen nach Regel 7 als eigene Datei unter `versuche/`. Rechnen ist erlaubt. Keine Mails, keine Posts, keine Einreichung.

## Form

Arbeite in Teilschritten, in der Reihenfolge der Fragen. Schreibe deinen Bericht selbst als `erkundung/format-npm/antigravity-stapleton-potential.md` ins Repo. Die erste Zeile lautet „Außerhalb der Stufen, ungeprüft, kein Status.“

Lege einen eigenen Branch von `main` an und öffne einen Pull Request an `main`, Titel ohne Urteil. Ändere außer dem Bericht und der Datei unter `versuche/` keine anderen Dateien.
