Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): x.3-Satz, zweiter Teil – θ = 1 ohne Dreikollision

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-f2-x-drei-satz.md` (nicht gegengelesen, vom Begleitchat nachgelaufen) bringt:
- **Satz X3-T:** Der Dreikollisionszweig ist für alle 13 ≤ m ≤ 15 einheitlich ausgeschlossen, einschließlich des nichtbinären Falls bei m = 15.
- die allgemeinen Sätze **SKl** (sichtbare Kreuzklassen), **Kt** (Kernträgerpreis), **O** (Außenrelationen) und **L** (Neun-Slot-Preis).

Offen sind nach §8 noch:
1. θ = 1 und (u, d_Ω, q) = (0, 0, 1) ohne Dreikollision, also π′ = 3 mit Q = R und π′ = 2 mit zwei oder drei gleichen Außenpunkten;
2. θ = 1 mit d_Ω > 0, u > 0 oder q = 0;
3. θ ≥ 2.

Dein Vorschlag dort (vermutet): SKl mit der exakten Größe r_c^{vis} und dem echten Schnitt B^E ∩ (A⊗Ŵ_c), damit bei zwei Kollisionen die fehlende Dimension herauskommt, zuerst am Beispiel β = (6, 10, 10).

## Ziel

Ein Ziel: **Schließe Rest 1, einheitlich für 13 ≤ m ≤ 15**, dann, wenn Zeit bleibt, Rest 2. Gleiche Bauweise wie im ersten Teil:
- lineare Algebra;
- kleine endliche Restrechnungen, die nicht von m abhängen;
- keine Profilregister.

Gelingt es nicht ganz: Liefere einen Teilsatz und den Rest als Strukturbedingung, oder die genaue Bruchstelle mit einem kleinen Gegenmodell.

Eingänge: (IH_m). R₂(14) und R₂(15) sind keine Eingänge. Antigravity liest X3-T derzeit gegen. Ändert seine Gegenlesung einen Eingang, gilt sie. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-f2-x-drei-zwei.md` als Datei, mit einer Tafel am Anfang: Satz, Voraussetzungen, Geltungsbereich, offene Teile. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Wenn es Rechnungen gibt: ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten; vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
