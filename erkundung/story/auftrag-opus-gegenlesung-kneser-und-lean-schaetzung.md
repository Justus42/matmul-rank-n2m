Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung „lokales Wachstumslemma“ und neue Lean-Schätzung für den neuen Weg

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main` beim Start. Nenne den Commit.

Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15). Zwei Teile in einer Datei. In Teil 1 bist du Leser, nicht Autor; du bekommst kein erwünschtes Ergebnis.

## Teil 1: Gegenlesung

Gegenstand: `erkundung/story/chatgpt-block-ohne-kneser.md` (Dot). Urteile je Punkt: „trägt“, „trägt mit Reparatur (welche)“, „Lücke (wo)“.
1. §1: Blockprojektoren elementar; j_ν ≥ d_ν ohne Kneser; die Tabelle der schwächeren Eingänge, besonders die Präfixprüfung für (Q1).
2. §2: (RI) ohne (a−1)ψ ≤ Δ und ohne σ ≥ 1; der Schluss b₀ ≥ d aus der Minimumsform; der Rand m = q = 4 bei d = 3, a = 2.
3. §3: das lokale Wachstumslemma (voller Träger, skalarer Stabilisator ⇒ dim UV − dim V ≥ dim U − 1); der Transformationsschritt mit Rückskalierung und Induktion; der generische Abschluss (Klassenindikatoren über F, Koeffizientenvergleich in den t_i); die Anwendung auf die Blöcke über (SÄT).

Grundlage nach Bedarf: `chatgpt-dg-aufrufe.md`, `chatgpt-plus-zwei-quotient.md`, deine Gegenlesung `opus-gegenlesung-plus-zwei-ohne-geometrie.md` und Neons `antigravity-gegenlesung-plus-zwei-ohne-geometrie.md` (beide trugen), Mirandola–Zémor arXiv:1501.06419v2 Lemma 3.6, `erkundung/format-npm/fable-critical-pairs.md` §§1–2.

## Teil 2: neue Lean-Schätzung

Stelle den neuen Weg (Q, A und dieser Bericht) als Bausteinliste dar und schätze den Lean-Aufwand neu, wie in deiner Gesamtdarstellung (`erkundung/story/opus-gesamtdarstellung-plus-zwei.md`). Berücksichtige den vorhandenen Lean-Bestand (S1-Paket `erkundung/format-npm/lean/paket-stapleton/`, Stufe 17) und die Funde aus `erkundung/story/lean-bestand-suche.md`, besonders die lineare e-Transformation in Google DeepMind `formal-papers-2024` (`SubspaceProduct.lean`, Apache-2.0) als Vorlage für §3. Nenne die zwei teuersten Bausteine und eine realistische Spanne.

## Form

Eine Datei `erkundung/story/opus-kneser-und-lean-schaetzung.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Oben je Teil eine Tabelle (Teil 1: Punkt, Urteil, Begründung; Teil 2: Baustein, vorhanden, Aufwand). Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil und ohne Zahlen.
