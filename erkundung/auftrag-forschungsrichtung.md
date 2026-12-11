Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT und Claude Fable (unabhängig voneinander): die lohnendste Forschungsrichtung für n2m

Außerhalb der Stufen. Beide Modelle bekommen denselben Auftrag und sehen die Antwort des anderen nicht. Für Fable gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: nur `CLAUDE.md` und die beigefügten Dateien. ChatGPT liest dieselben Dateien im Repo `Justus42/matmul-rank-n2m`, Zweig `main`. Keine Repo-Änderung, keine Rechnung, kein Lean.

## Lesebasis

- `erkundung/lage-n2m.md`: das Lagebild, Stand nach m, offene Fälle, bewährte Werkzeuge.
- `erkundung/ideensammlung.md`
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`: Rahmen der allgemeinen Steigung, mit §5 „Was gescheitert ist“.
- `erkundung/steigung-fuenf/claude/fable-schnittterm-chi.md`: neuester Stand des Moonshot. Der χ-Weg ist erschöpft. Offen sind (NL₀), die Nichtlift-Vektoren mit T und N und die Netzstruktur (X3).
- `erkundung/char2-allgemein/claude/chatgpt-a11-rang2-operatorstarrheit.md`, nur §5 „Bilanz“: Stand bei A₁₁.

Lage, kurz: Für ⟨3,2,9⟩ entsteht ein Lean-Beweis in Paketen. Er ist das laufende Hauptprojekt, nicht Gegenstand dieses Auftrags. Die allgemeine Untergrenze ist 63/13·m (Lean). Steigung 5 ist das Fernziel.

## Ein Ziel

**Nenne die drei Forschungsrichtungen, die neben der Formalisierung von A₉ den größten erwarteten Ertrag haben, und ordne sie.**

Kandidaten, nicht abschließend:

- Moonshot weiterführen: (NL₀), T und N, Netz (X3), Hesse-Prüfstein.
- A₁₁ zu Ende bringen: glatter Rang-zwei-Fall mit d_q = 8, reduzibler Typ, L = 18.
- A₁₀ oder weitere einzelne m.
- Eine Steigung zwischen 63/13 und 5 auf einem anderen Weg als dem exakten Split-Fall.
- Etwas, das im Repo noch nicht steht.

Je Richtung höchstens eine halbe Seite:

1. **Ziel:** die Aussage, die am Ende stünde, und warum sie zählt. Gemeint ist ein neuer Einzelwert, eine neue Steigung oder ein Werkzeug.
2. **Chance:** grob in drei Stufen (gering, mittel, gut), mit Begründung aus dem Stand im Repo.
3. **Hauptrisiko:** die Stelle, an der es am wahrscheinlichsten hängt.
4. **Lokal-global-Test:** Hält der Ansatz einer Konstruktion stand, die alle lokalen Nullbedingungen und Rangbudgets erfüllt, aber keine echte bilineare Zerlegung ist? Gemeint sind Tensorpotenzen eines kleinen Bausteins, von denen man nur Wörter gleicher Ziffernsumme behält, wie bei der widerlegten Rangvermutung auf MathOverflow #265468. Welche globale Identität der echten Zerlegung (Brent-Gleichungen, Operatoren T und N, Quotientenbasis) trägt der Ansatz, die so eine Konstruktion nicht hat?
5. **Erster Auftrag:** ein konkreter, kleiner Schritt mit einem Ziel und einer Abbruchregel, und mit dem passenden Werkzeug: ChatGPT für Prosa, Claude Code für Rechnungen, Fable für schwierige Gegenlesungen und Beweisversuche.

Zum Schluss eine Zeile: Was sollte man **nicht** weiterverfolgen, und warum?

## Form

- Deutsch, höchstens drei Seiten, Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“. Keine Statuswörter.
- Keine neuen Beweise. Wo eine Einschätzung eine Rechnung braucht, nenne sie als ersten Auftrag.

**Abbruchregel:** Schreibe die Rangfolge zuerst und begründe danach. Plane das Denken so, dass Text übrig bleibt.
