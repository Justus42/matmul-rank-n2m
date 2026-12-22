Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Fable, Effort high): ein einheitlicher Schluss für den Rest von 13.3

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `fable-13-3-rest`.

## Frage

Ist R_{F₂}(⟨3,2,13⟩) = 65? Nach deiner Beweisarchitektur (`erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md`) bleibt nur das Profil 13.3, Zweig g = 0, θ ≥ 1.

## Stand

Alle Dateien unter `erkundung/moonshots/3213-fanokern/`. Die Lesenotiz `begleitchat-lesenotiz.md` fasst jeden Bericht zusammen.

- **Gegengelesen:** π′ = 1, 2 und 5 fallen. Die Paarzahl trägt, präzisiert zu p = 24 − q_Ω − c (`gegenlesung-paarzahl.md`). Die Dreierpakete tragen (`gegenlesung-13-3-pi-drei-kern.md`). Bei π′ = 4 tragen der Ausschluss von θ = 1, der Binärzweig bei max β_c ≤ 8 und die Acht-Slot-Bilanz (`gegenlesung-13-3-pi-vier-werkzeuge.md`).
- **π′ = 4:** Es bleiben (u, d_Ω, q_Ω) = (0, 1, 1), θ = 2, zwei Dreierpakete, 21 Graphpaare und **71 numerische Zeilen** von κ₀ = 8 bis κ₀ = j = 0, mit 3 955 Breitensignaturen (`chatgpt-13-3-pi-vier-rest/ref/rest-general.jsonl`). Dots letzte drei Berichte (`chatgpt-13-3-pi-vier-theta-zwei.md`, `chatgpt-13-3-dambrosio-transfer.md`, `chatgpt-13-3-pi-vier-rest.md`) haben zusammen zwei Zeilen geleert. Ihre Werkzeuge greifen am Achterrand, wo die inaktiven Endpunkte die Rechtsräume festlegen. Bei kleinem κ₀, also mit vielen aktiven Ω, greifen sie kaum.
- **π′ = 3:** drei Nebentupel, κ₀ ≤ 9, 111 Zeilen (`chatgpt-13-3-pi-drei/refs/rest.jsonl`). Am Zweig (0, 0, 1) arbeitet Opus über den reinen 60er-Quotienten (`auftrag-opus-13-3-pi-drei-quotient.md`).
- Kein binärer 64er in den bisher abgesuchten Familien (`opus56-moonshot-64er-suche.md`).

## Ziel

Ein Schluss, der **viele Zeilen auf einmal** trifft statt Zeile für Zeile, besonders bei kleinem κ₀. Ein möglicher Hebel: Bei κ₀ = 0 sind alle 16 Ω aktiv, mit verschiedenen Schlüsseln und zwei Paketen. Vielleicht ist genau dort eine Zählung über Schlüssel, Keilraum und Normalenpreis am stärksten. Den Weg wählst du frei, auch einen ganz anderen. Das gilt auch für eine Konstruktionssuche, falls du einen 64er für möglich hältst. Wenn dein Schluss auch π′ = 3 trifft, umso besser.

**Abbruchregel:** höchstens zehn Rechenblöcke. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Gelingt kein Ausschluss, zerlege den Rest in Schritte, die andere Agenten einzeln bearbeiten und prüfen können.

## Lieferung

- Bericht `erkundung/moonshots/3213-fanokern/fable-13-3-rest.md`.
- Programme mit Ausgaben und `run.sh` unter `fable-13-3-rest/`.
- Gescheiterte Ansätze nach `versuche/`.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
