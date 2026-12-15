Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung ⟨4,2,11⟩, 24 Restprofile

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

`erkundung/n2n/chatgpt-4211-rest.md` schließt alle 24 Restprofile bei Länge 68 aus, also R(⟨4,2,11⟩) ≥ 69. Die Werkzeuge sind die aus 4212, 4213 und 4214 (deine Gegenlesungen `opus-gegenlesung-4212.md` und `opus-gegenlesung-4213-4214.md`). Prüfe vor allem, was bei m = 11 anders ist:

1. **§2 Zustände:** Nr. 9 (6,12,16,1,3) mit l = 5ρ − 18. Dort ist γ = 1 nicht ausgeschlossen. Gehen SAT, (DM), (PW) und die Kette n = 7 wirklich ohne γ = 0 durch? Ist der Endschritt mit E₃ ∩ B und A²b = E₁ richtig?
2. **§4.1, Schlupf 1, Nr. 15 und 16:** q = ρ = 7, VZ gibt G_z ⊆ S_Z ⊗ J₀, gleiche Dimension 6, also konstant, dann Widerspruch über (SV).
3. **§4.2–4.3, Nr. 12 und 13 bei q = 6:** dim J₀ = 1, die Trägerbilanz b_* = 3, p = 2, EXT mit eindimensionalem T_z und der Schnitt mit unabhängigem w.
4. **§5.4, Nr. 4 und 11 (j = 1):** der Ebenenfall c′ = 2 mit Quotientendimension 3 bzw. 4 und (P5).
5. **§6, δ = 2:** die Bildebene mit Rangblock 5, λ = 2, C³ ⊆ im H über 15 − 9 = 6, c = 2, dim E₁ = 10, Invarianz und Blocklemma.
6. Die übrigen Profile (Schlupf 0, Nr. 1–3, 5, 10) nur auf die Zahlen prüfen.

## Form

Datei `erkundung/n2n/opus-gegenlesung-4211.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ein Gesamturteil und je Prüfpunkt die erste Lücke mit Reparatur, falls nötig. Rechnen erlaubt, ein Block von höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
