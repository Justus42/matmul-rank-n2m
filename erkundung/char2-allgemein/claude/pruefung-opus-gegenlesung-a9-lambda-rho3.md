Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `opus-gegenlesung-a9-lambda-rho3.md` (Pull Request 810)

Gegenlesung von `chatgpt-a9-lambda-rho3.md` durch Opus 5.5 in Claude Code zum Auftrag `auftrag-opus-gegenlesung-a9-lambda-rho3.md`. SHA-256 beginnt mit `d9669f113d427bff`. Gelesen: Übersicht und Zusammenfassung im Chat. Die beiden Skripte aus dem Anhang (`lr_check.py`, `lr_ctrl.py`) hat der Chat neu ausgeführt; die Rohausgabe stimmt zeilengleich.

## Ergebnis

**übernommen (Quelle)** —
1. **Alle sechs Kontrollpunkte tragen,** im übernommenen Rahmen (SC/FE, FL, EI, DQ, FP); diese Eingänge nicht erneut geprüft. Nicht nachgeprüft: FE-Eingang „[a_L] kein Y-Punkt“ (DQ §5.1), auf dem FL ruht.
2. **Ergänzt:** zwei Begründungen zu LR3/§2.1; zu LR6 der Satz W₁⊗W₁ ∩ W₂⊗W₂ = (W₁∩W₂)⊗(W₁∩W₂). LR7 ist für den Quartikschritt nötig; bei sechs Punkten auf H bricht er.
3. **LR10:** ausgeschlossen genau (9,1,0), (8,1,1), (8,2,0); bei ρ = 3 bleiben 24 Tripel mit r ≤ 7, t ≥ 1, e ≤ 2, bei t = 1 nur (7,1,2). Der Ausschluss benutzt ρ nicht.
4. **Rechenblock:** LR6, LR7 und die Quartikaussage aus LR9 an Zufallsbeispielen über GF(4) und GF(8) ohne Abweichung, auch mit Q_L im Unendlichen oder als Blockpunkt; zwei Gegenproben schlagen erwartungsgemäß fehl.

## Einordnung

**hergeleitet (Prosa)** —
- Der Λ-Satz bei ρ = 3 ist damit von einem zweiten Modell einer anderen Familie gegengelesen. Bei A₉ stehen jetzt für alle ρ: r ≤ 7 und unabhängige Λ-Paare (für ρ ≤ 2 über FP9, für ρ = 3 über LR10).
- Offen bleibt die Kompensation bei r ≤ 7 und ρ = 3; kleinster Fall mit t = 1 ist (7,1,2).
- Vor einem Lean- oder Protokolltext gehört der FE-Eingang aus DQ §5.1 in die Wegdatei der Eingangskette.

**offen** — Kompensation bei r ≤ 7, ρ = 3; FE-Eingang.
