Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Teilmodell für den Typ 63 + 29 bei ⟨3,3,15⟩, Δ = 0

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main` beim Start. Nenne den Commit.

Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15). Rechenblöcke höchstens 30 Minuten, höchstens drei. Kein Lean.

## Hintergrund

Dot hat den Rand Δ = 0 bei ⟨3,3,15⟩ in vier Runden auf einen Typ eingeengt (`erkundung/moonshots/chatgpt-m3e-delta-null.md`, `chatgpt-m3f-gesaettigt.md`, `chatgpt-m3g-rang-drei.md`, `chatgpt-m3h-gradbilanzen.md`; M3e–M3g von dir gegengelesen: `opus-gegenlesung-m3e-m3g.md`). Jede Runde fügt notwendige Bedingungen hinzu, keine schließt den Typ. Wie in deinem M3 (`opus-m3-rand-333.md`) soll ein rechnerisches Teilmodell zeigen, ob die Bedingungen gemeinsam erfüllbar sind.

## Aufgabe

1. Stelle die notwendigen Bedingungen aus M3e–M3h als Liste zusammen (Randdaten, 21 Klassen mit je drei Termen, 29 gemischte Terme, fester Kern Θ(Q) der Dimension 24, Linksränge, keine reine Abbildung, Sektorzerlegung, Gradbilanzen, Rechtsbedingungen bei d = 14 und d = 15, (1) aus M3h).
2. Baue über einem endlichen Körper F_P ein Teilmodell, das möglichst viele davon zugleich erfüllt, und prüfe exakt, welche erfüllt sind. Kennzeichne, welche Bedingungen das Modell gar nicht abbildet.
3. Ergebnis: Entweder ein Modell, das alle Bedingungen aus M3e–M3h erfüllt (dann bringen weitere Zählungen dieser Art nichts, und es fehlt Brent in Richtungen außerhalb des Modells), oder eine Bedingung, an der jeder Konstruktionsversuch scheitert, mit Grund.

## Form

Eine Datei `erkundung/moonshots/opus-m3i-teilmodell.md` mit Programmen im Anhang, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, oben eine Tabelle (Bedingung, modelliert ja/nein, erfüllt ja/nein). Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil und ohne Zahlen.
