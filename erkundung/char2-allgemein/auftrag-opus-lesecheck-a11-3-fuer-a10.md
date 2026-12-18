Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Lesecheck, ob der Tangentensatz A11-3 bei A₁₀ ansetzt

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main` beim Start. Nenne den Commit.

Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15). Kein Beweisversuch, nur ein Lesecheck. Du bekommst kein erwünschtes Ergebnis.

## Hintergrund

Opus' Vor-Scan (`erkundung/opus-vorscan-ideensammlung.md`, Empfehlung 3 und Tabellenzeile 5) schlägt vor zu prüfen, ob der Tangentensatz A11-3 bei A₁₀, L = 17, an der offenen Stelle (G1*) ansetzt. Der Satz ist für A₁₁ gegengelesen (`erkundung/char2-allgemein/claude/neon-gegenlesung-a11-tangentensatz.md`: trägt) und kommt in den A₁₀-Berichten vom 17.12. nicht vor.

## Gegenstände

- **A11-3:** `erkundung/char2-allgemein/claude/chatgpt-a11-operatorstarrheit.md` (Satz A11-3 und seine Voraussetzungen), mit der Gegenlesung von Neon.
- **A₁₀ bei L = 17:** `erkundung/char2-allgemein/opus-a10-g1.md` (Satz 4, offene Stelle (G1*), κ_ω, Kubikrang 10, §§4, 7, 10), dazu nach Bedarf `opus-a10-i1.md` und die dort genannten Eingänge.

## Fragen

1. Was genau setzt A11-3 voraus (insbesondere „reine Kubik κ aus einer linearen Ergänzungssyzygie“), und was folgert er?
2. Liegt diese Voraussetzung bei A₁₀, L = 17 im Zweig von (G1*) vor? Wenn ja, mit welcher Zuordnung der Objekte; wenn nein, welche Voraussetzung fehlt?
3. Falls sie vorliegt: Was würde A11-3 dort liefern, und schließt das (G1*) ganz, teilweise oder gar nicht?

## Form

Eine Datei `erkundung/char2-allgemein/claude/opus-lesecheck-a11-3-fuer-a10.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, oben eine Tabelle (Frage, Antwort, Belegstelle). Höchstens etwa zwei Seiten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil und ohne Zahlen.
