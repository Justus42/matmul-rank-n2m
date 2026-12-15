Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Fable (Claude Code): Werkzeuge aus ⟨n,2,m⟩ bei kleinster Dimension 3

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15), `erkundung/LANDKARTE.md` und `erkundung/werkzeugregister.md`. Als Ausgangspunkt dann:

- `erkundung/fable-grundfragen.md` (deine eigenen Grundfragen, insbesondere §§2, 3)
- `erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md` (Kette Yang + 1 für n ≥ 5)
- `erkundung/n2n/chatgpt-moonshot-4210.md` §§2 bis 4 und `erkundung/n2n/opus-gegenlesung-ds.md` ((KW), (DS), (ZS))
- `erkundung/n2n/chatgpt-moonshot-steigung-n4.md` (Zweitschnitt, vierte Gleichung, (AS) in jeder Charakteristik, lokales Modell)
- `erkundung/chatgpt-transfer-32m-auf-425.md` (frühere Übertragung ⟨3,2,m⟩ → ⟨4,2,5⟩, als Beispiel für die Art der Frage)

Weitere Dateien nach Bedarf; die Landkarte sagt, wo was liegt. Nenne im Bericht, was du gelesen hast.

## Hintergrund

Der Rang von ⟨n,p,m⟩ ändert sich nicht, wenn man n, p und m vertauscht. Das Projekt arbeitet bei kleinster Dimension 2. Fast alle Werkzeuge hängen daran: Eine Zerlegung wird zu einem Büschel in einem Parameter z, darauf stehen Yangs Normalform über K(z), Sternabbildungen und gemeinsamer Kern, Rückkehr, die Ableitung nach z als zweite Familie, Matrixbüschel und der Dualspalt. Bei kleinster Dimension 3 (kleinstes neues Format ⟨3,3,m⟩) wird daraus eine Familie über einer Ebene, mit zwei Parametern. Dort ist schon ⟨3,3,3⟩ offen. Justus möchte wissen, ob sich ein eigener Strang lohnt, bevor er einen beginnt.

## Leitfrage

Welche Werkzeuge der ⟨n,2,m⟩-Arbeit haben bei kleinster Dimension 3 ein Gegenstück, und wo genau brechen die anderen? Gesucht ist eine Landkarte der Bruchstellen, kein Rangsatz. Du musst nicht jedes Werkzeug gleich tief behandeln. Geh dort in die Tiefe, wo ein Gegenstück zu tragen scheint oder wo die Bruchstelle selbst lehrreich ist.

Mögliche Zugänge, keiner ist Pflicht:

- **Untere Seite:** Was wird aus Normalform, gemeinsamem Kern, Rückkehr und zweiter Familie, wenn der Parameterraum eine Ebene ist? Ersetzt eine Einschränkung auf Geraden der Ebene (also auf ⟨n,2,m⟩-Teilformate) das fehlende Argument, und was geht dabei verloren? Gibt es einen Weg, aus Schranken für ⟨n,2,m⟩ mehr als die triviale Schranke für ⟨n,3,m⟩ zu gewinnen?
- **Obere Seite:** Haben die Kopplungsbausteine (Pappus, geteilte Umleitungen, deine Graph-Buchführung) ein Gegenstück bei ⟨3,3,m⟩ oder ⟨n,3,m⟩? Wie verhält sich das zu bekannten Verfahren dort?
- **Einordnung:** Was ist für ⟨n,3,m⟩ und ⟨3,3,m⟩ aus der Literatur bekannt, untere und obere Schranken, und welche Methoden stehen dahinter? Kurz, mit Quellen. Was du nicht selbst geprüft hast, markiere als „übernommen (Quelle), nicht geprüft“.

## Rahmen

- Rechnen ist erlaubt, in Rechenblöcken zu je höchstens 30 Minuten, höchstens drei Blöcke. Kleine Gegenproben sind erwünscht; keine Suche nach Verfahren für ⟨3,3,m⟩. Ein Nichtfund ist kein Beweis; schreib ihn als Nichtfund auf.
- Kein Lean. Keine Arbeit an laufenden Fronten (⟨4,2,5⟩, ⟨4,2,10⟩, A₁₀).
- Keine Kontaktaufnahme, keine Einreichung.
- Neue Behauptungen so genau, dass Opus oder ChatGPT sie gezielt prüfen können.

## Form

Markdown-Datei `erkundung/fable-innere-dimension-drei.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang höchstens fünf Kernaussagen, jede markiert als „hergeleitet“, „übernommen (Quelle)“, „vermutet“ oder „offen“. Danach eine Tabelle im Format von Abschnitt B des Werkzeugregisters, eine Zeile je untersuchtem Werkzeug (Werkzeug, Herkunft, Gegenstück bei kleinster Dimension 3, Bruchstelle, Marke, Quelle). Ändere das Register nicht selbst; der Begleitchat überträgt die Zeilen. Am Ende eine Empfehlung: Lohnt sich ein eigener Strang? Wenn ja, mit welcher ersten Frage, an wen, mit welcher Abbruchregel. Wenn nein, warum nicht. Programme dürfen unter `erkundung/innere-dimension-drei-programme/` in denselben Pull Request. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
