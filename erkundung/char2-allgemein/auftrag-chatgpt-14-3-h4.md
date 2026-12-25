Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, Zweig H4 (θ = 2)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Bei 14.3 sind nach deinen Berichten `chatgpt-14-3-acht.md` und `chatgpt-14-3-ueberschuss.md` sowie Opus' `opus-14-3-normalen.md` nur noch H4, H5 und H6 offen. Von deinen Berichten ist bisher nur `acht` gegengelesen; die Gegenlesung von `ueberschuss` läuft parallel.

H4 ist θ = 2, π′ = 4, (0,1,1). Die Grundlage steht in `opus-14-3-h3.md` §4 und `opus-14-3-normalen.md` §7. Nach deinem `ueberschuss` §6 gilt:
- Bei h = 4 fällt der Fall i = 9.
- Bei h = 4 und i = 8 sind weder x_out = 14 noch (C2) erzwungen. Bei ε = 1 reicht die Ergänzung nicht, und die sechs Schlüssel aus §5.4 benutzen θ = 1.
- h = 5 und 6 (σ ≠ 0, kein gemeinsames α) und ein aktives Ω außerhalb von L sind unbearbeitet.

## Ziel

Ein Ziel: **Entscheide H4.**

Fang mit h = 4 und i = 8 an. Dein Vorschlag in §6 war, ker Δ in G und die zusätzliche Richtung in G/I genau zu bestimmen. Danach kommen h = 5 und 6 und der Fall Ω außerhalb von L.

- Für jeden Unterfall gibt es ein Ergebnis: ausgeschlossen oder offen, mit der genauen Stelle.
- Eingänge: (IH_14), die Berichte zu 14.3 und deine Sätze A, B und C. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einem Unterfall nach drei Ansätzen keinen Fortschritt, geh zum nächsten und benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h4.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Lege keine Kopie von `CLAUDE.md` ins ZIP. Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
