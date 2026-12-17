Außerhalb der Stufen, ungeprüft, kein Status.

# Aufträge: Gegenlesung „Kanalzerlegung und ⟨3,3,m⟩ ≥ 6m + 3“ (Opus und Neon, unabhängig)

Repo: github.com/Justus42/matmul-rank-n2m. Erst starten, wenn `erkundung/format-npm/fable-delta-positiv.md` auf `main` liegt (Pull Request 1478). Lesestand ist der erste Commit auf `main`, der diese Datei und Fables Bericht enthält. Nenne ihn im Bericht.

Zwei Leser, die einander nicht sehen. Keiner liest die Antwort des anderen. Keiner bekommt ein erwünschtes Ergebnis.

## Gegenstand

- **F:** `erkundung/format-npm/fable-delta-positiv.md` (Claude Fable). Kanalzerlegung (KZ), dünner Kanal (DK), Kanalsatz (KS), Folgerung ⟨3,3,m⟩ ≥ 6m + 3 ab m = 148, neuer Filter (CH).
- **E1:** `erkundung/format-npm/chatgpt-333-plus-zwei-machbarkeit.md` §2. Darin: dünne Rückkehr g ≤ 2, und Δ = 0 nach Lemma B.
- **E2:** `erkundung/format-npm/chatgpt-333-delta-eins-ausschluss.md`. Darin: Δ = 1 über die konstante Hülle und die Hüllenfassung von Lemma B.
- **Grundlage,** gilt als gegeben: `erkundung/fable-333-plus-eins.md` (⟨3,3,m⟩ ≥ 6m + 2, gegengelesen), dazu S1 `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` §§3–7.

---

## Leser 1: Claude Code (Opus 5.5)

Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15), dann F, E1 und E2 vollständig. Die Grundlage liest du nach Bedarf. Du bist Leser, nicht Autor.

**Urteile getrennt je Punkt:**
1. **(KZ), F §2:** Überlappung ι ≤ (a − 1)t′, κ ≤ d·ι, ρ ≥ a·d − (a − 1)t′.
2. **(DK):** die Übertragung von (L12) und (MAC2) auf einen einzelnen Kanal.
3. **(KS), F §§3–5:** besonders §5.2, also der gemeinsame Vektor π, der Quotient und der invariante Unterraum, der (SN) widerspricht.
4. **E1:** dünne Rückkehr und Δ = 0 mit Lemma B. Schwelle m ≤ 33.
5. **E2:** Δ = 1, besonders die Hüllenfassung von Lemma B (Spezialisierung der Minoren für eine konstante Hülle S₀, die größer sein darf als der echte Dualraum). Dazu F §6.2, die Kontrolle dieses Schritts. Schwelle m ≤ 147.
6. **Zusammensetzung, F §6:** Decken g ≤ 2, Δ = 0, Δ = 1 und Δ = 2 (über (KS)) mit Δ ≤ 2 aus der Bilanz alle Fälle der Länge 6m + 2 für m ≥ 148 ab? Fehlt ein Fall?
7. **(CH), F §7:** die Herleitung. Zähle außerdem die Restprofile aus `versuche/V-NPM-kneser-rest-gross-j.md` für n = 6, p = 3 und n = p = 4 mit (CH) neu nach. Welche fallen, welche bleiben?

**Abbruchregel:** Ein Fehler in einem Punkt beendet nur diesen Punkt. Die übrigen liest du weiter, soweit sie nicht davon abhängen. Keine Reparatur im selben Auftrag. Kleine Kontrollrechnungen sind erlaubt, höchstens zwei Rechenblöcke zu je 30 Minuten.

**Form:**
- Ergebnisdatei `erkundung/format-npm/opus-gegenlesung-kanalzerlegung.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Urteil zuerst, als Tabelle je Punkt 1 bis 7: trägt / trägt mit Lücke (welche) / trägt nicht (warum).
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien. Keine Fremdmodelle, keine Subagenten.

---

## Leser 2: Antigravity (Gemini 4 Neon, Reasoning high)

Bewusst enger als Leser 1: nur der Kern des neuen Werkzeugs.

Lies `CLAUDE.md`, dann F vollständig. Die Grundlage und E1, E2 liest du nur, soweit F darauf verweist.

**Urteile getrennt je Punkt:**
1. **(KZ), F §2.**
2. **(KS), F §§3–5,** besonders §5.2.
3. **Zusammensetzung, F §6:** Folgt 6m + 3 ab m = 148 aus (KS) zusammen mit den Eingängen E1 und E2, sofern diese stimmen? Fehlt ein Fall?

**Abbruchregel:** wie bei Leser 1. Keine Reparatur.

**Form:**
- Ergebnisdatei `erkundung/format-npm/antigravity-gegenlesung-kanalzerlegung.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Urteil zuerst, als Tabelle je Punkt.
- Schreib die Datei selbst ins Repo, auf eigenem Branch von `main`, und öffne einen eigenen Pull Request an `main`. Titel ohne Urteil. Ändere keine anderen Dateien.
