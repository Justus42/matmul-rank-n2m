Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPT zur Rangschranke über mehrere Blöcke

Gegenstand: `chatgpt-rangschranke-bloecke.md` (ChatGPT, Auftrag `../auftrag-chatgpt-rangschranke-bloecke.md`, Lesestand `main` bei `e6c5340`, SHA-256 der Datei beginnt mit `538143257ac6f922`). Von Justus übergeben, unverändert abgelegt.

**übernommen (Quelle)** — Urteil von ChatGPT: **offen.** (9) und (9′) sind im reinen d-Stratum nicht allgemein hergeleitet, auch t_λ ≤ 1 bei d_Ω = 2 nicht. Neu sind:
- **BL5, Rechteckregel:** Für jede Form l ∈ Q^⊥ spannen die Rohmatrizen auf ihrem Träger genau V_l ⊗ F₀², wobei V_l der Spann ihrer linken Rohspalten ist. Das gilt in jeder Charakteristik; in Charakteristik 2 durch zweimalige Anwendung von IT3.
- **BL4, Lokalisierung ohne globale Stabilisierungsrichtung:** Bei d_Y = 0 lässt sich jede Blockform so fortsetzen, dass ihre Y-Anteile im projektiven Spann ihres Ω-Trägers liegen, bei beliebig vielen Blöcken.
- **Folgerungen für jeden Block mit τ_B > 0 bei d_Y = 0:** konstanter projektiver Spann. Bewegte Normalformen (Grad 1, 2) entfallen ganz. Kollineare Blöcke liegen in einer festen Ebene, nichtkollineare brauchen Rohspann 6. Nichtkollineare Einzeldefektblöcke tragen nichts bei.
- **BL1 bis BL3, BL6 bis BL9:**
  - Exakte Rangformel über einem gemeinsamen H_λ.
  - Lokales Minorenbüschel κ_{p,B}.
  - Lokale Kappe t_B ≤ δ_B (bei g = 0).
  - Sieben-Faser-Test (BL6) und Y-Budget (BL7) lokal bei beliebig vielen Blöcken.
  - Allgemeiner Momententest BL8, Trägerkappen.
  - Summierbare Zeile t_λ ≤ Σ f_B (BL9). Sie ist extensiv, aber ohne garantierten Viertelverlust.
- **d_Ω = 2 (BL10 bis BL12):** Im Vollrangfall gilt T_μ = T_λA. Ein Block mit δ_B = τ_B = 2 liegt auf einer (eventuell entarteten) Konik. Notwendig, kein Ausschluss.
- **Wachstum (§6.1):** Antigravitys echtes Verfahren (m = 15, r = 151, t_λ = 1) lässt sich auf getrennten Spaltengruppen beliebig oft kopieren. Fasern werden durch konstante Zeilentransformationen getrennt, die Ausgabeidentitäten bleiben exakt. Damit ist eine rein lokale Kappe t_B ≤ δ_B/4 falsch. (9) selbst gilt in dieser Familie (4k ≤ 260k), weil sie außerhalb des reinen d-Stratums liegt (g = 64k, d_Y = 9k).
- **Restlücke:** eine globale Kopplung der aktiven festen Ebenen und der Blöcke mit δ_B ≥ 2 an den gesamten Defektpreis. Konkret 4·rk(F_{λ,B})_B ≤ d_Ω oder die (9′)-Form.

**hergeleitet (Prosa)** — Vom Chat nachgesehen:
- **BL5:**
  - Bei unabhängigen u, v gibt der Basiswechsel A₁ = B₀ auf dem Träger. Mit der Symmetrie und T7 folgt R₀ + zR₁ = 0, also A₀ + 2zB₀ + z²B₁ = 0.
  - Bei 2 ≠ 0 verschwinden alle vier Rohzeilen. Bei 2 = 0 zuerst A₀ = B₁ = 0; IT3 auf Zeile 1 (B₁ = 0) gibt dann A₁ = 0, also B₀ = 0.
  - Damit erzwingt jede Relation u(A) + v(B) = 0, dass u und v auf V_l verschwinden. Das ist R_l = V_l ⊕ V_l. Schlüssig, unter IT3 und T7, die Opus gegengelesen hat.
- **Kopienargument §6.1:**
  - Die Zeilentransformation G_k mit angepasster Ausgabe (G_k^{-t} ⊗ I)W_out erhält die vier Brent-Familien.
  - Verschiedene Spaltengruppen haben keine Kreuzterme.
  - Die Haushaltszahlen (15k, 151k, 64k, 23k, 9k, k, k) und die rechte Seite von (9), 4d_Y + d + 3g = 36 + 32 + 192 = 260 je Kopie, stimmen.
- **Skript §8:** in Claude Science neu ausgeführt. Die Ausgabe stimmt mit dem Bericht überein (drei Koniken, AG-Kopientabelle).

**hergeleitet (Prosa)** — Einordnung:
- Für (9) im reinen d-Stratum ist die Lage jetzt klar umrissen. Ein aktiver Block ist entweder eine feste Ebene mit mindestens sieben passenden Fasern (kollinear) oder ein nichtkollinearer Träger mit mindestens sechs Punkten, davon fünf kollinear, und vollem Rohspann. Bei δ_B = 2 kommen Koniken dazu.
- Was fehlt, ist kein weiterer lokaler Ausschluss, sondern ein **globaler** Preis: wie viele solcher Blöcke ein Verfahren tragen kann, verglichen mit d_Ω. Das Kopienargument zeigt, dass ein Preis je Block allein nicht reicht.
- BL5 ist das stärkste neue Strukturergebnis. Es gilt für jede Form l ∈ Q^⊥, ganz ohne Defektannahme, und könnte über (9) hinaus nützen.
- Nach dem Abbruchkriterium der Wegekarte: keine neue Steigung, kein Steigungserfolg.

**offen** — Nicht im Einzelnen nachgelesen: BL4 (Abzug der Y-Teilformen), BL6 bis BL8 in der lokalen Fassung, BL10 bis BL12 und die Trägerkappe aus §3.3. Eine Gegenlesung lohnt für BL4 und BL5, wenn darauf weiter aufgebaut wird.
