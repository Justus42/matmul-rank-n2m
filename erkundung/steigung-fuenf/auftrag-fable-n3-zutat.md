Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Welche Zutat gibt es nur bei n = 3? (Mauer 1, exakter Split)

Außerhalb der Stufen. Repo `Justus42/matmul-rank-n2m`. Antwort auf Deutsch als eine Markdown-Datei mit der ersten Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken: „hergeleitet (Prosa)“, „übernommen (Quelle)“, „offen“. Keine Statuswörter. Du kannst nichts ausführen. Rechnungen, die du nicht von Hand führen kannst, beschreibst du als Messauftrag.

## Lage

**übernommen (Quelle)**

- Für ⟨3,2,m⟩ gilt die Split-Bilanz r + ℓ_A = 6m + Δ_A, ebenso für B. Hopcroft–Kerr (r ≥ 5m) heißt im exakten Split (Δ_A = Δ_B = 0) genau ℓ ≤ m, wobei ℓ = n₂₂ die Zahl der Terme vom Typ (2,2) ist.
- **Mauer 1:** Erzwingt man Δ_A = 0, steht das vorhandene LP bei 44/9. Über 4,9 kommt man nur, wenn der exakte Split-Fall selbst gehoben wird. Strafen für Δ > 0 allein reichen nicht.
- **ChatGPT (`chatgpt-sl2-netz.md`):**
  - Im exakten Split zerfällt X = ∩ ker c_ω in Sekantenstücke X_e, mit je 2d_e Termen vom Typ (1,1) je Sekante.
  - Jede Ω-Spalte faktorisiert stückweise über eine Linearform l_e: π_e(A_t M B_t) = l_e(M)·w_{et}.
  - Das ergibt die exakte Rangformel (SN).
  - Ein abstrakter linearer Zeuge erfüllt all das bei r/m = 44/9, mit ℓ = 10h > 9h = m. Ihm fehlt nur die äußere Tensorfaktorisierung A_t M B_t mit A_t ∈ K^{3×2}, B_t ∈ K^{2×m}.
- **Codex-Messung (`claudecode-reale-verfahren.md`):**
  - Das AlphaEvolve-Verfahren für ⟨4,2,5⟩ mit r = 32 hat Δ_A = Δ_B = 0 und ℓ = 8 > 7,5. Das ⟨4,2,m⟩-Gegenstück von ℓ ≤ m ist also im exakten Split verletzt.
  - Alle Aussagen, die n nicht benutzen, gelten für dieses Verfahren: Split-Bilanz, Kreuzoperator, sl₂-Netz, Sekantenzerlegung.

## Ziel

**Finde eine Aussage über die Ω-Terme im exakten Split, die für n = 3 gilt (an HK3–HK8 erfüllt) und am ⟨4,2,5⟩-Verfahren verletzt ist. Sie soll quantitativ genug sein, um ℓ ≤ m oder eine Kappe über 44/9 hinaus zu stützen.**

Dir steht der Weg frei. Mögliche Ansatzpunkte, ohne Verpflichtung:

- **Wo n eingeht.** Die äußeren Faktoren: A_t hat drei Zeilen. Auf der Konik ist A_t M B_t vom Rang eins, sonst vom Rang zwei. Die Vektoren w_{et} liegen in X_e ⊂ K³⊗K^m. Was erzwingt die Dimension 3 für die Lage der w_{et}, für die Bilder A_t u (u ∈ K²) in K³ oder für die Zahl der Sekantenstücke?
  - Bei allen HK-Verfahren gibt es genau drei Sekanten (ein Dreieck), mit den Stückdimensionen 2,2,2 | 2,2,4 | 3,3,4 | 4,4,4 | 4,4,6 | 4,4,8.
- **Die frühere Maschinerie.** In der Konik-Begleitdatei kommt n = 3 über drei Multiplikatoren, die Fasereigenschaft und das Lift-Büschel herein. Welcher dieser Schritte bricht für n = 4, und lässt sich genau dieser Schritt quantitativ machen?
- **Der Vergleich selbst.** Was unterscheidet das ⟨4,2,5⟩-Verfahren strukturell von einem ⟨3,2,m⟩-Verfahren? Zum Beispiel die Zahl der Sekanten, die Stückdimensionen, der Rang der Matrizen W_e oder die Lage der Ω-Bilder.

## Lieferung

1. Die Kandidatenaussage, genau formuliert, mit Begründung für n = 3. Beweis oder Beweisskizze, mit ehrlicher Markierung der Lücken.
2. Die Begründung, warum sie bei n = 4 scheitern kann. Wo möglich, nenne die Stelle am ⟨4,2,5⟩-Verfahren.
3. **Einen Messauftrag** für Claude Code oder Codex: welche Größen am ⟨4,2,5⟩-Verfahren und an HK3–HK8 zu berechnen sind, um die Aussage zu testen. Die Daten liegen in `alphaevolve-245.json` und `verfahren/`.
4. Zum Schluss eine Zeile: Welche Steigung ergäbe die Aussage mit der bestehenden Buchhaltung, gerechnet, abgeschätzt oder offen?

**Abbruchregel:** Findest du nur Aussagen, die für jedes n gelten, oder nur Umformulierungen von ℓ ≤ m ohne neue Zutat, dann sag das klar und hör auf.
