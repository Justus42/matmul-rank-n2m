Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): Gegenlesung von Antigravitys H6-Strang bei 14.3

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-gegenlesung-h6-antigravity`. Lies `CLAUDE.md`.

## Lage

Bei 14.3, H6 nichtbinär, hat Antigravity in fünf Berichten den Strang ρ′ = 0 bei u = 1, 2 und Teile von u = 0 bearbeitet. Keiner davon ist gegengelesen, und jeder baut auf den vorigen auf. Alle unter `erkundung/char2-allgemein/`:
1. `antigravity-14-3-h6-u-eins-zwei.md` (AGU): Hilfssätze 1 und 2;
2. `antigravity-14-3-h6-u-eins-zwei-rest.md` (AG2): Satz P (P-a)–(P-e), Ausschluss ρ′ = 1, κ₀ = 13;
3. `antigravity-14-3-h6-rho-null.md` (AGRN): KMC-f, UC1–UC3;
4. `antigravity-14-3-h6-n-eins.md` (AG1): gekoppelte Bildraumhebung für H6;
5. `antigravity-14-3-h6-endrest.md` (AGE): Reinheitsprojektion §2.1, eigenständige Herleitung von D1 (§3), gekoppelte Hebung bei u = 0.

Sie stützen sich auf `chatgpt-14-3-h6.md` §1, `chatgpt-14-3-h5-nichtbinaer.md` §5, `opus-14-3-h6-budget.md` und `erkundung/moonshots/claude/opus-theta-zwei-allgemein.md` §§1–2. Die Gegenlesung geht jetzt, damit sich ein Fehler nicht weiter durch die Kette zieht.

## Teil 1: Urteil (zuerst und vollständig)

- **(a)** AGU: die Hilfssätze 1 und 2.
- **(b)** AG2: Satz P (P-a)–(P-e) und der Schluss n = (3, 3, 3), m ∈ {9, 10} in Fall A.
- **(c)** AGRN: die KMC-f-Ungleichung (§2.2) und UC1–UC3.
- **(d)** AG1: die Übertragung der gekoppelten Bildraumhebung von H5NB §5 auf H6, also die Parameter β = 25, |Ω|, Y-Referenzen, Scherungsquotient und Brent-Bildspann.
- **(e)** AGE: die Reinheitsprojektion §2.1, die Herleitung von D1 (§3) und deren Anschluss an KM.1/KV aus OTZ.
- **(f)** Kodierung, als Stichprobe: Prüfen die Programme, was die Berichte behaupten, besonders der Brent-Bildspann, der in AG1 und AGE die Hauptlast trägt? Nenne, was du geprüft hast.

Urteil je Punkt: trägt, trägt mit Präzisierung oder Lücke (genaue Stelle, wenn möglich ein Gegenbeispiel).

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Etwa: Hilft etwas davon für die Gleichheitsfälle von Lemma S in `opus-14-3-h6-rho-eins-rest.md` §9? Keine ausgeführten Beweise.

## Lieferung

- `erkundung/char2-allgemein/opus-gegenlesung-h6-antigravity.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle, keine Subagenten.
