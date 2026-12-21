Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung Dot, binärer Abstieg und Ausschluss von 13.5

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 14, 15). Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-gegenlesung-binaerer-abstieg`.

## Gegenstand

Dots `erkundung/moonshots/3213-fanokern/chatgpt-3213-modulprofil-13-5-ausschluss.md` mit Prüfer `chatgpt-3213-modulprofil-13-5-ausschluss/pruefer.js` (vom Begleitchat ausgeführt, Zahlen wie im Bericht). Behauptung: Das binäre Profil 13.5 bei m = 13, Länge 64, ist leer. Kern ist der neue **binäre Abstieg** (§2): Bei d = 0 mit fehlerfreien FE-Identitäten haben H und die Ergänzungsrichtung τ in J = HP₁ ⊕ Fτ eine binäre Basis (Raum 𝓜, Identitäten (1)). Danach ist der augmentierte Rangtest (§3) eine endliche Aufzählung mit Maximum 12 statt 15. Derselbe Testtyp blieb bei m = 19 ohne Ausschluss (`erkundung/char2-allgemein/chatgpt-m19-f2.md`, von dir im Anhang von `opus-gegenlesung-m18.md` teilweise gelesen).

## Teil 1: Urteil (zuerst und vollständig)

Für jeden Punkt: trägt, trägt mit Präzisierung, oder Lücke (genaue Stelle, wenn möglich Gegenbeispiel).
1. §1: Stehen die übernommenen Eingänge an den genannten Stellen und gelten sie bei (v, g, d, e, h*, n, s) = (4, 1, 0, 0, 3, 4, 0)? Wo stehen sie in Lean (deine Pakete, Hauptbaum)?
2. §2, binäres H: 𝓜 ⊗ F ≅ H, besonders die Bedingung auf Y und die Rückkehr zur ursprünglichen äußeren Basis.
3. §2, binäre Ergänzung: die Identitäten (1) als Polynomidentitäten, die Isomorphie zu J, die Eichungen, und dass ein binärer Vertreter außerhalb der Eichungen keine Nichtnullbedingung verliert.
4. §3: direkte Summe der Punktkerne (Dimension 4 oder 3 plus Komplement), Parallelitätsbedingungen, die augmentierte Zeile und die Aussage, dass die binären Zeilen des Prüfers bis auf Skalare alle tatsächlichen Zeilen enthalten.
5. Der Prüfer: Testet er genau das? Lass ihn laufen.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte, insbesondere ob der binäre Abstieg das straffe Tupel bei m = 19 (Länge 93) oder die Profile 13.3, 13.7 erreicht. Keine ausgeführten Beweise.

## Lieferung

- Ein Bericht `erkundung/moonshots/3213-fanokern/opus-gegenlesung-binaerer-abstieg.md`, eigene Programme mit Ausgaben in `opus-gegenlesung-binaerer-abstieg/`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
