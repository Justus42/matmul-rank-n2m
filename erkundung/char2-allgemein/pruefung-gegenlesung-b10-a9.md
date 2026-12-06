Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu `gegenlesung-b10-a9-claude.md`

**übernommen (Quelle)** — Claude Code (Opus 5.5, Denkstufe hoch, frische Sitzung) hat nach `auftrag-gegenlesung-b10-a9-claude.md` gegengelesen. Eingereicht als PR #544, Zweig `ccr-8b1fc966-gehdd2`. Gelesen wurde nur die Leseliste. Die Lesenotizen, die Gegenlesungen, das Lagebild, `PROTOKOLL.md` und `versuche/` waren nicht geöffnet. Keine Fremdmodell-Anfrage, kein Subagent.
- **Teil 1, `chatgpt-b10-b11-deltaA-zwei-gram.md`:**
  - §2 trägt: dim 𝒟 = 2, U = 0, Gram-Identifikation.
  - §4 und §5 tragen: beide Ausschlüsse. W = V₀ ≠ 0 wird an drei Stellen gebraucht, die bei E₁₁ fehlen.
  - §8 trägt: Das Abzählskript liefert eine zeichengleiche Ausgabe.
  - §3 trägt mit Korrektur. Für B₁₀ und B₁₁ treffen U = 0 und B + R = Δ_A nur bei Δ_A = 2 zusammen. Bei Δ_A = 3 gibt es aber Tupel mit B + R = 3; dort scheitert der Schluss an u = 1. Bei E₁₁ gilt die Sättigung auch bei Δ_A = 1 sowie bei Δ_A = 2 mit u = 0 (15 Hilfstupel).
- **Teil 2, `chatgpt-a9-uomega7-defektgerade.md`:**
  - (C13), (C16)–(C19) und die Kapazitätsschranken tragen. 53 Ungleichungen sind per Skript nachgerechnet.
  - (C14) trägt mit Korrektur: Der Parameter (1 : 0) ist nie eine Nullstelle, „Fernpunkt“ ist missverständlich. Bei ρ = 1 folgt in Charakteristik 2 ausdrücklich Tk = τk mit τ ≠ 0.
  - §5.1 trägt mit redaktioneller Korrektur: „mindestens vier“.
  - Präzisierung: Das Argument, dass Q kein Y-Blockpunkt ist, gilt nur bei ρ = 2. Bei ρ = 1 kann Q ein Einerblock sein; das ist genau der scharfe Fall in §5.1.
- **Nebenbefund:** Vier Zweierblöcke an kollinearen Punkten spannen in Charakteristik 2 nur sieben Dimensionen, nicht acht. Grund ist ein zweites Funktional neben der Spur. Vier kollineare Punkte können also nicht alle Zweierblöcke sein. Die A-Datei braucht das nicht; für die Trägergerade L₀ wäre es eine neue Einschränkung.

**hergeleitet (Prosa)** — Vom Chat nachgerechnet:
- Das Abzählskript der B-Datei und die vier Skripte aus §3 wurden ausgeführt (`python -I`, eigenes Verzeichnis). Die Ausgaben sind zeichengleich mit den abgedruckten Rohausgaben.
- Der Zusatz τ ≠ 0: In Charakteristik 2 hat x² + τx + η genau dann zwei verschiedene Nullstellen, wenn die Ableitung τ nicht verschwindet.
- Die Zeile „4 Punkte, genau drei kollinear“ in der Tabelle zu (C16): Die einzige Relation der vier Punktspalten betrifft nur die drei kollinearen Punkte. Die Komponente am vierten Punkt ist also null, und es gibt kein Tupel mit vollem Träger.

**offen** — Gegenlesung und Lesenotiz stammen beide von Claude-Modellen, die Autorin der beiden Texte ist ChatGPT. Die Kette enthält damit nur zwei Modellfamilien. Nicht gegengelesen sind §7 der B-Datei (E₁₁ optional), §1 und §6 der A-Datei sowie die Eingänge, die beide Dateien übernehmen. Der Nebenbefund zu vier kollinearen Zweierblöcken ist nur über GF(8) exakt gerechnet; als Prosa ist er nicht geprüft.
