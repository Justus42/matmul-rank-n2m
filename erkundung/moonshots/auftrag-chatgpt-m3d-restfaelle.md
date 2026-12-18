Außerhalb der Stufen, ungeprüft, kein Status.

# M3d, Auftrag an ChatGPT (Dot): die übrigen Ränder bei Δ = 1 mit dem Argument aus M3c

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich), Stand `main`. Nenne den Commit.

**Ein Ziel.** In M3c §2 (`erkundung/moonshots/chatgpt-m3c-kopplung.md`) verlangt ungekürztes Brent 15 reine Richtungen in X* ⊗ U*, der Block kann wegen seiner konstanten Nullrichtung N höchstens 10 tragen. Die Außenterme müssen also mindestens fünf Richtungen im Kern der Rechtskürzung liefern. Mach daraus eine allgemeine Ungleichung für den Rand Δ = 1 bei ⟨3,3,15⟩ und wende sie auf alle übrigen Fälle an: u = 4 mit |I| = 22 und u = 3 mit 20 ≤ |I| ≤ 23.

**Lage:**
- `chatgpt-m3c-kopplung.md`, `chatgpt-m3b-rand-u4.md`, `chatgpt-333-brent-ausserhalb-huelle.md` (§§1–4 von Opus gegengelesen, trägt: `opus-gegenlesung-buendel-hulle.md`), alle in `erkundung/moonshots/`;
- Opus `erkundung/moonshots/opus-m3-rand-333.md` (§2 konstante Nullrichtung, Polynomform).

**Teilfragen:**
1. Wie viele Außenterme (über drei je gewöhnlicher Klasse hinaus) braucht man mindestens, um fünf Richtungen im Kern der Rechtskürzung zu liefern, zusätzlich zu den elf Richtungen im Quotienten Q aus dem Hüllenbericht? Gilt das unabhängig von u und |I|?
2. Folgt daraus eine Schranke |I| ≤ 92 − 57 − (11 + 5 + …), die mit |I| ≥ 14 + 2u alle Fälle bei Δ = 1 ausschließt?
3. Falls nicht: der genaueste überlebende Fall mit Zahlen.

**Erfolg:** Der Rand Δ = 1 bei m = 15 ist ganz zu; oder die überlebenden Fälle sind klar benannt.

**Nicht verfolgen:** Lean; Δ = 0 (höchstens ein Absatz, ob das Argument dort ein Gegenstück hat).

**Abbruchregel:** Trägt Teilfrage 1 nicht unabhängig von |I|, benenne die Stelle und hör auf.

**Form:** Markdown-Datei `chatgpt-m3d-restfaelle.md`, wie gehabt (erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Tabelle zuerst, Belegarten, Lesestand, Autor OpenAI ChatGPT, dot assistant; genaue Modellversion nicht verifiziert).
