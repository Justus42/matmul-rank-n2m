Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT-6.2 Astra): Sechzehner-Satz, zweiter Anlauf mit Lemma S

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `astra-sechzehner-zwei`. Lies `CLAUDE.md` und `versuche/`, vor allem die Regeln 3, 5, 6, 7, 9, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Frage

Wie im ersten Anlauf: Ein Verfahren für ⟨3,2,m⟩ über F₂ habe die Länge 5m − 1. Folgt m ≥ 16? Auch eine allgemeinere Form ist willkommen, etwa „Ersparnis k erzwingt m ≥ 16k“. Teilergebnisse zählen.

## Stand nach deinem ersten Anlauf

Dein Bericht ist `erkundung/moonshots/astra-sechzehner.md`. Die Gegenlesung `erkundung/moonshots/opus-gegenlesung-starre-astra.md`, Teil 1B, kommt zu diesem Urteil:
- **§1–3 tragen:** Bei Rangverlust Δ ≤ 1, also insbesondere bei θ ≤ 1, gelten V1′ und V1. Außerdem gilt 2h* ≥ b − a + Δ.
- **Der Zeuge ist gültig.** Er widerlegt V1′, V1 und V2 in ihrer wörtlichen Allgemeinheit. Er verletzt aber Lemma S, sobald k ≥ 1 ist, und sagt deshalb nichts über Verfahren mit positiver Ersparnis.
- **Formale Lücke im Prüfer:** `check.py` gibt sein Gesamturteil ohne Vergleich mit `reference.txt` ab.

In Teil 2 schlägt die Gegenlesung drei konkrete Wege vor:
1. **V1′, V1 und V2 mit Lemma-S-Zusatz:** Gilt Lemma S mit positiver Ersparnis, also f(U) ≤ 2j − k + 1, dann ist α = τ = λ = 0. Ein möglicher lokaler Satz dafür: Fehlerrang ≥ 2 erzwingt f(U) > 2j für den Rechtsspann U des Fehlerträgers. Im Zeugen liegen sieben Pfade über einem dreidimensionalen Rechtsraum.
2. **a = d_Ω + q:** Daraus folgt Δ ≤ min(θ, e₀, d_Ω + q). Neu wäre der Fall θ ≥ 2 mit u ≥ 1 und d_Ω + q ≤ 1. Welche Zweige der Profile mit d = 1 (E₁₁, C₁₂, 14.7, 15.9) lassen eine solche Basis zu?
3. Die Koeffizientenform von Lemma S. Sie gehört zum Fall g = 10 bei 14.3 und ist hier nur Werkzeug.

Weitere Werkzeuge, die nicht an m hängen, sind seitdem dazugekommen oder gegengelesen:
- Slotcode und Farbpreis (`erkundung/char2-allgemein/chatgpt-14-3-h5-ungesaettigt.md`, gegengelesen);
- Antigravitys Zweifarbenlemmas (`antigravity-saettigungsstarre.md`, gegengelesen);
- Lemma R (`opus-14-3-h6-rest.md`, gegengelesen);
- Dots K₃,₂-Kern einer Zweifarbenrelation (`chatgpt-14-3-h4-gruppencode.md`, nicht gegengelesen).

## Rahmen

Den Lösungsweg wählst du selbst. Naheliegend ist, mit Teil 2, Punkt 1 zu beginnen: den lokalen Satz rechnend an deinem Zeugen und an Varianten testen, dann beweisen.
- **Eingänge:** wie im ersten Auftrag `auftrag-astra-sechzehner.md`, dazu die gegengelesenen Werkzeuge oben. Die R₂-Werte bei 10 bis 15 und die Fallanalysen dahinter sind kein Eingang. Hängt ein Schluss an einem nicht gegengelesenen Werkzeug, kennzeichne das.
- **Unwahrscheinliche Wege** sind ausdrücklich erwünscht.
- **Abbruch:** Kommst du nicht weiter, benenne die genaue Hängestelle und lege die gescheiterten Ansätze unter `versuche/` ab.
- **Lean:** Nenne am Ende kurz, welche Teile deines Arguments in Lean einfach wären und welche schwer.

## Lieferung

- `erkundung/moonshots/astra-sechzehner-zwei.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang eine Tafel der Ergebnisse. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Falls gerechnet wird: `erkundung/moonshots/astra-sechzehner-zwei/` mit POSIX-`run.sh`. Bedingungen: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, mindestens eine absichtlich verfälschte Gegenprobe. Der Prüfer vergleicht seine Ausgabe **selbst** mit der Referenz und endet sonst mit einem Fehler.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `astra-sechzehner-zwei` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
