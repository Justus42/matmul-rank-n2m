Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, H4 außen, die vier asymmetrischen Masken

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-14-3-h4-achter.md` (nicht gegengelesen) hat die gemeinsamen Register stark verkleinert. Es fallen aber noch keine Zweige: Weiterhin bleiben 48, verteilt auf acht Masken.

Die vier asymmetrischen Masken 215, 241, 265 und 286 hängen je an einem einzigen Achterzweig. Register: `chatgpt-14-3-h4-achter/ref/asym-rest-new.txt` mit 4 034 Code-γ-Graph-Slot-Wahlen, davon 2 433 CAP und 1 601 mit einer ersten Richtungsbelegung.

Bei allen 1 601 ersten Richtungsbelegungen scheitert die rohe Hebung am Brent-Oberraum: 55 184 lokale Rohmodelle, 1 448 affine Labelsysteme, 0 mit allen Zielen. Andere Orientierungen derselben Wahlen sind aber noch nicht geprüft (§3.3). Deine Hängestelle: Für die 2 433 CAP fehlt die vollständige Orientierungsklebung, für die 1 601 die Prüfung aller weiteren Orientierungen.

Bei N₂ im Siebenerprofil 9 hat genau das getragen: alle Treffer statt des ersten, Bahnen unter den Koeffizientenautomorphismen und dann der rohe Labelwiderspruch.

## Ziel

Ein Ziel: **Entscheide die vier asymmetrischen Masken (215, 241, 265, 286).** Prüfe alle Orientierungen statt nur der ersten, nutze dabei Symmetrien wie bei N₂ und hebe roh. Fallen alle 4 034 Wahlen, sind die vier Masken ausgeschlossen. Sonst liefere ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss. Die symmetrischen Achter, die Siebener, H5 und H6 sind nicht Gegenstand.

Eingänge: (IH_14), die Berichte zu 14.3, Sätze A bis H, Satz K, Satz L. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h4-asym.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
