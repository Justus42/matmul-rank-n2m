Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: ⟨4,2,11⟩, die Restprofile bei Länge 68

Repo (nur lesen): github.com/Justus42/matmul-rank-n2m.

## Ziel (eines)

Schließe bei m = 11 und Länge 68 die verbleibenden Profile aus, über jedem Körper. Fallen alle, folgt R(⟨4,2,11⟩) ≥ 69.

## Lage

- Die 24 Profile nach Familie und Kernschranke auf D₀ stehen in `erkundung/n2n/begleitchat-hk-teilraum/ausgabe.txt` unter m = 11. Die acht mit Schlupf 0 fallen nach der Sichtung des Begleitchats schon durch 4s ≤ m oder 3m − l ≤ 3(ρ − δ), so wie in `chatgpt-4212-rest.md` §2 (Begleitchat, `begleitchat-hk-teilraum/rest_klein.py`, ohne Beweiskraft). Begründe das kurz und prüfe es.
- Übrig sind 16 Profile, aufgelistet in `begleitchat-hk-teilraum/ausgabe_klein.txt`:
  - Schlupf 1: sechs Profile;
  - Schlupf 2: zehn Profile, davon zwei mit δ = 2 ((5,11,15,2,2) und (5,11,15,2,3)) und eines mit j = 1.
- Werkzeuge: `chatgpt-4212-rest.md` (alle 13 Profile bei m = 12, auch δ = 2 und Schlupf 1 mit q < ρ), `chatgpt-4213-rest.md` und `chatgpt-4214-rest.md` (gegengelesen durch Opus, `opus-gegenlesung-4213-4214.md`), Familie und 4215 mit Gegenlesungen. Prüfe vor jedem Werkzeug, ob es an m = 10 oder D₀ = 0 hängt. Bei m = 11 ist D₀ ≤ 2 nach (QS), und D₀ = 2 verlangt s ≥ 7.

## Form und Abbruch

Ein Bericht als Markdown, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Eine Tabelle aller Profile mit Zustand, Werkzeug und Ergebnis. Kennzeichne jede Aussage mit hergeleitet, übernommen (mit Quelle) oder offen. Höchstens zwei Ansätze je Profil. Brich ab, wenn sie ohne Ausschluss enden, und beschreibe dann die verbleibende Lage. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.
