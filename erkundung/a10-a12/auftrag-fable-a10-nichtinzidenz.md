Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Fable, Effort high): A₁₀, Nichtinzidenz

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, bevor du einen Ansatz beginnst.

## Lage

Ziel ist R(⟨3,2,10⟩) ≥ 50. Bei 2 ≠ 0 bleibt nur das Profil A₁₀ (L = 18). Opus hat den Stand frisch zusammengetragen: `erkundung/a10-a12/opus-bestandsaufnahme-a10-a12.md`, vor allem §2.2 und §9.

Nach dieser Bestandsaufnahme stecken alle bisherigen Ansätze an derselben Stelle fest, der Nichtinzidenz (Chart (f) in `erkundung/char2-allgemein/chatgpt-a10-chart-landkarte.md`, §4). Gemeint ist: mindestens ein s_ω ≠ 0 bei D = Fk, also Haushalt (8,1), mit mindestens einem Träger aus vier oder mehr Punkten.

Dieselbe Nichtinzidenz ist auch in Charakteristik 2 der Rest, bei L = 17 und bei L = 18. Für den Fall gibt es kein Werkzeug: Der Quotientenabstieg ist bei L = 18 verbaut, und der Q4-Wurzeltest ist dort leer (`versuche/V-A10-Q4-wurzelwerte.md`).

## Frage

Finde einen Weg durch die Nichtinzidenz, oder zeige, warum es dort keinen gibt.

Den Weg wählst du selbst. Erlaubt ist auch:
- den Kartenbaum umzubauen;
- auf eine Unterscheidung zu verzichten, die sich als unnötig erweist;
- den Fall von einer ganz anderen Seite anzugehen.

Opus nennt als mögliches Vorbild die Trägerschranke aus `erkundung/char2-allgemein/chatgpt-b11-mischrang-folgeangriff.md`. Ein Argument, das zugleich die Reste in Charakteristik 2 erfasst, wäre besonders wertvoll.

Ein Teilergebnis ist ebenfalls willkommen: ein neues Lemma, eine Reduktion auf einen kleineren Fall, ein Gegenbeispiel zu einer stillschweigenden Annahme. Dann sag klar, was es leistet und was fehlt.

## Lieferung

Ein Bericht `erkundung/a10-a12/fable-a10-nichtinzidenz.md` mit einer Liste aller Eingänge, die das Argument braucht, damit eine spätere Gegenlesung sie einzeln prüfen kann. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Rechnungen gehören als Skript ins Repo. Gescheiterte Ansätze legst du in `versuche/` ab.

Arbeite auf einem eigenen Zweig und öffne einen eigenen Pull Request an `main`, Titel mit der Auftragsnummer `fable-a10-nichtinzidenz`.
