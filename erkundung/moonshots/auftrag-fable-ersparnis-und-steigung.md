Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Warum spart ⟨3,2,m⟩, und wo liegt die Steigung?

**Auftragsnummer:** `fable-ersparnis-und-steigung`. **An:** Claude Code mit Fable, Effort high. Eine einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Rechenblöcke dürfen je höchstens 30 Minuten dauern; die Zahl legst du selbst fest, aber nicht mehr als sechs. Lies zuerst `CLAUDE.md` und `versuche/`.

**Ergebnis:** `erkundung/moonshots/claude/fable-ersparnis-und-steigung.md`, dazu Programme in einem gleichnamigen Ordner, falls du rechnest. Eigener Zweig, Pull Request an `main`. Der Titel ist die Auftragsnummer, ohne Ziffern und ohne Zahlwörter.

## Die Frage

Für ⟨n,p,m⟩ mit n + p ≥ 6 ist in Lean bewiesen (Ivanov), dass die Steigung über unendlichen Körpern genau n + p ist. Der Überschuss R − (n+p)m wächst sogar wie m^(1−1/(np−1)). Es gibt also keinen endlichen Block, der gegenüber (n+p)m spart.

Für (2,2) (Shitov) und für unser ⟨3,2,m⟩ gibt es solche Blöcke:
- Breite 16, Ersparnis 1, über jedem Körper;
- Breite 25, Ersparnis 2;
- Breite 99, Ersparnis 9; die Breiten 25 und 99 brauchen ein Körperelement außer 0 und 1.

Wegen der Subadditivität liegt die Steigung damit höchstens bei 54/11. Unten ist das Beste 165/34 bzw. 1626/335 (beide geprüft, B-043), dazu die Kandidaten 2626/541 und 18807/3874. Über F₂ ist R = 5m bis m = 15 plausibel (F₂-Strang, nicht vollständig gegengelesen), und erst der Block der Breite 16 spart.

Wir haben dafür keine Erklärung. **Was an (2,3) erlaubt Ersparnis, und was verbietet sie bei (2,4) oder (3,3)?** Gibt es ein Kriterium dafür, welche Blöcke sparen, wie viel sie sparen und unter welcher Körperbedingung? Folgt daraus eine begründete Vermutung für die exakte Steigung von ⟨3,2,m⟩, je Körperklasse? Oder ein Weg, die untere Steigung deutlich zu heben?

Wie du vorgehst, entscheidest du: Struktur der Pappus- und Desargues-Blöcke, Grenzrang, Geometrie der Ersparnis, Vergleich mit Ivanovs Untergrenzentechnik, Rechnungen an kleinen Blöcken oder etwas ganz anderes. Ein negatives Ergebnis ist ausdrücklich erwünscht, wenn es scharf ist. Das wäre etwa: „Ivanovs Technik scheitert bei (2,3) genau an X.“

## Material (Auswahl, nicht abschließend)

- `erkundung/lage-n2m.md` (Lagebild, neu geschrieben von Auftrag `opus-lagebild`; erst danach beginnen).
- `erkundung/literatur/begleitchat-lesung-ivanov-mmfield.md`; Ivanovs Repo github.com/AIV5/mmfield.
- `lean/MatMulRank/ChallengePappus.lean` (B-043: Blöcke, Schranken, `limit_bounds`) und die Prosa unter `lean/prosa/`.
- `erkundung/moonshots/chatgpt-desargues-potential-grenze.md` (Modell: „nicht unter 54/11“).
- `erkundung/moonshots/claude/fable-zweiter-term.md`, `erkundung/moonshots/astra-konstruktion/` (Grenzwert, Körperabstand, Schnittgeraden).
- `erkundung/LANDKARTE.md`, Strang 1.1 (untere Steigung) und 1.3 (Pappus).

## Form

- Deutsch.
- Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen (mit Fundstelle) oder vermutet.
- Vorne höchstens zehn Zeilen Kurzantwort, die Justus ohne Fachwissen versteht.
- Keine Statuswörter außer „vermutet“.
- Gescheiterte Ansätze kommen nach `versuche/`.
