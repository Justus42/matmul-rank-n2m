Außerhalb der Stufen, ungeprüft, kein Status.

# M3, Auftrag an Opus (Claude Code, Effort medium): Gegenmodell oder Hindernis am Rand ⟨3,3,15⟩

Repo: github.com/Justus42/matmul-rank-n2m. Lies `CLAUDE.md`. Ein Auftrag, eine Datei.

## Ausgangslage

R(⟨3,3,m⟩) ≥ 6m + 3 gilt (gegengelesen) ab m = 16. Bei m = 15 bleiben zwei Ränder (`erkundung/format-npm/chatgpt-333-unter-16.md`, Dot):
- Δ = 0, t = 5, j = 21, 21 gewöhnliche Klassen vom Gewicht eins; an jeder Klassenebene gemeinsames Kernprofil des Schnittenbüschels.
- Δ = 1, t = g = 3, j = 22, l = 17, b = 3, k = 5, 3 ≤ u ≤ 6; Spann der rohen rechten Faktoren im Ausnahmeblock genau V_K* ⊗ U*, dim U* = 5; 19 gewöhnliche Klassen.
Dot zeigt, dass die bisherigen Zählungen allein keinen Widerspruch liefern (Büschelzeuge §3), aber nicht, dass ein Verfahren existiert.

## Aufgabe

Prüfe rechnerisch, ob es über einem endlichen Körper (z. B. F_p mit großem p) ein **Teilmodell** gibt, das alle in Dots Bericht und in `chatgpt-333-schwelle-16.md` benutzten notwendigen Bedingungen zugleich erfüllt, für den Rand Δ = 1 (wenn Zeit bleibt Δ = 0). Ziel ist entweder ein solches Teilmodell (dann ist klar, welche zusätzliche Brent-Information ein Beweis braucht) oder eine Bedingungskombination, die rechnerisch unerfüllbar ist (dann ist das ein Hinweis auf den fehlenden Beweisschritt). Kein Anspruch auf ein echtes Verfahren der Länge 92.

## Rahmen

Rechnen in Blöcken zu je höchstens 30 Minuten, höchstens drei. Kein Lean. Schreibe ausdrücklich, welche Bedingung modelliert ist und welche nicht.

## Form

Bericht `erkundung/moonshots/opus-m3-rand-333.md`, Programme im Anhang. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Höchstens fünf Kernaussagen am Anfang mit Belegart. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil und ohne Zahlen.
