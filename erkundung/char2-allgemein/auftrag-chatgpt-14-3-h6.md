Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, Zweig H6 (π′ = 1, 2)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Bei 14.3 ist H5 bei θ = 1 nach deinen drei Berichten (`chatgpt-14-3-h5`, `-h5-theta-eins`, `-h5-gleichpunktig`) ganz ausgeschlossen, noch nicht gegengelesen. Offen bleiben:
- H4 außen;
- H5 bei θ = 2 und 3;
- **H6 (π′ = 1, 2)**, bisher von niemandem bearbeitet außer Opus' drei Ansätzen.

H6 nach `erkundung/char2-allgemein/opus-14-3-normalen.md` §9:
- β = 26 bzw. 25.
- Binarität und Kollisionsstruktur sind nicht übertragen (`opus-14-3-kappa.md` §3).
- Selbst unter Direktheit und Injektivität gibt Satz B nur |Ω| ≤ 16. Die Tupel mit s = 1 haben |Ω| = 16; dort bräuchte man min_c(u_c + s_c) ≤ 7 oder eine Hyperebene. Tupel mit s ≥ 2 fielen unter Direktheit und Injektivität, beides ist nicht erzwungen.

Neue allgemeine Werkzeuge seither:
- `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md`: Satz K in m-Form (Teil C: ausgerichtetes Bild hat durch drei teilbare Kodimension) und Satz D mit Dimensionsschranke. Lies §6, welche Eingänge dort entbehrlich sind.
- Dein Satz E aus `chatgpt-14-3-h5-gleichpunktig.md` §3 und der reine Relationspreis.
- `erkundung/moonshots/claude/opus-kartierung-allgemein.md` §4, Zeile H6.

## Ziel

Ein Ziel: **Entscheide H6.** Die Reihenfolge der Unterfälle wählst du. Für jeden Unterfall gibt es ein Ergebnis: ausgeschlossen oder offen, mit genauer Stelle. Ein Register notwendiger Masken allein entscheidet nichts.

Eingänge: (IH_14), die Berichte zu 14.3, Sätze A bis E, Satz K. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einem Unterfall nach drei Ansätzen keinen Fortschritt, geh zum nächsten und benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h6.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
