Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Gegenlesung „A₁₀ bei L = 17, Frobenius-Zweig“

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Du bist Leser, nicht Autor. Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15), dann vollständig:

- `erkundung/char2-allgemein/gemini-a10-frobenius-teil1.md` (Teilschritt 1),
- `erkundung/char2-allgemein/chatgpt-a10-frobenius-dreipunkt-wurzeltest.md` (Fortsetzung für drei Punkte),
- `erkundung/char2-allgemein/begleitchat-f4-kubikrang-dreipunkt.py` (Kontrollrechnung zu §4 der zweiten Datei).

Eingänge aus den Dateien, die dort genannt sind, liest du nach Bedarf, darunter `codex-astra-a10-a11.md` §§6–7 und `claude/chatgpt-globale-operatorstarrheit.md` (Q4, Q12–Q13). Nenne sie im Bericht. Die Eingänge selbst sind nicht Gegenstand; prüfe nur, ob sie so benutzt werden, wie sie dort stehen.

**Rahmen:** A₁₀, ⟨3,2,10⟩, Länge 49, Charakteristik 2, L = 17, j = 1, echter Nichtinzidenzfall.

**Ziel:** Tragen die behaupteten Schritte? Getrennt je Punkt:

1. **Gemini, §1.2:** j = 1 erzwingt, dass alle 11 Ω-Stellen H-aktiv sind, und ρ bildet 𝒱 auf V_Frob (dim 17) ab.
2. **Gemini, Satz 1.1:** Es gibt keine Zerlegung von V_Frob mit mindestens 10 verschiedenen Rohgeraden, alle mit vollem Inzidenzraum. Prüfe die Fallunterscheidung nach e vollständig.
3. **Gemini, Korollar 1.2:** ρ(k) ≠ 0, der Frobenius-Träger hat mindestens 3 Punkte, und bei genau 3 sind sie kollinear.
4. **Dot, §2:** Der Beitrag außerhalb der Rohgeraden ist ein Nichtnullvielfaches von Q²⊗h_E. Liefert Q selbst keinen transversalen Beitrag, braucht der Ausgleich auf L_ω mindestens fünf andere transversale Beiträge.
5. **Dot, §3:** Unter den dort genannten Zusatzannahmen hat der Raum höchstens Dimension 1, also Tk = τk und Nk = ηk. Prüfe den Schluss von hier auf ein gemeinsames Polynom f.
6. **Dot, §3, kleine Rohgerade:** Lagrange-Koeffizient und transversaler f-Koeffizient sind proportional. Daraus der Ausschluss von τ = 0, und bei τ ≠ 0 dieselben Wurzelwerte an allen Stellen.
7. **Dot, §4:** Mindestens vier Schnittpunkte, über das Kubikargument. Die Zusatzannahme „Blockdimension ≥ 2“ an den Außenpunkten über Q13. Das Budget 19 = dim V ≥ 3 + b + 2p.

Kleine Rechnungen zur Kontrolle sind erlaubt (höchstens ein Rechenblock zu 30 Minuten).

**Abbruchregel:** Beim ersten Fehler, der einen der Punkte 1 bis 7 kippt, hörst du auf und beschreibst ihn genau. Liegt der Fehler bei Gemini (Punkte 1 bis 3), sag zusätzlich, welche Punkte bei Dot davon abhängen. Keine Reparatur im selben Auftrag.

**Form:**
- Ergebnisdatei `erkundung/char2-allgemein/opus-gegenlesung-a10-frobenius.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Urteil zuerst, getrennt je Punkt 1 bis 7: trägt, trägt mit Lücke (welche), trägt nicht (warum).
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien.
