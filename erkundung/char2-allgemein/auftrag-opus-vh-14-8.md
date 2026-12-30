Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): 14.8 bei a_Ω = 3, 4 – der Rest von (V-h) für den Wert 70

Auftragsnummer: `opus-vh-14-8`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

## Lage

- Dots Bericht `erkundung/char2-allgemein/chatgpt-f2-verdrehungspreis.md` (Prüfer im Ordner `chatgpt-f2-nachtsitzung/`, Programme `twist*.py`; nicht gegengelesen, Gegenlesung läuft parallel) zeigt Satz V0: In der Klasse k = 1, g = 0, θ ≥ 1, d + e ≤ 2 ist h* = 0 mit a_Ω ≤ 2 unmöglich.
  - Damit fallen E₁₁ und 14.7, dazu bei 14.8 der Zweig a_Ω = 2.
  - Offen bei 14.8 (d = 2, h* = 0) bleiben a_Ω = 3 und a_Ω = 4.
  - Unter j = 1 mit eindimensionalem Kreuzkern bleiben dort laut §7 nur 15 Formen mit Outputpreis eins (a_Ω = 3). Bei a_Ω = 4 fallen nur die Formen mit Preis 4.
  - Für j > 1 oder eine injektive Kreuzabbildung behauptet Dot nichts.
- Dein Bericht `opus-vh-frobenius.md` zeigt: Jedes 14.8-Verfahren ist verdreht (E3), und FS liefert n = n₀ nicht.
- Für den Wert 70 (m = 14) ist 14.8 mit a_Ω = 3, 4 damit der letzte offene Teil von (V-h).

## Ziel

Ein Ziel: **Entscheide 14.8 bei a_Ω = 3 und a_Ω = 4.**

- Gliedere nach j = dim T − n und nach der Form des Kreuzkerns (Astra §3). Für j = 1 mit Kerngerade kannst du auf Dots Normalform und den Outputpreis OQ aufbauen. Prüfe dabei die 15 Preis-1-Formen selbst.
- Für j ≥ 2 oder eine injektive Kreuzabbildung: Leite eine Schranke für j her (Dot nennt die Rang-eins-Freiheit des minimalen Quotienten als Ansatz) und schließe die übrigen Lagen oder nenne die Bruchstelle.

Eingänge: Astra `erkundung/moonshots/astra-verdrehung.md` mit Gegenlesung, `erkundung/moonshots/claude/opus-vh-ersparnis-eins.md`, Dots Verdrehungspreis (nicht gegengelesen; kennzeichne Schlüsse, die daran hängen), dein `opus-vh-frobenius.md`. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle mit einem kleinen Gegenmodell und hör auf. Rechenblöcke höchstens 30 Minuten.

## Lieferung

- Bericht `erkundung/char2-allgemein/opus-vh-14-8.md` mit Ergebnistafel am Anfang.
- Programme und Referenzen in `erkundung/char2-allgemein/opus-vh-14-8/`:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH (eigene Module über den Skriptpfad laden);
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Gescheiterte Ansätze nach `versuche/`.
- Kennzeichnung [H], [N], [Ü], [V].
- Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
