Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Sonnet, Effort medium): Flip-Graph-Suche über GF(2) bei ⟨3,2,13⟩, ⟨3,2,14⟩, ⟨3,2,15⟩

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main` beim Start. Nenne den Commit.

Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15). Rechenblöcke höchstens 30 Minuten, insgesamt höchstens acht Blöcke. Keine Subagenten, kein Fremdmodell.

## Warum

Über jedem Körper mit mindestens drei Elementen gilt R(⟨3,2,13⟩) = 64, R(⟨3,2,14⟩) = 69, R(⟨3,2,15⟩) = 74 (B-043). Über GF(2) ist nur 64 ≤ R ≤ 65, 69 ≤ R ≤ 70, 74 ≤ R ≤ 75 bekannt. Ein Verfahren über GF(2) mit 64 (bzw. 69, 74) Termen gälte in jedem Körper der Charakteristik 2; zusammen mit B-043 wäre der Rang dann über jedem Körper exakt. Unsere Werkzeuge nach unten können diese Lücke nicht schließen (`erkundung/story/opus-katalog-32m.md`, Art C). Das Ziel liegt auf der Untergrenze; die Suche ist eine Stichprobe.

## Vorhandenes

`erkundung/flipgraph/` (Programm, Skripte, früherer Bericht) und `erkundung/flipgraph-m10/` (Startpunkt-Bau und Bericht der Suche bei m = 10 und 12, falls schon gemergt; sonst baust du die Startpunkte selbst). GF(2)-Startverfahren mit 5m − ⌊m/16⌋ = 65, 70, 75 Termen, etwa aus Hopcroft–Kerr-Blöcken oder aus `erkundung/katalog-export/bausteine/` (`3x2x13-r64-f2t-…` ist kein GF(2)-Verfahren; prüfe die Körperangaben).

## Aufgabe

1. Startpunkte über GF(2) für m = 13, 14, 15 mit 65, 70, 75 Termen, je mindestens zwei verschiedene, jeder mit eigenem Brent-Prüfer kontrolliert.
2. Kontrollen wie im früheren Bericht.
3. Suche über GF(2), Ziel 64, 69, 74, verschiedene Seeds und Startpunkte, Kerne parallel nutzen.
4. Treffer: sofort stoppen, als JSON ablegen, mit unabhängigem Prüfer über GF(2) alle Brent-Gleichungen kontrollieren.

## Form

Im Ordner `erkundung/flipgraph-m10/`: Bericht `bericht-f2-m13-15.md` (erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“; Tabelle: m, Startlänge, beste Länge, Flips, Seeds), Startpunkte, gekürzte Protokolle, Treffer-JSON falls vorhanden. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil und ohne Zahlen.
