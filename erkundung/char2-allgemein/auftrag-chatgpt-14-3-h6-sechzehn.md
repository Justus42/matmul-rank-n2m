Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, H6, die straffen Lagen mit 16 Ω bei θ = 1

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `erkundung/char2-allgemein/chatgpt-14-3-h6.md` (nicht gegengelesen) lässt von H6 bei θ = 1 nur die beiden Tupel mit 16 Ω übrig, je mit zwei straffen, farbdirekten Kernlagen (u = (8,8,8), O = 16):
- π′ = 1, (0,1,0): Resttafel §5.2, β = (9,9,8) und (7,11,8);
- π′ = 2, (0,1,0): kleinster Rest §6.1, β = (9,9,7) und (11,7,7).

Die Hängestelle ist dieselbe: die gemeinsame Rohkopplung der wenigen aktiven Schlüssel mit den inaktiven Ω.

Inzwischen auf `main`:
- `opus-gegenlesung-dot-h5-theta-eins.md`: Deine H5-Kette bei θ = 1 trägt, mit den Präzisierungen R1 bis R8. Lies vor allem Teil 2. Punkt 1 vermutet, dass gegenseitige Sättigung nur Normalenränge 0, 3, 6 zulässt; Punkt 2 sagt, ein voller Vergleich koste β_c − w_c ≥ 1.
- `erkundung/moonshots/claude/antigravity-gegenlesung-satz-k-d.md`: Satz K und Satz D tragen.

## Ziel

Ein Ziel: **Entscheide die vier straffen Lagen mit 16 Ω bei θ = 1.** Ergebnis je Lage: ausgeschlossen oder offen, mit genauer Stelle. Ein Register notwendiger Masken allein entscheidet nichts. θ ≥ 2 ist nicht Gegenstand.

Eingänge: (IH_14), die Berichte zu 14.3, Sätze A bis E, Satz K. R₂(14) ist kein Eingang.

**Abbruchregel:** Nach drei Ansätzen ohne Fortschritt hörst du auf und benennst die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h6-sechzehn.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
