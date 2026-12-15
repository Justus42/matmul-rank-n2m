Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: ⟨4,2,12⟩, die 13 Restprofile bei Länge 74

Repo (nur lesen): github.com/Justus42/matmul-rank-n2m.

## Ziel (eines)

Schließe bei m = 12 und Länge 74 möglichst viele der 13 Restprofile aus, über jedem Körper. Fallen alle, folgt R(⟨4,2,12⟩) ≥ 75. Die Liste steht in `erkundung/n2n/begleitchat-hk-teilraum/ausgabe.txt` unter m = 12.

## Lage

- Dieselben Werkzeuge haben ⟨4,2,13⟩ und ⟨4,2,14⟩ geschlossen: `erkundung/n2n/chatgpt-4213-rest.md`, `erkundung/n2n/chatgpt-4214-rest.md` (beide nicht gegengelesen, Gegenlesung läuft). Dazu Familie und 4215 mit ihren Gegenlesungen.
- Grobe Sichtung durch den Begleitchat, ohne Beweiskraft:
  - Schlupf 0: (8,13,19,0,4) und (8,14,20,0,4) verletzen 4s ≤ m. Für (8,14,20,1,2) und (8,14,20,1,3) reicht das nicht.
  - Schlupf 1: (7,11,16,0,5) und (8,14,19,0,4), mit 4s > m. Bei (8,14,19,0,4) ist q < ρ nicht ausgeschlossen.
  - Schlupf 2: fünf Profile mit δ = 1, j ≤ 2 (Konduktorkette wie in 4213/4214) und zwei mit δ = 2, (6,14,18,2,2) und (6,14,18,2,3).
- Prüfe vor jedem Werkzeug, ob es an m = 10 oder D₀ = 0 hängt.

## Form und Abbruch

Ein Bericht als Markdown, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Eine Tabelle aller 13 Profile mit Zustand, Werkzeug und Ergebnis. Kennzeichne jede Aussage mit hergeleitet, übernommen (mit Quelle) oder offen. Höchstens zwei Ansätze je Profil. Brich ab, wenn sie ohne Ausschluss enden, und beschreibe dann die verbleibende Lage. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.
