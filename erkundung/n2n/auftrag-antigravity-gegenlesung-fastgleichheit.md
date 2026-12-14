Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: Gegenlesung des Fast-Gleichheitsfalls und der Büschelschranke

Modell: Gemini 4 Neon, Reasoning-Stufe hoch.

Repo (nur lesen): github.com/Justus42/matmul-rank-n2m, Lesestand c7b415b3b269912d850a78155d1576f09b93c52c. Lies nur:

- `erkundung/n2n/chatgpt-n4-fastgleichheit.md`, §§2 bis 7
- `erkundung/n2n/begleitchat-lesenotiz-n4-fastgleichheit.md`, Abschnitt „Neu: Büschelschranke für δ“

**Ziel (nur eins):** Tragen der Ausschluss von dim D = m − 6 für m ≥ 8 und die Büschelschranke δ ≤ 2?

**Prüfe genau diese drei Punkte:**

1. §§2 bis 4 der ChatGPT-Datei: (G6), 2q ≤ 3t + 1 und die Fallreduktion auf (ρ, δ) = (3, 2), (4, 1), (5, 1), (6, 0).
2. §§5 bis 7: die vier Ausschlüsse, besonders der Basiswechsel in §6.2 (bleiben δ, D, M, U_*, h und (MP) erhalten?).
3. Die Büschelschranke der Lesenotiz: q ≤ 2ρ − δ aus Z_i = 0 und C_iB_i = 0, und daraus mit (1) und (S) δ ≤ 2.

**Abbruchregel:** Findest du bei Punkt 1 eine Lücke, beschreibe sie und mach mit Punkt 3 weiter. Keine eigenen neuen Beweise, keine anderen Profile.

**Form:** Markdown-Datei `erkundung/n2n/antigravity-gegenlesung-fastgleichheit.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Je Punkt ein Urteil „trägt“, „trägt mit Reparatur“ (Reparatur ausschreiben) oder „Lücke“ (Stelle nennen). Absätze markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“. Formeln als Text. Lege die Datei auf einem eigenen Branch ab und öffne einen Pull Request an `main`.
