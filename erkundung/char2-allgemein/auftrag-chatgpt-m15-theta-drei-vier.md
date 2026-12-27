Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): m = 15, Prüfpunkt (4) aus theta-drei bei m′ = 14 schließen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Viele Ausschlüsse bei m = 15 gelten bei m′ = 14 nur unter der Projektionsungleichung (4) aus `chatgpt-m15-theta-drei.md` §§2–3:
- h = 7, j(ℒ) = 2, m′ = 14: ohne (4) bleiben B* = 22, 23 offen;
- Nr. 23 bei h ≤ 6: die zwei B24-Markierungen hängen an (4);
- Nr. 17 bei m′ = 14 hängt ebenfalls an (4).

Dein Bericht `chatgpt-m15-r3h-h-sieben.md` §4 zeigt mit einem synthetischen Gegenmodell (`projection_control.py`), dass (4) nicht allein aus der Rohpfad-Schranke folgt. Die Gegenlesung `opus-gegenlesung-mehrkanal-pole.md` (Teil 1 (c), Teil 2 Punkt 1, vermutet) schlägt einen Weg über Satz P vor:
- Gibt es eine binäre Abbildung G*, die alle B tatsächlichen τ-Richtungen erhält und G*(κ) ≠ 0 erfüllt, so ist das Vergessen des G*-Labels eine labelweise Projektion mit Kern ⟨κ⟩.
- Satz P gibt dann Verlust ≤ 1 für den reinen Spann, also (4).
- Die Existenz von G* ist nach Satz S eine Syzygienfrage: eine lineare Syzygie des τ-Annullators mit nichtnulliger j-Komponente.

## Ziel

Ein Ziel: **Beweise (4) bei m′ = 14 ohne R₂(15), oder grenze genau ein, wo es scheitert.** Prüfe zuerst den Weg über G* und Satz P auf den m′ = 14-Tafeln aus theta-drei. Andere Wege sind erlaubt, wenn sie kürzer sind. Gelingt (4) nur für einen Teil der Tafeln, liefere das Restregister. Hält (4) an einer Stelle nicht, liefere das Modell und die Folge für die drei Zeilen oben.

Eingänge: (IH₁₅) und die Berichte zu m = 15. R₂(15) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen. Aus einer Suchgrenze folgt kein Ausschluss.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-m15-theta-drei-vier.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten; vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
