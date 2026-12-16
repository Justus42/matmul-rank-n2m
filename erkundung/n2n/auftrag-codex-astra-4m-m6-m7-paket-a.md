Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (Astra 6.3, medium): ⟨4,2,6⟩ und ⟨4,2,7⟩, Paket A: konstante Zustände und Scheiben mit hohem Sternrang, s ≤ 1

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15) und `versuche/`.

## Ausgangslage

Für ⟨4,2,m⟩ ist R ≥ 6m + 3 bei m ≥ 8 in Prosa hergeleitet und gegengelesen. Bei m = 8 und 9 hast du die letzten Reste geschlossen (`erkundung/n2n/codex-astra-rest-4m.md`; Gegenlesungen #1336 und #1337, Reparatur des Zähllemmas §4.1). Bei m = 6 (Länge 38) und m = 7 (Länge 44) wäre 6m + 3 exakt.

Opus hat die Restlisten mit allen neuen Werkzeugen vorsortiert: `erkundung/n2n/opus-vorsortierung-4m-m6-m7.md`, mit Programm und Ausgabe im gleichen Ordner. Dieses Paket umfasst die Zustände aus dort §5, Paket A (27 Zustände bei m = 6 und 11 bei m = 7). Die genauen Zustände nach (Δ, γ, q, t) stehen in `ausgabe.txt`.

**Kern der Schwierigkeit (nach Opus):** Bei s ≤ 1 versagen FR-konstant, Q20, HH und VZ. Übrig bleibt nur die Wurzelzählung auf R oder R⁺ mit dim R_{v,x} = l − ρ ≥ 2. Astra §5 und die Eigenwerttechnik decken die Lagen l − ρ = 2t und l − ρ = 2t − 1 ab. Neu gebraucht werden ein Ersatz für die Faser bei einer Lücke ≥ 2 und ein Ersatz für Y_* ≅ X bei s = 0. Die Δ = 1-Zustände müssen über die Hülle (e ≤ 2 bei γ = 0) auf dieselbe Rechnung zurückgeführt werden.

## Aufgabe

Schließe so viele Zustände des Pakets wie möglich aus. Den Weg wählst du selbst. Wo ein Argument aus m = 8 oder 9 sich mit neuen Zahlen überträgt, rechne die Zahlen aus und nenne die Quelle, statt den Beweis neu zu schreiben. Wo ein Werkzeug fehlt, benenne genau, was fehlt. Ein kleines Testmodell über GF(2) oder GF(3), das einen Beweisweg ausschließt, ist ebenso nützlich wie ein Beweis. Ein Modell, das B4 mit allen 38 bzw. 44 Zeilen erfüllt, wäre eine echte Zerlegung; sag das dann ausdrücklich.

## Material

Unter `erkundung/n2n/`:
- die Vorsortierung (oben),
- dein Bericht `codex-astra-rest-4m.md` mit `opus-gegenlesung-astra-rest-4m.md` und `antigravity-neon-gegenlesung-astra-rest-4m.md` (wegen der Reparatur),
- die Restberichte `opus-rest-4m-*.md` und `antigravity-rest-4m-m8*.md` mit ihren Gegenlesungen,
- die Pakete `chatgpt-4m-paket-a8-*.md` und `-a9-*.md`,
- die Familie `chatgpt-familie-4m-einheitlich.md`.

## Regeln

- Höchstens zwei Ansätze je Zustandsgruppe. Eine Teilantwort ist zulässig.
- Kennzeichne jede Aussage als hergeleitet, übernommen (mit Quelle), vermutet oder offen.
- Neue Lemmata schreibst du vollständig aus, auch für Charakteristik 2.
- Rechnen ist erlaubt, je Block höchstens 30 Minuten.
- Programme legst du unter `erkundung/n2n/codex-astra-4m-m6-m7-paket-a/` ab, mit Aufruf und Ausgabe.
- Gescheiterte Ansätze legst du nach Regel 7 unter `versuche/` ab.

## Form

Bericht `erkundung/n2n/codex-astra-4m-m6-m7-paket-a.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang höchstens fünf Kernaussagen, jede markiert. Am Ende eine Tabelle der Zustände, die danach noch offen sind.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien außer dem Programmordner und einer Datei unter `versuche/`.
