Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT-6.2 Astra): Die Grenze deines Teilsatzes schließen, gefasst als kleinstes Gegenbeispiel bis 14

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `astra-summenkern-vierzehn`. Lies `CLAUDE.md` und `versuche/`, vor allem die Regeln 3, 5, 6, 7, 9, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Dein Bericht `erkundung/moonshots/astra-lean-kuerzung.md` ist von Opus gegengelesen (`opus-gegenlesung-astra-lean-kuerzung.md`, #2260). Alle sechs Punkte tragen, fünf davon mit Präzisierung:

- J9 binär trägt. Damit entfällt R1, und der Weg für R₂(⟨3,2,14⟩) ≥ 70 steht auf gegengelesenen Eingängen.
- Die starke Induktion mit `lemmaS` trägt. E4–E6 fallen aber nur als Hypothesen weg, nicht die Fälle m = 12 und 13 selbst.
- §§3–5 (fünf Träger) und §2 (φ-Grade) tragen.
- §7 trägt. Der Fall, dass beide Zusatzwörter dieselbe Farbe haben, fällt unter die h-Schranke, steht aber nicht im Text.

Der größte verbliebene Lean-Hebel ist nach deiner §6/§7: Ein Schluss für das kleinste Gegenbeispiel bis 14 würde C₁₂, die nichtstraffen Blöcke und die Reserve ersetzen, etwa 44–92 Sitzungen. Du hast die Grenze deines Teilsatzes selbst benannt:

- Bei κ₀ = m − 3 kann der Summenkern bei einer Relation eine weitere Richtung haben. Dann fehlen die exakte Präsentation aus §4 und die frei auslesbaren Koordinaten.
- u = 2 ist offen.
- Höhere Punktrelationen sind offen.

Opus' Teil 2, Punkt 2 vermutet: Der Satz in §3 ist in m parametrisiert (12 ≤ m ≤ 15) und könnte in der Induktion als ein Satz für alle Breiten stehen.

## Ziel

Ein Ziel: Schließe diese Grenze in der Fassung, die die Induktion braucht. Gemeint ist ein kleinstes Gegenbeispiel mit m ≤ 14, R₂(m) = 5m − 1 und den Daten von §3, einschließlich κ₀ = m − 3, u = 2 und höherer Punktrelationen. Der allgemeine Sechzehner-Satz gehört nicht zum Auftrag. Fällt er nebenbei ab, umso besser.

- Nenne für jeden geschlossenen Fall, welches Paket aus deiner §6-Tafel (C₁₂, nichtstraffe Blöcke, Reserve) er ersetzt.
- Teilergebnisse zählen, etwa nur κ₀ = m − 3 oder nur u = 2.
- Unwahrscheinliche Wege sind erwünscht.

**Abbruch:** Bringen drei Ansätze keinen Fortschritt, benenne die Hängestelle und lege die Ansätze unter `versuche/` ab.

## Eingänge und Kennzeichnung

- Maßgeblich sind gegengelesene Dateien. Hängt ein Schluss an einem nicht gegengelesenen Werkzeug, kennzeichne das.
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. „geprüft“ nicht für eigene Rechnungen.
- Am Ende kurz: Welche Teile wären in Lean einfach, welche schwer?

## Lieferung

- Bericht `erkundung/moonshots/astra-summenkern-vierzehn.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, am Anfang eine Tafel der Ergebnisse.
- Falls gerechnet wird: Ordner `erkundung/moonshots/astra-summenkern-vierzehn/` mit POSIX-`run.sh`. Bedingungen:
  - Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen;
  - Referenzen als `.txt`;
  - mindestens eine absichtlich verfälschte Gegenprobe;
  - der Prüfer vergleicht selbst mit der Referenz;
  - das Skript läuft auch, wenn es aus dem vollen Repo gestartet wird, und nennt alle Dateien, die es außerhalb seines Ordners liest.
- Ändere nichts unter `lean/`, `ergebnisse/`, `lit/`, `verfahren/`.
- Schreibe Bericht und Programme selbst ins Repo und öffne einen eigenen Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
