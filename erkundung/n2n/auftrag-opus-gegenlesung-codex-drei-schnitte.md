Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung „Drei Schnitte im Minorenraum“ (⟨4,2,m⟩, bedingte Bewegungsschranke)

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

`erkundung/codex-drei-schnitte-minoren.md` (Codex, Astra) schlägt für echte Zerlegungen von ⟨4,2,m⟩ ohne Nullsummanden mit r = 6m + e zwei Schranken vor:

- b₂ ≤ 4λ + 147e
- 2m ≤ 48λ + 1795e

Dabei ist λ = dim ker W − rk Φ_z für den generischen Schnitt. Eine lineare Lücke folgt daraus nur, wenn λ ≤ αm mit α < 1/24 ist. Der Bericht bittet besonders um eine Prüfung der §§2–3.

Prüfe:

1. §1: die Wahl der drei Paare (0, ∞, +) und die Begründung der Generizität. Prüfe den Übergang zur rein transzendenten Erweiterung: Die Länge bleibt erhalten, der Rang über F kann sinken.
2. §§2–3: die Kontrolle des Schnitts zwischen dem Minorenannihilator und dem Ausgabezeilenraum durch den dritten Schnitt. Prüfe jede Dimensionsabschätzung.
3. Die Konstanten 4, 147, 48 und 1795: Rechne sie nach.
4. Die Einordnung: Was bedeutet die Schranke für die Frage, ob die Steigung bei ⟨4,2,m⟩ über 6 liegt? Ist die Bedingung λ ≤ αm in bekannten Lagen erfüllt, etwa in den Profilen der Familie?

Eingang ist `erkundung/codex-astra-bruecke.md` (#1274) §1 mit seiner Gegenlesung, falls vorhanden; nenne sie.

## Form

Datei `erkundung/opus-gegenlesung-codex-drei-schnitte.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Gesamturteil; je Prüfpunkt Urteil und erste Lücke, mit Reparatur falls nötig. Rechnen ist erlaubt, je Block höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
