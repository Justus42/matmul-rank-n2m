Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): x.3-Satz, achter Teil – der Fünferraum h = 5, n = 1

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

- **Nicht gegengelesen, vom Begleitchat nachgelaufen:** Teil VI und Teil VII (`chatgpt-f2-x-drei-sechs.md`, `chatgpt-f2-x-drei-sieben.md`). Ihre Gegenlesung läuft parallel bei Antigravity.
  - Nach Teil VII fällt h = 6 in allen Unterfällen (FS, P2, UQ7).
  - Im Zweig H6 (m = 14, (0, 1, 1), π′ = 2, θ = 2) bleibt nur h = 5, n = 1, mit dem Rest aus Teil VII §6.
- **Opus** (`opus-14-3-h6-codewort-inzidenz.md`, nicht gegengelesen, nachgelaufen) schließt mit einem Inzidenztest 10 der 13 Zeilen mit k = 1, r = 2. Offen bleiben (10, 1, 2, II, 11), (11, 1, 2, II, 12) und (11, 1, 2, II, 13), jeweils nur mit t = 2 und e = 0; die Hängestelle steht dort in §6.
- Als nächsten Schritt nennst du selbst, den tatsächlichen Summenschnitt a aus den farbgetrennten reinen Slots zu rekonstruieren. Dafür hast du SP7 und die exakten Formeln N7 und Q7.

## Ziel

Ein Ziel: **Schließe h = 5, n = 1 im Zweig H6 als Klasse.**

- Zuerst die Klassen mit großem a (k₂ = 1, a ≥ 2; k₂ = 2, a ≥ 4) über die Farbeigentumsrechte der reinen Slots. Das sind die 2.479 bzw. 18 Kern-/Ankerformen aus Teil VII.
- Dann die alten 54/5 Formen und h = 5, k₂ = 0 (548 Lagen), soweit dieselben Werkzeuge tragen.

Nutze die drei Restzeilen von Opus als Prüfstein, wo sie in deine Klassen fallen.

Bauweise wie bisher: lineare Algebra, kleine endliche Rechnungen ohne m-Abhängigkeit, keine Profilregister. Halte allgemeine Identitäten am 79er-Positivtest fest.

Gelingt es nicht ganz, liefere eines von beiden:
- den Rest als Strukturbedingung;
- die genaue Bruchstelle mit einem kleinen Gegenmodell.

Eingänge: (IH_m) und die schon genannten Opus-Eingänge. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an Teil VI, Teil VII oder dem Inzidenzbericht hängen.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-f2-x-drei-acht.md` als Datei.
  - Am Anfang eine Tafel: Satz, Voraussetzungen, Geltungsbereich, offene Teile.
  - Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Wenn es Rechnungen gibt, ein ZIP mit:
  - POSIX-`run.sh`: Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten, vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
