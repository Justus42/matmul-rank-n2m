Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): 14.8, injektiver Fall j = 1 – Typen linear und voll

Auftragsnummer: `opus-vh-14-8-injektiv`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

## Lage

Dein Bericht `erkundung/char2-allgemein/opus-vh-14-8.md` (nicht gegengelesen) lässt 14.8 bei a_Ω = 3, 4 offen, mit drei Hängestellen:
- H1: j = 1 mit Kerngerade, Rang-eins-Alternative vom Grad eins, drei Preis-1-Bahnen (bei a = 4 zusätzlich 29 Preis-2-Bahnen), mit Gegenmodell im lokalen Quotienten;
- H2: j = 1 injektiv, Typen „linear“ und „voll“, Relationsraum der Kodimension 4; die Paartafeln lassen 480 bzw. 1 130 Bahnen stehen;
- H3: 2 ≤ j ≤ 2a − 2.

Dots Verdrehungspreis (OQ, Eingangsfixpunkttest) ist gegengelesen (#2214) und darf als Eingang dienen, mit den Präzisierungen dort.

## Ziel

Ein Ziel: **Entscheide H2.**

- Gesucht ist eine Normalform des vierdimensionalen Relationsraums R unter dem Stabilisator und GL₂ oder eine stärkere lineare Bedingung aus Tripeln, wie in deinem §5.2 genannt.
- Deine Stichproben (§4.5) legen nahe: Beim vollen Typ fällt alles am Eingang, beim linearen Typ hat jeder Überlebende Preis ≥ 5 > e. Mache daraus einen vollständigen Nachweis oder finde das Gegenbeispiel.
- H1 und H3 gehören nicht zu diesem Auftrag. Fällt dir dabei etwas zu H1 auf, nenne es in höchstens drei Sätzen als vermutet.

Eingänge: dein Bericht, Dots Verdrehungspreis mit Gegenlesung, Astra (`erkundung/moonshots/astra-verdrehung.md`, gegengelesen). R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle mit einem kleinen Gegenmodell und hör auf. Rechenblöcke höchstens 30 Minuten.

## Lieferung

- Bericht `erkundung/char2-allgemein/opus-vh-14-8-injektiv.md` mit Ergebnistafel am Anfang.
- Programme und Referenzen in `erkundung/char2-allgemein/opus-vh-14-8-injektiv/`:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH;
  - Referenzen als `.txt` (das Repo ignoriert `.out`);
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Gescheiterte Ansätze nach `versuche/`.
- Kennzeichnung [H], [N], [Ü], [V].
- Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
