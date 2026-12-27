Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): Gegenlesung von Dots Rohrelationssatz

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-gegenlesung-rohrelationssatz`. Lies `CLAUDE.md`.

## Lage

`erkundung/char2-allgemein/chatgpt-f2-rohrelationssatz.md` (Dot, nicht gegengelesen), Prüferordner daneben. Der Begleitchat hat den Prüfer nachlaufen lassen.

Der Bericht stellt allgemeine Sätze auf, auf denen künftig mehrere Ausschlüsse bei m = 15 aufbauen sollen:
- **Z0/Z1:** Dimension des Y-Zielkerns und Kern der Rohrelation;
- **Satz Z:** exakter Y-Zielkern über zwei Koeffizientenräume;
- **Satz A:** affine Zwölf-Variablen-Darstellung der balancierten Fehler;
- **Satz G** (gemeinsame Fehlergerade) und **Satz E** (gemeinsame Fehlerebene, B* ≥ 25).

Daraus folgen mehrere Ausschlüsse:
- alle B* ≤ 26 in den Qm-Zeilen 26, 28, 34, 36 im linearen Sechserraum;
- die B* = 25-Register von R3h Nr. 11 und 17, ab theta-drei mit nur 15 Signaturtests;
- eine Verschärfung bei den beiden Restmarkierungen von Nr. 11 bei B* = 26.

Bevor die Beweisarchitektur darauf umgestellt wird, muss das tragen.

## Teil 1: Urteil (zuerst und vollständig)

- **(a)** §1.1, (Z0) und (Z1): Folgt dim(Y_w ∩ Z) = N − (|Ω| − u) aus der Unabhängigkeit der Produkte und der Brent-Dekodierung? Gilt das in jedem Körper? Ist die Folgerung δ_raw = d − d_Ω korrekt an die übernommene Blockzählung angeschlossen?
- **(b)** §1.2, Satz Z und (Z4): der Beweis, insbesondere P ⊕ P ⊆ D und die Korrektur des Repräsentanten.
- **(c)** §1.3: der injektive (und surjektive) Lift einer Rohrelation modulo P_w.
- **(d)** §2: die lokale Form (L) mit **demselben** Transversalvektor v, (A0) und (A1), die Reduktion auf balancierte Familien und der affine Ansatz (A2) mit genau zwölf Variablen, samt Umkehrung.
- **(e)** §3: die Beweise von Satz G und Satz E, besonders die Fallunterscheidung in E und die Zählung Σ rank T(p) ≥ 18 bzw. 19.
- **(f)** §4: Übertragung auf Qm (generische Injektivität des Büschels, ℓ₀ ≤ 2 als Eingang aus `antigravity-m15-qm-d-zwei.md`) und die Folgerung (Qm-Z).
- **(g)** §5.1: der Kurzweg ab theta-drei. Geht durch das Zurückgehen hinter das R3h-Register keine Bedingung verloren?
- **(h)** §6: Widerlegen die drei Gegenbeispiele wirklich nur die abgeschwächten Fassungen?
- **(i)** Kodierung, als Stichprobe: Prüfen die Programme das, was der Bericht behauptet? Nenne, was du geprüft hast. Dot hat `qm_linear6.cpp` aus `antigravity-m15-qm/` als `qm_register.cpp` übernommen und im Modus 5 eine Filterbedingung (`Bs >= 27`) entfernt. Prüfe, ob das nur die Ausgabe erweitert.

Urteil je Punkt: trägt, trägt mit Präzisierung oder Lücke (genaue Stelle, wenn möglich ein Gegenbeispiel).

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Zum Beispiel: Gibt es ähnliche Zielkernsätze für H6 bei 14.3? Wie geht man mehrere bewegliche Kanäle an? Keine ausgeführten Beweise.

## Lieferung

- `erkundung/char2-allgemein/opus-gegenlesung-rohrelationssatz.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
