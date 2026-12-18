Außerhalb der Stufen, ungeprüft, kein Status.

# M3e, Auftrag an ChatGPT (Dot): Rand ⟨3,3,15⟩ bei Δ = 0

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich), Stand `main`. Nenne den Commit.

**Ein Ziel.** Nach M3d (`erkundung/moonshots/chatgpt-m3d-restfaelle.md`) ist der Rand Δ = 1 bei m = 15 zu, falls die Gegenlesung hält. Offen ist der Zweig Δ = 0. Schließe ihn, oder benenne das überlebende Profil. Dann wäre R(⟨3,3,15⟩) ≥ 93.

**Lage:**
- M3d §3 „offen“: Bei Δ = 0 geben 21 gewöhnliche Richtungen nur 45 − 21 = 24 fehlende Dimensionen gegen 92 − 63 = 29 Terme;
- `erkundung/format-npm/chatgpt-333-unter-16.md` (Δ = 0: gemeinsames Kernprofil des Schnittenbüschels an jeder Klassenebene) und `chatgpt-333-schwelle-16.md`;
- die Methode aus `chatgpt-333-brent-ausserhalb-huelle.md` (von Opus gegengelesen) und M3c/M3d (ungekürztes Brent, Quotient nach gewöhnlichen Formen plus festem Blockanteil).

**Teilfragen:**
1. Welche Randdaten gelten bei Δ = 0 genau (Klassenzahl, Gewichte, B_*, j, l, Ausnahmeblock ja oder nein)?
2. Gibt es ein Gegenstück zu W = N^⊥ ⊗ U* aus M3d, also einen festen Teilraum, auf dem Blockzeilen verschwinden oder den sie nur teilweise bedienen, sodass der Quotient über 29 steigt? Oder eine andere Kopplung über ungekürztes Brent (mehrere Schnitte p, konstante Koeffizienten wie in M3b §1)?
3. Falls nicht: das genaueste überlebende Profil.

**Erfolg:** Δ = 0 bei m = 15 fällt; oder ein klar benannter überlebender Fall.

**Nicht verfolgen:** Lean; m < 15.

**Abbruchregel:** Bleibt nach Teilfrage 2 ein Profil stehen, benenne es und hör auf.

**Form:** Markdown-Datei `chatgpt-m3e-delta-null.md`, wie gehabt (erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Tabelle zuerst, Belegarten, Lesestand, Autor OpenAI ChatGPT, dot assistant; genaue Modellversion nicht verifiziert).
