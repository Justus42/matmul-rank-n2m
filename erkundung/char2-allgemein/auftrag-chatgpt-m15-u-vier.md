Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): ⟨3,2,15⟩, Qp-Zeile bei u = 4, dim K₀ = 1

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Nach deinen Berichten `chatgpt-m15-qp-rest.md` (u = 2) und `chatgpt-m15-u-drei.md` (u = 3) sind die Qp-Zeilen bei dim K₀ = 1 und ε = 0 ausgeschlossen. Beide sind nicht gegengelesen; die Gegenlesung läuft.

Offen ist u = 4, also 15.10 (4,2,2), mit dim K₀ = 1. Nach `fable-m15-q-merkmal.md` §4 (H2′) gilt dort:
- U_r ist echt größer als der Spann der K₀-Zeilen.
- dim P = 25.
- Es gibt 2 + σ neue Formen.
- Lemma P und Satz Z gelten.
- Bearbeitet ist der Fall bisher nicht.

Nach `chatgpt-m15-theta-vier.md` (H2) fehlen dort zwei Merkmalszeilen aus Q. Prüfe zuerst ε und ob die Farbzerlegung gilt.

## Ziel

Ein Ziel: **Entscheide 15.10 (4,2,2) bei dim K₀ = 1.** Ergebnis je Modell: ausgeschlossen oder offen, mit genauer Stelle. Eine heuristische Suche entscheidet nichts. dim K₀ ≥ 2 und andere Zeilen sind nicht Gegenstand.

Eingänge: (IH_15), die genannten Berichte. R₂(15) ist kein Eingang.

**Abbruchregel:** Nach drei Ansätzen ohne Fortschritt hörst du auf und benennst die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-m15-u-vier.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
