Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Dossier zum Interpolationskern von A₉

Ergebnis als neue Datei `chatgpt-a9-kerndossier.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-a9-vn6-pfadraeume.md`, sonst neu. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Zweck

Das Dossier ist Eingabe für zwei Folgeaufträge: eine Strategieanalyse durch Claude Fable (liest das Repo) und eine Literatursuche in anderen Feldern durch Gemini Deep Research (liest das Repo **nicht** und kennt keine Kürzel). Es soll beiden die Vorarbeit abnehmen, nicht neue Mathematik liefern.

## Ein Ziel

**Schreibe ein in sich geschlossenes Dossier zum gemeinsamen Kern der offenen A₉-Fälle, in drei Teilen.**

1. **Das Kernproblem in Standardmathematik** (höchstens eine Seite): ein Körper der Charakteristik 2, Punkte und Normalen in der projektiven Ebene, Quadrate n^[2], kubische Unisolvenz, die Blockzerlegung, die Interpolationsbedingungen (VQ1/VQ2) und die zu widerlegende Aussage. Am Beispiel VN6: Die Abbildung n ↦ F_n aus `chatgpt-a9-vn6-pfadraeume.md` nimmt an den vier leeren Normalen nicht denselben Wert an. Ohne Repo-Kürzel, ohne Matrixmultiplikation; ein Leser aus algebraischer Geometrie oder Codierungstheorie soll es ohne weitere Quelle verstehen. Sag dazu, welche Teile spezifisch für VN6 sind und welche für die Gruppen A, B, C gemeinsam.
2. **Was versucht wurde und woran es scheiterte**, als Tabelle: Ansatz | Quelle | was er liefert | warum er nicht schließt. Mindestens: Fable-Interpolation (Hyperebene der Ω-Rahmen), Fable-Hebel (Abrechnung 23 = 23, Büschelkonfiguration), Spektralbudget, Kernsatz A an VQ3 (Astra: Endkörper, Minor), Pfadräume (P3′, P5), dazu die bedingten Ausschlüsse der Restliste, soweit sie ein wiederkehrendes Muster zeigen.
3. **Bekannte Invarianten und Zahlen**, die jeder Ansatz respektieren muss (Dimensionen, Ränge, Budget, Schlupf eins, Astras Zählungen als Instanzbefunde).

**Abbruchregel:** Keine Beweisversuche und keine neuen Ansätze; das ist Aufgabe der Folgeaufträge. Wenn eine Quelle für Teil 2 unklar ist, schreibe „unklar“ und gehe weiter.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-vn6-pfadraeume.md`, `chatgpt-a9-vn6.md`, `chatgpt-a9-restliste-kern.md`, `codex-astra-a9-kernsatz-vq3.md` (ganz)
- `erkundung/char2-allgemein/claude/fable-a9-interpolation.md`, `fable-a9-einheitlicher-hebel.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-uomega-budget.md` (§2), `chatgpt-a9-lean-bruecke.md` (§1)
- `erkundung/char2-allgemein/claude/chatgpt-a9-wegdatei-rho3-v2.md` (§2)

Nicht öffnen: `pruefung-*.md`, `notiz-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken **übernommen (Quelle)**, **hergeleitet (Prosa)**, **offen**. Nicht „bewiesen“, „gelöst“. Höchstens etwa 4 Seiten; Teil 1 so, dass man ihn unverändert in einen Prompt kopieren kann.
