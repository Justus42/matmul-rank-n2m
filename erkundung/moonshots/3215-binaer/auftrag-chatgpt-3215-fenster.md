Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): binärer 74er für ⟨3,2,15⟩ in den 5D-Fenstern

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als **eine .md-Datei**, Programme und Ausgaben als ZIP.

## Lage

Dein Bericht `erkundung/moonshots/3215-binaer/chatgpt-3215-binaerer-79er-schnitt.md` (Prüfer unter `pruefer/`, vom Begleitchat in Teilen nachgelaufen): Alle Schnitte der fünf binären 79er auf m = 15 geben höchstens 75. Lokale Neuzerlegung in linken Teilräumen bis Dimension 4 spart nichts. In Dimension 5 bleiben 21 Fenster mit zulässigem Belegungsvektor für ein Produkt weniger (9 aus s0, 12 aus s2). Die negativen Fälle dort hat nur der MILP-Solver gemeldet.

Warum es zählt: Über Körpern mit mindestens drei Elementen ist R(⟨3,2,15⟩) = 74. Über 𝔽₂ ist offen, ob 74 erreicht wird. Ein binärer 74er würde zeigen, dass 5m über 𝔽₂ spätestens bei m = 15 bricht.

## Frage

Lässt sich in einem der 21 überlebenden Fenster der fest vorgegebene Teiltensor mit einem Produkt weniger zerlegen, binär? Beginne mit dem 41er-Fenster des Lean-Exports (s0), dann die 43er-Fenster von Q11 (s2).

- Findest du eine Zerlegung: Setze sie in den 75er ein, prüfe den ganzen 74er mit der Brent-Identität und liefere ihn als Bitkodierung wie in `*.best`.
- Findest du keine: Schließe jedes Fenster exakt aus (kein MILP-Negativ als einziger Beleg) oder sage genau, welches offen bleibt.

**Abbruchregel:** Nach den 21 Fenstern ist Schluss. Keine weiteren 79er, keine Flips, keine größeren Fenster.

## Lieferung

Ein Bericht `chatgpt-3215-fenster.md` mit Tabelle je Fenster (Herkunft, Größe, Ergebnis, Beleg), dazu ein ZIP mit Programmen, Ausgaben und gegebenenfalls dem 74er. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Keine Statuswörter außer „vermutet“.
