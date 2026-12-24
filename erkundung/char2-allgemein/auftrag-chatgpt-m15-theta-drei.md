Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): ⟨3,2,15⟩ über F₂, Klasse {15.9, 15.10}, die R3h-Zeilen mit deinem Quadratkanal-Kern

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

- `erkundung/char2-allgemein/chatgpt-m15-theta-zwei.md`: Die sechs R3l-Zeilen fallen. Dein Prüfer lief beim Begleitchat gleich. Nicht gegengelesen.
- §5 nennt einen **wiederverwendbaren Kern**. Er braucht eine einzige H-Linearrelation vom Rang drei, ein eindimensionales Komplement mit Relation (1), die formale Präsentation und direkte Quadratkanäle.
- Die zwölf R3h-Zeilen (15.10, k_H = 14, d = 2, D ≥ 3) haben nach `chatgpt-m15-theta.md` §6 genau diese H-Lage: Rang drei, torsionsfreie Präsentation. Es fehlt die gleichzeitige Bestimmung der ℒ-Bilder im Komplement.

## Ziel

Ein Ziel: **die R3h-Zeilen ausschließen.** Prüfe, ob der Quadratkanal-Kern aus §2 auch bei D ≥ 3 eine verbotene Syzygie liefert. Ein Ansatz: Zeige, dass ℒ eine zweielementige Teilfamilie {Q_R, f} mit einer Syzygie enthält. Für jede Zeile ein Ergebnis: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Hängestelle. Bleibt Zeit, dann die beiden R3e-Zeilen von 15.9 (§4 dort). Eingänge: (IH_15) und die in deinen Berichten genannten. R₂(15) ist kein Eingang.

**Abbruchregel:** Gibt es bei einer Zeile nach drei Ansätzen keinen Fortschritt, geh zur nächsten.

## Lieferung

- Einen Bericht `chatgpt-m15-theta-drei.md` als Datei, mit Tafel am Anfang.
- Ein ZIP mit POSIX-`run.sh` (Rückgabecode 0, auch mit PYTHONSAFEPATH), Referenzen und mindestens zwei Gegenproben.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
