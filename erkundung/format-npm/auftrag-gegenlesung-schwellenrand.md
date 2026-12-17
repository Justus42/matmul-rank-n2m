Außerhalb der Stufen, ungeprüft, kein Status.

# Aufträge: Gegenlesung „Schwellenrand von plus zwei überall“ (Opus und Neon, unabhängig)

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main` beim Start. Nenne den Commit im Bericht.

Zwei Leser, die einander nicht sehen. Keiner liest die Antwort des anderen. Keiner bekommt ein erwünschtes Ergebnis.

## Gegenstand

- **SR:** `erkundung/format-npm/chatgpt-schwellenrand.md` (ChatGPT). Darin:
  - Zielhyperebene D' und Pool N' mit (Z) (§2);
  - Teilrückkehrraum H_η je Vektor (§2);
  - gewichteter quadratischer Preis (Q) mit der Ableitungsidentität (A), in jeder Charakteristik (§3);
  - Koordinatenverkürzung und Widerspruch (§4);
  - Reichweite für L6 (§4).
- **Reduktion:** `erkundung/format-npm/opus-plus-zwei-ueberall.md` (Opus) §1 (Lücken L5, L6) und §3 („Gestalt des Rands, analytisch“, Schritte 1 bis 4). Sie führt den Rand auf das Restprofil (0, 0, d, 0) mit a ≤ δ ≤ δ_max zurück.
- **Grundlage,** gilt als gegeben, nur nach Bedarf lesen:
  - S1 `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (§§3–5);
  - S2 `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md`;
  - `erkundung/format-npm/antigravity-stapleton-potential.md` §2.1 ((K-P+), (K-DG)).

---

## Leser 1: Claude Code (Opus 5.5)

Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15), dann SR vollständig und die Reduktion. Die Grundlage liest du nach Bedarf. Du bist Leser, nicht Autor.

**Urteile getrennt je Punkt:**
1. **(Z), SR §2:** dim N = b − d, dim D = δ in S1s Sinn, eine skalare Bedingung je i, also dim N' ≥ b − 2d + 1.
2. **H_η, SR §2:** dim H_η ≥ d + 2 − δ. Prüfe, dass x ↦ F_x(η) für jedes η ∈ N' in D' landet.
3. **(A), SR §3:** die Ableitungsidentität W((∂_iμ)A_xA_{x'}) = −x'⊗π_iE_ηx − x⊗π_iE_ηx'. Prüfe alle Terme, auch die Ableitung von A_x selbst, die Ableitung von η, die Kanalbasis v_j = e_j − z_je₀ und die Vorzeichen.
4. **(Q), SR §3:** T + Tᵀ = 0 folgt, in Charakteristik ≠ 2 dann Q = 0. In Charakteristik 2 der Schluss über die reine Quadratsumme. Ergebnis dim 𝒜_H²B_η = C(dim H + 1, 2).
5. **Verkürzung, SR §4:** Sind die b − 2d Koordinaten auf P unabhängig, hat ihr Nullraum in P die Dimension 3d, gibt es ein η ≠ 0 im Pool mit B_η null dort, und liegen alle Quadriken aus (Q) in diesem Schnitt?
6. **Widerspruch und Beispiel, SR §4:** C(⌈d/2⌉ + 4, 2) > 3d unter δ ≤ ⌊d/2⌋ − 1; ⟨7,3,7⟩ und ⟨7,3,8⟩ mit 21 > 18.
7. **Reduktion und Reichweite:** Stimmt die Rückführung auf (0, 0, d, 0) mit a ≤ δ ≤ δ_max in ganz L5? Gilt sie auch in ganz L6, wie SR §4 für die Übertragung voraussetzt? Benenne die Voraussetzungen von (K-P+) und ob sie im ganzen Rand erfüllt sind.

**Abbruchregel:** Ein Fehler in einem Punkt beendet nur diesen Punkt. Die übrigen liest du weiter, soweit sie nicht davon abhängen. Keine Reparatur im selben Auftrag. Kleine Kontrollrechnungen sind erlaubt, höchstens zwei Rechenblöcke zu je 30 Minuten.

**Form:**
- Ergebnisdatei `erkundung/format-npm/opus-gegenlesung-schwellenrand.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Urteil zuerst, als Tabelle je Punkt 1 bis 7: trägt / trägt mit Lücke (welche) / trägt nicht (warum).
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien. Keine Fremdmodelle, keine Subagenten.

---

## Leser 2: Antigravity (Gemini 4 Neon, Reasoning high)

Bewusst enger als Leser 1. Die Reduktion stammt von Opus und braucht einen Leser aus einem anderen Haus, deshalb steht sie hier mit drin.

Lies `CLAUDE.md`, dann SR §§2–4 und aus `opus-plus-zwei-ueberall.md` nur §3 „Gestalt des Rands, analytisch“. Die Grundlage liest du nur, soweit diese Stellen darauf verweisen.

**Urteile getrennt je Punkt:**
1. **Reduktion, nur L5:** Folgt im Rand bei p = 3 das Restprofil (0, 0, d, 0) mit 2 ≤ δ ≤ ⌊d/2⌋ − 1?
2. **(Z), H_η und Verkürzung, SR §§2 und 4.**
3. **(Q) mit (A), SR §3,** einschließlich Charakteristik 2.

**Abbruchregel:** wie bei Leser 1. Keine Reparatur.

**Form:**
- Ergebnisdatei `erkundung/format-npm/antigravity-gegenlesung-schwellenrand.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Urteil zuerst, als Tabelle je Punkt.
- Schreib die Datei selbst ins Repo, auf eigenem Branch von `main`, und öffne einen eigenen Pull Request an `main`. Titel ohne Urteil. Ändere keine anderen Dateien.
