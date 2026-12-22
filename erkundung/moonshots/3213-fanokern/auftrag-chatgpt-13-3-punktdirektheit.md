Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): Punktdirektheit in 13.3 ohne die 60

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` als ZIP, falls du rechnest.

## Lage

Alle Dateien liegen unter `erkundung/moonshots/3213-fanokern/`. Dein Atlas `chatgpt-13-3-ohne-fuenfundfuenfzig.md` (nicht gegengelesen) zeigt zweierlei:
- Die direkten Nutzungen der 55 lassen sich ersetzen: PV §4, E13 §5, P1 §6, P2R §5.
- Die 60 im binär ausgerichteten Zweig ersetzt dein Summenrang-Satz S24 (§2.1); dazu kommt der reine 60er-Quotient ohne die 60 (§2.2).

Nicht ersetzt ist die **allgemeine Punktdirektheit** am Anfang der Kette. Sie steckt in SK §2.2, FA §6.2, P1 §5, P2R §2 und den Filtern, die darauf folgen. Sie wird über f₁ ≤ 1 aus R_F₂(⟨3,2,12⟩) ≥ 60 gewonnen, bevor feststeht, dass die Auswertung binär ausgerichtet ist. Damit hängt m = 13 über C₁₂ noch an E₁₁ (11,21); siehe das Lagebild `erkundung/lage-n2m.md` §3.

Deine Vermutung aus §7: Kann ein 64er des Nichtmodulprofils g = 0, θ ≥ 1 zwei unabhängige reine Pfade über einer rechten Linie r haben, bevor H_v als binär ausgerichtet feststeht? Bei verschiedenen äußeren Punkten muss ℰ(r) = 0 gelten. Dann gäbe es einen 59er-Quotienten, der die vier H-Abbildungen erbt.

## Ziel

**Die allgemeine Punktdirektheit (f₁ ≤ 1) in der 13.3-Kette ohne R_F₂(⟨3,2,12⟩) ≥ 60 herleiten.** Erlaubt sind die schwachen Grenzen 59 und 54 über jedem Körper, die binären 45 und 50 sowie Lemma S. Gelingt das nicht, gibt es zwei andere Ausgänge:
- eine Punktmaske, die zwei solche Pfade erlaubt, mit den betroffenen Filtern neu gerechnet;
- ein genauer Befund, woran es scheitert.

Den Weg wählst du. Dein Vorschlag aus §7 liegt nahe: den geerbten 59er-Quotienten ausschließen.

**Abbruchregel:** höchstens drei Stunden. Rechne keine späteren Hebungen nach. Ändern sich die Eingangsregister, gib nur die Zeilen an, die neu oder anders sind.

## Lieferung

- Ein Bericht `chatgpt-13-3-punktdirektheit.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“.
- Jede Aussage gekennzeichnet als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle).
- Programme nur, falls nötig: `run.sh`, Referenzausgaben, Vergleich am Ende. `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`.
- Keine Statuswörter außer „vermutet“.
