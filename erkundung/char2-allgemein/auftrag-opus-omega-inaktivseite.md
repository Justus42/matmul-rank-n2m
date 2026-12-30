Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): (1, 1, 1) bei m = 14 – Abgleich des u = 1-Registers und die Inaktivseite

Auftragsnummer: `opus-omega-inaktivseite`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

## Lage

Dein Bericht `erkundung/char2-allgemein/opus-omega-normalenquotient.md` (nicht gegengelesen) gibt die Sätze NΩ, CΩ und N6Ω. Bei (1, 1, 1), π′ = 2 gilt D_N ≤ 6 ohne Schranke an b_N. Mit SLOT gilt in jeder Lage Σ d_n^in + 7v − 4s ≤ 6.

Nach §5.2 bleiben zwei Punkte offen:
- eine untere Schranke für Σ d_n^in auf der Inaktivseite bei u = 1, als Gegenstück zu Klein und Graph;
- der Abgleich mit Antigravitys u = 1-Registern (`antigravity-14-3-h6-u-eins-zwei.md` und `-rest.md`, darunter die 936 Zeilen bei θ = 2, n = 2).

## Ziel

Ein Ziel: **Entscheide, welche Zeilen der u = 1-Register bei (1, 1, 1), π′ = 2 durch N6Ω und SLOT fallen, und schließe den Rest über eine Inaktiv-Untergrenze.**

1. Übersetze die Registerzeilen in (j, s, v, Σ d_n^in) und wende die Slotform an. Leite die Zuordnung her und erzeuge sie per Programm.
2. Leite für die verbleibenden Zeilen eine untere Schranke für Σ d_n^in bei u = 1 her. Ausgangspunkt ist die Struktur der Punktrelation und der Inaktivcodes in den u = 1-Berichten. Wende sie an.
3. Nur wenn 1 und 2 stehen: ein N0-Gegenstück für Y + Ω (Volltest wie in NR §5).

Eingänge: der Normalen-Bericht mit deiner Gegenlesung, dein NΩ-Bericht, die u = 1-Berichte von Antigravity mit ihren Gegenlesungen. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die am NΩ-Bericht hängen (nicht gegengelesen).

**Abbruchregel:** Gibt es nach drei Ansätzen für Punkt 2 keinen Fortschritt, benenne die Hängestelle mit einem kleinen Gegenmodell und hör auf. Rechenblöcke höchstens 30 Minuten.

## Lieferung

- Bericht `erkundung/char2-allgemein/opus-omega-inaktivseite.md` mit Ergebnistafel am Anfang.
- Programme und Referenzen in `erkundung/char2-allgemein/opus-omega-inaktivseite/`:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Gescheiterte Ansätze nach `versuche/`.
- Kennzeichnung [H], [N], [Ü], [V].
- Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
