Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Fable, Effort high): Was trägt die F₂-Maschine über anderen Körpern?

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`.

## Lage

Über F₂ ist A₁₀ ausgeschlossen. Der Ausschluss steht in `erkundung/a10-a12/codex-astra-a10-f2-aufzaehlung.md` und wurde zweimal gegengelesen, ohne falschen Schritt: `antigravity-gegenlesung-farben.md` und `opus-gegenlesung-f2-kette.md`, beide im selben Ordner. Damit wäre R_F₂(⟨3,2,10⟩) = 50.

Der Ausschluss benutzt drei Dinge, die nur über F₂ gelten:
- **Lemma F**, der binäre Frobenius-Schritt (`opus-binaerer-schritt-m10-12.md`, §1). Er bricht schon über F₄ (§4 dort).
- **Endlich viele Y-Punkte.** Die Y-Punkte liegen auf den sieben Fano-Punkten.
- **Drei Farben.** Die drei inneren Richtungen geben genau drei Farben.

Über anderen Körpern ist A₁₀ weiter offen. Bei 2 ≠ 0 hängt alles an der Nichtinzidenz, also deinem eigenen Bericht `fable-a10-nichtinzidenz.md`. In Charakteristik 2 allgemein hängt es an L = 17 und L = 18.

## Frage

Welche Teile der F₂-Maschine lassen sich über andere Körper heben, und bringt das A₁₀ über einem weiteren Körper oder über allen Körpern voran?

Den Weg wählst du selbst. Mögliche Richtungen:
- endliche Körper F_q mit q + 1 Farben und den Punkten von PG(2,q);
- Charakteristik 2 allgemein;
- eine Fassung der Farbzerlegung, die nicht an endlich viele Punkte gebunden ist. Gemeint ist zum Beispiel eine Fassung, die mit den Eigenräumen von T und N arbeitet statt mit binären Werten, und damit auch deine Nichtinzidenz träfe.

Ein Ergebnis für einen einzelnen weiteren Körper, etwa F₃ oder F₄, ist ebenfalls wertvoll. Dasselbe gilt für eine klare Begründung, warum die Maschine wesentlich an F₂ hängt.

## Lieferung

- Ein Bericht `erkundung/a10-a12/fable-farben-jenseits-f2.md` mit einer Liste aller Eingänge. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Rechnungen als Skript ins Repo.
- Gescheiterte Ansätze legst du in `versuche/` ab.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `fable-farben-jenseits-f2`.
