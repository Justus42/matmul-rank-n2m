Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, H4 außen, die Achter und Siebener

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-14-3-h4-klebung.md` (nicht gegengelesen) schließt alle 172 Neunerzweige aus. Es bleiben 48 Zweige: 44 Achter und 4 Siebener mit 10 Rohgraphen. Alle acht Masken sind noch vertreten. Register: `chatgpt-14-3-h4-klebung/ref/rest-branches.jsonl`, `rest-keptgraphs.jsonl`, `rest-qregister.jsonl`, `asym-code-rest.txt`, `symcounts.txt`, `sym9reg.txt`.

Deine Hängestellen (§5):
- **Asymmetrische Achter:** 11 572 CAP-Wahlen der Etikettenklebung, dazu der rohe Gruppen- und Brent-Lift der 1 408 Fälle mit Bildlösung. Die Schwierigkeit: zwei Slots, und der Transporter ist nur auf X_in festgelegt.
- **Symmetrische Achter:** vollständige Orientierungsklebung und Slotkoeffizienten bei mehreren Slots, bei t > g zusätzlich der Fehlerwert.
- **Siebener:** die drei möglichen R_hat-Geraden im Profil 9 (§4.3), die du mit kurzen Formen φ(J_D) = 0 zusammen festhalten willst. Bei den übrigen Siebenerprofilen kommen die erweiterte Relation und bis zu vier Slots hinzu.

## Ziel

Ein Ziel: **Entscheide die 48 Zweige.** Zuerst die asymmetrischen Achter (vier Zweige, Masken 215, 241, 265, 286; damit fielen diese vier Masken ganz), dann die symmetrischen Achter, dann die Siebener. Ergebnis: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss. H5 und H6 sind nicht Gegenstand.

Eingänge: (IH_14), die Berichte zu 14.3, Sätze A bis H, Satz K, Satz L. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h4-achter.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
