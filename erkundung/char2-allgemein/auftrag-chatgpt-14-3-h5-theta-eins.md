Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, H5, Rest bei θ = 1

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `erkundung/char2-allgemein/chatgpt-14-3-h5.md` (nicht gegengelesen) lässt bei θ = 1 zwei Reste:
- **(0,1,1), volle Kollision:** acht notwendige Masken, β = (10,6,8), Register `chatgpt-14-3-h5/ref/bin.jsonl` (§4.1). Du schlägst dort selbst den nächsten Test vor: die acht Masken in einem gemeinsamen rechten Bildraum über K und A⊗⟨α⟩ halten, danach die 17 Klassenvektoren gleichzeitig rekonstruieren.
- **(1,1,1), gleiche Kollisionspunkte P = Q_c:** 1468 Masken, Register `chatgpt-14-3-h5/ref/uone-theta1.jsonl` (§6). Es fehlt eine Aussage zum gleichpunktigen Mischlabel in der Doppelfarbe oder ein gemeinsamer Bildlift.

Opus' Gegenlesung `opus-gegenlesung-dot-h4.md` (H4-Innenfall trägt, Präzisierungen Q1–Q3) ist inzwischen auf `main`. Lies die Präzisierungen, bevor du die Kontraktion aus `h4` erneut benutzt.

## Ziel

Ein Ziel: **Entscheide θ = 1 bei H5.**
1. Zuerst die acht Masken bei (0,1,1).
2. Nur wenn Teil 1 entschieden ist: der gleichpunktige Fall bei (1,1,1).

Ergebnis je Teil: ausgeschlossen oder offen, mit genauer Stelle. Ein Register notwendiger Masken allein entscheidet nichts.

Eingänge: (IH_14), die Berichte zu 14.3, deine Sätze A bis D. R₂(14) ist kein Eingang. θ = 2 und 3 sind nicht Gegenstand.

**Abbruchregel:** Gibt es bei einem Teil nach drei Ansätzen keinen Fortschritt, hör auf und benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h5-theta-eins.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
