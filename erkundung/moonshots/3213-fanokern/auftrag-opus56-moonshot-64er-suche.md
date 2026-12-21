Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot an Claude Code (Opus 5.6, Effort medium): ein binärer 64er für ⟨3,2,13⟩ in den Restzeilen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders `V-FB-flip-bewertung.md` und `V-M13-beweisarchitektur.md`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus56-moonshot-64er-suche`.

## Lage

R_F₂(⟨3,2,13⟩) ist 64 oder 65. Ein binärer 64er müsste das Profil 13.3 haben, im Zweig g = 0, θ ≥ 1, mit π′ ≥ 2 (π′ = 1 ist ausgeschlossen und gegengelesen: `erkundung/moonshots/3213-fanokern/gegenlesung-13-3-pi-eins.md`). Bei π′ = 2 bleiben 41 numerische Zeilen mit κ₀ ≥ 8 (`chatgpt-13-3-pi-zwei-rest.md`, `referenz/rest.jsonl`), bei κ₀ = 8 mit sehr enger Struktur. Die Ausschlussarbeit läuft bei ChatGPT.

## Ziel (Moonshot, hohes Risiko)

**Von der anderen Seite her suchen:** einen binären 64er für ⟨3,2,13⟩ konstruieren oder einzelne Restzeilen durch eine vollständige Suche leeren. Der Weg ist frei: Flip-Graph-Wanderungen mit Zwangsbedingungen aus dem Profil (`erkundung/flipgraph/`), ein SAT- oder ILP-Ansatz über F₂ für eine feste Restzeile, eine Hebung aus Schnitten (der dichte Dreierschnitt gibt einen reinen 50er der Breite 10) oder ein eigener Ansatz. Ein Treffer wird mit Fables `fable-beweisarchitektur-m13/spann.py` und einem vollständigen Brent-Test geprüft. Eine Suche, die nur „nichts gefunden“ liefert, ist ein Ergebnis, wenn sie sagt, was sie abdeckt.

Externe Werkzeuge nur nach der Lizenzregel (`CLAUDE.md` Regel 10, Protokoll 11.3); nenne sie mit Version.

**Abbruchregel:** höchstens zehn Rechenblöcke. Ergänze `versuche/`.

## Lieferung

`erkundung/moonshots/3213-fanokern/opus56-moonshot-64er-suche.md`, Programme und Ausgaben unter `erkundung/moonshots/3213-fanokern/opus56-moonshot-64er-suche/` mit `run.sh`. Ein gefundener 64er zusätzlich als Faktorliste. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Keine Statuswörter außer „vermutet“. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
