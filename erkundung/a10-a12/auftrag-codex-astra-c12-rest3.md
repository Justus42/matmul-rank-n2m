Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT 6.3 Astra): C₁₂ über F₂, Rest Nr. 3 als exakte Suche

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `codex-astra-c12-rest3`.

## Lage

Für einen binären Rang R_{F₂}(⟨3,2,12⟩) = 60 fehlt nur noch das Profil C₁₂ (`erkundung/char2-allgemein/chatgpt-f2-kubik-m12-15.md`, Restliste bei Länge 59). C₁₂ ist zerlegt in acht Reste (Tabelle in `erkundung/a10-a12/opus-moonshot-c12.md`, Nr. 1 bis 8). Theoretische Ansätze von Opus, Dot, Helium und Fable haben keinen Rest ganz ausgeschlossen.

Fable hat Rest Nr. 3 ((k_H, L) = (12, 23), u = 2) auf eine endliche Frage zurückgeführt: `erkundung/a10-a12/fable-c12-quotient-222.md` §§3–7. In den Koordinaten von 𝒟 ist jedes Verfahren aus Nr. 3 ein Datensatz in Λ = F₂⁵ (21 Teilräume Λ_{P,c} mit Dimensionssumme 21, X = Σ_P P ⊗ Λ_P der Dimension 12, höchstens zehn inaktive und mindestens sieben aktive Stellen, zwei Rangbedingungen), und umgekehrt wäre jeder solche Datensatz, der dein Kriterium aus `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §7 erfüllt (Produktrang 59, Pfadrang 23), ein Verfahren der Länge 59. Fable schätzt rund 300 Bit Unbekannte mit großer Symmetrie (GL₅(F₂) auf Λ, Kollineationen, Farbvertauschungen) und schlägt eine gestufte Suche vor (§7, „Vermutet“). Nicht durchsucht.

Weitere Eingänge zu Nr. 3: `opus-moonshot-c12.md` §3 (Lemma B), `chatgpt-c12-lemma-b.md`, `fable-c12-neuer-ansatz.md` (Satz A bis C), `antigravity-c12-reste.md`. Früher: dein exakter Resttest als Gesamtsuche war mit etwa 2⁹¹ Fällen nicht durchführbar (`opus-c12-resttest.md`).

## Frage

Entscheide Rest Nr. 3 exakt: Gibt es einen Datensatz nach Fables §7, der die Bedingungen erfüllt? Ergebnis ist entweder
- ein binäres Verfahren der Länge 59 für ⟨3,2,12⟩ mit vollständigem Brent-Test (das widerlegte die F₂-Erzählung bei m = 12), oder
- ein exakter Ausschluss von Nr. 3, mit einem Programm, das ihn vollständig prüft (Symmetriereduktion begründet, keine Zufallsfilter, kein Solver-„unknown“ als Ausschluss).

Prüfe zuerst, ob Fables Übersetzung in den Datensatz und die Äquivalenz stimmen; wo du sie anders fassen musst, sag es. Freie Hand bei der Suche (eigene Programme, SAT/SMT mit Zertifikat, gestufte Aufzählung).

Abbruchregel: Ist nach höchstens sechs Rechenblöcken weder Fund noch Ausschluss erreicht, liefere eine belastbare Größenschätzung des reduzierten Suchraums je Stufe und den erledigten Teil, und höre auf. Die Reste Nr. 1, 2 und 4 bis 8 sind nicht Gegenstand; sag am Ende nur, ob dein Verfahren auf Nr. 4 bis 6 übertragbar wäre.

## Lieferung

- Ein Bericht `erkundung/a10-a12/codex-astra-c12-rest3.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Programme mit `run.sh`, README und vollständigen Ausgaben in `erkundung/a10-a12/codex-astra-c12-rest3/`.
- Gescheiterte Ansätze legst du in `versuche/` ab.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Zahlwörter.
