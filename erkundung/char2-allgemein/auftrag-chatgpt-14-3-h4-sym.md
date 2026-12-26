Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, H4 außen, die vier symmetrischen Masken

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-14-3-h4-asym.md` (nicht gegengelesen) schließt die vier asymmetrischen Masken 215, 241, 265 und 286 aus. Er nutzt dafür den Farbtransporter T_in auf X₀ und die Verschärfung (D). Die Bäume laufen vollständig durch, ohne CAP und ohne volles Orientierungsblatt.

Von H4 außen bleiben 44 Zweige in den Masken 656, 689, 727 und 757, je zehn Achter und ein Siebener. Restregister: `chatgpt-14-3-h4-asym/ref/branches-final.jsonl`, `graphs-final.jsonl` und `qregister-final.jsonl`, dazu `chatgpt-14-3-h4-achter/ref/sym-rest-new.txt` mit 17 284 Code-γ-Wahlen.

Dein eigener Hinweis (§6): T_in auf X₀ sollte auch bei den symmetrischen Achtern tragen, wenn t = g. Die Verschärfung (D) darf aber nicht ungeprüft übertragen werden. Bei t > g brauchst du zuerst den gemeinsamen Relationsannullator aus `chatgpt-14-3-h4-achter.md` §5. Beim Siebenermuster N₁ steht in `chatgpt-14-3-h4-achter.md` §6 eine feste e-Referenz bereit.

## Ziel

Ein Ziel: **Entscheide die vier symmetrischen Masken (656, 689, 727, 757).** Beginne mit den Achtern bei t = g. Dann folgen die Achter bei t > g und die Siebener, zuerst N₁. Ergebnis je Maske: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss. H5 und H6 sind nicht Gegenstand.

Eingänge: (IH_14), die Berichte zu 14.3, Sätze A bis H, Satz K, Satz L. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einer Maske nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zur nächsten.

## Lieferung

- Ein Bericht `chatgpt-14-3-h4-sym.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
