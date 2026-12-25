Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): ⟨3,2,15⟩, die 30 Modelle bei u = 2, B* = 28

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Für den F₂-Eintrag soll neben 70 auch 75 (m = 15) erreicht werden. Bei 15.9 (2,1,1) und 15.10 (2,2,0) mit dim K₀ = 1 bleiben nach `erkundung/char2-allgemein/opus-m15-qp-farben.md` (Opus, nicht gegengelesen) 30 Modelle offen:
- **c = 4, sechs Modelle:** 249 Paare (θ, n) in 103 Klassen;
- **c = 3, 24 Modelle:** 1623 Paare in 649 Klassen.

Vorhanden sind:
- die Farbzerlegung P = ⊕_v P^(v);
- die Rangschranke Satz R;
- die Regenbogenbedingung (b) für χ = 0-Stellen.

Opus' Hängestelle (§4 und `versuche/V-QPF-qp-farben-m15.md`): Entscheidbar wäre der Rest nur mit einer vollständigen Suche über die Färbungen (N_p^(v)) unter (a) und (b) zugleich. Seine lokale Suche fand keine Färbung über 39 Zielrichtungen, ist aber heuristisch.

Grundlage ist Fables `fable-m15-q-merkmal.md` (Lemma P, Satz Z), ebenfalls nicht gegengelesen. Register und Programme: `opus-m15-qp-farben/` und `fable-m15-q-merkmal/`.

## Ziel

Ein Ziel: **Entscheide die 30 Modelle.** Das geht mit einer vollständigen, nachprüfbaren Suche über die Färbungen oder mit einem Handargument, das sie ersetzt. Ergebnis je Modell: ausgeschlossen oder offen, mit genauer Stelle. Eine heuristische Suche entscheidet nichts. ε > 0 ist nicht Gegenstand.

Eingänge: (IH_15), die genannten Berichte. R₂(15) ist kein Eingang.

**Abbruchregel:** Nach drei Ansätzen ohne Fortschritt hörst du auf und benennst die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-m15-qp-rest.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
