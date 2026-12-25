Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung dreier Restberichte

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-gegenlesung-reste`. Lies `CLAUDE.md`, vor allem die Regeln 3, 5, 6, 9, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Drei Berichte hat noch niemand gegengelesen. Ihre Programme hat der Begleitchat nachlaufen lassen, mit gleichen Ergebnissen. Auf allen dreien bauen schon Folgeaufträge auf, deshalb kommt die Gegenlesung jetzt.
- **Teil A:** `erkundung/char2-allgemein/chatgpt-14-3-h4-nichtbinaer.md` (Dot), 14.3 bei m = 14. Von 1 040 nichtbinären H4-Masken fallen 844, es bleiben 196.
- **Teil B:** `erkundung/char2-allgemein/opus-14-3-h6-theta-zwei.md` (Opus), H6 bei θ ≥ 2. Im binären Teil fällt ein Labeltyp, acht behalten ungesättigte Restregister. Im nichtbinären Teil gibt es keinen Ausschluss.
- **Teil C:** `erkundung/char2-allgemein/chatgpt-m15-u-vier.md` (Dot), m = 15, Modell 15.10 mit u = 4. Von 228 Modellen fallen 222, es bleiben 6.

Bezüge, nur soweit nötig: `chatgpt-14-3-theta-zwei-binaer.md` (Satz L, affiner Preis L1, gegengelesen in `antigravity-gegenlesung-theta-zwei.md`) und `chatgpt-14-3-h6-sechzehn.md` (Satz F, B′).

## Teil 1: Urteil (zuerst und vollständig)

Prüfe in Teil A:
- **(a)** Gilt der stärkere Codepreis auch nichtbinär (§1.1)? Ist die Behandlung der Koeffiziententypen vollständig, auch der nicht vom Grad eins (§2)?
- **(b)** Folgen die affinen Rechtskarten und die beiden Preise für reine Punktwerte (§3)?
- **(c)** Der Verdrehungsschnitt (D1)/(D2) (§4): Kommen die Kreuzdefekte wirklich aus den tatsächlichen Schlüsseln, und ist der gemeinsame Schnitt mit den Rechtskarten korrekt?
- **(d)** Der Lift bei h = 5, k = 0 (§5): Sind der Inaktiv-Lift und die benutzten Symmetrien exakt? Ist die Bilanz in §6 richtig: Zählen LIMIT-Fälle nirgends als Ausschluss?

Prüfe in Teil B:
- **(e)** Übertrag von Satz L, K-Schnitt und B′ auf H6 (§3.1). Ist die Zahl der aktiven Ω richtig bestimmt (§3.2)?
- **(f)** Der ausgeschlossene Labeltyp (§4.1). Und für die Restregister (§4.2): Ist „ungesättigt, also greift B′ nicht“ richtig begründet?
- **(g)** Nichtbinärer Teil (§5): Ist die Abgrenzung sauber, oder wird dort etwas stillschweigend vorausgesetzt?

Prüfe in Teil C:
- **(h)** Der gemeinsame Preis (R4) und die Signaturen der Ω (§2).
- **(i)** Der exakte Preis der reinen Teilräume (§3) und der vollständige Lift bei B* = 26 und 28 (§4).
- **(j)** B* = 27 (§5): Ist der stärkere Zielrangtest (§5.2) exakt, und endet die Vollständigkeit genau dort, wo §5.3 es sagt?

Für alle drei, als Stichprobe:
- **(k)** Setzen die Programme in den Ordnern neben den Berichten die Bedingungen so um, wie die Berichte sie beschreiben? Nenne, was du geprüft hast.

Urteil je Punkt: trägt, trägt mit Präzisierung oder Lücke (genaue Stelle, wenn möglich ein Gegenbeispiel).

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Zum Beispiel: Haben die 196 H4-Reste, die H6-Restregister und die 6 Modelle bei u = 4 eine gemeinsame Hängestelle? Keine ausgeführten Beweise.

## Lieferung

- Ein Bericht `erkundung/char2-allgemein/antigravity-gegenlesung-reste.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Schreibe die Datei selbst ins Repo: eigener Zweig, eigener Pull Request an `main`. Der Titel enthält die Auftragsnummer, aber keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
