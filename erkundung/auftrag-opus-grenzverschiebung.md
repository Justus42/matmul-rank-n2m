Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Wo verschieben unsere allgemeinen Sätze die bekannten Untergrenzen konkret?

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 10, 11, 15).

## Hintergrund

Bisher gibt es nur einen Katalogabgleich der geprüften ⟨3,2,m⟩-Ergebnisse (`erkundung/chatgpt-katalogabgleich-ergebnisse.md`, 14.12.) und Formelvergleiche in einzelnen Literaturwachen. Für die allgemeinen Sätze fehlt eine Tabelle Format für Format: Wo liegt unsere Untergrenze **über** der besten bekannten, um wie viel und über welchen Körpern? Und wo ist Bekanntes stärker? Die Tabelle braucht der Eintragstext der geplanten Stufe 17 (`erkundung/stufe17-protokollentwurf.md`, Teil 2, Neuheitsabgrenzung).

## Aufgabe

1. **Bekannte Untergrenzen** für alle Formate ⟨a,b,c⟩ mit 2 ≤ a ≤ b ≤ c ≤ 12. Für a = 2 zusätzlich c bis 20.
   - **Katalog:** Leaps in Bounds, Repo github.com/daniel-munro/leaps-in-bounds, Daten zu `matmul-rank`. Dort gilt der Rang über ℂ; nenne den Commit.
   - **Formeln aus der Literatur**, jeweils mit Körperbedingung:
     - Bläser 1999 rechteckig: ℓm + mn + ℓ − m + n − 3 für n ≥ ℓ ≥ 2;
     - Bläser 1999 quadratisch: ⌈5/2 n² − 3n⌉;
     - Bläser 2003: 2mn + 2n − m − 2 für m ≥ n ≥ 3;
     - Landsberg 2014: nur über ℂ;
     - Yang (arXiv:2609.14393, Satz 2): (n+2)m + n − 3;
     - Stapletons Anspruch: (n+p)m + n − 2;
     - Shitov: ⌈7m/2⌉ bei ⟨2,2,m⟩;
     - Einzelwerte: Peng–Wu (⟨3,3,4⟩ ≥ 26, ⟨3,4,4⟩ ≥ 32, ⟨4,4,4⟩ ≥ 37, jeder Körper), Wu–Peng über 𝔽₂ (⟨3,4,4⟩ ≥ 32, ⟨4,4,4⟩ ≥ 39), Tomar–Rousseau–Rudich (⟨3,3,3⟩ = 23 über 𝔽₂ und ℤ), Nazarov 2023 über 𝔽_q (Formel in `erkundung/literatur/begleitchat-lesung-nazarov-2023.md`).

     Quellenangaben stehen in `erkundung/format-npm/chatgpt-literaturwache-445.md` und `erkundung/format-npm/chatgpt-literaturwache-stapleton-plus-eins.md`.
   - **Hülle unter Substitution:** Wird eine Dimension um eins vergrößert, steigt die Untergrenze mindestens um eine der beiden anderen Dimensionen. Begründe die genaue Form selbst (siehe `chatgpt-literaturwache-445.md` §2.2) und wende sie auf beide Seiten an.
2. **Unsere Untergrenzen**, jeweils mit Prüfstand nach `erkundung/stand.yml` (geprüft / Lean in der Erkundung / gegengelesen / nur Prosa):
   - B-034 bis B-043;
   - Yang + 1 für n ≥ 4;
   - Stapleton + 1, mit dem Bereich in Prosa und dem Bereich in Lean (n ≤ m);
   - Stapleton + 2 in den Bereichen (KD) und (K-DG) mit m₀ (`erkundung/format-npm/sol-drittlesung-stapleton-plus-zwei.md`, Schwellen);
   - ⟨4,2,m⟩ ≥ 6m + 3 ab m = 8 und ⟨4,2,10⟩ ≥ 63;
   - ⟨5,2,5⟩ ≥ 39;
   - ⟨3,2,9⟩ = 45;
   - Satz F über 𝔽_q.

   Auch hier gilt die Hülle unter Substitution.
3. **Vergleich je Format** in drei Körperklassen: jeder Körper; Charakteristik 0 (dort zählt auch Landsberg); 𝔽₂.

## Ergebnis

- Ein Skript und eine CSV-Tabelle unter `erkundung/grenzverschiebung/`. Spalten: Format, Körperklasse, beste bekannte Schranke mit Quelle, unsere beste mit Satz und Prüfstand, Differenz.
- Ein Bericht `erkundung/opus-grenzverschiebung.md` mit:
  - der Zahl der Formate mit echter Verbesserung je Körperklasse und Prüfstand;
  - den zehn auffälligsten Verbesserungen;
  - den Formaten, in denen Bekanntes stärker ist (das sind die Ausnahmen für die Neuheitsabgrenzung);
  - einer kurzen Liste, welche Verbesserungen schon allein durch Lean-Sätze getragen sind.

## Regeln

- Fremde Daten nach Lizenzregel 11.3: Leaps-Daten nur ablegen, wenn die Lizenz es erlaubt. Sonst nur URL, Commit und SHA-256.
- Keine Fremdmodelle, keine Subagenten.
- Rechenblöcke höchstens 30 Minuten.
- Wo eine Formel aus der Literatur nur aus zweiter Hand kommt, markiere das in der Tabelle.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
