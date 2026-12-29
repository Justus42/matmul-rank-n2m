Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): 14.3 H6 – spaltenfreier Codewort-Inzidenztest für k = 1, r = 2

Auftragsnummer: `opus-14-3-h6-codewort-inzidenz`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

## Lage

In deiner Gegenlesung `erkundung/char2-allgemein/opus-gegenlesung-x-drei-fuenf.md` §4 Punkt 2 schlägst du einen endlichen, m-unabhängigen Test vor (vermutet, nicht gerechnet).
- Ein Wort M ∈ ker T_in vom Gewicht ≥ 9 (Satz D) schneidet jede der 21 Gruppen in 0 oder mindestens 2 Elementen.
- Nach Lemma L (OPR) liegen die Elemente in jeder getroffenen Gruppe auf mindestens zwei verschiedenen Geraden durch den Gruppenpunkt.

Zusammen mit K4 auf den M-Zeilen könnte das die offenen k = 1-Klassen bei r = 2 (κ = 9, 10, 11) treffen. Ebenso den Pilotrest (κ, k, r) = (11, 1, 2) aus `chatgpt-f2-dualer-defektkern.md` §5 und die k = 1-Reste aus `chatgpt-f2-x-drei-fuenf.md` §7.

## Ziel

Ein Ziel: **Führe diesen Test vollständig aus und entscheide, welche k = 1-Lagen bei r = 2 in H6 (m = 14, u = 0, ρ′ = 1) er ausschließt.**

- Leite zuerst die Bedingungen sauber her (Gewicht, Gruppenschnitte, zwei Geraden je Gruppe, Lage der höchstens κ − wt(M) Inaktiven außerhalb des Trägers, K4 auf den M-Zeilen). Kennzeichne, was übernommen ist.
- Zähle dann die Liniendaten (p_i, q_i) über F₂³ bis auf GL₃(F₂) und Umnummerierung vollständig auf. Das ist eine endliche Rechnung ohne m. Rechenblöcke höchstens 30 Minuten.
- Gibt es überlebende Lagen, nenne ihre Zahl und Struktur und prüfe die übrigen Bedingungen aus Teil V §7 (MPreis, NK) auf ihnen.

Eingänge: deine H6-Berichte (ORR, OPR, OFZ, OGL), Teil V und der Defektkern-Bericht in den gegengelesenen Punkten. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es nach drei Ansätzen kein tragfähiges Kriterium, benenne die Hängestelle und hör auf.

## Lieferung

- Bericht `erkundung/char2-allgemein/opus-14-3-h6-codewort-inzidenz.md` mit Ergebnistafel am Anfang.
- Programme und Referenzen in `erkundung/char2-allgemein/opus-14-3-h6-codewort-inzidenz/`:
  - POSIX-`run.sh`, Rückgabecode 0;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Gescheiterte Ansätze nach `versuche/`.
- Kennzeichnung [H], [N], [Ü], [V] wie in deinen Vorberichten.
- Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
