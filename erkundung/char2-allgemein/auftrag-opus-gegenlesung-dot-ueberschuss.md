Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung von Dots äußerem Punktpreis bei 14.3, H3a

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-gegenlesung-dot-ueberschuss`. Lies `CLAUDE.md`.

## Lage

Dots Bericht `erkundung/char2-allgemein/chatgpt-14-3-ueberschuss.md` behauptet, H3a von 14.3 ganz auszuschließen:
- **Satz C** (äußerer Punktpreis, §3): κ_out ≤ i unter (C1) i = 9 oder (C2) i = 8 mit einem Kern auf einer Farbe und Φ(T) ≠ 0.
- **§2:** Δ(I) = L ⊗ M, also (i, o) ∈ {(9, 14), (8, 15)}; bei i = 9 gilt x_out = 14 und G = I.
- **§4:** H3a kollinear und jeder Fall i = 9 fallen über das Ergänzungslemma: 25 + κ_out ≤ 34 < 35.
- **§5:** H3a voll mit i = 8 fällt: κ_out = 8, keine inaktiven inneren Ω, höchstens sechs aktive innere Ω, also 14 < 17. Eingeschlossen ist der alte Unterfall ε = 1.
- **§6:** Bei H4 mit h = 4 fällt der Fall i = 9.

Der Prüfer lief beim Begleitchat gleich. Er prüft lokale Identitäten, die Allgemeinheit ruht auf dem Handbeweis.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe jeden der Punkte §2 bis §6: trägt, trägt mit Präzisierung, oder Lücke (genaue Stelle, wenn möglich mit Gegenbeispiel). Besonders:
1. Folgt die Direktheit der rohen Farbstücke in (1) wirklich aus f₁ ≤ 1?
2. Gilt x_out ≥ 14 und die Direktheit der X_c bei x_out = 14?
3. Satz C:
   - Sind T_d und T_e Vektoren desselben eindimensionalen Kerns?
   - Stimmt (5)?
   - Stimmt das äußere K-Lemma, vor allem die Unabhängigkeit der vier äußeren U², der Schluss aus f₁ ≤ 1 und der Rang zwei?
4. §4: Stimmt die Anwendung deines Ergänzungslemmas (|S|, j, ε ≤ o − x_out)?
5. §5:
   - Liefert der volle Umlauf (C2)?
   - Gibt es wirklich keine inaktiven inneren Ω?
   - Stimmen die Ausschlüsse weiterer Kollisionen (§5.3, vier Fälle) und die Zählung der sechs Schlüssel?
6. Stimmen die übernommenen Eingänge mit deinen Berichten (kappa, theta, theta-zwei, h3, normalen) überein?

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte, keine ausgeführten Beweise. Insbesondere: Was fehlt nach Dots §6 für H4 (h = 4 mit i = 8, h = 5 und 6, Ω außerhalb von L), H5 und H6?

## Lieferung

- Genau eine Datei `erkundung/char2-allgemein/opus-gegenlesung-dot-ueberschuss.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-gegenlesung-dot-ueberschuss` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
- Keine Fremdmodelle.
