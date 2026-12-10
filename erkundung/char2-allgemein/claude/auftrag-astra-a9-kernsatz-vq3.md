Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT 6.2 Astra): Kernsatz A an der Instanz VQ3

**Modell:** GPT 6.2 Astra als Coding-Agent in Codex, Reasoning hoch.

## Rahmen

- Repo `Justus42/matmul-rank-n2m`, Zweig `main`. Lege einen eigenen Zweig an und öffne **einen Pull Request an `main`**. Er enthält nur deinen Bericht `erkundung/char2-allgemein/claude/codex-astra-a9-kernsatz-vq3.md` und, falls du rechnest, deine Skripte unter `erkundung/char2-allgemein/claude/codex-astra-a9-kernsatz-vq3/`. Keine anderen Dateien, nicht `LOG.md`. PR-Titel und Commit-Betreff gleich, ohne Ziffern und ohne Urteil. Kein Force-Push, kein Merge.
- Lies von `CLAUDE.md` nur die Regeln 5, 6, 11 und 15. Nicht lesen: `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`, `pruefung-*.md`, `notiz-*.md`, die Übergaben, `erkundung/lage-n2m.md`.
- Erste Zeile des Berichts: „Außerhalb der Stufen, ungeprüft, kein Status.“ Jeder Absatz trägt eine Marke: „übernommen (Quelle)“, „hergeleitet (Prosa)“, „gerechnet (Programm)“ oder „offen“. Nie „bewiesen“ oder „gelöst“.
- Rechnen ist erlaubt (Python, SymPy, Sage oder Ähnliches, was im Sandkasten läuft). Rechenblöcke höchstens 30 Minuten. Eine Rechnung über einem endlichen Körper ist nur ein Instanztest, keine Aussage über alle Körper der Charakteristik 2; sag das jeweils dazu.

## Lies

- `erkundung/char2-allgemein/claude/chatgpt-a9-restliste-kern.md` (ganz; §2 ist der Auftrag im Kern)
- `erkundung/char2-allgemein/claude/chatgpt-a9-vn6.md` (VQ1–VQ3)
- `erkundung/char2-allgemein/claude/chatgpt-a9-uomega-budget.md` (§1.2–§1.4: Lifts v_L, ẑ_L, B, Spektralbudget)
- `erkundung/char2-allgemein/claude/chatgpt-a9-lean-bruecke.md` (§1, §2.2, §2.5: Rahmen)
- weitere Quellen nur, soweit VQ3 auf sie verweist

## Ein Ziel

**Entscheide für die reduzierte Instanz VQ3 ((6,4,0), VN6, keine gemeinsamen Markierungen, doppelpunktfrei, dim J = 1, p_H = 6 auf allen vier H), ob die Liftabbildung 𝓛 : R_Δ → (V/Fk)² aus Kernsatz A die Nullabbildung sein kann.**

1. **Reduziertes System.** Schreibe die Bedingung „𝓛 = 0“ zusammen mit den VQ3-Daten als Polynomsystem in den freien Parametern (Normalen, Blockdaten, Skalare). Nenne die Zahl der Unbekannten und Gleichungen.
2. **Entscheidung.** Versuche, das System symbolisch (Gröbner-Basis über GF(2) oder einem Funktionenkörper) als unlösbar über jedem Körper der Charakteristik 2 zu zeigen, unter den Nichtentartungsbedingungen von VQ3. Gelingt das nicht, suche Lösungen über kleinen Körpern GF(2^k) und beschreibe gefundene Lösungen genau.

## Abbruchregel

Lässt sich Schritt 1 nicht eindeutig aus den Quellen aufstellen, benenne die fehlende Angabe und höre dort auf; keine eigenen Ersatzannahmen. Endet die symbolische Rechnung nicht in 30 Minuten, liefere die Endkörpersuche und den Stand. Findest du eine Lösung der reduzierten Fassung, prüfe als Nächstes nur, ob die gemeinsamen Operatoren T, N und das Spektralbudget (Σ δ_β = 11, Schlupf eins) sie zulassen; nicht weiter.

## Lieferform

Bericht von höchstens etwa 4 Seiten: das System, die Rechenwege mit Laufzeiten, das Ergebnis je Schritt, und welche Restzeilen der Gruppe A es betrifft.
