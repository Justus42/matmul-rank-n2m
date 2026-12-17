Außerhalb der Stufen, ungeprüft, kein Status.

# Aufträge: Gegenlesung „Mehrschnitt mit beweglichen Dualräumen, Δ ≥ 1“ (Opus und Neon, unabhängig)

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main` beim Start. Nenne den Commit im Bericht.

Zwei Leser, die einander nicht sehen. Keiner liest die Antwort des anderen. Keiner bekommt ein erwünschtes Ergebnis.

## Gegenstand

- **M2:** `erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md` (ChatGPT). Inhalt:
  - Blockzerlegung von G;
  - konstanter Annullator E_ν außergewöhnlicher Blöcke (§1);
  - Mehrschnitt (MM) mit Quotient nach Wahl der Schnitte und Blockpreis (M) (§2);
  - Anwendung auf die 21 Restprofile von L1 und L3 mit σ_w ≥ 1 im Teilfall Δ ≥ 1 (§3).
- **Vorgänger, gegengelesen:** `erkundung/format-npm/chatgpt-l2-restprofile.md` ((MS4), Δ = 0), mit den Lesungen `erkundung/format-npm/opus-gegenlesung-l4-ms4.md` und `erkundung/format-npm/antigravity-gegenlesung-ms4.md`.
- **Restliste:** `erkundung/format-npm/opus-ch-luecken.md` §§4–5 und Anhang B.
- **Grundlage,** gilt als gegeben, nur nach Bedarf lesen:
  - S1 `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`;
  - `erkundung/format-npm/antigravity-stapleton-potential.md` §2.1 ((KD), (BLOCK), (K-DG)).

---

## Leser 1: Claude Code (Opus 5.5)

Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15), dann M2 vollständig und (MS4) im Vorgänger. Die Grundlage liest du nach Bedarf. Du bist Leser, nicht Autor.

**Urteile getrennt je Punkt:**
1. **Blöcke, M2 §1:** Gilt Σ(d_ν − 1) ≤ Δ ≤ σ_w und b_ν ≥ d_ν? Ist S'_ν ⊆ H_ν ⊗ F, mit Gleichheit für gewöhnliche Blöcke, sodass ihre Summe konstant ist?
2. **Konstanter Annullator, M2 §1:** Gibt es E_ν ⊂ X_K mit dim E_ν ≥ n − d_ν, auf dessen Produkt mit Y alle Formen aus H_ν verschwinden? Prüfe besonders den Schluss über die Brent-Identität am Paar (p, v₀) und den Abstieg nach K.
3. **(MM), M2 §2:** Sind p₁ und p₂ jeder für sich generisch? Gelten Zeilenrauminklusion und Restbudget nach dem Transport an beiden Punkten? Erzeugt der Spur-1-Schnitt modulo der Summe D der beiden Kopien ganz Q?
4. **Blockpreis (M), M2 §2:** dim D ≤ j − Σ_außergewöhnlich b_ν + c·Σ_{außergewöhnlich, nicht in J} b_ν.
5. **Blockfälle, M2 §3:** ein Zweierblock m ≤ w + 2B_* − 2; zwei Zweierblöcke m ≤ w + 2B_*; ein Dreierblock m ≤ 2w + 3B_*, mit der Hilfsschranke b_I ≤ w + B_* aus einem Einschnitt. Ist die Fallunterscheidung für Δ ≤ 2 vollständig?
6. **Tabelle und Schwelle, M2 §3:** Folgt der Ausschluss aller 21 Profile im Teilfall Δ ≥ 1 ab m = 12?
7. **Zusammensetzung (Begleitchat):** Fällt mit (MS4) für Δ = 0 jedes Restprofil von L1 ab m = 13 und von L3 ab m = 14? Rechne die Schwellen auf der Restliste aus `opus-ch-luecken.md` Anhang B nach. Folgen R_K(⟨4,3,m⟩) ≥ 7m + 4 für m ≥ 13 und R_K(⟨5,3,m⟩) ≥ 8m + 5 für m ≥ 14, relativ zur Grundlage und zur Restliste?

**Abbruchregel:** Ein Fehler in einem Punkt beendet nur diesen Punkt. Die übrigen liest du weiter, soweit sie nicht davon abhängen. Keine Reparatur im selben Auftrag. Kleine Kontrollrechnungen sind erlaubt, höchstens zwei Rechenblöcke zu je 30 Minuten.

**Form:**
- Ergebnisdatei `erkundung/format-npm/opus-gegenlesung-mehrschnitt-delta-eins.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Urteil zuerst, als Tabelle je Punkt 1 bis 7: trägt / trägt mit Lücke (welche) / trägt nicht (warum).
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien. Keine Fremdmodelle, keine Subagenten.

---

## Leser 2: Antigravity (Gemini 4 Neon, Reasoning high)

Bewusst enger als Leser 1: nur der neue Kern in M2 §§1–2.

Lies `CLAUDE.md`, dann M2 §§1 und 2. Den Vorgänger und die Grundlage liest du nur, soweit M2 darauf verweist.

**Urteile getrennt je Punkt:**
1. **Konstanter Annullator E_ν, M2 §1.**
2. **(MM), M2 §2:** zwei generische Schnitte, Quotient nach ihrer Wahl, Erzeugung.
3. **Blockpreis (M), M2 §2.**

**Abbruchregel:** wie bei Leser 1. Keine Reparatur.

**Form:**
- Ergebnisdatei `erkundung/format-npm/antigravity-gegenlesung-mehrschnitt-delta-eins.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Urteil zuerst, als Tabelle je Punkt.
- Schreib die Datei selbst ins Repo, auf eigenem Branch von `main`, und öffne einen eigenen Pull Request an `main`. Titel ohne Urteil. Ändere keine anderen Dateien.
