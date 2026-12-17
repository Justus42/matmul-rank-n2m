Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Prüfstand der tragenden Lemmata an echten Verfahren

Repo: github.com/Justus42/matmul-rank-n2m (Stand `main`). Nenne den Commit im Bericht.

## Zweck

Die Ergebnisse von „plus zwei überall“ (L1 bis L4, Schwellenrand) stehen auf einem gemeinsamen Rahmen: S1-Normalform, Dualinklusion (5), (KD)/(BLOCK) und die Mehrschnitte (MS4), (MM) und (Q). Ein Fehler dort träfe alle zugleich. Katalogwerte decken ihn nicht auf, weil die bekannten Obergrenzen weit über unseren Schranken liegen.

Die Lemmata sind aber Aussagen über **jede** Zerlegung, nicht nur über hypothetische kurze. Sie lassen sich deshalb an echten Verfahren nachrechnen. Ein Gegenbeispiel an einem echten Verfahren widerlegt ein Lemma.

## Verfahren

Wähle mindestens fünf explizite Zerlegungen mit p ≥ 3 und n ≥ 4 in verschiedenen Formaten, nach Möglichkeit:
- ⟨4,4,4⟩ (Strassen ⊗ Strassen, wie in `erkundung/format-npm/opus-gegenlesung-l4-ms4.md` Anhang A);
- ⟨3,4,5⟩, ⟨3,4,6⟩, ⟨4,4,5⟩, ⟨3,5,5⟩;
- wenn erreichbar ein Format mit n ≥ 7, etwa ⟨3,7,7⟩.

Zusätzlich mindestens eine Zerlegung, die du durch Aufspalten eines Produkts künstlich verlängerst, damit e > 0 ist (wie in `erkundung/s10-05-n4-laenge-6m1.md`).

Quellen sind die Kataloge aus `erkundung/format-npm/chatgpt-benchmark-obergrenzen.md`, etwa das GitHub-Repo `solven-eu/matmulcatalog_schemes` oder die Lösungsdateien von Kauers–Moosbauer. Lies die Daten nur. Kopiere fremde Dateien nicht ins Repo und beachte die Lizenzregel in Protokoll Abschnitt 11.3. Prüfe jede Zerlegung zuerst mit der Brent-Identität.

## Zu prüfen, je Zerlegung und jede Orientierung mit p ≥ 3

Rechne an zufälligen Punkten eines großen Primkörpers, das steht für den generischen Punkt. Wo es um Charakteristik 2 geht, rechne zusätzlich über GF(2^k), sofern die Koeffizienten dort leben.

1. **S1-Größen:** u₀, q_x, 𝒦, D^∨, G, j, Δ, l, B_*, δ, ρ, k, s, w, σ_w. Prüfe die Dualinklusion S1 (5), also S'⊗T* ⊆ 𝓡, dazu dim 𝓡 = am + l und 0 ≤ Δ ≤ σ_w.
2. **(KD)/(BLOCK)** (`erkundung/format-npm/antigravity-stapleton-potential.md` §2.1):
   - Blockzerlegung von G;
   - Σ(d_ν − 1) ≤ Δ und b_ν ≥ d_ν;
   - bei Δ = 0 die Konstanz von S' an zwei unabhängigen Punkten.
3. **(MS4)** (`erkundung/format-npm/chatgpt-l2-restprofile.md` §2) bei Δ = 0: a·m − dim D_E ≤ a·B_* für zufällige konstante E mit dim E = a. Prüfe auch die Schnittschranke ≤ B_* an speziellen Punkten p und für v ∈ p^⊥.
4. **(MM) und (M)** (`erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md` §§1–2):
   - der konstante Annullator E_ν mit dim E_ν ≥ n − d_ν;
   - c·m − dim D ≤ c·B_* mit den transportierten Kopien an zwei Schnitten;
   - die Kostenschranke (M).
5. **(Q)** (`erkundung/format-npm/chatgpt-schwellenrand.md` §3): für Vektoren η mit nichttrivialem H_η = {x : F_x(η) = 0} gilt dim 𝒜_H²B_η = C(dim H + 1, 2). Prüfe das auch in Charakteristik 2. Prüfe (SN), also die Injektivität von E_η.
6. **(Z)** (`chatgpt-schwellenrand.md` §2): dim N' ≥ b − 2d + 1 und dim H_η ≥ d + 2 − δ. Wo die Voraussetzungen D_R = 0 und l = d nicht gelten, prüfe die entsprechende allgemeine Zählung.

Wo eine Größe bei einem echten Verfahren nicht definiert ist, etwa weil eine Voraussetzung wie s = 0 fehlt, vermerke das und prüfe, was übrig bleibt.

## Nicht

- keine neuen Beweise, keine Reparaturen;
- keine Suche nach kurzen Verfahren;
- kein Lean.

**Abbruchregel:** höchstens drei Rechenblöcke zu je 30 Minuten. Bei einer Verletzung eines Lemmas hörst du auf, dokumentierst das Gegenbeispiel vollständig (Verfahren, Punkt, Zahlen) und prüfst es einmal unabhängig nach.

## Form

- Ergebnisdatei `erkundung/format-npm/opus-pruefstand-lemmata.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Zuerst eine Tabelle: Lemma × Verfahren, mit „hält“, „verletzt“ oder „nicht anwendbar (warum)“.
- Skripte im Anhang des Berichts, nur Standardbibliothek oder übliche Pakete.
- Markiere jeden Absatz als „hergeleitet“, „gerechnet“, „übernommen (Quelle)“ oder „offen“.
- Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien. Keine Fremdmodelle, keine Subagenten.
