Außerhalb der Stufen, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung Schwelle 14 bei ⟨3,3,m⟩

**Repo:** github.com/Justus42/matmul-rank-n2m. Arbeite auf einem eigenen Zweig von `main`. Liefere genau eine Datei, `erkundung/moonshots/opus-gegenlesung-unter-15.md`, und öffne einen Pull Request an `main`. Titel ohne Zahlen und Urteile. Keine Subagenten, keine Fremdmodell-Anfragen.

**Gegenstand.** `erkundung/moonshots/chatgpt-333-unter-15-schnittkern-fahne.md` (Dot), nur §§1–3: behauptet R(⟨3,3,m⟩) ≥ 6m + 3 ab m = 14. Hintergrund: `chatgpt-333-63plus29-abschluss.md` mit `opus-gegenlesung-63plus29.md` (#1607), M3e–M3h, `format-npm/chatgpt-333-unter-28.md`, `format-npm/chatgpt-333-schwelle-16.md`, `format-npm/chatgpt-mehrschnitt-delta-eins.md`, `format-npm/fable-critical-pairs.md`.

**Prüfpunkte, in dieser Reihenfolge.**
1. §1 Schnittkern-Kriterium: fester Kern K₀ der Kodimension t auf der generischen Inzidenz; Wahl eines projizierten Basissatzes aus vorhandenen Termen (streicht keinen Term); dim H = t; Injektivität H ⊗ v^⊥ → Q; Linksrang-eins-Terme verschwinden im Basissatz.
2. §2, m = 14, Δ = 0: die Zahlen (t = 5, g = 3, j = 19, l = 15, b = 1, dim Q = 23, Basissatz 28, Zusatz höchstens eine feste Abhängigkeit); Dimensionsanpassung der Sektoren (d ∈ {13, 14}, Relationsträger ≥ 13, 12 > 10); höchstens ein Rang-zwei-Term; Unabhängigkeit je Typ; Schluss 27 > 14.
3. §3, m = 14, Δ = 1: die Bilanzen t ≤ 2 und t = 3 (126 ≤ 125) und die Zusammensetzung zur Schwelle 14 relativ zu den Eingängen.

§§4–6 (m = 13, Fahnen-Ungleichung) gehören nicht zum Auftrag.

**Abbruch.** Bei der ersten Lücke (genau benennen) oder wenn alle drei Punkte beurteilt sind. Urteil je Punkt: trägt / trägt mit Reparatur / Lücke.

**Form.** Markdown auf Deutsch, Kurztabelle oben, Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen. Autorzeile „Claude Code (Opus)“. Keine Statuswörter.
