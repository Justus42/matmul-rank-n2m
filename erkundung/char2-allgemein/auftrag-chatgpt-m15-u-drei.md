Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): ⟨3,2,15⟩, Qp-Zeilen bei u = 3, dim K₀ = 1

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Bei u = 2 sind die 30 Modelle mit B* = 28 nach deinem Bericht `erkundung/char2-allgemein/chatgpt-m15-qp-rest.md` (nicht gegengelesen) ausgeschlossen. Das gelang über den Teilrangpreis (RP), die gemeinsame Hebung der χ = 1-Vertreter und den Zielpreis (ZP). Du vermutest dort (§6), dass dieses Vorgehen auf andere reine Graphpaarprofile mit explizitem Γ und kleinem rem übertragbar ist.

Bei **u = 3** sind nach `fable-m15-q-merkmal.md` (Fable, nicht gegengelesen) von 228 Modellen mit dim K₀ = 1 noch 66 offen; 54 davon sind nicht getestet. Register und Programme liegen in `fable-m15-q-merkmal/`. Opus' Farbzerlegung (`opus-m15-qp-farben.md` §1.2) ist für u = 2 und ε = 0 hergeleitet. Ob und wie sie bei u = 3 gilt, ist zuerst zu klären.

## Ziel

Ein Ziel: **Entscheide die 66 Modelle bei u = 3, dim K₀ = 1.** Ergebnis je Modell: ausgeschlossen oder offen, mit genauer Stelle. Eine heuristische Suche entscheidet nichts. ε > 0, dim K₀ ≥ 2 und u = 4 sind nicht Gegenstand.

Eingänge: (IH_15), die genannten Berichte. R₂(15) ist kein Eingang.

**Abbruchregel:** Nach drei Ansätzen ohne Fortschritt hörst du auf und benennst die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-m15-u-drei.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
