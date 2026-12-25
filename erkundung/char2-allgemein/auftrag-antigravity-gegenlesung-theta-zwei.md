Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung zu θ ≥ 2 bei 14.3

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-gegenlesung-theta-zwei`. Lies `CLAUDE.md`, vor allem die Regeln 3, 5, 6, 9, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Bei Profil 14.3 von ⟨3,2,14⟩ über F₂ ist θ = 1 ganz ausgeschlossen und gegengelesen. Für θ ≥ 2 liegen zwei Berichte vor, die noch niemand gegengelesen hat. Die Programme dazu hat der Begleitchat nachlaufen lassen, mit gleichen Ergebnissen.
- **Teil A:** `erkundung/char2-allgemein/chatgpt-14-3-theta-zwei-binaer.md` (Dot). Alle binären Masken (r_σ = 0) von H4 außen sowie von H5 bei θ = 2 und 3 sind ausgeschlossen. Gezeigt wird das über den neuen Labelrelationssatz L, den affinen Preis (L1), den gemeinsamen K-Schnitt und am Ende den Punktpreis B′.
- **Teil B:** `erkundung/moonshots/claude/fable-theta-zwei.md` (Fable). Gradform (Satz G), Normalensatz (Satz N), Keilpunkt (Lemma S1), Normalenpreis (Satz P) und das Maximalmodell (Satz M). Satz M besagt: Ohne die Länge lassen Brent und Ausrichtung ein nichtbinäres ℰ zu.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe in Teil A:
- **(a)** Ist α: R_L → M wirklich linear, und folgt rank α ≤ 1 aus der Normalenungleichung (§2.1)?
- **(b)** Erzwingt der billige Relationskern die gemeinsame K-Graphbedingung, und ist die Aufzählung der unteren Modelle vollständig (§2.2)?
- **(c)** Stimmt der affine Preis (L1), auch für gemischte Labels (§2.3)?
- **(d)** Folgen Sättigung, Farbdirektheit und der Endschluss |Ω| ≤ 16 aus B′ (§3)? Ist die Kern-Ω-Prüfung über alle 630 Möglichkeiten exakt?
- **(e)** Kodierung, als Stichprobe: Setzen `filter.cpp` und `check_cert.py` diese Bedingungen um? Nenne, was du geprüft hast.

Prüfe in Teil B:
- **(f)** Satz G (Freiheit und Normalform) und Satz N.
- **(g)** Satz M: Erfüllt das Maximalmodell wirklich (R1), die universelle Lage, a = 4, k_H = 12 und K₂ = 0? Ist die Folgerung „ein Ausschluss muss die Länge benutzen“ richtig begründet?

Urteil je Punkt: trägt, trägt mit Präzisierung oder Lücke (genaue Stelle, wenn möglich ein Gegenbeispiel).

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Etwa: Lässt sich Satz L auf den nichtbinären Teil oder auf H6 bei θ ≥ 2 übertragen? Keine ausgeführten Beweise.

## Lieferung

- Ein Bericht `erkundung/char2-allgemein/antigravity-gegenlesung-theta-zwei.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Schreibe die Datei selbst ins Repo: eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
