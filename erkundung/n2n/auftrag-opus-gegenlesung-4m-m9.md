Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): gebündelte Gegenlesung ⟨4,2,9⟩, Pakete A9-1 bis A9-4

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

Bei Länge 56 bleiben nach deiner Bestandsaufnahme (`opus-restlisten-4m-klein.md` §4.2) 38 Restprofile. Vier ChatGPT-Berichte schließen sie bis auf einen Rest aus, nur in Prosa:

- `chatgpt-4m-paket-a9-1.md`: sechs konstante Zustände.
- `chatgpt-4m-paket-a9-2.md`: 12 Zustände mit Schlupf 1 (Δ = 1), davon fallen 7, offen bleiben 5.
- `chatgpt-4m-paket-a9-3.md`: zwölf Profile.
- `chatgpt-4m-paket-a9-4.md`: neun Profile.

Die alten Werkzeuge (Familie, 4210–4215) hast du bereits gegengelesen. Prüfe die neuen Bausteine und ihre Anwendung bei m = 9:

1. **A9-1 §3, Wurzel-Starrheit:** dim T + 3(m − ρ) ≤ m aus der direkten Summe im Rückkehrraum, der Gleichheitsfall s = c, also 4ρ ≥ 3m + δ + [j > 0].
2. **A9-1 §4, Q20 bei konstantem R_z ohne Sättigung und die Kommutationsschranke:** dim 𝒞 = 27 + h, C40, rk 𝓑 = h − 13 ≥ 5 über die Klein-Quadrik, auch in Charakteristik 2.
3. **A9-2 §4.3:** Rang eins von B_z auf N_v und Konstanz über G^c bei g ≥ 4.
4. **A9-2 §5, Nr. 6:** HULL (dim R⁺ ≤ 9 + l + 2 im stabilen Zweig), das Transportlemma vom speziellen Scheibenanker zum generischen Anker (nur bei j = 0) und Q20-hull (nur konstante Relationen, WEDGE in Charakteristik 2).
5. **A9-2 §6:** das Rang-eins-Scheibenlemma, G6 mit dim J(T) = 3, der Zweig γ = 1 mit dim S ≤ 1 in §6.2.
6. **A9-2 §7.2, Nr. 12 bei q = 7, γ = 0:** Qrange 18 ≤ d ≤ 20, die Formel C* und die drei Fälle d = 18, 19, 20 (lineare Syzygien, Dreifachidentität, Pfaff-Kriterium).
7. **A9-3:** kurze Ketten in KQ/W2, die Reichweite von K7 (§4.3) und der SL-Zweig c′ = 2 (§6.2).
8. **A9-4:** Bildebenen-Rangschranke bei j = 2 (§5) und das Teilkernargument mit (P7) (§6.2–6.3).
9. Die übrigen Zeilen nur auf Zahlen und Abdeckung prüfen: Deckt die Vereinigung der vier Tabellen alle 38 Profile samt beider Δ-Zweige ab? Stimmt die Restliste in A9-2 §8?

Bausteine aus den Paketen für m = 8, auf die sich A9-2 stützt (Teilkern aus A8-4 §5, CS/VZ aus A8-3 §6.1), gelten hier als Eingang; sie prüft die Gegenlesung für m = 8. Nenne ihre Verwendung.

## Form

Datei `erkundung/n2n/opus-gegenlesung-4m-m9.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ein Gesamturteil, dann je Prüfpunkt ein Urteil und die erste Lücke mit Reparatur, falls nötig. Zum Schluss eine Tabelle der Zustände, die nach deiner Lesung noch offen sind. Rechnen erlaubt, je Block höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
