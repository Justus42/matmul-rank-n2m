Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT 6.2 Astra): Lean-Bauplan für den A₉-Ausschluss

**Modell:** GPT 6.2 Astra als Coding-Agent in Codex, Reasoning hoch. Erst starten, wenn `chatgpt-a9-wegdatei-starrheit.md` auf `main` liegt.

## Rahmen

- Repo `Justus42/matmul-rank-n2m`, Zweig `main`. Eigener Zweig, **ein Pull Request an `main`** mit nur `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`. Keine anderen Dateien, nicht `LOG.md`, nichts unter `lean/`. PR-Titel gleich Commit-Betreff, ohne Ziffern und ohne Urteil. Kein Force-Push, kein Merge.
- Von `CLAUDE.md` nur die Regeln 5, 6, 10, 11 und 15. Nicht lesen: `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`, `pruefung-*.md`, die Übergaben.
- Du darfst Lean-Dateien lesen und durchsuchen und kleine Probeläufe von `lake build` oder `#check` machen, um Satzköpfe zu bestätigen. Rechenblöcke höchstens 30 Minuten. Kein neuer Beweiscode im Repo; Skizzen von Satzköpfen gehören in den Bericht.
- Erste Zeile des Berichts „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken „übernommen (Quelle)“, „hergeleitet (Prosa)“, „offen“. Nie „bewiesen“ oder „gelöst“.

## Lies

- `erkundung/char2-allgemein/claude/chatgpt-a9-wegdatei-starrheit.md` (Kette und Belegstand)
- `erkundung/char2-allgemein/claude/chatgpt-a9-globaler-starrheitssatz.md` und `fable-gegenlesung-a9-starrheitssatz.md`
- `erkundung/char2-allgemein/claude/codex-a9-rahmen-lean.md` (vorhandene Lean-Köpfe)
- `erkundung/char2-allgemein/claude/chatgpt-globale-operatorstarrheit.md` §1.1 (Q2: u_Ω ≥ 7 direkt aus der Quotientenbasis; könnte das Spektralbudget Nr. 11–14 der Wegdatei auf dem kritischen Pfad ersetzen, prüfen)
- `erkundung/steigung-bauplan/bauplan.md` als Vorbild für Form und Paketzuschnitt
- Lean nach Bedarf: `lean/YangBounds/`, `lean/MatMulRank/`, `erkundung/steigung-150-31/lean/` (besonders Paket 11, `NineShortAnyChar.lean`)

## Ein Ziel

**Erstelle einen Bauplan, wie die Kette der Wegdatei in Lean 4 formalisiert wird, bis zu einem Endsatz R(⟨3,2,9⟩) = 45 über jedem Körper. Teile ihn in Pakete, die je ein Claude-Code-Auftrag sind.**

1. **Abgleich.** Für jede Aussage der Wegdatei: Gibt es schon einen Lean-Satz (Datei:Zeile, Satzkopf)? Wenn nein: der geplante Satzkopf in Lean-Notation, die Voraussetzungen und welche vorhandenen Lemmata er benutzt.
2. **Pakete.** Zerlege die fehlenden Sätze in Pakete. Je Paket: Inhalt, Abhängigkeiten, geschätzter Umfang in Zeilen, das größte Risiko (z. B. Körpererweiterung, Bézout mit Vielfachheiten, Frobenius über dem perfekten Abschluss, Begleitmatrix-Eigenbasis) und ein Vorschlag, wie man es umgeht. Reihenfolge so, dass jedes Paket allein baut.
3. **Verbesserungen** (höchstens eine Seite, je Punkt Nutzen und Kosten):
   - **Eleganter:** Schritte, die sich in Lean leichter anders führen lassen. Beispiele: Bézout in §4.2 durch eine lineare Rangrechnung ersetzen; Körpererweiterungen vermeiden.
   - **Allgemeiner:** Lemmata, die charakteristikfrei oder für allgemeines m formuliert werden können und später für A₁₀, A₁₁ nützen (Kandidaten: G3, G5, das Deformationsargument in G7, „Rangverlust erzwingt ker T“). Siehe `erkundung/ideensammlung.md` Abschnitt 1.
   - **Schärfer:** Voraussetzungen, die sich abschwächen lassen (Fable: DA3 und FE sind entbehrlich, §4 braucht aus §§1–3 nur e = 2 und ρ = 3).

**Abbruchregel:** Keine Beweise ausschreiben. Ist für eine Aussage unklar, wie man sie in Lean ausdrückt, beschreibe die Schwierigkeit in drei Sätzen und gehe weiter. Teil 3 kürzen, bevor Teil 1 oder 2 unvollständig bleibt.

## Lieferform

Bericht von höchstens etwa 6 Seiten: Tabelle Aussage | vorhanden (Datei:Zeile) oder geplanter Satzkopf | Paket; dann die Paketliste; dann Teil 3.
