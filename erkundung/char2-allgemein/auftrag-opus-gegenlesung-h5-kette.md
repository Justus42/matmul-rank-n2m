Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung der nichtbinären H5-Kette bei 14.3

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-gegenlesung-h5-kette`. Lies `CLAUDE.md`.

## Lage

Dot hat in vier aufeinander aufbauenden Berichten den ganzen nichtbinären Teil von H5 (Profil 14.3, ⟨3,2,14⟩ über F₂) bei θ = 2 und 3 ausgeschlossen. Keiner davon ist gegengelesen. Der Begleitchat hat alle Prüfer nachlaufen lassen, mit gleichen Ergebnissen. Die Berichte liegen in `erkundung/char2-allgemein/`, jeweils mit Ordner:
- **A** `chatgpt-14-3-h5-nichtbinaer.md`: θ = 3, u = 1 ganz (gemeinsamer Schnitt im Koeffizientenerweiterungsraum, KMC, UC1); θ = 2 bis auf 1 265 Masken.
- **B** `chatgpt-14-3-h5-nichtbinaer-rest.md`: gemeinsamer K₂-Lift und Signaturanpassung, Rest 967.
- **C** `chatgpt-14-3-h5-saettigung.md`: Sättigungslemma S*, alle Zweige mit κ₀ = 11, Rest 280.
- **D** `chatgpt-14-3-h5-ungesaettigt.md`: Slotcode, Farb-Koeffizientenpreis (D1)–(D3), Rest leer.

Weil an dieser Kette der nichtbinäre Teil von H5 und damit ein großer Teil von 14.3 hängt, hat die Gegenlesung Vorrang.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe:
- **(a)** A §2: der Neunerpreis für k = 3 (κ₀ ≤ 11) und die Punktdirektheit ohne Binarität. A §4: KMC und UC1, besonders der Fall C₀ ≠ C (C liegt nicht in N).
- **(b)** B §2–3: die gemeinsame Eichung der Kernbits bei k = 1 und die Äquivalenz in §3 (U mit vorgegebenem U_C existiert genau dann, wenn die Signaturgleichungen lösbar sind).
- **(c)** C §1: Sättigungslemma S*, insbesondere J ⊂ G_in und die Gleichheit (1). C §2: Vollständigkeit der Orientierungen und der k = 1-Hebungen. C §3–4: der Brent-Spanntest im Quotienten und die Schlüsse bei d = 4 und d = 5.
- **(d)** D §2: Slotcode (S) und die Cliquenschranke, auch die behauptete Allgemeinheit. D §4: der Farbpreis (D2) im rohen und im projizierten Raum (Verlust höchstens k). D §5: der Schluss s_* = 0 bei g = 10. D §6–7: die Fälle κ₀ = 9, 8 und die Normierung der U-Signaturen.
- **(e)** Kodierung, als Stichprobe: Setzen die Programme diese Bedingungen so um, wie die Berichte sie beschreiben? Nenne, was du geprüft hast.
- **(f)** Kette: Passen Ein- und Ausgaberegister der vier Berichte lückenlos zusammen? Wird irgendwo ein LIMIT oder ein k = 0-Lift als Ausschluss eines k ≥ 1-Zweigs gezählt?

Urteil je Punkt: trägt, trägt mit Präzisierung oder Lücke (genaue Stelle, wenn möglich ein Gegenbeispiel).

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Etwa: Lassen sich Slotcode und Farbpreis auf H4, H6 oder m = 15 übertragen? Keine ausgeführten Beweise.

## Lieferung

- `erkundung/char2-allgemein/opus-gegenlesung-h5-kette.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
