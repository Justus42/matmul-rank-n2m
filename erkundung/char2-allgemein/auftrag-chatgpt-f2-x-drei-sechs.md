Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): x.3-Satz, sechster Teil – der gemeinsame duale Raum im Zweig (0, 1, 1), π′ = 2

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

- **Gegengelesen:**
  - Teil I bis III;
  - der Normalenquotienten-Bericht `chatgpt-f2-normalen-relationspreis.md`: Opus, `opus-gegenlesung-normalen-relationspreis.md`, alle Punkte tragen, teils mit Präzisierung. Opus hält die Nullfarbenannahme in N0 für entbehrlich (dort §2.6). Die vier Fall-I-Zeilen hängen noch an Lemma K (OGL §7), das bisher nicht fremd gegengelesen ist.
- **Nicht gegengelesen, vom Begleitchat nachgelaufen:** Teil IV, Teil V `chatgpt-f2-x-drei-fuenf.md` und `chatgpt-f2-dualer-defektkern.md`.
- **Stand im Zweig H6 (m = 14, u = 0, π′ = 2, (0, 1, 1), θ = 2) nach Teil V und dem Defektkern-Bericht:**
  - r = 1 ist ganz leer (SR1). Bei r = 2 fallen κ ≤ 6 sowie κ = 7, 8 mit t = 1.
  - Offen bei r = 2 sind die Gleichheitslage κ = 7, t = 2, κ = 8 mit t = 2 (nur nicht induzierte Zusatzdimension), κ = 9, 10 und k = 1.
  - r = 3 hat untere Schranken für κ, ist aber offen.
  - Getrennte Keilkanäle (ZK) sind bis auf k₂ = 1, j ≤ 13 geschlossen. F-abhängige Keile sind offen; im Unterfall gemeinsamer Keilrichtung bleibt laut Defektkern §5 nur r = 2, (κ, k) = (11, 1).
- Du selbst nennst als Hängestelle den gemeinsamen dualen Raum T_hat (Teil V §9) und den Verklebungsquotienten mit der Bilanz VP (Defektkern §§2, 6).

## Ziel

Ein Ziel: **Schließe den Zweig (0, 1, 1), π′ = 2 bei m = 14 als Klasse.** Dazu gehören der ganze H6-Rest (r = 2, r = 3, F-abhängige Keile) und die übrigen nicht gemeinsam ausgerichteten Lagen dieses Tupels.

- Arbeite über T_hat, DK und VP mit den schon gehobenen Relationen χ, nicht über Zeilenregister.
- Halte jeden Schluss am 79er-Positivtest fest, wo das sinnvoll ist.
- Bilde Vorrang nach dem, was die meisten Restklassen auf einmal trifft.

Die übrigen θ ≥ 2-Tupel ((1, 1, 0), (1, 1, 1), (2, 1, 1), (0, 1, 1) mit π′ = 3, 4) gehören nicht zum Ziel. Benenne aber, welche Werkzeuge sich auf sie übertragen.

Gelingt es nicht ganz, liefere eines von beiden:
- den Rest als Strukturbedingung, möglichst in den Größen r, t, κ, k, k₂;
- die genaue Bruchstelle mit einem kleinen Gegenmodell.

Eingänge: (IH_m) und die Opus-Eingänge, die Teil V schon nennt. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen (IV, V, Defektkern, Lemma K).

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-f2-x-drei-sechs.md` als Datei.
  - Am Anfang eine Tafel: Satz, Voraussetzungen, Geltungsbereich, offene Teile.
  - Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Wenn es Rechnungen gibt, ein ZIP mit:
  - POSIX-`run.sh`: Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten, vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
