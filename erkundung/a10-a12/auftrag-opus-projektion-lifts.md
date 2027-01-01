Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): C₁₂, Nachbau der Projektionsschritte und Gegenlesung des E₁₁-Zwillings

Auftragsnummer: `opus-projektion-lifts`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md` und `versuche/`. Keine Subagenten, keine Fremdmodelle. Rechenblöcke höchstens 30 Minuten.

## Lage

R₂(⟨3,2,12⟩) = 60 und R₂(⟨3,2,13⟩) = 65 über F₂ sind Eingänge E5 und E6 der Wegdatei zur 70 (`erkundung/weg-siebzig.md`). Beide stehen auf der C₁₂-Kette. Die Gegenlesung `erkundung/a10-a12/opus-gegenlesung-m12-ohne-e11.md` nennt dort zwei Vorbehalte, die sich ohne Lean ausräumen lassen:

- **V2:** Die Projektionsschritte in `erkundung/a10-a12/chatgpt-c12-gemeinsamer-lift/projection.cpp` (gemeinsamer Lift, Matrixraum ⟨160, 1⟩) und `erkundung/a10-a12/chatgpt-c12-atomreste/trio.cpp` (Atomreste) sind nur nachgelaufen, nicht unabhängig nachgebaut. Die Lifts selbst hast du in #1956 nachgebaut (`opus-nachbau-c12-lifts.md`); den Projektionsschritt hast du dort übernommen.
- **V1:** Der Teilfall (11,21), u = 1, (d_Ω, q_Ω) = (1,1), ℓ₀ = 1, ℒ ⊂ HP₂ in `chatgpt-c12-f2-e11-hebel.md` §3 schließt mit demselben Muster wie `chatgpt-e11-f2-letzter-datensatz.md` §§3–5. Dieser Absatz ist nicht gezielt gegengelesen.

Dazu: `antigravity-gegenlesung-c12-lift-atome.md` (Punkte L2, A1a), `chatgpt-c12-gemeinsamer-lift.md`, `chatgpt-c12-atomreste.md`.

## Ziel

1. **Nachbau V2:** Baue beide Projektionsschritte aus der Prosa unabhängig nach, in eigenem Code (Python oder C++), ohne die abgelegten Programme zu übernehmen. Vergleiche mit den abgelegten Ausgaben. Nenne jede Abweichung mit Zeilenangabe.
2. **Gegenlesung V1:** Prüfe den Absatz zu (11,21), u = 1, ℓ₀ = 1 in Hebel §3 Schritt für Schritt. Stelle fest, ob er das Ergebnis E₁₁ benutzt oder nur die Methode.

Abbruchregel: Stößt der Nachbau auf eine Stelle, die die Prosa nicht festlegt, schreibe sie auf und baue mit der naheliegenden Lesart weiter. Kostet ein Teil mehr als drei Rechenblöcke, liefere den anderen und beschreibe den Rest.

## Form

Bericht `erkundung/a10-a12/opus-projektion-lifts.md` mit Programmen in `erkundung/a10-a12/opus-projektion-lifts/` (mit `run.sh` und `SHA256SUMS`). Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“

- **Teil 1, Urteil zuerst und vollständig:** V2 und V1 je „trägt“, „trägt mit Präzisierung“ oder „trägt nicht“, mit Begründung.
- **Teil 2, Was sich ergibt:** höchstens drei vermutete Punkte (neue Ideen, übersehene Werkzeuge, nächste Fragen), keine ausgeführten Beweise.

Keine Statuswörter außer vermutet, behauptet, geprüft, widerlegt, aufgegeben. Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
