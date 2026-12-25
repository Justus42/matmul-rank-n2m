Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): ⟨3,2,14⟩ über F₂, Profil 14.3, die gehobene Kopplung bei (8, 8, 8)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Profil 14.3 ist der letzte offene Fall für R₂(⟨3,2,14⟩) = 70. Die Berichte dazu stammen alle von Opus und sind nicht gegengelesen:
- `erkundung/char2-allgemein/opus-14-3-kappa.md`: Kopplungsmodell, Lemma S, H2 (a).
- `erkundung/char2-allgemein/opus-14-3-h3.md`: Ergänzungslemma, H3a, H3b.
- `erkundung/char2-allgemein/opus-14-3-acht.md`: das gehobene Modell (der Stand).

An drei Stellen ist das Kopplungsmodell bei den Schranken (8, 8, 8) erfüllbar:
- H2 (b) bei β = (6, 9, 9);
- H3b bei β = (9, 8, 6);
- H3b bei β = (11, 6, 6).

`opus-14-3-acht.md` hat das Modell für H2 (b) gehoben und vier Bedingungen hergeleitet:
- **(Z):** realisierbare Ω;
- **(D):** Lemma S an reinen Rechten;
- **(N):** Normalenrang;
- **(O):** die Ω-Bilanz, Σ dim Z ≥ 16.

Ergebnisse dort:
- Jedes gerechnete gehobene Modell hat einen Rang-eins-Spann von 65 < 69 und erreicht Σ dim Z nur bis 14.
- (O) allein ist erfüllbar, scheitert dann aber am Normalenrang.
- Ob alle vier zusammen erfüllbar sind, hat kein Löser entschieden: CaDiCaL lief bis 1700 s, CP-SAT bis 1600 s, beide ohne Antwort (§6).

Die Programme liegen in `opus-14-3-acht/`. Für die Vermutung zur fehlenden Relationenform siehe §7 dort.

## Ziel

Ein Ziel: **Entscheide H2 (b) bei β = (6, 9, 9).** Zeige, dass (Z), (D), (N) und (O) zusammen unerfüllbar sind, oder finde ein Modell, das alle vier erfüllt.

- Ein Beweis von Hand ist ausdrücklich erwünscht. Die Spannung liegt nach `opus-14-3-acht` §6 zwischen (O) und (N). Eine Ungleichung, die beide verbindet, würde reichen.
- Eine Rechnung ist ebenso zulässig: eine bessere Kodierung, eine Zerlegung in kleinere Fälle oder eine Symmetriereduktion. Prüfe die Kodierung gegen `opus-14-3-acht/hebung.py` und `pruefe_hebung.py`.
- Findest du ein Modell, das alle vier Bedingungen erfüllt, prüfe es mit `pruefe_hebung.py`. Benenne dann, was einem Verfahren der Länge 69 noch fehlt. Ein solcher Fund wäre ein Befund gegen R₂(14) = 70 und deshalb besonders wichtig.
- Eingänge: (IH_14) und die genannten Berichte. R₂(14) ist kein Eingang.
- Leitet sich das Ergebnis auf die beiden H3b-Fälle (9, 8, 6) und (11, 6, 6) über, sag das und begründe es. Ausführen musst du es dort nicht.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-14-3-acht.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
