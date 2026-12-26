Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, H4 außen, die verbliebenen Zweige

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-14-3-h4-gruppencode.md` (nicht gegengelesen) schließt den asymmetrischen Neunerrand aus. Grundlage ist der Kern K₃,₂ der Zweifarbenrelation, ein Quotient eines Fünferraums und der Brent-Oberraum einer gemeinsamen affinen Lösungsmenge.

Es bleiben 8 Masken mit 220 Zweigen: 172 Neuner (β = w = (7,7,9)), 44 Achter, 4 Siebener. Register: `chatgpt-14-3-h4-gruppencode/delivery/ref/rest-branches.jsonl`, `rest-keptgraphs.jsonl`, `rest-qregister.jsonl`.

Deine Hängestellen (§6):
- **Neuner:** die endlich benannten Codekerne und die kleinen sichtbaren Orientierungsmengen über alle Koeffizientenformen auf dieselben neun gelabelten Orientierungen kleben. Erst dann liegt ein vollständiges Gruppenmodell für den Brent-Lift aus §3 vor.
- **Achter und Siebener:** zusätzliche Slots und globale Fehlerwerte gemeinsam heben. Bei t > g kommt der Paarrelationenraum R_hat/L hinzu.

## Ziel

Ein Ziel: **Entscheide die 220 Zweige.** Zuerst die 172 Neuner, dann die Achter und Siebener. Ergebnis: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss. H5 und H6 sind nicht Gegenstand.

Eingänge: (IH_14), die Berichte zu 14.3, Sätze A bis H, Satz K, Satz L. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h4-klebung.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
