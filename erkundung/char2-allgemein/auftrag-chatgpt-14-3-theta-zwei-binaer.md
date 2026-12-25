Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, die binären Masken bei θ ≥ 2

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Bei 14.3 ist θ = 1 ganz ausgeschlossen und gegengelesen. Offen sind nur die θ ≥ 2-Zweige: H4 außen, H5 bei θ = 2 und 3, H6 bei θ ≥ 2.

Für den **nichtbinären** Teil zeigt Fable in `erkundung/moonshots/claude/fable-theta-zwei.md` (Satz M), dass Brent und Ausrichtung allein nichts ausschließen. Ein Ausschluss muss die Länge 69 benutzen, also dim V = 27, Klassenbudgets und Punktpreise. Daran arbeitet ein eigener Auftrag.

Der **binäre** Teil (r_σ = 0) ist davon nicht berührt und nach Fable §8 von niemandem bearbeitet. Gemeint sind diese Register notwendiger Masken:
- H4 außen: 2 108 binäre Masken, `chatgpt-14-3-h4.md` und Register dort;
- H5 bei θ = 2, u = 0, binär: 39 840 Masken bei P = Q und 14 340 bei P ≠ Q, `chatgpt-14-3-h5.md` §5;
- H5 bei u = 1, θ = 2 und 3, binär: `uone-bin.jsonl`, `chatgpt-14-3-h5.md` §6.

Seither sind dazugekommen:
- deine Sätze E und F–H und der reine Relationspreis;
- der einseitige und der gegenseitige Sättigungstest;
- Opus' Gegenlesung `opus-gegenlesung-dot-h5-theta-eins.md`, Teil 2. Dort steht: Ein voller Vergleich kostet β_c − w_c ≥ 1 (Punkt 2), und Satz E gilt bei θ = 2 vielleicht über das zweite Label (Punkt 3).

## Ziel

Ein Ziel: **Entscheide die binären Masken bei θ ≥ 2.** Beginne mit H4 außen, dann H5 bei θ = 2 mit u = 0, zuletzt u = 1. Ergebnis je Register: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Ein Register notwendiger Masken allein entscheidet nichts. Der nichtbinäre Teil ist nicht Gegenstand.

Eingänge: (IH_14), die Berichte zu 14.3, Sätze A bis H, Satz K. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einem Register nach drei Ansätzen keinen Fortschritt, geh zum nächsten und benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-theta-zwei-binaer.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
