Außerhalb der Stufen, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung der Kette zum binären ⟨3,2,13⟩

**Repo:** github.com/Justus42/matmul-rank-n2m. Arbeite auf einem eigenen Zweig von `main`. Liefere genau eine Datei, `erkundung/moonshots/3213-fanokern/opus-gegenlesung-fanokette.md`, und öffne einen Pull Request an `main`. Titel ohne Zahlen und Urteile. Keine Subagenten, keine Fremdmodell-Anfragen.

**Hintergrund.** Über Körpern mit mindestens drei Elementen ist R(⟨3,2,13⟩) = 64. Über F₂ ist nur 64 ≤ R ≤ 65 bekannt. Dot (ChatGPT) hat in sieben aufeinander aufbauenden Berichten einen hypothetischen binären 64er eingegrenzt. Die Prüfer dazu wurden ausgeführt, die Prosa hat niemand unabhängig gegengelesen. Du prüfst die Herleitungen, nicht die Zählprogramme.

**Lies, in dieser Reihenfolge:**
1. `erkundung/moonshots/chatgpt-3213-binaer-14er-fanokern.md`, §§1–3 (Profilbilanz, Frobenius, Paarzwang, 14er-Kerntest);
2. `erkundung/moonshots/3213-fanokern/chatgpt-3213-ausnahmegerade-hankel.md`, §§1–3;
3. `erkundung/moonshots/3213-fanokern/chatgpt-3213-fester-ausnahmeblock.md`, §§1–3;
4. `erkundung/moonshots/3213-fanokern/chatgpt-3213-fester-rand-25.md`, §§1–4.

Dazu die zitierten Lean-Quellen unter `lean/YangBounds/`: `FamFrame.lean`, `Fam3K1.lean`, `Fam3K2.lean`, `Fam3K3.lean`, `Fam3J30.lean`, `S8KppAnwendung.lean`, `YangN3Teil3.lean`, `K327Defs.lean`. Die Lean-Dateien musst du nicht bauen.

**Prüfpunkte.**
1. **Signaturen (unabhängig von Dots eigener Prüfung).** Gelten die benutzten Sätze K1, K2, K3, J30, die obere Kpp-Schranke, G–I und `frame_gen` für Länge r = 64 und Breite 13? Oder sind irgendwo r = 63 oder eine Restfallliste fest eingebaut? Nenne für jede Stelle Datei und Satzname.
2. **Bericht 1, §1:** die sieben Profile. Prüfe vor allem den Frobenius-Schritt: Er soll s = 0 und 2n ≤ 13 erzwingen, weil die *ursprünglichen* linken Formen binär sind, obwohl der Rahmen generisch ist.
3. **Bericht 1, §§2–3:** der Paarzwang bei k = 39, die Zerlegung U = ⊕U_ij und der Graph über F₂. Gilt das Gegenbeispiel mit vier Innenrichtungen? Prüfe auch die Hinlänglichkeit des 14er-Kerntests.
4. **Bericht 2, §§1–2:** Defektzerlegung mit Einzel- und Dreierblöcken (ε = 2w − y), Ausnahmegerade aus der Kommutativität der Multiplikatoren.
5. **Bericht 3, §§1–3:** Die beweglichen Ausnahmegeraden spalten vollständig. Ausschluss der Rang-eins-Dreier, die Paritätsrelation ∑ η_i β_i = 0 und die Ersetzung eines Rang-zwei-Terms.
6. **Bericht 4, §§2–4:** der Shitov-Schnitt im Ausgabequotienten (2r ≥ 91 − 3g − t), die exakte Außenspaltung, das Hilfsargument zu zwei festen Kreuzblöcken.

**Abbruch.** Findest du in Punkt 1, 2 oder 3 eine Lücke, die sich nicht naheliegend reparieren lässt, brich dort ab und benenne sie genau: Alles Spätere baut darauf auf. Sonst arbeite alle Punkte ab. Urteil je Punkt: trägt / trägt mit Reparatur / Lücke.

**Form.** Markdown auf Deutsch, Kurztabelle oben, Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen. Autorzeile „Claude Code (Opus)“. Kleine Rechnungen als Anhang. Keine Statuswörter.
