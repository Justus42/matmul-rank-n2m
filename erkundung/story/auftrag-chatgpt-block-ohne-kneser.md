Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): Braucht der neue Weg „plus zwei“ das lineare Kneser?

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich), Stand `main`. Nenne den Commit.

**Ein Ziel.** Dein neuer Beweisweg (`erkundung/story/chatgpt-dg-aufrufe.md`, mit (Q1)/(Q2) aus `chatgpt-plus-zwei-quotient.md`) ist von Opus in allen Punkten gegengelesen (`erkundung/story/opus-gegenlesung-plus-zwei-ohne-geometrie.md`, trägt; Neon steht aus). Als einziger schwerer Eingang bleibt (BLOCK), also Σ(d_ν − 1) ≤ Δ über Mirandola–Zémor Satz 3.3 (Kneser linear in F^N). Dafür gibt es keinen Lean-Code (`erkundung/story/lean-bestand-suche.md` §2.3); geschätzt 800–1 500 Zeilen. Prüfe, ob der neue Weg (BLOCK) wirklich in voller Stärke braucht.

**Lage:** deine beiden Berichte; die Opus-Gegenlesung (Eingangsliste, §7); Neon `erkundung/format-npm/antigravity-stapleton-potential.md` §2.1.1 (Blockzerlegung bei Δ = 0 elementar über simultane Diagonalisierung); `fable-critical-pairs.md` §§1, 5.

**Teilfragen:**
1. An welchen Stellen benutzt der neue Weg (BLOCK) (etwa in (T): (a−1)ψ ≤ Δ; in der Zusammensetzung von (Q1)/(Q2); in der Kette)? Welche schwächere Aussage würde dort reichen?
2. Reicht eine elementare Ersatzaussage, z. B. eine grobe Schranke der Art Σ(d_ν − 1) ≤ c · σ oder eine Aussage nur über die Zahl der Ausnahmeblöcke, die sich aus (SN), (5) und (C) ohne Kneser ergibt? Oder lässt sich Δ an diesen Stellen ganz umgehen, weil (C) schon σ ≤ d − 1 gibt?
3. Falls Kneser unvermeidbar ist: welche minimale Fassung (etwa nur Lemma 2.7, oder nur der Fall mit trivialem Stabilisator) genügt?

**Erfolg:** ein Beweisweg ohne Satz 3.3; oder die minimale Kneser-Fassung, die gebraucht wird.

**Nicht verfolgen:** Lean; ⟨3,3,m⟩.

**Abbruchregel:** Brauchen alle Stellen (BLOCK) in voller Stärke, benenne warum und hör auf.

**Form:** Markdown-Datei `chatgpt-block-ohne-kneser.md`, wie gehabt (erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Tabelle zuerst, Belegarten, Lesestand, Autor OpenAI ChatGPT, dot assistant; genaue Modellversion nicht verifiziert).
