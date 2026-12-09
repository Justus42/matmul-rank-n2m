Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Parameterkollisionen in vier Außenformen

Ergebnis als neue Datei `chatgpt-a9-tau-kollisionen.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat von `chatgpt-gegenlesung-a9-se9.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** — Deine Gegenlesung `chatgpt-gegenlesung-a9-se9.md` bestätigt den Ausschluss der K₄-Außenform von (6,3,1) und zeigt: Vier weitere Außenformen (K₂ mit Blättern 3+2, K₃ mit 2+1+0, beide K₄−e) fallen mit Varianten von R1/R2, wenn die Zielparameter τ an den tragenden Zentren verschieden sind. Deine lokalen Kollisionsschemata (Wurzelmengen {u,v},{u,w},… mit gleichen τ je Zentrum) zeigen, dass die Quotientenzeilen allein ohne diese Bedingung nicht reichen. Du hast selbst festgehalten: Die Schemata erfüllen den lokalen Wurzelvergleich, nicht notwendig die volle Rahmengeometrie. Bei K₄ folgte die Verschiedenheit aus den sechs Kanten (vier paarweise sich schneidende Zweiermengen).

## Ein Ziel

**Entscheide für die vier Formen, ob die Kollisionstypen mit den vollen Eingängen verträglich sind.** Zwei Teilfragen:

1. **Wurzelmengen.** Welche Verteilungen der skalaren Wurzelmengen an den Zweierblöcken und der τ an den Zentren lassen die vollen Eingänge zu? Zu nutzen sind mindestens: die Schnittregel an jeder Kante (Schnitt genau im E-Parameter), die Blattkanten mit ihren drei Markierungen, die Verschiedenheit der Markierungsparameter auf jeder Geraden, FE und RE1. Ergebnis je Form: τ an den Zentren erzwungen verschieden, oder eine Liste der überlebenden Kollisionstypen.
2. **Überlebende Typen.** Nur für Typen, die Teilfrage 1 übersteht: Schließen die Fernvektor-Kontraktion n_E(X)s_{L,X} + n_E(Y)s_{L,Y} = 0, die RE1-Kompensation auf K oder die E-Projektion sie aus?

K₃ mit drei Blättern (1+1+1) gehört nicht zu diesem Auftrag.

**Abbruchregel:** Ist ein Kollisionstyp mit allen genannten Eingängen verträglich, gib ihn als lokales Schema an, prüfe jeden Eingang einzeln, nenne den fehlenden Satz und höre bei dieser Form auf. Keine Rechnung, keine Profilarbeit.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-se9.md` (ganz)
- `erkundung/char2-allgemein/claude/claudecode-a9-se9-system.md` (§0 bis §2)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md` §1.3
- `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` §1 bis §3
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 bis §5

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Form, Ergebnis (τ verschieden erzwungen, Typ ausgeschlossen, Typ überlebt), tragender Eingang oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 5 Seiten.
