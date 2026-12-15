Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Lean für Yang + 1 bei ⟨4,2,m⟩, Etappe 3

Repo: github.com/Justus42/matmul-rank-n2m. Lies `CLAUDE.md` (Regeln 2, 3, 5, 6, 7, 10, 11, 15), dann `erkundung/n2n/lean/paket-n4/bericht-etappe-1.md` (§1.4 Etappenplan) und `bericht-etappe-2.md` (§8 Zuschnitt, §10 offene Punkte), die Lean-Dateien unter `erkundung/n2n/lean/paket-n4/` und als Vorlage `erkundung/n2n/chatgpt-n4-beweisfassung.md` §4.1 und §5.4 sowie `erkundung/n2n/begleitchat-lesenotiz-n4-fastgleichheit.md` (Büschelschranke δ ≤ 2).

**Ziel dieser Etappe:** das Matrixbüschel und die Schranke für δ. Im Einzelnen, aufbauend auf `starMap`, `fX`, `qF` und den Ergänzungen aus Etappe 2:

1. Blockform von f₁ und fᵢ und die Gleichungen aus dem Schurkomplement: Z = 0, CB = 0, CAB = 0 für jede Kombination g, und der gemischte Koeffizient C₂B₃ + C₃B₂ = 0 (MP, MPmix). Das Büschel f₁ + λg ist `fX alg (w 0 + λ • x)`; das Polynomargument in λ braucht einen unendlichen Körper.
2. Defektbilanz (Def) und Büschelschranke (BS), daraus δ ≤ 2.
3. δ = 2 ausgeschlossen (Beweisfassung §5.4), also δ ≤ 1.

Den Zuschnitt innerhalb der Etappe wählst du; schaffst du nicht alles, liefere die ersten Punkte vollständig.

**Regeln:** Lean-Dateien in `erkundung/n2n/lean/paket-n4/`, Bauliste des Pakets ergänzen, gebaut über `.github/workflows/erkundung-n2n.yml`. Jede neue `.lean`-Datei beginnt mit der Zeile `module`, der Kommentar „-- Außerhalb der Stufen, ungeprüft, kein Status.“ steht dahinter. Fertige Sätze ohne `sorry`, nur Standardaxiome (`#print axioms` im Bericht). Was du nicht schaffst, bleibt draußen und steht im Bericht. Weicht die Lean-Fassung von der Prosa ab, beschreibe es. `main` unter `lean/` bleibt unverändert.

**Abbruchregel:** Eine Sitzung. Zeigt sich ein Fehler in der Prosa, aufhören und ihn genau beschreiben.

**Form:** Bericht `erkundung/n2n/lean/paket-n4/bericht-etappe-3.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, dazu die Lean-Dateien und die Bauliste. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
