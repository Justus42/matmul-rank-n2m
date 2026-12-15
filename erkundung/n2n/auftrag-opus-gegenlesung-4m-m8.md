Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): gebündelte Gegenlesung ⟨4,2,8⟩, Pakete A8-1 bis A8-4

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

Bei Länge 50 bleiben nach deiner Bestandsaufnahme (`opus-restlisten-4m-klein.md` §4.1) 49 Restprofile. Vier ChatGPT-Berichte schließen sie bis auf einen Rest aus, nur in Prosa:

- `chatgpt-4m-paket-a8-1.md`: 15 konstante Zustände, davon fallen 13. Offen sind (7,9,15,0,1) und (7,10,16,0,1).
- `chatgpt-4m-paket-a8-2.md`: 18 Zustände mit Schlupf 1 (Δ = 1), davon fallen 11, offen bleiben 7.
- `chatgpt-4m-paket-a8-3.md`: zwölf Profile.
- `chatgpt-4m-paket-a8-4.md`: neun Profile.

Die alten Werkzeuge (Familie, 4210–4215) hast du bereits gegengelesen. Prüfe die neuen Bausteine und ihre Anwendung bei m = 8:

1. **A8-1 §3.2–3.3:** die Wurzel-Starrheit in der m = 8-Fassung (WS8) und die sechs Ausschlüsse mit δ = 1. Dabei geht es um den vollen Sternkern der Dimension 2, nicht um j.
2. **A8-1 §4:** Q20 und Q10 bei konstantem R_z ohne Sättigung, im Randfall 4s = m, mit WEDGE in Charakteristik 2.
3. **A8-1 §6, neue Zeilenzählung:** die Gleichungen W̄_I M_I = 0 und W̄_I (ȧb)_I = p, die Schranke (SC) n_S ≥ 2(8 + l), (ROW) mit Überschuss λ und (SC-CLASS) je statischer Klasse. Ein Ausschluss wird dort ausdrücklich nicht behauptet; prüfe nur, ob die notwendigen Zahlen stimmen.
4. **A8-2 §5.1, (HH):** die konstante Hülle R⁺, (HR) ρ ≤ ρ⁺ ≤ ρ + e, ROOT auf ℒ⁺ statt ℒ, die Wurzel-Starrheit und Q20 auf der Hülle. Daraus folgt: aus 8 + l + e < 20 folgt ρ + e ≥ 7.
5. **A8-2 §5.2, (QZ):** quadratische Injektivität auf einer konstanten Scheibe unter der Bedingung (AZ), die beiden gesicherten AZ-Fälle und Charakteristik 2.
6. **A8-2 §6.1:** das Rang-eins-VAR-Argument auf H_v und die Konstanz von T_z auch bei γ = 1 und dim S ≤ 1.
7. **A8-2 §6.3:** Nr. 13 ohne scharfe Trägerbilanz (die konstante Gerade G^c) und die Grenze bei Nr. 12.
8. **A8-3 §6:** CS/VZ ohne gesättigte Budgets (§6.1) und die Kurzkettenbarriere 9, 5, 3 (§6.2).
9. **A8-4:** die Bildebene bei Rangblock 1 und 2 (§3), die Verstärkung für j = 2, δ = 2 (§4) und (P7) auf einem Teilkern (§5).
10. Die übrigen Zeilen nur auf Zahlen und Abdeckung prüfen. Deckt die Vereinigung der vier Tabellen alle 49 Profile mit beiden Δ-Zweigen ab, einschließlich der fünf Δ = 1-Zweige, die A8-2 nachträglich zugeteilt wurden? Stimmt die Restliste in A8-2 §2?

Bausteine aus den Paketen für m = 9, auf die sich A8-1 und A8-2 stützen (Wurzel-Starrheit und Q20-Transfer aus A9-1, Teilkern aus A9-4 §6), gelten hier als Eingang. Sie werden in der Gegenlesung für m = 9 geprüft. Nenne, wo du sie verwendest. A8-2 (HH) und A9-2 (Q20-hull) beruhen auf derselben Idee einer konstanten Hülle. Vermerke Unterschiede, falls dir welche auffallen.

## Form

Datei `erkundung/n2n/opus-gegenlesung-4m-m8.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ein Gesamturteil, dann je Prüfpunkt ein Urteil und die erste Lücke, mit Reparatur, falls nötig. Zum Schluss eine Tabelle der Zustände, die nach deiner Lesung noch offen sind. Rechnen ist erlaubt, je Block höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
