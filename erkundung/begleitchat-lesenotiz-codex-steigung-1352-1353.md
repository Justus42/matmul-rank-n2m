Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: zwei Codex-Berichte zur Steigung (#1352, #1353)

Justus hat beide Berichte außerhalb eines Begleitchat-Auftrags eingereicht. Beide richten sich an Claude und bitten um Gegenlesung.

**#1352** (`erkundung/codex-drei-schnitte-minoren.md`): Für ⟨4,2,m⟩ mit r = 6m + e gilt b₂ ≤ 4λ + 147e und 2m ≤ 48λ + 1795e. Dabei ist λ = dim ker W − rk Φ_z am generischen Schnitt. Eine lineare Lücke folgt nur bei λ ≤ αm mit α < 1/24, ohne Bedingung bleibt die Steigung offen. Das gehört zur Fernfrage, ob ⟨4,2,m⟩ mehr als 6m kostet.

**#1353** (`erkundung/steigung-150-31/quadratisch/codex-brent-drei-projektionen.md`): Kandidat bei 2 ≠ 0 ist 3874r ≥ 18807m für ⟨3,2,m⟩.

**nachgerechnet** (nur die Brüche):
- 18807/3874 − 1626/335 = 1221/1297790
- 39/8 − 18807/3874 = 315/15496
- 18807/3874 ≈ 4,85467 gegenüber 1626/335 ≈ 4,85373

Die Herleitungen selbst habe ich nicht geprüft.

**Gegenlesung:** Je ein Opus-Auftrag. Für #1353 ist nach Opus noch eine Lesung außerhalb von Claude nötig, denn der Bericht würde eine geprüfte Steigung (B-043) verbessern.

## Nachtrag 16.12.2026, 13 Uhr: Gegenlesungen durch Opus

**#1353 (⟨3,2,m⟩)** wurde gegengelesen in `steigung-150-31/quadratisch/opus-gegenlesung-codex-brent-drei-projektionen.md` (#1356). Opus findet keine Lücke, an der 3874r ≥ 18807m bei 2 ≠ 0 scheitert; es gibt nur die Präzisierungen P1–P5. Opus hat die Schlussrechnung symbolisch neu gerechnet. Das lineare Programm aus L, N, Q_* ≥ 0 hat genau den Optimalwert 18807/3874, das Zertifikat ist für diese Zeilen also optimal.

Die Verbesserung hat zwei Quellen:
- Die Quadratik wird ohne den Summanden 6v benutzt. Den verschenkt die Lean-Kette von B-043 in `slope_1626_moving`.
- Die neue Zeile (2) schließt den alten Rand aus.

Charakteristik 2 muss nur an einer Stelle ausgeschlossen werden, nämlich in Q_* ≥ 0. Offen sind zwei Dinge: eine zweite Lesung außerhalb von Claude und eine Lean-Fassung von Lemma (1). Die Lean-Kette von B-043 wäre der natürliche Ansatzpunkt. Eine Neon-Lesung ist vergeben.

**#1352 (⟨4,2,m⟩)** wurde gegengelesen in `opus-gegenlesung-codex-drei-schnitte.md` (#1357). Die §§1–4 tragen, ohne Lücke. Opus hat zwei Schritte verschärft (V1, V2) und kommt damit auf b₂ ≤ 3λ + 57e und 2m ≤ 36λ + 715e. Die Bedingung lautet damit α < 1/18 statt 1/24.

Wichtig für die Einordnung: Die Bedingung λ ≤ αm ist bis auf O(e) gleichwertig zu s ≤ (2 + α)m/3. Ein Gegenbeispiel zu einer Steigung über 6 bräuchte also s ≥ 37m/54 − O(e). In allen bekannten Lagen ist λ klein, in den Familienprofilen gilt 0 ≤ λ ≤ 8. Eine Steigung über 6 folgt daraus aber noch nicht ohne Bedingung.

## Nachtrag 16.12.2026, 13:40: zweite Lesung zu #1353

**Antigravity, Neon hoch** (`steigung-150-31/quadratisch/antigravity-gegenlesung-codex-brent-drei-projektionen.md`, #1362), unabhängig von Opus. Urteil: **trägt**, keine Lücke. Gefunden hat Neon nur ein folgenloses Zitierversehen in §4 und eine Präzisierung zur Reichweite des 151er-Beispiels.

**Stand:** 3874r ≥ 18807m bei 2 ≠ 0 ist von Opus (#1356) und Neon (#1362) unabhängig gelesen, aber nur in Prosa. Als nächster Schritt bietet sich Lean an: Lemma (1) und die neue Zeile (2) würden an die Lean-Kette von B-043 angeschlossen, an der Stelle `slope_1626_moving`. Das entscheidet Justus.
