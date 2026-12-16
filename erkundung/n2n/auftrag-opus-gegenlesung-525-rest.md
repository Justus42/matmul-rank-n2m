Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung der drei letzten Zustände bei ⟨5,2,5⟩, Länge 38

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Gegenstand

`erkundung/n2n/antigravity-rest-525.md` (Antigravity, Gemini 4 Neon, #1377). Der Bericht schließt die drei zuletzt offenen Zustände über jedem Körper aus, auch in Charakteristik 2:
- 75: Tangentialraumlemma B1 und Polynomwachstumslemma A gegen das Rechtecklemma;
- 82 mit κ = 2: Koszul-Alternative (A)/(B′) und Lemma B2;
- 71: Rang-1-Ort als Kurve vom Grad ≤ 5, p_a ≤ 1, im Fall d = 5, p_a = 1 eine Fläche minimalen Grades.

Trägt das, so folgt R(⟨5,2,5⟩) ≥ 39 relativ zur bisherigen Ausschlusskette. Die Eingänge dieser Kette sind:
- `erkundung/n2n/opus-gegenlesung-525-rest-tv.md` §5;
- `erkundung/n2n/codex-astra-werkzeug-s0.md` mit der Lesung `erkundung/n2n/antigravity-gegenlesung-astra-s0.md`;
- `erkundung/n2n/chatgpt-525-rest-v.md` (C23, CONE, die drei Büschel).

## Fragen

1. **Trägt der Ausschluss je Zustand?** Urteil je Zustand: trägt, trägt mit Reparatur oder trägt nicht. Arbeite die Prüfpunkte aus §5 des Berichts ab. Prüfe dazu besonders:
   - **Lemma A und Korollar A:** die Tabellenwerte f(3,2), f(3,3), f(4,2), f(4,3), wenn möglich mit einem kleinen Programm.
   - **Lemma B1, Charakteristik p:** Wo braucht das Lemma Separabilität (Bisekanten-Étalheit, ker dp₁ = 0)? Ist das in Charakteristik 2 wirklich gesichert?
   - **82, Abdeckung:** Deckt die Alternative (A)/(B′) alle Fälle ab? Fable nennt für κ = 2 eine Trichotomie: (0,2)-Kompression, (1,1)-Kompression und den schiefen Fall vom Typ der schiefsymmetrischen 3×3-Matrizen (`erkundung/radar/fable-schur-stabilitaet.md` §5.2, aus dem Gedächtnis). Ist der schiefe Fall in (A)/(B′) enthalten oder fehlt er?
   - **71, Schritt 3:** Ist der Rang-1-Ort Γ_z wirklich rein eindimensional? Hält die Gradschranke ≤ 5?
   - **71, Schritt 5:** die Zählung h⁰(O_E(2) ⊗ I_{p₁…p₈}) = 2. Sind p₁, …, p₈ wirklich paarweise verschiedene Punkte?
   - **71, Schritt 5, Eindeutigkeit von S₀:** Eine elliptische Normalquintik liegt auf einer Einparameterfamilie kubischer Scrolls, je g¹₂ einer. Bestimmen die acht Punkte die Fläche wirklich (Transversalität bei E² = 8)? Und folgt der Übergang von generischem z₂ zu einer festen Fläche?
   - **71, Schritt 5, Klassifikation:** Gilt die verwendete Klassifikation der Flächen minimalen Grades in jeder Charakteristik?
2. **Was bleibt offen?** Gib die Tabelle der danach offenen Zustände je Körperbedingung an.

Reicht deine Lesung bei §4 (71) wegen der algebraischen Geometrie nicht für ein Urteil, so sage genau, welche Schritte offen bleiben. Eine zweite Lesung dieser Schritte vergibt dann der Begleitchat.

## Regeln

- Rechenblöcke höchstens 30 Minuten.
- Keine Fremdmodelle, keine Subagenten.
- Scheitert ein Schritt ohne Reparatur, lege eine Datei unter `versuche/` an.

## Form

Bericht `erkundung/n2n/opus-gegenlesung-525-rest.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne, was hergeleitet, übernommen, vermutet oder offen ist. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
