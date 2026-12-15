Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (Astra 6.3, medium): offene Erkundung auf Fables Brückenbericht

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15).

## Ausgangslage

Fable hat für ⟨4,2,m⟩ und ⟨3,3,m⟩ eine gemeinsame Sprache gefunden: den Zeilenraum Row(ω) der Produktsyzygien eines Schnitts, mit den Brent-Gleichungen W·Φ(ω) = tr(ω)·id. Die Brückenaussage (BR) b₂ ≤ C·e gäbe in beiden Formaten eine Steigung über 6. Sie ist aber jeweils gleichwertig zur Steigung selbst. In 44 echten Lagen ist b₂ = 0, mit Störpaaren höchstens e/2 bzw. 3e/4. Keine bekannte Zerlegung liegt im Bereich e < m/36, in dem (BR) etwas aussagt.

## Lies

- `erkundung/fable-bruecke-schnitte.md`, ganz, besonders §§0, 3, 4, 7, 8 und 11
- `erkundung/bruecke-programme/` (LIESMICH, Programme, Ausgaben)
- nach Bedarf: `erkundung/n2n/chatgpt-moonshot-steigung-n4.md` §2 und §4.3, `erkundung/chatgpt-dimension-drei-gesamtbericht.md` Teile II–III, `erkundung/werkzeugregister.md`

## Aufgabe

Schau offen, was sich aus diesem Bericht und seinen Daten machen lässt. Du hast freie Hand beim Weg. Mögliche Richtungen, keine davon ist Pflicht:

- (BR) oder eine Abschwächung in einem Spezialfall beweisen, etwa an ⟨2,2,m⟩ als Kalibrierung (§11), oder für Zerlegungen mit einer zusätzlichen Struktur;
- ein Gegenbeispiel oder eine Familie suchen, in der b₂/e wächst. Das zeigt, dass (BR) falsch ist und eine andere Brücke nötig wäre;
- die Rechnung in den Bereich kleiner e/m bringen, etwa über Familien von Zerlegungen mit wachsendem m bei festem oder langsam wachsendem e;
- eine andere Größe finden, die auf den Daten besser trägt als b₂.

## Rahmen

- Rechnen erlaubt und erwünscht, Blöcke zu je höchstens 30 Minuten, höchstens drei. Kein Lean.
- Keine Arbeit an ⟨4,2,10⟩ bei Länge 62 und an ⟨4,2,5⟩.
- Neue Behauptungen so genau, dass ein anderes Modell sie gezielt prüfen kann. Gescheiterte Ansätze kommen in einen eigenen Abschnitt des Berichts.

## Form

Schreibe `erkundung/codex-astra-bruecke.md` selbst ins Repo, auf einem eigenen Branch von `main`, und öffne einen Pull Request an `main` (Titel ohne Urteil). Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang höchstens fünf Kernaussagen, jede markiert als „hergeleitet“, „übernommen (Quelle)“, „vermutet“, „Rechnung“ oder „offen“. Programme und Ausgaben dürfen unter `erkundung/codex-astra-bruecke-programme/` in denselben Pull Request. Keine anderen Dateien ändern.
