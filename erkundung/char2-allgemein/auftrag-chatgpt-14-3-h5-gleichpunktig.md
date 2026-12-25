Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, H5, (1,1,1) bei θ = 1 mit gleichen Kollisionspunkten

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Nach deinem Bericht `erkundung/char2-allgemein/chatgpt-14-3-h5-theta-eins.md` (nicht gegengelesen) ist (0,1,1) bei θ = 1 ausgeschlossen. Bei θ = 1 bleibt nur (1,1,1) mit P = Q_c: 848 notwendige Masken, Register `chatgpt-14-3-h5-theta-eins/ref/rest-foreign.jsonl`, Hängestelle §5.

Zwei Ansatzpunkte liegen vor:
- Dein eigener aus §5: (S*) erweitern, indem die beiden nativen Labelrichtungen und α* in der Doppelfarbe als fest gekoppelte Spalten geführt werden. Als Prüfstein dienen die 16 Zeilen mit β = (7,7,10).
- Aus Opus' Kartierung (`erkundung/moonshots/claude/opus-kartierung-allgemein.md` §4): Satz B in der Hyperebenenform am Punkt P, der hier zwei Rollen hat (Paket und Kollision).

## Ziel

Ein Ziel: **Entscheide (1,1,1) bei θ = 1 mit gleichen Kollisionspunkten.** Ergebnis: ausgeschlossen oder offen mit genauer Stelle. Ein Register notwendiger Masken allein entscheidet nichts.

Eingänge: (IH_14), die Berichte zu 14.3, deine Sätze A bis D und der reine Relationspreis. R₂(14) ist kein Eingang. θ = 2 und 3 sind nicht Gegenstand.

**Abbruchregel:** Nach drei Ansätzen ohne Fortschritt hörst du auf und benennst die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h5-gleichpunktig.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
