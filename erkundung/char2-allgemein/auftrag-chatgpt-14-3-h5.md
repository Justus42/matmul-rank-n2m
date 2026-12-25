Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, Zweig H5 (π′ = 3)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Bei 14.3 sind nach deinen Berichten (`chatgpt-14-3-acht`, `-ueberschuss`, `-h4`) und Opus' `opus-14-3-normalen.md` noch offen:
- H4 im Außenzweig, als Register notwendiger Masken;
- **H5 (π′ = 3)**;
- H6 (π′ = 1, 2).

Stand der Gegenlesungen:
- `acht` ist gegengelesen (`opus-gegenlesung-dot-143.md`).
- `ueberschuss` ist gegengelesen (`opus-gegenlesung-dot-ueberschuss.md`): trägt, mit Präzisierungen P1 bis P4.
- Die Gegenlesung von `h4` läuft parallel.

H5 nach `opus-14-3-normalen.md` §8 und `opus-14-3-theta-zwei.md` §7:
- Bei (0,1,1) und θ = 1 gibt es genau eine Kollision P–Q in einer Farbe c* ≠ c_Y, und |Ω| = 17.
- Die Binarität von ℰ (Analogon zu `erkundung/moonshots/3213-fanokern/chatgpt-13-3-pi-drei.md` §3.2) ist bei 14 nicht übertragen.
- Bedingt ausgeschlossen ist nur der Rang-zwei-Fall bei binärer ℰ.
- Offen sind die kollineare Kollision, θ = 2 bei (0,1,1) und das Tupel (1,1,1) mit k_H = 11 (ℰ nicht surjektiv, K dreidimensional).

Deine Werkzeuge aus `h4` §4 (labelkorrigierter Kreuzblock, 3h ≤ 14) und §6 (κ₀ ≤ 11 über Mindestgewicht sieben) könnten hier direkt greifen.

## Ziel

Ein Ziel: **Entscheide H5.** Fang mit (0,1,1), θ = 1 an: zuerst die Binarität von ℰ, dann die kollineare Kollision. Danach θ = 2 bei (0,1,1) und zuletzt (1,1,1).

- Für jeden Unterfall gibt es ein Ergebnis: ausgeschlossen oder offen, mit der genauen Stelle.
- Eingänge: (IH_14), die Berichte zu 14.3 und deine Sätze A, B und C sowie die Werkzeuge aus `h4`. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einem Unterfall nach drei Ansätzen keinen Fortschritt, geh zum nächsten und benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h5.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
