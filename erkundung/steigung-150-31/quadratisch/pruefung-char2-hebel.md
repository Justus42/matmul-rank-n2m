Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zur Erkundung eines Hebels in Charakteristik 2 (PR 480)

Gegenstand: `erkundung/steigung-150-31/quadratisch/claudecode-char2-r0-sieben-hebel.md` und `.py` (Claude Code, Opus 5.5, Prompt vom Chat). Gelesen am 05.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5. Die Datei ist eine Erkundung und behauptet keinen Ausschluss.

**Ergebnis:** Der Hebel H2 trägt in der Zahlenrechnung bei d = 0. Neu ist das Büschelelement Ψ₊ aus den beiden Ω-Kurven Ψ_{Ω,1} und Ψ_{Ω,2} (Satz 11), mit einer zusätzlichen Ordnung in q. Damit gilt bei d = 0:
- N₂ = 2: Rand mindestens +1 in jeder Lage. In den kollinearen Lagen gilt das nur im Zweig „L teilt das Büschel nicht“.
- N₂ = 1: Rand +1 mit der Tangentenregel H4, −1 ohne.

Offen sind die Zweige Ψ₊ ≡ 0 bzw. Ψ_{Ω,1} ∥ Ψ_{Ω,2} und „L teilt das Büschel“, ebenso H4 in einem gewichteten Eigenpunkt, die Teilerfremdheit, die Teilerliste und alle d > 0. Satz 11 hat Claude Code nachgerechnet und als tragfähig befunden.

## Nachgerechnet

- **Alternierende Form (§1.4).** Es gilt B(x, x) = ι(T′x)ι(x) + ι(x)ι(T′x) = 0 in Charakteristik 2. Auf einem zweidimensionalen Raum folgt daraus B(x, y) = det(x, y)·B₀.
- **Leitteile in q (§1.4).** Der Leitteil von Ψ_{Ω,1} ist ι(Σ s_k c_{U_k})ι(b) + ι(Σ s_k c_{R_k})ι(a) = ι(T′a)ι(b) + ι(T′b)ι(a) = B(a, b), mit (Q1) und (Q2). Der Leitteil von Ψ_{Ω,2} ist (Σ s_k ι(c_{R_k}))² + ι(T′²b)ι(b) = B(T′b, b), mit (Q2) und (Q3). Damit hat Ψ₊ in q die Ordnung ≥ 2b(q) + 1. Dass (Q1) bis (Q4) aus den Fasergleichungen folgen, habe ich nur gelesen.
- **Kernzahlen:**
  - diag, allgemeine Lage: 30 − (12 + 4 + 4 + 1) = 9. Zulässig sind 12, Rand +3.
  - jordan₂₊₁ mit q = J: 30 − (⌈30/2⌉ + 4 + 1) = 10.
  - N₂ = 1, diag: 25 − (3·4 + 1) = 12, zulässig 14.
  - N₂ = 1, jordan₃: 25 − (⌈36/3⌉ + 1) = 12.
- **Tangentenregel H4 (§1.7).** Zwei Kurven der Ordnung 2 mit gemeinsamer Tangente haben dort mindestens die Schnittzahl 5. Das ist die Begründung für den Gewinn von 1 je gewöhnlichem Eigenpunkt in P₁. Die Rechnung für M_x und Φ habe ich nachvollzogen.
- **Skript.** Im Chat mit `python3 -I -B` gelaufen, zusammen mit dem Skript des Bauplans im selben Verzeichnis. Exitcode 0. SHA-256 `5e219143…`, sie stimmt mit dem Bericht überein. Die Teile A, A2 und B laufen ohne Verletzung. Die Ausgabe nennt als kleinsten Rand für N₂ = 2 den Wert −3. Gemeint sind die kollinearen Lagen mit gezähltem b_L, so steht es auch im Text (§1.6: −1 bis −3). Mit b_L = 0 ist der Rand +1.

## Nur gelesen

- §1.1, die Nachrechnung von Satz 11. Die Eingänge aus A1 und A2 hat Claude Code übernommen.
- §1.2, die Abbildungen ι_e und T′.
- §1.5, die Teilbarkeit in kollinearen Lagen.
- §2, H1: Die Plücker-Verknüpfung bringt keinen Gewinn. Die Ableitung in p* bringt +1.
- Die übrigen Zeilen der Tabellen.

## Einordnung

- Der Hebel ist echt und einfach: eine alternierende Form auf einem zweidimensionalen Faserquotienten. Der Rand bei d = 0 liegt damit in der Größenordnung von N₂ = 3 (A8: 1 bis 2). Bei N₂ = 3 hat ein Rand von 1 bis 2 nur mit drei Zusatzregeln für d = 4 gereicht. Ob es hier reicht, ist offen.
- Satz 11 und das Argument mit Ψ₊ werden tragend. Beide sollte ein anderes Modell als der Autor lesen, bevor die Ausarbeitung beginnt.

## Formales

Beide Dateien beginnen mit der Statuszeile. Jeder Abschnitt trägt eine Marke. Die Wörter „bewiesen“ und „gelöst“ kommen nicht vor. PR-Titel und Commit-Betreff sind identisch und regelkonform.
