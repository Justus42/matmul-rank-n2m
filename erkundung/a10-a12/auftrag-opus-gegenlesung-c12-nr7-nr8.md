Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung C₁₂ Nr. 7 und Nr. 8

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15). Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-gegenlesung-c12-nr7-nr8`.

## Gegenstand

Zwei Berichte von Antigravity (Gemini 4 Helium) zu den Resten von C₁₂ über F₂, mit ihren Programmen:
1. `erkundung/a10-a12/antigravity-c12-nr7-nr8.md` mit `antigravity-c12-nr7-nr8/`: Nr. 8 fällt; Nr. 7 Rang 3, Unterfall I fällt, II eingeengt.
2. `erkundung/a10-a12/antigravity-c12-nr7-unterfaelle.md` mit `antigravity-c12-nr7-unterfaelle/`: Lemma E ∩ E′ = Q₂ für ganz Nr. 7 Rang 3; Unterfälle II und III bis auf je ein TRIPLE-Modell (IIb; III mit c_λ = 0, β ∈ {Y₁, Y₀ + Y₁}) ausgeschlossen.

Eingänge, die beide übernehmen: `chatgpt-c12-restfaelle.md`, `codex-astra-c12-rest3.md`, `chatgpt-c12-gemeinsamer-lift.md`, `versuche/V-C12-nr7-rang3-h0-t5.md`. Prüfe die Übernahmen an diesen Stellen nach, nicht deren eigene Herleitung.

## Teil 1: Urteil (zuerst und vollständig)

Für jeden Schritt beider Berichte: trägt, trägt mit Präzisierung, Lücke, falsch. Vor allem:
- das Lemma E ∩ E′ = Q₂ (kurz, trägt viel);
- die Reduktion auf H₀, 𝒟_rel, (T₄, T₅) und die Frobenius-Kürzung bei Nr. 8;
- ob die Programme (`verify_nr8.py`, `verify_nr7_r3.py`, `check_ii.cpp`, `check_iii.cpp`, `verify_reductions.py`) das prüfen, was der Text behauptet, und ob ihre Modellräume vollständig sind. Ein eigener Gegenprüfer für die Ausschlüsse ist erwünscht, wo ein Programm allein trägt.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen, keine ausgeführten Beweise. Insbesondere: Was würde die zwei verbleibenden Modelle mit dem Zeugen der Dimension 20 entscheiden?

**Abbruchregel:** höchstens acht Rechenblöcke.

## Lieferung

Ein Bericht `erkundung/a10-a12/opus-gegenlesung-c12-nr7-nr8.md`, Gegenprüfer mit Ausgaben unter `opus-gegenlesung-c12-nr7-nr8/`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
