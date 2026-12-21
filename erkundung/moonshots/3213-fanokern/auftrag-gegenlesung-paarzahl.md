Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung der Paarzahl β ≥ 20 für 13.3

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 14, 15). Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `gegenlesung-paarzahl`.

## Gegenstand

`erkundung/moonshots/3213-fanokern/chatgpt-straffe-kette-13-3.md` §2.1: die Paarzahl β ≥ 22 + u + d_Ω − 2q_Ω ≥ 20 für das Nichtmodulprofil (ℓ, h, k) = (12, 9, 40), insbesondere die Schritte 1 bis 3 zu dim W = dim M (Eigenblöcke, Zeilenrang je Block) und die anschließende Zählung der Einzel-, Paar- und Dreierblöcke. Die Gegenlesungen von π′ = 1 und π′ = 2 (`gegenlesung-13-3-pi-eins.md`, `gegenlesung-13-3-pi-zwei.md`, gleicher Ordner) haben diese Schritte nur gelesen; bei π′ ≥ 3 werden sie tragend. Übernommene Eingänge (Rahmenidentitäten, Brent-Zerlegung F⁶⁴ = S ⊕ Θ(J³), Opus' Abgleich der Paarbegriffe) prüfst du nur auf den Anschluss.

## Teil 1: Urteil (zuerst und vollständig)

Für jeden Schritt: trägt, trägt mit Präzisierung, Lücke (genau benannt) oder falsch (mit Gegenbeispiel). Stichproben mit eigenem Code (etwa an bekannten binären 65ern oder an kleinen Modellen) sind erwünscht. Danach ein Gesamturteil zu β ≥ 22 + u + d_Ω − 2q_Ω und zu den Folgerungen für π′ ≥ 3 aus deinem Teil 2 der Gegenlesung von π′ = 2.

## Teil 2: Was sich ergibt (höchstens drei Punkte, vermutet)

Keine ausgeführten Beweise.

**Abbruchregel:** höchstens sechs Rechenblöcke.

## Lieferung

`erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl.md`, eigene Programme unter `erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl/`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Keine Statuswörter außer „vermutet“. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
