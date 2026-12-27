Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung der letzten drei H4-Berichte von Dot

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-gegenlesung-h4-schluss`. Lies `CLAUDE.md`.

## Lage

Nach Dots Berichten ist das Register von H4 außen im Profil 14.3 leer. Gegengelesen ist davon noch nichts. Die Kette hat zwei Teile:
- Die ersten vier Berichte (`chatgpt-14-3-h4-rest.md`, `-transporter.md`, `-gruppencode.md`, `-klebung.md`) liest Antigravity in einem eigenen Auftrag. Du übernimmst ihre Ergebnisse als Eingänge.
- **Deine drei Berichte** (alle unter `erkundung/char2-allgemein/`, jeweils mit Prüferordner daneben):
  - `chatgpt-14-3-h4-achter.md`: Präfixrang (P_E), (P_K), Einlinien-Sättigung (Q_K), Ausschluss des Siebenermusters N₂;
  - `chatgpt-14-3-h4-asym.md`: Farbtransporter T_in auf X₀, Verschärfung (D), Ausschluss der vier asymmetrischen Masken;
  - `chatgpt-14-3-h4-sym.md`: gemeinsame Defektlinie (J-Menge), Siebenbitquotient mit affiner ζ-Familie, Ausschluss der vier symmetrischen Masken.

Der Begleitchat hat alle drei Prüfer nachlaufen lassen, mit gleichen Ergebnissen. Den Prüfer von `-sym` hat Dot nach einem Rechnerneustart rekonstruiert (§0 dort).

## Teil 1: Urteil (zuerst und vollständig)

- **(a)** `-achter` §2: Sind (P_E), (P_K) und (Q_K) notwendige Bedingungen für jede wirkliche Fortsetzung? Trägt die GL₃-Normierung im reinen Rangtest?
- **(b)** `-achter` §5: Trägt der Ausschluss von N₂? Geprüft werden sollen die Bahnen unter den 48 Automorphismen und das entspannte Rohlabelsystem.
- **(c)** `-asym` §§2–3: Gilt die Faktorisierung von T_in auf X₀ mit dim L = 3, und folgt (D) aus w₂ = 9? Ist Ψ_φ auf dem ganzen X wohldefiniert? Ist der Schnitttest mit freien aktiven T-Bits notwendig?
- **(d)** `-asym` §4 und `-sym` §5: Ist die lexikographische Symmetriereduktion korrekt, sodass das Minimum einer Bahn nie entfällt? Decken die Vertreter alle Registerzeilen ab?
- **(e)** `-sym` §§2–3: die J-Menge bei δ = 1 (Wohldefiniertheit von T_φ modulo der Defektlinie, kanonischer Rest) und der Siebenbitquotient bei j = 12 mit den zwei Ankern und der affinen ζ-Familie. Dot nennt in §6 selbst drei Prüfstellen. Prüfe sie.
- **(f)** Stimmt die Registerbilanz: 48 → 44 → 0 Zweige, und ist damit H4 außen ganz leer? Eine Stelle besonders: Im Profil 14 von `-sym` erreicht der Vertreter der Zeile 12199 die Suchgrenze (CAP). Entschieden wird er erst durch einen zweiten Lauf in alter Suchreihenfolge (`tail.txt`). Ist das ein vollständiger Baum?
- **(g)** Kodierung, als Stichprobe: Prüfen die Programme das, was die Berichte behaupten? Nenne, was du geprüft hast.

Urteil je Punkt: trägt, trägt mit Präzisierung oder Lücke (genaue Stelle, wenn möglich ein Gegenbeispiel).

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Etwa: Lässt sich die Technik (gemeinsamer Transporterquotient, J-Menge) auf das nichtbinäre H6 bei 14.3 oder auf m = 15 übertragen? Keine ausgeführten Beweise.

## Lieferung

- `erkundung/char2-allgemein/opus-gegenlesung-h4-schluss.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
