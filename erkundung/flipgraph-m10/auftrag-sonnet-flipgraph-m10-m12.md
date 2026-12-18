Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Sonnet, Effort medium): Flip-Graph-Suche bei ⟨3,2,10⟩ nach 49 und ⟨3,2,12⟩ nach 59

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main` beim Start. Nenne den Commit.

Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15). Rechenblöcke höchstens 30 Minuten, insgesamt höchstens acht Blöcke. Keine Subagenten, kein Fremdmodell.

## Warum

Bündel A will R(⟨3,2,10⟩) = 50 zeigen. Geprüft ist über jedem Körper nur R ≥ 49 (B-043: 165m ≤ 34R). Ein Verfahren mit 49 Termen würde das Ziel von A₁₀ widerlegen und zugleich die Steigung 49/10 = 4,9 unter 54/11 liefern. Ebenso bei m = 12: geprüft R ≥ 59, bekannt R ≤ 60. Die Suche ist eine Stichprobe, kein Beweis in die eine oder andere Richtung.

## Vorhandenes

- `erkundung/flipgraph/`: `flipgraph.c` (GF(2) und GF(3), Kompilieroption `-DP=2` bzw. `-DP=3`), `lauf.sh`, `export.py`, `auswertung.py`, `bericht.md`, `laufprotokoll.md`. Die frühere Suche lief bei m = 25 bis 30. Das Skript `startpunkte.py`, das `lauf.sh` aufruft, liegt nicht im Repo. Du schreibst die Startpunkte für m = 10 und m = 12 selbst.
- Bausteine und Prüfer: `erkundung/katalog-export/` (`baue.py`, `bausteine/`, `pruefe.py`, falls vorhanden).

## Aufgabe

1. **Startpunkte bauen** im Format, das `flipgraph.c` liest. ⟨3,2,10⟩ mit 50 Termen und ⟨3,2,12⟩ mit 60 Termen, je über GF(2) und GF(3). Nimm mindestens zwei verschiedene Zerlegungen je m und Körper, etwa Hopcroft–Kerr-Blöcke ⟨3,2,3⟩:15, ⟨3,2,4⟩:20, ⟨3,2,5⟩:25 in verschiedenen Aufteilungen (10 = 3 + 3 + 4 = 5 + 5 = …; 12 = 3 + 3 + 3 + 3 = 4 + 4 + 4 = …). Prüfe jeden Startpunkt mit einem eigenen Brent-Prüfer.
2. **Kontrollen** wie in `bericht.md`: ⟨3,2,3⟩ von 18 auf 15 in beiden Körpern; ein eingefügter überflüssiger Summand wird entfernt.
3. **Suche:** Ziel 49 bei m = 10 und 59 bei m = 12, über GF(2) und GF(3) mit vergleichbarer Rechenzeit, verschiedene Seeds und Startpunkte. Nutze die Kerne der Umgebung parallel.
4. **Bei einem Treffer:** sofort stoppen, die Zerlegung als JSON ablegen, mit einem unabhängigen Prüfer (eigener Code, nicht `flipgraph.c`) alle Brent-Gleichungen über dem jeweiligen Körper prüfen, Ergebnis in den Bericht. Versuche bei GF(3)-Treffern, ob sich die Koeffizienten nach ℤ heben lassen (nur Hinweis, kein Muss).

## Form

Ordner `erkundung/flipgraph-m10/`: Bericht `bericht.md` (erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“; Ergebnis oben als Tabelle: m, Körper, Startlänge, beste Länge, Zahl der Flips, Seeds), Startpunkte, angepasste Skripte, Protokolle (gekürzt), Treffer-JSON falls vorhanden. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil und ohne Zahlen.
