Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, H5 bei θ = 2, die nichtbinären Reste

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-14-3-h5-nichtbinaer.md` (nicht gegengelesen) schließt die nichtbinäre Schicht u = 1, θ = 3 ganz aus. Bei θ = 2 bleiben Reste, mit Register in `chatgpt-14-3-h5-nichtbinaer/ref/`:
- `rest-u1.jsonl`: u = 1, 65 Masken mit 187 Auswahlzweigen, alle β = (7,7,10), w = (7,7,9). 34 Zeilen erlauben nach dem Pilot nur k = 1.
- `rest-u0.jsonl`: u = 0, 1 200 Masken, alle h = 5 und r = n = 1. Davon 1 008 bei P = Q und 192 bei P ≠ Q; 16 Masken liegen am Sechserrand.

Deine Hängestelle (§6): Gebraucht wird der **Längenpreis im tatsächlichen gemeinsamen Bild**. Das heißt, genau 17 bzw. 18 Ω mit denselben ν_b, die dadurch erzwungenen reinen Punktstücke, die Klassenquotienten und die 24 unabhängigen reinen Pfade, bei k > 0 dazu die gemeinsamen Kernkarten. Dein Vorschlag: zuerst ein gemeinsamer eindimensionaler K₂-Lift bei den 34 Zeilen mit k = 1, dann ein Aktiv-/Inaktiv-Lift im Stil von H4N §5 mit einem Paket und dem Einzel-Y.

Die Gegenlesung `antigravity-gegenlesung-reste.md` hat H4N (dein H4-nichtbinär-Bericht) gelesen: trägt mit Präzisierungen.

## Ziel

Ein Ziel: **Entscheide die nichtbinären H5-Reste bei θ = 2.** Zuerst u = 1 (65 Masken), dann u = 0 bei P ≠ Q (192), dann bei P = Q (1 008). Ergebnis je Register: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss. H4 und H6 sind nicht Gegenstand.

Eingänge: (IH_14), die Berichte zu 14.3, Sätze A bis H, Satz K, Satz L. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einem Register nach drei Ansätzen keinen Fortschritt, geh zum nächsten und benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h5-nichtbinaer-rest.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
