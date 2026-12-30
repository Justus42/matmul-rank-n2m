Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (Astra, Reasoning medium): 14.8 bei a_Ω = 3, 4 – die Hängestellen H1 und H3

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `astra-vh-14-8`. Lies `CLAUDE.md` und `versuche/`, vor allem `V-VH148-opus-vh-14-8.md`. Jeder Rechenblock dauert höchstens 30 Minuten.

## Warum dieser Auftrag

In der Klasse (V-h) (k = 1, g = 0, θ ≥ 1, d + e ≤ 2) ist nach Dots Satz V0 (`erkundung/char2-allgemein/chatgpt-f2-verdrehungspreis.md`, gegengelesen #2214) nur noch das Profil 14.8 bei a_Ω = 3 und 4 offen. Opus hat es angegriffen (`erkundung/char2-allgemein/opus-vh-14-8.md`, nicht gegengelesen) und ist bei H1 an der Abbruchregel stehen geblieben. Es fehlt eine neue Idee, kein Rechenaufwand. Deine eigene Arbeit `erkundung/moonshots/astra-verdrehung.md` (gegengelesen) ist die Grundlage dieser ganzen Linie.

## Stand

- Gefallen sind: die symmetrische Alternative, die Rang-eins-Alternative vom Grad zwei, bei a = 4 die Preis-4-Formen, im injektiven Fall j = 1 die Typen quadratisch und gemischt. Neu: j ≤ 2a − 2.
- **H1:** j = 1 mit Kerngerade, Rang-eins-Alternative vom Grad eins. Bei a = 3 bleiben drei Preis-1-Bahnen, bei a = 4 zusätzlich 29 Preis-2-Bahnen. Opus' Gegenmodell (§5.1) besteht in voller Breite den Fixpunkttest, OQ bei e = 1 und k_H = m. Es fehlt genau eine Outputrichtung c. Opus' Diagnose: Ein Ausschluss braucht Information außerhalb des lokalen Quotienten, nämlich die Zuordnung der Ω-Stellen zu ihren linken Paaren und den Brent-Abgleich in den übrigen Koordinaten.
- **H2:** j = 1 injektiv, Typen linear und voll. Das bearbeitet Opus parallel (`auftrag-opus-vh-14-8-injektiv.md`). Nicht Teil dieses Auftrags.
- **H3:** 2 ≤ j ≤ 2a − 2. dim Ker κ ≥ 3j − a ≥ 2, die Kerngeraden-Dichotomie greift nicht, es gibt keine Normalform.

## Ziel

Ein Ziel: **Entscheide H1, und wenn das steht, H3.** Den Weg wählst du.

Gelingt es nicht ganz, liefere eines von beiden:
- die genaue Hängestelle mit einem Gegenmodell, das auch die Information außerhalb des lokalen Quotienten besteht;
- eine Strukturbedingung für den Rest.

Eingänge: dein Bericht `astra-verdrehung.md`, Dots Verdrehungspreis mit Gegenlesung, Opus' 14.8-Bericht (nicht gegengelesen; kennzeichne Schlüsse, die daran hängen), `erkundung/moonshots/claude/opus-vh-ersparnis-eins.md`. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf. Lege gescheiterte Ansätze in `versuche/` ab.

## Lieferung

- Bericht `erkundung/moonshots/astra-vh-14-8.md` mit Ergebnistafel am Anfang. Kennzeichnung [H] hergeleitet, [N] nachgerechnet, [Ü] übernommen, [V] vermutet.
- Programme und Referenzen in `erkundung/moonshots/astra-vh-14-8/`:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH;
  - Referenzen als `.txt` (das Repo ignoriert `.out`);
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit `astra-vh-14-8`. Titel und Commit-Betreff nennen keine Zählerstände, Statuswörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
