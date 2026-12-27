Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): Gegenlesung von Dots Ganz-Pilot

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-gegenlesung-ganz-pilot`. Lies `CLAUDE.md`.

## Lage

`erkundung/ganz-masken/chatgpt-ganz-masken-pilot.md` (Dot, nicht gegengelesen), Prüferordner daneben. Der Bericht behandelt die Arbeit von David Ganz, „The rank of masked matrix multiplication tensors: cores, Bini bundles, gluing laws and NP-hardness“ (hexagon:2612.07615v1, 25.12.2026, https://hexagonmath.org/pdf/2612.07615v1). Dort ist Frage 15.3 offen: Haben Masken in [2]×[2]×[n], deren Schichten je drei der vier Zellen tragen, stets die Ersparnis 0?

Dot behauptet:
- eine ganzzahlige Zerlegung der Länge 14 für eine solche Maske mit n = 5 und den Fehltypen (0,0,1,2,3). Das wäre eine negative Antwort auf Frage 15.3.
- untere Schranke R ≥ 3n − a (§3.4) und obere Schranke R ≤ 3n − min(a, ⌊n/5⌋) (§4), über jedem Körper.
- über F₂: Rang 23 bei n = 8 mit den Typzahlen (2,2,2,2).

Der Begleitchat hat die 14er-Liste aus der Tafel in §2 unabhängig über den ganzen Zahlen nachgerechnet. Den Prüfer hat er nachlaufen lassen.

## Teil 1: Urteil (zuerst und vollständig)

- **(a)** §2: Stimmt die Maskendefinition mit Ganz' Definition überein (Fehltypen, Indexkonvention, Schichtform)? Ist die Maske wirklich eine Instanz von Frage 15.3, insbesondere nicht durch eine Bedingung der Frage ausgeschlossen? Lies dazu die Stellen bei Ganz (§8, Frage bzw. Satz 15.3) selbst.
- **(b)** §2: Ist die 14er-Zerlegung richtig? Rechne sie selbst nach, mit eigener Kodierung.
- **(c)** §3.1: die Ranggleichung R(S) = 2n + min R(D) mit den zwei Batches privater Schnitte.
- **(d)** §§3.3–3.4: Rang 3n bei fehlendem Typ und die untere Schranke R ≥ 3n − a, besonders der Schritt „Einschränken auf die n − a Schichten“.
- **(e)** §4: die obere Schranke durch Zusammensetzen der 14er-Blöcke.
- **(f)** §5.1: die Formel R(T_{f,s;m}) = sm + R(⟨f,2,m⟩) und die Folgerung für ⟨3,2,m⟩.
- **(g)** §6: Ist die binäre Suche für n = 8 vollständig? Eine Stichprobe genügt.

Urteil je Punkt: trägt, trägt mit Präzisierung oder Lücke (genaue Stelle, wenn möglich ein Gegenbeispiel).

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Zum Beispiel: Hilft etwas davon bei ⟨3,2,m⟩ (§5.3)? Wie wäre eine genaue Rangformel bei gleich häufigen Typen anzugehen? Keine ausgeführten Beweise.

## Lieferung

- `erkundung/ganz-masken/opus-gegenlesung-ganz-pilot.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle. Kein Kontakt zu Ganz oder anderen, keine Veröffentlichung (Regel 9).
