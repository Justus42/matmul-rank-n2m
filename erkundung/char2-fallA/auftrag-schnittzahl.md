Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Schnittzahl-Argument zu Fall A in Charakteristik 2

Repo: https://github.com/Justus42/matmul-rank-n2m (Zweig `main`). Lies nur diese Dateien:

- `erkundung/fable-char2/fable-char2-fallA-antwort.md` (vor allem §2 Deutung, §3 Operatorform, §5 „Gemeinsame Kerne“, §6)
- `erkundung/fable-char2/chatgpt-42-fallA-lesung.md` (deine frühere Lesung C42; Fehler 3 zur Operatorform)
- `erkundung/astra-lage-10/openrouter/astra-char2-k52.md` (letzter Absatz: Lücke 18 gegen 17)

Nenne den gelesenen SHA von `main`.

## Hintergrund in einem Satz

Fall A ist gleichwertig zum Ziel (es gibt kein Verfahren der Länge 44 für ⟨3,2,9⟩ in Charakteristik 2). Fable schlägt in §5 vor, den Fall über gemeinsame Kerne auszuschließen: Für eine Faser {t, t′} der Dimension 1 liegt der duale Schnitt in ker M_k ∩ ker M_{k′}, mit M_e : H⁰(ℙ², E(2)) → F^Ω (Auswertung an den Punkten α_ω(e)), E = Frob*(T_{ℙ²}(−1)), Kerne der Dimension 7 in einem Raum der Dimension 17. Verlangt sind mindestens neun solche Paare; die erwartete Schnittdimension ist −3.

## Fragen, in dieser Reihenfolge

1. **Herkunft der Neun.** Leite her, warum mindestens neun Fasern der Dimension 1 nötig sind (aus 𝒦 = ⊕ X_P, dim X_P ∈ {1, 2}, 34 Y-Summanden und dem, was Fehler 3 deiner Lesung C42 an der Operatorform ändert). Gilt die Zahl so, oder ändert sie sich?
2. **Gleichwertigkeit.** Ist die Bedingung über gemeinsame Kerne eine Folgerung aus (S) oder sogar gleichwertig? Was geht beim Übergang verloren?
3. **Schnittzahl.** Beschreibe den Ort D ⊂ ℙ¹ × ℙ¹ der Paare (k, k′) mit ker M_k ∩ ker M_{k′} ≠ 0 als Entartungsort einer Bündelabbildung. Berechne seine Klasse oder seinen Grad (Porteous oder ähnlich) unter den Bedingungen aus (N6): zehn Geraden L_ω, Kubikenrang 10, h_ω = (a_ω × b_ω)^{[2]}.
4. **Entscheidung.** Schließt das mindestens neun Paare aus, und zwar ohne Annahme allgemeiner Lage? Wenn nicht: Welche spezielle Lage der zehn Geraden ließe neun Paare zu? Gib sie so konkret an, dass ein Rechner sie prüfen kann.

## Form

- Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Jeder Absatz trägt eine Marke: „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“. Nie „bewiesen“ oder „gelöst“.
- Kleine Kontrollrechnungen mit Python sind erlaubt; nenne sie und ihr Ergebnis.
- Ende mit einer Tabelle: Frage, Ergebnis, offene Stelle.
- Ehrlich bleiben: Lässt sich der Ausschluss nicht führen, sag das und nenne die genaue Stelle.
