Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, H4 außen, die acht Masken über die Gruppencodes

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-14-3-h4-transporter.md` (nicht gegengelesen) legt für alle 39 Vertreter der acht H4-Masken dieselbe Bildlage U fest. Dazu gehören ein gemeinsamer Vierer-Koeffizientenraum M und, bei κ₀ = 8 und 9, derselbe Inaktivrechtsspann X₀ mit genau einer rechten Quotientendimension. Die Masken fallen damit aber noch nicht. Der Transporter-Lauf endet an 69 LIMIT. Register: `chatgpt-14-3-h4-transporter/ref/qregister.jsonl`, `plane-rest.jsonl`, `keptgraphs.jsonl`.

Dein Vorschlag (§5): die Inaktivwahl bei X_in = X₀ direkt über die Gruppencodes L_c und den fünfdimensionalen Kern von α führen, mit Gruppenträgern, K4 und T zugleich. Für κ₀ = 9 hast du die Bedingung schon hergeleitet: Auf dem Bild des sechsdimensionalen Kerns unter (α, α) hat T Rang höchstens eins. Bei Fehlerraum F der Dimension eins die feste Quotientensignatur nutzen.

Neu als Werkzeug, gegengelesen in `erkundung/moonshots/opus-gegenlesung-starre-astra.md`: Antigravitys Lemmata zu Zweifarbenrelationen in `antigravity-saettigungsstarre.md`, also Lemma 1 bis 4 und |U| ≥ 6 bzw. ≥ 8. Teil 2, Punkt 3 dort enthält außerdem eine Koeffizientenform von Lemma S. Sie besagt: Zwei Inaktive mit gleichem ν teilen eine Gruppe.

## Ziel

Ein Ziel: **Entscheide die acht Masken.** Zuerst κ₀ = 9 (208 Zweige), dann κ₀ = 8, dann κ₀ = 7. Ergebnis: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss. H5 und H6 sind nicht Gegenstand.

Eingänge: (IH_14), die Berichte zu 14.3, Sätze A bis H, Satz K, Satz L. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h4-gruppencode.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
