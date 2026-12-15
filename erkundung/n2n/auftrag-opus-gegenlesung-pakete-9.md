Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung der Pakete A9-3 und A9-4 für ⟨4,2,9⟩

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

`erkundung/n2n/chatgpt-4m-paket-a9-3.md` und `erkundung/n2n/chatgpt-4m-paket-a9-4.md` schließen alle Profile der Pakete A9-3 und A9-4 aus (`erkundung/n2n/opus-restlisten-4m-klein.md` §4). Die meisten Schlüsse übertragen gegengelesene Werkzeuge aus 4211–4214 auf kleine Zahlen. Prüfe dort nur die Zahlen und die Randfälle: ρ = 3, d_pair = 0, s ≤ 1, λ = 0, Rangblock 1 oder 2 bei der Bildebene, Kettenenden bei n = 5, 6, 7.

Neu und vollständig zu prüfen:

1. **A9-4 §5, Schranke (BR2):** Bei δ = 2, j = 2 enthält das Büschel der B-Blöcke einen Operator vom Rang 2, also gilt l − ρ ≤ 2(ρ − 2) auch bei j = 2.
2. **A9-4 §6, Teilkernargument:** Die Abbildung D → 𝓡 in den eindimensionalen Relationsraum hat einen mindestens zweidimensionalen Kern D′. Für y ∈ D′ liegen alle E_y(X) in π⁻¹(M_*), Dimension 6, gegen (P7). Prüfe auch die allgemeine Form (RK7)/(RK+) in §6.3.
3. **A9-3 §6.2:** der SL-Ebenenfall mit Quotientendimension 2 bei Nr. 10.

## Form

Datei `erkundung/n2n/opus-gegenlesung-pakete-9.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ein Gesamturteil je Bericht und je Prüfpunkt die erste Lücke mit Reparatur, falls nötig. Rechnen erlaubt, ein Block von höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
