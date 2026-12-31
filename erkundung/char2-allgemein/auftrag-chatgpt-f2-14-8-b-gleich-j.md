Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): die Fälle b = j(U) der 14.8-Kette ins Register deiner Reparatur holen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

- Deine Reparatur `erkundung/char2-allgemein/chatgpt-f2-14-8-luecke.md` (LÜ) ist von Opus gegengelesen (`opus-gegenlesung-14-8-luecke.md`): kein Punkt trägt nicht; 14.8 ist relativ zu den Eingängen lückenlos ausgeschlossen.
- Offen bleiben ungelesene Eingänge, vor allem **DV §§6.1, 6.2, 7.1–7.3** ((2,2,4), h = 7, b = j(U) = 2) und, nur als Gang gelesen, **DVR §§5.2–7** ((2,2,3), h = 7, r_Y = 1, b = 1). Siehe `erkundung/weg-siebzig.md` §3, Rang 6 („Naht B23“).
- Opus vermutet (Teil 2, Punkt 2): DVRs Fall (4) ist strukturell dein Modus 41 mit u = 3, DV §7 (b = 2) wäre ein Modus „42“ mit W_G = P_G k₁ + Q_G k₂ und u = 4. Fallen beide in `fullgen`/`full`/`key`, sind DV §§6.1–7.3 und DVR §§5.2–7 nicht mehr nötig, und h = 7 hinge an einem einzigen Programmtyp.

## Ziel

Ein Ziel: **Rechne die Fälle b = j(U) (u = 3, b = 1 und u = 4, b = 2) mit deinem LÜ-Register nach**, sodass DV §§6.1–7.3 und DVR §§5.2–7 als Eingänge entfallen. Weitere Fälle gehören nicht dazu.

Findest du ein Gegenmodell, prüfe es getrennt an den übrigen 14.8-Voraussetzungen und melde es. Das ist ein gleichwertiges Ergebnis.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Bericht `chatgpt-f2-14-8-b-gleich-j.md` als Datei, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, danach eine Tafel (Satz, Voraussetzungen, Geltungsbereich, Belegart und offene Teile). Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet. „geprüft“ nicht für eigene Rechnungen.
- Wenn es Rechnungen gibt, ein ZIP mit POSIX-`run.sh` (Rückgabecode 0, auch mit PYTHONSAFEPATH, zwei Kerne, höchstens 30 Minuten, gemessene Laufzeit im Bericht), Referenzen als `.txt` und mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung. Keine Kopie von `CLAUDE.md` oder fremden Berichten.
