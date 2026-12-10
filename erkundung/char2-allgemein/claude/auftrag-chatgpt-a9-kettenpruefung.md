Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Kettenprüfung nach den Fable-Gegenlesungen

Ergebnis als neue Datei `chatgpt-a9-kettenpruefung.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat der Wegdatei (`chatgpt-a9-wegdatei-rho3.md`). Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** — Fable hat DQ und SE gegengelesen (`fable-gegenlesung-a9-dq.md`, `fable-gegenlesung-a9-se.md`). Ergebnis: kein Schlussfehler, aber drei Punkte, die die Folgetexte betreffen können.
1. **FE** ist eine Zusatzannahme. In DQ §5.1 genügt die schwächere Aussage „[a_ω] ist keine Markierung von L_ω“, und die folgt aus der T-Invarianz der Blöcke.
2. **SE5/SE6:** Der gemeinsame Wert β ist nur hergeleitet, wenn alle g_H ≠ 0 sind (Nichteinheitszweig).
3. **„H unmarkiert“** in SE §0 widerspricht den Markierungen auf H in SE §1.5.

## Ein Ziel

**Prüfe die Ausschlusskette von (6,3,1) und der Gruppe e = 2 (laut Wegdatei §1.2–§1.3) darauf, ob sie einen der drei Punkte in unzulässiger Form benutzt.**

1. **Fundstellen.** Liste je Folgetext (KK, ES, DB, BM, BC, TC, TK, KR, SE9, DA) die Stellen, an denen FE in voller Form, SE5/SE6 oder „H unmarkiert“ benutzt wird. Reicht dort jeweils die schwächere Aussage bzw. eine eigene Herleitung des gemeinsamen Werts (etwa KK2/KK3, ES1, DB5 über k_X ≠ 0)?
2. **Reparatur.** Nur für Stellen, an denen es nicht reicht: Gib den Ersatzschritt an oder benenne die Lücke genau.

**Abbruchregel:** Eine Zeile je Fundstelle; Herleitungen nur für echte Lücken, je höchstens eine halbe Seite. Keine neue Mathematik außerhalb der Fundstellen, keine Rechnung.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/fable-gegenlesung-a9-dq.md` und `fable-gegenlesung-a9-se.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-wegdatei-rho3.md` (§1.2, §1.3)
- die dort genannten Folgetexte, gezielt nach den drei Punkten durchsucht

Nicht öffnen: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken **übernommen (Quelle)**, **hergeleitet (Prosa)**, **offen**. Nicht „bewiesen“, „gelöst“. Tabelle am Anfang: Datei und Schritt, benutzter Punkt, reicht die schwächere Fassung ja/nein, Ersatz. Höchstens etwa 4 Seiten.
