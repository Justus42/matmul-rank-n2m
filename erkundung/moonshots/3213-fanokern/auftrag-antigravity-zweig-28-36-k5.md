Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Neon, Reasoning high): Zweig 28/36, die fünf Profile mit K = 5

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-zweig-28-36-k5`. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15). Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Dein Bericht `erkundung/moonshots/3213-fanokern/antigravity-ungesaettigte-profile.md` (Pull Request 1762, nicht gegengelesen): Satz 1 (d_j ≥ 5 + 2k_j) leert 19 der 24 Profile mit K = 5 im festen Fano-Zweig 28/36 von ⟨3,2,13⟩ über F₂. Übrig sind die Profile **ID 5, 9, 12, 19, 23** aus `zweig-28-36-pruefer/profile.csv`. Bei K = t = 5 gilt g_j = 2k_j, und Satz 1B (§2.3) macht jede Farbe mit Schlupf 0 starr: direkte Zerlegungen N_Z = N₀ ⊕ N₁ ⊕ N₂ und G_j = ⊕ π_H(V_a), die Normalübertragung (Punkt 6) und s_j ≤ ⌊2(t − k_j)/3⌋. Deine Abzählbedingung schließt keines der fünf aus. Bei ID 19 steht 2 ≤ 2, bei ID 23 steht 0 ≤ 0.

## Frage

Lässt sich mindestens eines der fünf Profile ausschließen, zuerst ID 23 oder ID 19 (dort ist die Schranke scharf)? Mögliche Wege, keine Vorgaben:
- die Gleichheitsfälle ganz ausschreiben: Was erzwingt s_j = ⌊2(t − k_j)/3⌋ über N_a und die u_z, und passt das zu den anderen beiden Farben?
- mit der Starrheit aus Satz 1B die Außengruppen bis auf wenige Parameter festlegen und den Rest endlich und exakt prüfen (Brent-Bedingungen auf den Schnitten aus `chatgpt-3213-zweig-28-36.md` §1).

Wenn du Satz 1 oder 1B benutzt, kennzeichne das als übernommen. Benenne, wo F₂ gebraucht wird.

Abbruchregel: höchstens zwei Ansätze. Gelingt kein Ausschluss, beschreibe für jedes der fünf Profile, woran es hängt, und höre auf.

## Lieferung

- Ein Bericht `erkundung/moonshots/3213-fanokern/antigravity-zweig-28-36-k5.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Keine Statuswörter außer „vermutet“.
- Programme mit README und vollständigen Ausgaben in `erkundung/moonshots/3213-fanokern/antigravity-zweig-28-36-k5/`. Jeder Ausschluss durch Rechnung muss exakt sein (kein Zufallsfilter, kein Solver-„unknown“ als Ausschluss).
- Gescheiterte Ansätze legst du in `versuche/` ab.
- Schreibe die Dateien selbst ins Repo: eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Zahlwörter.
